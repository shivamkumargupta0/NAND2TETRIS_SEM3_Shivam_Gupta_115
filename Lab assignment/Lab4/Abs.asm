// Lab 4 Task 3 (ng case): RAM[1] = |RAM[0]|. Set RAM[0] (e.g. -7) first.
// With ng stuck at 0, D;JGE always jumps and RAM[1] = -7 (wrong).
@0
D=M
@POS
D;JGE      // if D >= 0 skip the negation
D=-D
(POS)
@1
M=D
(END)
@END
0;JMP
