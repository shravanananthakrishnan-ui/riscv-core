import cocotb 
from cocotb.triggers import Timer

@cocotb.test()
async def exhaustive(dut):
    for a in range(16):
        for b in range(16):
            for cin in range(2):
                dut.A.value = a
                dut.B.value = b
                dut.Cin.value = cin
                await Timer(1, "ns")

                total = a + b + cin
                exp_s = total & 0xF
                exp_cout = total >> 4
                exp_p = int((a ^ b) == 0xF)
                exp_g = (a + b) >> 4

                assert int(dut.S.value) == exp_s, f"S wrong: a={a} b={b} cin={cin} expected {exp_s} got {int(dut.S.value)}"
                assert int(dut.Cout.value) == exp_cout, f"Cout wrong: a={a} b={b} cin={cin} expected {exp_cout} got {int(dut.Cout.value)}"
                assert int(dut.P_block.value) == exp_p, f"P_block wrong: a={a} b={b} cin={cin} expected {exp_p} got {int(dut.P_block.value)}"
                assert int(dut.G_block.value) == exp_g, f"G_block wrong: a={a} b={b} cin={cin} expected {exp_g} got {int(dut.G_block.value)}"