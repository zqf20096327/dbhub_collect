# ios-offsets-db — batch iOS firmware offset extraction (CI + SQLite)

GitHub Actions pipeline that extracts kernel/kext/ANE offsets across iOS firmwares
in batches, validates them fail-closed, and stores them in a queryable database
(`data/offsets.db.gz`, gzip-compressed SQLite + per-build JSON + CSV).

**No Apple firmware binaries are committed or uploaded as artifacts.** The workflow
downloads kernelcaches/IPSWs from Apple's public CDN at runtime, keeps only JSON
records/logs/SQLite in git, and caches downloads/extractions in the Actions cache.
Kext files extracted for hashing stay in the ephemeral runner work dir.

## Quick start (run batches yourself)

```bash
# 1) GitHub Actions (workflow_dispatch) via gh
gh workflow run offsets.yml --repo Ping-2o/ios-offsets-db \
  -f devices="iPhone17,5" -f builds="24A435 24A437" -f batch_size=1

# 2) Convenience launcher (CI mode by default; prints run URL and watches)
scripts/run_batch.sh --ci --devices "iPhone17,5" --builds "24A435 24A437" --batch-size 1

# 3) Version-range batch (resolved from ipsw.me; builds empty)
scripts/run_batch.sh --ci --devices "iPhone17,5" --version-range "27.0-27.3" --batch-size 2 --max-parallel 4

# 4) Full IPSW mode (+dyld cache metadata)
scripts/run_batch.sh --ci --devices "iPhone17,5" --builds "24A435" --mode full --extract-dyld

# 5) Local run (same scripts; needs ipsw CLI, python3 + capstone, jq)
scripts/run_batch.sh --local --devices "iPhone17,5" --builds "24A437" --force --mode remote

# 6) 27.3+ fixed ANE kext: OffsetFinder2 needs explicit read-sink geometry (candidate profile)
scripts/run_batch.sh --ci --devices "iPhone17,5" --builds "24C69" --force --of2-args "--read-sink 237,238"

# 7) Nightly cron (03:17 UTC): disabled until repo variable OFFSETS_NIGHTLY=true
scripts/run_batch.sh --nightly-on
gh variable set OFFSETS_VERSION_RANGE --repo Ping-2o/ios-offsets-db --body "27.0-27.2"
gh variable set OFFSETS_LATEST --repo Ping-2o/ios-offsets-db --body "2"
```

List files for bulk runs: `--devices-file devices.txt --builds-file builds.txt`
(whitespace/comma separated, `#` comments skipped).

Workflow inputs (`workflow_dispatch`): `devices`, `builds` (supports `DEVICE:BUILD`
tokens; empty = resolve via `version_range`/`latest` from ipsw.me), `version_range`,
`latest`, `batch_size`, `max_parallel`, `mode` (`remote`/`full`), `extract_dyld`,
`force`, `commit_db`, `of2_ref`, `symbolicator_ref`, `ipsw_tag`.

`remote` mode uses `ipsw extract --kernel --remote` (HTTP range reads, ~10–30 s and
~74 MB per kernelcache instead of a ~9 GB IPSW). `full` mode downloads the whole
IPSW with aria2c (fallback curl) and extracts kernelcache (+ `--dyld-arch arm64e`
when `extract_dyld=true`). Builds already in `data/offsets.db.gz` are skipped unless
`force=true`.

## Pipeline

1. **prepare** — resolves pinned tool revisions (`blacktop/ipsw` release, AppleDB
   HEAD, OffsetFinder2, symbolicator), caches/installs `ipsw` + AppleDB, runs
   `scripts/batch.py plan` to resolve public IPSW URLs (AppleDB local checkout
   first, AppleDB `--api` fallback, then ipsw.me) and chunk targets into matrix
   batches (`batch_size` targets per leg, `max_parallel` legs).
2. **extract** (matrix, one job per batch) — caches `ipsw`, symbolicator 27.x
   signatures (sparse `kernel/27.0..27.4`), OffsetFinder2, and fetched
   kernelcaches keyed by batch target hash. After restoring OffsetFinder2 it
   runs `scripts/of2_compat_patch.py` (idempotent patches for iOS 27.0 beta 1
   `24A5355q`: beta host-statistics signature, `pacibsp`-only function starts,
   and +0x40 read-handler status field). For each target:
   - `scripts/fetch_extract.py`: retry/backoff/timeout download + extraction,
     Mach-O magic verification, kernelcache cache hit by device/build/url hash;
   - `scripts/extract_build.py`: `ipsw kernel kexts --json` +
     `ipsw kernel symbolicate` + OffsetFinder2 `terminus_profile.py` +
     `scripts/offsets_extract.py` pattern probes + `ipsw kernel extract --all`
     for canonical kext hashes; validates required offsets fail-closed.
   - uploads only `dist/records/*.json` + logs (never binaries/kexts).
