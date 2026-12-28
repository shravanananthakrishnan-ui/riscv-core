import random
import cocotb
from cocotb.triggers import Timer

def expected_results(A, B):
    AND = A & B
    OR = A | B
    XOR = A ^ B

    return AND, OR, XOR

async def check(dut, A, B):
    dut.A.value = A
    dut.B.value = B
    await Timer(1, "ns")
    exp_and, exp_or, exp_xor = expected_results(A, B)
    assert int(dut.AND_out.value) == exp_and, f"AND wrong: A={A} B={B} expected {exp_and} got {int(dut.AND_out.value)}"
    assert int(dut.OR_out.value) == exp_or, f"OR wrong: A={A} B={B} expected {exp_or} got {int(dut.OR_out.value)}"
    assert int(dut.XOR_out.value) == exp_xor, f"XOR wrong: A={A} B={B} expected {exp_xor} got {int(dut.XOR_out.value)}"

@cocotb.test()
async def directed_cases(dut):
    cases = [(0, 0), (1, 1), (0xAAAAAAAA, 0x55555555), (0xFFFFFFFF, 0), (0, 0xFFFFFFFF), (0xFFFFFFFF, 0xFFFFFFFF)]
    for A, B in cases:
        await check(dut, A, B)

@cocotb.test()
async def random_cases(dut):
    for _ in range(1000):
        A = random.getrandbits(32)
        B = random.getrandbits(32)
        await check(dut, A, B)