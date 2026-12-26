module adder_baseline_sub #(parameter WIDTH = 32)(
    input logic [WIDTH - 1:0]A, B,
    input logic sub,
    output logic [WIDTH - 1:0]S,
    output logic Cout
);

logic [WIDTH - 1:0]B_com;

assign B_com = B ^ {WIDTH{sub}};

assign {Cout, S} = {1'b0, A} + {1'b0, B_com} + sub;

endmodule