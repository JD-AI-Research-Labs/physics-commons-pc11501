# Paying for confinement at one site

Put $\rho=\zeta_c(1,\lambda)$ for symmetric nearest-neighbour activated random walk on the line. Let

$$
A_*=\sup_\nu \mathbb E_\nu X_0
$$

over stationary translation-invariant laws $\nu$ with finite second moment and **almost sure spatial density $\rho$**. Here $X_i$ is the active count, $S_i$ the sleeper indicator and $\eta_i=X_i+S_i$. This set includes an all-sleeping Bernoulli configuration. We prove

$$
\limsup_{k\to\infty} k\theta_k\le 2\rho A_* .
\tag{8}
$$

The [current estimate](current.md) also gives an explicit upper bound on $A_*$ strictly below $\rho$. No existence of an active stationary law at criticality is assumed.

## 1. A confined walk

Let $n=2H-1$ be odd. In $[1,n]$ put $h_i=\min(i,2H-i)$ with $h_0=h_{2H}=0$, and $g_i=(h_{i-1}+h_{i+1})/2$. Use this confined jump kernel

$$
Q_{ij}=\frac{h_j}{2g_i}\quad (|j-i|=1).
$$

Each active still jumps at rate one. Outside the midpoint $H$ we have $g_i=h_i$, while $g_H=H-1$. Thus for any path of duration $L$ in this interval, starting with the $k$ particles at $H$, its likelihood under the original dynamics relative to this confined process is

$$
\prod_{\ell=1}^k\frac{H}{h_{x_\ell(L)}}
\cdot (1-1/H)^{N_H(L)}
\ \ge\ (1-1/H)^{N_H(L)} .
\tag{9}
$$

Here the $x_\ell$ are particle positions, $N_H$ counts jumps from $H$, and we use $H\ge2$. The total event rates are unchanged even at the boundary, and the factors in the jump probabilities telescope along each particle trajectory. Sleeping and waking contribute no factors. This comparison concerns paths staying inside the interval under the original dynamics.

We take $L=n^9$ and will choose $k/n$ approaching $\rho$ from above. First we need a survival estimate for the confined process.

## 2. A central interval with killing

Fix $0<\delta<1/2$ and let $D$ consist of the sites with $\delta\le i/(n+1)\le1-\delta$. Suppress incoming particles and kill outgoing jumps at its edges. For any deterministic all-active start on $D$ let $Y_D$ be the final number of particles there. We claim, uniformly over these starts, that for every $\epsilon>0$ there is $c>0$ with

$$
\Pr_Q(Y_D>(\rho+\epsilon)|D|)\le e^{-c|D|}
\tag{10}
$$

for all large $n$.

