# R1954 — The tame Mordell–Weil pairing as the first variation of one elliptic Frobenius determinant

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-tame-mordell-weil-pairing-as-the-first-variation-of-one-elliptic-frobenius-determinant.md)。以下保留全部证明正文。

# The tame Mordell–Weil pairing as the first variation of one elliptic Frobenius determinant

Let \(E:y^2=x^3+225\), \(K=\mathbf Q(\delta)\), \(\delta^2=-3\), and let \(P_1,P_2\) be a basis of \(E(\mathbf Q)\) modulo torsion. Put
\[
 X_1=12[\delta]P_1,\quad X_2=12P_2,\quad
 X_+=X_2+X_1=(x_+,y_+),\quad X_-=X_2-X_1=(x_-,y_-).
\]
Then \(X_-=\overline {X_+}\), \(x_+\ne x_-\) and \(y_+y_-\ne0\). The last assertions follow from independence and infinite order. Write \(d_X\) for a generator in \(\mathcal O_K\) of the square root of the denominator ideal of \(x(X)\). Choose \(d_-= \overline {d_+}\) for the last two points, with \(d_\pm=d_{X_\pm}\). The displayed integral model is minimal over \(K\). Away from the place above 3 the discriminant valuations are less than \(12\). At that place \(v(225)=4\) with \(v(\delta)=1\). As 2 is a unit, complete the square on any integral competing model. Scaling down by a uniformizer would require \(v(r^3+225)\ge6\) for the translated origin \(x=r\), which is impossible since \(3v(r)\ne4\). These are the marks and the denominator normalization in [Jaswal, Definition 4.1 and §9.2, especially pp. 25 and 67](https://manvirjaswal.github.io/papers/congruent-rank-two/jaswal-rank-two-congruent.pdf). We compute the pairing from the definition, independently of any assertion about the finiteness of the Tate–Shafarevich group.

Let \(\ell\) be a split prime of good reduction, sufficiently large to avoid the fixed poles, denominators, coincidences and 2-torsion specializations of these marks. Choose an orientation \(\lambda\mid\ell\), hence an embedding of the reduced marks into \(\mathbf F_\ell\). Write \(D_1=\#E(\mathbf F_\ell)\). Take any \(p>5\) dividing \(\ell-1\) with \(p\nmid D_1\); \(p\) may be ordinary or supersingular for \(E\). Choose a generator \(g\) of \(\mathbf F_\ell^\times\), and let \(L(u)=\log_g(u)\bmod p\). The branch of the tame angular coordinate is fixed by this one \(g\). A sixth root of unity always has logarithm zero. Set
\[
 P(U)=(U-1)\big((Ux_+-x_-)^3+225(U-1)^3\big),\qquad
 J=L(y_-/y_+),\qquad H=L(d_-/d_+).
\]
This quartic is fixed over \(K\), has four distinct roots, and has nonzero constant \(y_-^2\) and leading coefficient \(y_+^2\). In fact \(a=(Ux_+-x_-)/(U-1)\) gives an isomorphism of the smooth projective curves \(Y^2=P(U)\) and \(y^2=a^3+225\) by \(Y=(U-1)^2y\). The two points over zero and the two over infinity are exactly the two signed pairs of marks.

For \(r\ge1\), write \(D_r=\#E(\mathbf F_{\ell^r})\), let \(\chi_r\) be the quadratic character of that field extended by zero, and use \(L_r=L\circ N_{\mathbf F_{\ell^r}/\mathbf F_\ell}\). Define the finite complete sum
\[
 S_r=\sum_{u\in\mathbf F_{\ell^r}^\times}\chi_r(P(u)) L_r(u).
\]
With \(j_\ell\) the oriented tame Mordell–Weil pairing of \([\delta]P_1,P_2\), we prove
\[
       S_1=288D_1j_\ell-2J-2D_1H,\qquad
       S_r=r(D_r A-2J),\qquad A=288j_\ell-2H
                    ={S_1+2J\over D_1}\quad\text{in }\mathbf F_p .       \tag{1}
\]
The second formula includes \(p\mid r\) and \(p\mid D_r\), and makes no choice of \(p\)-division points in the larger fields. Reversing the choice of angular generator scales every logarithm and the pairing together. Interchanging \(\lambda,\bar\lambda\) exchanges the two marks and the angular orientation. In particular the square of the corrected expression is independent of a simultaneous orientation reversal.

## The Lang divisor removes all variable study-division points

Write \(f(a)=a^3+225\) and \(\phi\) for the \(\ell\)-power Frobenius on the reduced curve. The endomorphism \(b_r=\phi^r-1\) is separable with geometric kernel \(E(\mathbf F_{\ell^r})\) and differential \(-1\) in the Néron frame. There is an explicit rational function \(F_r\) with divisor \(\ker b_r-D_r(O)\). In our split auxiliary characteristic, the finite rational 2-torsion consists of all three nonidentity points or none: the field contains all cube roots of unity. Let \(e_r=1\) in the former case and \(0\) in the latter. Then, up to a nonzero constant,
\[
        F_r(x,y)=y^{e_r}
             \prod_{\substack{a\in\mathbf F_{\ell^r}\\ \chi_r(f(a))=1}}
                    (x-a).
\]
Every nonidentity rational point is a simple zero and there are no other zeros. The pole at \(O\) has order \(D_r-1\), which verifies the divisor including its value at the origin. For a finite point \(X=(x_X,y_X)\) among our two marks, \(D=d/(dx/(2y))\) gives
\[
       D F_r(X)=2y_X^{1+e_r}
          \prod_{\substack{a\in\mathbf F_{\ell^r},\ a\ne x_X\\ \chi_r(f(a))=1}}(x_X-a)
\]
in the displayed normalization.

Let \(\Psi_p\) be the ordinary division function normalized by leading coefficient \(p\) at \(O\). At the two marks take the reductions \(Y_\pm\in E(\mathbf F_\ell)\) of the true local division points \([p]Y_\pm=X_\pm\). They exist uniquely over the base field because \(p\nmid D_1\). The two functions
\[
              F_r([p]W)\Psi_p(W)^{D_r},\qquad
              \Psi_p([b_r]W)F_r(W)^{p^2}
\]
have the same divisor by commutation of the endomorphisms and the two division-function divisors; their ratio is constant. Use \(W=Y_\pm+t\) with the same formal parameter of leading differential one. On the left the first coefficient is \(p\,D F_r(X_\pm)\Psi_p(Y_\pm)^{D_r}\). On the right \(\Psi_p([b_r]W)\) has leading term \(p(-t)^{1-p^2}\), while \(F_r(W)^{p^2}\) starts with \((D F_r(Y_\pm)t)^{p^2}\). Taking the ratio of the two marked equalities eliminates the global constant and all differential scalings, even when \(p\mid D_r\). Applying \(L_r\) kills the \(p^2\)-th powers. It follows that
\[
 D_r\,r L(\Psi_p(Y_+)/\Psi_p(Y_-))
                = L_r(D F_r(X_-)/D F_r(X_+)).                        \tag{2}
\]
The argument inside \(L\) on the left belongs to the base field. The comparison uses the formal differential of the Lang map, and requires no choice of a period or of a lift of a finite-field logarithm.

By conjugation, \(\overline {X_1}=-X_1,\ \overline {X_2}=X_2\). The two single-point contributions in the polarization of the tame height vanish: \(\Psi_p\) is even, the division points are unique locally and the oriented denominators are exchanged up to a sixth root of unity. The two local terms at \(X_+\) are the \(\lambda\)-readings at \(X_+\) and \(X_-\), respectively. The precise definition of the pairing therefore gives
\[
       144j_\ell=L(\Psi_p(Y_+)/\Psi_p(Y_-))+H .                      \tag{3}
\]
All the fixed global denominator factors are retained here.

To evaluate the right hand side of (2), put \(R(a)=(x_--a)/(x_+-a)\) and omit \(x_\pm\) from the products. Squaring the ratio of the two derivatives shows that the remaining partial product is the product of \(R(a)^{1+\chi_r(f(a))}\) over \(f(a)\ne0\), multiplied by \((y_-/y_+)^{2(1+e_r)}\). The factors exchanged at \(a=x_\pm\) give a sign before squaring. Now \(R\) sends the finite field with \(x_\pm\) removed bijectively to its multiplicative group with \(1\) removed, of total product \(-1\). At the roots of \(f\) the removed product of \(R(a)\) is \((y_-^2/y_+^2)^{e_r}\), because either all or none of the roots are rational. Finally \(\chi_r(f(a))=\chi_r(P(R(a)))\) since the fourth power \((R(a)-1)^4\) is a nonzero square at these finite \(a\). Consequently
\[
 \left({D F_r(X_-)\over D F_r(X_+)}\right)^2
      =-\left({y_-\over y_+}\right)^2
                    \prod_{u\in\mathbf F_{\ell^r}^{\times}} u^{\chi_r(P(u))}.
\]
Equations (2) and (3), using \(L_r(-1)=0\), give (1).

## The actual elliptic block of the first Mellin variation

Use the infinitesimal character \(u\mapsto 1+\varepsilon L(u)\), where \(\varepsilon^2=0\) in \(R=\mathbf F_p[\varepsilon]/(\varepsilon^2)\). Equivalently reduce the finite-order Kummer character \(u\mapsto\zeta_p^{\log_g u}\) modulo \((\zeta_p-1)^2\) with \(\zeta_p\mapsto1+\varepsilon\), choosing the character-sheaf convention which gives that trace. On \(\mathbf P^1\) with zero, infinity and the four roots removed, tensor its rank-one sheaf with the quadratic sheaf of \(P\). Let \(\Phi_\varepsilon\) be the Frobenius on compactly supported degree-one cohomology with the trace-formula convention. The integral lattice over \(\mathbf Z_p[\zeta_p]\) is free of rank four and commutes with this reduction. Indeed \(H_c^0=0\) and \(H_c^2=0\) on the residue sheaf since it has nontrivial inertia at each of the four branch points. Tameness and the Euler characteristic formula give \(\dim H_c^1=4\) on the residue sheaf. Perfectness and reduction of compactly supported cohomology on the smooth affine curve then give the free integral assertion. For a nontrivial characteristic-zero finite character of \(\mathbf F_\ell^\times\), the trace at a point of \(\mathbf F_{\ell^r}\) uses its composition with the norm; hence the same is true for the first-order deformation. The complete complex Mellin sum has absolute value at most \(4\sqrt\ell\) for any nontrivial character, because all six local monodromies are then nontrivial and the rank-one sheaf has weight zero.

At \(\varepsilon=0\), the two-dimensional boundary contribution from the rational pairs over zero and infinity has Frobenius \(1\) on both coordinates. The complementary factor in the characteristic polynomial is that of \(H^1(E)\), since \(Y^2=P(U)\) is the original elliptic curve and this is its anti-invariant cohomology. One can also check the traces directly:
\[
       \sum_{u\in\mathbf F_{\ell^r}^\times}\chi_r(P(u))
                   =-2-a_r,\qquad a_r=\ell^r+1-D_r .
\]
There are two rational points at infinity and two over zero. The two residual characteristic polynomials \((1-z)^2\) and \(1-a_1z+\ell z^2\) are coprime over \(\mathbf F_p\), since \(D_1\) is a unit. Coprime factorization therefore lifts through the dual numbers and singles out actual Frobenius-stable free rank-two summands. At the special fiber the boundary idempotent is \((\Phi_0^2-a_1\Phi_0+\ell)/D_1\): the boundary Frobenius is the identity and the complementary Frobenius satisfies its elliptic polynomial. This decomposition is local at the specified auxiliary Frobenius.

The trace formula and (1) give \(\operatorname{Tr}\Phi_\varepsilon^r=2+a_r-\varepsilon r(D_r A-2J)\). Modulo \(p\) one has \(\ell=1\) and \(D_r=2-a_r\). Newton's identities at \(r=1,2,3,4\), whose denominators are units, now identify the two coprime factors of \(\det(1-z\Phi_\varepsilon)\):
\[
 \begin{split}
 Q_{\rm bdry}(z)&=(1-z)^2+2\varepsilon(A-J) z(1-z),\\
 Q_E(z)&=1-a_1(1+\varepsilon A)z+\ell(1+2\varepsilon A)z^2 .
 \end{split}
\]
Indeed the elliptic roots scaled by \(1+\varepsilon A\) have power sum \(a_r(1+r\varepsilon A)\); the boundary roots have sum of first-order increments \(2(J-A)\), hence power sum \(2+2r\varepsilon(J-A)\). These give the true trace for all four degrees. In particular the logarithmic derivative of the determinant of Frobenius on the elliptic summand is \(2A\), including when \(a_1=0\bmod p\) or the two elliptic eigenvalues coincide modulo \(p\). For distinct elliptic eigenvalues each has the same relative first-order change \(A\). Thus the genuine \(j_\ell\), including its term from \(d_-/d_+\), is recovered from the determinant on a single canonical local summand.

Two independent copies with deformation variables \(\varepsilon,\eta\) also give the square by an exact tensor construction. On each elliptic block multiply its determinant by the unit \(1+4H\varepsilon\) (respectively \(1+4H\eta\)) and divide by \(\ell\). These are \(1+576j_\ell\varepsilon\) and \(1+576j_\ell\eta\); the coefficient of \(\varepsilon\eta\) in their product is \((576j_\ell)^2\). The correction is the Frobenius evaluation of the fixed Kummer element \(d_-/d_+\) with the same angular normalization: at \(\lambda\), a \(p\)-th root has Frobenius multiplier congruent to \((d_-/d_+)^{(\ell-1)/p}\), which is \(g^{(\ell-1)L(d_-/d_+)/p}\). Changing the representatives of the denominator ideals by sixth roots does not change this value.

This calculates the Mordell–Weil pairing factor in the quadratic tame criterion. The coefficient multiplying \(D_1j_\ell^2\) in the original marked theta element is a separate study-prime-dependent arithmetic invariant. The local elliptic block and its first variation give a formula for the pairing without asserting a nonzero value for that invariant. In particular the scalar elliptic variation gives no trace-free diagonal first-order change when the two eigenvalues are distinct.

## Simultaneous integral first variation at all admissible divisors

This calculation retains the full precision of a composite divisor. Let \(n\mid\ell-1\) be prime to \(6D_1\), put \(L=\log_g\bmod n\), and keep \(J,H,S_r\) with this meaning. Define \(A=(S_1+2J)/D_1\in\mathbf Z/n\). Then \(S_r=r(D_r A-2J)\bmod n\) for every \(r\). Indeed replace the use of \(\Psi_p\) and of \([p]Y_\pm=X_\pm\) in (2) by \(\Psi_n\) and \([n]Y_\pm=X_\pm\). Such base-field points exist uniquely, and applying the logarithm modulo \(n\) kills the \(n^2\)-power independently of \(r\). Comparing (2) for \(r\) and for \(1\) proves the assertion. Each admissible prime dividing \(n\) recovers the stated pairing (3) on reduction, in its specified angular normalization.

In particular the two first-order Frobenius factors hold together over \((\mathbf Z/n)[\varepsilon]/(\varepsilon^2)\), with the same \(A\). To justify this integral assertion, at each prime power \(p^w\mid n\) use the actual rank-one coefficient system with character \(u\mapsto1+\varepsilon L(u)\) in \((\mathbf Z/p^w)[\varepsilon]/(\varepsilon^2)\), from the finite étale Kummer cover. This does not require sending a primitive cyclotomic scalar to \(1+\varepsilon\) in mixed residue characteristic. The rank-four freeness follows by the same residual inertia and perfectness argument, and the two factors are coprime since \(D_1\) is a unit. Newton's first four identities hold since \(n\) is prime to \(6\). The Chinese remainder theorem then identifies the factors over the stated ring. Equivalently, the full universal Euler-product polynomial in the next section specializes through \([u]\mapsto1+\varepsilon L(u)\) in the group ring itself.

## The complete determinant at every character

There are exact identities over the integral group ring \(\mathbf Z[B]\), \(B=\mathbf F_\ell^\times\). Write \(Q_i\) for the \(T^i\)-coefficient obtained by simultaneously taking the finite Euler products for \(\chi_1(P(U))\vartheta(U)\) for all multiplicative characters \(\vartheta\). Equivalently expand the Euler product on \(\mathbf G_m\) with the group element of the norm of each closed point in place of \(\vartheta\) at that norm. The polynomial at every character has degree four by the cohomology calculation, including at the trivial character with its two boundary factors. Write \(\iota[u]=[u^{-1}]\), \(P_0=y_-^2/y_+^2\), and \(\mathfrak n=\sum_{u\in B}[u]\). Then
\[
 Q_1=\sum_{u\in B}\chi_1(P(u))[u],\quad
 Q_4=\ell^2[P_0]-\ell\mathfrak n,\quad
 Q_3=\ell[P_0]\iota Q_1+a_1\mathfrak n,\quad
 Q_2=[P_0]\iota Q_2 .
\]

For the highest coefficient use \(P_m=P/y_+^2\), a monic quartic. Expanding the Euler product by monic degree-four polynomials \(L\) gives weight \(\chi_1(\operatorname{Res}(P_m,L))\vartheta(L(0))\). The resultant sign and the sign of the norm of a root are both positive at this even degree; the leading scalar of \(P\) is a square. Extend every character by zero at zero, including the trivial character, to exclude the zero coordinate. Write \(L=P_m+f\), \(\deg f<4\). In the finite étale algebra \(D=\mathbf F_\ell[U]/(P_m)\) the sum becomes \(\sum_f\chi_1(N_D f)\vartheta(P_0+f(0))\), where evaluation at zero uses this unique low-degree representative. On every nonzero fiber \(f(0)=t\) the sum of \(\chi_1(N_D f)\) has the same value \(M\), since multiplying by a nonzero scalar multiplies the norm by a fourth power. The sum over \(D\) is zero, by surjectivity of the component finite-field norms, so the fiber at zero contributes \(-(\ell-1)M\). The quartic coefficient at the trivial character is \(-M=\ell\). For nontrivial \(\vartheta\) it is consequently \(\ell^2\vartheta(P_0)\). Fourier inversion yields the asserted \(Q_4\). For nontrivial \(\vartheta\) the four reciprocal roots of the cohomological polynomial have absolute value \(\sqrt\ell\), giving its third and second coefficient identities from the fourth. For the trivial character use \((1-T)^2(1-a_1T+\ell T^2)\), whose first and third coefficients are \(-a_1-2\) and \(-a_1-2\ell\), respectively. This verifies both regular-representation corrections exactly. In particular on a cyclic quotient of order \(p^w\) with \(p^w\parallel\ell-1\), reduction modulo \(p\) makes the full regular-representation correction vanish through degree \(p^w-2\) in the augmentation parameter. The total determinant at every such order is given by a single fixed Kummer monomial, while (1) reads the local elliptic factor of that determinant.

## A bounded integral column for the marked height square

Write \(d_*=d_-/d_+\) and \(y_*=y_-/y_+\), reduced in \(B\). The following integral column involves only the fixed quartic and the two fixed marked ratios:
\[
    L_\ell=(1-\iota)\bigl([d_*^2]Q_1+2[y_*]+8[d_*]\bigr),
        \qquad K_\ell=L_\ell\,\iota L_\ell .
\]
Its augmentation is identically zero and all of its individual integer coefficients have absolute value at most \(12\). Under \(g\mapsto 1+t\) the coefficient of \(t\), reduced modulo \(p\), equals \(576D_1j_\ell\). In fact \(\operatorname{aug}(Q_1)=-a_1-2\), and \(D_1-\operatorname{aug}(Q_1)=\ell+3=4\bmod p\). The shift of \(Q_1\) contributes \(2H\operatorname{aug}(Q_1)\) before antisymmetrization. This and its two small correction atoms give exactly (1). Thus the quadratic coefficient of \(K_\ell\) is \(-(576D_1j_\ell)^2\bmod p\), for every admissible \(p\mid\ell-1\) using the same integral column.

Uniformly for every \(v\in B\), as split \(\ell\) tends to infinity, its complete correlation satisfies
\[
               K_\ell(v)=2\ell\,\mathbf 1_{v=1}+O(\sqrt\ell).
\]
Here only one multiplier has a main term. To verify this precise distinction, let \(B_0\) be the four geometric branch points of the quartic cover. A homothety \(U\mapsto cU\) preserving \(B_0\) lifts over the algebraic closure to an automorphism of \(E\) commuting with negation, hence to \(P\mapsto[\xi]P+T_2\) with \(\xi\in\mu_6\) and \(T_2\in E[2]\). It fixes the fibers \(\{\pm X_-\}\) and \(\{\pm X_+\}\). Since \(X_-\) is nontorsion this forces \(\xi=\pm1,T_2=0\), and then \(c=1\) on the quotient. An inversion \(U\mapsto c/U\) preserving \(B_0\) would instead imply \([\xi](X_2-X_1)+T_2=\pm(X_2+X_1)\). The independent \(K\)-directions of \(P_1,P_2\) rule this out. Indeed \(\mathbf Q\)-independence gives \(K\)-independence: split a putative \(K\)-relation into its fixed and anti-fixed parts under complex conjugation. These assertions persist for all sufficiently large reductions. For a homothety or inversion permuting the four nonzero finite roots, \(c\) must be one of their finitely many ratios or products in a fixed splitting field; any failed branch identity in characteristic zero fails modulo all but finitely many rational primes. No generic-position assumption on the rank-two marking has entered.

Expand the correlation of the two bulk character functions in \(L_\ell\). Both self-correlations at \(v=1\) are \(\ell+O(1)\). For every other self-correlation and every cross-correlation the two quadratic branch sets differ by the preceding result, also after the shifts by \(d_*^2\). The product is thus a nontrivial quadratic character evaluated on a rational function with an absolute bound on the number of zeros and poles of odd order. The Weil bound gives \(O(\sqrt\ell)\). Any atom against a bulk function or another atom costs \(O(1)\). This proves the displayed uniform estimate.

For example, let \(p\parallel\ell-1\), let \(m=(\ell-1)/p\), and push \(L_\ell\) down to the group of order \(p\), after summing the entire kernel of size \(m\). Its true integer coordinates \(l_j,\ 0\le j<p\), satisfy
\[
               \sum_j l_j^2=2\ell+O(m\sqrt\ell),\qquad |l_j|\le 12m .
\]
The first identity sums the complete correlation on that kernel. If \(p>\ell^{1/2+\epsilon}\), these formulas give a nonzero vector modulo \(p\) for all large \(\ell\). There is also a quantitative modular rank bound. In \(\mathbf F_p[C_p]\) let \(s\) be the rank of convolution by this vector. Then \((g-1)^s\) kills it, since a nonzero polynomial in \(g-1\) of order \(p-s\) has precisely this annihilator. Consequently the sequence \(l_j\bmod p\) is the evaluation of a polynomial of degree at most \(s-1\) on \(\mathbf F_p\), by the finite-difference formula in the binomial basis. This polynomial is nonconstant: antisymmetry rules out a nonzero constant at odd \(p\). Each residue value therefore occurs at most \(s-1\) times. Since \(\sum l_j^2=O(\ell)\), at least half the integer coordinates have \(|l_j|\ll\sqrt{\ell/p}\). There are only \(O(1+\sqrt{\ell/p})\) such residue values. Hence \(s\gg p/\sqrt{\ell/p}\). The rank is for the marked Mordell–Weil reference column. The leading scalar of the original full theta element remains an independent arithmetic input.

## Finite-field verification

The [verification script](../scripts/check_lang_identity.py) evaluates the division-function ratio and the Lang derivative independently. Over split primes between 31 and 2500 the two orientations of 95 eligible pairs with study prime between 7 and 43 satisfy both logarithmic identities. The examples include both possibilities for the rational two-torsion in the Lang divisor.
