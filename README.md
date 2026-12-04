# tiny-checkers bot

A compact checkers engine for make.fun `tiny-checkers-01-run-20261201`.

Bitboards, alpha-beta search with PVS, transposition table, killer/history
move ordering, capture quiescence, and a fixed 20,000-node budget per move
(deterministic: no clock, no randomness). Evaluation: material (man 100,
king 130), piece-square tables, and a trade term.

Run with the env URL set:

    MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py

MIT licensed (see LICENSE).
