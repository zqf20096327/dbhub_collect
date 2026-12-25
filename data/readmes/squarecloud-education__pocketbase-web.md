<p align="center">
  <a href="https://squarecloud.app/en/templates/pocketbase-web"><img alt="PocketBase on Square Cloud: A whole backend in a single application" src="https://cdn.squarecloud.app/png/github/cover/pocketbase.png" width="100%"></a>
</p>

# Host PocketBase on Square Cloud

Run your own [PocketBase](https://pocketbase.io/) backend online 24/7: a SQLite database, user authentication, file storage, a realtime REST API and an admin dashboard in a single application. Install it from the dashboard with a generated password, or upload the ready-made zip from this repository. No coding needed.

**[Install PocketBase](https://squarecloud.app/en/templates/pocketbase-web)** · [Download project.zip](https://github.com/squarecloud-education/pocketbase-web/releases/latest) · [PocketBase documentation](https://pocketbase.io/docs/)

<table>
<tr>
<td width="33%" valign="top"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/tile/databases-dark.png"><img alt="A database cylinder" src="https://cdn.squarecloud.app/png/github/tile/databases-light.png" width="100%"></picture><br><b>Database</b><br>SQLite, with an admin dashboard to edit it.</td>
<td width="33%" valign="top"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/tile/lock-dark.png"><img alt="A padlock" src="https://cdn.squarecloud.app/png/github/tile/lock-light.png" width="100%"></picture><br><b>Authentication</b><br>User accounts ready for your website or app.</td>
<td width="33%" valign="top"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/tile/streams-dark.png"><img alt="Lines that arrive live" src="https://cdn.squarecloud.app/png/github/tile/streams-light.png" width="100%"></picture><br><b>Files and realtime API</b><br>Storage and a REST API that pushes changes.</td>
</tr>
</table>

| What you need | |
| --- | --- |
| Memory | 512 MB of RAM, the minimum for a website on Square Cloud |
| Plan | [Hobby](https://squarecloud.app/en/pricing) or higher |
| PocketBase version | `0.40.6` |
| Extra services | None: the data lives in SQLite files inside the application |

## Install from the dashboard

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/dashboard-dark.png"><img alt="Pick the template, fill in the form and open your application" src="https://cdn.squarecloud.app/png/github/band/dashboard-light.png" width="100%"></picture></p>

1. Sign up on the [Square Cloud signup page](https://squarecloud.app/en/signup) and choose a [plan](https://squarecloud.app/en/pricing).
2. Open the [PocketBase template](https://squarecloud.app/en/templates/pocketbase-web), choose the name and the subdomain, and type your admin email.
3. Install it. The dashboard generates the admin password and shows it once, at the end of the installation: save it. Then [open PocketBase](#open-the-admin-dashboard).

## Upload the project yourself

### 1. Create your account and choose a plan

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/account-dark.png"><img alt="Your account, the plan and the payment" src="https://cdn.squarecloud.app/png/github/band/account-light.png" width="100%"></picture></p>

Sign up on the [Square Cloud signup page](https://squarecloud.app/en/signup) with your email. Hosting on Square Cloud requires an active plan, and the upload asks for one. PocketBase runs in **512 MB of RAM**: the **Hobby plan** runs it, with room left for other applications. The [pricing page](https://squarecloud.app/en/pricing) compares every plan.

### 2. Download the project

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/download-dark.png"><img alt="From the repository to a ready-made zip" src="https://cdn.squarecloud.app/png/github/band/download-light.png" width="100%"></picture></p>

Download **`project.zip`** from the [latest release](https://github.com/squarecloud-education/pocketbase-web/releases/latest). You don't need to extract it.

### 3. Upload it to Square Cloud

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/upload-dark.png"><img alt="The zip goes up and the application is online" src="https://cdn.squarecloud.app/png/github/band/upload-light.png" width="100%"></picture></p>

1. Open the [new application page](https://squarecloud.app/en/dashboard/new) and drop the `project.zip` there.
2. Check that **Publish with a subdomain** is on and choose a subdomain, for example `my-pocketbase`: your PocketBase will be at `https://my-pocketbase.squareweb.app`.
3. Under **Environment variables**, set your admin account:

   | Variable | Value |
   | --- | --- |
   | `PB_ADMIN_EMAIL` | Your email |
   | `PB_ADMIN_PASSWORD` | A long password (10 characters or more) |

4. Click **Deploy**.

## Open the admin dashboard

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/login-dark.png"><img alt="Your address, your password and your tables" src="https://cdn.squarecloud.app/png/github/band/login-light.png" width="100%"></picture></p>

Open `https://my-pocketbase.squareweb.app/_/`, with your subdomain, and log in with `PB_ADMIN_EMAIL` and `PB_ADMIN_PASSWORD`. From there you can create collections, set API rules and manage users.

The admin account is created only on the first start. On later starts the logs show `failed to create new superuser account: email: Value must be unique`, which is expected. Changing the variables afterwards doesn't change the password: change it in the PocketBase dashboard instead.

## Connect your website or app

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/connect-dark.png"><img alt="Your website calls the API and reads the database" src="https://cdn.squarecloud.app/png/github/band/connect-light.png" width="100%"></picture></p>

Your API is at `https://my-pocketbase.squareweb.app/api/`. Read the [PocketBase documentation](https://pocketbase.io/docs/) to connect your frontend or app with the official JavaScript or Dart SDK.

## Update PocketBase

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/update-dark.png"><img alt="A snapshot, the new version and the application online again" src="https://cdn.squarecloud.app/png/github/band/update-light.png" width="100%"></picture></p>

Your data is in the `pb_data` folder of the application, which is never part of `project.zip`, so an update keeps it.

1. Save a copy of your data: create a backup in the PocketBase dashboard (**Settings > Backups**), or download `pb_data` from the application's files on Square Cloud.
2. Read the [PocketBase changelog](https://github.com/pocketbase/pocketbase/blob/master/CHANGELOG.md): versions before 1.0 can have breaking changes.
3. Replace the `pocketbase` file in the application with the Linux amd64 binary of the new version and restart the application.

## What's inside

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/inside-dark.png"><img alt="The project's files, its settings and its start command" src="https://cdn.squarecloud.app/png/github/band/inside-light.png" width="100%"></picture></p>

- **PocketBase 0.40.6** (`pocketbase`): the official Linux amd64 binary, and its license (`LICENSE.md`).
- `main.go`: a small launcher that the Square Cloud Go runtime runs. It creates the admin account and starts PocketBase on port 80.
- `squarecloud.app`: the [Square Cloud configuration file](https://docs.squarecloud.app/en/getting-started/config-file).

### Build the project from this repository

The `pocketbase` binary is not stored in this repository: it ships inside the release `project.zip`. To build the project yourself, download `pocketbase_0.40.6_linux_amd64.zip` from the [PocketBase 0.40.6 release](https://github.com/pocketbase/pocketbase/releases/tag/v0.40.6) and put the `pocketbase` file next to `main.go`.

## Help and contributing

- Questions about hosting: [Square Cloud support](https://squarecloud.app/en/support) or the [Discord community](https://discord.gg/squarecloudofc).
- A problem in this project: open an issue or a pull request in this repository.
- A security problem: report it in private, as the [vulnerability disclosure policy](https://squarecloud.app/en/legal/disclosure) explains.

More projects ready to host: [Square Cloud Education](https://github.com/squarecloud-education).

## Credits

PocketBase is open source under the [MIT license](https://github.com/pocketbase/pocketbase/blob/master/LICENSE.md). The Square Cloud version is maintained by [@JoaoOtavioS](https://github.com/JoaoOtavioS).

<p align="center">
  <a href="https://squarecloud.app/en/signup"><img alt="Square Cloud: all-in-one cloud hosting. Applications, databases, storage, network and AI in one place" src="https://cdn.squarecloud.app/png/github/cover/footer-en.png" width="100%"></a>
</p>
