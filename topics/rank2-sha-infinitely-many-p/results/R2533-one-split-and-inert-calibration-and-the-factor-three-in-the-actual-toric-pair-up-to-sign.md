# R2533 — One split and inert calibration and the factor three in the actual toric pair up to sign

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-split-and-inert-calibration-and-the-factor-three-in-the-actual-toric-pair-up-to-sign.md)。以下保留全部证明正文。

# One split and inert calibration and the factor three in the actual toric pair up to sign

Use $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, the same independent points $P,Q$ and a sufficiently large prime $r$ of either type. Use the local factors $\rho_i$ and common CM scalar $\Lambda_r$ of [the actual determinant on every inert subproduct](../notes/2026-12-12-one-determinant-with-actual-scalars-for-all-inert-cm-moments-and-one-point-pairing-constant.md). Use the rational lifting form $D_{u,a}$ and $\gamma_r$ of [the split point-pairing scalar](../notes/2026-12-12-one-integral-point-pairing-scalar-for-every-quadratic-coefficient-of-the-true-quaternionic-sums.md). Write $J=[\sqrt{-3}]$ and let $j$ be its eigenvalue on the chosen CM line, so $j^2=-3$.

Normalize all toric sums by the **same** integral eigenvector and by summing once per ring class, with no averaging by the number of classes. For a pair of inert auxiliaries $i,k$ let $A_{ik}$ be its two-logarithm coefficient, in the generators used for $\rho_i,\rho_k$. If summing on the entire product of local circles, divide that sum by three to use this convention. Put $n=r^a\mid\gcd(q_i+1,q_k+1)$ and
$$
                    d_{ik}=f_i(P)f_k(Q)-f_i(Q)f_k(P).
$$
Then as **actual residues up to sign**, at the full precision,
$$
                  A_{ik}=\pm 3\gamma_r\,\rho_i\rho_k\,d_{ik}^2
                                             \pmod n.               \tag{1}
$$
No nonvanishing assumption on an auxiliary reference orbit is needed. For example, in this convention at any regular split auxiliary $\ell$ of depth at least $a$, with the dual angular direction $u$,
$$
        A_{ik} D_{u,a}(P,Q)^2=
            \pm 3\rho_i\rho_k\,d_{ik}^2
                       \frac{B_2(\ell)}{a_\ell-2}\pmod n .           \tag{2}
$$
Unlike just equating squares, (1) retains information when the left side is nonzero and its square is zero. We do not assert that the sign has been fixed across different inert pairs.

## The CM comparison including the split variable

Write $Y=\sigma_\ell-1$ for the split variable and take the **same** true marked CM elements as in the actual determinant construction. Put
$$
      Q_\ell(1)=1-a_\ell/\ell+1/\ell .
$$
We claim that the genuine one-place marked element satisfies
$$
             [Y^2]Z_{\ell}=Q_\ell(1)\frac{\Lambda_r}{j^2}
                                  D_{u,a}(P,Q)^2\pmod n .           \tag{3}
$$
Choose an inert core $U$ whose residual finite rows give a basis on the usual Selmer group, of size $d$. Add the whole split angular quotient of order $n$ in the row argument of the actual determinant. All matrices can be formed over the enlarged group ring before any reduction. At the residual point the extra split local complexes are acyclic by regularity. At each inert place the new angular factor has trivial local character over $K$, since the rational prime generates its own ideal. Thus the same degree-two restriction basis and the same exact tame rows apply. Killing the inert coordinates and canceling the nonzero missing Euler factors over the integral ring gives $Z_\ell$.

Work now over $(O/n)[Y]/Y^3$. The exponent relation holds in this ring since $n$ is odd. Normalize the degree-one basis using the finite rows at $U$, scaled by $\xi_i^{-1}$ from the actual determinant construction. This is possible by residual invertibility. Use singular rows scaled by $\psi_i^{-1}$ and write $B(Y)$ for their matrix in this basis. Then $B(0)$ is the rational alternating old block of the core. The same row calculation gives
$$
  Z_\ell(Y)=V(Y)\det B(Y),\qquad
  V(0)= Q_\ell(1) H_U\prod_{i\in U}\rho_i^{-1}.                      \tag{4}
$$
To verify the constant, take the full mixed coefficient in the inert variables with $Y=0$ instead. Each finite row then contributes $\xi_i$, while for the removed inert places each singular row contributes $-q_i^2\psi_i=-\psi_i\bmod n$. There are evenly many rows. Both use precisely the same unit and source basis determinant at zero. Projection off $\ell$ contributes its two CM Euler factors evaluated at the inert labels. Their constant is $Q_\ell(1)$ and only this constant contributes because every lower inert face of $Z_U$ vanishes modulo $n$ by its missing Euler factor. This proves (4).

## Identifying the derivative without an unspecified scalar

On the two point columns write $v_P,v_Q$ for the finite coordinates at $U$. We have
$$
             v_Q^{\rm t} B'(0)v_P=-D_{u,a}(P,Q)/j                    \tag{5}
$$
with the inverse regular action. Reversing that action changes both first derivatives by the same sign. To see this, the first-order angular line over $K$ is the chosen projection of the rational two-step representation with bottom term $-u(g)Jgv/j$, after extending coefficients. Indeed the anticyclotomic cocycle is twisted by the quadratic sign, and $J$ transforms by this same sign. Over $K$ the two eigenlines see respectively $-u$ and $+u$, and are exchanged by conjugation. Restriction and projection identify the rational representation with this induced description, including its local finite structures by the permutation Kummer lift construction of the split pairing.

