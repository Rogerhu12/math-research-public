# A linear first ring-class moment from the mixed period on a single Gaussian representation

**已证明。** 对固定 \(K=\mathbf Q(\sqrt{-959})\) 的实际 \(p^a\) 次正则环类商，两个完整正旗代数周期的乘积，在群环的增广理想模平方中给出目标一阶矩。系数是已知非零参考点的完整迹，损失恰为其固定对数估价 \(s_p\)。所有环类和两个物理32标均保留。两个不同属的乘积还有同一固定高权 Gaussian 表示上的带符号 Shimizu 三线性读数。本文规定其 CM 尺度和全部质量。指定三线性读数的一阶非零仍待证明。

## The signed and single-orientation polynomials

Take the notation, ray and hypotheses of the [regular inert ring-prime theorem](R1082-a-regular-inert-ring-prime-with-prescribed-study-prime-frobenius.md). In particular \(p>137\) is sufficiently large, \(p\equiv7\bmod8\), \((137/p)=(-7/p)=1\), \(p\nmid h_K\). The ring prime \(\ell\) is inert in \(K\), split in \(\mathbf Q(i)\) and \(\mathbf Q(\sqrt{-7})\), \(p^a\parallel\ell+1\), and \(a_\ell(f)\in\mathbf Z_p^\times\), where \(f\) is the weight-two form of \(E_1:y^2=x^3-x\). Write \(m=p^a\), \(G=\mathrm{Pic}(\mathcal O_\ell)\) and \(d:G\twoheadrightarrow\mathbf Z/m\), with \(d(\mathfrak p)=1\) in arithmetic Frobenius indexing. Use every ideal class, including every element of \(\ker d\). Let \(\gamma=\chi_{137}\circ N_K\) and \(\epsilon_0=1\).

