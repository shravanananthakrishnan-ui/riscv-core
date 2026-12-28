import random
import cocotb
from cocotb.triggers import Timer

def expected_results(A, shamt):
    SLL = (A << shamt) & 0xFFFFFFFF
    SRL = (A >> shamt) & 0xFFFFFFFF
    if(A & 0x80000000):
        signed_A = A - (1 << 32)
    else:
        signed_A = A
    SRA = (signed_A >> shamt) & 0xFFFFFFFF

    return SLL, SRL, SRA

async def check(dut, A, shamt):
    dut.A.value = A
    dut.shamt.value = shamt
    await Timer(1, "ns")
    exp_SLL, exp_SRL, exp_SRA = expected_results(A, shamt)
    assert int(dut.SLL.value) == exp_SLL, f"SLL wrong: A={A} shamt={shamt} expected {exp_SLL} got {int(dut.SLL.value)}"
    assert int(dut.SRL.value) == exp_SRL, f"SRL wrong: A={A} shamt={shamt} expected {exp_SRL} got {int(dut.SRL.value)}"
    assert int(dut.SRA.value) == exp_SRA, f"SRA wrong: A={A} shamt={shamt} expected {exp_SRA} got {int(dut.SRA.value)}"

@cocotb.test()
async def directed_cases(dut):
    A_values = [0x00000000, 0xFFFFFFFF, 0x80000000, 0x7FFFFFFF, 0x00000001, 0xAAAAAAAA, 0x12345678]
    for A in A_values:
        for shamt in range(32):
            await check(dut, A, shamt)

@cocotb.test()
async def random_cases(dut):
    for _ in range(5000):
        A = random.getrandbits(32)
        shamt = random.getrandbits(5)
        await check(dut, A, shamt)