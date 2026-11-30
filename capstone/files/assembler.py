#!/usr/bin/env python3
"""
Hack assembler  (Nand to Tetris - I, Capstone Project, Part B)

Usage:   python assembler.py Prog.asm            -> writes Prog.hack
         python assembler.py Prog.asm -o Out.hack

How it works (two readings of the file):
  First reading : skip comments / blank lines, record where each label
                  such as (LOOP) points to (a ROM instruction number).
  Second reading: translate every instruction into 16 bits.  A name that
                  is not a label and not predefined is a variable; the
                  first variable gets RAM 16, the next 17, and so on.

Extra feature (depends on K = last two digits of the roll number):
  K mod 3 == 0 -> write all labels and variables with addresses to symbols.txt
  K mod 3 == 1 -> bad line: print "Line N: message" instead of crashing
  K mod 3 == 2 -> warn when the same label is defined twice
All three are written below; only the one that matches STUDENT_K is active.
"""
import argparse
import re
import sys

# ----------------------------------------------------------------------
STUDENT_K = 15                 # last two digits of roll number 2501010115
EXTRA = STUDENT_K % 3          # which extra feature is switched on
# ----------------------------------------------------------------------

# ---- translation tables ----------------------------------------------
COMP = {                       # a-bit + c1..c6
    "0": "0101010", "1": "0111111", "-1": "0111010",
    "D": "0001100", "A": "0110000", "!D": "0001101", "!A": "0110001",
    "-D": "0001111", "-A": "0110011", "D+1": "0011111", "A+1": "0110111",
    "D-1": "0001110", "A-1": "0110010", "D+A": "0000010", "D-A": "0010011",
    "A-D": "0000111", "D&A": "0000000", "D|A": "0010101",
    "M": "1110000", "!M": "1110001", "-M": "1110011", "M+1": "1110111",
    "M-1": "1110010", "D+M": "1000010", "D-M": "1010011", "M-D": "1000111",
    "D&M": "1000000", "D|M": "1010101",
}
# harmless extra spellings (the order of operands does not matter for + & |)
COMP.update({"A+D": COMP["D+A"], "A&D": COMP["D&A"], "A|D": COMP["D|A"],
             "M+D": COMP["D+M"], "M&D": COMP["D&M"], "M|D": COMP["D|M"]})

DEST = {"": "000", "M": "001", "D": "010", "MD": "011", "DM": "011",
        "A": "100", "AM": "101", "MA": "101", "AD": "110", "DA": "110",
        "AMD": "111", "ADM": "111", "MAD": "111", "MDA": "111",
        "DAM": "111", "DMA": "111"}

JUMP = {"": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
        "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"}

PREDEFINED = {"SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
              "SCREEN": 16384, "KBD": 24576}
PREDEFINED.update({f"R{i}": i for i in range(16)})

SYMBOL_OK = re.compile(r"^[A-Za-z_.$:][A-Za-z0-9_.$:]*$")


class AsmError(Exception):
    """A problem in the .asm file; carries the line number (1-based)."""
    def __init__(self, line_no, message):
        super().__init__(f"Line {line_no}: {message}")
        self.line_no = line_no
        self.message = message


# ---- helpers ----------------------------------------------------------
def clean(line):
    """Remove the comment and ALL white space from one source line."""
    line = line.split("//", 1)[0]
    return "".join(line.split())


def a_instruction(value, line_no):
    if not 0 <= value <= 32767:
        raise AsmError(line_no, f"address {value} is out of range (0..32767)")
    return format(value, "016b")


def c_instruction(text, line_no):
    """dest=comp;jump  ->  111 a c1-c6 d1-d3 j1-j3"""
    dest, comp, jump = "", text, ""
    if "=" in comp:
        dest, comp = comp.split("=", 1)
    if ";" in comp:
        comp, jump = comp.split(";", 1)
    if dest not in DEST:
        raise AsmError(line_no, f"invalid destination '{dest}' in '{text}'")
    if comp not in COMP:
        raise AsmError(line_no, f"invalid instruction '{text}' (bad computation '{comp}')")
    if jump not in JUMP:
        raise AsmError(line_no, f"invalid jump '{jump}' in '{text}'")
    return "111" + COMP[comp] + DEST[dest] + JUMP[jump]


