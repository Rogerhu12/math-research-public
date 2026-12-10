# R1766 — A trace-one test over the fixed CM field for every one-sided marked orbit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-a-trace-one-test-over-the-fixed-cm-field-for-every-one-sided-marked-orbit.md)。以下保留全部证明正文。

# A trace-one test over the fixed CM field for every one-sided marked orbit

Let $K=\mathbf Q(\sqrt{-3})$ and $E_C:y^2=x^3+225$. For $q=\mathfrak q\bar{\mathfrak q}$ prime to $30$, put $D=K(\mathfrak q)$, $G=\operatorname{Gal}(D/K)$, $m=|G|=(q-1)/6$. Use arithmetic Artin symbols, the CM characters $\psi_R$ of the curves $y^2=x^3+R$ of infinity type $(1,0)$, and the geometrically marked orbit $b_g\in D$ of $E_C$ with both Euler factors at $q$ omitted. Thus the evaluation at $\theta$ uses $\bar\psi_C\theta$, or equivalently $\psi_C\theta^c$ on conjugate ideals, as in [the corrected full-pencil formula](../notes/2026-12-10-the-full-split-ray-pencil-and-the-integral-galois-lattice-of-a-single-marked-value.md). In particular $b_g=\sigma_g b_1$ and $\sum_g b_g=0$.

There is an explicit tuple $K_g(q)\in K$, independent of the study prime, such that at **every** sufficiently large $p^j\parallel m$ with $p\nmid\#E_C(\mathbf F_q)$ the projection of $\sum_g K_g(q)[g]$ to the order-$p^j$ quotient generates the same group-ring ideal as the original marked orbit after extension to the integers above $p$. In particular the exact and necessary quadratic moment conclusions hold for a single number in the fixed quadratic field. Both complex embeddings satisfy
$$
    \max_g |K_g(q)|\ll_E\log(2q),\qquad \sum_g |K_g(q)|\ll_E q.       \tag{1}
$$

## Three nonzero reference traces

Fix a common integral old modulus $(f)$ supported on $2,3,5$ and divisible by the conductors of $C,5625,16,400$; the positive integer $f$ can be fixed throughout. Write $R_1=5625,R_2=16,R_3=400$ and $c_R=L^{(f)}(\bar\psi_R,1)/\Omega_R$. These are fixed nonzero elements of $K$. Indeed the [central-value certificates for the fifty-four cubic twists](../notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md) give strictly positive values for the three curves represented by Cremona labels $24300\mathrm z1,27\mathrm a3,675\mathrm c1$. Every extra omitted good Euler has absolute parameter less than one. The CM periods are the generators corresponding to the marked differentials. Algebraicity and descent to $K$ follow also from the sum below without the new conductor.

Choose a generator $\lambda$ of $\mathfrak q$. For each $R$ form the one-sided marked orbit $d_{R,g}$ with exactly the Euler factors at $f\mathfrak q$ omitted. To see its normalization directly, put $n=f\lambda$, $\psi_R((c))=\epsilon_R(c)c$ and take
$$
 d_{R,g}=\frac1{6n}
 \sum_{\substack{c\in(\mathcal O_K/n)^\times\\
                  \operatorname{Art}_{D/K}((c))=g}}
       \overline{\epsilon_R(c)} E_1^*(c\Omega_R/n,\Omega_R\mathcal O_K).
$$
Grouping the Hecke series by residue classes in its convergent half-plane and continuing to $s=1$ proves this formula: at $s=1$ the contribution of a generator $c$ is $\bar\epsilon_R(c)/c$, and rescaling the Kronecker sum by $n$ gives $1/n$. The six associated generators contribute equal terms. For arithmetic Frobenius $(v)$ the torsion index is multiplied by $\epsilon_R(v)v$, with old character one there. Thus $d_{R,g}=\sigma_gd_{R,1}\in D$ and
$$
          \operatorname{Tr}_{D/K}(d_{R,1}/c_R)=1-x_R,\qquad
                         x_R=\bar\psi_R(\mathfrak q)/q .
$$
The same grouping without $\theta$ gives $c_R\in K$. Away from the fixed old exceptions and $q$ the marks are locally integral at the study primes dividing $m$: their orders are prime to $p$ and a division multiplier congruent to one modulo $n$ and not to zero or one modulo $p$ gives the integral logarithmic derivative, as in the full-pencil proof.

The sextic twist characters relative to $y^2=x^3+1$ are Kummer characters with the same orientation. Since $225\cdot400=5625\cdot16$, they give $\psi_C\psi_{R_3}=\psi_{R_1}\psi_{R_2}$ and $x_C=x_{R_1}x_{R_2}/x_{R_3}$. With $u=x_{R_1}/x_{R_3}\in\mu_6$ define
$$
 A=\frac{d_{R_1,1}/c_{R_1}
               +u(d_{R_2,1}/c_{R_2}-d_{R_3,1}/c_{R_3})}{1-x_C}.
