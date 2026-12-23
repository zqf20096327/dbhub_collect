# 🌸 Crochet Business Calculator

Work out what each crochet piece really costs and what to sell it for.

### https://crochet-calculator-gamma.vercel.app/

## Features

- Cost breakdown for yarn, materials, labour, packaging, and overhead
- Suggested selling prices with profit margins
- Sign in and save calculations to your account
- My records page with search, breakdowns, and CSV export
- Dark mode and draft saving between pages

## Tech

- HTML, CSS, and vanilla JavaScript (no build step)
- Supabase for authentication and Postgres database
- Hosted on Vercel or GitHub Pages

## Setup

1. Create a Supabase project and run `Backend/supabase/schema.sql` in the SQL Editor.
2. Add your project URL and anon key to `Frontend/js/config.js`.
3. Run the site locally:

   ```bash
   cd Frontend
   python -m http.server 8000
   ```

4. Open `http://localhost:8000/`.

## Tests

```bash
npm test
```

## Project structure

```
Frontend/   the website (deployed)
Backend/    database schema
tests/      calculation tests
```

## Developed by
ansh23coder - https://github.com/ansh23coder

## License
Non-commercial license. See [LICENSE](LICENSE). For commercial use, contact ansh23coder.
