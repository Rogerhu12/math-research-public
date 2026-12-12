# R2749 — The ternary Gram matrix of all mixed symbols without a local reduction condition

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-ternary-gram-matrix-of-all-mixed-symbols-without-a-local-reduction-condition.md)。以下保留全部证明正文。

# The ternary Gram matrix of all mixed symbols without a local reduction condition

Use $389\mathrm a1$, the basis, integral sections, clearing factor $D_E$ and scalar $\gamma_p$ of [R2725](../notes/2026-12-12-a-single-integral-scalar-for-all-silent-modular-symbol-quadratics-and-the-actual-poincare-regulator.md). At each odd good prime $t$ put $N_t=\#E(\mathbf F_t)$, $C_t=\mathbf F_t^\times/\{\pm1\}$, and form the actual matrix
$$
          (H_t)_{ij}=[N_t]U(P_j,P_i)\bmod t\in C_t.
$$
Multiplication takes place on the extension by the torus. For different such primes $q,r$ consider the integral mixed symbol
$$
 L_{qr}=\sum_{b\in(\mathbf Z/qr)^\times} D_E[b/(qr)]^+\, b_q\otimes b_r
                        \in C_q\otimes_{\mathbf Z} C_r .
$$
Write $[H,K]=H_{11}\otimes K_{22}+H_{22}\otimes K_{11}
 -H_{12}\otimes K_{21}-H_{21}\otimes K_{12}$ for the polarized determinant.

**Theorem.** At every sufficiently large nonanomalous ordinary $p$, on the entire $p$-part one has
$$
                         L_{qr}=D_E\gamma_p[H_q,H_r].                 \tag{1}
$$
Both matrices are symmetric on these parts. In particular the mixed symbol vanishes to the full common precision if either place splits completely on the corresponding division module. This last vanishing contrasts with the possible unit square for the geometric **single** symbol at such a place in [R2745](../notes/2026-12-12-a-four-by-four-frobenius-determinant-for-the-entire-integral-tame-regulator-and-its-exact-square-on-split-division-fields.md).

For disjoint sets of row primes and column primes all $1\bmod p^a$, orient each prime once and use the corresponding index modulo $m=p^a$ in each of the two factors. The matrix of true mixed symbols factors through a free module of rank three, with a common multiplier $D_E\gamma_p$. In particular every four-rowed minor is zero. Among the three-by-three submatrices one can attain all three truncated Smith exponents equal to $\min(a,h_p)$ simultaneously, where $h_p$ is the length of the full usual primary, with infinity allowed.

## The common strict lattice and the extra precision

Assume $m\mid q-1,r-1$. Put $M=E(\mathbf Q)$ and let $M_{qr}$ be the kernel of simultaneous reduction, with index $i$. Choose the columns of an oriented basis as $W$, so $\det W=i>0$. The finite reduction group shows $i\mid N_qN_r$. Use [R2737](../notes/2026-12-12-a-unit-kato-cofactor-on-unsieved-tame-group-rings-and-the-integral-sum-over-all-imprimitive-faces.md) on the three factors $q,r,s$, with the first two of order $m$ and the last of order $p^b$, $b\ge a+v_p(i)$. Take $s$ silent with point matrix $B_s^{\rm pts}$ of unit determinant as in [R2694](../notes/2026-12-12-one-integral-poincare-point-reads-the-entire-prime-power-tame-point-pairing-and-its-regulator.md). Use variables $X,Y,Z$ in that order, each equal to a generator of index one minus one.

The augmented complex relaxed at $q,r$ and finite at $p$ has the same compact kernel as the usual one. At each of the two primes the singular quotient has zero first cohomology on the compact lattice by the Frobenius weight. If this kernel has rank greater than two then the whole quadratic part of the appended determinant is zero. The same holds for all its faces, hence for the actual symbols by R2737. This proves (1) for $\gamma_p=0$.

Otherwise use $P_1,P_2$ as kernel columns. The dual complex is strict at both primes, with kernel $M_{qr}\otimes\mathbf Z_p$ by the two reduction maps and absence of compact local invariants. Use the rows dual to the basis $W$ on the free cokernel. By the expansion of [R2741](../notes/2026-12-12-the-same-rank-two-scalar-at-every-good-prime-conductor-with-the-exact-reduction-index.md), denoting the normalized Kato coordinate by $\mathcal Z$, we have with a single $A\in\mathbf Z_p$
$$
 \begin{aligned}
      [XY]\mathcal Z_{qrs}&=A[B_q,B_r]\pmod m,\\
      [Z^2]\mathcal Z_{qrs}&=Ai\det B_s^{\rm pts}\pmod {p^b}.
 \end{aligned}                                                       \tag{2}
