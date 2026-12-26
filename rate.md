# Why the pile realizes the slowest extinction rate

The catalogue states existence of the exponential rate for a finite pile. Here we give a proof that also identifies it with a uniform rate and proves monotonicity in particle number. Write $T$ for extinction time and $\mathbf o_k$ for a pile of $k$ active particles at zero.

For $k\ge1$ put

$$
H_k(t)=\sup_{\eta}\Pr_\eta(T>t),\qquad
u_k(t)=\Pr_{\mathbf o_k}(\eta(t)=\mathbf o_k),
$$

with the supremum over all $k$-particle states on the line. The first function is submultiplicative, the second supermultiplicative. The Markov property gives both assertions. Both are positive and bounded below on bounded intervals by the probability of no event in the initial pile. Thus

$$
h_k=\lim_{t\to\infty}-t^{-1}\log H_k(t),\qquad
g_k=\lim_{t\to\infty}-t^{-1}\log u_k(t)
$$

exist, by considering multiples of any fixed time plus a bounded remainder. Clearly $h_k\le g_k$.

We show

$$
h_k=g_k=\theta_k,
\qquad \theta_{k+1}\le\theta_k,\qquad \theta_1=\lambda .
\tag{5}
$$

The middle survival probability $\Pr_{\mathbf o_k}(T>t)$ then has the same exponent by squeezing. At $k=1$ the walk survives with probability $e^{-\lambda t}$. Its conditional return probability has zero exponential rate. Indeed the free walk at $t/2$ lies within $2\sqrt t$ with probability at least $1/2$ by its variance. Symmetry and Cauchy–Schwarz bound its return probability at $t$ below by a positive constant times $t^{-1/2}$ for $t\ge1$.

## 1. Adding a particle

For a fixed $t>0$ restrict the pile return event with $k$ particles to walks remaining in $[-R,R]$, of probability $u_{k,R}(t)$. Starting with $k+1$ one can park a sleeper at $R+1$ in a fixed unit of time with positive probability, leaving the pile of $k$ untouched. Perform $j$ restricted returns, then bring all particles back to zero in one further unit by sending one particle out to wake the sleeper and returning both. Each prescribed finite list of legal jumps and sleeps in a unit of time has positive probability. Hence

$$
u_{k+1}(jt+2)\ge c_{k,R} u_{k,R}(t)^j,\qquad c_{k,R}>0 .
$$

Let $j$ grow, then $R$ grow, then $t$ grow. This gives $g_{k+1}\le g_k$.

## 2. Returns from bounded diameter

Assume inductively that $h_i=g_i$ for all $i<k$. If $h_k=g_{k-1}$, the inequalities already proved imply (5). Suppose $h_k<g_{k-1}$ and choose $h_k<b<g_{k-1}$. There exist $L,R<\infty$ such that

$$
\sup_{\operatorname{diam}(\eta)>R}\Pr_\eta(T>L)\le e^{-bL},
\tag{6}
$$

where diameter includes all particles. In such a configuration a gap exceeding $R/(k-1)$ separates two nonempty groups. Run them independently until contact. At time $L$ survival without contact is bounded by $2\max_{i<k}H_i(L)$, which is at most $e^{-bL}/2$ for large fixed $L$. Contact by then requires at least $R/(k-1)$ jumps and so has probability at most the tail of a Poisson variable of mean $kL$. Take $R$ large.

Let $B_j$ be the supremum over starts of diameter at most $R$ of the probability of survival at time $jL$ with diameter still at most $R$ at that observation time. For $\epsilon>0$ there is $C_\epsilon<\infty$ such that

$$
B_j\le C_\epsilon e^{-(g_k-\epsilon)jL}.
\tag{7}
$$

To see this, first bound the probability from any such start of survival at $jL$ **with final diameter at most $R$**. Translate the initial leftmost particle to zero. There are finitely many relative configurations of diameter at most $R$. Every nonabsorbed one can be reached from the pile in one unit with probability bounded below uniformly, by moving all particles to their destinations then sleeping the designated ones. Conversely one active particle can sweep the whole occupied interval, waking all sleepers, and all particles can then return to the leftmost initial position of that sweep in one unit of time, with a uniform positive probability.

Discard paths with more than $M jL$ jumps. For large $M$ their probability is bounded by $C e^{-(g_k+1)jL}$ by a Poisson tail. The remaining possible final leftmost positions $z$ number $O(1+j)$. For each $z$ let $p_z$ be the probability of returning to a pile at $z$ at time $jL+2$ from $\mathbf o_k$. The two unit-time paths bound the desired probability for this $z$ by $C p_z$. By translation and reflection the probability of a return from that pile to zero in a further $jL+2$ is also $p_z$. Thus $p_z^2\le u_k(2jL+4)$. Absorbing the polynomial factor gives the bound in (7) for surviving paths ending at bounded diameter.

Now decompose a path starting at bounded diameter by its last visit to bounded diameter at a sampled time $iL$. If $i<j$, allow one free interval for leaving and then use (6) on the remaining $j-i-1$ intervals. This gives a bound for unrestricted survival from such a start as in (7) with $g_k$ replaced by $\min(g_k,b)$, by summing a geometric convolution and absorbing a polynomial into $\epsilon$. This weaker form is all that will be needed.

Finally, for arbitrary starting states, decompose by the first sampled visit to bounded diameter. Use (6) until this time and this unrestricted bound thereafter. Paths with no visit have probability at most $e^{-bjL}$ of surviving. Thus $h_k\ge \min(g_k,b)$ by letting $\epsilon$ decrease to zero. Since $h_k<b$, equality $h_k=g_k$ follows. This completes the induction.
