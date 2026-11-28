// Lab 4 Task 3 (zr case): count RAM[0] down from 3 while > 0
// Correct result: RAM[0] = 0. With zr stuck at 0 the result is -1.
@3
D=A
@0
M=D        // counter = 3
(LOOP)
@0
M=M-1      // counter--
D=M
@LOOP
D;JGT      // repeat while counter > 0
(END)
@END
0;JMP
