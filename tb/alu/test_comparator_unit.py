import random
import cocotb 
from cocotb.triggers import Timer

def expected_results(A, B):
    eq = (A == B)
    ltu = A < B
    if(A & 0x80000000):
        signed_A = A - (1 << 32)
    else:
        signed_A = A
    if(B & 0x80000000):
        signed_B = B - (1 << 32)
    else:
        signed_B = B
    lt = signed_A < signed_B

    return eq, ltu, lt

async def check(dut, A, B):
    dut.A.value = A
    dut.B.value = B
    dut.S.value = (A - B) & 0xFFFFFFFF
    dut.Cout.value = A >= B
    await Timer(1, "ns")
    exp_eq, exp_ltu, exp_lt = expected_results(A, B)
    assert int(dut.eq.value) == exp_eq, f"eq wrong: A={A} B={B} expected {exp_eq} got {int(dut.eq.value)}"
    assert int(dut.ltu.value) == exp_ltu, f"ltu wrong: A={A} B={B} expected {exp_ltu} got {int(dut.ltu.value)}"
    assert int(dut.lt.value) == exp_lt, f"lt wrong: A={A} B={B} expected {exp_lt} got {int(dut.lt.value)}"

@cocotb.test()
async def directed_cases(dut):
    cases = [0, 1, 0xFFFFFFFF, 0x80000000, 0x7FFFFFFF]
    for A in cases:
        for B in cases:
            await check(dut, A, B)

@cocotb.test()
async def random_cases(dut):
    for _ in range(5000):
        A = random.getrandbits(32)
        B = random.getrandbits(32)
        await check(dut, A, B)
        await check(dut, A, A)