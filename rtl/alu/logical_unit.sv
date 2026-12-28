module logical_unit(
    input logic [31:0]A, B,
    output logic [31:0]AND_out, OR_out, XOR_out
);

assign AND_out = A & B;
assign OR_out = A | B;
assign XOR_out = A ^ B;

endmodule