The following are the inputs used from [PC-11498, version 23f84e7](https://github.com/JD-AI-Research-Labs/physics-commons-pc11498/tree/23f84e740a79d31e64fcc07f3b5de2bbeed4ffc3).

* On a finite network with accessible killing, the retained total from any fixed active input is stochastically bounded above by the retained total from one active per site. This is the [signed-input lemma](https://github.com/JD-AI-Research-Labs/physics-commons-pc11498/blob/23f84e740a79d31e64fcc07f3b5de2bbeed4ffc3/all-dimensions.md#signed-input-on-a-killed-graph), using the consumed instructions of an ordinary stabilization as certificate. Write $\pi_B$ for the law of the final configuration on a killed set $B$ from one active per site.
* For a partition of $D$ into intervals $B$, the probability under $\pi_D$ of any event on their final configurations is at most the probability under $\bigotimes_B\pi_B$ times $\prod_B\Delta_B/\Delta_D$, where $\Delta_B=\det(I-Q_{BB})$. This is [equation (11)](https://github.com/JD-AI-Research-Labs/physics-commons-pc11498/blob/23f84e740a79d31e64fcc07f3b5de2bbeed4ffc3/wired.md#2-a-determinant-bound-on-blocks) there, using the start with two per site to ensure coverage. The proof permits nonuniform kernels. Accessible killing holds here on every such interval.
* For ordinary symmetric jumps killed on leaving an interval of length $l$, the law from one active per site gives an exponential upper tail above $(\rho+\epsilon/2)l$ by [§4 of the same proof](https://github.com/JD-AI-Research-Labs/physics-commons-pc11498/blob/23f84e740a79d31e64fcc07f3b5de2bbeed4ffc3/wired.md#4-exponential-upper-tail-in-a-cube). In dimension one this is also available from [Hoffman, Johnson and Junge, Theorem 8.4 and §§8.3.3–8.3.5](https://arxiv.org/pdf/2406.01731#page=61).

For fixed large $l$, partition $D$ into $J$ intervals of length $l$ and one possible remainder. Throughout $D$, every jump probability differs from $1/2$ by $O_\delta(1/n)$. For a fixed length $l$, the killed stabilization law from one active per site thus converges uniformly over placements to the symmetric one. Indeed the state space is finite and absorption has probability bounded below within a fixed number of steps uniformly near the symmetric kernel, by directing particles to the sink. For all sufficiently large $l$ and then sufficiently large $n$ the probability of exceeding $(\rho+\epsilon/2)l$ on each full interval is therefore at most $e^{-c_\epsilon l}$, with $c_\epsilon>0$ independent of $l$.

The determinant $\Delta_B$ for an interval $B$ equals the probability of no cycle formed by one independent arrow per site, as in the second input. On a line the acyclic choices point left on a prefix and right on its complement. Thus

$$
\Delta_B\le (|B|+1)2^{-|B|}e^{O_\delta(|B|/n)},\qquad
\Delta_D\ge 2^{-|D|}e^{-O_\delta(|D|/n)}
$$

by taking all arrows right for the lower bound. The factor in the second input is at most $e^{O_\delta(1)}(l+1)^{J+1}$. For the event in (10), at least $\epsilon J/4$ full intervals must exceed their threshold when $n$ is large, since no site retains more than one particle. Under the product law the probability is at most $2^J\exp(-c_\epsilon l\epsilon J/4)$. Choose $l$ large enough to absorb the determinant and combinatorial factors. This proves (10).

## 3. Long survival and return

Fix $\rho<m<1$, and take $k/n\to m$. Choose $\delta,\epsilon>0$ so small that $k-(n-|D|)>(\rho+\epsilon)|D|$ for large $n$. In the confined process let $E$ denote survival up to $L=n^9$ from the pile at $H$. We have

$$
\Pr_Q(E)=1-o(1).
\tag{11}
$$

Indeed by time $L$ the expected jump count is at most $kL$, so with probability tending to one there are at most $n^{12}$ jumps. If extinction occurs, move all arrivals from the exterior of $D$ to the beginning in the stack stabilization on $D$ with outgoing jumps killed. For the actual input this recovers the final configuration in $D$ by the abelian property, as in [Rolla §2](https://arxiv.org/pdf/1906.05037). There are at most $(n^{12}+1)^2$ possible pairs of import counts, one per endpoint. For each fixed pair (10) applies without conditioning the stacks on the realized imports. Extinction would leave more than $(\rho+\epsilon)|D|$ inside. The union bound proves (11).

Select odd $n=n(k)$ by a diagonal choice with $k/n\to\rho$ and (11) still true. For example take $m_j\downarrow\rho$ in $(\rho,1)$, choose $n$ the nearest odd integer to $k/m_j$, and require $k\ge K_j$ large enough for failure probability at most $1/j$ and density error at most $1/j$ at that index. Increase the $K_j$ strictly and use the largest available index. For $\rho>0$ see [Rolla §1.5](https://arxiv.org/pdf/1906.05037). The strict upper bound $\rho<1$ on the line is due to [Hoffman, Richey and Rolla](https://arxiv.org/abs/2009.09491).

Write $a_H=L^{-1}\int_0^L\mathbb E_Q X_H(t)\,dt$. The mean number of jumps from $H$ is $L a_H$. By (9) and conditional Jensen, the original probability of survival in the interval through time $L$ is at least

$$
\Pr_Q(E)\exp\left[\log(1-1/H)\frac{L a_H}{\Pr_Q(E)}\right].
$$

From any such surviving state one can return to the original pile in one time unit with probability at least $\exp(-C_\lambda n^2\log n)$, uniformly in the state. Send an active particle on a sweep of the occupied interval to wake all sleepers, then send all particles to $H$. This takes at most $C n^2$ prescribed nearest-neighbour moves inside $[1,n]$. Partition the unit into $C n^2$ equal slots. For each required move the jump rate in the selected direction is at least $1/2$, and the total rate is bounded by $(1+\lambda)k$ before and after the jump. Requiring exactly this move and no other event in the slot, and no events in unused slots, gives the stated bound.

The Markov property allows arbitrarily many repetitions of this return path construction at fixed $k$. Taking the long-time exponent first gives

$$
\theta_k\le
\frac{-\log\Pr_Q(E)-\log(1-1/H)L a_H/\Pr_Q(E)+C_\lambda n^2\log n}{L+1}.
$$

By [the current estimate](current.md), $\limsup a_H\le A_*$. Since $k/H\to 2\rho$, this proves (8).
