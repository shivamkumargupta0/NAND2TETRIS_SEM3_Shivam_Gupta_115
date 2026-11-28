# Capstone Project - Make the Computer Draw a Box
Nand to Tetris - I (ETCCNT301)

**NOTE: files are currently built for the placeholder K = 41. Replace with your own K (see below).**

## Contents
- `hdl/CPU.hdl`, `hdl/Memory.hdl`, `hdl/Computer.hdl`  (Part A; they use built-in ALU, registers, RAM16K, Screen, Keyboard, ROM32K - list any you replace with your own chips in the report)
- `assembler.py`  (Part B)
- `Box.asm`, `Box.hack`  (Part C)

## Using it
    python assembler.py Box.asm          # writes Box.hack
    python assembler.py Add.asm          # compare with the official assembler's output

## Changing K
1. In `assembler.py` set `STUDENT_K = <your K>` (selects the extra feature: K mod 3).
2. Rewrite `Box.asm` for your K: the first `@` in (DRAW) is `16384 + 32*K`, the `@` before `@cols` is `(K mod 4) + 1`, and the comment header.
3. Re-assemble with YOUR assembler and run Box.hack in the CPU Emulator (choose "No animation", press and hold a key).

## Checks done
- Assembler output identical to the official assembler for Add, Max, Rect, Pong.
- Computer passes ComputerAdd / ComputerMax / ComputerRect, CPU and Memory tests.
- Box.hack verified for press (box drawn) and release (screen cleared).
