# PostgreSQL Nanoid

Secure, URL-safe unique identifiers for PostgreSQL. Fast, cryptographically uniform, works everywhere.

## Installation

Run [`nanoid.sql`](./nanoid.sql) directly, or copy-paste below. Uses `CREATE OR REPLACE FUNCTION` so re-running it is safe on live databases and preserves existing table `DEFAULT` constraints.

<details>
<summary>Click to expand installation SQL (copy-paste ready)</summary>

```sql
CREATE EXTENSION IF NOT EXISTS pgcrypto;

-- General-purpose rejection-sampling helper for custom alphabets (2-255 symbols).
CREATE OR REPLACE FUNCTION nanoid_optimized(size int, alphabet text, mask int, step int)
    RETURNS text
    LANGUAGE plpgsql
    VOLATILE PARALLEL SAFE
    AS $$
DECLARE
    alphabet_len int;
    bytes bytea;
    alpha_bytes bytea;
    out_bytes bytea;
    id_builder text;
    i int;
    idx int;
    len int := 0;
BEGIN
    IF size IS NULL OR size < 1 THEN
        RAISE EXCEPTION 'The size must be defined and greater than 0!';
    END IF;
    IF alphabet IS NULL THEN
        RAISE EXCEPTION 'The alphabet must be between 2 and 255 symbols!';
    END IF;
    alphabet_len := length(alphabet);
    IF alphabet_len < 2 OR alphabet_len > 255 THEN
        RAISE EXCEPTION 'The alphabet must be between 2 and 255 symbols!';
    END IF;
    IF mask IS NULL OR mask < 1 OR step IS NULL OR step < 1 OR step > 1024 THEN
        RAISE EXCEPTION 'Invalid mask or step parameter!';
    END IF;

    IF octet_length(alphabet) = alphabet_len THEN
        alpha_bytes := convert_to(alphabet, 'UTF8');
        out_bytes := decode(repeat('00', size), 'hex');
        LOOP
            bytes := gen_random_bytes(step);
            FOR i IN 0..step - 1 LOOP
                idx := get_byte(bytes, i) & mask;
                IF idx < alphabet_len THEN
                    out_bytes := set_byte(out_bytes, len, get_byte(alpha_bytes, idx));
                    len := len + 1;
                    IF len = size THEN
                        RETURN convert_from(out_bytes, 'UTF8');
                    END IF;
                END IF;
            END LOOP;
        END LOOP;
    ELSE
        id_builder := '';
        LOOP
            bytes := gen_random_bytes(step);
            FOR i IN 0..step - 1 LOOP
                idx := get_byte(bytes, i) & mask;
                IF idx < alphabet_len THEN
                    id_builder := id_builder || substr(alphabet, idx + 1, 1);
                    len := len + 1;
                    IF len = size THEN
                        RETURN id_builder;
                    END IF;
                END IF;
            END LOOP;
        END LOOP;
    END IF;
END
$$;

-- Main nanoid function - purely random, cryptographically uniform, secure by default
CREATE OR REPLACE FUNCTION nanoid(
    prefix text DEFAULT '',
    size int DEFAULT 21,
    alphabet text DEFAULT '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz',
    additionalBytesFactor float DEFAULT 1.02
)
    RETURNS text
    LANGUAGE plpgsql
    VOLATILE PARALLEL SAFE
    AS $$
DECLARE
    random_size int;
    alphabet_len int;
    result text;
    blocks int;
    chunk_bytes int;
    mask int;
    step int;
BEGIN
    IF prefix IS NULL THEN
        RAISE EXCEPTION 'The prefix must not be NULL!';
    END IF;
    IF size IS NULL OR size < 1 THEN
        RAISE EXCEPTION 'The size must be defined and greater than 0!';
    END IF;
    IF alphabet IS NULL THEN
        RAISE EXCEPTION 'The alphabet must be between 2 and 255 symbols!';
    END IF;
    alphabet_len := length(alphabet);
    IF alphabet_len < 2 OR alphabet_len > 255 THEN
        RAISE EXCEPTION 'The alphabet must be between 2 and 255 symbols!';
    END IF;
    IF additionalBytesFactor IS NULL OR additionalBytesFactor < 1
       OR additionalBytesFactor = 'NaN'::float OR additionalBytesFactor = 'Infinity'::float THEN
        RAISE EXCEPTION 'The additional bytes factor can''t be less than 1!';
    END IF;

    random_size := size - length(prefix);
    IF random_size < 1 THEN
        RAISE EXCEPTION 'The size must be larger than the prefix length! Need at least % characters.', length(prefix) + 1;
    END IF;

    -- Fast path 1: 62-char alphanumeric (Base64 minus +/\n = exact 62/64 rejection sampling in C)
    IF alphabet = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
       OR alphabet = '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ' THEN
        blocks := LEAST(341.0, GREATEST(1.0, ceil(additionalBytesFactor * random_size * 16.0 / 62.0) + 1.0))::int;
        result := translate(encode(gen_random_bytes(blocks * 3), 'base64'), E'+/\n', '');
        WHILE length(result) < random_size LOOP
            blocks := LEAST(341.0, GREATEST(1.0, ceil(additionalBytesFactor * (random_size - length(result)) * 16.0 / 62.0) + 1.0))::int;
            result := result || translate(encode(gen_random_bytes(blocks * 3), 'base64'), E'+/\n', '');
        END LOOP;
        RETURN prefix || left(result, random_size);
    END IF;

    -- Fast path 2: standard 64-char URL-safe alphabets (zero rejections in C)
    IF alphabet IN (
        '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_',
        '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ-_',
        'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_',
        'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_-',
        '_-0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ',
        '_-0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz',
        '-_0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz',
        '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz_-'
    ) THEN
        IF random_size <= 1364 THEN
            blocks := (random_size + 3) / 4;
            RETURN prefix || left(translate(encode(gen_random_bytes(blocks * 3), 'base64'), E'+/\n', '-_'), random_size);
        END IF;
        result := '';
        WHILE length(result) < random_size LOOP
            blocks := LEAST(341, ((random_size - length(result)) + 3) / 4);
            result := result || translate(encode(gen_random_bytes(blocks * 3), 'base64'), E'+/\n', '-_');
        END LOOP;
        RETURN prefix || left(result, random_size);
    END IF;

    -- Fast path 3: hexadecimal alphabets (zero rejections in C)
    IF alphabet = '0123456789abcdef' OR alphabet = '0123456789ABCDEF' THEN
        IF random_size <= 2048 THEN
            result := left(encode(gen_random_bytes((random_size + 1) / 2), 'hex'), random_size);
        ELSE
            result := '';
            WHILE length(result) < random_size LOOP
                chunk_bytes := LEAST(1024, ((random_size - length(result)) + 1) / 2);
                result := result || encode(gen_random_bytes(chunk_bytes), 'hex');
            END LOOP;
            result := left(result, random_size);
        END IF;
        IF alphabet = '0123456789ABCDEF' THEN
            RETURN prefix || upper(result);
        END IF;
        RETURN prefix || result;
    END IF;

    -- General path: exact integer bit-smearing mask
    mask := alphabet_len - 1;
    mask := mask | (mask >> 1);
    mask := mask | (mask >> 2);
    mask := mask | (mask >> 4);
    step := LEAST(1024.0, GREATEST(1.0, ceil(additionalBytesFactor * (mask + 1) * random_size / alphabet_len)))::int;

    RETURN prefix || nanoid_optimized(random_size, alphabet, mask, step);
END
$$;
```

