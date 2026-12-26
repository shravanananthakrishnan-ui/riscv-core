# Adder Comparison: Baseline, CLA and Brent-Kung

## Aim
The aim of this comparison is to decide which of the three adder designs will suit the core best.
I wanted a design with a reasonable tradeoff between speed and area, without either one overshadowing the other.

## Designs
- **Baseline adder (`+`):** The structure is left to the synthesis tool. Its depth after synthesis suggests that it ended up close to a ripple-carry design.
- **Carry-lookahead adder (CLA):** This design uses 4-bit blocks, with generate and propagate signals to compute the carries. A second level of lookahead computes the carry into each block.
- **Brent-Kung adder:** This design also uses generate and propagate signals, but instead of fixed blocks, it combines them in a tree structure.

## Verification
The testbenches were written in Python using cocotb.
Each one compares the hardware outputs with a Python reference model of the expected result, using both directed and random test cases.
The directed cases cover edge cases that require specific inputs.
I also deliberately changed the RTL logic to check that the testbenches would catch errors.

## Method
I used Yosys 0.52.
First, I synthesised the designs using generic gates, which gave me the topological length and cell count of each.
This was not enough to make a final decision, so I then mapped the designs to the sky130 standard cell library.
This gave the delay and area of each design, from which I compared the area × delay.

## Results
| Adder | Delay (ps) | Area (µm²) | Area × delay (×10⁶) | Generic cells | Depth |
|---|---:|---:|---:|---:|---:|
| Baseline (`+`) | 2330 | 1853 | 4.32 | 272 | 57 |
| CLA | **1951** | 2519 | 4.91 | 286 | 31 |
| Brent-Kung | 2156 | 2112 | 4.55 | 241 | 45 |

## Observations
The Brent-Kung adder had a topological length of 45, which was more than I expected.
I also did not expect the CLA to be faster than the Brent-Kung prefix adder, and the area difference between the two was not very large.

## Decision
I have decided to go with the carry-lookahead adder, as it has the shortest delay of the three designs.
It is about 19% larger than the Brent-Kung adder. However, I am building this processor to eventually be taped out at 180 nm, and the area saved by choosing Brent-Kung (about 400 µm²) is only around 0.01% of even the smallest die (2 × 2 mm²).
For an increase in speed of about 10%, this is a fair tradeoff.