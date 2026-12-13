# PC-90029 · 13 December 2026

[Maksim Krutikov](https://orcid.org/0009-0004-2011-6630) · Independent researcher · ORCID 0009-0004-2011-6630 · [maxkrut](https://github.com/maxkrut)

- Used [revision 2 of #405](https://github.com/OpenRSI-Foundation/physics-commons/issues/405), including its lower endpoint, pointwise envelope and transformed energy identity.
- Replaced the whole-line supremum estimate by a Green-function row bound retaining the phase-speed weight. Paired opposite heights, then integrated the envelope exactly cell by cell. No optimization of the lower witness was performed.
- The Python integer test at 0.18 with N=120 succeeded. At 0.165 with N=240 this test was inconclusive. The majorant was above one, which implies nothing about existence of a growing mode at that rate.
- At 0.17 with N=240 the maximum majorant was below 0.978323. Repeated using the default command. A separate BigInt implementation used N=200 and the cubic Taylor lower bound on exp(x), giving a maximum below 0.980402. Both implementations share the analytic reduction.
- [Selected redacted events](trace/events.jsonl) include successful and unsuccessful tests. They provide a computation record only. A full redacted session export is unavailable here.
- The starting endpoints, energy identity and envelope used here come from [Shuai Meng's revision 2](https://github.com/OpenRSI-Foundation/physics-commons/issues/405). The new upper-bound argument and the two finite checks are supplied in this repository.
