# R25. The original Robert-orbit numbers cannot have small absolute height

**Status. Proved intermediate result.** This concerns exactly the two original first-division Robert products in [053b0974 R8](../../Astra-ShaPair-053b0974-20261205/results/R8-original-single-first-division-unit.md), at commit 9c703c17100bd9ff596010bc778373949dff7982. For every sufficiently large split study prime, every allowed integer choice of the Teichmüller lifts already has large absolute Weil height. The two curves' products cannot cancel that height by multiplication. This gives no upper bound on their actual local depths and no new usual-Sha success.

## Statement and the registered input

Let $d=137$ or $219$, $K=\mathbf Q(i)$, $p=\pi\bar\pi$ a sufficiently large split study prime, and $m=p-1$. Keep the original R8 points, rational function and field
$$
 u_{d,t}=R_d([t]T_d),\qquad
 V_d=\prod_{t\in\mathbf F_p^\times}u_{d,t}^{b_{d,t}}\in J_d=K(E_d[\pi]),
 \qquad b_{d,t}\equiv\omega(t)^{-1}\pmod {p^4}.
$$
The notation for $T_d$ includes R8's transport to the original twist when specifying the field. The absolute logarithmic Weil height is $h$. There is a constant $c_d>0$, independent of $p$, the division generator and all the integer lifts, such that
$$
 h(V_d)\ \ge\
 c_d\,\frac{p^{\,7/2-4/\phi(p-1)}}{\log(3p)^{10}}.                 \tag{1}
$$
More generally, (1) remains true if the congruence for the lifts is multiplied by any common $p$-adic unit. For independently chosen products on the two curves and integers $x,y$,
$$
 h(V_{137}^{\,x}V_{219}^{\,y})
       \ \ge\ \max\{|x|h(V_{137}),\,|y|h(V_{219})\}.                \tag{2}
$$

We use only the following assertions of the cited R8, whose proof was read in full. The extension $J_d/K$ is cyclic of degree $m$; its automorphisms $\sigma_h$ send $u_{d,t}$ to $u_{d,ht}$. For every odd faithful character $\chi'$ of $\mathbf F_p^\times$,
$$
 \left|\sum_t\chi'(t)\log|u_{d,t}|\right|
              =2|L'(0,\eta_{\chi'})|,                            \tag{3}
