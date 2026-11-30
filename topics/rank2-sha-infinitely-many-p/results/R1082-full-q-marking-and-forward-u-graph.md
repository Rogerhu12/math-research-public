# R1082：完整辅助q标记与第二腿真实正向Uq图

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**完整q框及实际正向Uq的图核已证明；主目标未完成。** 两个389位置分别保留；rank-one返回使用真dual箭得到δ(τ/(k₀n₁))，不是整个prime-to-q度。文中m=(q−1)/p仅是q标记纤维指数，不是移动Pell背景中先固定的常数。

Fix an oriented mixed or equal pair of tame arrows at $389$. In the whole two-leg arithmetic trace take the two actual symplectic-frame tests with first isogeny kernels $\langle P+Q\rangle$ and $\langle P-Q\rangle$, $[P,Q]=1$ at $q$. Here $q\equiv3\bmod4$, $q-1=mp$ and $p\nmid m$. The genuine $(\mathfrak q,\bar{\mathfrak q})$ ray markings and the first balanced determinant normalization are as in the two-frame formula of R1082. Its outside scalar is $-1/2$. The following displays the inside marked sum, in the convention that a scalar $s$ acting by pullback $v(P)\mapsto v(sP)$ has signed coefficient $+\delta(s)$, for the actual quotient $\delta:\mathbf F_q^\times\to\mathbf F_p$. If all Artin indices are inverted the displayed signed test is inverted accordingly.

On the full single-generator curve the projector to the prime-to-$p$-trivial diamond is $e_m=m^{-1}\sum_{s\in\ker\delta}\langle s\rangle$. Composing $e_m$ with the true signed tensor $D=\sum_b b\sigma^b$ gives exactly $m^{-1}\sum_{s\in\mathbf F_q^\times}\delta(s)\langle s\rangle$. Its kernel on a pair of marked generators therefore has weight $\delta(s)/m$ when the second marked point is $s$ times the image of the first. The coevaluation on a finite marked fibre before this projector is the identity kernel, with the delta function normalized at a single actual generator. Equivalently pullback from the order-$p$ quotient and pushforward back divide by the fibre index $m$. There is no division by the residual $p$. All determinant-one bases $(P,Q)$ on the chosen Weil component are summed. A common fine marking, or the common stabilizer denominators of the original moduli problem, is used in all terms.

Write $\iota_i:A\to A_i$ for the two actual first and second theta arrows away from the frame at $q$; at the mixed $389$ pair their degrees $n_1,n_2$ are respectively $389,1$ or $1,389$. Simultaneous tame conjugations and finite marking operations described in the preceding computation are made first. Let $\Psi$ denote the forward prime-to-$q$ isogeny in the Frobenius graph in the direction from the first theta object to the second object after any indicated $q$ arrow. Denote its degree by $k_0$ (in the primitive Frobenius diagram $k_0=r$). Equalities of points below hold on the common $A[q]$ after the indicated dual isogenies; every prime-to-$q$ arrow is an isomorphism on these points. This records the carries separately for the two actual $389$ positions.

## The invertible marking

Without an extra $U_q$ the condition on the actual generators is
$$
 \iota_2 Q=s\Psi\iota_1 P,\qquad
 \alpha=\widehat\iota_2\Psi\iota_1,\qquad
 n_2 Q=s\alpha P .
 \tag{1}
$$
At $q$, $\alpha$ is invertible and $\det\alpha=k_0n_1n_2$. Put $\alpha P=t Q$, thus $\delta(s)=\delta(n_2)-\delta(t)$. Write $e$ for the number of its fixed projective lines and $J_L$ for the indicator of $\alpha L=L$. If $F(L)$ is the genuine first-isogeny value on the line $L$ with all the other weights retained, the inside weight at each $L$ from (1) is exactly
$$
 \frac{\delta(k_0 n_1/n_2)}{m}(e-2J_L).
 \tag{2}
$$

Here is a calculation also useful for the noninvertible case. For a line represented by $v$ with $c(v)=[v,\alpha v]\ne0$, the points $P=u v$ have $t=u^2 c(v)$ and $Q=\alpha v/(u c(v))$. Their first two kernel lines are the lines through $v+z\alpha v$ where $z=\pm1/(u^2c(v))$. Since $q\equiv3\bmod4$ the two signs are the two square classes. Each $z\ne0$ occurs exactly twice with $\delta(t)=-\delta(z)$. At fixed $L=\langle l\rangle$ one has
$$
 z(v,L)=-[v,l]/[\alpha v,l].
 \tag{3}
