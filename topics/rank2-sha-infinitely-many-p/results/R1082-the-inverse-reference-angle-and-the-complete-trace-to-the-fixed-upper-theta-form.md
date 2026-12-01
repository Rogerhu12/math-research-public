# Inverse reference angle, the fixed upper theta form, and the unnormalized trace at the ring prime

**已证明。** 在 \(K=\mathbf Q(\sqrt{-7})\) 的原 \(137\) 属方案中，取反指标参考角使高权 theta 表示在整个群环上固定。原两份环类质量与高层旧球的真正紧群投影、Schwartz 标度和退化迹正好合成一次未归一的整迹。零角的额外旧项是显式的整范数项。写成固定四元空间上的迹后，在有界 Fourier 指标上其有限 Fourier 变换部分的一阶原角严格消失，留下完整的单个带权邻格和。尚须证明这个和在指定全局投影中非零。

## The two complete moving packets

Take the two actual input forms for \(I=\mathbf Q(i)\), \(K=\mathbf Q(\sqrt{-7})\), the original \(137\) marking, and an inert ring prime \(q=\ell\) split in \(I\), with \(m=p^a\parallel q+1\). We use the same full cycles, orientations, Coleman comparison and prime-to-\(p\) marks as for the regular-prime and fixed-reference constructions. Write \(\nu\) for the anticyclotomic quartic character on the 136 descending \(137\) flags and \(\gamma=\nu^2\). Write \(\eta_z=z^d,\ z^m=1\), for the ring-prime character, \(\Lambda\) for the fixed weight character, and \(f_\kappa\) for the normalized Gaussian form of weight \(\kappa\). Use the same unramified study prime on the whole family. The formula below is a local calculation at \(q\); at all other places the test prescribed by the original global mixed formula must be kept.

The algebraic full class sums are \(A_\gamma(Z),B_1(Z)\) at the ring prime, with \(B_{\max}\) the reference at maximal local order. Their integral elliptic or Coleman counterparts satisfy \(A_\gamma(1)=0\) in the elliptic source after torsion clearing, \(B_1(1)=a_q(E_1)B_{\max}\) in that source. The Coleman congruence for the algebraic forms uses the original precision-dependent differentials and fixed unit scalars, as in the linear mixed theorem. In the elliptic group ring modulo \((p^a,(Z-1)^2)\) one thus has the exact first-order product rule
\[
 [Z-1]\big(A_\gamma(Z)B_1(Z^{-1})\big)
 = a_q(E_1)B_{\max}\,[Z-1]A_\gamma(Z).                           \tag{1}
\]
Here and below at the elliptic stage the products stand for the products of the corresponding scalar logarithmic coordinates. The permitted regular \(q\) has \(a_q(E_1)\) a \(p\)-unit; the fixed logarithm is nonzero with its actual finite valuation. The inverse angle on the second raw class sum (and the original indexing on the first) is essential. A fixed factor \(Z^b\) from dual reindexing leaves (1) unchanged because the constant term in that comparison is zero. In applying (1) to weight \(\kappa\), include the original Coleman factors on both sides.

In Cai–Fan–Jiang's two-plane convention choose \(\chi_1=\nu\Lambda,\ \chi_2=\nu\eta_z\). The two toric characters are \(\chi_1\chi_2=\gamma\Lambda\eta_z\) and \(\chi_1\chi_2^c=\Lambda\eta_z^{-1}\). Thus the upper theta representation \(H=\mathrm{AI}_K(\chi_1)\) is fixed, while only the lower representation \(G=\mathrm{AI}_K(\chi_2)\) varies. The first ring packet retains the \(137\) conductor, the second has its original maximal test at \(137\); both are evaluated at the order of conductor \(q\) at \(q\), even at \(z=1\). The two toric integrals must each be multiplied by \(q+1\) relative to the fixed maximal local class mass to recover the bare ring sums. We use the **linear** identity, with the dual flag, the actual test vectors and the fixed Shimizu normalization, and suppress only the common non-\(q\) normalization in calculations at \(q\). [Cai–Fan–Jiang, §2.1 and Theorem 3.2](https://arxiv.org/pdf/2310.02801)