3. **merge** — downloads records, `scripts/apply_aliases.py` materializes
   same-kernel alias records from `data/aliases.json` (unpublished preinstalled
   builds with no public IPSW), `scripts/ingest.py` upserts into
   `data/offsets.db.gz` (transparently decompress -> SQLite VACUUM -> gzip -9)
   and regenerates `data/builds/`, `data/offsets.csv`,
   `data/kexts.csv`, `data/index.json`, `data/README.md`; runs
   `scripts/validate_db.py` incl. the 24A435 known-good cross-check;
   `scripts/export_profiles.py` generates Terminus + lara profiles into
   `profiles/` from the DB; `scripts/validate_profiles.py` validates them;
   commits `data/` + `profiles/` to `main` with push/rebase retries when
   `commit_db=true`; uploads the DB + profile bundle.

### Generated profiles (`profiles/`, from `data/offsets.db.gz`)

- `profiles/terminus/device_profiles/<machine_lower>-<build_lower>.json` —
  Terminus schema 1 (`schema`, `status`, `machine`, `build`, `kernel_sha256`,
  `ane_interface`, `addresses`, `evidence`, `templates`, `templates_validated:false`,
  `runtime_validated:false`, `firmware.ipsw_url`, `generated_from`).
- `profiles/terminus/target_profile_generated.m` + `entries/<id>.c` —
  `KRWTargetProfile` C initializers for `kProfiles[]` (all 43 struct fields,
  capabilities decoded from the DB mask/names). Includes `iphone17,5-24A435`.
- `profiles/lara/<id>.json` + `offsets_<id>.m` + `offsets_generated.m`/`.h` +
  `offsets_all.json` — lara `off_*` values for all 68 mapped vars (fd/vnode/
  namecache included), plus `carrier_offsets`, extra DB offsets,
  `ane_hwx_cpu_subtype`, `va_layout` (39/42-bit VA mask, sign-extension and
  wide-VA top-byte tag semantics), `slide_leak` (per-OS decmpfs leak trigger
  availability/params), `slide_pin` (full 4 GiB KASLR window `0..0xffffc000`,
  low36 candidate vote), `ane_template`, `templates` (selected read/write/
  exact/zero bindings plus the full 18-family sealed size/SHA-256 catalog),
  `carrier` (geometry/VA/socket-PTOV fields), `read_relay` (HOST_VM_INFO64
  control/data + relay fields), `bulk_read` (primary/ack control/data/flavor/
  count), and `remote_call` (flags/options/thread/task/CPU offsets);
  export and `validate_profiles.py` enforce Terminus `kernel_layout.c`-style
  structural invariants (0x3000 scratch, 0x1a0 host cache, trace ring delta,
  bulk control relationships, ANE geometry classes, subtype/interface/template
  plan, kernel-image ranges, socket/PTOV completeness, and template identity).
  Additive audit-183 data lives in `profile.terminus_port` (schema 1): geometry-
  aware Terminus `ab98ffe` template plan/bindings, 4-bit VA tag metadata,
  corrected/extended RemoteCall kernel-layout fields, per-profile rop/jop PIDs,
  proc PID-hash link, A12X socket/PTOV values, and 27.3 slide-leak fallback;
  existing profile fields/schemas remain byte-equivalent for old clients;
  `lara_apply_generated_offsets(machine, build)` dispatches every complete build
  (current DB: 87 devices / 1557 builds / 29 build IDs: 35 iPhones + 52 iPads,
  iOS/iPadOS 27.0–27.2.1 public IPSWs + 10 same-kernel alias profiles for
  unpublished preinstalled builds, plus public 27.1/27.3 samples) and
  fails closed otherwise. Replaces the hardcoded 27.0 block: call the generated
  function instead of editing offsets by hand.
- `profiles/index.json` — **Ed25519-signed** manifest with per-build lara
  completeness/missing, profile sha256/signature, and dispatch entries.

