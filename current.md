# The critical current controls the centre of the confined process

Use the confined jump kernel $Q$, the functions $h,g$, the midpoint $H$ and $L=n^9$ from [the upper bound](upper.md). In this argument any starting configurations with $k/n\to\rho$ are allowed. The average $\langle\cdot\rangle$ denotes expectation averaged in time over $[0,L]$, with no conditioning on survival. Write $a_i=\langle X_i\rangle$ and $A=\sum_i a_i$. We prove

$$
\limsup a_H\le A_*
\le \frac{\rho K_\lambda}{K_\lambda+\lambda(1-\rho)},
\qquad
K_\lambda=\max_{j=2,3,\ldots}j(1-\lambda(j-2)).
\tag{12}
$$

The quantity $A_*$ is the supremum of mean activity over translation-invariant stationary laws of deterministic density $\rho$ and finite second moment. In particular (12) covers the case where every such law is inactive.

## 1. A weighted moment identity

The reversible weights and edge flows are

$$
Z=\sum_i h_i g_i,\qquad
\pi_i=h_i g_i/Z,\qquad c_i=\pi_i Q_{i,i+1}=h_i h_{i+1}/(2Z)
\quad(1\le i<n).
$$

We have $Z\asymp n^3$, $\min c_i\ge c n^{-3}$, $\min\pi_i\ge c n^{-3}$ and $\max\pi_i\le C/n$. The mean flux across edge $i$ is $c_i(a_i/\pi_i-a_{i+1}/\pi_{i+1})$. Its absolute value is at most $k/L$ by counting particles to the left of the edge at times zero and $L$. Summing differences and taking the $\pi$-weighted mean gives

$$
\max_i|a_i/\pi_i-A|=O(k n^4/L)=o(1).
\tag{13}
$$

For the second moment use the deviations $B_i=\sum_{j\le i}(\eta_j-k\pi_j)$, so $B_0=B_n=0$. Consider $V=\frac12\sum_{i<n} B_i^2/c_i$. Only jumps across edge $i$ change $B_i$, by minus one rightward and plus one leftward. Hence, writing $\mathcal G$ for the generator,

$$
\begin{aligned}
\mathcal GV
&=\sum_{i<n}B_i(X_{i+1}/\pi_{i+1}-X_i/\pi_i)
 +\tfrac12\sum_{i<n}(X_i/\pi_i+X_{i+1}/\pi_{i+1})\\
&=-\sum_i X_i^2/\pi_i+k\sum_i X_i
 +\tfrac12\sum_{i<n}(X_i/\pi_i+X_{i+1}/\pi_{i+1}).
\end{aligned}
$$

The second line uses $X_i\eta_i=X_i^2$. Since $0\le V\le C n^6$, time averaging and using (13) give

$$
\frac1n\sum_i\frac{\langle X_i^2\rangle}{n\pi_i}
=\frac{k+n-1}{n}\frac A n+o(1).
\tag{14}
$$

In particular the unweighted average of the second moments is bounded.

## 2. Stationarity in a local limit

Take a subsequence realizing the limsup of $a_H$ and further restrict so $A/n\to a$. Put $u_i=i/(n+1)$ and

$$
w(u)=12\min(u,1-u)^2,\qquad 0\le u\le1 .
$$

Since $Z/n^3\to1/12$, we have $n\pi_i=w(u_i)+o(1)$ uniformly, so $a_i=a w(u_i)+o(1)$ by (13). In particular $a_H\to 3a$.

Choose $I$ uniformly from the interval of $n$ sites and a time uniformly from $[0,L]$, independently of each other and of the process. Consider the pair consisting of $u_I$ and the configuration viewed from $I$ at that time, padded by empty sites outside the interval. This has a subsequential limit

$$
du\,\nu_u(d\eta)
$$

on $[0,1]$ times the space of line configurations with its product topology. Indeed the estimate after (14) bounds the second moment at every fixed offset, since $\eta_i^2=X_i^2+S_i$. This gives tightness on the countable product and uniform integrability of each count. For almost every $u$, $\nu_u$ is translation invariant by shifting the uniform observation site a fixed number of steps. Such a shift changes $u_I$ by $o(1)$ and discards a vanishing fraction of sites, so one can test against continuous functions of $u_I$ and cylinder indicators. In the same way, using uniform integrability and the uniform approximation to $a_i$,

$$
\mathbb E_{\nu_u} X_0=a w(u)\quad\text{for almost every }u .
\tag{15}
$$

