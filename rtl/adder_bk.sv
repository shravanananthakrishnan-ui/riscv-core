module adder_bk(
    input logic [31:0]A, B,
    input logic sub,
    output logic [31:0]S,
    output logic Cout
);

logic [31:0]B_com;
logic [31:0]p, g;
logic [31:0]P [0:9], G [0:9];
logic [32:0]C;

assign B_com = B ^ {32{sub}};

assign p = A ^ B_com;
assign g = A & B_com;

assign G[0] = g;
assign P[0] = p;

assign C[0] = sub;
assign C[32:1] = G[9] | (P[9] & {32{sub}});

genvar k, i;
generate
    for(k = 1; k <= 5; k++)
    begin : up_level
        for (i = 0; i <= 31; i++)
        begin : up_bit
            if(i % 2**k == 2**k - 1)
                begin : combine
                    assign G[k][i] = G[k - 1][i] | (P[k - 1][i] & G[k - 1][i - 2**(k - 1)]);
                    assign P[k][i] = P[k - 1][i] & P[k - 1][i - 2**(k - 1)];
                end
            else
                begin : pass
                    assign G[k][i] = G[k - 1][i];
                    assign P[k][i] = P[k - 1][i];
                end
        end
    end

    for(k = 6; k <= 9; k++)
    begin : down_level
        localparam int w = 2**(9 - k);
        for(i = 0; i <= 31; i++)
        begin : down_bit
            if((i + 1) % (2*w) == w && i >= 2*w) 
                begin : combine
                    assign G[k][i] = G[k - 1][i] | (P[k - 1][i] & G[k - 1][i - w]);
                    assign P[k][i] = P[k - 1][i] & P[k - 1][i - w];
                end
            else
                begin : pass
                    assign G[k][i] = G[k - 1][i];
                    assign P[k][i] = P[k - 1][i];
                end
        end
    end
endgenerate

assign Cout = C[32];

assign S = p ^ C[31:0];

endmodule