$$
If $L$ is not stable this is a projective bijection in $v$. Exclude $0,\infty$ and the eigenlines of $\alpha$. At an eigenline of eigenvalue $\lambda$ the excluded value is $-1/\lambda$. The sum of $\delta$ on $\mathbf F_q^\times$ is zero (each of its $p$ values occurs $m$ times). This computes the contributions from all nonstable $L$. If $L$ is stable with eigenvalue $\lambda$, (3) is the constant $-\lambda/\det\alpha$ on allowed $v$, of which there are $q+1-e$. For scalar $\alpha$ there are no allowed $v$. Consequently the unweighted count modulo $p$ is $-2(e-2J_L)$, and the sum of $\delta(t)$ is $-\delta(\det\alpha)(e-2J_L)$: this also holds for a single Jordan line because $\det\alpha=\lambda^2$, and in the scalar case $q+1-2=0$ in $k$. Substituting the actual $\delta(s)$ proves (2). It retains each of the two fixed directions at a split regular matrix and the unique fixed direction at a Jordan matrix. For $k_0=r\equiv1\bmod q$, the two mixed orientations specialize to the two opposite signs of $\delta(389)$. Formula (2) is a combination of two actual Iwahori marking counts, one with an independent fixed $q$ line and one with the fixed line equal to the first kernel. It is not an independent nonvanishing theorem for a ray-root difference.

## The forward $U_q$ on the second compact test

Apply the true forward Hecke correspondence on the second compact marking. It chooses $H\subset A_2[q]$ of order $q$ with $H\ne\langle\iota_2 Q\rangle$, and sends the second point to $\lambda\iota_2Q$ on $A'_2=A_2/H$, for the quotient isogeny $\lambda$. There are exactly $q$ choices from a source point. In the reverse direction the dual kernel is determined by the target marked point and the original point has $q$ actual lifts differing by the source kernel. This is the usual $U_q$ on the compact test paired with $U'_q$ on the covariant coefficient; see Marannino §2.3, Eq. (2.3), and the original single-ray Hecke quotient. There is no averaging by $q-1$ or an independently selected lift to level $q^2$. The isogeny action on the coefficient sheaf travels with $\lambda$.

The marked relation and a corresponding integral return are
$$
 \lambda\iota_2Q=s\Psi\iota_1P,\qquad
 \alpha=\widehat\iota_1\widehat\Psi\,\lambda\iota_2,\qquad
 \alpha Q=s k_0n_1P,\qquad
 \deg\alpha=q k_0 n_1n_2 .
 \tag{4}
$$
In particular $\alpha$ has rank **exactly one** on $A[q]$. Its kernel recovers precisely the true $H$ under $\iota_2$, and the nonzero right-hand side forces $\iota_2Q\notin H$. Conversely the equality on $q$-torsion in (4) gives back the marked $\lambda\iota_2Q=s\Psi\iota_1P$, because $\widehat\iota_1\widehat\Psi$ is invertible on $q$-torsion. This verifies the marking condition for an actual integral return with the fixed away-from-$q$ flags and the indicated quotient marking. One does not infer a global return merely from a matrix over $\mathbf F_q$. All genuine closed points and the original scheme-theoretic or stack multiplicities outside the generator count are retained. The generator and finite-group covers are étale in the good reduction characteristic, so each actual generator lift in these index computations has multiplicity one.

Set $(P',Q')=(Q,-P)$. Its determinant is still one, and this operation permutes the two first kernel lines without changing their sum. Now $\alpha P'=tQ'$ with $t=-s k_0 n_1$. Thus the original index used in the signed trace is
$$
 \delta(s)=\delta(t)-\delta(k_0n_1).
 \tag{5}
$$
The trace and determinant of $\alpha$ here are taken in the specified integral orientation of (4). Retaining the dual arrow is essential: the normalizing factor in (5) is $k_0n_1$, not the entire prime-to-$q$ part of $\deg\alpha$.

Let $I=\operatorname{im}\alpha$, $K_0=\ker\alpha$, and $\tau=\operatorname{tr}\alpha\bmod q$. If $\tau\ne0$, $I\ne K_0$. For a fixed $L$ different from both, (3) is a bijection of projective lines; $K_0$ accounts for its pole and $L$ for its zero. The additional excluded line $I$ has value $-1/\tau$. The twice-counted sum of $\delta(t)$ is therefore $-2\delta(\tau)$, and the unweighted number is $2(q-2)\equiv-2\bmod p$. For $L=I$ no first kernel line is possible. For $L=K_0$ the ratio in (3) is constantly $-1/\tau$ on $q-1$ projective $v$, giving zero in both tests modulo $p$. If $\tau=0$, then $I=K_0$. For $L\ne I$ equation (3) is again bijective but only the zero and the pole are excluded; both the signed sum and its count $2(q-1)$ vanish. There are no terms for $L=I$. This pays the entire trace-zero rank-one locus as well.

It follows from (5) that for the second forward $U_q$ the inside geometric first-leg sum is zero when $\tau=0$, and otherwise equals
$$
 -\frac{2}{m}\,\delta\!\left(\frac{\tau}{k_0n_1}\right)
 \left(\sum_{L\in\mathbf P^1(\mathbf F_q)}F(L)-F(I)-F(K_0)\right).
 \tag{6}
