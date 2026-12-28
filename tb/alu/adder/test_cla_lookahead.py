import random
import cocotb 
from cocotb.triggers import Timer

NUM_BLOCKS = 8

def expected_carries(P, G, Cin):
    carries = []
    c = Cin
    for i in range(NUM_BLOCKS):
        carries.append(c)
        g = (G >> i) & 1
        p = (P >> i) & 1
        c = g | (p & c)
    return carries, c

async def check(dut, P, G, Cin):
    dut.P_block.value = P
    dut.G_block.value = G
    dut.Cin.value = Cin
    await Timer(1, "ns")
    exp, exp_cout = expected_carries(P, G, Cin)
    exp = exp + [exp_cout]
    got = int(dut.C_block.value)
    for i in range(NUM_BLOCKS + 1):
        assert ((got >> i) & 1) == exp[i], (
            f"block {i}: P={P:08b} G={G:08b} Cin={Cin}"
            f"expected {exp[i]} got {(got >> i) & 1}"
        )

@cocotb.test()
async def directed_cases(dut):
    await check(dut, 0xFF, 0x00, 1)
    await check(dut, 0xFF, 0x00, 0)
    await check(dut, 0x00, 0x00, 1)
    await check(dut, 0xF0, 0x08, 0)
    await check(dut, 0xFE, 0X01, 0)

@cocotb.test()
async def random_cases(dut):
    for _ in range(2000):
        P = random.getrandbits(NUM_BLOCKS)
        G = random.getrandbits(NUM_BLOCKS) & ~P * 0xFF
        Cin = random.getrandbits(1)
        await check(dut, P, G, Cin)