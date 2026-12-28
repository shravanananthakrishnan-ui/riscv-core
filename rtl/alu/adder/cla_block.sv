module cla_block(
    input logic [3:0]A, B,
    input logic Cin,
    output logic [3:0]S,
    output logic Cout, P_block, G_block
);

logic [3:0]P, G;
logic [3:0]C;

//Defining Carry equations
assign C[3] = G[2] | (P[2] & G[1]) | P[2] & P[1] & G[0] | (P[2] & P[1] & P[0] & Cin);
assign C[2] = G[1] | (P[1] & G[0]) | (P[1] & P[0] & Cin);
assign C[1] = G[0] | (P[0] & Cin);
assign C[0] = Cin;

//Defining Propagate signals
assign P[3] = A[3] ^ B[3];
assign P[2] = A[2] ^ B[2];
assign P[1] = A[1] ^ B[1];
assign P[0] = A[0] ^ B[0];

//Defining Generate signals
assign G[3] = A[3] & B[3];
assign G[2] = A[2] & B[2];
assign G[1] = A[1] & B[1];
assign G[0] = A[0] & B[0];

//Defining propagate block signals
assign P_block = P[3] & P[2] & P[1] & P[0];

//Defining Generate block signals
assign G_block = G[3] | P[3] & (G[2] | P[2] & (G[1] | P[1] & G[0]));

//Defining Carry out
assign Cout = G_block | (P_block & Cin);

//Defining Sum equations
assign S[3] = P[3] ^ C[3];
assign S[2] = P[2] ^ C[2];
assign S[1] = P[1] ^ C[1];
assign S[0] = P[0] ^ C[0];

endmodule