$$
where $\eta_{\chi'}$ is the primitive finite Hecke character of $K$ obtained from the original quadratic $d$-marking and the faithful character at $\pi$. Its conductor is $d\bar\lambda\pi$, $\lambda=(1+i)^3$, of norm $8d^2p$. Formula (3) is the R8 Green-function and primary CRT calculation; the omitted factor has complex absolute value one. The same argument works for every faithful power, since all such powers are odd. Also $u_{d,-t}=u_{d,t}^{-1}$.

## A uniform elementary lower bound for the Hecke values

Write $f=d\bar\lambda\pi$ and $\eta=\eta_{\chi'}$. The finite residue character of a generator is extended by zero on nonunits modulo $f$. It is periodic on $\mathbf Z[i]/f$, trivial on the four Gaussian units, and its complete residue sum is zero. The same facts hold for its square on this modulus: the restriction to the prime $\pi$ remains nontrivial for $p>3$.

For $j=1,2$ set
$$
 A_j(T)=\sum_{\substack{0\ne\mathfrak a\subset\mathbf Z[i]\\
                       N\mathfrak a\le T,\;(\mathfrak a,f)=1}}
                         \eta(\mathfrak a)^j .
$$
Then, uniformly in the faithful power $\chi'$,
$$
 |A_j(T)|\ll_d \sqrt{pT}+p,\qquad |A_j(T)|\ll T.                  \tag{4}
$$
Here is a geometric proof of the first bound, including its uniformity. The lattice $f\mathbf Z[i]$ has a rotated square fundamental cell of side $|f|=\sqrt8\,d\sqrt p$. Every complete half-open cell has character sum zero. The disk of radius $\sqrt T$ meets only $O(1+\sqrt T/|f|)$ boundary cells; each contains $O_d(p)$ Gaussian lattice points. Sum those boundary cells and divide by four to pass from generators to ideals. The second bound is the elementary count of Gaussian ideals of norm at most $T$. No estimate depending on a character's order is used.

Put $\ell=\log(3p)$. Partial summation, split at $T=p$, now gives uniformly for real $1\le s\le2$
$$
 |L^f(s,\eta^2)|\ll_d\ell,\qquad |L'(s,\eta)|\ll_d\ell^2.         \tag{5}
$$
The superscript means that the primes dividing $f$ are omitted; this convention is kept even if $\eta^2$ is imprimitive. On $N\mathfrak a\le p$, summing absolute values with the elementary ideal count gives $O(\ell)$ and $O(\ell^2)$. On the tail, (4) and integration against $T^{-s-1}$ give $O_d(1)$, or $O_d(\ell)$ after one derivative. These estimates also prove convergence and continuity at $s=1$ by Dirichlet's test, uniformly in this finite family.

For $\delta>0$, the Euler products and
$3+4\cos\theta+\cos(2\theta)=2(1+\cos\theta)^2\ge0$ imply
$$
 \bigl(\zeta_K^f(1+\delta)\bigr)^3
 |L(1+\delta,\eta)|^4 |L^f(1+\delta,\eta^2)|\ \ge1.
$$
Since $\zeta_K^f(1+\delta)\le\zeta_K(1+\delta)\ll\delta^{-1}$, (5) yields
$$
 |L(1+\delta,\eta)|\gg_d \delta^{3/4}\ell^{-1/4}.
$$
Take $\delta=\ell^{-12}$. The derivative estimate in (5) bounds the change to $s=1$ by $O_d(\ell^{-10})$, while the displayed lower bound is a constant times $\ell^{-37/4}$. The former is smaller for all sufficiently large $p$. In particular
$$
                    |L(1,\eta)|\gg_d\ell^{-10}.                 \tag{6}
$$
This proof applies to $\bar\eta$ as well.

For completeness, the primitive finite-Hecke functional equation in this case is
$\Lambda(s,\eta)=\varepsilon(\eta)\Lambda(1-s,\bar\eta)$,
$|\varepsilon(\eta)|=1$, with
$$
 \Lambda(s,\eta)=
 \left(\frac{\sqrt{|D_K|Nf}}{2\pi}\right)^s\Gamma(s)L(s,\eta).
$$
See Gao–Zhao, *Moments of quadratic Hecke L-functions of imaginary quadratic number fields*, introductory formula (1.1), which states the equation for an arbitrary primitive finite character before the quadratic specializations; [author preprint, p. 1](https://arxiv.org/pdf/1707.00091), published DOI [10.1016/j.jnt.2019.09.002](https://doi.org/10.1016/j.jnt.2019.09.002). Taking $s=0$ and using (6) gives
$$
 |L'(0,\eta)|
   =\frac{d\sqrt{32p}}{2\pi}|L(1,\bar\eta)|
   \gg_d \sqrt p\,\ell^{-10}.                                    \tag{7}
$$
Thus (3)'s lower bound is uniform across every primitive Galois power.

## The integer lifts necessarily create a large Fourier component

Let $C=\mathbf Q(\mu_m)$, fix the original faithful character
$\chi=\omega^{-1}$ as an algebraic character, and put
$$
 D=\sum_t b_{d,t}\chi(t)^{-1}\in\mathcal O_C.
$$
The prime $p$ splits completely in $C$. At its selected place, for
$a\in(\mathbf Z/m\mathbf Z)^\times$, the conjugate
$D_a=\sum_t b_{d,t}\chi(t)^{-a}$ satisfies
$$
 D_a\equiv\sum_t\omega(t)^{a-1}
       =\begin{cases}m,&a=1,\\0,&a\ne1,\end{cases}\pmod {p^4}.    \tag{8}
$$
The root-of-unity sum on the right is exact. Therefore $D\ne0$ and
the nonzero integer norm $N_{C/\mathbf Q}D$ is divisible by
$p^{4(\phi(m)-1)}$. As this norm is the product of the $\phi(m)$
complex conjugates, at least one primitive exponent $a$ has
$$
                         |D_a|\ge p^{4-4/\phi(m)}.               \tag{9}
$$
Multiplying all lift congruences by a common $p$-adic unit replaces
$m$ in (8) by a unit multiple and leaves the argument unchanged.
Changing the original division generator only reindexes the orbit.

For the exponent in (9), reindexing the actual conjugates gives
$$
 \sum_h\chi(h)^a\log|\sigma_h V_d|
      =D_a\sum_t\chi(t)^a\log|u_{d,t}|.
$$
Its absolute value is bounded below by (3), (7), and (9).
Use the definition of height in the number field $J_d$, summing its
$2m$ complex embeddings with their multiplicities even if $V_d$
does not generate that field. The sum of $|\log|\sigma V_d||$ over
any subset is at most $4m h(V_d)$: the positive and negative parts
are separately bounded by $2m h(V_d)$ and $2m h(V_d^{-1})$, and
these two heights are equal. The $m$ displayed embeddings extend
the chosen embedding of $K$.
This proves (1).

## Why the two original curves cannot cancel this height

The two residual CM characters are related by the actual quadratic
twist:
$$
 \rho_{219}=\epsilon\,\rho_{137},\qquad
 \epsilon=\chi_{30003}|_{G_K}.
$$
For $p\ne3$ the first-division field $J_{137}$ is unramified at the
prime of $K$ over $3$, because $E_{137}$ has good reduction there.
The quadratic character $\epsilon$ is ramified there. Hence
$K(\sqrt{30003})$ is not a subfield of $J_{137}$.
Consequently
$$
 \operatorname{Gal}(M/K)\simeq\mathbf F_p^\times\times\{\pm1\},
 \qquad M=J_{137}J_{219}.
$$
The nonidentity automorphism of $M/J_{137}$ fixes $V_{137}$ and
sends $V_{219}$ to its inverse: it acts by $[-1]$ on the original
$219$-division point. The automorphism of $M/J_{219}$ likewise
inverts $V_{137}$. Thus, for $W=V_{137}^{\,x}V_{219}^{\,y}$,
$$
 N_{M/J_{137}}W=V_{137}^{2x},\qquad
 N_{M/J_{219}}W=V_{219}^{2y}.
$$
The inequalities $h(N_{M/J_d}W)\le2h(W)$ and
$h(z^n)=|n|h(z)$ prove (2). They do not depend on choosing the same
integer lifts on the two curves.

## Exact limitation of the obstruction

In R8 the fourth-divisibility condition, for which that particular
sufficient finiteness test gives no conclusion, is
$v_\varpi(V_d-1)\ge4m+1$ at the unique place of $J_d$ above the
selected $\pi$, with ramification index $m$ and residue degree one.
The product formula gives only
$$
 h(V_d)\ge \left(2+\frac1{2m}\right)\log p-\log2.                  \tag{10}
$$
Indeed that one place contributes at least $(4m+1)\log p/(2m)$ to
$h((V_d-1)^{-1})=h(V_d-1)$, and $h(V_d-1)\le h(V_d)+\log2$.
The unconditional lower bound (1) is much larger than (10), so a
proof that these *same* raw products have height below the
threshold in (10) is impossible, for every permitted lift choice.
This does not assert that their actual local depths are large.
Nor does it rule out a different signed norm calculation, a local
regularization, or multiplying by arbitrary non-Robert global
$p^4$th powers. Those objects are not the products studied here.