</details>

**Works on all Postgres providers:**
- AWS RDS, Google Cloud SQL, Azure Database, Neon, Supabase, self-hosted Postgres (v14+)
- Requires `pgcrypto` extension (available on all managed providers; on Supabase, ensure `extensions` is in `search_path`)

## Quick Start

```sql
-- Generate IDs with prefixes (total length 21 by default)
SELECT nanoid('cus_');    -- cus_V1StGXR8aZ5jdHi6B
SELECT nanoid('ord_');    -- ord_K3JwF9HgNxP2mQrTy
SELECT nanoid('user_');   -- user_9LrfQXpAwB3mHkSt

-- Use in tables
CREATE TABLE customers (
    id SERIAL PRIMARY KEY,
    public_id TEXT NOT NULL UNIQUE DEFAULT nanoid('cus_'),
    name TEXT NOT NULL
);
```

## Why Nanoids

| Feature             | Auto-increment     | UUID (v4)         | Nanoid             |
| ------------------- | ------------------ | ----------------- | ------------------ |
| **Unpredictable**   | No (reveals count) | Yes               | Yes                |
| **Length**          | Variable           | 36 chars          | 21 chars           |
| **Prefixes**        | No                 | No                | Yes (`cus_`, `ord_`) |
| **Copy-paste / UX** | Easy               | Dashes split selection | Single-click select |
| **Custom alphabet** | No                 | No                | Yes (2–255 chars)  |
| **Distributed**     | No                 | Yes               | Yes                |

