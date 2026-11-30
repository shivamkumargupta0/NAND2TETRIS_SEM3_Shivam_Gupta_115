// Box.asm  --  Capstone Project, Part C
// K = 15  (roll number 2501010115)
// Box: starts at row 15, 20 rows tall, 4 word(s) = 64 pixels wide
//      from the left edge.  Black while ANY key is pressed, white otherwise.
//
// Screen facts: 1 row = 32 words, 1 word = 16 pixels.
//   address of row r, column-word 0  =  SCREEN + 32*r
//   first word of the box = 16384 + 32*15 = 16864

(MAIN)
    // ---- choose the colour: color = -1 (black) if a key is down, else 0
    @KBD
    D=M
    @BLACK
    D;JNE               // KBD != 0  -> a key is pressed
    @color
    M=0                 // no key -> white (box disappears)
    @DRAW
    0;JMP
(BLACK)
    @color
    M=-1                // key pressed -> black (all 16 bits = 1)

(DRAW)
    @16864
    D=A
    @addr               // addr = first word of the current box row
    M=D
    @20
    D=A
    @rows               // rows = 20 rows still to paint
    M=D

(ROWLOOP)
    @addr
    D=M
    @p                  // p = address of the word being painted
    M=D
    @4
    D=A
    @cols               // cols = words still to paint in this row
    M=D

(COLLOOP)
    @color
    D=M
    @p
    A=M
    M=D                 // RAM[p] = color
    @p
    M=M+1               // next word to the right
    @cols
    MD=M-1
    @COLLOOP
    D;JGT               // more words in this row?

    @32
    D=A
    @addr
    M=D+M               // addr = addr + 32  (start of the next screen row)
    @rows
    MD=M-1
    @ROWLOOP
    D;JGT               // more rows?

    @MAIN               // start over: check the keyboard again
    0;JMP
