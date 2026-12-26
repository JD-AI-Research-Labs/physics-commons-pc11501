# An improved lower bound on the extinction rate

This supplement to [PC-11501](../README.md) improves the lower bound on the exponential rate of extinction for symmetric activated random walk on the integer line. For every fixed sleep rate $\lambda>0$, there are constants $c,C>0$ such that

$$
\sup_\eta\Pr_\eta(T>t)\le\exp(Ck-ct\log(2+k)/k^2)
\quad(k\ge1,\ t\ge0),
$$

where the supremum is over all states with $k$ particles. Thus the pile rate is at least of order $(\log k)/k^2$. The upper bound remains of order $1/k$. The precise asymptotic is open here.

The [inactive interval estimate](quiet.md) controls how much time a few active walkers can spend next to long, densely sleeping intervals, even under conditioning on survival. The [main proof](rate.md) uses this to reserve a vacant destination for each excess particle. When there are at most $m$ active walkers and nearby dense intervals are sufficiently small, the chance of rapid extinction is at least $\exp(-Cm)$. Taking $m$ proportional to $\log k$ gives the improved exponent.

[The application to PC-11500](rate.md#4-application-to-the-poisson-line) gives $\Pr_\zeta(T_0>t)\le\exp[-c_\zeta(t\log t)^{1/3}]$ for all large $t$ at every fixed strictly subcritical positive Poisson density on the line. It also quantifies the gain at low density. The exact decay remains open.

Run the [finite checks](verify.py) in this directory with the Python 3 standard library.

~~~sh
python3 -IB -W error verify.py
~~~

See [output](check.txt), [research and review notes](log.md) and [licensing](../LICENSE.md). Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating agents performed the research, derivation, writing and checks.
