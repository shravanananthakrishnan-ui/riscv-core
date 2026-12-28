import random
import cocotb 
from cocotb.triggers import Timer

def expected_results(A, B, sub):
    if(sub == 1):
        Sum = (A - B) & 0xFFFFFFFF
        if(A >= B):
            Cout = 1 #Cout = 1 meaning there is no borrow
        else:
            Cout = 0
    else:
        Sum = (A + B) & 0xFFFFFFFF
        Cout = (A + B) >> 32
    
    return Sum, Cout

async def check(dut, A, B, sub):
    dut.A.value = A
    dut.B.value = B
    dut.sub.value = sub
    await Timer(1, "ns")
    exp_s, exp_cout = expected_results(A, B, sub)
    assert int(dut.S.value) == exp_s, f"S wrong: A={A:#010x} B={B:#010x} sub={sub} expected {exp_s:#010x} got {int(dut.S.value)}"
    assert int(dut.Cout.value) == exp_cout, f"Cout wrong: A={A:#010x} B={B:#010x} sub={sub} expected {exp_cout} got {int(dut.Cout.value)}"


@cocotb.test()
async def directed_cases(dut):
    cases = [(0, 0), (1, 1), (0xFFFFFFFF, 1), (0xFFFFFFFF, 0xFFFFFFFF), (0x7FFFFFFF, 1),
             (0x80000000, 0x80000000), (0x0000FFFF, 1), (0x0F0F0F0F, 0xF0F0F0F0), (5, 5), (5, 7)]
    for A, B in cases:
        for sub in (0, 1):
            await check(dut, A, B, sub)

@cocotb.test()
async def random_cases(dut):
    for _ in range(5000):
        A = random.getrandbits(32)
        B = random.getrandbits(32)
        sub = random.getrandbits(1)
        await check(dut, A, B, sub)

