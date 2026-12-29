# eightsleep-tidbyt

Show the requested Eight Sleep level and, when available, bedroom air temperature on a 64×32 Tidbyt or Tronbyt. When both zones turn off, the daemon removes its installation so the bedroom clock returns to its normal rotation.

## Get started

Use Node.js 22.9 or newer. The host needs internet access to Eight Sleep and access to the display’s API.

```sh
npm ci
npm test
npm run preview-mock -- unified-cool
test -e .env || install -m 600 examples/.env.example .env
```

The last command keeps an existing `.env`. Set `EIGHTSLEEP_EMAIL` and `EIGHTSLEEP_PASSWORD` in `.env`. Quote values containing a space or `#`. For publishing, add `TIDBYT_DEVICE_ID` and `TIDBYT_API_TOKEN`. All settings and defaults appear in [examples/.env.example](examples/.env.example).

| Command | Behavior |
| --- | --- |
| `npm run probe` | Print the sanitized account, device and per-side temperature responses, including the temperature HTTP status for each side. |
| `npm run room-check` | Wait for one authenticated room update, print the temperature and exit. Only `ROOM_TOKEN` is required. |
| `npm run preview -- [file.webp]` | Save a lossless 64×32 WebP. The default path is `frame.webp`. Standby prints a message, leaves any existing file in place and exits successfully. |
| `npm run preview-mock -- <scenario>` | Save a 640×320 nearest-neighbor PNG under `previews/`. Works offline. Choose `unified-cool`, `unified-heat`, `split-diff`, `split-one-off`, `unified-max` or `no-room`. |
| `npm run push` | Publish once, or delete the installation when both sides are off. |
| `npm run watch` | Poll and log changes locally. |
| `npm start` | Poll and publish visible changes in order. |

## Reading the display

The large signed number and the gauge below it show the requested Eight Sleep level, from −10 to +10. The center tick marks zero. Cool settings fill left in blue and warm settings fill right in amber. The display stays steady as the bed warms or cools.

Sides set to the same level share one number, even when their exact temperatures differ slightly. With different or unknown targets, each setting appears on its physical side. **OFF** marks an inactive side. A question mark with no gauge means the requested level is unknown.

The header shows **EIGHT** on the left and the last reported bedroom air temperature in whole °F on the right. The corner stays blank until a valid reading is available. A missing room reading never triggers standby.

## Bedroom temperature

The default works with just your Eight Sleep login. Set `EIGHTSLEEP_TIMEZONE` to your bedroom’s IANA timezone. While the Pod is active, the bridge looks for the latest timestamped `tempRoomC` reading in the signed-in user's sessions [as used by pyEight](https://github.com/lukas-clarke/eight_sleep/blob/af66cb6c0e45401ced02f067c004ddd02bdd8332/custom_components/eight_sleep/pyEight/user.py#L674-L678). It keeps that reading until a newer one arrives, even between sessions or if a refresh fails. During preheating you may see the temperature from the previous night. The bridge never substitutes a nightly average or mattress reading for room air.

This uses an extra read of the user's `/trends` endpoint, normally once every five minutes while needed. The response can include other sleep data. The bridge keeps only the room sample and its time in memory and excludes the response from probes and logs. After a restart it looks up the latest reading again using sleep dates from yesterday through tomorrow. Set `EIGHTSLEEP_ROOM=false` to skip these requests.

### Optional HomePod mini via Apple TV and Tailscale

