# PC-90029 · Uniform upper endpoint 0.17

[Maksim Krutikov](https://orcid.org/0009-0004-2011-6630) · Independent researcher · ORCID 0009-0004-2011-6630 · [maxkrut](https://github.com/maxkrut)

The [proof](submission/proof.md) and [integer verifier](verify.py) give $\Gamma_*\le17/100$ for the continuous Taylor–Goldstein problem. With the lower endpoint supplied in [proposal #405, revision 2](https://github.com/OpenRSI-Foundation/physics-commons/issues/405), the interval is $[0.07349546544,0.17]$. Its width is smaller by $1/\sqrt{12}-17/100$. This partial result leaves the desired width of 0.001 open.

The proof keeps the phase-speed denominator in the proposal's energy inequality. A whole-line Green function and reflection reduce the upper test to a one-dimensional integral over a known positive measure. We bound every cell from above using integer arithmetic, including all endpoints.

Run the following command here with standard Python 3.9 or later.

~~~sh
python -I -B verify.py
~~~

A second implementation in [crosscheck.mjs](crosscheck.mjs) uses a different mesh of 200 intervals per unit, integer precision $10^{10}$ and the bound $e^x\ge1+x+x^2/2+x^3/6$ for $x\ge0$. The algebraic cumulative mass is reduced to one rational polynomial. Run `node crosscheck.mjs` and compare the [second output](crosscheck.txt). This cross-check shares the mathematical argument above.

Compare [output](check_output.txt) and [work log](log.md). The script checks the finite inequalities only. The analytic reduction requires mathematical review. The original lower certificate has not been independently rerun. Background consulted on shear instability [arXiv:1512.00963](https://arxiv.org/abs/1512.00963). AI assistance by OpenAI Codex (GPT-6).
