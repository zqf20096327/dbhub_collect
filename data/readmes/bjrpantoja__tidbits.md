# Tidbits

Little notes, kept safe.

Tidbits is a private journal for small moments: something someone said, a coffee after class, the long way home. It installs on your phone, works offline and syncs through your own Firebase project.

## What it does

- **Quick capture:** log a moment as a note or as a back-and-forth conversation, with a quote, place, time of day and tags.
- **Photos and screenshots:** images are shrunk on your device before upload, which also strips their location data. Long screenshots stay readable.
- **Timeline:** moments grouped by day, with an optional daily reflection and filters by tag, place and channel.
- **Quotes and calendar:** every saved line in one place, and a monthly heatmap of your days.
- **Offline first:** read and write without a connection; changes sync when you're back online.
- **App lock:** an optional 4-digit PIN for each device.
- **Export and import:** download everything as JSON, or bring in a journal you kept as a Gmail draft.

One of the times of day is **Pauwi**, Filipino for "on the way home". Some of the best moments happen then.

## Built with

Vue 3, Pinia, Vue Router and Vite, with Firebase for Google sign-in, the Firestore database and hosting. There is no custom server.

## Run your own copy

You need Node.js 22 (22.22.2 or later), 24 (24.15 or later) or 26 and up, and a free Firebase project.

1. Install the dependencies:

   ```sh
   npm install
   ```

2. In the [Firebase console](https://console.firebase.google.com/), create a project and add a web app. Turn on **Google** under Authentication, and create a **Firestore** database.

3. Copy the example settings and fill them in with your web app's config:

   ```sh
   cp .env.example .env.local
   ```

4. Connect the folder to your project and publish the security rules. Don't skip the rules: they are what keeps each person's journal private.

   ```sh
   npx firebase-tools login
   npx firebase-tools use --add
   npx firebase-tools deploy --only firestore
   ```

5. Start the app:

   ```sh
   npm run dev
   ```

To put it online with Firebase Hosting:

```sh
npm run build
npx firebase-tools deploy --only hosting
```

### Other commands

| Command           | What it does                            |
| ----------------- | --------------------------------------- |
| `npm run preview` | Serve the production build locally      |
| `npm run lint`    | Check the code and fix what it can      |
| `npm run format`  | Format the files in `src/`              |

## Privacy

- Each account's data sits under its own user ID, and [`firestore.rules`](firestore.rules) lets only that account read or write it.
- Entries are **not end-to-end encrypted**. Whoever runs the Firebase project can read them in the Firebase console.
- The PIN is a privacy screen, not encryption. Only a salted hash of it is stored, on the device.
- Signing out doesn't erase the offline copy from the device. On a shared device, clear the site's data too.

## Known limits

- A JSON export can't be imported back in yet.
- There is no text search.
- There are no automated tests.

## How it was made

Designed and directed by Bianca Pantoja, and built with [Claude Code](https://claude.com/claude-code).

## License

[MIT](LICENSE)
