// Lab 3 Task 1(b): conditional jumps
// R1 = sign of R0 (1 if R0>0, -1 if R0<0, 0 if R0==0). Set R0 in the CPU Emulator first.
@R0
D=M
@POS
D;JGT
@NEG
D;JLT
@R1
M=0        // R0 == 0
@END
0;JMP
(POS)
@R1
M=1
@END
0;JMP
(NEG)
@R1
M=-1
(END)
@END
0;JMP
