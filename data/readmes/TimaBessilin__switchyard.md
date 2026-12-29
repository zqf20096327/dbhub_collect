# Switchyard

A visual workspace for designing, simulating, and managing traffic flows.

[**Open the live demo**](https://timabessilin.github.io/switchyard/) | [Watch the 21-second walkthrough](docs/assets/gestures.mp4) | [Download the offline editor](https://github.com/TimaBessilin/switchyard/releases/latest/download/Switchyard.html)

![The routing canvas highlights the path from Atlas Mobile through North America to three offers. The side panel shows how they split the traffic.](docs/assets/editor.png)

## Try the demo

Select a route to highlight its path from the campaign to each offer. The side panel shows how the offers share that route’s traffic. On a [phone](docs/assets/phone.png), tap a card to open the same controls in a drawer.

**Move an offer.** Drag the round handle on **Europe** to **Luma Budget**. Switchyard shows [what would change on both routes](docs/assets/transfer.png) before you confirm. Drag the card itself to rearrange the diagram without changing the routing.

**Keep a share fixed.** Drag the slider to preview a split, or select a percentage and type an exact value. Switchyard divides the remaining traffic evenly among unpinned offers. Select **Simulate** to see the results next to the planned shares on each card.

**Compare two versions.** Use **Save draft** to keep a checkpoint, then try a different split. **Publish** opens a [side-by-side review](docs/assets/review.png) against the last published version. Undo a single move or reopen a checkpoint from **History**.

The demo uses synthetic data. Publishing saves a version in your browser. It sends no traffic and never writes to Keitaro.

The [editor guide](docs/editor.md) covers group selection, keyboard shortcuts, automatic layout, and draft recovery.

## Connect to Keitaro

Import a campaign, select a supported stream, and search the offer catalog. In the [connected editor](docs/assets/keitaro.png), you can adjust offer shares and simulate how visits that match the stream would be distributed. Drafts stay in PostgreSQL until you review and confirm a push to that stream.

Demo drafts stay in the browser. The connected editor works on one stream at a time and doesn’t move offers between streams.

Follow the [Keitaro setup guide](docs/keitaro.md) for Python 3.13, FastAPI, and PostgreSQL. Run the server on a trusted local machine. It has no user authentication.

## Run locally

The standalone editor needs Python 3.9 or later and a modern browser. No packages, database, or API keys are required.

```sh
python3 scripts/demo.py --port 8080
```

Open the URL printed in the terminal. Use the same port next time to return to your saved drafts.

To build the [static site](docs/development.md#static-build) and a self-contained HTML file, run `python3 scripts/build_demo.py`. Open `dist/Switchyard.html` offline or serve `dist/switchyard/`. Some browsers restrict storage for local files.

## Development

Run the editor tests with Node.js 22 or later. For the server tests, use Python 3.13 and uv.

```sh
node --test tests/studio/*.test.js
uv sync --locked
uv run pytest tests/unit -q
```

See [Development and testing](docs/development.md) for the source layout, browser tests, PostgreSQL integration tests, and packaging.

## License

[MIT](LICENSE) © 2026 Tima Bessilin. Third-party dependencies retain their own licenses.
