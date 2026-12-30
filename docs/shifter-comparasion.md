# Shifter Comparison: Basic and Data-Reversal Barrel Shifters

## Aim
The aim of this comparison is to decide which of the two shifter designs is a better fit for the core, and to see how reversal changes the area and performance of the shifter unit.

## Designs
The data-reversal design follows Pillmeier et al., "Design Alternatives for Barrel Shifters". The core only uses SLL, SRL and SRA.
- **Basic barrel shifter:** A standard barrel shifter built from layers of 2-to-1 muxes. Each operation has its own set of muxes, which fill with either 0 or the sign bit of the input. A final mux selects the result.
- **Data-reversal barrel shifter:** All three operations use one set of right-shifting muxes instead of three. One row of muxes reverses the input and another reverses the output. Two control signals, `left` and `arith`, select a logical left shift or an arithmetic right shift. If both are 0, the operation is a logical right shift.

## Verification
The testbenches were written in Python using cocotb.
For a fair comparison, both modules have the same ports and were tested with the same testbench. Both passed all directed and random cases.

## Method
Synthesis was done using Yosys 0.52.
At first I ran both designs without buffering and found a large difference in both area and delay, which I had not expected.
For a fairer test, I added buffering to both designs to handle high fan-out. This increased the area by about 15% and reduced the delay by over 40% in both, but the data-reversal shifter still had better numbers in both area and delay.

## Results
### Without buffering (original run)
| Shifter | Delay (ps) | Area (µm²) | Area × delay (×10⁶) |
|---|---:|---:|---:|
| Separate (basic) | 2363 | 4046 | 9.56 |
| Data-reversal | **1978** | **2660** | **5.26** |

Data-reversal is 16% faster and 34% smaller.

### With buffering
| Shifter | Delay (ps) | Area (µm²) | Area × delay (×10⁶) |
|---|---:|---:|---:|
| Separate (basic) | 1341 | 4664 | 6.25 |
| Data-reversal | **1142** | **3045** | **3.48** |

Data-reversal is 15% faster and 35% smaller.

## Observations
The data-reversal design had a far smaller area, which I expected. I did not expect the delay: I thought the reversal shifter would be slower, but it was both faster and smaller. Both designs have the same number of mux levels, and buffering did not remove the gap, so I have not yet found the cause.

## Decision
I have decided to use the data-reversal barrel shifter in my core.
With buffering, it uses 35% less area and is about 15% faster than the basic shifter.