import random
import cocotb
from cocotb.triggers import Timer
opcodes = [0b0000, 0b0001, 0b0010, 0b0011, 0b0100, 0b0101, 0b0110, 0b0111, 0b1000, 0b1101, 0b1111]

def expected_result(A, B, alu_control):
    #Addition
    if(alu_control == 0b0000):
        result = (A + B) & 0xFFFFFFFF
    #Subtraction
    elif(alu_control == 0b1000):
        result = (A - B) & 0xFFFFFFFF
    #SLL
    elif(alu_control == 0b0001):
        result = (A << (B & 0x1F)) & 0xFFFFFFFF
    #SLT
    elif(alu_control == 0b0010):
        if(A & 0x80000000):
            signed_A = A - (1 << 32)
        else:
            signed_A = A
        if(B & 0x80000000):
            signed_B = B - (1 << 32)
        else:
            signed_B = B
        result = signed_A < signed_B
    #SLTU
    elif(alu_control == 0b0011):
        result = A < B
    #XOR
    elif(alu_control == 0b0100):
        result = A ^ B
    #SRL
    elif(alu_control == 0b0101):
        result = (A >> (B & 0x1F)) & 0xFFFFFFFF
    #SRA
    elif(alu_control == 0b1101):
        if(A & 0x80000000):
            signed_A = A - (1 << 32)
        else:
            signed_A = A
        result = (signed_A >> (B & 0x1F)) & 0xFFFFFFFF
    #OR
    elif(alu_control == 0b0110):
        result = A | B
    #AND
    elif(alu_control == 0b0111):
        result = A & B
    #default
    else:
        result = 0b0

    return result

async def check(dut, A, B, alu_control):
    dut.A.value = A
    dut.B.value = B
    dut.alu_control.value = alu_control
    await Timer(1, "ns")
    exp_result = expected_result(A, B, alu_control)
    assert int(dut.result.value) == exp_result, f"result wrong: A={A} B={B} alu_control={alu_control} expected {exp_result} got {int(dut.result.value)}"
    if alu_control in (0b1000, 0b0010, 0b0011):
        assert int(dut.eq.value) == (A == B), f"eq wrong: A={A} B={B} alu_control={alu_control} expected {int(A == B)} got {dut.eq.value}"

@cocotb.test()
async def directed_cases(dut):
    cases = [0, 1, 4, 13, 16, 31, 32, 0x7FFFFFFF, 0x80000000, 0xFFFFFFFF, 0xAAAAAAAA, 0x55555555]
    for A in cases:
        for B in cases:
            for alu_control in (opcodes):
                await check(dut, A, B, alu_control)

@cocotb.test()
async def random_cases(dut):
    for _ in range(5000):
        A = random.getrandbits(32)
        B = random.getrandbits(32)
        alu_control = random.choice(opcodes)
        await check(dut, A, B, alu_control)
        await check(dut, A, A, alu_control)