The conditional laws are stationary for the original infinite-line dynamics at almost every $u$. Here are details of this passage. Advancing the observation by any fixed $t>0$ changes the joint law by at most $2t/L$ in tests bounded by one. It remains to identify the advanced law with evolution of the limit. Use common clocks at each rank as in [PC-11498, local continuity §1](https://github.com/JD-AI-Research-Labs/physics-commons-pc11498/blob/23f84e740a79d31e64fcc07f3b5de2bbeed4ffc3/invariant.md#1-local-continuity-in-finite-time), and couple the joint initial pairs along a further subsequence so they converge almost surely. This coupling is available by the Skorokhod representation theorem on the product of the interval and a countable product of discrete spaces. Expected count discrepancies then tend to zero in each fixed window by uniform integrability.

In the centred finite process, averaged over this starting pair, the expected initial counts at all offsets are bounded by $k/n$. In the limit they are bounded by the same limiting bound. At later times through $t$ the expected suprema of counts are uniformly bounded by $C e^{2t}$ by ignoring departures in the arrival inequality and using that at most two neighbours send particles, each at rate at most its active count. The bound also holds when the centred kernel is random, since incoming jump probabilities are bounded by one. For each fixed offset the jump probabilities converge to $1/2$ almost surely because $u_I$ tends to an interior point. One can extend the centred kernel arbitrarily by nearest-neighbour steps outside the interval, which receives no particles. In the common-clock coupling the extra discrepancy from mismatched jump directions at each fixed offset has expected contribution tending to zero through time $t$. Indeed the rate of matched departures with different directions is bounded by the absolute difference in right-jump probabilities times the **limiting** active count at that offset. Use the same future clock field for all processes and apply dominated convergence with the integrable limiting count supremum.

Consequently the finite-window iteration of the cited estimate applies with an additional term tending to zero for each fixed window. Explicitly, an unmatched jump can change the discrepancy at either endpoint by at most three, and a mismatched sleep changes it by at most two at rate at most $\lambda$ times the discrepancy there. Iterating the resulting integral inequality $R$ times bounds the difference at a fixed site by a term tending to zero for fixed $R$, plus $C_t(C_\lambda t)^R/R!$ from the uniform moment bound. Let $R\to\infty$. This proves convergence of the advanced law jointly with the macroscopic coordinate. Test with continuous weights of that coordinate and a countable class of cylinder indicators, first for rational times. Right continuity gives the claimed stationarity.

## 3. No contribution from active densities above the threshold

We use two facts from [PC-11498, density §§1–2](https://github.com/JD-AI-Research-Labs/physics-commons-pc11498/blob/23f84e740a79d31e64fcc07f3b5de2bbeed4ffc3/density.md) about any stationary translation-invariant law with finite second moment for the original dynamics.

* One may condition on the almost sure spatial density $M$, preserving both invariances almost everywhere. Given $M=m<\rho$, the mean active count is zero. This uses [Rolla, Sidoravicius and Zindy, Theorem 1](https://arxiv.org/pdf/1707.06081) after waking all particles, and monotonicity of stabilization under waking.
* Given $M=m$, the conditional second moment of $X_0$ equals $(1+m)$ times its conditional mean, by [equation (6)](https://github.com/JD-AI-Research-Labs/physics-commons-pc11498/blob/23f84e740a79d31e64fcc07f3b5de2bbeed4ffc3/density.md#2-a-stationary-identity). This follows from the stationary equation for $\eta_0\eta_z$, bounded harmonicity of the symmetrized mixed correlation after removing the diagonal term, and spatial averaging.

In particular $\mathbb E X_0^2\ge(1+\rho)\mathbb E X_0$, and equality implies all the mean activity comes from the conditional law at $M=\rho$. Under equality we have $\mathbb E X_0\le A_*$, also when the probability of $M=\rho$ is zero.

By (14) and lower semicontinuity,

$$
\int_0^1\frac{\mathbb E_{\nu_u}X_0^2}{w(u)}\,du
\le (1+\rho)a .
$$

For instance use Fatou's lemma in the coupling above, where the weights $n\pi_I$ tend almost surely to $w(u)>0$. Thus the conditional second moments are finite almost everywhere. The two facts and (15) give the reverse inequality since $\mathbb E_{\nu_u}X_0/w(u)=a$. Equality must hold pointwise almost everywhere in the conditional second-moment bound. Therefore $a w(u)\le A_*$ almost everywhere. By continuity $3a\le A_*$, proving the first inequality in (12).

## 4. Explicit loss to sleep

Let $\nu$ witness a mean active count $b$ in the definition of $A_*$. The second fact for $M=\rho$ gives

$$
\mathbb E_\nu[\mathbf1_{\{X_0=1\}}-X_0(X_0-2)_+]=(1-\rho)b .
$$

At stationarity creation and loss of a sleeper at zero balance. With $P$ the ordinary simple walk kernel, the creation rate is $\lambda\Pr_\nu(X_0=1)$ and the loss rate is $\mathbb E_\nu S_0(PX)_0=\mathbb E_\nu X_0(PS)_0$ by translation invariance and symmetry. For every integer $j\ge0$ and $v\in[0,1]$,

$$
jv-\lambda j(j-2)_+\le K_\lambda v .
$$

For $j\le2$ this follows from $K_\lambda\ge2$ and otherwise from $v\le1$. Apply this with $j=X_0$, $v=(PS)_0$. Subtracting the penalty from the sleeper balance gives $\lambda(1-\rho)b\le K_\lambda(\rho-b)$. This proves (12).