## Performance

Pure-C fast paths using PostgreSQL's built-in `encode()` and `translate()` give cryptographically uniform generation (zero modulo bias) with minimal PL/pgSQL overhead:

```sql
SELECT count(*) FROM (SELECT nanoid('ord_') FROM generate_series(1, 100000)) t;
-- ~145 ms = ~690,000 IDs/sec (Apple Silicon Docker / PostgreSQL 15-17)
```

| Workload (100,000 IDs) | Throughput |
| --- | --- |
| `nanoid('cus_')` (default Base62) | ~650,000+ IDs/sec |
| `nanoid('tok_', 32, base64url)` | ~700,000+ IDs/sec |
| `nanoid('tx_', 16, hex)` | ~880,000+ IDs/sec |
| `nanoid_sortable('log_')` (Base62) | ~430,000+ IDs/sec |
| `nanoid('ul_', 26, crockford32)` (custom) | ~200,000+ IDs/sec |

- `PARALLEL SAFE` for parallel query execution
- No coordination needed across distributed systems

## Usage

### Basic examples

```sql
-- Default (21 chars, Base62: 0-9A-Za-z)
SELECT nanoid();                    -- V1StGXR8aZ5jdHi6B2myT

-- With prefix (21 chars total)
SELECT nanoid('user_');             -- user_V1StGXR8aZ5jdHi6
SELECT nanoid('ord_');              -- ord_K3JwF9HgNxP2mQrTy

-- Custom size (25 chars total)
SELECT nanoid('cus_', 25);          -- cus_V1StGXR8aZ5jdHi6B2myT

-- Custom alphabet (16 chars total: 3-char prefix + 13 hex chars)
SELECT nanoid('tx_', 16, '0123456789abcdef');  -- tx_a3f9d2c1b8e4f
```

### Production tables

```sql
CREATE TABLE customers (
    id SERIAL PRIMARY KEY,
    public_id TEXT NOT NULL UNIQUE DEFAULT nanoid('cus_'),
    name TEXT NOT NULL,
    CHECK (public_id ~ '^cus_[0-9A-Za-z]{17}$')
);

CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    public_id TEXT NOT NULL UNIQUE DEFAULT nanoid('ord_'),
    customer_id TEXT REFERENCES customers(public_id),
    amount DECIMAL(10,2)
);
```

**Size calculation:** Default size 21 with prefix `cus_` (4 chars) = 17 random characters (~101 bits of entropy in Base62).

**Tips:**
- `UNIQUE` on `public_id` creates a B-tree index automatically — no extra index needed
- `CHECK` constraints with regex are fast and enforce prefix + format invariants

### Batch generation

```sql
WITH batch_ids AS (
    SELECT nanoid('item_') AS id, 'Product ' || i AS name
    FROM generate_series(1, 100000) AS i
)
INSERT INTO products (public_id, name)
SELECT id, name FROM batch_ids;
```

### Parameters

- `prefix` (`text`, default `''`) - String prepended to ID (must not be `NULL`)
- `size` (`int`, default `21`) - Total character length including prefix (must be `> length(prefix)`)
- `alphabet` (`text`, default `'0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'`) - 2–255 symbols (ASCII or UTF-8)
- `additionalBytesFactor` (`float`, default `1.02`) - Rejection-sampling buffer multiplier (`>= 1`)

### Custom alphabets