$$
Here $B_t$ has columns the two toric indices of the sections on the corresponding column of $W$, taken modulo $m$ at $t=q,r$. The simultaneous use of the local calculation in R2741 can be justified directly. Choose a global division of the strict point and the unique compatible formal division separately at each of $q,r$. Their differences are local torsion trivializations defining the strict class. At each place the local calculation can use the representative with that formal division, by changing the restriction by its local coboundary together with the trivialization. Equivalently use the local cone for the strict condition. The torus component after that change is the Kummer value of the rigidified residue. A direction ramified only at $q$ has zero invariant at $r$ because both the direction and the corrected torus Kummer cocycle are unramified there, and conversely. For $s$ both invariants are zero, giving the restriction of the point matrix. This explains the same sign convention for both first derivatives, immaterial in the determinant. The constant complementary block and augmented unit are common in (2).

Project to $s$. The two omitted factors have augmentations $-N_q,-N_r$ and the one-place coefficient at $s$ is $-N_s\gamma_p\det B_s^{\rm pts}$ modulo $p^b$. Hence
$$
                   A=-N_s\gamma_p N_qN_r/i\pmod m.
$$
As in R2741 the loss in dividing by $i$ was paid **before** this reduction. Projection to $q,r$ multiplies the mixed coefficient by $-N_s$. The corrections of R2737 between $\mathcal Z_{qr}$ and $\Theta_{qr}$ contribute no $XY$: the one-place symbols have no constant or linear term and involve just their own variable. Thus
$$
         [XY]\Theta_{qr}=\gamma_p (N_qN_r/i)[B_q,B_r]\pmod m.          \tag{3}
$$
The true $L_{qr}$ in the chosen indices is $D_E$ times the left side, without a factor two.

## Integral matrix identity before taking indices

In the notation of R2745 at $t$, write $F_t,V_t,C_t^{\rm tor}$ for Frobenius, the two point columns and the torus cochains. Put $A_t=F_t-I$ and use integral lifts from those compatible divisions. Define
$$
 H'_t=N_t C_t^{\rm tor}-V_t^t JF_t\operatorname{adj}(A_t)V_t,\qquad
 B'_t=C_t^{\rm tor}W-V_t^t JF_t A_t^{-1} V_t W .
$$
The second expression is integral since $V_t W$ is in the image of $A_t$ over $\mathbf Z_p$. By the adjusted divisions in R2745, $B'_t$ reduces to $B_t$ and $H'_t$ to the index of $H_t$: for the latter apply the same adjustment on the lattice with columns $N_t I$, using the multiples of the original sections. There is an exact equality over $\mathbf Z_p$
$$
                             H'_t W=N_t B'_t .
$$
Polarizing the identity $\det(SW)=i\det S$ and cancelling in characteristic zero gives
$$
             [H'_q,H'_r]=(N_qN_r/i)[B'_q,B'_r].
$$
Both sides are integral. Reducing now proves (1) even when some $N_t$ vanish modulo $m$.

Modulo $m$ one has $F_t\operatorname{adj}(A_t)=-A_t$ by Cayley–Hamilton and $\det F_t=1$. R2745 gives $C_t^{\rm tor}-(C_t^{\rm tor})^t=V_t^t J V_t$. Since $JA_t+A_t^tJ=(\operatorname{tr}F_t-2)J$ and $N_t=2-\operatorname{tr}F_t$ modulo $m$, the alternating part of $H'_t$ is zero. If $F_t=I$ modulo $m$ the entire matrix is zero.

Finally the polarized determinant on symmetric matrices has matrix
$$
                   \begin{pmatrix}0&0&1\\0&-2&0\\1&0&0\end{pmatrix}
$$
in the coordinates $(11,12,22)$. This proves the asserted factorization and the vanishing of all minors of size four. By R2694 choose three distinct silent places on each side giving a basis of the three coordinates: division by $N_t$ there is by a unit, and the point matrices can be prescribed. The resulting mixed block is $D_E\gamma_p$ times an invertible matrix, proving sharpness at each precision. The same formula shows that unbounded support of the mixed orders would suffice for infinitude if restricted to the eligible study primes. The rank bound alone allows every such mixed entry to vanish.