$$
Its trace is one, by $(1-x_{R_1})+u((1-x_{R_2})-(1-x_{R_3}))=1-x_C$. The denominator is a unit at every prime above every admissible $p$: $q\equiv1\bmod p$ and the nonanomalous condition at $q$ excludes either Frobenius eigenvalue being one modulo a prime above $p$. Dividing by each fixed $c_R$ costs only fixed exceptions. At infinity $|1-x_C|\ge 1-q^{-1/2}$, so the same choice works with a bounded normalization on both embeddings.

## The convolution over the fixed field

Put $A_g=\sigma_g A$ and
$$
             K_h(q)=\operatorname{Tr}_{D/K}(A b_h)=\sum_g A_g b_{gh}.
$$
Over $\mathcal O_D$ localized at the admissible primes one has the exact identity
$$
        \sum_h K_h(q)[h]=
          \left(\sum_g A_g[g^{-1}]\right)\left(\sum_h b_h[h]\right).   \tag{2}
$$
The multiplier has augmentation one. In any cyclic $p$-power quotient it is a unit over each local ring above $p$: the reduction of that group algebra modulo its maximal ideal is a group algebra of a $p$-group in characteristic $p$, with nilpotent augmentation ideal. The unit conclusion then follows by reduction of its multiplication determinant. This proves the asserted equality of ideals. No assumption on the splitting of $p$ in $D$ is involved, and the trace in (2) has no division by $|G|$.

For a chosen generator $\sigma$ write $\mathcal V_i=\sum_l\binom li K_{\sigma^l}(q)\in K$ and $V_i=\sum_l\binom li b_{\sigma^l}$. At $p^j\parallel m$, computations of coefficients through degree $i<p^j$ are valid modulo $p^{j-\lfloor\log_p i\rfloor}$ on substituting $[\sigma]\mapsto1+Z$ and retaining terms modulo $Z^{i+1}$. If all lower moments of $b$ vanish to this precision, then $\mathcal V_i\equiv V_i$ to the same precision by (2) and its augmentation. In particular, for $i=2$ this holds modulo $p^j$ at every admissible $p$, and for $i=3$ it holds whenever $V_2$ also vanishes modulo $p^j$. The [arbitrary-conductor divisibility](../notes/2026-12-10-the-quadratic-marked-orbit-at-an-arbitrary-admissible-split-conductor-and-its-simultaneous-rational-divisors.md) and the [attained second moment](../notes/2026-12-10-the-exact-second-moment-of-the-marked-central-values-at-every-slope-and-the-whole-usual-primary.md) therefore give the same lower bounds and the same attained truncated valuation in $K$ on this axis.

## Cost at the complex embeddings

For one-sided $d_{R,g}$ the torsion arguments are in a lattice of mesh comparable to $q^{-1/2}$ on a fixed complex torus, obtained by rotating and scaling the fixed lattice by $1/(f\lambda)$. They are all nonzero. In each ring at distance between $k/\sqrt q$ and $(k+1)/\sqrt q$ from the pole, for $1\le k\ll_f\sqrt q$, there are $O_f(k+1)$ points. The innermost ring has bounded size and each point has distance $\gg_f q^{-1/2}$. The Kronecker function is bounded by a fixed multiple of one plus inverse distance. The normalization $1/n$ has size $O_f(q^{-1/2})$. Each group index combines only a bounded number of marks, by CRT and the fixed old modulus. Consequently
$$
                      \|d_R\|_1\ll\sqrt q,\qquad
                      \|d_R\|_2^2\ll\log(2q).
$$
The same estimates hold for $A_g$. For the original orbit $b$ first use the one-sided formula on $C$. Omitting the opposite Euler multiplies that element by $1-\bar\psi_C(\bar{\mathfrak q})[\operatorname{Art}(\bar{\mathfrak q})]/q$ in the full characteristic-zero group ring, as is seen by evaluating every character. This has convolution norm at most $1+q^{-1/2}$. Fixed normalizations only change the constants. Cauchy–Schwarz in (2) gives the pointwise bound of (1), and convolution of the two $1$-norms gives its sum bound. Conjugating the chosen embedding exchanges the two ideals and preserves the estimates.

Integer representatives for $\binom li\bmod m$ of size at most $m/2$ give, in every admissible completion, a representative of the same moment modulo $p^j$ whose complex size is $O_E(mq)$. Integrality here is only asserted at the admissible primes. The common divisibility for bad study primes now concerns fixed-field numbers; the displayed size bound still exceeds their forced product and supplies no nondivisibility for infinitely many study primes.
