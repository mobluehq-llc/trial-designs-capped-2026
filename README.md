# Two-stage single-arm trial designs under a sample-size cap

This record gives two-stage designs for 88 challenges (61 distinct designs; some serve more than one rule set) for single-arm phase II trials with a binary outcome (response or no response). Each design has a lower expected number of patients, when the treatment does not work, than every published design we could check against the same rules and cap.

## The rules

These are the open challenges in the "Adaptive two-stage designs capped at Simon's optimal N" and "capped at Simon's minimax N" sections of the MOBLUEHQ trials record board (https://www.mobluehq.com/blog#trials).

- Test H0: p = p0 against p = p1, with exact type I error at most 0.05 at p0 and exact power at least 80% or 90% at p1.
- The maximum number of patients may not exceed the total size of Simon's optimal design, or of Simon's minimax design, for the same setting.
- Each setting has three rule sets: any stage-2 rule; conditional type I error (at p0) non-decreasing in the stage-1 responses; stage-2 size non-increasing in the stage-1 responses.
- The goal is the lowest expected number of patients under p0 (EN0).

## The result

In version 1.0, all 86 open challenges on the board were beaten under the board's rules; see the caveats below. EN0 is lower by 0.08 to 10.1 patients (median 1.34). Every design stops early for efficacy only above a threshold, the usual form.

These designs beat the best published design we found under these rules. They are not a new method: Kunzmann & Kieser (2016) showed that unrestricted adaptive two-stage designs can beat restricted ones such as Simon's, and most of the designs beaten here come from restricted families. We make no claim that any design is optimal. Two caveats, also noted on the board. For 61 challenges Englert & Kieser report a lower value for a design whose maximum size is not printed, so we could not test it against the cap. For 10 challenges a published design fits the cap but is not printed, so we could not check it against the rule set; in one of these (p0 0.1, p1 0.25, 80% power, Simon-optimal cap, rule set 2) its printed value, 24.49, cannot be distinguished from ours, 24.4947, so this one may be a tie.

The designs of version 1.0 were found with AL, the automated learning software developed by MOBLUEHQ, using stock solvers (OR-Tools CP-SAT, cross-checked with HiGHS). Every design was checked in exact arithmetic; the included checker recomputes every value.

## Version 1.1

Adds one design for two more challenges in the "capped at Simon's optimal N" section: p0 0.2, p1 0.4, 80% power, at most 43 patients, under the rule sets "any stage-2 rule" and "conditional type I error non-decreasing". Its EN0 is 19.9234, against 20.4765 for the optimal adaptive design in Table 3 of Shan et al. (2016). Credited to Adam Faust, MOBLUEHQ. It does not meet the third rule set (stage-2 size non-increasing).

## Check it yourself

```
python3 check_designs.py open_cap_designs.json
```

The checker uses only the Python standard library and exact fractions. It recomputes type I error, power, EN0 and the maximum size for every design, checks the rule set, and compares EN0 with the reference value and cap stored in the file. It prints `VERDICT: PASS (88/88)`.

- `open_cap_designs.json`: every design, with exact type I error, power and EN0 as fractions, and the reference it beats. Format of Kunzmann & Kieser (2016): after x1 stage-1 responses, the trial stops to accept (`"inf"`), stops to reject (`"-inf"`), or continues to `n_by_x1[x1]` patients in total and rejects H0 when total responses exceed `c_by_x1[x1]`.
- `open_cap_designs.csv`: one summary row per challenge.

## References

- Simon R. (1989). Optimal two-stage designs for phase II clinical trials. Controlled Clinical Trials 10:1–10.
- Shan G., Wilding G.E., Hutson A.D., Gerstenberger S. (2016). Optimal adaptive two-stage designs for early phase II clinical trials. Statistics in Medicine. https://doi.org/10.1002/sim.6794
- Shan G., Zhang H., Jiang T. (2016). Minimax and admissible adaptive two-stage designs in phase II clinical trials. BMC Medical Research Methodology. https://doi.org/10.1186/s12874-016-0194-3
- Englert S., Kieser M. (2013). Optimal adaptive two-stage designs for phase II cancer clinical trials. Biometrical Journal 55:955–968. https://doi.org/10.1002/bimj.201200220
- Kunzmann K., Kieser M. (2016). Optimal adaptive two-stage designs for single-arm trials with binary endpoint. arXiv:1605.00249.

## Author note

Adam Faust is an amateur in this field, with no formal training or publications in it; that should invite scepticism. Corrections are welcome. Competing interest: he is the founder of MOBLUEHQ, Inc., which develops trials software.

## Licence

CC BY 4.0 for the designs; the checker is MIT.