For \(\epsilon=\gamma,\epsilon_0\), put
\[
 Y_{\epsilon,j}=c\sum_{d(\mathfrak a)=j}\epsilon(\mathfrak a)
  \big(\phi(P_{\mathfrak a}^+)-\phi(P_{\mathfrak a}^-)\big),\qquad
 P_\epsilon(Z)=\sum_{j=0}^{m-1}\mathcal L(Y_{\epsilon,j})Z^j,\qquad
 \mathcal L=\log_{\omega_f}/p .
\]
Use the same fixed origin, differential and torsion-clearing factor \(c\) on both genera; \(p\nmid c\). If the points have already been cleared, the displayed \(c\) is that factor and is applied once. Use the original local trivialization of the genus twist. The coefficients are integral in the unramified completion. Put \(W_\gamma=P_\gamma'(1)\bmod m\). The original parent and the complete downward trace give
\[
 P_\gamma(1)=0,\qquad P_{\epsilon_0}(1)=a_\ell(f)\mathcal L(Y'_0),\qquad
 s_p=v_p(\mathcal L(Y'_0))<\infty .
\]
Here \(Y'_0\) is the actual signed maximal-order point on the fixed \(E_{959}\) line, in the same normalization as the ring theorem. No lower bound for the \(p\)-adic size of an arbitrary class is being used.

Take \(N\ge a\), \(\kappa=(p^2-1)p^{N-1}\), \(w=\kappa/2\), \(f_\kappa=\theta_{\mathbf Q(i)}(\psi^{\kappa-1})\). Let \(A\) be the valuation ring of the completed maximal unramified \(p\)-extension, enlarged for the specified algebraic labels if necessary, and use \(A[Z]/(Z^m-1)\). Let \(A^+_\epsilon(Z)\) be the **algebraic** period polynomial whose coefficient at \(j\) sums
\[
 \epsilon(\mathfrak a)\,N(\mathfrak a)^{-w}\Lambda_w(\mathfrak a)^{-1}\,
        f_\kappa(P_{\mathfrak a}^+,\omega_{\mathfrak a})
 \quad(d(\mathfrak a)=j)
\]
over the complete positive cyclic-32 flag at conductor \(\ell\). Use the actual transported differentials and the same ideal convention on both genera. The finite character is indexed so that evaluation at \(z\) contributes \(z^{d(\mathfrak a)}\). Let \(b_0=\omega/\widehat\omega\) be the common physical unit relative to the transported Igusa differential, and let \(b_2=\pm5d(\mathfrak l_2)\bmod m\) in the convention in which the negative flag is its translated Atkin–Lehner counterpart in the signed logarithm.

There is a coefficientwise congruence
\[
 c b_0^\kappa(1+Z^{b_2})A^+_\epsilon(Z)
       \equiv(p+Z^{-2})P_\epsilon(Z)\pmod {p^N}.                 \tag{1}
\]
For precision, apply the Igusa comparison to each marked ideal before summing: the transported Hodge-frame factor is \(b_0^\kappa\), and the actual algebraic multipliers \(N(\mathfrak a)^{-w}\Lambda_w(\mathfrak a)^{-1}\) are \(1\bmod p^N\). On these canonical CM lifts the stabilization of the Coleman primitive, for \(a_p(f)=0\), is \((p+F^2)\mathcal L\phi\). Frobenius permutes the plus labels by \([\mathfrak p]\); grouping by \(d\) gives \(Z^{-2}\), since both genera are trivial on \(\mathfrak p\). At weight two \(W_{32}\) acts as minus one up to cuspidal torsion; each genus is \(+1\) on \(\mathfrak l_2\). The signed logarithm is therefore \(c(1+Z^{b_2})\) times the single plus logarithm. This proves (1) before evaluating at a root of unity. No injection from the modular character table into a product of residue rings is assumed. The stabilization and primitive are those of Kriz–Li, Theorem 3.8 and §3.6. [Kriz–Li](https://doi.org/10.1017/fms.2019.9)

## The exact loss in the first moment

Map \(Z\) to \(1+X\) in \(A[X]/(X^2,mX)\); for (1) also reduce constants modulo \(p^N\). This is well-defined since \((1+X)^m=1+mX\). The coefficient of \(X\) is the derivative at 1 modulo \(m\). The elements \(p+Z^{-2}\) and \(1+Z^{b_2}\) are units here. The augmentation of \(A^+_\gamma\) vanishes modulo \(p^N\). Thus
\[
 [X]\!\left(A^+_\gamma(1+X)A^+_{\epsilon_0}(1+X)\right)
   =\left(\frac{p+1}{2c b_0^\kappa}\right)^2
       a_\ell(f)\,\mathcal L(Y'_0)\,W_\gamma
       \quad\text{in } A/p^a .                                 \tag{2}
\]
Changing the argument of the reference factor to \((1+X)^h\), for any integer \(h\), has no effect on (2), since the first factor has augmentation zero. In particular this includes reversal and the substitution \(Z\mapsto Z^2\). Reversing the argument of the **target** reverses the first moment. Multiplication of the product by any \(Z^b\) has no effect on (2). More generally a group-ring unit multiplies its first moment by the unit's augmentation whenever the original augmentation vanishes modulo \(p^a\). These identities apply even when both periods vanish at some characters of positive conductor. Formula (2) uses all characters through the full group ring. It divides by no \(\ell+1\) and by no primitive reference value. For \(a>s_p\) its value recovers \(W_\gamma\bmod p^{a-s_p}\). A nonzero left side is sufficient for the regular ring-prime criterion; the formula gives this test without asserting that it is nonzero.

## The actual mixed period and its normalization

At this point a linear mixed product is essential. The two paired products on the definite algebra alone determine squared ratios. There is an independent exact global realization of the mixed product on the original split algebra. Here are the characters and the normalization required to use that realization.

The \(2\)-primary part of \(\mathrm{Cl}(K)\) is cyclic by genus theory (\(D=-7\cdot137\)). Its unique subgroup of order two contains the nonprincipal ramified class \([\mathfrak7]\); a generator for this ideal would have norm 7, impossible from the norm form of discriminant \(-959\). The element \((7+\sqrt{-959})/2\) has norm \(7\cdot 2^2 3^2\) and trace 7, hence its ideal is \(\mathfrak7\,\mathfrak l_2^2\mathfrak l_3^2\) for the appropriate split primes above 2 and 3. This makes \([\mathfrak7]\) a square, so the cyclic 2-part has order divisible by four. The nontrivial genus character (its value on \(\mathfrak l_3\) is \(-1\)) is therefore \(\nu^2\) for a fixed everywhere finite-unramified class character of order four \(\nu\), inflated to \(G\).

Use the unitary versions of the algebraic torus characters, with the same finite Artin sign as in (1). Write \(C_z=\gamma\Lambda_w z^d\), \(C'_z=\Lambda_w z^d\); the convention for the algebraic norm and for \(\Lambda_w^{-1}\) in the modular-form sum is that of \(A_\epsilon^+\). Set \(\chi_1=C_z/\nu\), \(\chi_2=\nu\). Both are trivial on the rational ideles and neither equals its \(K/\mathbf Q\)-conjugate. Their products in the two slots of the seesaw are exactly
\[
   \chi_1\chi_2=C_z,\qquad \chi_1\chi_2^c=C'_z.
\]
Let \(\pi\) be the unitary representation of the original \(f_\kappa\), \(B=\operatorname{End}_{\mathbf Q}(K)=M_2(\mathbf Q)\), and let \(\Phi^+\) and \(\widetilde\Phi^+\) be the original marked newvector and its complex-conjugate dual, with the actual simultaneous translation to the conductor-\(\ell\) lattice at \(\ell\). Thus \(\pi\), the two vectors and their global scale are fixed while \(z\) varies. The toric Hom spaces on \(B\) have dimension one for both characters: these are the original split-algebra local tests in the [two-genus formula](R1082-two-full-hilbert-genera-on-the-same-definite-gaussian-test.md). At \(\ell\) all nontrivial ring characters have conductor one; the trivial character uses the same translated vector on the unramified toric Hom. This concerns the Hom, and permits a particular period to vanish.

Choose one global Shimizu preimage \(\sum_s\varphi_s\otimes\mathcal S_s\) of **precisely** \(\Phi^+\otimes\widetilde\Phi^+\) in the normalization of Cai–Fan–Jiang, or scale the preimage to that tensor before taking periods. A finite sum is allowed. The Shimizu map has this image by local Howe–Shimizu duality and global factorization. In local spherical normalizations the paired image of \(\mathbf1_{M_2(\mathbf Z_\ell)}\) and the unit Whittaker vector is one. Translating both output factors carries this Schwartz datum to \(\mathbf1_{\operatorname{End}(\mathbf Z_\ell+\ell\mathcal O_{K,\ell})}\), with unit similitude variable. The two-output simultaneous conjugation has similitude one, so the translation introduces no determinant scaling of the Schwartz function. For the local normalization and its factorization see Yuan–Zhang–Zhang §2.1, (2.1.1)–(2.1.2). Their displayed normalized global theta map includes \(\zeta(2)/(2L(1,\pi,\operatorname{Ad}))\); this global normalization must be retained when using its tensor product of local maps. The preimage used in (3) is instead calibrated in the precise Cai–Fan–Jiang normalization before the identity is applied. No such global scalar is asserted to be a \(p\)-unit. [Yuan–Zhang–Zhang](https://web.math.princeton.edu/~shouwu/publications/triple2023.pdf)

Li Cai, Yangyu Fan and Yong Jiang, Theorem 3.2, give the exact equality
\[
  \mathcal I_z:=\sum_s
 P^{I}_{\pi\boxtimes\pi_{\chi_1,\chi_2}}
       \big(\varphi_s\otimes\theta_{\chi_1,\chi_2}(\mathcal S_s)\big)
   =
 P^W_{\pi,C_z}(\Phi^+)\,
 P^W_{\pi^\vee,(C'_z)^{-1}}(\widetilde\Phi^+).
                                                                  \tag{3}
\]
Their similitude map is \((t_1,t_2)\mapsto(t_1/t_2,t_1/\bar t_2)\); the Haar measures and their normalization on both sides are those in their identity. In particular (3) is an equality of linear functionals, before taking any absolute square. [Cai–Fan–Jiang, §3, Theorem 3.2, pp. 12–13](https://arxiv.org/pdf/2310.02801)

To turn its right side into the algebraic \(A^+_\gamma(z)A^+_{\epsilon_0}(z)\) in (2), perform both conversions explicitly. First convert each probability toric sum to the full class sum. Each component of the ideal packet has mass \(V/h_\ell\), where \(V\) is the volume of the full torus in the chosen Haar convention, including the continuous angular functional, with the fixed unit stabilization treated identically on both sides, and \(h_\ell=\#G=h_K(\ell+1)\). Equivalently divide by the mass of one full ideal class in each integral. Secondly use the same algebraic differential frame and the actual dual weight frame; the conversion from the archimedean modular realization to the algebraic CM evaluation is made at the base point and transported by every ideal isogeny. For the dual take complex conjugation, which sends the plus flag at \(\mathfrak a\) to the minus flag at \(\bar{\mathfrak a}\). After relabelling ideals the anticyclotomic character is the original character. Translating back by \(W_{32}\) gives the fixed newform scalar, the fixed differential scaling of the quotient of degree 32, and the character at \(\mathfrak l_2^{\pm5}\). The only variable part in this last scalar is \(z^{\pm5d(\mathfrak l_2)}\). At \(\ell\) conjugation preserves the actual order lattice. Conjugating the two flag conventions simultaneously can instead reverse the reference argument; (2) allows this if consistently recorded.

In other words divide (3) by the two single-class masses, the two archimedean comparison scalars, and the fixed part of the \(W_{32}\) dual scalar, all in these chosen frames, and remove the stated group element \(Z^{\pm5d(\mathfrak l_2)}\). This defines the **normalized mixed value** as the original algebraic product for every \(z^m=1\), including \(z=1\). The archimedean scalars can equivalently be specified by evaluating the chosen holomorphic and antiholomorphic weight lines in the prescribed base CM frames, independent of \(z\). The group element can be left in the normalized polynomial when taking (2). The full character table is invertible in characteristic zero, so these normalized values select the product polynomial uniquely modulo \(Z^m-1\). Its integrality and its first moment follow coefficientwise from the original marked CM sums. The factor of \(h_\ell^2\) in converting the two normalized averages is retained. This argument assigns no \(p\)-valuation to a raw unnormalized complex period or to an arbitrary choice of a Jacquet–Langlands generator. In particular it makes no assertion that the projected classical product of two chosen oldvectors has supplied a nonzero coefficient of \(X\).


## A concrete component of the Schwartz vector at the moving prime

One piece of the linear functional (3) can be checked directly without choosing local phases separately at the primitive characters. Put \(k=\mathbf F_\ell,\ k_2=\mathbf F_{\ell^2}\), identify \(K_\ell\) with the unramified quadratic field and write its conjugation as \(j\). At the base maximal lattice \(O=\mathcal O_{K,\ell}\), each neighbor is \(\Lambda_s=\{v\in O:\bar v_{\rm red}\in s\}\) for a line \(s\subset O/\ell O=k_2\); here \(\bar v_{\rm red}\) means reduction, not field conjugation. The torus \(k_2^\times/k^\times\) acts simply transitively on the \(\ell+1\) lines. Choose the Artin convention in which the quotient map on that torus, transported by \(v\mapsto v/v^\ell\), is \(d_\ell:k_2^1\to\mathbf Z/m\). Inverse local reciprocity reverses the displayed exponents throughout.

Take the two **unnormalized** torus sums on the translate of the spherical Schwartz datum in (3). Write \(t,s\) for the first and second ideal labels. Left and right translation sends \(\operatorname{End}(\Lambda)\) to \(\operatorname{Hom}(\Lambda_s,\Lambda_t)\) inside \(\operatorname{End}_{\mathbf Q_\ell}(K_\ell)\). The two local characters on units have product \(Z^{d(t)-d(s)}\). The other local parts are unramified on units, and the similitude changes by a unit, preserving its unit indicator. Hence on matrices with \(\ell\)-unit determinant this part of the resulting original Schwartz vector is exactly
\[
 \sum_{s,t} Z^{d(t)-d(s)}{\bf1}_{x\Lambda_s=\Lambda_t}.
 \tag{4}
\]
Equality of lattices follows from containment and equal covolume. If \(x\in\mathrm{GL}_2(\mathbf Z_\ell)\), the sum runs through the permutation \(t=xs\). Its constant is \(\ell+1\) and its first moment is zero modulo \(m\). If \(x\) is nonintegral, the only possible support is that \(y=\ell x\) be integral and primitive with \(v_\ell(\det y)=2\). In Smith bases its elementary divisors are \(1,\ell^2\). Directly in those bases the unique pair is \(s=\ker \bar y,\ t=\mathrm{im}\,\bar y\); larger denominators contribute nothing. Indeed a neighbor of \(O\) contains \(\ell O\), and \(x\Lambda_s\subset O\) implies \(\ell xO\subset O\).

On this latter shell write \(\bar y(v)=A v+Bv^\ell\) with \(A,B\in k_2\). Rank one gives \(N A=N B\ne0\); a representative \(v_s\) of its kernel therefore satisfies \(v_s/v_s^\ell=-B/A\). For every nonzero image vector \(v_t\), one has \(v_t/v_t^\ell=A/B^\ell\). Their quotient is \(-A/A^\ell\). Since \(m\) is odd, \(d_\ell(-1)=0\). Thus the unique coefficient in (4) has first moment \(d_\ell(A/A^\ell)\), with the sign fixed by the Artin convention. This is the logarithm of the **commuting** coefficient of the actual rank-one matrix. If normalized toric averages are used, (4) has the divisor \((\ell+1)^2\); the integral expression uses both full sums. Neither the other determinant strata, the Weil action in (3), nor the measure or any fixed tame markings are removed by (4). The local identity exhibits what must survive the global projection for (2) to be a nonvanishing result.
