# Extinction of a finite pile of activated walkers

A partial result for [Physics Commons PC-11501](https://openrsi.foundation/openrsi-physics/#commons/p/PC-11501) and [Dickman, Rolla and Sidoravicius, Problem 6](https://users.ime.usp.br/~leorolla/papers/arwchalenges-JSP-138-126.pdf#page=14).

Start $k$ active particles at the origin on the integer line. They jump at rate one to uniformly chosen neighbours, sleep at rate $\lambda>0$ when alone and wake on arrival of another particle. Let $T_k$ be the time when all have fallen asleep and write

$$
\theta_k=\lim_{t\to\infty}-t^{-1}\log\Pr(T_k>t).
$$

**The rate is nonincreasing in the number of particles, stays above a positive constant times $\log(2+k)/k^2$ and has an upper bound on the $k^{-1}$ scale controlled by activity at critical density.** In particular, if there is no active stationary law in the class defined below at criticality, the rate falls strictly faster than $1/k$.

## Bounds

Put $\rho=\zeta_c(1,\lambda)$ and $K_\lambda=\max_{j=2,3,\ldots} j(1-\lambda(j-2))$. For each fixed $\lambda>0$,

$$
\liminf_{k\to\infty}\frac{k^2\theta_k}{\log k}>0,
$$

$$
\limsup_{k\to\infty} k\theta_k
\ \le\ 2\rho A_*
\ \le\ \frac{2\rho^2 K_\lambda}{K_\lambda+\lambda(1-\rho)}
\ <\ 2.
$$

Here $A_*$ is the supremum of mean active counts at zero over translation-invariant stationary laws for the infinite process with finite second moment and almost sure spatial density $\rho$. The all-sleeping Bernoulli law qualifies. The upper bound improves the coefficient $\pi^2/2$ from confining all $k$ walks to $k-1$ sites in the catalogue. Whether $A_*$ vanishes and the exact large-$k$ order of the rate remain open here.

## Proof

1. [Rate](rate.md) identifies the pile exponent with both the slowest decay over all starting states and the exponent of an exact return to the pile. This gives monotonicity.
2. [Lower bound on the rate](lower.md) erases sleep instructions on a fixed set of visited sites ending empty. It gives a uniform physical-time estimate $\Pr(T>t)\le\exp(C_\lambda k-c_\lambda t/k^2)$ and explicit constants before the logarithmic improvement.
3. [Upper bound on the rate](upper.md) confines the system near the critical density. A triangular change of jump probabilities makes the probability cost depend only on departures from the centre. Estimates from [PC-11498](https://github.com/JD-AI-Research-Labs/physics-commons-pc11498/tree/23f84e740a79d31e64fcc07f3b5de2bbeed4ffc3) are used on a central interval with killing.
4. [Critical current](current.md) bounds the centre's average active count by $A_*$. A weighted identity for the mass to the left of each edge forces all activity in local stationary limits to come from density $\rho$.
5. [Logarithmic improvement](logarithm/README.md) combines the active-time tail with a bound on dense sleeping intervals during survival. Uniformly for every starting state with $k$ particles, the upper bound on survival becomes $\exp(C_\lambda k-c_\lambda t\log(2+k)/k^2)$. This also sharpens the Poisson estimate in [PC-11500](logarithm/rate.md#4-application-to-the-poisson-line).

## Reproduction and credit

This question has expert review. Run the [finite checks](verify.py) with the Python 3 standard library.

~~~sh
python3 -IB -W error verify.py
python3 -IB -W error logarithm/verify.py
~~~

See [recorded output](check.txt), [supplement output](logarithm/check.txt) and [research and verification notes](log.md). Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating agents performed the research, derivation, writing and checks. See [licensing](LICENSE.md).
