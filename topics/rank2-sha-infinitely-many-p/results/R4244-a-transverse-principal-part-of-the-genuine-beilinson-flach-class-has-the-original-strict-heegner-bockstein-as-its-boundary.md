# R4244 — A transverse principal part of the genuine Beilinson–Flach class has the original strict Heegner Bockstein as its boundary

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-transverse-principal-part-of-the-genuine-beilinson-flach-class-has-the-original-strict-heegner-bockstein-as-its-boundary.md)。以下保留全部证明正文。

# A transverse principal part of the genuine Beilinson–Flach class has the original strict Heegner Bockstein as its boundary

Let $E:y^2=x^3+225$ and fix two independent rational points $P_1,P_2$. Write $V=V_pE$, $\ell_j=\log_\omega P_j$, and $w=\ell_2P_1-\ell_1P_2$. Use unrestricted global cochains outside a fixed finite set $S$ containing $p$, the bad places and the indicated discriminants. The compact-support lift of the everywhere locally zero class $w$ pairs with $H^2(\mathbf Q_S,V)$ by Poitou–Tate duality. In particular the result concerns the original curve, allowing additional elements of $T_p\Sha(E)$.

Fix a negative fundamental discriminant with quadratic field $M$, character $\epsilon$, and associated quadratic twist $E^\epsilon$ of analytic rank one. Require all primes dividing the level of $E$ to split in $M$. There are infinitely many choices by the derivative nonvanishing theorem of Bump–Friedberg–Hoffstein. Fix a nonzero point $T_M$ on the rational rank-one line, viewed by twisting as an anti-invariant point of $E(M)$. Let $p$ be sufficiently large, ordinary for $E$ and split in $M$. Let $b_M\in H^1(\mathbf Q_S,L(\epsilon))$ denote the raw anticyclotomic character with opposite logarithms on the principal units at the two places over $p$. Here $L/\mathbf Q_p$ is a sufficiently large finite coefficient field. Extend the character from $M$ by quadratic descent.

Use the completed local ring $R=L[[X]]$ at the trivial character of the cyclotomic weight space and $K_X=L((X))$. Let $V_R$ be $V\otimes R$ with the inverse universal cyclotomic twist and let $z_M(X)\in H^1(\mathbf Q_S,V_R\otimes\epsilon)$ be the Beilinson–Kato class. Put $F(X)=L_p(E,1+s)$ in the corresponding coordinate. This is nonzero as a series by cyclotomic twist nonvanishing. It vanishes at the center. All local rings in this statement are in characteristic zero.

**Theorem.** The first transverse derivative of the Beilinson–Flach family attached to $E$ and the cuspidal theta family through $\mathrm{Eis}_1(1,\epsilon)$ gives a principal part on the original $V_R$. With the normalization specified below, its boundary in $H^2(\mathbf Q_S,V_R)$ is
$$
                     -t_M(X),\qquad t_M(X)=b_M\cup z_M(X).                 \tag{1}
$$
In particular $F(X)t_M(X)=0$. The image of this principal part in
$$
 H^1(\mathbf Q_S,V_R\otimes_R K_X/R)\big/
     \operatorname{im} H^1(C_R^\bullet[1/X])                              \tag{2}
$$
has order ideal equal to $\operatorname{Ann}_R(t_M)$, where $C_R^\bullet$ denotes the global cochain complex. In (2) and below the coefficient quotient means the localized cochain complex modulo the original complex. For continuous group cochains it is the union of the bounded-pole quotients $X^{-j}C_R^\bullet/C_R^\bullet$. The smallest allowable pole order after adding rational-in-$X$ cocycles and regular cochains is the least $e$ with $X^e t_M=0$.

The specialization of the boundary, paired against the strict lift $\widetilde w$, is $-\langle b_M\cup z_M(0),\widetilde w\rangle$. This can be nonzero even if $F$ vanishes to order greater than two. More precisely there is a fixed menu of $65$ such fields for which at every sufficiently large prime ordinary for $E$ and split in the whole menu, two nonzero principal-part readings have transcendental ratio after the following normalization. For each reading take the square and divide by $\log_\omega z_M(0)$, using the differential of the rational quadratic twist, or the corresponding algebraic rescaling on $E$. No condition on the original primary group enters this assertion.

