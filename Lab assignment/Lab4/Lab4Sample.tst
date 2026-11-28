// Trace of Lab4Sample.hack on the Lab 3 Computer chip
load Computer.hdl,
output-file Lab4Sample.out,
output-list time%S1.4.1 reset%B2.1.2 PC[]%D0.4.0
            ARegister[]%D1.6.1 DRegister[]%D1.6.1 RAM16K[0]%D1.6.1;

ROM32K load Lab4Sample.hack,
output;

repeat 6 { tick, output; tock, output; }