```sql
-- Hex-only IDs (16 chars total)
SELECT nanoid('tx_', 16, '0123456789abcdef');
-- tx_a3f9d2c1b8e4f

-- Numbers-only (12 chars total — lower entropy, avoid for public tokens)
SELECT nanoid('ref_', 12, '0123456789');
-- ref_84739201

-- URL-safe Base64 (32 chars total)
SELECT nanoid('tok_', 32, '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_');

-- Crockford Base32 (no ambiguous I/L/O/U)
SELECT nanoid('ul_', 26, '0123456789ABCDEFGHJKMNPQRSTVWXYZ');
```

## Time-Sorted IDs (Advanced)

For cases where you need lexicographic time ordering (audit logs, event streams), use `nanoid_sortable()`. This embeds a millisecond Unix timestamp in the ID, which **reveals creation time and business activity patterns**. Use `nanoid()` unless sorting by ID is genuinely needed.

<details>
<summary>Click to expand sortable installation</summary>

```sql
-- Requires nanoid_optimized() from above (or run nanoid.sql for all functions).
CREATE OR REPLACE FUNCTION nanoid_sortable(
    prefix text DEFAULT '',
    size int DEFAULT 21,
    alphabet text DEFAULT '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz',
    additionalBytesFactor float DEFAULT 1.02
)
    RETURNS text
    LANGUAGE plpgsql
    VOLATILE PARALLEL SAFE
    AS $$
DECLARE
    alphabet_len int;
    ts_len int;
    cap bigint;
    temp_ts bigint;
    timestamp_encoded text;
    random_size int;
    random_part text;
    blocks int;
    chunk_bytes int;
    mask int;
    step int;
    i int;
BEGIN
    IF prefix IS NULL THEN
        RAISE EXCEPTION 'The prefix must not be NULL!';
    END IF;
    IF size IS NULL OR size < 1 THEN
        RAISE EXCEPTION 'The size must be defined and greater than 0!';
    END IF;
    IF alphabet IS NULL THEN
        RAISE EXCEPTION 'The alphabet must be between 2 and 255 symbols!';
    END IF;
    alphabet_len := length(alphabet);
    IF alphabet_len < 2 OR alphabet_len > 255 THEN
        RAISE EXCEPTION 'The alphabet must be between 2 and 255 symbols!';
    END IF;
    IF additionalBytesFactor IS NULL OR additionalBytesFactor < 1
       OR additionalBytesFactor = 'NaN'::float OR additionalBytesFactor = 'Infinity'::float THEN
        RAISE EXCEPTION 'The additional bytes factor can''t be less than 1!';
    END IF;

    IF alphabet = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz' THEN
        random_size := size - length(prefix) - 8;
        IF random_size < 1 THEN
            RAISE EXCEPTION 'The size including prefix and timestamp must leave room for random component! Need at least % characters.', length(prefix) + 9;
        END IF;

        temp_ts := GREATEST(0::bigint, floor(extract(epoch from clock_timestamp()) * 1000)::bigint);
        timestamp_encoded :=
            substr(alphabet, ((temp_ts / 3521614606208) % 62)::int + 1, 1) ||
            substr(alphabet, ((temp_ts / 56800235584) % 62)::int + 1, 1) ||
            substr(alphabet, ((temp_ts / 916132832) % 62)::int + 1, 1) ||
            substr(alphabet, ((temp_ts / 14776336) % 62)::int + 1, 1) ||
            substr(alphabet, ((temp_ts / 238328) % 62)::int + 1, 1) ||
            substr(alphabet, ((temp_ts / 3844) % 62)::int + 1, 1) ||
            substr(alphabet, ((temp_ts / 62) % 62)::int + 1, 1) ||
            substr(alphabet, (temp_ts % 62)::int + 1, 1);

        blocks := LEAST(341.0, GREATEST(1.0, ceil(additionalBytesFactor * random_size * 16.0 / 62.0) + 1.0))::int;
        random_part := translate(encode(gen_random_bytes(blocks * 3), 'base64'), E'+/\n', '');
        WHILE length(random_part) < random_size LOOP
            blocks := LEAST(341.0, GREATEST(1.0, ceil(additionalBytesFactor * (random_size - length(random_part)) * 16.0 / 62.0) + 1.0))::int;
            random_part := random_part || translate(encode(gen_random_bytes(blocks * 3), 'base64'), E'+/\n', '');
        END LOOP;

        RETURN prefix || timestamp_encoded || left(random_part, random_size);
    END IF;

    IF (SELECT count(DISTINCT ch) FROM unnest(string_to_array(alphabet, NULL)) AS ch) <> alphabet_len THEN
        RAISE EXCEPTION 'The alphabet for nanoid_sortable must not contain duplicate symbols!';
    END IF;

    ts_len := 1;
    cap := alphabet_len;
    WHILE cap < 218340105584896 LOOP
        cap := cap * alphabet_len;
        ts_len := ts_len + 1;
    END LOOP;

    random_size := size - length(prefix) - ts_len;
    IF random_size < 1 THEN
        RAISE EXCEPTION 'The size including prefix and timestamp must leave room for random component! Need at least % characters.', length(prefix) + ts_len + 1;
    END IF;

    temp_ts := GREATEST(0::bigint, floor(extract(epoch from clock_timestamp()) * 1000)::bigint);
    timestamp_encoded := '';
    FOR i IN 1..ts_len LOOP
        timestamp_encoded := substr(alphabet, (temp_ts % alphabet_len)::int + 1, 1) || timestamp_encoded;
        temp_ts := temp_ts / alphabet_len;
    END LOOP;

    IF alphabet = '0123456789abcdef' OR alphabet = '0123456789ABCDEF' THEN
        IF random_size <= 2048 THEN
            random_part := left(encode(gen_random_bytes((random_size + 1) / 2), 'hex'), random_size);
        ELSE
            random_part := '';
            WHILE length(random_part) < random_size LOOP
                chunk_bytes := LEAST(1024, ((random_size - length(random_part)) + 1) / 2);
                random_part := random_part || encode(gen_random_bytes(chunk_bytes), 'hex');
            END LOOP;
            random_part := left(random_part, random_size);
        END IF;
        IF alphabet = '0123456789ABCDEF' THEN
            random_part := upper(random_part);
        END IF;
    ELSIF alphabet IN (
        '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_',
        '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ-_',
        'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_',
        'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_-',
        '_-0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ',
        '_-0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz',
        '-_0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz',
        '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz_-'
    ) THEN
        IF random_size <= 1364 THEN
            blocks := (random_size + 3) / 4;
            random_part := left(translate(encode(gen_random_bytes(blocks * 3), 'base64'), E'+/\n', '-_'), random_size);
        ELSE
            random_part := '';
            WHILE length(random_part) < random_size LOOP
                blocks := LEAST(341, ((random_size - length(random_part)) + 3) / 4);
                random_part := random_part || translate(encode(gen_random_bytes(blocks * 3), 'base64'), E'+/\n', '-_');
            END LOOP;
            random_part := left(random_part, random_size);
        END IF;
    ELSE
        mask := alphabet_len - 1;
        mask := mask | (mask >> 1);
        mask := mask | (mask >> 2);
        mask := mask | (mask >> 4);
        step := LEAST(1024.0, GREATEST(1.0, ceil(additionalBytesFactor * (mask + 1) * random_size / alphabet_len)))::int;
        random_part := nanoid_optimized(random_size, alphabet, mask, step);
    END IF;

    RETURN prefix || timestamp_encoded || random_part;
END
$$;

CREATE OR REPLACE FUNCTION nanoid_extract_timestamp(
    nanoid_value text,
    prefix_length int DEFAULT 0,
    alphabet text DEFAULT '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
)
    RETURNS timestamptz
    LANGUAGE plpgsql
    IMMUTABLE PARALLEL SAFE
    AS $$
DECLARE
    alphabet_len int;
    ts_len int;
    cap bigint;
    timestamp_encoded text;
    timestamp_ms bigint := 0;
    ch text;
    char_pos int;
    i int;
BEGIN
    IF nanoid_value IS NULL THEN
        RETURN NULL;
    END IF;
    IF prefix_length IS NULL OR prefix_length < 0 THEN
        RAISE EXCEPTION 'The prefix_length must be defined and non-negative!';
    END IF;
    IF alphabet IS NULL THEN
        RAISE EXCEPTION 'The alphabet must be between 2 and 255 symbols!';
    END IF;
    alphabet_len := length(alphabet);
    IF alphabet_len < 2 OR alphabet_len > 255 THEN
        RAISE EXCEPTION 'The alphabet must be between 2 and 255 symbols!';
    END IF;

    IF alphabet = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz' THEN
        ts_len := 8;
    ELSE
        IF (SELECT count(DISTINCT c) FROM unnest(string_to_array(alphabet, NULL)) AS c) <> alphabet_len THEN
            RAISE EXCEPTION 'The alphabet for nanoid_extract_timestamp must not contain duplicate symbols!';
        END IF;
        ts_len := 1;
        cap := alphabet_len;
        WHILE cap < 218340105584896 LOOP
            cap := cap * alphabet_len;
            ts_len := ts_len + 1;
        END LOOP;
    END IF;

    IF length(nanoid_value) < prefix_length + ts_len THEN
        RAISE EXCEPTION 'Invalid nanoid length: expected at least % characters, got %.', prefix_length + ts_len, length(nanoid_value);
    END IF;

    timestamp_encoded := substr(nanoid_value, prefix_length + 1, ts_len);

    FOR i IN 1..ts_len LOOP
        ch := substr(timestamp_encoded, i, 1);
        char_pos := strpos(alphabet, ch);
        IF char_pos = 0 THEN
            RAISE EXCEPTION 'Invalid character in timestamp: %', ch;
        END IF;
        timestamp_ms := timestamp_ms * alphabet_len + (char_pos - 1);
    END LOOP;

    RETURN (
        timestamp 'epoch'
        + ((timestamp_ms / 1000) * interval '1 second')
        + ((timestamp_ms % 1000) * interval '1 millisecond')
    ) AT TIME ZONE 'UTC';
EXCEPTION
    WHEN OTHERS THEN
        RAISE EXCEPTION 'Invalid nanoid format or timestamp extraction failed: %', SQLERRM;
END
$$;
```

