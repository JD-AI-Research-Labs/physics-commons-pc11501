# A uniform upper tail for extinction time

Fix $k\ge2$ and $\lambda>0$. Use rate-one symmetric nearest-neighbour jumps and let $T$ denote extinction time from any configuration of $k$ particles on the line. A site may contain one sleeper or any nonnegative number of active particles. Put $p=\lambda/(1+\lambda)$ and

$$
D(r\Vert p)=r\log(r/p)+(1-r)\log((1-r)/(1-p)).
$$

For any integer $L>k/p$ and $0<s<\pi/2$, we will prove

$$
\sup_\eta \Pr_\eta(T>t)
\ \le\ 2k\exp[-L D(k/L\Vert p)]
+\exp[k\log\sec s-t(1-\cos(s/L))].
\tag{1}
$$

The supremum is over $k$-particle configurations. The bound will be restarted in time.

## 1. Erasing sleep trials

First work on a finite interval with jumps out killed. Stabilize any deterministic all-active configuration. At each site use independent uniform jump arrows, and independently put a run of sleep instructions before each arrow. Its length is the number of failures before a success of probability $1/(1+\lambda)$. Write $\xi_{x,j}$ for the indicator of a nonempty run before arrow $j$ at site $x$. These bits are independent Bernoulli variables of parameter $p$. This is the usual stack representation, allowing ineffective sleep attempts with company. See [Rolla §2](https://arxiv.org/pdf/1906.05037). Stabilization is almost surely finite since from any nonabsorbing state all active particles can be sent out by a bounded number of selected moves, possibly picking up awakened particles along the way.

If a site receives a total of $i$ particles including any initially present, the number of arrows used in fully processing those particles is

$$
F_x(i)=i-\xi_{x,i}\quad(i\ge1),\qquad F_x(0)=0.
$$

Indeed one may advance arrivals to the start. All but the last particle depart with company. The next sleep bit decides whether the last one remains. Equivalently a sleep at an earlier stage is cancelled by the next arrival, and the rest of that run is then passed with company. Thus the vector of final jump counts is the least fixed point obtained by applying $F_x$ to the initial counts plus arrivals prescribed by the current arrow prefixes. To see minimality, iterate from zero, processing local inputs in rounds with outgoing jumps delivered in the next round. The maps are nondecreasing. This is a stabilization with delayed deliveries and the stack abelian property gives the usual result. One can also bound every legal prefix by any fixed point using the local response with its prescribed arrivals advanced to the start. The limit of iteration is finite since bounded by the ordinary stabilization counts, which themselves give a fixed point.

For any deterministic set $D$ write $E_D$ for the event that **each site of $D$ was visited and finished empty**, with initial presence counting as a visit. Then

$$
\Pr(E_D)\le (1-p)^{|D|}.
\tag{2}
$$

Replace all bits at the sites in $D$ by zeros, leaving the arrows and all other bits unchanged. The least fixed point can only increase. On $E_D$ every site of $D$ has positive final input and no retention. The old fixed point is therefore still a fixed point, so the two least fixed points agree. In particular on $E_D$ the modified final inputs $i'_x$ for $x\in D$ are positive and $\xi_{x,i'_x}=0$ at every such site. The modified inputs are independent of all erased bits. This proves (2). The bound remains valid for initially sleeping particles if the visit condition is replaced by **receiving a new arrival or starting active**. Indeed an initial sleeper given no new arrival is unaffected by erasing the bits and sends zero arrows. Upon receiving a new arrival its initial sleep is cancelled, restoring the formula with the initial unit counted. This response is again nondecreasing.

For a fixed interval $I$ of length $L$, let $Z$ count the sites satisfying the condition in (2), with that adjustment for initial sleepers. For $a>0$, expanding a product and using (2) on every subset gives

$$
\mathbb E e^{aZ}\le [p+(1-p)e^a]^L .
$$

If all sites of $I$ are visited, at least $L-k$ finish empty, and each of these was initially active or received a new arrival. Thus for $k/L<p$ the exponential Markov inequality optimized over $a$ gives

$$
\Pr(\text{all of }I\text{ visited})\le e^{-LD(k/L\Vert p)}.
\tag{3}
$$

This passes to the line by taking increasing boxes at any fixed time horizon, then sending the horizon to infinity. Indeed up to fixed time the total jump rate is bounded by $k$, so trajectories agree with those in large killed boxes with probability tending to one.

## 2. Running on active time

Give each label an independent rate-one walk to follow on its own accumulated active time. If any particle ever reaches displacement $L$ from its starting point, one of the $2k$ deterministic intervals of length $L$ immediately to the left or right of those starting points has had every site visited. Bound this by (3) and a union bound.

Otherwise each particle's active time through $t$ is at most the time $\tau_i$ for its free walk to hit either endpoint at displacement $\pm L$. Before extinction at least one particle is active. Thus $T>t$ with no such displacement implies $\sum_i\tau_i\ge t$. The independent exit times satisfy

$$
\mathbb E e^{(1-\cos(s/L))\tau_i}\le\sec s .
$$

Indeed $x\mapsto\cos(sx/L)$ is an eigenfunction for the rate-one free walk generator. Stop the corresponding exponential martingale at the exit time truncated by a deterministic time and use positivity and Fatou's lemma. Exponential Markov now proves (1). The stack argument for (3) and the free-walk estimate only need the respective marginal laws.

## 3. Restarting

For fixed $0<r<p$ set $L=\lceil k/r\rceil$, $b=\log\sec s$ and

$$
d_k=\frac Lk D(k/L\Vert p),\qquad
t_k=\frac{k(b+d_k)}{1-\cos(s/L)} .
$$

Equation (1) at $t_k$ gives at most $(2k+1)e^{-kd_k}$. The Markov property gives its $j$th power at $j t_k$ because the bound was uniform over all starting states. Thus, writing $\theta_k$ for the [extinction exponent](rate.md),

$$
\liminf_{k\to\infty} k^2\theta_k
\ge
\frac{r^2 s^2}{2}\frac{D(r\Vert p)}{D(r\Vert p)-r\log\cos s}.
\tag{4}
$$

This holds for every $0<s<\pi/2$ and $0<r<p$. In particular the right side is strictly positive. Taking fixed such parameters and increasing constants to cover finitely many $k$ gives the uniform bound

$$
\sup_\eta\Pr_\eta(T>t)\le \exp(C_\lambda k-c_\lambda t/k^2)\qquad(t\ge0).
$$

For each fixed $k$ a block with bound below one is available in (1) by choosing $L$ large and then $t$ large. This also proves positivity of the exponent at every fixed $k$.

For a simple constant in (4), set $r=p/2$ and $s=\pi/4$. On $[p/2,p]$ the second derivative of $D(\cdot\Vert p)$ is at least $1/p$, so $D(p/2\Vert p)\ge p/8$. Consequently

$$
\liminf k^2\theta_k\ge \frac{\pi^2 p^2}{128(1+2\log 2)} .
$$
