// Lab 3 Task 1(a): arithmetic operations
// R0 = 7, R1 = 5, R2 = R0 + R1, R3 = R0 - R1, R4 = 2 * R0
@7
D=A
@R0
M=D        // R0 = 7
@5
D=A
@R1
M=D        // R1 = 5
@R0
D=M
@R1
D=D+M
@R2
M=D        // R2 = R0 + R1
@R0
D=M
@R1
D=D-M
@R3
M=D        // R3 = R0 - R1
@R0
D=M
D=D+M      // A is still 0, so D = R0 + R0
@R4
M=D        // R4 = 2 * R0
(END)
@END
0;JMP
