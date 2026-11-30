# Capstone Project: Make the Computer Draw a Box

**Course:** Nand to Tetris - I (ETCCNT301), School of Engineering & Technology, K.R. Mangalam University
**Student:** Shivam Kumar Gupta
**Roll number:** 2501010115
**K:** 15 (last two digits of the roll number)

A Hack computer that draws a black box on its screen while a key is pressed and clears it when the key is released. The project has three parts: the computer (HDL), an assembler (Python), and the box program (Hack assembly).

---

## My K and what it decides

| Item | Rule | Value for K = 15 |
|---|---|---|
| Extra assembler feature | K mod 3 | 15 mod 3 = **0** -> save labels and variables to `symbols.txt` |
| Box width | 16 x ((K mod 4) + 1) pixels | 16 x 4 = **64 pixels** (4 words) |
| Box start row | K | **row 15** |
| Box height | fixed | **20 rows** (rows 15-34) |
| First word of the box | 16384 + 32 x K | **16864** |

---

## Folder contents

```
capstone/
|-- hdl/
|   |-- CPU.hdl          Part A: the Hack CPU
|   |-- Memory.hdl       Part A: RAM + Screen + Keyboard memory map
|   `-- Computer.hdl     Part A: ROM32K + CPU + Memory
|-- assembler.py         Part B: two-pass Hack assembler in Python
|-- Box.asm              Part C: the box program (Hack assembly)
|-- Box.hack             Part C: Box.asm assembled with my own assembler
|-- symbols.txt          Output of the K mod 3 = 0 extra feature for Box.asm
`-- README.md
```

---

## Part A - The computer (`hdl/`)

| Chip | What it does |
|---|---|
| `Memory.hdl` | Address map: `address[14] = 0` -> RAM16K (0-16383); `address[14..13] = 10` -> Screen (16384-24575); `11` -> Keyboard (24576). Two DMux chips route the `load` bit; two Mux16 chips choose which device is read. |
| `CPU.hdl` | `instruction[15]` separates A-instructions (0) from C-instructions (1). A loads on an A-instruction or when d1 = 1; D loads when d2 = 1; `writeM` = d3. Jump = (j1 AND ng) OR (j2 AND zr) OR (j3 AND positive), only for C-instructions. The PC loads A on a jump, otherwise counts up. |
| `Computer.hdl` | ROM32K feeds instructions to the CPU; the CPU reads and writes Memory. |

**Built-in chips used** (not my own versions): ARegister, DRegister, ALU, PC, RAM16K, Screen, Keyboard, ROM32K.

### Test results (NAND2Tetris Hardware Simulator, Project 5)

| Test script | Result |
|---|---|
| CPU.tst | Simulation successful - output identical to the compare file |
| Memory.tst | Simulation successful - output identical to the compare file |
| ComputerAdd.tst | Simulation successful - output identical to the compare file |
| ComputerMax.tst | Simulation successful - output identical to the compare file |
| ComputerRect.tst | Simulation successful - output identical to the compare file |

### How to run
1. Open the Hardware Simulator: <https://nand2tetris.github.io/web-ide/chip>
2. Choose **Project 5** in the first dropdown and the chip (CPU, Memory or Computer) in the second.
3. Select all in the left editor, paste the matching `.hdl` file, and pick the matching test in the Test panel.
4. Click **Run** (the double-arrow button) and look for the green "Simulation successful" bar.
5. For `Memory.tst`, enable the keyboard and hold a key when the script asks for it.
6. For the Computer tests, run ComputerAdd, ComputerMax and ComputerRect in turn.

---

## Part B - The assembler (`assembler.py`)

Translates a Hack `.asm` file into a `.hack` file of 16-bit instructions. It reads the file twice:

1. **First reading:** removes comments and blank lines, and records each label such as `(LOOP)` with the number of the next instruction (labels are not instructions).
2. **Second reading:** translates every line.
   - `@value` -> `0` + 15-bit address
   - `dest=comp;jump` -> `111` + a/comp bits + dest bits + jump bits (lookup tables)
   - Predefined symbols: `R0`-`R15`, `SP`, `LCL`, `ARG`, `THIS`, `THAT`, `SCREEN`, `KBD`
   - Any other new name is a variable and gets RAM address 16, 17, 18, ... in order of first use

### Usage
```
python assembler.py Box.asm              # writes Box.hack (and symbols.txt)
python assembler.py Box.asm -o Out.hack  # choose the output name
```
Use `python3` if `python` does not work on your system.

### Extra feature for K = 15 (K mod 3 = 0): `symbols.txt`
After assembling, every label and every variable is written with its address to `symbols.txt`. For `Box.asm`:

```
# type      name                 address
label      MAIN                 0
label      BLACK                8
label      DRAW                 10
label      ROWLOOP              18
label      COLLOOP              26
variable   color                16
variable   addr                 17
variable   rows                 18
variable   p                    19
variable   cols                 20
```

### Error reporting
The assembler collects every error from both readings, sorts them by line number, and prints them in order, for example `Line 3: invalid instruction 'D=Q+1' (bad computation 'Q+1')`. Nothing is written if there is an error.

### Testing
`Add.asm`, `Max.asm`, `Rect.asm` and `Pong.asm` were assembled and each output is identical to the official assembler's output.

> `assembler.py` also contains the other two extra features (line-numbered error messages and duplicate-label warnings). The constant `STUDENT_K = 15` at the top selects the active one.

---

## Part C - The box program (`Box.asm`)

One screen row is 32 words and one word is 16 pixels, so row `r` starts at `16384 + 32*r`. Each pass of the main loop:

1. **Choose the colour:** read `KBD`; `color = -1` (all 16 bits black) if a key is down, otherwise `0`.
2. **Paint the box:** for 20 rows, write `color` into 4 consecutive words starting at 16864, adding 32 to move to the next row.
3. **Repeat forever,** so the keyboard is checked again. Writing 0 when no key is pressed is what makes the box disappear.

Variables used: `color`, `addr` (start of the current row), `rows` (rows left), `p` (word being painted), `cols` (words left in the row).

`Box.hack` was produced with **my own assembler**, not the official one.

### How to run
1. Assemble (if you want to regenerate it): `python assembler.py Box.asm`
2. Open the CPU Emulator: <https://nand2tetris.github.io/web-ide/cpu>
3. Click the folder icon above the ROM panel and load `Box.hack`.
4. Set the speed slider to **Fast**.
5. Click **Enable Keyboard** under the screen.
6. Click **Run**, then click inside the screen and **hold any key**: a black box (64 x 20 pixels) appears at the top left, starting at row 15.
7. Release the key and the box disappears.

---

## Changing the box (e.g. in the viva)

| To change | Edit in `Box.asm`, section `(DRAW)` / `(ROWLOOP)` |
|---|---|
| Move the box down by *n* rows | change `@16864` to `16864 + 32*n` |
| Make the box wider or narrower | change `@4` (words per row) in `(ROWLOOP)` |
| Make the box taller | change `@20` (number of rows) in `(DRAW)` |

Re-assemble with `python assembler.py Box.asm` and reload `Box.hack` in the CPU Emulator after any change.