## The physical two-sided Schwartz function

Write \(A=\mathbf Z_q,\ O=A[s]\), where \(s^2\) is a nonsquare unit and bar on \(O\) sends \(s\) to \(-s\). Take the same index-\(q\) lattice \(\Lambda_0=A+qAs\) on both input copies of the unramified spherical preimage of Shimizu. Then the Weil Schwartz function on \(B_q\times\mathbf Q_q^\times\) is exactly
\[
   1_{\operatorname{End}_A(\Lambda_0)}(x+yj)\,1_{A^\times}(u),
   \qquad j(v)=\bar v ,
\]
since the determinant factors of the two equal shifts cancel in the similitude variable. Write \(x=x_0+x_1s,\ y=y_0+y_1s\). By applying the endomorphism to \(1,qs\), the support is
\[
 x_0,y_0\in A,\quad x_1,y_1\in q^{-1}A,\quad x_1+y_1\in qA.       \tag{2}
\]
The whole lattice in (2) is self-dual for the determinant form, being a conjugate matrix order. For every unit \(u\) its joint diagonal \(\mathrm{SL}_2(A)\)-action is spherical.

First project on the upper \(x\)-plane alone. For its nonsplit binary norm and unit \(u\), the \(\mathrm{SL}_2(A)\)-invariant Schwartz space is exactly the line \(1_O\): the integral upper unipotents force support in \(O\), and the Weyl element forces the Fourier transform to have the same support, hence the function is constant on \(O\). The standard self-dual measure gives \({\rm vol}(O)=1\) and the unramified normalization makes \(1_O\) invariant. At the adjacent **distance-two** vertex represented by \(g^{-1}\) with \(g=\mathrm{diag}(q,q^{-1})\), the invariant line is \(1_{qO}\). Averaging the \(x\)-variable of (2) on this line gives exactly
\[
 (P_{g^{-1}}^x\Phi)(x,y,u)=1_{qO}(x)\,1_{\Lambda_0}(y)\,1_{A^\times}(u).
\]
Indeed every \(x\in qO\) is allowed for \(y\in\Lambda_0\), and none otherwise. On transporting the high plane back by \(r_1(g)\) this is
\(-q^{-1}1_O(x)1_{\Lambda_0}(y)1_{A^\times}(u)\), by the binary Weil formula \(r_1(\mathrm{diag}(t,t^{-1}))\phi=\chi_K(t)|t|\phi(tx,u)\), with \(\chi_K(q)=-1\). At the unshifted central high vertex the average would instead give \(q^{-1}1_O(x)1_O(y)1_{A^\times}(u)\) and miss every nontrivial low angle.

Here the upper local \(\chi_1\) is trivial in unitary normalization: it is unramified and takes the rational uniformizer to 1. Its spherical principal series therefore has Satake pair \(1,-1\). Its sphere has only even valuation in the intrinsic binary Weil decomposition for unit \(u\). In particular all distance-one translates, of the opposite norm parity, are orthogonal to a vector coming from (2). This can be seen directly in the Kirillov model: the spherical Whittaker function has even support by the unramified formula, the index-two subgroup of norm determinants preserves each of the two supports, and a determinant of odd valuation switches them. The binary Weil model with \(u\in A^\times\) takes the even summand. Cf. the index-two decomposition in Cai–Fan–Jiang, proof of Lemma 2.5. The upper vectors in (2) are fixed by the second principal congruence subgroup: both their support and their Fourier support lie in \(q^{-1}O\), using translation invariance by \(qO\), and diagonal units \(1\bmod q^2\) preserve these tests. In the passage from \(\mathrm{SL}_2\) to \(\mathrm{GL}_2\) the principal unit determinants are squares, and the central character is unramified.

## The true radius-two frame including the zero angle

