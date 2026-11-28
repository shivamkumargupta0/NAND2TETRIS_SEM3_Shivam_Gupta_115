# Capstone Project: Make the Computer Draw a Box
**Name:** <your name>  **Roll no.:** <your roll number>  **K:** <last two digits>  
**K mod 3 =** <_>  -> extra feature: <symbols.txt / line-numbered errors / duplicate-label warning>  
**Box:** starts at row K=<_>, 20 rows tall, <(K mod 4)+1> word(s) = <16 x that> pixels wide.

## 1. Part A - Computer
How the three chips are built:
- **Memory:** address[14]=0 -> RAM16K; address[14..13]=10 -> Screen; 11 -> Keyboard. Two DMux chips route `load`, two Mux16 chips choose what is read.
- **CPU:** instruction[15] separates A- and C-instructions. A loads on an A-instruction or when d1=1; D loads when d2=1; writeM = d3. Jump = (j1 AND ng) OR (j2 AND zr) OR (j3 AND positive), only for C-instructions. The PC jumps to A, otherwise counts up.
- **Computer:** ROM32K -> CPU <-> Memory.

Built-in chips used instead of my own: <list, or "none">.

[Screenshot: CPU.tst]  [Memory.tst]  [ComputerAdd.tst]  [ComputerMax.tst]  [ComputerRect.tst]

## 2. Part B - Assembler
Two readings: first reading removes comments/blank lines and records labels (ROM address = number of instructions before it); second reading translates, giving new variables RAM 16, 17, ... Predefined symbols: R0-R15, SP, LCL, ARG, THIS, THAT, SCREEN, KBD.
Tested on Add, Max, Rect, Pong; output identical to the official assembler.
Extra feature: <describe, with one example of its output>.

## 3. Part C - Box.asm
Row r starts at 16384 + 32*r, so the box starts at 16384 + 32*<K> = <address>. Each pass: read KBD, choose colour (-1 or 0), then repaint 20 rows x <N> words using variables addr, p, rows, cols.
[Screenshot of the box in the CPU Emulator]

## 4. One mistake I fixed
<Write in your own words. Idea: a jump taking its target from the NEW value of A instead of the value of A before the instruction; or forgetting that a C-instruction must not jump/write when instruction[15]=0.>
