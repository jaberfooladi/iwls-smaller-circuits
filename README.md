# Smaller circuits for functions of the IWLS 2025 contest

[![check](https://github.com/jaberfooladi/iwls-smaller-circuits/actions/workflows/check.yml/badge.svg)](https://github.com/jaberfooladi/iwls-smaller-circuits/actions/workflows/check.yml)

**73 circuits with fewer AND gates than any published circuit I could find, 21.6 % fewer on average.**

The programming contest of the International Workshop on Logic & Synthesis (IWLS) hands out logic functions as truth tables and asks for
circuits made of two-input AND gates and inverters. In 2025 the goal was the smallest number of AND gates. This folder holds circuits for 73 of
the 100 functions that were new that year (ex100 to ex199). I did not enter the contest, and the search may start from a published circuit.

## Check it in one minute

```sh
git clone https://github.com/jaberfooladi/iwls-smaller-circuits
cd iwls-smaller-circuits
python3 check.py
```

The program needs only standard Python and takes a few seconds. It reads every circuit, counts gates and levels, and compares all outputs with
the official truth table on every input pattern. If ABC is installed, ABC computes each truth table a second time. To leave out my copy of the
truth tables, clone the [repository of the contest](https://github.com/alanminko/iwls2025-ls-contest) and run
`python3 check.py --contest iwls2025-ls-contest`. The mark at the top of this page stands for exactly this check, done by GitHub after every change.

## The result in numbers

| Functions with fewer gates | Mean saving on these | Median | Largest | No more levels than the smallest circuit of the contest |
|---|---|---|---|---|
| 73 of 100 | 21.6 % | 14.0 % | 89.0 % | 32 |

Each of the 73 circuits has at least 1 % and at least two AND gates fewer than the smallest published circuit I could find by 28 December 2026.
They are listed in [TABLE.md](TABLE.md), and `sizes.csv` has the published size of all 100 functions. There `contest_gates` and
`contest_levels` belong to the smallest circuit submitted to the contest, and the last four columns to the circuits in this folder.

## Folders

- `circuits/fewest`: the circuit with the fewest AND gates for each of the 73 functions, at any depth (binary AIGER)
- `circuits/flat`: for nine functions a second circuit, larger than the first but no deeper than the smallest circuit of the contest
- `truth`: truth tables of the contest, unchanged

## Read this before you use the numbers

- The search may start from a published circuit, so most of these circuits build on the work of the contest teams.
- The number of AND gates is not chip area. Area also depends on the cell library, the wiring and the timing.
- Of the 73 circuits, 50 are deeper than the smallest circuit of the contest.
- The largest savings are on arithmetic with short floating-point numbers. There the teams had a truth table without a name, and their circuits
  are far from what a designer who knows the operation would draw. I have not compared with such a design.
- The teams worked to a deadline. The comparison is with what they published.

## The functions of 2026

For 60 of the 100 functions of the 2026 contest the same search found circuits with fewer gates than any published one I could find,
16.6 % fewer on average. Fifteen functions of 2025 came back in that set, so four of the 60 are in this folder. The contest of 2027 uses the set of
2026 again, and the other 56 circuits are not here yet.

## Sources of the published sizes

| Source | State | Used for |
|---|---|---|
| [iwls2025-ls-contest](https://github.com/alanminko/iwls2025-ls-contest) | defcf35c | circuits of the teams, truth tables |
| [iwls2026-ls-contest](https://github.com/alanminko/iwls2026-ls-contest) | 91ad493f | circuits for the 15 functions that came back |
| [swear01/iwls-contest](https://github.com/swear01/iwls-contest) | 1ebfa5f3 | sizes stated there for these 15 |
| [benjamin9328/llm-guided-aig-synthesis](https://github.com/benjamin9328/llm-guided-aig-synthesis) | 922d2cd9 | sizes stated there for these 15 |
| [wcmTeemo/iwls2026-monitor](https://github.com/wcmTeemo/iwls2026-monitor) | a98ed909 | sizes stated there for these 15 |

If you know a smaller published circuit, please open an issue with its source and I will correct the table.

The search program is not part of this folder.

Jaber Fooladi