In the compact picture of the unramified upper principal series its second principal-congruence invariants are the permutation space of \(\mathbf P^1(A/q^2)\), dimension \(q(q+1)\). Denote the unit spherical vector by \(v_0\). For the \(q(q+1)\) distance-two vertices take its translates \(v_e\) via determinant-one matrices. The relevant spherical matrix coefficients at distances \(2,4\) are \(-1/q,1/q^2\), respectively. For instance twist unramifiedly to trivial central character, which does not change any determinant-one calculation. The neighbor sum is zero since the Hecke trace is zero; the radial recursion \(q\phi(n+1)=-\phi(n-1)\) gives these two values. For phases on the odd vertices use the same central-trivial tree action. For each fixed parent the sum of the \(q\) forward children is \(-v_0\), and the distance-one spans the \(q\)-dimensional odd first-level part (\(q+1\) vectors, their sum zero, with diagonal Gram 1 and off-diagonal \(-1/q\)). The even space fixed by the second congruence subgroup is spanned by \(v_0\) and the \(w_e=v_e+v_0/q\). Within one sibling set the \(w_e\) sum to zero and their Gram on the sum-zero space has eigenvalue \((q+1)/q\). Distinct sibling sets are mutually orthogonal. The resulting dimensions \(1+(q+1)(q-1)=q^2\) and \(q\) account for the full compact picture. All vertices at even distance use the same unramified phases as the determinant-one representatives.

It follows that \(\sum_eP_e\), the sum of the orthogonal projections to the high lines \(v_e\), acts by \((q+1)/q\) on the entire even space, **also on \(v_0\)**: on that line use \(\langle v_e,v_0\rangle=-1/q\) and the sibling sums. The equality holds in characteristic zero; to use it integrally one must keep its numerator and the entire orbit. Pair the jointly invariant two-plane tensor with the spherical input \(f_\kappa\) through the trilinear functional. All \(q(q+1)\) terms then have equal value by simultaneous compact translation. Recovering the true value from a single projected term costs precisely the scalar
\[
      \frac q{q+1}\cdot q(q+1)=q^2 .                               \tag{3}
\]
This remains valid at \(z=1\); one never divides the sibling augmentation Gram before summing its full orbit.

## Complete normalization of the low line

The binary vector \(1_{\Lambda_0}\), measured against the standard upper \(1_O\) by the common torus-similitude Whittaker normalization, has value \(1/(q+1)\) at 1. Among the full unit torus pairs of equal norm, the second unit is uniform in \(O^\times\); its residue must generate the line \(k\cdot1\) in \(O/qO\). Its character on that line is 1. This uses the entire common unit norm and not just a fiber with a preassigned norm. At a nontrivial \(z\) its values on every positive valuation vanish: they vanish at odd valuation by the binary parity, and at even valuation \(2j\ge2\) all units on that norm shell are allowed, so the nontrivial character has average zero. Negative valuations vanish, by the integral upper unipotents. The diagonal unit translates are invariant, since the character on rational units is trivial. Hence multiplication by \(q+1\) gives the actual normalized conductor-\(q^2\) vector with Whittaker function \(1_{A^\times}\). This also follows from the subgroup fixing the \(0\)-to-\(2\) segment in the above charts; the lattice and its Fourier dual are fixed by the corresponding upper integral and lower \(q^2A\) unipotents. At \(z=1\), multiplication by \(q+1\) gives instead \(1\) on units and \((q+1)q^{-j}\) at valuation \(2j\ge2\), using the spherical value \(q^{-j}\) of the pair \(1,-1\).

In the full group ring there is a direct integral lift of these statements on the low plane. Put
\[
 W_Z(y)=\sum_{t\in\mathbf P(O/qO)} Z^{d(t)}1_{\Lambda_t}(y)
 =\begin{cases}
 Z^{d(y)},&y\in O^\times,\\
 hN_C,&y\in qO,\\
 0,&y\notin O ,
 \end{cases}
 \qquad h=(q+1)/m.
\]
Here the projective lines are the \(q+1\) lines over \(k=\mathbf F_q\), \(\Lambda_t\) is the full inverse image of \(t\), and a simultaneous reversal of \(d\) changes both the ideal and the torus convention. Equivalently the normalized low Whittaker family is its \(\ell\)-depleted vector plus
\((h/q)N_C\,\pi(\mathrm{diag}(q^{-2},1))W_0\), where \(W_0\) is the actual zero-angle spherical vector. This term restores exactly \((q+1)q^{-j}\) at every positive even valuation at \(z=1\). In the first-order ring \((R/p^aR)/(Z-1)^2\) the two coefficients of \(N_C\) are both zero; the full characteristic-zero formula must retain it.

