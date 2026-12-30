module alu(
    input logic [31:0]A, B,
    input logic [3:0]alu_control,
    output logic [31:0]result,
    output logic eq, lt, ltu
);

logic Cout, sub, left, arith;
logic [31:0]S, shift, AND_out, OR_out, XOR_out;
logic [4:0]shamt;

assign left = ~alu_control[2];
assign arith = alu_control[3];
assign shamt = B[4:0];
assign sub = (alu_control == 4'b1000) | (alu_control == 4'b0010) | (alu_control == 4'b0011);

adder_cla m0(A, B, sub, S, Cout);
shifter_rev_unit m1(A, shamt, left, arith, shift);
comparator_unit m2(A, B, S, Cout, eq, ltu, lt);
logical_unit m3(A, B, AND_out, OR_out, XOR_out);

always_comb begin : choice_mux
    case(alu_control)
        4'b0000, 4'b1000: result = S;
        4'b0001: result = shift;
        4'b0010: result = {31'b0, lt}; //SLT
        4'b0011: result = {31'b0, ltu}; //SLTU
        4'b0100: result = XOR_out;
        4'b0101: result = shift;
        4'b1101: result = shift;
        4'b0110: result = OR_out;
        4'b0111: result = AND_out;
        default: result = 32'b0;
    endcase
end
endmodule