# R2811 — A discriminant of the tame degeneracy branches removes all long shells from the original self reading

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-discriminant-of-the-tame-degeneracy-branches-removes-all-long-shells-from-the-original-self-reading.md)。以下保留全部证明正文。

# A discriminant of the tame degeneracy branches removes all long shells from the original self reading

Let $q$ be a sufficiently large fine row, $N$ the fixed old level, $t>Y$ a prime divisor of $q-1$, and $\Lambda$ the $\mathbf Z_t$-order spanned by the good Hecke operators and old diamonds at level $\Gamma_1(N)\cap\Gamma_0(q)$. It is enough to use **only** the pure $T_n$ with
$$
           (n,Nq)=1,\qquad
           1\le n\le B_q=
              \left\lceil\frac{I q(q+1)}{6(q-1)}\right\rceil,\qquad
           I=[\mathrm{SL}_2(\mathbf Z):\Gamma_1(N')] .                    \tag{1}
$$
Here $N'$ is the fixed old multiple from depleting the primes dividing $N$. In particular the spanning indices are all $O_N(q)$, without any additional long index at any retained prime. The [previous bound](../notes/2026-12-12-only-boundedly-many-long-angular-shells-per-primary-factor-and-a-cubic-height-bound-for-the-exact-original-self-reading.md) allowed a bounded number of indices of order $q^2$ per primary factor.

Put $L=\prod_{t>Y,\,t\mid q-1}t^{v_t(q-1)}$. There are integers $|z_n|\le L/2$ on the pool (1), chosen from the whole modular space independently of the native value, with
$$
                \prod_n P_{q,n}^{z_n}=Q_q
                       \quad\text{in }\mathbf F_q^\times/
                                      (\mathbf F_q^\times)^L .             \tag{2}
$$
Consequently there is a **fixed finite set** $\mathcal C\subset\mathcal O_K\setminus\{0\}$, independent of all rows, such that for every sufficiently large fine $q$ the product in (2) can be replaced by a product of the complete $Q_n^{z_n}$ at the same good indices times reductions of elements of $\langle\mathcal C\rangle$. All exponents of these finitely many correction generators may also be centered modulo $L$. The resulting algebraic lift has logarithmic Weil height $O_{N,\epsilon}(q^{3+\epsilon})$.

For the special input $F_q$, a linear window of complete products and a fixed correction group were previously obtained in [the original diagonal reconstruction](../notes/2026-12-12-the-original-tame-diagonal-from-a-linear-size-window-of-complete-off-diagonal-angular-products.md), using the two traces to modify that one form. The new statement (1) concerns the whole good Hecke order. The coefficients used here represent an operator on every packet and can be applied to every form on the level. The discriminant gives this stronger uniformity.

## Good coefficients and an integral modified form

Use $\Theta\in\Lambda$ from [the integral good Frobenius correspondence](../notes/2026-12-12-one-integral-good-hecke-correspondence-for-the-native-frobenius-trace-and-a-quadratically-bounded-shell-formula-without-denominators.md). It acts by $a_q(f)$ on old packets and $(q+1)a_q(f)$ on new packets. The pure $T_n$ with $(n,Nq)=1$, without the new linear bound, span $\Lambda$ by that result. The module $\Lambda$ is finite free over $\mathbf Z_t$. If the tests in (1) did not span it, Nakayama and duality would give a $\mathbf Z_t$-linear functional $\lambda$ on $\Lambda$ with nonzero reduction that vanishes modulo $t$ on all those tests. Some pure good coefficient then has nonzero reduction.

Extend scalars to a finite splitting field and express $\lambda$ on the rational algebra as a sum of eigensystem evaluations with scalar coefficients. Make the corresponding linear combination $G$ of normalized primitive forms after the modifications of the previous bound. In detail, deplete every form at the old prime divisors of $N$. For each old primitive $f$ further replace its depleted form $f^\circ$ by
$$
               f^\circ-\frac{q a_q(f)}{q+1}V_q f^\circ .
$$
The new primitive forms need only the old depletion. The resulting $G$ is modular at $\Gamma_1(N')\cap\Gamma_0(q)$. Every coefficient is integral, including at multiples of $q$. Indeed at $q^j k$, $(k,Nq)=1$, it is $\lambda(R_j(\Theta)T_k)$ for the polynomials
$$
 H_{-1}=0,\quad H_0=1,\quad H_j=XH_{j-1}-qH_{j-2},\qquad
 R_j=H_j-\frac{qX}{q+1}H_{j-1}.
$$
These are integral at $t$ since $t\mid q-1$ is odd, and the Euler identity on both old and new packets is proved in the previous bound. At an index divisible by an old prime the coefficient is zero. Thus $a_n(G)=0\bmod t$ for all $n\le B_q$ with $q\nmid n$, whereas some coefficient $a_m(G)$ with $q\nmid m$ is a unit. These congruences remain valid modulo the residue prime of the splitting extension. The good-reduction $q$-expansion principle at $t\nmid N'q$ makes $G$ integral on the curve, so its normalized $q$-Fricke transform is integral there as well.

## The discriminant on the fixed old curve

Write $x=\exp(2\pi i z)$. The $q+1$ weight-two translates of $G|W$ under $\Gamma_1(N')$, modulo its subgroup $\Gamma_1(N')\cap\Gamma_0(q)$, are
$$
             g_\infty=G|W,\qquad
             g_u=q^{-1}G((z+u)/q)\quad(u\bmod q).
$$
Here $W$ is a $q$-Fricke matrix normalized to preserve the old subgroup, and representatives $u$ can be taken zero modulo $N'$. To check the labels even if $q$ is not one modulo $N'$, choose $qA-(N')^2C=1$ and
$$
    W=\begin{pmatrix}qA&N'\\qN'C&q\end{pmatrix},\qquad
    M_u=\begin{pmatrix}1&u\\0&q\end{pmatrix}.
$$
The old residue of both matrices is $\operatorname{diag}(1,q)$. Choose $\delta_u\in\Gamma(N')$ with bottom row $(1,u)\bmod q$ by surjectivity onto $\mathrm{SL}_2(\mathbf F_q)$. Then $W\delta_u M_u^{-1}$ is integral of determinant one, has lower left divisible by $q$, and is the identity modulo $N'$. This proves the formula for the translates by the determinant-normalized slash operation. Their right-coset labels are all distinct because the bottom row modulo $q$ labels the projective line; the identity contributes $g_\infty$. The Fricke operator normalizes the level subgroup: at $q$ it interchanges the two lattices defining the Iwahori, and at $N'$ its diagonal reduction normalizes the old upper unipotents. In particular $g_\infty$ has a Fourier expansion in integer powers of $x$.

Consider the modular form
$$
                       \Delta_G=\prod_{i<j}(g_i-g_j)^2
$$
on the fixed group $\Gamma_1(N')$. The old group permutes the translates, proving invariance of their squared discriminant under slash of the full weight $2q(q+1)$. Each factor is holomorphic at all cusps. Its expansion at infinity is integral in a finite extension containing $\zeta_q$, using $x^{1/q}$ for the finite branches. The product has an ordinary integral expansion because it belongs to the old level.

The reduction of the product is nonzero. Indeed the coefficient of $x^{m/q}$ in $g_u$ is $q^{-1}\zeta_q^{mu}a_m(G)$ for the unit coefficient found above. Since $q\nmid m$ and $\zeta_q$ retains order $q$ in residue characteristic $t$, these $q$ values are pairwise distinct. Also $m/q$ is not an integer, so this coefficient in $g_\infty$ is zero. Every difference is therefore nonzero, and the power-series ring over the residue field is a domain.

On the other hand all terms at exponents divisible by $q$ in the original expansion cancel between two finite branches. All remaining terms of $G$ through index $B_q$ are zero modulo the residue prime. Hence each finite-branch difference has order at least $(B_q+1)/q$ in $x$, and all other differences have nonnegative order. It follows that
$$
          \operatorname{ord}_x(\overline{\Delta_G})
                     \ \ge\ (q-1)(B_q+1)
                     \ >\ \frac{I}{12}\,2q(q+1).
$$
The last quantity is the [Sturm bound](https://doi.org/10.1007/BFb0072985) before rounding on this fixed group in the indicated weight. This contradicts the nonzero reduction. The argument works over local coefficient fields; the classical congruence bound follows there by approximation in the finite-dimensional space or the usual integral norm proof. This proves (1).

## The true complete sequence and its fixed corrections

At each $t\mid L$ select a basis for $\Lambda$ from the pool (1). Express $\Theta$ in that basis modulo $t^{v_t(L)}$ and combine by the Chinese remainder theorem. Evaluation at one on $F_q$ gives (2), since $a_1(\Theta F_q)=\ell_q(Q_q)$ and $a_1(T_nF_q)=\ell_q(P_{q,n})$. There are only $O_N(q)$ distinct possible indices in the entire pool, independently of the number of primary factors.

For $q$ large, $B_q<q^2$. The exact [complete-shell decomposition](../notes/2026-12-12-the-original-tame-self-pairing-as-a-good-prime-hecke-coefficient-of-a-weight-two-form-at-every-depth.md) applies at each of these good indices by the same partition of the full shell, also for composite indices. Its only possible correction depth is one. It uses the factors $c$ in $Na'+qNc=n$ with $q\nmid Nc$, each raised to the corresponding fixed table weight. Thus all corrections are in the group generated by the nonzero algebraic integers of norm at most $\sup_q B_q/q<\infty$. Their reductions are units for sufficiently large $q$. Combining them over all $n$ gives the assertion with one fixed finite generating set. Centering their total exponents leaves (2) unchanged. The complete $Q_n$ have height $O_{N,\eta}(n^{1+\eta})$ by the norm-pair divisor count, with the same bound as for the depleted shells. Multiplying $O_N(q)$ such elements with exponents of size at most $q/2$ proves the cubic height estimate. This reduction places every unconstrained angular input in a linearly bounded window of the genuine global sequence. It leaves open the unboundedness of the prime support of the resulting self readings.
