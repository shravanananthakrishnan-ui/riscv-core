module shifter_basic_unit(
    input logic [31:0]A,
    input logic [4:0]shamt,
    input logic left, arith,
    output logic [31:0]shift
);

logic [31:0]SLL, SRL, SRA;
logic [31:0]sll16, sll8, sll4, sll2, sll1;
logic [31:0]srl16, srl8, srl4, srl2, srl1;
logic [31:0] sra16, sra8, sra4, sra2, sra1;

assign shift = left ? SLL : arith ? SRA : SRL;

assign sll16 = shamt[4] ? {A[15:0], 16'b0} : A;
assign sll8 = shamt[3] ? {sll16[23:0], 8'b0} : sll16;
assign sll4 = shamt[2] ? {sll8[27:0], 4'b0} : sll8;
assign sll2 = shamt[1] ? {sll4[29:0], 2'b0} : sll4;
assign sll1 = shamt[0] ? {sll2[30:0], 1'b0} : sll2;
assign SLL = sll1;

assign srl16 = shamt[4] ? {16'b0, A[31:16]} : A;
assign srl8 = shamt[3] ? {8'b0, srl16[31:8]} : srl16;
assign srl4 = shamt[2] ? {4'b0, srl8[31:4]} : srl8;
assign srl2 = shamt[1] ? {2'b0, srl4[31:2]} : srl4;
assign srl1 = shamt[0] ? {1'b0, srl2[31:1]} : srl2;
assign SRL = srl1;

assign sra16 = shamt[4] ? {{16{A[31]}}, A[31:16]} : A;
assign sra8 = shamt[3] ? {{8{A[31]}}, sra16[31:8]} : sra16;
assign sra4 = shamt[2] ? {{4{A[31]}}, sra8[31:4]} : sra8;
assign sra2 = shamt[1] ? {{2{A[31]}}, sra4[31:2]} : sra4;
assign sra1 = shamt[0] ? {A[31], sra2[31:1]} : sra2;
assign SRA = sra1;
endmodule