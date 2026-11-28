// Lab 4 Task 4: if any key is pressed, blacken 16 pixels at top-left; else clear them
(LOOP)
@KBD
D=M        // D = key code (0 = none)
@WHITE
D;JEQ
@SCREEN
M=-1       // 16 pixels on
@LOOP
0;JMP
(WHITE)
@SCREEN
M=0        // 16 pixels off
@LOOP
0;JMP
