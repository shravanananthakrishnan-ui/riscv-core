import random
import cocotb
from cocotb.triggers import Timer

def bits(x, high, low):
    return (x >> low) & ((1 << (high - low + 1)) - 1)

def encode_i(value):
    return bits(value, 11, 0) << 20

def encode_s(value):
    return (bits(value, 11, 5) << 25) | (bits(value, 4, 0) << 7)

def encode_b(value):
    return ((bits(value, 12, 12) << 31 | bits(value, 10, 5) << 25)) | ((bits(value, 4, 1) << 8 | bits(value, 11, 11) << 7))

def encode_u(value):
    return bits(value, 31, 12) << 12

def encode_j(value):
    return (bits(value, 20, 20) << 31) | (bits(value, 10, 1) << 21) | (bits(value, 11, 11) << 20) | (bits(value, 19, 12) << 12)

@cocotb.test()
async def test_i_type(dut):
    for _ in range(1000):
        value = random.randint(-2048, 2047)
        instr = encode_i(value)
        dut.instr.value = instr
        dut.imm_type.value = 0
        await Timer(1, "ns")
        assert dut.imm.value.to_signed() == value

@cocotb.test()
async def test_s_type(dut):
    for _ in range(1000):
        value = random.randint(-2048, 2047)
        instr = encode_s(value)
        dut.instr.value = instr
        dut.imm_type.value = 1
        await Timer(1, "ns")
        assert dut.imm.value.to_signed() == value

@cocotb.test()
async def test_b_type(dut):
    for _ in range(1000):
        value = random.randint(-2048, 2047) * 2
        instr = encode_b(value)
        dut.instr.value = instr
        dut.imm_type.value = 2
        await Timer(1, "ns")
        assert dut.imm.value.to_signed() == value

@cocotb.test()
async def test_u_type(dut):
    for _ in range(1000):
        value = random.randint(-524288, 524287) << 12
        instr = encode_u(value)
        dut.instr.value = instr
        dut.imm_type.value = 3
        await Timer(1, "ns")
        assert dut.imm.value.to_signed() == value

@cocotb.test()
async def test_j_type(dut):
    for _ in range(1000):
        value = random.randint(-524288, 524287) * 2
        instr = encode_j(value)
        dut.instr.value = instr
        dut.imm_type.value = 4
        await Timer(1, "ns")
        assert dut.imm.value.to_signed() == value