Combining the scalar from the two-plane translate, (3), and the normalized low vector gives \(-q/(q+1)\) times the triple integral with high vector at distance two and low input \(W_Z\), at every character including the corrected zero angle. Apply the two bare ring-class masses \((q+1)^2\). Move the high vector to the central spherical vertex by diagonal \(g\), and use compact invariance of this fixed target. The segment stabilizer of the other two translated vectors has index \(q(q+1)\) in the hyperspecial compact subgroup; contained invariance is sufficient if a particular vector has more stabilizer. Relative to the fixed spherical pairing, its unnormalized trace is the sum over exactly these cosets. Therefore the two class masses multiply the original integral by the scalar producing
\[
  -\big\langle H_{\rm sph},\ \operatorname{Tr}_{q^2/1}^{\rm raw}
       \big((\pi_f(g)f_\kappa)\,(\pi_G(g)G_Z^{\rm corr})\big)
                  \big\rangle .                                   \tag{4}
\]
This equality describes the \(q\)-part in the common unramified Shimizu and Whittaker conventions; keep the original fixed local and global measure, Hodge and archimedean factors on both sides. All unramified central factors are trivial on the determinant-one transports. One can equivalently obtain (4) by evaluating at the \(m\) characters in characteristic zero, then using the explicit single integral \(W_Z\) before any reduction. The upper theta eigenform and its fixed tame test are independent of \(z\) and \(q\) for fixed \(\kappa\) and study-prime input. Formula (4) trades the earlier normalized old trilinear for an actual trace back to this fixed level, with no \(q+1\) denominator. It does not assert that a rational global Petersson eigenfunctional is a unit-normalized integral functional.

## The two terms in the raw trace

At \(q\), take the fixed space \(V=I\oplus K\) of the preceding fixed-lattice calculation, with the split norm on \(I\), the unramified norm on \(K\), and the sum \(Q\). The simultaneous determinant-one translate of the spherical Gaussian plane and the full low test is
\[
 \Psi_Z(v)=-q^{-2}1_{q^{-1}L}(v)\,W_Z(qy),\qquad v=(X,y),
 \quad L=O_I\oplus O .
\]
On \(z=1\) this retains all imprimitive layers. With the standard unramified additive character \(\psi\) and self-dual measure, let \({\cal W}\) be the Weyl element of the quaternary Weil representation, including its Weil index. The translate is fixed by \(K^0(q^2)\): its Fourier transform is supported in \(L\), its ordinary support is in \(q^{-1}L\), and diagonal rational units preserve it. Representatives of \(K/K^0(q^2)\) may be taken as \(n(b), b\bmod q^2\), and \(w n(qb'), b'\bmod q\). This gives the full unnormalized trace
\[
 q^2\,1_{Q(v)\in A}\Psi_Z(v)
     + q\,{\cal W}\big(1_{qQ(v)\in A}\Psi_Z(v)\big).              \tag{5}
\]
Here \(u=1\) in the classical product theta model; choosing any unit \(u\) in a compatible similitude realization changes only the unit in its additive characters. At every other place keep the physical markings and the original archimedean test; hence (5) calculates actual Fourier coefficients of (4) before the fixed global upper eigenfunctional is applied.

Consider the coefficient of \(Z-1\) modulo \(m\). The first term in (5) sums precisely the primitive norm-\(q^2 n\) vectors \(qv\in L\) on a Fourier shell \(Q(v)=n\), with the digit of \(qy\bmod q\) when that coordinate is nonzero. The \(q\)-integral vectors give no such coefficient. For each primitive vector the line of \(qv\bmod q\) is unique. Equivalently each comes once from the self-dual neighbor lattice \(L_D\) with \(v\in L_D\), as in the fixed-quaternary identity, now at the ring prime. The angular coefficient is constant on the nonzero multiples over \(k\) of its \(K\)-component. All the other original factors are evaluated on the same rational \(v\); transporting to \(qv\) requires transporting their tame and archimedean scalings as well.

The Fourier term in (5) is supported on \(v\in L\), since its integrand on \(q^{-1}L\) is constant on cosets modulo \(L\). Its first coefficient, up to the explicit scalar in (5) and an unramified additive phase convention, is given by the full finite sum
\[
 \sum_{\substack{s\in L/qL\\Q(s)=0,\ s_y\ne0}}
 d(s_y)\,\psi_q(B(s,v)),\qquad B(s,v)=Q(s+v)-Q(s)-Q(v).
\]
In split coordinates for \(I\), write \(v=(X_1,X_2,y)\), \(s=(u,-N z/u,z)\), \(u\in k^\times,z\in k'^\times\). Substitute \(z=ut\). Since \(d(ut)=d(t)\) and \(\sum_{t\in k'^\times}d(t)=0\bmod m\), complete summation on \(u\) gives precisely
\[
 q\sum_{\substack{t\in k'^\times\\
        X_2-X_1Nt+\operatorname{Tr}(t\bar y)=0}} d(t).            \tag{6}
\]
When \(X_1X_2\ne0\) and \(Q(v)=n\ne0\bmod q\), the locus is the complete circle \(t=A_0+s,\ N(s)=D_0\ne0\); it omits zero since \(X_2\ne0\). Its product is \(N A_0-D_0=-X_2/X_1\in k^\times\), as follows from the monic polynomial \(s^{q+1}-D_0\). Thus (6) is zero modulo \(m\). This argument uses all \(q+1\) roots. The same vanishing holds with any nonzero rational scaling of \(B\), including the opposite Fourier sign.

