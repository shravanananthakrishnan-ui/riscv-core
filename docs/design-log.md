# Design Log

## 2026-12-04: Environment setup

**Progress:** Installed WSL2 with Ubuntu, VS Code, git, Icarus Verilog, cocotb. Created the Github repository and pushed the first commit.

**Problem:** WSL would not start at launch. The Error said virtualization was disabled.

**Fix:** Enabled virtualization in BIOS and restarted.

**Learned:** WSL2 requires hardware virtualization to be enabled. Check Task Manager > Performance > CPU before starting next time.

**Next:** Write the 32-bit ALU (rtl/alu.sv) and test it with cocotb.