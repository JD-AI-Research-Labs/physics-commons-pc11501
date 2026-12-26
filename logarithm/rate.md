# A logarithm in the extinction exponent

Use the symmetric process on the integer line with jump rate one and sleep rate $\lambda>0$ when alone. Let $T$ be extinction time. For constants $C,c>0$ depending only on $\lambda$, we prove

$$
\sup_\eta \Pr_\eta(T>t)
\ \le\ \exp\left(C k-c\frac{t\log(2+k)}{k^2}\right)
\quad(k\ge1,\ t\ge0),
\tag{3}
$$

uniformly over all initial states with $k$ particles, including sleepers. In particular for the [pile exponent](../rate.md),

$$
\liminf_{k\to\infty}\frac{k^2\theta_k}{\log k}>0.
$$

## 1. Active time

Fix the initial state. Write $A$ for the active count, $V_t=\int_0^t A(s)\,ds$ and $V_\infty=\lim_{t\to\infty}V_t$. The [escape estimate and restart proof](../lower.md) give

$$
\Pr_\eta(V_\infty>v)\le \exp(C_0 k-c_0 v/k^2)
\quad(v\ge0).
\tag{4}
$$

Here are details of the time change. In the proof of (1) there, if no particle ever reaches displacement $L$, its total active time is bounded by the exit time of its free path. Hence that estimate holds for $V_\infty>v$ with $v$ in place of elapsed time. The bound for reaching displacement $L$ already applies at any time.