All 68 lara fields are now derived for every build by static probes, ObjC
type-encoding checks (`{vm_map_entry=...}`, `^{proc=...}`, `^{thread=...}`,
`^{ucred=...}`, `^{label=...}`, `^{fileglob=...}`), accessor scans, or anchored
build-invariant layout rules; **no baseline reference offsets are applied**
(`baseline/known_24A435.json` `reference_offsets` is empty; strict values are
validation-only). Per-build data globals are probed independently:
`socket_pid_hash_descriptor` (movz/movk anchor), `ptov_enabled/count/table` +
`socket_aperture_*` aliases, and `socket_debug` (string xref + boot-arg call).
`pmap_root_tte/ttep` are source-layout invariants (XNU arm64 pmap.h; report 91).
Note: 27.3 `vm_object` layout changed (`vo_size=0x20`, `ref_count=0x30` vs
`0x18/0x28` on 27.0/27.2) — consumers must use per-build DB values, not assume
build-invariance.

### Signed profiles (`signing/public_key.pem`)

Ed25519 signing is required for profile publication (CI reads repo secret
`OFFSETS_SIGNING_KEY`; private key is never committed). Each
`profiles/lara/<machine>-<build>.json` is a signed envelope:

```json
{
  "schema": 1,
  "machine": "iPhone17,5",
  "build": "24A435",
  "kernel_uuid": "...",
  "sha256": "<sha256 of canonical-json(profile)>",
  "signature_ed25519": "<hex Ed25519 over canonical-json(profile)>",
  "signature_encoding": "hex",
  "signed_payload": "canonical-json(profile)",
  "profile": { "...lara_offsets, carrier_offsets, completeness..." }
}
```

`profiles/index.json` is also a signed envelope: its payload (all keys except
`sha256`, `signature_ed25519`, `signature_encoding`, `signed_payload`) is
canonical-signed and lists each build with `sha256`, `signature_ed25519`,
`profile` path, `kernel_uuid`, `kernel_sha256`, completeness and dispatch
entries. Canonical bytes = sorted keys, separators `(",", ":")`, UTF-8.
Verify with:

```bash
python3 scripts/signing.py verify-profile profiles/lara/iphone17,5-24a435.json --public-key signing/public_key.pem
python3 scripts/signing.py verify-index profiles/index.json --public-key signing/public_key.pem
```

Raw GitHub URLs (Worker proxies):
`https://raw.githubusercontent.com/Ping-2o/ios-offsets-db/main/profiles/lara/iphone17,5-24a435.json`,
`.../iphone17,5-24a437.json`, `.../iphone17,5-24b115.json`,
`.../iphone17,5-24b156.json`, `.../iphone17,5-24c69.json`,
`https://raw.githubusercontent.com/Ping-2o/ios-offsets-db/main/profiles/index.json`.
Public key: `signing/public_key.pem` (also `slopius/ed25519_pubkey.pem`).

### lara drop-in package (`scripts/package_lara.py`, CI `lara` job)

The `lara` job (after merge) downloads the merged DB bundle and runs
`scripts/package_lara.py --device D --build B` (inputs `lara_device`/`lara_build`,
default `iPhone17,5`/`24A435`). It fails closed for unknown or incomplete builds,
generates `dist/lara/` with `offsets_generated.m`/`.h`, `offsets_all.json`,
per-target `offsets_<id>.m` + `lara_offsets_<id>.json`, then compiles the drop-in
with `cc -Wall -Wextra -Werror` against a stub `offsets.h` and runs a dispatch
test (target applies expected values; unknown machine/build returns -1). The
directory is uploaded as `lara-dropin-<device>-<build>-<run_id>`.

Local: `python3 scripts/package_lara.py --db data/offsets.db.gz --out-dir dist/lara
--device iPhone17,5 --build 24A435`.

Concurrency group `offsets-db-<ref>` serializes DB commits. Jobs are
`fail-fast: false`; extract batches report failed targets but still upload
successful records, and merge validates/signs/commits the successful subset.

## Database schema (`data/offsets.db.gz`, gzip-compressed SQLite)

`data/offsets.db.gz` is deterministic gzip -9 of the VACUUM'd SQLite database
(`data/offsets.db` is ignored and not committed; decompress with
`gzip -dc data/offsets.db.gz > /tmp/offsets.db` for ad-hoc `sqlite3` queries).
`scripts/ingest.py`, `validate_db.py`, `validate_profiles.py`,
`export_profiles.py`, `package_lara.py` and `batch.py` accept either `.db` or
`.db.gz` and transparently decompress the gzip DB to a temporary file when
reading. `ingest.py --db data/offsets.db.gz` decompresses the existing DB,
upserts, VACUUMs, and writes the gzip atomically.

