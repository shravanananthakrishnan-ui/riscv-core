module adder_baseline #(parameter WIDTH = 32)(
    input logic [WIDTH - 1:0]A, B,
    input logic Cin,
    output logic [WIDTH - 1:0]S,
    output logic Cout
);

assign {Cout, S} = {1'b0, A} + {1'b0, B} + Cin; //Zero-extending both A and B so they are WIDTH + 1 bits each, giving the carry a place to land if present.

endmodule