# In-Depth

Open-source, first-principles interactive guides for computer science and systems engineering, hosted at [in-depth.vedgupta.in](https://in-depth.vedgupta.in/).

The **In-Depth Engineering Series** pairs long-form technical explanations with hands-on practice directly in the browser - 741 topics, 78 from-scratch guided builds, and 56 challenges across four interconnected curricula. Every course is completely static and client-side (no sign-up or backend required), featuring interactive visualizers and simulators, prerequisite roadmaps, incident and problem-solving challenges, spaced-repetition study hubs, and real browser-native runtimes including [@innovatorved/code-lab](https://github.com/innovatorved/code-lab) (Node.js/JS and C++20 WASM), SQLite 3, PostgreSQL 18 (PGlite), and a browser Linux environment.

## Courses

- [System Design](https://in-depth.vedgupta.in/system-design/) - 201 topics, 20 builds, 12 incident challenges, and architecture simulators covering distributed systems, storage engines, consensus, and high-scale design.
- [Data Structures & Algorithms](https://in-depth.vedgupta.in/dsa/) - 180 topics, 22 builds, 12 challenges, step-by-step visualizers, KaTeX proofs, and C++20/JS coding labs.
- [SQL & Database Internals](https://in-depth.vedgupta.in/sql/) - 180 topics, 18 builds, 12 challenges, B+Tree and MVCC internals, SQLite WASM playground, and PostgreSQL 18 (PGlite) labs.
- [Command Line](https://in-depth.vedgupta.in/cmdline/) - 180 topics, 18 builds, 20 challenges, POSIX shell traces, process mechanics, and a browser Linux environment.

## Repository Layout

```text
portal/     Root landing page and 404 page
courses/    Course content, simulators, and assets (system-design, dsa, sql, cmdline)
shared/     Shared client scripts, styles, design tokens, and vendored runtimes
tools/      Static site generator, asset stamping, search index, and validation scripts
tests/      Test suites
dist/       Build output (generated)
```

## License

Code and tooling are licensed under the [MIT License](LICENSE). Educational prose and diagrams are licensed under [CC BY 4.0](LICENSE).
