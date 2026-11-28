// Lab 3 Task 2, program 2: if RAM[0] > 0 then RAM[0]--, then loop forever
@0
D=M
@6
D;JLE
@0
M=M-1
@6
0;JMP
