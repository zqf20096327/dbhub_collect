<div align="center">

<img src="public/favicon.svg" alt="" width="72" />

# cf-desk

**Live chat, a shared inbox and a help center, on your own Cloudflare account.**

[![Deploy to Cloudflare](https://deploy.workers.cloudflare.com/button)](https://deploy.workers.cloudflare.com/?url=https://github.com/itsianhq/cf-desk)

[Features](#features) · [Screenshots](#screenshots) · [Deploy](#deploy) · [Guide](docs/guide.md) · [Development](docs/development.md)

</div>

<br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/shared-inbox-dark.webp" />
  <img src="docs/images/shared-inbox-light.webp" alt="The shared inbox with an open conversation" />
</picture>

<br />

## Features

| Feature             | What you get                                                          |
| ------------------- | --------------------------------------------------------------------- |
| **Chat widget**     | One 14 KB script tag that works on any website                        |
| **Shared inbox**    | Live messages, typing, online dots, assignment and private notes      |
| **Help center**     | Articles your visitors can search, in the widget or on their own page |
| **Optional AI**     | Drafts replies or answers visitors, and hands over to your team       |
| **Several sites**   | One install for all your websites, each with its own look             |
| **Your own domain** | Serve the script from a different domain than your dashboard          |
| **Signed-in users** | Customers keep their conversations on every device                    |

## Screenshots

### Chat widget

<img src="docs/images/chat-widget.webp" alt="The chat widget: its start page, and a conversation" />

<br />

### Contacts

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/contacts-dark.webp" />
  <img src="docs/images/contacts-light.webp" alt="The contact list, with a dot for who is online" />
</picture>

<br />

### Article editor

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/editor-dark.webp" />
  <img src="docs/images/editor-light.webp" alt="Writing a help article in Markdown" />
</picture>

<br />

### Help center

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/help-dark.webp" />
  <img src="docs/images/help-light.webp" alt="The public help center" />
</picture>

<br />

## Deploy

You need a Postgres database that Cloudflare can reach, for example from Neon, Supabase or PlanetScale.

1. **Press the deploy button** at the top. It asks for your database and an `APP_SECRET`, which `openssl rand -hex 32` makes.
2. **Open the address you get within an hour** and create your account. The tables are created for you.
3. **Turn off Hyperdrive caching.** The button leaves it on, and an inbox should never show old data. It's [one command](docs/guide.md#turn-off-hyperdrive-caching).
4. **Add the script to your website.** Copy it from **Settings → Sites and widget**.

New versions update the database by themselves.

## Documentation

- [**Guide**](docs/guide.md): custom script domain, signed-in users, AI, email, and deploying by hand
- [**Development**](docs/development.md): run it locally, and how the code fits together

## Built with

TanStack Start, Drizzle, Postgres through Hyperdrive, Durable Objects, Workers AI, Better Auth, Base UI and Tailwind CSS.

## Support

If cf-desk is useful to you, you can buy me a coffee.

[![Support me on Ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/ianhq)

## License

[MIT](LICENSE)