## Recovering the principal part from the geometric family

Use the two-variable restriction of the Beilinson–Flach family, fixing the weight-two form for $E$, varying the weight of the theta family in a parameter $Y$, and retaining the cyclotomic variable $X$. Bertolini–Darmon–Venerucci, Proposition 4.1 and equation (23), give the induced Galois representation of the theta family in a neighborhood of weight one, including at that irregular point. At $Y=0$ the sum and difference of the two induction basis vectors are the bases of $1$ and $\epsilon$ in their equation (24). Their Theorem 4.2, equations (25)–(30), identifies the specialization of the genuine family in global cyclotomic Iwasawa cohomology with
$$
   u_M(X)\left(L_p(E^\epsilon,1+s)\,z_E(X),\;
                                      F(X)\,z_M(X)\right).             \tag{3}
$$
Here $u_M\in R^\times$ incorporates the fixed nonzero $p$-stabilization, period and smoothing factors. The theorem gives a nonzero value of the smoothing factor at the central integer. A change of the theta induction isomorphism or of the normalization of the family must be made in (3) as well. The proof of Theorem 4.2 uses nonvanishing at sufficiently deep cyclotomic twists; it does not require either untwisted complex center to be nonzero. Good ordinary reduction gives distinct roots, with ordinary root different from $\pm1$ by the complex absolute value of Frobenius. The fixed fields can be taken of odd discriminant prime to the level. [Bertolini, Darmon and Venerucci, Sections 2.4 and 4.1–4.3](https://www.esaga.uni-due.de/f/massimo.bertolini/publications/BDV-Final.pdf).

Make the following choice of the tangent while holding $X$ fixed. Divide the two inducing characters by the varying square root of their common determinant quotient. Its logarithm is half the sum of their logarithms, a cyclotomic character on the identity component. This is a change of the two-variable cyclotomic coordinate of the actual family. The remaining first derivatives on $G_M$ are opposites. Their difference restricts on the two principal-unit factors to opposite nonzero multiples of the logarithm, by the one-sided character construction in Section 4.2 of the cited paper. The finite unit and ideal class groups give uniqueness of the global raw anticyclotomic character with these restrictions. Scale $Y$ and choose the order of the induction basis so that the remaining derivative is $b_M$. Choose the descent cocycle with value zero on the specified complex conjugation. In the $1,\epsilon$ basis the derivative matrix, factored on the right by the specialization of the representation, has zero diagonal and the two off-diagonal entries $b_M$. For an element of $G_M$ this follows by conjugating $\operatorname{diag}(b_M,-b_M)$ into the sum and difference basis. For complex conjugation the induction permutation is constant. These two calculations determine the matrix on the whole group.

Represent the family modulo $Y^2$ by an inhomogeneous continuous one-cocycle. By (3) its second component at $Y=0$ differs from $u_M F z_M(X)$ by a coboundary. Lift that zero-cochain to the two-variable module and subtract its coboundary, so that the equality holds at the cochain level. For clarity, if a one-cochain on the family is $c_0+Yc_1$ and $\rho_Y(g)=(1+YB(g))\rho_0(g)$, the $Y$ term of $dc$ is
$$
         d_0c_1(g,h)+B(g)\rho_0(g)c_0(h).
$$
For the original $V_R$ component $U_M$ of $c_1$, this gives
$$
                     d_X U_M=-u_M F\, (b_M\cup z_M(X)).                \tag{4}
$$
The opposite component of $c_0$ contributes no diagonal term. This is the point of the determinant correction in the choice of tangent. Dividing $U_M$ by $u_MF$ in the localized cochain complex gives a cocycle modulo regular cochains. The connecting map gives (1) with the displayed negative sign. Changes of representative of $z_M$ change the divided cochain by a regular cochain and a meromorphic cocycle. The same statement for the geometric representative follows directly from (4). Exactness for $C_R^\bullet\to C_R^\bullet[1/X]\to C_R^\bullet[1/X]/C_R^\bullet$ identifies (2) with the $X$-power torsion of $H^2(C_R^\bullet)$.

To verify the assertion on minimal pole order, a representative with pole at most $j$ gives $X^jt_M=0$ by taking its boundary. Conversely, if $X^jt_M=0$, an integral-in-$X$ one-cochain $A$ satisfies $d_XA=-X^j(b_M\cup z_M)$. Its quotient by $X^j$ represents the same class in (2). Thus the minimal pole is an invariant of the cohomological boundary and can be positive even though the original Beilinson–Flach cochain itself is regular.

## Fixed global points and the marked specialization

For an analytic rank-one twist, Gross–Zagier and Kolyvagin identify its rational Selmer group with its Mordell–Weil line. Theorem A of Bertolini–Darmon–Venerucci in good ordinary weight two gives
$$
 \log_\omega z_M(0)=r_{M,p}\big(\log_\omega T_M\big)^2,
                 \qquad r_{M,p}\in\overline{\mathbf Q}^{\,\times},
$$
with the algebraic changes of differential and Euler factors included. In particular $z_M(0)$ is a nonzero scalar multiple of $T_M$. Writing $s_M=\langle b_M\cup T_M,\widetilde w\rangle$, bilinearity gives
$$
 \frac{\langle b_M\cup z_M(0),\widetilde w\rangle^2}
      {\log_\omega z_M(0)}=r_{M,p}\,s_M^2                               \tag{5}
$$
with the indicated differential convention. The algebraicity in (5) uses the rank-one logarithm theorem; arbitrary rescaling of $z_M$ by a $p$-adic period would change this assertion.

For use on $E_{225}$ itself, here is how to choose the fixed points for the menu. The sign of $E$ is positive. The negative derivative twists with the old primes split from Bump–Friedberg–Hoffstein supply independent quadratic characters after successively excluding the finitely many classes in the span of the preceding ones and the character of the original CM field. The rank-one points on these twists give anti-invariant algebraic points of $E$ with independent quadratic characters. Any rational relation modulo torsion splits into its quadratic components in the compositum, so these points are independent. The proofs of the [seventeen-source strict pairing](../notes/2026-12-14-seventeen-fixed-rank-one-twists-detect-every-marked-strict-line-by-an-actual-global-anticyclotomic-bockstein.md) and of the [two-point realization and its dimension-one period bound](../notes/2026-12-14-two-fixed-rational-points-on-one-semiabelian-variety-realize-the-original-cross-bocksteins-with-a-transcendental-projective-ratio.md) use only these hypotheses on the sources, independent rational points of the target, and independence of the two Poincare extension classes over its endomorphisms. For this CM target the last condition follows because both points are rational and conjugation acts nontrivially on the CM field: subtract a conjugated relation and then use rational independence modulo torsion. Those proofs therefore apply to $E_{225}$, with the same bounds $16$ and $64$. Among $65$ sources there are two nonzero $s_M$ with transcendental ratio. Squaring such a ratio and multiplying by a nonzero algebraic number still gives a transcendental number, proving the assertion for (5). [Bump, Friedberg and Hoffstein, derivative nonvanishing theorem](https://wstein.org/papers/bib/bump-friedberg-hoffstein-nonvanishing.pdf).

The boundary measures the coefficient of the original curve in the actual deformation. Its nonzero pairing proves that the division in (4) cannot be made regular by changing the global cocycle. Equation (4) supplies an annihilator, not an upper bound on the zero order of $F$. A source-first triple Massey construction would require a separate defining system. In particular the ordering with $b_M$ next to $z_M(0)$ would already require the nonzero cup detected here to vanish. No tame-conductor comparison or finiteness of an additional usual primary group follows just from (4).
