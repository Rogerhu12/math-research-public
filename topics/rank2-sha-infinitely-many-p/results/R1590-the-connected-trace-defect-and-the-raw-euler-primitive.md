# R1590 — The connected trace defect of the raw Euler primitive

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-full-connected-trace-defect-of-the-raw-euler-primitive-with-arbitrary-integer-lifts.md)。以下保留全部证明正文。

# The full connected trace defect of the raw Euler primitive with arbitrary integer lifts

**Proved.** Let $C=s_{225}$ in the original reduced frame, with additive operator $I=(z\,d/dz)^{-1}$ on zero-constant germs, primitive of constant zero. At a sufficiently large ordinary prime write $T$ for the Igusa parameter, $z=\Omega\log(1+T)$. Use the **unaveraged** measure $\mu$ of $C$, with
$$
       \nu=\mu|_{\mathbf Z_p^\times},\qquad
       \mu=\nu+\kappa[b]_*\mu,\qquad b=\pi/a,\quad\kappa=\eta_C/a
$$
as in the [connected trace formula](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md), $p=a\pi$ and $\pi$ connected. Both masses are zero. Put $m=\int\log_p x\,d\nu(x)$, where the logarithm is zero on tame roots. Thus $m=\log_p(1+p)A_p/(p-1)$ with $A_p$ the [original ordinary reading](../notes/2026-12-10-one-rational-ordinary-lattice-with-an-exact-global-logarithmic-denominator.md); tame averaging preserves it.

Let $h\ge1$, $d_h=\varphi(p^h)$, and let $\mathcal A$ be **any** set of ordinary integer lifts of the units modulo $p^h$. Write $\xi$ for a primitive $p^h$th root and $Q_\xi=\xi-1$ for the corresponding disk point. The sum of the raw germs
$$
               J_{\mathcal A}(T)=\frac1{d_h}\sum_{u\in\mathcal A}
                                     (IC)([u]T)                     \tag{1}
$$
converges on $|T|<p^{-1/\varphi(p^{h+1})}$. Its connected trace defect is
$$
 J_{\mathcal A}(Q_\xi)-
      \frac1{d_h}\sum_{u\in\mathcal A}\log_p u\ C(\xi^u-1)
       =-m\left(\sum_{l=0}^{h-2}\kappa^l+
                           \frac p{p-1}\kappa^{h-1}\right).          \tag{2}
$$
The first sum on the right is empty if $h=1$. For every $h$ the parenthesis is nonzero. The left side therefore tests the entire usual primary group **at any one level**, and the correction uses algebraic coefficients and logarithms of integers. We give an exact vanishing criterion with a nonzero correction below. Individual summands of (1) need not converge at $Q_\xi$: all evaluations use the combined germ.

## A local difference

Put $B_y=(1+T)^y-1$. If $y,t$ are units equal modulo $p^h$, write $v=\log_p(y/t)$. As in the [full-disk expansion of projected primitives, (3)](../notes/2026-12-10-all-ordinary-euler-primitive-radii-and-the-actual-logarithmic-moments-at-each-connected-orbit.md),
$$
           I(B_y-B_t)=\sum_{j\ge1}\frac{v^j}{j!}\Theta^{j-1}B_t,
                 \qquad\Theta=z\,d/dz.
$$
It converges uniformly in the lifts on every smaller closed disk of the asserted radius: the Stirling expansion there bounds $\Theta^i B_t$ by $\max(1,\|\log(1+T)\|)^i$, and the logarithm has norm strictly below $p^{h-1/(p-1)}$. Thus
$$
                   I(B_y-B_t)(Q_\xi)=v(\xi^t-1).                    \tag{3}
$$

## The unit part and every inner contribution

Let $N$ be the transform of $\nu$. Write $r(x)$ for the element of $\mathcal A$ representing a unit $x$. In the sum of $N([u]T)$ replace each integrand $B_{ux}$ by $B_{ux}-B_{r(ux)}$. This does not change the sum because multiplication by $x$ permutes the unit classes and $\nu$ has mass zero. Apply (3) and integrate:
$$
 \frac1{d_h}\sum_u (IN)([u]Q_\xi)
  =\frac1{d_h}\int\sum_u
    (\log_p u+\log_p x-\log_p r(ux))(\xi^{ux}-1)\,d\nu(x).
$$
Again the left side means evaluation of the combined series. The last logarithm contributes zero by the same permutation. The first gives the correction with $N$ in place of $C$. For the middle one the average over $u$ of $\xi^{ux}$ is $-1/(p-1)$ for $h=1$ and zero for $h>1$. The resulting terms are $-pm/(p-1)$ and $-m$ respectively.

For the $l$th inner term $\kappa^l N([b^l]T)$ with $l<h$, the point in (3) becomes $\xi^{b^l}$, of order $p^{h-l}$. The average over all lifts projects uniformly onto the shallower classes. The identical computation holds: the discarded sum involving $r(ux)$ is still independent of $x$. Alternatively keep the original lifts and use (3) at the lower-order point. For $l\ge h$, $[b^l]T$ on the stated open disk lies strictly inside the first circle, and at $Q_\xi$ it is zero. The sum over these $l$ converges on each smaller closed disk since $[b^l]T$ tends uniformly to zero. This proves (1)–(2).

The eigenvalue $\eta_C$ is a root of unity and $|\kappa|_\infty=1/\sqrt p$. For $h=1$ the multiplier is visibly nonzero. For $h\ge2$ the part beyond the leading $1$ has absolute value at most $\frac p{p-1}/(\sqrt p-1)<1$ for our primes. Thus (2) is nonzero precisely when the entire usual primary group is finite.

## Nonzero algebraic coefficients and two independent sets of lifts

All $C(\xi^u-1)$ are algebraic numbers in the chosen $p$-adic embedding. In fact write $C=U P(w^6)$ with $U=(\sigma/w)^{90}$, and take $n=p^h$. The quotient
$$
                     U([n]Z)/U(Z)^{n^2}
$$
in reduced coordinates is an algebraic elliptic function: $\sigma(nz)/\sigma(z)^{n^2}$ is the division function up to a rational leading constant, and the even powers of $w$ are rational. Equivalently this is the rigidified pullback identity for the symmetric theta line. The formal identity holds on the ordinary disk, using integral invertibility of $U$ there. Thus at a point of order $n$ the rational function has a finite nonzero value and determines $U(Z)^{n^2}$ since $U(0)=1$. The remaining factor is algebraic as well. None vanishes: $C(T)$ is $T^6$ times an integral unit at the good large primes by its actual leading coefficient $35\Omega^6$.

Choose the representatives $u$ to be distinct positive primes by Dirichlet's theorem. Their logarithms are linearly independent over $\mathbf Q$ by unique factorization (a rational unit at $p$ of logarithm zero is $\pm1$), hence over $\overline{\mathbf Q}$ by A. Brumer, [*On the units of algebraic number fields*, Mathematika 14 (1967)](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-units-of-algebraic-number-fields/8390DA0413F8229C2961A35604480784), applied to their $(p-1)$st powers. Thus the correction in (2) is nonzero at every primitive point. Two disjoint prime lists give independent corrections even if the primitive point is chosen differently in the two lists. In particular at least one raw sum (1) is nonzero for any pair of primitive points, whether or not $m$ vanishes. It is equality to the explicitly nonzero correction, not vanishing of (1), which characterizes an infinite ordinary primary group.