For example, at the original integral lattices away from \(q\), on \(1\le n\le b<q\), a nonzero integral Gaussian coordinate has \(0<N_I X\le n<q\) and thus \(X_1X_2\ne0\bmod q\). The zero Gaussian coordinate is excluded by the original Gaussian marking or by its positive harmonic degree. Fixed additional prime-to-\(q\) translates in the Schwartz functions permit bounded denominators; for a fixed finite list of such translates and a fixed \(b\), increase \(q\) beyond the resulting bound for the norms of their nonzero Gaussian coordinates. One obtains vanishing of the entire second term's first angular coefficient on these bounded shells. For a fixed weight, fixed level and a chosen finite coefficient functional on that level this applies to its entire finite list of indices, if one first expresses the required functional in those coordinates. If its coefficients have \(p\) denominators, the congruence must be taken to the precision appropriate to that functional or the full characteristic-zero expression must be retained. For clarity one can separate the three precision choices. First prescribe the desired elliptic precision and a weight with sufficient Coleman accuracy for that precision. Fix an algebraic period convention and an actual finite Fourier-coordinate expression for the fixed upper linear functional, with denominator bounded by \(p^b\); no unit primitivity of this functional is assumed. The regular-prime existence theorem is available at every prescribed depth. One may now choose \(v_p(q+1)=M\) exceeding the desired arithmetic precision by \(b\), without changing the already fixed weight. Use \(m=p^M\) and the complete \(C_m\)-packet in (2)–(6), not a truncated set of labels. A homogeneous first coefficient divisible by \(p^M\) in every one of the fixed coordinates contributes after the fixed functional only at precision \(p^{M-b}\). The coefficientwise Coleman comparison with the elliptic source is then used only at its previously prescribed precision; the original elliptic obstruction, when imposed at full conductor, also reduces to that precision. Keep any \(q\)-dependent algebraic normalization outside this argument unless its \(p\)-denominator is independently bounded or equal to a unit in the specified convention. Likewise a fixed study-prime stabilization has to be included in the list of actual tests and their norm bounds. There is no assertion that this finite coefficient index or \(p\)-denominator bound is uniform as the weight or precision varies.

Equations (4)–(6) leave one complete angular neighbor sum to evaluate for the original fixed upper eigenform. The local trace identity, and the pointwise vanishing of the Fourier contribution on bounded shells, do not establish that its prescribed global value is nonzero.