# ---- the assembler ----------------------------------------------------
def assemble(source_lines):
    """Return (machine_code_lines, labels, variables, warnings, errors)."""
    symbols = dict(PREDEFINED)
    warnings = []
    labels = {}                       # only the user's labels (for symbols.txt)
    variables = {}                    # only the variables
    errors = []                       # every AsmError found (sorted at the end)

    # ---------- FIRST READING: find labels --------------------------
    program = []                      # (source line number, cleaned text)
    rom_address = 0
    for line_no, raw in enumerate(source_lines, start=1):
        text = clean(raw)
        if not text:
            continue                  # blank or comment-only line
        if text.startswith("("):
            name = text[1:-1]
            if not text.endswith(")") or not SYMBOL_OK.match(name):
                errors.append(AsmError(line_no, f"invalid label '{text}'"))
                continue
            if name in symbols:
                if name in PREDEFINED:
                    errors.append(AsmError(line_no, f"label '{name}' is a predefined symbol"))
                    continue
                # ---- extra feature, K mod 3 == 2: duplicate label warning
                if EXTRA == 2:
                    warnings.append(f"Warning: line {line_no}: label '{name}' "
                                    f"is already defined (first at ROM {symbols[name]}); "
                                    f"the new definition replaces it")
            symbols[name] = rom_address
            labels[name] = rom_address
            continue                  # a label is not an instruction
        program.append((line_no, text))
        rom_address += 1

    # ---------- SECOND READING: translate ---------------------------
    next_variable = 16
    output = []
    for line_no, text in program:
        try:
            if text.startswith("@"):
                sym = text[1:]
                if sym == "":
                    raise AsmError(line_no, "invalid instruction: '@' with no address")
                if sym.isdigit():
                    output.append(a_instruction(int(sym), line_no))
                else:
                    if not SYMBOL_OK.match(sym):
                        raise AsmError(line_no, f"invalid instruction '{text}' (bad symbol name)")
                    if sym not in symbols:             # new variable
                        symbols[sym] = next_variable
                        variables[sym] = next_variable
                        next_variable += 1
                    output.append(a_instruction(symbols[sym], line_no))
            else:
                output.append(c_instruction(text, line_no))
        except AsmError as err:
            errors.append(err)
    errors.sort(key=lambda e: e.line_no)   # report in line order
    return output, labels, variables, warnings, errors


def write_symbols(labels, variables, path="symbols.txt"):
    """Extra feature, K mod 3 == 0."""
    with open(path, "w") as f:
        f.write("# type      name                 address\n")
        for name, addr in labels.items():
            f.write(f"label      {name:<20} {addr}\n")
        for name, addr in variables.items():
            f.write(f"variable   {name:<20} {addr}\n")


def main():
    ap = argparse.ArgumentParser(description="Hack assembler (.asm -> .hack)")
    ap.add_argument("source", help="input .asm file")
    ap.add_argument("-o", "--output", help="output .hack file (default: same name)")
    ap.add_argument("--extra", type=int, choices=(0, 1, 2),
                    help="override K mod 3 (only for testing the three features)")
    args = ap.parse_args()

    global EXTRA
    if args.extra is not None:
        EXTRA = args.extra

    out_path = args.output or re.sub(r"\.asm$", "", args.source) + ".hack"
    with open(args.source) as f:
        lines = f.read().splitlines()

    code, labels, variables, warnings, errors = assemble(lines)
    if errors:
        if EXTRA == 1:                      # extra feature: clear messages, no crash
            for err in errors:
                print(err, file=sys.stderr)
            print(f"Assembly stopped: {len(errors)} error(s), no .hack file written.",
                  file=sys.stderr)
            sys.exit(1)
        raise errors[0]                     # otherwise stop with a normal Python error

    for w in warnings:
        print(w, file=sys.stderr)
    with open(out_path, "w") as f:
        f.write("\n".join(code) + "\n")
    if EXTRA == 0:
        write_symbols(labels, variables)
    print(f"{args.source} -> {out_path}  ({len(code)} instructions)")


if __name__ == "__main__":
    main()