</details>

**Usage:**

```sql
-- Time-sorted IDs (4-char prefix + 8-char Base62 timestamp + 9-char random = 21 chars)
SELECT nanoid_sortable('log_');     -- log_0UQzNrIEg13LGTj4c
SELECT nanoid_sortable('evt_');     -- evt_0UQzNrIFutvmf1aSx

-- Extract exact UTC timestamp (returns TIMESTAMPTZ, genuinely IMMUTABLE)
SELECT nanoid_extract_timestamp('log_0UQzNrIEg13LGTj4c', 4);
-- 2024-10-12 11:46:04.054+00

-- Use in tables (COLLATE "C" ensures strict ASCII sort order on any database locale)
CREATE TABLE audit_logs (
    id SERIAL PRIMARY KEY,
    event_id TEXT COLLATE "C" NOT NULL UNIQUE DEFAULT nanoid_sortable('log_'),
    created_at TIMESTAMPTZ GENERATED ALWAYS AS (nanoid_extract_timestamp(event_id, 4)) STORED,
    message TEXT
);
```

**Notes:**
- **Collation:** The default Base62 alphabet is ASCII-ordered (`0-9 < A-Z < a-z`), so `COLLATE "C"` guarantees strict chronological order and faster B-tree comparisons regardless of database locale (in `en_US.UTF-8`, `'a'` and `'A'` interleave). Alternatively, use a single-case alphabet such as Crockford Base32 (`0123456789ABCDEFGHJKMNPQRSTVWXYZ`).
- **Dynamic timestamp width:** Timestamp width adapts automatically to the alphabet to cover 1970–8888+ AD (8 chars for Base62/64, 10 for Base32/36, 12 for Hex, 48 for Binary), so total ID length always matches `size`.
- **Upgrading from v1:** If upgrading an existing database where `nanoid_extract_timestamp` returned `timestamp` (without time zone), run `DROP FUNCTION IF EXISTS nanoid_extract_timestamp(text, int, text);` before applying `nanoid.sql`.

## Development

```bash
# Clone and test with Docker (defaults to PostgreSQL 17; override with PG_VERSION=15)
git clone https://github.com/elitan/postgres-nanoid
cd postgres-nanoid
make up && make test-all  # Start Postgres + run full test suite & benchmarks
make psql                 # Connect interactively
make clean                # Stop container and remove test volume
```
