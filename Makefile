SIM ?= icarus
TOPLEVEL_LANG = verilog
DUT ?= adder_cla

SIM_BUILD = build/$(DUT)
export COCOTB_RESULTS_FILE = $(SIM_BUILD)/results.xml

VERILOG_SOURCES = $(shell find $(PWD)/rtl -name $(DUT).sv)
ifeq ($(DUT),adder_cla)
VERILOG_SOURCES += $(PWD)/rtl/alu/adder/cla_block.sv $(PWD)/rtl/alu/adder/cla_lookahead.sv
endif

ifeq ($(DUT),alu)
VERILOG_SOURCES += $(PWD)/rtl/alu/adder/adder_cla.sv $(PWD)/rtl/alu/adder/cla_block.sv $(PWD)/rtl/alu/adder/cla_lookahead.sv $(PWD)/rtl/alu/comparator_unit.sv $(PWD)/rtl/alu/logical_unit.sv $(PWD)/rtl/alu/shifter/shifter_rev_unit.sv
endif
COMPILE_ARGS += -g2012

COCOTB_TOPLEVEL = $(DUT)
COCOTB_TEST_MODULES = test_$(DUT)

TB_DIRS := $(shell find $(PWD)/tb -type d -printf '%p:')
export PYTHONPATH := $(TB_DIRS)$(PYTHONPATH)

include $(shell cocotb-config --makefiles)/Makefile.sim