Take $p=\lambda/(1+\lambda)$, $L=\lceil 2k/p\rceil$ and $s=\pi/4$ in that estimate. Its first term is at most $e^{-c' k}$ for all sufficiently large $k$, since the binary relative entropy satisfies $D(k/L\Vert p)\ge D(p/2\Vert p)>0$. The second at $v=C' k^3$ is at most $e^{-c' k}$ after taking $C'$ large, using $1-\cos(s/L)\ge c''/k^2$. Thus the probability of exceeding a block of $C'k^3$ active time is at most $e^{-c''' k}$. For the finitely many remaining $k$, choose $L$ large and then $v$ large to get a bound below one. For one particle this follows directly from rate-$\lambda$ extinction. Increase $C'$ and decrease $c'''$ once to cover all sizes.

Restart at the first time $V_t$ reaches each successive multiple of $C'k^3$. These are stopping times. Exceeding any multiple requires hitting the preceding one before extinction. The strong Markov property gives the product bound for successive full blocks by uniformity over starting states. Dropping a fraction of a block costs at most $c''' k$ in the exponent, proving (4).

Condition now on $E=\{T>t\}$, assuming $\Pr_\eta(E)>0$. Put $\mathbb Q=\Pr_\eta(\cdot\mid E)$ and $\mathcal H=-\log\Pr_\eta(E)$. Integrating the minimum of one and $\exp(\mathcal H+C_0 k-c_0 v/k^2)$ gives

$$
\mathbb E_{\mathbb Q}V_t\le C k^2(\mathcal H+k).
\tag{5}
$$

## 2. A short route to extinction

Fix $b=(1+\zeta_c(1,\lambda))/2<1$. For a positive integer $m$ put $L=\lceil 4m/(1-b)\rceil$ and $B=m^5$. Use the [weighted count $Z_L$](quiet.md) of dense inactive intervals next to active sites. We claim that from every state satisfying

$$
A\le m,\qquad Z_L\le m
\tag{6}
$$

the chance under the ordinary dynamics of extinction by time $B$ is at least $e^{-Cm}$, for all large $m$. The constants and lower threshold on $m$ are independent of $k$.

**Reserve destinations.** Leave one particle at each occupied site and list the excess particles in any deterministic order. There are at most $m$. For each excess at $x$, reserve the nearest originally empty site still unreserved, breaking ties to the right. Let $d$ be that distance and include the whole interval $[x-d,x+d]$ in a set $W$. Every originally empty site in the interior was reserved earlier. The union $W$ therefore contains at most $2m$ originally empty sites, counting all reservations and at most one other endpoint per interval.

Each connected component of $W$ contains an active origin. Split it into active sites and maximal inactive stretches, each of which has an active neighbour at one end. No stretch has length at least $L$. Otherwise its first $L$ sites from such a neighbour contain at most $2m$ holes, giving density at least $1-2m/L>b$, a contribution of $L>m$ to $Z_L$. Of the shorter stretches, those of density greater than $b$ have combined length at most $Z_L$. The total length of the others is bounded by the number of holes divided by $1-b$. Hence

$$
|W|\le 2m+2m/(1-b).
\tag{7}
$$

This also covers the empty union when there is no excess.

**Use the stacks.** Process the excess particles in reservation order. For each, follow the arrows until reaching either endpoint of its own interval, passing over sleep attempts with company. On all previous successes each interior site is occupied, because every originally empty interior site was reserved earlier and filled. Other initial excess particles can wait. At every departure there is company, also when a sleeper was just awakened. The prescribed endpoint is still vacant since earlier successful routes filled only their own destinations. Require the prescribed endpoint to be reached first. This succeeds with conditional probability $1/2$ by symmetry and freshness of unused instructions, regardless of overlaps.

The mean number of jumps to either endpoint is $d^2$ by gambler's ruin, so the mean number of instructions including sleep attempts is $(1+\lambda)d^2$. Requiring also at most $4(1+\lambda)d^2$ instructions leaves conditional probability at least $1/4$ by Markov's inequality. After these routes there are only singletons, with at most $|W|+m$ active. Require the next instruction at every active site to be sleep. The joint success probability is at least $4^{-m}p^{|W|+m}\ge e^{-Cm}$ and the legal stabilization uses at most $C m^3$ instructions by (7).

Take a finite box containing $W$ and the original support. On success no particle leaves it in the chosen order. The [abelian property and least action, Rolla Lemmas 2.1 and 2.4](https://arxiv.org/pdf/1906.05037#page=13) bound the physical legal order on these stacks by the same instruction counts site by site. Thus no exit occurs in the physical order either, and it agrees with the full line. Holding times are independent unit exponentials divided by the current total instruction rate $(1+\lambda)A\ge1$ before extinction, using exponentials independent of the stacks and of the choice of active particles. Even conditional on the successful stack event the mean time is at most $C m^3$. Markov's inequality leaves probability at least $1/2$ of finishing by $B$, proving the claim with a changed $C$.

## 3. Cost of long survival

Use the physical history filtration $\mathcal F_s$ and let

$$
h(s)=\mathbb E_{\mathbb Q}\log\frac{\Pr_\eta(E\mid\mathcal F_s)}{\Pr_\eta(E)} .
$$

This is nondecreasing from zero to $\mathcal H$, as in [the entropy argument](quiet.md#4-charging-the-change-of-law). At every deterministic $s\le t-B$, the entropy increment to $s+B$ is the $\mathbb Q$-average of conditional relative entropy on that time interval. Under $\mathbb Q$ the process must survive through $s+B$. On histories satisfying (6) at $s$, the probability of doing this in the ordinary process is at most $1-e^{-Cm}$ by §2 and the Markov property. The relative entropy against that law is at least $-\log(1-e^{-Cm})\ge e^{-Cm}$ by restricting to the survival event. Consequently

$$
e^{-Cm}\mathbb Q\big(A(s)\le m,\ Z_L(s)\le m\big)
\le h(s+B)-h(s).
$$

Integration gives at most $B e^{Cm}\mathcal H+B$ expected time in (6), including the last $B$ units or the entire interval if $t<B$. Outside (6) we have $A+Z_L>m$. Hence by [the inactive interval estimate (1)](quiet.md) and (5),

$$
\begin{aligned}
m t
&\le \mathbb E_{\mathbb Q}\left[V_t+\int_0^t Z_L(s)\,ds\right]
  +m B(1+e^{Cm}\mathcal H)\\
&\le C_1 k^2(\mathcal H+k)+C_1 k L^5(1+\mathcal H)
  +m B(1+e^{Cm}\mathcal H).
\end{aligned}
$$

Choose $m=\lfloor\alpha\log(2+k)\rfloor$ with $0<\alpha C\le1$. For all sufficiently large $k$, $m$ meets the threshold in §2 and both $k L^5$ and $m B e^{Cm}$ are $O(k^2)$. Thus $\mathcal H\ge c t\log(2+k)/k^2-C_2 k$ with the same constants for all these sizes and times. The finitely many smaller sizes follow from (4) and $T\le V_\infty$, reducing $c$ once. This proves (3).

## 4. Application to the Poisson line

In [PC-11500](https://github.com/JD-AI-Research-Labs/physics-commons-pc11500/blob/c310d804df3fc74de0231930628acbe24426050f/line/tail.md), start the symmetric process from independent Poisson active counts of mean $0<\zeta<\zeta_c(1,\lambda)$ on the line. Let $T_0$ be the last time of activity at zero. Then

$$
F(\zeta)=\liminf_{t\to\infty}
\frac{-\log\Pr_\zeta(T_0>t)}{(t\log t)^{1/3}}>0,
\qquad
\liminf_{\zeta\downarrow0}\frac{F(\zeta)}{\log^{2/3}(1/\zeta)}>0.
\tag{8}
$$

Use [Shmalo's cut estimate, verified for the line here](https://github.com/JD-AI-Research-Labs/physics-commons-pc11500/blob/c310d804df3fc74de0231930628acbe24426050f/line/cuts.md) and the localization in §§1–2 of the cited PC-11500 proof. Missing a cut among the nearest $r$ edges on either side costs at most $C_\zeta e^{-c_\zeta r}$, with constants uniform when $\zeta\le p/2$. Otherwise there is an interval $J\subset[-r,r]$ containing zero without boundary crossings. On this event late activity implies survival past $t$ in the isolated process started from the particles in $J$ and run on the whole line with common clocks. Use its unconditional law for each candidate $J$, dropping the cut restriction. The comparison holds first in finite boxes, passing to finite observation times on the line and then to infinite horizon as in the cited proof.

Put $R=(t\log t)^{1/3}$ and take $r=\lfloor\delta R\rfloor$ with small fixed $\delta>0$. The initial count in each $J$ exceeds $4r$ with probability at most $C'e^{-c' r}$ by the Poisson tail since $\zeta<1$. For counts $1\le k\le4r$, use (3) and monotonicity of $\log(2+k)/k^2$ to bound survival by $\exp(4Cr-ct\log(2+4r)/(16r^2))$. As $\log r/\log t\to1/3$, choosing $\delta$ small gives an exponential bound in $r$. Summing over at most $(2r+1)^2$ intervals proves the first assertion.

For small $\zeta$, put $u=\log(1/\zeta)$ and instead take $r=\lfloor\delta u^{2/3}R\rfloor$. The probability of exceeding $r/u$ particles in $J$ is at most $(3e\zeta u)^{r/u}\le e^{-r/2}$ for all sufficiently large $u$, since the mean is at most $3r\zeta$. For smaller positive counts, (3) gives at most

$$
\exp\left(Cr/u-ct\,u^2\log(2+r/u)/r^2\right).
$$

At each fixed $u$, the ratio of the logarithm in the negative term to $\log t$ tends to $1/3$. The negative term divided by $r$ therefore tends to $-c/(3\delta^3)$ independently of $u$. A single sufficiently small $\delta$ gives an exponential bound in $r$ with uniform exponent for large $u$ and then sufficiently large $t$ depending on $u$. The same summation proves the second assertion.
