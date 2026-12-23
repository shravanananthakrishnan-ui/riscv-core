SIM ?= icarus
TOPLEVEL_LANG = verilog

DUT ?= cla_lookahead

SIM_BUILD = sim_build_$(DUT)

VERILOG_SOURCES = $(PWD)/rtl/$(DUT).sv
COMPILE_ARGS += -g2012

COCOTB_TOPLEVEL = $(DUT)
COCOTB_TEST_MODULES = test_$(DUT)

export PYTHONPATH := $(PWD)/tb:$(PYTHONPATH)

include $(shell cocotb-config --makefiles)/Makefile.sim

ifeq ($(DUT),adder_cla)
VERILOG_SOURCES += $(PWD)/rtl/cla_block.sv $(PWD)/rtl/cla_lookahead.sv
endif