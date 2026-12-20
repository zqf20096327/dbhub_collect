# Wayfare Starter Kit

![Wayfare Starter Kit: the website, the admin console and the mobile app](.github/social-preview.png)

The small set of files you need to follow **Wayfare from Scratch**, the free course where we build a full-stack flight booking platform from an empty folder: a NestJS API gateway with private microservices on RabbitMQ, PostgreSQL and Redis, a Next.js website, a Next.js admin console and an Expo mobile app, typed end to end.

Everything in the course is typed live, except what a keyboard cannot make: icons, app images, and one long design file exported from the design. Those files live here.

## Watch the course

[![Part 1: Build a Full-Stack Flight Booking Platform from Scratch](.github/course-part-1.jpg)](https://youtu.be/XFHbvpIdxDs)

**[▶ Part 1 on YouTube: Build a Full-Stack Flight Booking Platform from Scratch (NestJS Microservices API)](https://youtu.be/XFHbvpIdxDs)**

## Links

| | |
| --- | --- |
| ▶️ **Part 1 on YouTube** | [youtu.be/XFHbvpIdxDs](https://youtu.be/XFHbvpIdxDs) |
| 📺 **The channel** | [youtube.com/@reactjsBD](https://www.youtube.com/@reactjsBD) |
| 🌐 **Live website** | [wayfare.reactbd.com](https://wayfare.reactbd.com) |
| 🛠 **Live admin console** | [admin.wayfare.reactbd.com](https://admin.wayfare.reactbd.com) |
| 🛒 **Complete source code** (website, admin console, NestJS API and the Expo app) | [buymeacoffee.com/reactbd/e/602492](https://buymeacoffee.com/reactbd/e/602492) |

The starter kit and the source code are two different things. The kit (this repo, free) is only the files you cannot type. The source code is the finished project, there to compare your code with mine when something does not match.

## How to use it

1. Download this repo: **Code → Download ZIP**, or

   ```bash
   git clone https://github.com/noorjsdivs/wayfare-starter-kits.git
   ```

2. Keep it **next to** your project folder, not inside it. It is not the project, and you never open the project from it.
3. When a part needs one of these files, the screen says **"From the starter kit"** and shows its path. Copy the file into your project at that same path. Every file here already sits at the path it belongs to in the project.

```text
wayfare-starter-kits/
├── .env.example                       the env template, names only (check yours against it)
├── apps/
│   ├── web/src/app/favicon.ico        the website's icon
│   ├── admin/src/app/favicon.ico      the admin console's icon
│   └── mobile/assets/                 the app's icons and splash image
│       ├── expo.icon/                 the layered iOS icon (icon.json + its two layers)
│       └── images/
│           ├── icon.png               app icon, 1024 × 1024
│           ├── android-icon-foreground.png
│           ├── android-icon-background.png
│           ├── android-icon-monochrome.png
│           ├── splash-icon-ink.png    splash screen image
│           └── favicon.png            the app's web favicon
└── docs/design/mobile-tokens.json     the app's design tokens: colour, type, radius, shadow, spacing, motion
```

| File | Used in the course |
| --- | --- |
| `docs/design/mobile-tokens.json` | **Design tokens**: copied beside the web token file; the app phase builds on its output |
| `apps/web/src/app/favicon.ico`, `apps/admin/src/app/favicon.ico` | when each site starts |
| `apps/mobile/assets/**` | the app phase, when `app.json` points at its icons and splash image |
| `.env.example` | **The machine**: we write the real one together, line by line; this copy lets you check every name |

### What is not in the kit

- **The source code.** That is the separate download above.
- **Fonts.** Both sites use Outfit through `next/font`, which downloads it at build time and serves it from your own address. The app uses the `@expo-google-fonts/outfit` package. Nothing to copy.
- **Any secret.** `.env.example` has names only, every value blank. Your real `.env` never goes into git, a chat or a video.

## What you need

| Tool | Version | Get it |
| --- | --- | --- |
| Node.js | 24.11 or newer | [nodejs.org/en/download](https://nodejs.org/en/download) |
| pnpm | 11 (through Corepack) | [pnpm.io/installation](https://pnpm.io/installation) |
| Docker Desktop | current | [docker.com/products/docker-desktop](https://www.docker.com/products/docker-desktop/) |
| VS Code | current | [code.visualstudio.com](https://code.visualstudio.com/) |

Postgres, Redis, RabbitMQ and Mailpit all run locally in Docker, so no cloud account is needed to follow along.

### Optional accounts

Each one switches on one feature. With its keys empty, the app still runs and says plainly that the feature is off.

| Feature | Keys in `.env` | Where to get them |
| --- | --- | --- |
| Live help chat | `ANTHROPIC_API_KEY` | [platform.claude.com/settings/keys](https://platform.claude.com/settings/keys) |
| Media library | `IMAGEKIT_PUBLIC_KEY`, `IMAGEKIT_PRIVATE_KEY`, `IMAGEKIT_URL_ENDPOINT` | [ImageKit → Developer options → API keys](https://imagekit.io/dashboard/developer/api-keys) |
| Payments (test mode) | `STRIPE_SECRET_KEY`, `NEXT_PUBLIC_STRIPE_PUBLISHABLE_KEY` | [Stripe test API keys](https://dashboard.stripe.com/test/apikeys) |
| Payment webhooks | `STRIPE_WEBHOOK_SECRET` | [the Stripe CLI](https://docs.stripe.com/stripe-cli) (`stripe listen` prints it) |
| Agency plans | `STRIPE_PRICE_PRO`, `STRIPE_PRICE_ENTERPRISE` | [Stripe test products](https://dashboard.stripe.com/test/products) |
| Phone sign-in | `FIREBASE_PROJECT_ID`, `FIREBASE_API_KEY` | [Firebase console](https://console.firebase.google.com/) |
| Google sign-in | `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET` | [Google Cloud → Credentials](https://console.cloud.google.com/apis/credentials) |
| Facebook sign-in | `FACEBOOK_APP_ID`, `FACEBOOK_APP_SECRET` | [Meta for Developers → Apps](https://developers.facebook.com/apps/) |

Use **test** keys only while you follow the course.

## License

MIT, see [LICENSE](LICENSE). This covers the files in this kit only. The complete Wayfare source code is sold separately under its own license.
