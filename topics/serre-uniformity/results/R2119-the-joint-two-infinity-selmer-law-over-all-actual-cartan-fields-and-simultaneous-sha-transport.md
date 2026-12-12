# The joint two-infinity Selmer law over all actual Cartan fields and simultaneous Sha transport

**Theorem (proved).** Fix a non-CM elliptic curve $E/\mathbf Q$ and any nonempty finite set of actual exceptional primes $p>37$, with Cartan signs $\varepsilon_p$ at levels $p^{e_p}$. Let $M$ be the compositum of their quadratic fields and let $X$ be the group of quadratic characters they generate, including $1$. Thus $m=|X|=[M:\mathbf Q]$. Order nonzero signed squarefree integers $d$ by absolute value. Put
$$
        b_d(\xi)=\operatorname{corank}_{\mathbf Z_2}
                         \operatorname{Sel}_{2^\infty}(E^{d\xi}/\mathbf Q)
                      \qquad(\xi\in X)
$$
where $d$ denotes its quadratic character when twisting. For a true pole $q$ let $\psi_q$ be the local Tate splitting character of $E$ and let $v_q\in X^*$ be $\xi\mapsto\xi(q)$, using multiplicative notation for the dual. All poles are odd, since $q\equiv\varepsilon_p(q)\bmod p$ for each selected $p$. Set
$$
 \alpha_q=\begin{cases}
 q/(q+1)&\psi_q\text{ unramified},\\
 1/(q+1)&\psi_q\text{ ramified}.
 \end{cases}
$$

On a set of density one the entire vector consists of zeros and ones and
$$
                  (-1)^{b_d(\xi)}=u_d\,\lambda_d(\xi)\quad(\xi\in X).
                                                                  \tag{1}
$$
Here $u_d$ is a uniform sign independent in distribution of $\lambda_d\in X^*$, whose probabilities are
$$
 \Pr(\lambda_d=\lambda)=\frac1m\sum_{\xi\in X}\lambda(\xi)
                   \prod_{q:\xi(q)=-1}(1-2\alpha_q).              \tag{2}
$$
Write $P_0$ for the right side at the trivial character of $X$. The $2^\infty$-Selmer corank of $E^d$ over $M$ has the limiting distribution
$$
 \begin{array}{c|ccc}
       \text{corank}&0&m/2&m\\\hline
       \text{density}&P_0/2&1-P_0&P_0/2 .
 \end{array}                                                     \tag{3}
$$
In the zero case $E^d(M)$ has rank zero and its $2$-primary Tate–Shafarevich group is finite.

There is a further explicit set of density
$$
           \frac12\prod_{v_q\ne1}(1-\alpha_q)
                    \prod_{v_q=1}(1-\alpha_q/2)>0                 \tag{4}
$$
on which the rank over $M$ is zero and for **every** $\xi\in X$, every selected $p$ and every $1\le i\le e_p$ there is a graph-induced isomorphism
$$
       \Sha(E^{d\xi}/\mathbf Q)[p^i]
        \simeq \Sha(E^{d\xi\varepsilon_p}/\mathbf Q)[p^i] .       \tag{5}
$$
For integral $j$ this set has density $1/2$. Formula (4) is the density of the subfamily defined in the proof. There is no assertion that it exhausts the coincidences in (5).

## 1. Signs and the local probabilities

All $\xi$ are unramified at the poles. Let $A_q(d)$ be the indicator that $\psi_q d$ is unramified there. This is unchanged when $d$ is replaced by $d\xi$. By the [pole and digit comparison](R2119-selmer-intersection-at-all-true-poles-and-an-every-digit-rank-bound.md), for each generator $\varepsilon_p$ the quotient of root numbers at $\xi\varepsilon_p,\xi$ equals
$$
                        \prod_q \varepsilon_p(q)^{A_q(d)} .
$$
The split contributions in that comparison are even. Consequently for all $d$ the root-number function is $W(E^d)\lambda_d$ where $\lambda_d=\prod_q v_q^{A_q(d)}$. This also handles every relation among the generating signs.

For signed squarefree integers, at any fixed finite set of odd primes the local square classes are independent. The valuation-one probability is $1/(q+1)$, and the two unit choices conditional on either valuation are equally likely. This follows by squarefree sieving in residue classes modulo the product of the $q^2$, with the excluded-square tail bounded by $\sum_{\ell>Y}\ell^{-2}$ in density. There are two ramified quadratic characters differing by an unramified one. Thus the indicators $A_q$ are independent with probabilities $\alpha_q$. Fourier inversion on the elementary abelian group gives (2).

In fact the first root sign is uniform even conditional on any fixed finite local square classes. Enlarge the finite set to include $2$ and the conductor of $E$ and refine the specifications. Write $d=a b$, where $a>0$ is the product of primes of the enlarged set dividing $d$. This fixes $a$ on each specification. The signed squarefree $b$ is coprime to the set. If $b\equiv1\bmod4$, the coprime twist formula gives
$$
                  W(E^{ab})=W(E^a)\chi_b(-N(E^a)).
$$
If $b\equiv3\bmod4$, use $-a,-b$ in place of $a,b$. In either case the choice between them and the character values on positive conductor primes are fixed by the local classes, including the unit class at $2$. The remaining character value at $-1$ changes with the real sign of $d$. Positive and negative representatives have equal density in each finite local specification by the same squarefree sieve, using congruences modulo a sufficiently large power of $2$ as well. This proves the independence.

## 2. Passing to coranks

[Smith, *The Birch and Swinnerton-Dyer conjecture implies Goldfeld's conjecture*, Theorem 1.1](https://arxiv.org/abs/2503.17619), gives $2^\infty$-Selmer corank zero or one outside a density-zero set of all nonzero integer twists of each fixed rational elliptic curve. The exceptional set is still density zero among signed squarefree integers, since they have positive density. Apply this to each of the finitely many curves $E^\xi$. By [Dokchitser–Dokchitser parity](https://doi.org/10.4007/annals.2010.172.567) the corank in this range is determined by the root sign. This proves (1). The Weil restriction of $E^d_M$ is isogenous over $\mathbf Q$ to the product of the $E^{d\xi}$ by the character decomposition of the rational regular representation. Selmer coranks are isogeny invariant, including for isogenies of even degree, by taking rational $2$-adic duals. Shapiro and the corresponding local decompositions identify the Weil restriction corank with that over $M$. The sum in a nonconstant sign pattern is $m/2$, proving (3). A zero corank forces rank zero and finiteness of the $2$-primary Tate–Shafarevich group by cofiniteness.

## 3. Simultaneous transport of actual Tate–Shafarevich kernels

At every pole with $v_q\ne1$ require $\psi_q d$ to be ramified. At the other poles allow also the nontrivial unramified splitting character. The probabilities are respectively $1-\alpha_q$ and $1-\alpha_q/2$. These choices make all the local contributions $h_q$ of the pole comparison zero for **all** edges, since at a pole in the second set every $\xi(q)=1$. Thus every edge has identical Selmer conditions at all its stated levels. Require $W(E^d)=+1$ as well. All signs are positive. Removing the density-zero exceptional set of §2 gives precisely the density (4), with all rational ranks zero and rank zero over $M$. There is no rational $p$-torsion by residual irreducibility. The point terms in the finite Kummer sequences therefore vanish, and transport gives (5). This conclusion concerns the actual finite kernels even if the full odd-primary Tate–Shafarevich groups are infinite. The common kernels can still be trivial.
