# Blood patterns

Sixteen patterns taken from 27 Blood projects that are popular on GitHub or ranked highly by BloodPulse. Each has a rule, when to skip it, how common it was, and links to real code at a fixed commit. "8 of 27" means the text of 8 of the 27 projects matched; [EVIDENCE.md](EVIDENCE.md) explains what that can and cannot show.

Code in [examples/](examples/) was written for this repo. It passes `blood check` and `blood test` on Blood 0.0.25.

1. [Keep the core pure and grant capabilities at the edge](#1-keep-the-core-pure-and-grant-capabilities-at-the-edge)
2. [Put each outside dependency behind a small service](#2-put-each-outside-dependency-behind-a-small-service)
3. [Add behaviour by wrapping a layer](#3-add-behaviour-by-wrapping-a-layer)
4. [Wire services once, at the root](#4-wire-services-once-at-the-root)
5. [Name every failure, and translate it at the boundary](#5-name-every-failure-and-translate-it-at-the-boundary)
6. [Bound every input before doing work on it](#6-bound-every-input-before-doing-work-on-it)
7. [Make bad states impossible to write down](#7-make-bad-states-impossible-to-write-down)
8. [Leave early with `let .. else`](#8-leave-early-with-let--else)
9. [Borrow to read, move to keep, clone on purpose](#9-borrow-to-read-move-to-keep-clone-on-purpose)
10. [Release on the line after you acquire](#10-release-on-the-line-after-you-acquire)
11. [Record intent before an external effect](#11-record-intent-before-an-external-effect)
12. [Keep concurrency inside a scope and bounded](#12-keep-concurrency-inside-a-scope-and-bounded)
13. [Test with fakes, then inject the failure](#13-test-with-fakes-then-inject-the-failure)
14. [State a property, not only examples](#14-state-a-property-not-only-examples)
15. [Check fast code against simple code](#15-check-fast-code-against-simple-code)
16. [Hold hot paths to an allocation budget](#16-hold-hot-paths-to-an-allocation-budget)

## 1. Keep the core pure and grant capabilities at the edge

Put parsing, rules and state changes in functions with no `needs`. Give pure packages `caps: []`, so the compiler rejects a file or network call that slips in. Read input before the core and write output after it.

**Skip it when:** You need a one-file script. The split pays off once there is logic worth testing.

**How common:** Explicit capability lists: 17 of 27. At least one `caps: []` package: 11 of 27, including 7 of the 12 that BloodPulse ranks highest.

**Example:** [`order.blood`](examples/src/order.blood)

**Seen in:**

- [adonm/blood-bm25: `package.blood`](https://github.com/adonm/blood-bm25/blob/48d41c2d009e4bb7f59224abda11af0fd1e08025/package.blood#L7)
- [G-man3207/Hemoglobin: `engine/package.blood`](https://github.com/G-man3207/Hemoglobin/blob/f46ca184fc7258aead7c8a0c052d44f82b6286fc/engine/package.blood#L1)
- [G-man3207/Hemoglobin: `engine/page/protocol.blood`](https://github.com/G-man3207/Hemoglobin/blob/f46ca184fc7258aead7c8a0c052d44f82b6286fc/engine/page/protocol.blood#L1)

## 2. Put each outside dependency behind a small service

Declare a `service` in your own terms, such as `Outbox` or `Store`. Implement it with one live `layer`, and require it with `needs`. Do not pass clients through every call.

**Skip it when:** `std.sys.Fs`, `Clock`, `Net` or `Process` already fits. Use the standard service and do not wrap it.

**How common:** Own services: 12 of 27. Own layers: 14 of 27.

**Example:** [`notify.blood`](examples/src/notify.blood)

**Seen in:**

- [danieljvdm/dracula: `agent/contracts.blood`](https://github.com/danieljvdm/dracula/blob/8407c638d6681b59e8cb1a14a8643e01f18ed2ee/agent/contracts.blood#L41)
- [danieljvdm/dracula: `agent/store.blood`](https://github.com/danieljvdm/dracula/blob/8407c638d6681b59e8cb1a14a8643e01f18ed2ee/agent/store.blood#L40)
- [jamesward/blood-jwt: `jwks.blood`](https://github.com/jamesward/blood-jwt/blob/9e184c78558f4aae3a2557bea97babc300c7ca32/jwks.blood#L26)
- [Dafenxz0/blooddesk: `src/platform.blood`](https://github.com/Dafenxz0/blooddesk/blob/185b02cfec562c76ac91b0e16decbe790088a478/src/platform.blood#L97)

## 3. Add behaviour by wrapping a layer

A layer that both provides and needs the same service can retry, log, count or override, then hand the rest on. In a wrapper, `..` forwards the operations you did not write.

**Skip it when:** The behaviour belongs to one call site. A plain function is clearer.

**How common:** Seen by reading, not counted: BloodDB, Bandage and btorrent.

**Example:** [`notify.blood`](examples/src/notify.blood)

**Seen in:**

- [anveld-dev/bandage: `src/source.blood`](https://github.com/anveld-dev/bandage/blob/5b39fad9763e81e5dd3c7df2da5a8c84b347aed5/src/source.blood#L130)
- [0xkernveil/BloodDB: `src/fault_tests.blood`](https://github.com/0xkernveil/BloodDB/blob/341635f144fa0049bc76859ac5d7e3eca64678c3/src/fault_tests.blood#L26)
- [nexxeln/btorrent: `disk/removed_files_tests.blood`](https://github.com/nexxeln/btorrent/blob/15343619d978466ff64d57cf01083bf25bb9cf0c/disk/removed_files_tests.blood#L373)

## 4. Wire services once, at the root

`main` provides live services, and tests provide fakes. `main` is also where typed failures become a message on stderr and an exit code. Return `u8` from `main`; do not exit from deeper code.

**Skip it when:** You are writing a library. Leave the services in `needs` so the caller chooses.

**How common:** `main() -> u8`: 17 of 27. Many of the others are libraries.

**Example:** [`main.blood`](examples/src/main.blood)

**Seen in:**

- [0xkernveil/BloodDB: `src/main.blood`](https://github.com/0xkernveil/BloodDB/blob/341635f144fa0049bc76859ac5d7e3eca64678c3/src/main.blood#L181)
- [butttons/dora: `src/main.blood`](https://github.com/butttons/dora/blob/786b94ac60ed0dfaa9f0523cc8d4c9fc6a577e43/src/main.blood#L408)

## 5. Name every failure, and translate it at the boundary

Give a package a small error enum whose cases a caller can act on. Convert outside errors to it where they enter. In `catch`, name the variants you expect and pass the rest on with `_ => ?`.

**Watch out:** Never use `catch { _ => .. }` to quiet the compiler. It also hides failures added later.

**How common:** Named catches: 23 of 27. Catch-all arms also appear in 12 of 27. Some of those translate the error and some drop it, so popular code is not a safe guide here.

**Example:** [`order.blood`](examples/src/order.blood)

**Seen in:**

- [danieljvdm/dracula: `agent/contracts.blood`](https://github.com/danieljvdm/dracula/blob/8407c638d6681b59e8cb1a14a8643e01f18ed2ee/agent/contracts.blood#L32)
- [danieljvdm/dracula: `agent/store.blood`](https://github.com/danieljvdm/dracula/blob/8407c638d6681b59e8cb1a14a8643e01f18ed2ee/agent/store.blood#L31)
- [Heman10x-NGU/llama.blood: `server/request.blood`](https://github.com/Heman10x-NGU/llama.blood/blob/43d65dd4480de96d230c98014667d6a70b69ea11/server/request.blood#L51)

## 6. Bound every input before doing work on it

Name limits as `MAX_*` constants or a `Limits` struct with defaults. Check size, count and depth before allocating or recursing. Use `std.SecureMap` for keys an outsider controls. Out-of-range indexing and integer overflow trap and end the process, so check values from outside first.

**Skip it when:** The data was built by your own code and is already bounded.

**How common:** `MAX_*` constants: 21 of 27. `Limits` structs: 7 of 27.

**Example:** [`order.blood`](examples/src/order.blood)

**Seen in:**

- [nexxeln/btorrent: `codec/bencode.blood`](https://github.com/nexxeln/btorrent/blob/15343619d978466ff64d57cf01083bf25bb9cf0c/codec/bencode.blood#L9)
- [0xkernveil/BloodDB: `src/get_many.blood`](https://github.com/0xkernveil/BloodDB/blob/341635f144fa0049bc76859ac5d7e3eca64678c3/src/get_many.blood#L3)
- [adonm/blood-woff: `woff2.blood`](https://github.com/adonm/blood-woff/blob/f8422ae839096a111fcd395505841a76b49c1909/woff2.blood#L8)
- [jamesward/blood-jwt: `jws.blood`](https://github.com/jamesward/blood-jwt/blob/9e184c78558f4aae3a2557bea97babc300c7ca32/jws.blood#L224)
- [context-dot-dev/blood-browser: `pkg/html/tree.blood`](https://github.com/context-dot-dev/blood-browser/blob/658e97f65d88883c766573f0af973c47211acc61/pkg/html/tree.blood#L26)
- [danieljvdm/dracula: `agent/types.blood`](https://github.com/danieljvdm/dracula/blob/8407c638d6681b59e8cb1a14a8643e01f18ed2ee/agent/types.blood#L22)

## 7. Make bad states impossible to write down

Use one enum with data in its cases instead of several booleans. Move between states with one pure `step` function that fails on an invalid move. Match every case, so that a new one is a compile error.

**Skip it when:** The flags really are independent.

**How common:** Enums: 26 of 27. The explicit `step` form was seen by reading BloodDesk and is less common.

**Example:** [`job.blood`](examples/src/job.blood)

**Seen in:**

- [Dafenxz0/blooddesk: `src/session.blood`](https://github.com/Dafenxz0/blooddesk/blob/185b02cfec562c76ac91b0e16decbe790088a478/src/session.blood#L84)
- [danieljvdm/dracula: `agent/types.blood`](https://github.com/danieljvdm/dracula/blob/8407c638d6681b59e8cb1a14a8643e01f18ed2ee/agent/types.blood#L56)

## 8. Leave early with `let .. else`

Take the missing or invalid case out first, then continue at the same indent. Use `if x is .Some(v)` when only one case needs work.

**Skip it when:** Several cases need different handling. Use `match`.

**How common:** `let .. else`: 25 of 27. `if .. is`: 27 of 27.

**Example:** [`order.blood`](examples/src/order.blood)

**Seen in:**

- [Heman10x-NGU/llama.blood: `server/request.blood`](https://github.com/Heman10x-NGU/llama.blood/blob/43d65dd4480de96d230c98014667d6a70b69ea11/server/request.blood#L64)
- [danieljvdm/dracula: `agent/tools.blood`](https://github.com/danieljvdm/dracula/blob/8407c638d6681b59e8cb1a14a8643e01f18ed2ee/agent/tools.blood#L64)

## 9. Borrow to read, move to keep, clone on purpose

Plain parameters borrow. Take `move` when the function keeps the value. Use `get_view` for a look, and `std.mem.take` or `replace` to move a value out of a field. Clone where a value enters storage, not inside a loop to satisfy the checker.

**Watch out:** A clone of a short string on a cold path is fine.

**How common:** `std.mem.take` or `replace`: 19 of 27.

**Example:** [`order.blood`](examples/src/order.blood)

**Seen in:**

- [danieljvdm/dracula: `agent/tools.blood`](https://github.com/danieljvdm/dracula/blob/8407c638d6681b59e8cb1a14a8643e01f18ed2ee/agent/tools.blood#L58)
- [G-man3207/Hemoglobin: `AGENTS.md`](https://github.com/G-man3207/Hemoglobin/blob/f46ca184fc7258aead7c8a0c052d44f82b6286fc/AGENTS.md#L51)

## 10. Release on the line after you acquire

Write `defer` straight after opening. Use `errdefer` for cleanup that only a failure needs, such as removing a temporary file or rolling back. To replace a file, write a temporary one and rename it.

**Watch out:** A trap skips `defer`, so do not rely on it for crash recovery.

**How common:** `defer`: 18 of 27. `errdefer`: 5 of 27. Packages with no I/O rarely need either.

**Example:** [`save.blood`](examples/src/save.blood)

**Seen in:**

- [0xkernveil/BloodDB: `src/archive.blood`](https://github.com/0xkernveil/BloodDB/blob/341635f144fa0049bc76859ac5d7e3eca64678c3/src/archive.blood#L28)
- [danieljvdm/dracula: `native/sqlite/sqlite.blood`](https://github.com/danieljvdm/dracula/blob/8407c638d6681b59e8cb1a14a8643e01f18ed2ee/native/sqlite/sqlite.blood#L78)
- [nexxeln/btorrent: `harness/net.blood`](https://github.com/nexxeln/btorrent/blob/15343619d978466ff64d57cf01083bf25bb9cf0c/harness/net.blood#L208)

## 11. Record intent before an external effect

Before a call you cannot take back, save what you are about to do with an idempotency key. After a crash, a call with no recorded result is unknown. Retry it only if it is read-only or idempotent.

**Skip it when:** The effect is local, or harmless to repeat.

**How common:** Read closely in Dracula only. It is here because it suits agent tools, not because it is common.

**Seen in:**

- [danieljvdm/dracula: `agent/engine.blood`](https://github.com/danieljvdm/dracula/blob/8407c638d6681b59e8cb1a14a8643e01f18ed2ee/agent/engine.blood#L116)
- [danieljvdm/dracula: `agent/engine.blood`](https://github.com/danieljvdm/dracula/blob/8407c638d6681b59e8cb1a14a8643e01f18ed2ee/agent/engine.blood#L61)
- [danieljvdm/dracula: `AGENTS.md`](https://github.com/danieljvdm/dracula/blob/8407c638d6681b59e8cb1a14a8643e01f18ed2ee/AGENTS.md#L3)

## 12. Keep concurrency inside a scope and bounded

Use `par_map` for independent work, since it keeps input order. Use `scope(max_concurrency = N)` with `fork` when tasks differ. Share read-only data by borrowing.

**Skip it when:** The work is small. Threads cost more than they save.

**How common:** `scope`, `par_map` or `par_for`: 15 of 27.

**Example:** [`sum.blood`](examples/src/sum.blood)

**Seen in:**

- [context-dot-dev/blood-browser: `pkg/app/decode_images.blood`](https://github.com/context-dot-dev/blood-browser/blob/658e97f65d88883c766573f0af973c47211acc61/pkg/app/decode_images.blood#L17)
- [butttons/dora: `src/index/scan.blood`](https://github.com/butttons/dora/blob/786b94ac60ed0dfaa9f0523cc8d4c9fc6a577e43/src/index/scan.blood#L185)
- [danieljvdm/dracula: `agent/tools.blood`](https://github.com/danieljvdm/dracula/blob/8407c638d6681b59e8cb1a14a8643e01f18ed2ee/agent/tools.blood#L87)

## 13. Test with fakes, then inject the failure

Provide `MemFs`, `Clock.Fixed`, `SimClock` or `Stdio.Capture` instead of touching the machine. Then wrap the fake so that one step fails, and assert what is left behind.

**Skip it when:** You are testing the live adapter itself. Give it a small separate test.

**How common:** In-memory or fixed standard fakes in tests: 14 of 27. Own layers in tests: 9 of 27.

**Example:** [`patterns_tests.blood`](examples/src/patterns_tests.blood)

**Seen in:**

- [0xkernveil/BloodDB: `src/fault_tests.blood`](https://github.com/0xkernveil/BloodDB/blob/341635f144fa0049bc76859ac5d7e3eca64678c3/src/fault_tests.blood#L14)
- [cyriltovena/leech: `leech_tests.blood`](https://github.com/cyriltovena/leech/blob/02898b0a7dcc8a77879b403d59fce06b1958830a/leech_tests.blood#L677)
- [danieljvdm/dracula: `lab/checks/runtime_tests.blood`](https://github.com/danieljvdm/dracula/blob/8407c638d6681b59e8cb1a14a8643e01f18ed2ee/lab/checks/runtime_tests.blood#L3)

## 14. State a property, not only examples

For parsers, codecs, layout and state machines, write a seeded test for a rule that always holds, such as "what is written parses back". A `std.Tape` parameter lets Blood shrink a failure. Use `verify.spec` to explore a small state machine completely.

**Skip it when:** One or two examples already say everything.

**How common:** Seeded or property tests: 15 of 27.

**Example:** [`patterns_tests.blood`](examples/src/patterns_tests.blood)

**Seen in:**

- [cyriltovena/leech: `leech_tests.blood`](https://github.com/cyriltovena/leech/blob/02898b0a7dcc8a77879b403d59fce06b1958830a/leech_tests.blood#L203)
- [Dafenxz0/blooddesk: `src/session_tests.blood`](https://github.com/Dafenxz0/blooddesk/blob/185b02cfec562c76ac91b0e16decbe790088a478/src/session_tests.blood#L101)
- [adonm/blood-inet: `inet_tests.blood`](https://github.com/adonm/blood-inet/blob/90bcd21bba2a2b78d6f15814ec408ef609c370a9/inet_tests.blood#L246)

## 15. Check fast code against simple code

When you tune a function, keep the obvious version in the tests. Compare the two on random input of every length, including empty. Blood's own style guide asks for this on tuned kernels.

**Skip it when:** The simple version is fast enough. Then ship that one.

**How common:** Seen by reading, not counted: blood-hnsw compares its SIMD code with plain loops, and Bandage compares its lexer with a plain one.

**Example:** [`patterns_tests.blood`](examples/src/patterns_tests.blood)

**Seen in:**

- [adonm/blood-hnsw: `hnsw_tests.blood`](https://github.com/adonm/blood-hnsw/blob/7bd304ba85d385d1e160ff39ef82299d65bdde99/hnsw_tests.blood#L323)
- [anveld-dev/bandage: `src/lex_reference_tests.blood`](https://github.com/anveld-dev/bandage/blob/5b39fad9763e81e5dd3c7df2da5a8c84b347aed5/src/lex_reference_tests.blood#L28)
- [anomalyco/blood: `docs/guide/style.md`](https://github.com/anomalyco/blood/blob/d5b4ebb6b393eab9101bd05b9da22c07e817f8dd/docs/guide/style.md#L98)

## 16. Hold hot paths to an allocation budget

Put `@budget(max_heap_allocs: 0)` on a small wrapper used by a test, so a new allocation fails a test and not just a benchmark. Measure first to find out which paths are hot.

**Skip it when:** The path is not hot. Budgets on ordinary code only make changes harder.

**How common:** Allocation budgets: 6 of 27.

**Example:** [`sum.blood`](examples/src/sum.blood)

**Seen in:**

- [anomalyco/bloodshot: `src/bloodshot_tests.blood`](https://github.com/anomalyco/bloodshot/blob/c069a6e1f83fccc6dd977fb33c9e1021c00d46cf/src/bloodshot_tests.blood#L260)
- [adonm/blood-hnsw: `hnsw_tests.blood`](https://github.com/adonm/blood-hnsw/blob/7bd304ba85d385d1e160ff39ef82299d65bdde99/hnsw_tests.blood#L576)