$$
The sum over all directions, with the original normalized $q$-isogeny and its coefficient map, is the actual $q^{-h}T_q$ on the first spherical vector. No invariance of $F$ under substitution of any single direction is used. The outside $-1/2$ of the two-frame normalization is applied after (6). Applying instead the transposed physical correspondence requires transposing the marked equation and its Tate arrows; it is not the operation of erasing the carry in (5).

On each complete split-ray compact head the stated forward operator is the adjoint of the covariant ordered $U'_q$. Its eigenvalue is the surviving unramified Hecke root, including the actual opposite-prime ray label, hence belongs to $R^\times$. The two residual $q$ roots on (2) of the genus argument are opposite and distinct since $q$ is inert for $F_+$ and unramified for the residual induced representation. The common arithmetic sampling and genus proof applies with this additional genuine Hecke correspondence. A ray eigenvalue multiplying $D$ has its true $N_C$ carry, shared by the two symplectic tests, for which the augmentation comparison uses the original norm. The complete determinant component, both $389$ assignments and the two original $q$ roots survive this operation. There is no claim that an individual root has nonzero response.

## The ordinary horizontal ends and independent finite digits

At any ordinary integral return counted in (6), $\tau\ne0$ and $v_q(\deg\alpha)=1$ force $\mathbf Z_q[\alpha]\simeq\mathbf Z_q\oplus\mathbf Z_q$, since the characteristic polynomial has two distinct roots modulo $q$. Thus $q$ is split in its quadratic endomorphism field, the actual CM order is maximal at $q$, and its two horizontal $q$-subgroups are precisely $I$ and $K_0$. Their two eigenvalues reduce to the nonzero $\tau$ and zero respectively. This proves with the actual CM order that the two ends in (6) are horizontal; there is no unaccounted nonmaximal-order ascending correction on the nonzero part of (6). The nonzero residue $\tau$ is the residue of the CM integer $\alpha$ at the opposite $q$-prime to that dividing $(\alpha)$.

It is possible to remove both $389$ carries while keeping the test prime regular. In addition to $q\equiv1\bmod p$, $v_p(q-1)=1$, $q\equiv3\bmod4$, $q$ split in $K$, $\chi_d(q)=-1$, choose $389$ to be a $p$th power modulo $q$. The Kummer field $\mathbf Q(\mu_p,389^{1/p})$ over $\mathbf Q(\mu_p)$ has degree $p$ by valuation at $389$, and is nonabelian over $\mathbf Q$. Its intersection with the fixed abelian congruence fields and the $E[p]$ field over the prescribed abelian data cannot acquire this degree-$p$ part: a solvable quotient of the $E[p]$ image kills its perfect special linear group, and adjoining abelian fields does not produce the nonabelian Kummer semidirect product. Thus one may choose the split Kummer Frobenius, the required nontrivial $p^2$-cyclotomic Frobenius and the prescribed regular $E[p]$ eigenvalues simultaneously. With $r\equiv1\bmod q$, (2) then vanishes for both mixed orientations, whereas (6) retains $\delta(\tau)$. Locally the norm relation on a split CM return gives $(\alpha_{\mathfrak q}/q)\alpha_{\bar{\mathfrak q}}\equiv k_0n_1n_2\bmod q$ with both factors units. This constrains the product, not either unit alone. Prescribing a nonzero index at one selected return is compatible with the norm relation. No passage from one such return to nonzero of the full weighted arithmetic sum has been made.

Sources: the physical two-frame formula in R1082, *Two symplectic frames at a good prime*, and the Hecke adjunction and original ordered theta quotients in Marannino, *Diagonal cycles and anticyclotomic twists of modular forms at inert primes*, §2.3 Eq. (2.3) and §3, https://link.springer.com/article/10.1007/s40687-026-00651-w .

## Dependencies and determinant restriction

The tame parts and first old lines are exactly [the full finite-type kernels](R1082-full-tame-local-types-and-marked-return-kernels.md). The arithmetic lift and original-family comparison use [the complete two-leg graph](R1082-full-two-leg-compact-lift-and-common-frobenius.md) and [genus averaging with the two primitive ray roots](R1082-genus-average-and-primitive-ray-roots.md). The adjunction of the covariant and compact Hecke operators is the one in Marannino, [§2.3, equation (2.3)](https://link.springer.com/article/10.1007/s40687-026-00651-w), with each isogeny acting on its original coefficient sheaf.

Equations (1) and (4) deliberately use opposite integral return orientations. Their signed normalizing factors are therefore different. For a mixed pair and the primitive Frobenius graph, the zero-\(U_q\) degree is \(389r\), while the one-\(U_q\) degree is \(q389r\). Since \(\chi_d(q)=-1\), the local determinant conditions of these two graphs cannot be interchanged. The construction removing \(\delta(389)\) is a valid selection of auxiliary primes, but a nonzero individual \(\delta(\tau)\) does not prove that the resulting complete arithmetic trace is nonzero.

The horizontal-end assertion uses \(\tau\ne0\): it forces the actual CM order to be maximal and split at \(q\). At \(\tau=0\), the whole finite marking sum is zero by the explicit calculation above, including the nilpotent locus.
