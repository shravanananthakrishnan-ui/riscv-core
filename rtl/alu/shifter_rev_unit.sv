module shifter_rev_unit(
    input logic [31:0]A,
    input logic [4:0]shamt,
    input logic left, arith,
    output logic [31:0]shift
); 

logic fill;
logic [31:0]reversal_initial, lv16, lv8, lv4, lv2, lv1, reversal_final;
logic [31:0]A_rev, lv1_rev;

assign fill = arith & A[31];

genvar i;
generate
    for(i = 0; i < 32; i++)
    begin : reversal_A
        assign A_rev[i] = A[31 - i];
    end
endgenerate
generate
    for(i = 0; i < 32; i++)
    begin : reversal_lv1
        assign lv1_rev[i] = lv1[31 - i];
    end
endgenerate
assign reversal_initial = left ? A_rev : A;
assign lv16 = shamt[4] ? {{16{fill}}, reversal_initial[31:16]} : reversal_initial;
assign lv8 = shamt[3] ? {{8{fill}}, lv16[31:8]} : lv16;
assign lv4 = shamt[2] ? {{4{fill}}, lv8[31:4]} : lv8;
assign lv2 = shamt[1] ? {{2{fill}}, lv4[31:2]} : lv4;
assign lv1 = shamt[0] ? {{1{fill}}, lv2[31:1]} : lv2;
assign reversal_final = left ? lv1_rev : lv1;
assign shift = reversal_final;

endmodule