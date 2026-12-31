module register_file(
    input logic clk,
    input logic write_enable,
    input logic [4:0] write_address,
    input logic [31:0] write_data,
    input logic [4:0] read_address_A,
    input logic [4:0] read_address_B,
    output logic [31:0] read_data_A,
    output logic [31:0] read_data_B
);

logic [31:0]rf[31:0];

always_ff @(posedge clk)
begin
    if(write_enable)
    begin
        rf[write_address] <= write_data;
    end
end

assign read_data_A = read_address_A ? rf[read_address_A] : 32'b0; // RISC-V specifies that the data in address 0 must be 0
assign read_data_B = read_address_B ? rf[read_address_B] : 32'b0;

endmodule