Current coverage (2026-12-27): **87 devices / 1557 builds / 29 build IDs** —
35 iPhones + 52 iPads. Every public IPSW build in 27.0–27.2.1 is covered:
81 devices × 18 main builds (27.0 beta1–8, 24A435, 24A437, 24A446, 27.2
beta1–4, 24B115, 24B119, 24B156), plus `24A5380l` (27.0 beta 3 iPad build) for
50 iPads, plus `iPad12,1/2` (20 each incl. 27.3/27.3.1) and `iPad19,1/2`
(2 each: `24B8120`/`24B8156`). Ten same-kernel alias profiles cover
unpublished preinstalled builds: `iPhone19,2/3/7` × `24A435`, `24A427`,
`24A8428` aliased to each device's `24A437`, and `iPhone19,4/24A94232` aliased
to `24A94425` (see `data/aliases.json`, `scripts/apply_aliases.py`, report 143).
Alias records carry `kernel_uuid=""` so the verifier accepts the unpublished
kernel UUID; all other fields are copied from the same-device source build.
`data/offsets.db.gz` is ~50 MiB (compressed from ~230 MiB SQLite), under
GitHub's 100 MiB per-file limit.

```sql
builds(device, build, version, kernel_sha256, kernel_size, kernel_uuid,
       darwin_version, xnu_version, fileset_text_base, kernel_text_base,
       image_size, kext_count, ipsw_url, symbolicator_matched,
       symbolicator_total, generated_at, ingested_at,
       PRIMARY KEY(device, build));

offsets(device, build, version, category, name, value_int, value_text,
        value_type, provenance, confidence, evidence, kernel_sha256, updated_at,
        PRIMARY KEY(device, build, category, name));

kexts(device, build, bundle_id, version, short_version, vmaddr, size,
      sha256, is_ane, hash_method, PRIMARY KEY(device, build, bundle_id));

slide_pin(device, build, data, PRIMARY KEY(device, build));
ane_template(device, build, data, PRIMARY KEY(device, build));

meta(key, value);
```

- `slide_pin.data` is the per-build KASLR slide-leak candidate JSON (schema 1,
  kind `kaslr_leak_lr_vote`; slide window `0..0xffffc000` step `0x4000`,
  `low_bits=36`, `low_mask=0xfffffffff`; 4 ANE sel0 LR candidates, or 2 on
  24C69; `vote` = 12 hits / min_distinct / ratio 2 / require_all). Exported as
  `profile.slide_pin`; `profile.slide_leak` records the per-OS decmpfs trigger
  (ResourceFork CVE-2026-132412 live before 27.2; truncated-LZFSE `bvxn` leak
  live through 27.2.1 and fixed in 27.3; 27.3 has no leak and needs a
  cached/seeded slide). `profile.va_layout` records 39-bit classic vs 42-bit
  wide-VA masks and whether top-byte tags are real (`preserve_tag=true` on
  wide VA, false on classic).
- `ane_template.data` is the per-build ANE F2 template parameter JSON (schema 1,
  kind `ane_f2_slot_map`: `source`, `store`, `regs`, `slots`, `read`, `benign`,
  `write`, `patch_offsets`), derived from the ANE kext's
  `str xV,[xB1]; str xV,[xB2,#off]` success-path store pair and read path.
  Exported into signed lara profiles as `profile.ane_template` and summarized in
  `profiles/index.json`.

- `value_text` is canonical (`0x...` hex for integers, string otherwise).
  `value_int` is populated only for values <= 2^63-1 (SQLite INTEGER is signed
  64-bit; kernel VAs live in `value_text`). `evidence` is the instruction/function
  address the probe matched (for pattern-derived offsets) or OF2 field source.
- `category` ∈ `symbol` (allproc/kernproc/rootvnode), `kernel` (Terminus bases,
  host vm info, bulk read, host stats), `ane` (OffsetFinder2 ANE kext geometry,
  sink planes, post-object link, templates, capabilities, helper/caller/consumer
  VAs), `thread`, `task`, `ipc`, `vm`, plus `proc` reserved for future probes.
- Upsert semantics: each `(device, build)` record replaces that build's rows in
  one transaction; repeated runs are idempotent and dedupe by primary key.
