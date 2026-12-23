SIM ?= icarus
TOPLEVEL_LANG = verilog

DUT ?= cla_lookahead

VERILOG_SOURCES = $(PWD)/rtl/$(DUT).sv
COMPILE_ARGS += -g2012

COCOTB_TOPLEVEL = $(DUT)
COCOTB_TEST_MODULES = test_$(DUT)

export PYTHONPATH := $(PWD)/tb:$(PYTHONPATH)

include $(shell cocotb-config --makefiles)/Makefile.sim