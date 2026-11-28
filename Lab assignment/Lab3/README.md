# Lab 3 – CPU Architecture and Diagnostic Testing

| Task | Files |
|---|---|
| 1. Assembly programs (arithmetic, branching, loop) | `Arith.asm`, `Branch.asm`, `Loop.asm` |
| 2. Hand-encoded binary | `Prog1.asm/.hack`, `Prog2.asm/.hack` |
| 3. Hack CPU in HDL | `CPU.hdl` |
| 4. Computer chip in HDL | `Memory.hdl`, `Computer.hdl`; test ROM `Max.asm/.hack` (Add and Rect come with the course test files) |
| 5. Manual fetch-decode-execute trace | see `Lab3_Report.pdf` |

Expected results: Arith R0..R4 = 7, 5, 12, 2, 14 · Branch R1 = 1 / -1 / 0 for R0 = 9 / -4 / 0 · Loop R1 = 15 for R0 = 5 · Prog1 RAM[1] = 50 · Max RAM[2] = max(R0, R1).

Run `.asm` files in the CPU Emulator; copy `CPU.hdl`, `Memory.hdl`, `Computer.hdl` next to the supplied `.tst/.cmp` files for the Hardware Simulator.
