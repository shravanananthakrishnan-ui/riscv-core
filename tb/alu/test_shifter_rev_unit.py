import random
import cocotb
from cocotb.triggers import Timer
modes = [(1, 0), (0, 0), (0, 1)]

def expected_results(A, shamt):
    SLL = (A << shamt) & 0xFFFFFFFF
    SRL = (A >> shamt) & 0xFFFFFFFF
    if(A & 0x80000000):
        signed_A = A - (1 << 32)
    else:
        signed_A = A
    SRA = (signed_A >> shamt) & 0xFFFFFFFF

    return SLL, SRL, SRA

async def check(dut, A, shamt, left, arith):
    dut.A.value = A
    dut.shamt.value = shamt
    dut.left.value = left
    dut.arith.value = arith
    await Timer(1, "ns")
    exp_SLL, exp_SRL, exp_SRA = expected_results(A, shamt)
    if(left):
        exp_shift = exp_SLL
    elif(arith):
        exp_shift = exp_SRA
    else:
        exp_shift = exp_SRL
    assert int(dut.shift.value) == exp_shift, f"shift wrong: A={A} shamt={shamt} left={left} arith={arith} expected {exp_shift} got {int(dut.shift.value)}"

@cocotb.test()
async def directed_cases(dut):
    A_values = [0x00000000, 0xFFFFFFFF, 0x80000000, 0x7FFFFFFF, 0x00000001, 0xAAAAAAAA, 0x12345678]
    for left, arith in modes:
        for A in A_values:
            for shamt in range(32):
                await check(dut, A, shamt, left, arith)

@cocotb.test()
async def random_cases(dut):
    for _ in range(5000):
        A = random.getrandbits(32)
        shamt = random.getrandbits(5)
        left, arith = random.choice(modes)
        await check(dut, A, shamt, left, arith)