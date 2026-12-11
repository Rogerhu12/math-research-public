# Simultaneous archimedean bounds for the two separating products at every height

**Proved.** Let $\tau$ be a fundamental domain period of the original non-CM exceptional curve, $H=h(J)$. Let $F_\alpha,T_\alpha$ be the two theta products of the [even](R2119-a-power-sized-even-trace-matching-from-the-height-at-all-cusps-and-cyclotomic-logarithms.md) and [odd](R2119-the-first-changing-coefficient-and-linear-odd-trace-matchings-above-the-square-height-scale.md) calculations, in their common period frames. Among all $p+1$ marked norm-minus-one slopes, with at most $O_\varepsilon(p^{2/3+\varepsilon})$ exceptions, one has simultaneously
$$
       |\log|F_\alpha||+|\log|T_\alpha||
                         \ll p^{2/3}+(H+\log p)p^{-2/3}.             \tag{1}
$$
The constants are independent of the denominator and there is no lower height restriction. In particular this is $o(H)$ uniformly as $p$ grows: Samuel Le Fourn, [*Surjectivity of Galois representations associated with quadratic Q-curves*](https://arxiv.org/abs/1212.4713), arXiv:1212.4713, Theorem 4.2 with the one Cartan prime gives $p\ll1+h_F(E)^+$ for the stable Faltings height, and $h_F(E)\le H/12+O(1)$ by the elliptic discriminant formula (or its product expansion in the reduced domain).

## 1. Short vectors in the graph lattice

Put $y=\operatorname{Im}\tau$. In the chart of those two proofs the period matrix is $\Omega=(\tau I+B)/p$ with $B$ symmetric integral, chosen with even entries of size $O(p)$. If $y\ge C p\log p$ for sufficiently large absolute $C$, the first terms in the cited expansions bound the absolute log sizes by $O(y/p+\log p)$ for every slope. This suffices by $2\pi y\le H+O(1)$. Henceforth $y\le C p\log p$. The Gaussian sums at $\Omega$ bound both products above in modulus by $p^{O(1)}$ since $y/p\gg1/p$.

The graph quotient lattice in the coordinates of $E_\tau^2$ consists of vectors
$$
             \left(\frac{a_1+b_1\tau}{p},\frac{a_2+b_2\tau}{p}\right)
$$
where $a_i,b_i$ are integers and $(a_2,b_2)\equiv\alpha(a_1,b_1)\bmod p$. The squared length for the principal polarization equals
$$
                  \frac{|a_1+b_1\tau|^2+|a_2+b_2\tau|^2}{p y}.
$$
Suppose it is less than $p^{-2/3}$ for a nonzero vector. Then $|b_i|<p^{1/6}/\sqrt y$ and $|a_i|\ll p^{1/6}\sqrt y$, so all coordinates are smaller than $p$ in absolute value for large $p$. Both pairs are nonzero modulo $p$. Given the pairs, at most one element of the Cartan takes the first to the second since its multiplicative action is free there. Moreover $b_1,b_2$ cannot both vanish, as every slope is nonscalar in a nonsplit Cartan and cannot preserve the real coordinate line. Thus for such vectors $p^{1/6}/\sqrt y\ge1$, and the number of possible quadruples is
$$
                   O\big((p^{1/6}\sqrt y)^2(p^{1/6}/\sqrt y)^2\big)
                   =O(p^{2/3}).
$$
Discard the corresponding slopes.

## 2. Approaching the product locus

Reduce $\Omega$ to $Z=(A\Omega+B') (C'\Omega+D')^{-1}$ in a Siegel fundamental domain of degree two, and write $Y=\operatorname{Im} Z$. The standard reduced inequalities give $Y_{22}\ge Y_{11}\gg1$, $2|Y_{12}|\le Y_{11}$ with sign chosen nonnegative and bounded real part. In particular the real period vector $e_2$ has squared length $(Y^{-1})_{22}\ll1/Y_{22}$. The short-vector exclusion gives $\operatorname{tr}Y\ll p^{2/3}$.

The reducing symplectic matrix has entries $p^{O(1)}$. Indeed the positive definite real Gram matrix of the period basis for a period $X+iY$ represents the form
$$
                 (a+X b)^tY^{-1}(a+X b)+b^tY b.
$$
For each of $\Omega,Z$ the form and its inverse have polynomial operator norm by the bounds just obtained. The integral symplectic change of marking identifies the two forms, so its matrix and inverse have polynomial entries. Also $|\det(C'\Omega+D')|$ and its inverse are polynomially bounded by the determinant transformation of the imaginary part.

Up to a fixed nonzero constant the product $F_\alpha T_\alpha$ is the fourth power of $\chi_{10}(\Omega)$, by the product of all ten even theta constants. By Philipp Habegger and Fabien Pazuki, [*Bad reduction of genus 2 curves with CM jacobian varieties*](https://arxiv.org/abs/1506.02485), 2017, Proposition 5.6, in these reduced coordinates
$$
        |\chi_{10}(Z)|\gg\min(1,|Z_{12}|)^2
                                       \exp(-2\pi\operatorname{tr}Y).
$$
This estimate on the fundamental domain does not require complex multiplication. Using the weight-ten transformation and the individual upper bounds, (1) follows unless $|Z_{12}|<\exp(-p^{2/3})$, so examine all such slopes together.

## 3. One possible nearby quadratic period

Freeze the chosen symplectic matrix for each such slope. By the adjugate formula the numerator of $Z_{12}$ after multiplication by $p^2\det(C'\Omega+D')$ is an integral polynomial $P(\tau)$ of degree at most two, of coefficient size $p^{O(1)}$. It is not identically zero: otherwise the polarized graph at the given non-CM point already splits, which is impossible by the nonscalar projector test. We have $|P(\tau)|\le p^{O(1)}\exp(-p^{2/3})$. A real linear polynomial with integral leading coefficient or a real-rooted integral quadratic cannot be this small since $\operatorname{Im}\tau\ge\sqrt3/2$. A nonzero constant is impossible as well. Therefore there is a root $\tau_0$ in the upper half-plane with
$$
                   |\tau-\tau_0|\ll |P(\tau)|
                                    \le p^{O(1)}|Z_{12}|,             \tag{2}
$$
by the lower bound for the distance to the conjugate root. There is only one possible such root across all these slopes: different upper half-plane roots of integral quadratics of polynomial height differ by at least $p^{-O(1)}$. Indeed if not proportional the irreducible quadratics have nonzero integral resultant, and all other root differences and leading coefficients in its product expression are polynomially bounded.

At this common $\tau_0$ the graphs for all these slopes split with the transported markings: the denominator of the fractional transformation is invertible on the upper half-plane. The endomorphism ring of $E_{\tau_0}$ has just one primitive trace-zero direction up to sign. Its generator $g$ has norm $m$, and its action modulo $p$ is in the original trace-zero Cartan line by the graph projector, as $2F-\operatorname{Tr}F$ is a nonzero multiple of $g$ of length less than $p$. If $m>p^{2/3}$ all the slopes in question number $O_\varepsilon(p^{2/3+\varepsilon})$ by the [uniform ternary estimate](R2119-a-uniform-square-root-saving-in-the-primitive-cm-direction-by-comparing-two-neighbor-primes.md), whose single-line proof applies over $\mathbf C$ verbatim. Discard them in that case.

Otherwise the [complex determinant estimate](R2119-archimedean-proximity-to-a-marked-cm-graph-in-the-rectangular-determinant.md) bounds $\log(1/|\tau-\tau_0|)$ by $O((H+\log p)p^{-2/3})$. By (2) this bounds $\log(1/|Z_{12}|)$ up to $O(\log p)$. Substituting in §2 proves (1) with the claimed total number of exceptions.
