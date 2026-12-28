module comparator_unit(
    input logic [31:0]A, B, S,
    input logic Cout,
    output logic eq, ltu, lt
);

assign eq = (S == 32'b0);
assign ltu = ~Cout;
assign lt = (A[31] ^ B[31]) ? A[31] : S[31];

endmodule