- `data/builds/<device>/<version>_<build>.json` is the source of truth (full
  record: kernel metadata, segments, kexts, anchor symbols, OffsetFinder2 raw
  fields/notes, offsets with provenance/evidence, warnings). `data/offsets.csv`
  and `data/kexts.csv` are flat exports; `data/index.json` is a build summary.

Query examples:

```sql
SELECT category,name,value_text,provenance FROM offsets
 WHERE device='iPhone17,5' AND build='24A435' ORDER BY category,name;

SELECT device,build,value_text FROM offsets
 WHERE category='symbol' AND name='allproc' ORDER BY build;

SELECT o.name, a.value_text AS a435, b.value_text AS b115
  FROM offsets o
  JOIN offsets a ON a.device=o.device AND a.build='24A435' AND a.category=o.category AND a.name=o.name
  JOIN offsets b ON b.device=o.device AND b.build='24B115' AND b.category=o.category AND b.name=o.name
 WHERE o.device='iPhone17,5' AND o.build='24A435' AND a.value_text != b.value_text;
```

## What is extracted

- **Terminus / ANE profile (OffsetFinder2 `terminus_profile.py`)**: static kernel
  base, image size, textExec base/probe, trace ring base/counter, scratch,
  hostVMInfo64 control/data/size, bulkRead / bulkReadAck control/data/flavor/count,
  read/write sink planes, readPostObjectLinkOffset, exactBindVectorOffset,
  hwxCPUSubtype, capabilities mask + names, zeroMapCount, template names/sizes/
  sha256, ANE kext helper/immediate caller/consumer/frame VAs, host_stats site.
- **Kernel symbols**: `allproc` and `kernproc` derived from the `pinsertchild`
  function pattern; `rootvnode` from `imageboot_mount_image` load/store pattern;
  anchor function addresses from `ipsw kernel symbolicate`.
- **Thread/exception**: options, ctid, mutex lock word (+lck_mtx_s), mach_exc_info
  os_reason/exception_type/code/subcode, ast, machine CpuDatap/kstackptr/rop_pid/
  jop_pid, thread_id, cthread_self, arm_kernel_saved_state sp, thread_t_tro,
  thread_ro tro_proc/tro_task/tro_exc_actions, thread_task_threads next/prev.
- **Proc**: p_list next/prev, p_proc_ro, p_pid, p_flag, p_textvp, proc_task_alloc,
  proc_ro pr_task, p_fd, p_name, proc_ro p_ucred, ucred cr_label, label
  perpolicy slots, filedesc fd_ofiles/fd_cdir, fileproc fp_glob, fileglob
  fg_data/fg_flag (all builds, via probes/type-encoding/layout).
- **Task**: task_exc_guard, security_config, map, threads head, proc_ro,
  itk_space, task_size.
- **IPC**: ipc_space.is_table, sizeof(ipc_entry), ie_object, ie_bits,
  ipc_port.ip_kobject.
- **VM**: vm_map page_shift/lock/pmap; vm_map_entry lock/next/start/end/
  bitfields/submap/object_or_delta/alias/flags/wired/size; vm_map header
  hdr/links_next/nentries; vm_object vo_un1_vou_size/ref_count (27.3 caveat:
  0x20/0x30); vm_named_entry backing_copy/size.
- **Vnode/namecache**: v_name, v_mount, v_usecount/iocount/writecount/flag,
  v_ncchildren/v_nclinks; nc_vp/nc_dvp/nc_name, nc_child next/prev.
- **RemoteCall / vm_map entry**: vm_map_entry size (0x40), lock (+0x0), next (+0x8),
  start/end (+0x10/+0x18), bitfields (+0x20), submap flag (+0x24),
  object_or_delta (+0x28, tagged &3; alias `vm_map_entry_object_pointer`),
  alias_offset (+0x30), flags (+0x38), wired_count (+0x3c); vm_map header
  links_next/nentries (0x0/0x28, 24A435 reference); vm_object size/refcount
  (+ aliases `vm_object_size`, `vm_object_refcount`).
- **Socket carrier (slopius/90/91)**: proc p_fd (+0xd0), p_fd.fd_ofiles (+0xf8 /
  filedesc+0x28), fileproc fp_glob (+0x10), fileglob fg_data (+0x38),
  socket so_rcv (+0x70), sockbuf sb_cc..sb_idealsize (socket +0x70..+0xf4 incl.
  sb_mb +0x88, sb_mbtail +0x90, sb_lastrecord +0x98, sb_so +0xa0, sb_flags +0xf0),
  mbuf m_next/m_nextpkt/m_data/m_len/m_type/m_flags/ext_buf/ext_free/ext_size/
  ext_arg/ext_refflags (+0x00..+0x40); 24A435 reference socket targets/PTOV
  globals (`socket_pid_hash_descriptor`, `socket_aperture_*`, `socket_debug`,
  `ptov_*`, `pmap_root_tte/ttep`, `thread_jop_flags`). Terminus JSON `evidence.
  socket_carrier` and lara `carrier_offsets` expose these in generated profiles.
