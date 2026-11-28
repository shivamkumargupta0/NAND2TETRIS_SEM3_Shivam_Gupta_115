// Lab 3 Task 1(c): simple loop
// R1 = 1 + 2 + ... + R0. Set R0 in the CPU Emulator first.
@R0
D=M
@n
M=D        // n = R0
@R1
M=0        // sum = 0
(LOOP)
@n
D=M
@END
D;JLE      // if n <= 0 stop
@n
D=M
@R1
M=D+M      // sum = sum + n
@n
M=M-1      // n--
@LOOP
0;JMP
(END)
@END
0;JMP
