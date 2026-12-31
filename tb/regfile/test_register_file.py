import random
import cocotb
from cocotb.clock import Clock
from cocotb.triggers import FallingEdge

result = [0] * 32

def expected_write(write_enable, write_address, write_data):
    if(write_enable and write_address != 0):
        result[write_address] = write_data

def expected_read(read_address):
    read_data = result[read_address]
    return read_data

@cocotb.test()
async def test_register_file(dut):
    cocotb.start_soon(Clock(dut.clk, 10, unit = "ns").start())
    await FallingEdge(dut.clk)

    for i in range(32):
        value = random.getrandbits(32)
        dut.write_enable.value = 1
        dut.write_address.value = i
        dut.write_data.value = value
        await FallingEdge(dut.clk)
        expected_write(1, i, value)
    dut.write_enable.value = 0

    for i in range(32):
        value = random.getrandbits(32)
        dut.read_address_A.value = i
        dut.read_address_B.value = 31 - i
        await FallingEdge(dut.clk)
        assert int(dut.read_data_A.value) == expected_read(i)
        assert int(dut.read_data_B.value) == expected_read(31 - i)