At the inert core the actual relaxed first-order lift of $P$ with fixed finite coordinates exists because the degree-one term after augmentation at $U$ is free and the differential there is zero modulo $n$ for all $Y$, by (4) of the actual determinant construction before removing those rows. The local restriction on the CM line is untwisted there. Over the rational local field a change of splitting for the unramified quadratic character amounts to adding a multiple of the top class to the bottom; this has zero singular value for a point. Thus the singular bottom coordinates of the rational lift are exactly $B'(0)v_P$ in the paired rational bases. At every other place the lift is finite, and gives zero defect against $Q$ by local orthogonality. At the core places the local finite lifts have singular coordinate zero. The sum of the defects in the rational pairing formula is therefore $\sum_i f_i(Q)(B'(0)v_P)_i$. The representation used has bottom cocycle $-1/j$ times the one defining $D_{u,a}$, which gives (5). In particular no quadratic restriction factor needs to be inserted into this rational calculation.

Change the old block by congruence to start with the two point columns, exactly as in the pair calculation of the actual determinant. The constant matrix has two zero rows and columns there. Its quadratic determinant term uses only the determinant of the two by two first derivative on them and the complementary constant determinant, by expansion in the two columns. Formula (5) is alternating on the point plane, so that first determinant is $D_{u,a}(P,Q)^2/j^2$. The complementary determinant and the square basis factor are identical to the ones multiplying $d_{ik}^2$ with an external pair. Substituting (4) proves (3), also if the complementary determinant vanishes.

## Fixing the square of the comparison constant

Use $C_r$ for the augmentation of the fixed old Waldspurger comparison, allowing the common CM smoothing unit and its inverse-label mate in the normalization. With the conventions of [the one-prime integral comparison](../notes/2026-12-12-one-rational-integer-moment-at-a-split-prime-for-the-entire-usual-primary-at-arbitrary-depth.md), on a fully ramified support the toric norm equals the product of the conductor primes times the two opposite marked elements times this old factor, using its group-ring lift. The same normalization applies at inert primes by [the diagonal comparison](../notes/2026-12-08-the-two-diagonal-tables-and-the-mordell-weil-calibration-of-the-mixed-symbol-at-inert-primes.md): the probability factors are $v/(v-1)^2$ and $v/(v+1)^2$ respectively. The unaveraged index contributes the square of the product of the local orbit sizes divided by nine, since the global units are taken out just once. Thus both use exactly the same old scalar. Fixed labeling translations cancel in norms.

At a single regular split prime the two sides on the trivial character are zero. Use depth $a\ge1$ and a direction with unit $D_{u,a}(P,Q)$, available by the split pairing construction. Comparing fourth coefficients modulo $n$ in the integral norm identity is legitimate for $r>5$, as $\binom{r^a}h$ is divisible by $r^a$ for $1\le h\le4$. Both factors have zero constant and linear terms at this precision by the split calculation and (4). Since $\ell\equiv1\bmod n$ and $Q_\ell(1)\equiv2-a_\ell\bmod n$, (3) and the actual formula for $B_2(\ell)$ give
$$
                         \gamma_r^2=C_r\Lambda_r^2/j^4                \tag{6}
$$
by taking all depths. The split prime may change with the depth. Equation (6) is in characteristic zero in a common coefficient extension, so $\sqrt{C_r}\Lambda_r=\pm j^2\gamma_r$.

## Retaining full precision on the inert pair

We explain why the [unsquared comparison](../notes/2026-12-12-the-unsquared-inert-brandt-ideal-and-the-exact-order-of-the-two-logarithm-integer-tensor.md) here gives
$$
                         A_{ik}=\pm\sqrt{C_r}\,H_{\{i,k\}}\pmod n .    \tag{7}
$$
Use its extra regular angular variables with the full transverse tangent span, subtract the inert augmentation factors from both sides by division, and specialize the inert variables to zero modulo $n$ in their norm quotients. In the notation there write $F$ for the divided toric element and $Z'$ for the divided marked element. Under the specialization the latter has constant term the true mixed coefficient, with the extra Euler factors if extra variables have already been set to zero. This follows since both the constant and the linear coefficients of each inert norm vanish modulo $n$. The norm identity becomes
$$
          F^2=U Z'(Z')^\iota,\qquad Z'=u\,\operatorname{Pf}(N)^2
$$
with $u$ a unit and $\iota$ inverting the extra variables. The augmentation of $U$ is $C_r\bmod n$: the inert conductor product is one modulo $n$, the two inverted augmentation-difference signs cancel, and the toric normalizer has positive sign as in the one-prime comparison. Each new split conductor is one modulo $n$ and its integral correction has augmentation $P_v(1)^2/(v Q_v(1)^2)\equiv1\bmod n$ by [the split corrections](../notes/2026-12-12-two-integral-euler-corrections-and-the-quaternionic-quadratic-moment-at-every-regular-conductor.md).

The nilpotent cancellation proof in the unsquared comparison gives $F=\pm\sqrt{Uu u^\iota}\operatorname{Pf}(N)\operatorname{Pf}(N)^\iota$ at the constant term in the extra variables. In fact its proof takes a Hensel square root of precisely this unit before canceling, so its augmentation is $\pm\sqrt{C_r}\,u(0)$. The added split factors contribute $a_v-2$ on the toric moment and $Q_v(1)$ on the marked one, whose ratios are $-1$ modulo $n$. Removing those units gives (7). This is the step that would fail if one simply took a square root of a congruence in $O/n$.

Combining (7) with (3) of the actual determinant construction and (6) proves (1), hence (2). This unifies the split and inert scalar comparisons without proving that the common scalar is nonzero for infinitely many study primes.