- **Kexts**: all fileset kexts (bundle id, version, vmaddr, size, canonical
  `ipsw kernel extract` sha256; ANE kexts flagged).

`baseline/known_24A435.json` records the 27.0 RC 24A435 known-good values
(slopius/80, 60, 62 incl. erratum, 85, 99, lara offsets.m) used by
`scripts/validate_db.py` (**122 strict offsets + kernel meta**). Known tool
variance (`scratchBase` auto ring-tail vs slopius/85, capabilities `0xfef` vs
`0xbe7`) is documented there rather than silently asserted. `reference_offsets`
is empty; legacy entries are kept only as historical fallback notes.

## Limitations / notes

- Target range is iOS 27.0–27.3 (OffsetFinder2 + symbolicator `kernel/27.x` +
  probe anchors). Older iOS is not supported by this workflow as configured.
- iOS 27.3+ fixed `AppleH*ANEInterface` no longer keeps the read result in a
  callee-saved register, so OffsetFinder2 cannot derive `readSink`; pass
  `of2_args="--read-sink 237,238"` (workflow input / `--of2-args`) to emit a
  candidate profile (readPostObjectLinkOffset may be 0). Without it the build
  fails closed in OffsetFinder2.
- iOS 27.0 beta 1 (`24A5355q`) changed the HOST_VM_INFO64 signature, ANE
  function prologues (`pacibsp` without `bti c`), and the read-handler status
  field (+0x40); `of2_compat_patch.py` handles those generically and the
  extractor's read-path fallback derives beta-1 `resource_offset=0xe0` /
  `final_offset=store+8`. `batch.py` resolves iPad builds through AppleDB's
  iPadOS database (then iOS / ipsw.me).
- Optional nightly cron (`03:17 UTC`) is gated on repo variable
  `OFFSETS_NIGHTLY=true`; configure `OFFSETS_DEVICES`, `OFFSETS_BUILDS` or
  `OFFSETS_VERSION_RANGE`, `OFFSETS_LATEST`, `OFFSETS_BATCH_SIZE`,
  `OFFSETS_MAX_PARALLEL`, `OFFSETS_OF2_ARGS` repo variables. Existing builds
  are skipped unless `OFFSETS_FORCE=true`.
- Probes are static instruction-pattern matchers anchored on symbolicator names
  (`pinsertchild`, `imageboot_mount_image`, `vm_map_protect`,
  `vm_object_deallocate`, `vm_object_compressor_pager_create`) plus unique
  raw-word scans (options/mach_exc/mutex/machine_load/guard/ipc). If a future
  build changes those code shapes, the probe fails closed (missing required
  offset => build validation fails) rather than emitting a wrong value.
- All lara fields are now auto-derived; remaining caveats: `pmap_root_tte/ttep`
  are source-layout invariants (not disassembly-probed), label perpolicy slot
  assignment (AMFI 0x8/sandbox 0x10) follows deterministic MACF registration
  order and 24A435 device evidence, and 27.3 `vm_object` offsets differ
  (`0x20/0x30`) from 27.0/27.2 (`0x18/0x28`).
- OffsetFinder2 and Terminus are GPL-3.0; they are fetched at runtime at pinned
  commits and not vendored here. Our scripts are MIT (see `LICENSE` and
  `THIRD_PARTY_NOTICES.md`). The workflow uses the default `GITHUB_TOKEN`
  (`contents: write` only in merge) plus repo secret `OFFSETS_SIGNING_KEY`
  (Ed25519 private key, never committed) for profile signing.
- Apple CDN/AppleDB rate limits: `batch.py` prefers a local AppleDB checkout
  (cached in Actions, cloned shallow in prepare) and only falls back to the
  AppleDB API / ipsw.me. Use reasonable `batch_size`/`max_parallel`.
- `mode=full` downloads multi-GB IPSWs and requires aria2c (installed by the
  workflow) or curl; `extract_dyld` requires `mode=full` and records dyld cache
  file names/sizes only (the multi-GB cache itself is deleted, never uploaded).
