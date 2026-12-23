module adder_cla(
    input logic [31:0]A, B,
    input logic sub,
    output logic [31:0]S,
    output logic Cout
);

logic [31:0]B_com;
logic [7:0]P_block, G_block;
logic [8:0]C_block;
logic [7:0]Cout_block;

assign B_com = B ^ {32{sub}};

cla_lookahead m0(.P_block(P_block), .G_block(G_block), .Cin(sub), .C_block(C_block));

genvar i;
generate
    for(i = 0; i < 8; i++)
        begin : gen_blocks
        cla_block m1(.A(A[4*i +: 4]), .B(B_com[4*i +: 4]), .Cin(C_block[i]), .S(S[4*i +: 4]), .Cout(Cout_block[i]), .P_block(P_block[i]), .G_block(G_block[i]));
        end
endgenerate

assign Cout = C_block[8];

endmodule