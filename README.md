# Blood patterns

<p align="center"><img src="docs/cover.jpg" alt="Blood Patterns: Reusable Patterns for AI Coding Agents, by Juan Pablo L. and Claude. Book-style cover with an engraving of a bat in flight." width="360"></p>

Reusable patterns for writing [Blood](https://blood-lang.org/), drawn from 27 open-source projects that are popular on GitHub or ranked highly by [BloodPulse](https://bloodpulse.dev) and written for AI coding agents and the people who review their work.

- [PATTERNS.md](PATTERNS.md): the 16 patterns, with when to skip each one and links to real code.
- [AGENTS.md](AGENTS.md): the same advice as short rules. Copy it into a Blood project.
- [examples/](examples/): a small package that shows most of the patterns, with tests.
- [EVIDENCE.md](EVIDENCE.md): which projects were read, how they were chosen, and the limits of the counts.

## Run the examples

With Blood 0.0.25 and Clang 16 or newer:

```sh
cd examples
blood check
blood test
```

`blood lint` reports six `unwired_export` warnings. Those functions are there to be read and tested, so `main` does not call them.

Blood is pre-alpha. Check the rules against `blood guide` when you change version.

## License

[MIT](LICENSE). The linked projects have their own licenses. No code was copied from them.