Apple Home reads the [HomePod mini temperature sensor](https://support.apple.com/en-ie/guide/homepod/apd8085c1032/homepod). A home automation can send that reading to the bridge over Tailscale. Try one scheduled run to verify that the active hub can reach the address.

1. Verify the bedroom sensor in Apple Home. Connect the bridge host and [Apple TV to the same tailnet](https://tailscale.com/docs/install/appletv). In **Home Settings → Home Hubs & Bridges**, [select the Apple TV as the preferred hub](https://support.apple.com/en-az/102557). A different hub taking over may lose the route.
2. Generate a dedicated token with `openssl rand -hex 32`. Put it in the ignored `.env` as `ROOM_TOKEN`. Keep the Eight Sleep and Tidbyt credentials out of Home. Run `npm run room-check` to listen on `127.0.0.1:8787` without logging into either service. Skip this command if the configured daemon is already running.
3. Check `tailscale serve status` for existing routes. With HTTPS certificates enabled, run `tailscale serve --bg --https=8443 http://127.0.0.1:8787` on an unused port. For a tailnet without certificates, use `tailscale serve --bg --http=8787 http://127.0.0.1:8787` and send only over the [encrypted Tailscale connection](https://tailscale.com/docs/how-to/set-up-https-certificates). Append `/room` to the [Tailscale Serve](https://tailscale.com/docs/reference/tailscale-cli/serve) URL and keep it private. Never use a public address or Funnel.
4. In Apple Home, create a time-based automation a few minutes ahead and choose [Convert to Shortcut](https://support.apple.com/guide/shortcuts/create-a-new-home-automation-apd2a290f633/9.0/ios/26). Add **Get the state of Home**, select the bedroom HomePod’s temperature sensor and read **Current Temperature**. Skip the request if the reading is missing.
5. Add [Get Contents of URL](https://support.apple.com/en-euro/guide/shortcuts/apd58d46713f/ios) with your private Serve URL, method **POST**, and the header `Authorization: Bearer <ROOM_TOKEN>`. Set the request body to **JSON**. Add a single **Number** field using the sensor variable. Match the field to its units, for example `{"temperatureF":68}` or `{"temperatureC":20}`. Send each sample immediately. Freshness starts at receipt.
6. Let the automation fire on the hub. Check that `room-check` reports the expected °F value and exits. A manual run on an iPhone only tests the phone’s route. If the hub cannot deliver, use the same actions in a personal Shortcut on an iPhone or Mac connected to Tailscale.
7. Run `npm run watch` for a dry run or `npm start` to publish. With `ROOM_TOKEN` configured, both commands start the receiver and log `First room sensor update received` when the next valid sample arrives. Leave the token blank to disable the listener.

HomePod updates take priority for 20 minutes by default (`ROOM_MAX_AGE_MS=1200000`). Schedule updates more often than that for continuous coverage. After expiry or restart, Eight Sleep supplies the fallback when available. One-shot `preview` and `push` use the Pod source alone because the HomePod sample lives inside the running watch or daemon process.

## Cloud data and privacy

The client signs in with the OAuth password grant, holds the bearer token in memory, renews it before expiry and retries a rejected bearer once. Set `EIGHTSLEEP_CLIENT_ID` and `EIGHTSLEEP_CLIENT_SECRET` to override the public pyEight application defaults. The adapter uses the unofficial cloud endpoints used by pyEight. [pyEight](https://github.com/lukas-clarke/pyEight)

- Account and device data come from `client-api.8slp.net/v1`. Device selection prefers the account’s current device and falls back to its first listed device.
- Each distinct assigned user gets one read of `app-api.8slp.net/v1/users/{id}/temperature` per poll. `currentLevel` is the user’s target and `currentDeviceLevel` is the current level. In solo mode, both sides can share the same user ID. Each side then prefers its physical readings, including Kelvin activity, current level and target level. A state such as `smart:final` indicates an active schedule in its final stage. An inaccessible partner endpoint (403 or 404) falls back to device telemetry.
- The adapter prefers explicit °F or °C. When only levels exist it interpolates the pyEight calibration table within 55–110°F. For example, raw −77 maps to 64°F and −40 to 72°F. Temperatures inferred from levels are estimates. [Eight Sleep’s temperature scale](https://help.eightsleep.com/en_us/can-i-see-what-the-temperature-is-in-degrees-in-my-app-B1cCYLCpT)
- Polls run every 60 seconds by default. Each request has a 10-second deadline. `POLL_MS` and `TIMEOUT_MS` override those values. `EIGHTSLEEP_TIMEZONE` sets the IANA timezone for daemon and watch timestamps (default UTC).
- Probe shows recognized response branches and thermal telemetry, including known schedule stages and Kelvin activity. It masks private values, opaque map keys and unfamiliar fields. Probe output can include presence and sleep-stage telemetry. Push output and watch and daemon logs omit these fields. Errors report the operation and HTTP status without echoing upstream bodies, URLs or credentials.
- A failed read or an unknown side power state leaves the last installation in place. An explicitly unassigned side can be shown as off. Successful standby deletion accepts HTTP 404. Explicit pushes always send an update. The daemon deduplicates rendered pixels and retries after uncertain delivery.
- The default installation ID is `eightsleep` with background publishing enabled. Give this daemon its own installation ID because standby deletes that installation. The push and delete endpoints are documented in the [Tidbyt API reference](https://api.tidbyt.com/swagger.json). A custom `TIDBYT_API_BASE` can point to a trusted Tronbyt endpoint. HTTPS is supported anywhere. Plain HTTP accepts private, loopback or link-local IPs, shared-address-space IPs, localhost and .local names. Use it only on a trusted network because it carries the display token in cleartext.

## systemd

The included unit runs as the dedicated `eightsleep-tidbyt` user from `/opt/eightsleep-tidbyt`. For a new installation, create that system user and a matching group, place the checkout at that path, and run `npm ci --omit=dev` there. Keep the program and dependencies root-owned and readable by the service. Install the configured environment file from a separate directory. Use a system-wide Node on the service PATH, outside home directories.

```sh
sudo install -m 640 -o root -g eightsleep-tidbyt .env /opt/eightsleep-tidbyt/.env
sudo install -m 644 eightsleep-tidbyt.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now eightsleep-tidbyt
journalctl -u eightsleep-tidbyt -f
```

The unit uses a read-only system filesystem, private temporary storage, a restricted device namespace and an empty capability set. SIGTERM and SIGINT cancel active requests and wake the polling timer.

## License

[MIT](LICENSE). The temperature calibration table and public application defaults come from pyEight. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
