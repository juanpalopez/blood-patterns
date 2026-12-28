# Rules for writing Blood

Verified with Blood 0.0.25. Blood changes often: trust `blood guide` and the compiler over this file and over your memory. Reasons and sources are in the `PATTERNS.md` this file came from.

## Work loop

1. Read the pinned Blood version, then `blood guide` and `blood guide std`. Do not guess syntax or `std` names; use `blood map --sig 'std.text.*'`.
2. Search before writing a helper: `blood pkg search <query>`.
3. Run `blood test` while editing. Finish with `blood check`, `blood lint` and `blood test`.
4. Report what you ran. Do not claim a speed or platform you did not measure.

## Design

- Keep parsing and rules in functions with no `needs`. Give pure packages `caps: []`.
- Put an outside dependency behind a small `service` named for what the code needs. Use the `std.sys` services as they are.
- Add retries, logging or limits with a layer that wraps the same service.
- Call `provide` with live services only in `main`. Turn failures into stderr text and an exit code there.
- Use an enum with data instead of several booleans. Change state in one pure `step` function.

## Failures and input

- Give each package a small error enum. Convert outside errors where they enter.
- Name the variants in `catch`. Pass the rest on with `_ => ?`. Never drop an error with `catch { _ => .. }`.
- Check size, count and depth of outside input before allocating or recursing. Name the limits.
- Indexing and integer arithmetic trap. Use `get_view` and checked or saturating operations on outside values.
- Use `std.SecureMap` for keys that an outsider controls.

## Ownership and cleanup

- Borrow to read, take `move` to keep, and clone where a value enters storage.
- Leave early with `let .Some(x) = value else { .. }`.
- Write `defer` right after acquiring. Use `errdefer` for cleanup after a failure.
- Replace files by writing a temporary file and renaming it.
- Before an external effect that cannot be undone, save the intent and an idempotency key.

## Concurrency and speed

- Use `par_map` for independent work and `scope(max_concurrency = N)` for mixed tasks.
- Measure before tuning. Keep the simple version in the tests and compare. Protect a proven hot path with `@budget(max_heap_allocs: 0)` in a test.

## Tests

- Use `std.sys.MemFs`, `Clock.Fixed`, `std.tasks.SimClock` and `Stdio.Capture` instead of the real machine.
- Wrap a fake so one step fails, and assert what is left behind.
- Add a seeded property test for every parser, codec and state machine.
