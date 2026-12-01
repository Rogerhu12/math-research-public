# The three fixed finite theta tests for the class-number-one 137 genus

已证明。在判别式 \(-7\) 的单点系统，保留原来 \(32\) 水平和全部 \(136\) 个下降标。按等范数环面单位体积一、傅里叶首项一的归一，分裂 \(137\) 和分歧 \(7\) 处的 theta 向量相对对角紧群平均的线性倍数分别为 \(137\cdot138/136^2\) 与 \(4\)。在 \(2\) 处则是一条长度五的原旧箭，系数在每个研究素处为单位。

Use [the single maximal point and the full 137 genus](R1082-a-single-maximal-cm-point-and-all-136-flags-for-the-original-137-genus.md) and [the moving inert prime multiplier](R1082-linear-shimizu-multiplier-of-the-complete-regular-prime-orbit.md). Write \(K=\mathbf Q(\sqrt{-7})\), \(r=137\), \(\kappa=(p^2-1)p^b\) for \(b\ge0\), and \(w=\kappa/2\), which is even. Fix the unramified unitary algebraic-infinity-type character \(\Lambda((\alpha))=(\alpha/\bar\alpha)^w\) or consistently its inverse. This is well-defined since the field has class number one and its units are \(\pm1\). For an angular character \(\eta\) at the moving prime \(\ell\), the two theta labels are \(\xi_1=\nu\Lambda\eta^{1/2},\ \xi_2=\nu\eta^{1/2}\). Their product and conjugate product give the conductor-\(137\ell\) target \(\gamma\Lambda\eta\) and the unramified reference \(\Lambda\). For the three specified local maps we use the complementary Whittaker characters of conductor zero, new vectors with \(W(1)=1\), and Haar volume one on the units of the equal-norm torus. Fixed Tamagawa conversions are separate from these vector identities.

In \(B=\operatorname{End}_F(E)=E+E\,\iota\) write \(x(z)=A z+B'\bar z\). Put \(d(a)=\operatorname{diag}(a,1)\). The orbital normalization used in the moving-prime calculation gives, on the common diagonal,
\[
 {\cal W}_\phi(d(a),d(a))=
 |a|\int_{N t_1=N t_2}\xi_1(t_1)\xi_2(t_2)
       \phi(a/t_1,a/t_2,Nt_1/a)\,d^\times t.                    \tag{1}
\]
For the positive split binary factors the individual additive characters are opposite, as dictated by the sign on \(NB'\). In the formulas below all evaluations at diagonal scalar units preserve those choices. [Cai--Fan--Jiang, Lemmas 2.1, 2.3, Proposition 2.9 and Theorem 3.2](https://arxiv.org/pdf/2310.02801).

### The split prime 137

Here \(F=\mathbf Q_r\), \(E=F^2\) with involution interchanging the coordinates. In the decomposition \((A_+,A_-),(B'_+,B'_-)\) the matrix is \(\left(\begin{smallmatrix}A_+&B'_+\\B'_-&A_-\end{smallmatrix}\right)\). Moving just the first of the two maximal torus points to a descending neighbor is the lattice
\[
 L=\operatorname{Hom}(\mathfrak o_E,\mathfrak o+r\mathfrak o_E),
 \qquad \phi=1_L\,1_{r^{-1}\mathfrak o^\times}(u).
\]
Thus all four entries are integral and \(B'\equiv\bar A\bmod r\). The \(r-1\) translates by the split unit torus give precisely its descending orbit. The two horizontal lines are excluded. At \(a=r^{-1}\) in (1), each component valuation of \(t_i\) is at most \(-1\) while their sum is \(-2\). Hence \(t_i=r^{-1}v_i\) with both components of \(v_i\) units. Their norms agree. The congruence gives \(v_2\equiv\bar v_1\bmod r\), a single element in a norm-one fiber of size \(r-1\). The two ramified characters cancel there, unramified angular and infinity-type twists are trivial on units, and \(\xi_i((r))=1\) on the rational uniformizer. Consequently (1) is \(r/(r-1)\).

The two local principal series have the same principal-congruence-fixed compact type
\[
 \tau=\operatorname{Ind}_{B(\mathbf F_r)}^{\mathrm{GL}_2(\mathbf F_r)}
                  (\mu,\mu^{-1}),\qquad \dim\tau=r+1 .
\]
The two inducing characters differ since \(\mu\) has order four, so the finite induction is irreducible. A \(K_0(r^2)\) conductor-two vector translated to the midpoint by \(d(r)\) is fixed by the principal level-one kernel and by the split diagonal \(D\). In the compact model only the open \(D\)-orbit on the projective line contributes such a fixed vector; the two closed points have nontrivial characters. For the upper unipotent group \(U\), the two invariant coordinates have diagonal characters \(\mu,\mu^{-1}\) on \(\operatorname{diag}(b,1)\), whereas each nonzero additive character occurs once. Thus the \(D\)-fixed midpoint vector has no \(U\)-invariant part. Its \(r-1\) nonzero additive coordinates are conjugate under \(D\). Normalize the two midpoint vectors by evaluation at \(d(r^{-1})\) in the complementary Whittaker lines; these are the original \(W(1)=1\). In dual compact frames the contraction of their tensor is then \(r-1\). More explicitly one may choose each additive basis by translating the specified Whittaker line using \(\operatorname{diag}(b,1)\); the two vectors have coefficient one along every such line and the dual pairing is constant. The diagonal compact average is the identity endomorphism times the contraction divided by \(\dim\tau\). Its same double Whittaker evaluation is \((r-1)/(r+1)\).

The actual test is diagonally compact invariant (the orthogonal translate and the diagonal Weil action commute) and separately fixed by the two principal kernels. The latter follows directly from the cosets modulo \(r\) in the lattice and Fourier duals for the character scaled by \(u\) of valuation \(-1\). The invariant line in \(\tau\otimes\tau^\vee\) has dimension one. Comparing its two evaluations gives the linear multiple
\[
                  \frac{r(r+1)}{(r-1)^2}.
\]
Changing the seed of the descending orbit still multiplies its physical signed sum by its Legendre character. With the specified seed, restoring its \(r-1\) actual elements multiplies the displayed constant by \(r-1\). In particular the complete 137 factor has no cost at any research prime \(p>137\).

### The ramified prime 7

Use \(\varpi_E=\sqrt{-7}\). Its residue at the two primes over 137 has ratio \(-1\), and \(\mu(-1)=1\) since \(136/4\) is even. Its moving angle is one, since its local class modulo the moving conductor has order dividing two. Also \(\Lambda((\sqrt{-7}))=(-1)^w=1\). Both local characters \(\xi_i\) are therefore trivial. Each induced representation is the principal series \(1\boxplus\chi_{-7,7}\). Its principal-congruence-fixed compact type is the irreducible dimension-eight finite induction of \(1,\chi\), with \(\chi\) the nontrivial quadratic character on the residue units.

Take \(\phi=1_{\operatorname{End}(\mathfrak o_E)}1_{\mathfrak o^\times}(u)\), without moving either mark. The conditions are \(A+B'\in\mathfrak o_E,\ \varpi_E(A-B')\in\mathfrak o_E\); the characteristic-zero decomposition is valid with 2 invertible. Thus \(A,B'\in\varpi_E^{-1}\mathfrak o_E\), with the indicated correlation. At \(a=1\), norm valuation zero requires both \(t_i\) to be units of \(E\). All of them give integral \(A,B'\), so (1) is 1. The lattice is a union of products of translates of \(\mathfrak o_E\); their partial trace-duals are supported on the inverse different \(\varpi_E^{-1}\mathfrak o_E\). Both before and after a partial Fourier transform the relevant norm has valuation at least \(-1\). This proves the separate level-one principal-kernel invariance, using upper and lower unipotents and diagonal units congruent to 1. The ordinary endomorphism lattice gives diagonal maximal-compact invariance.

Normalize the compact-model newvector \(v\) in \(\operatorname{Ind}(1,\chi)\) by \(v(1)=1\). Its compact support condition is the closed coset \(K_0(7)\), with right character \(\chi(d)\) on this subgroup. Use \(w_0=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\) and a conductor-zero additive character \(\psi\). For its Jacquet integral
\[
 J(v)=\int_F v(w_0 n(x))\psi(-x)\,dx,\qquad \operatorname{vol}(\mathfrak o)=1,
\]
the primitive closed-coset condition on the bottom row requires \(|x|>1\). On that support the integrand before \(\psi(-x)\) is a unit constant times \(\chi(x)|x|^{-1}\). Primitivity of the quadratic residue character kills all shells except \(|x|=7\), whose integral is a unit constant times the quadratic Gauss sum divided by \(7\). Thus \(|J(v)|=7^{-1/2}\). For the translate by \(w_0\), the bottom row of \(w_0 n(x)w_0\) gives the condition \(x\in7\mathfrak o\). The integral there is a constant of absolute value one times \(1/7\). Therefore \(W(1)=1\) implies \(|W(w_0)|^2=1/7\).

The representatives of \(K/K_0(7)\) are \(1\) and \(n(a)w_0\) for \(a\bmod7\). On the second family the Whittaker character is trivial on integral \(a\). The complementary Whittaker realization for the other factor gives the complex conjugate value, including the phase of the Gauss sum. The right \(K_0(7)\)-characters cancel in the product. Thus the double Whittaker value of the diagonal compact average is
\[
                 \frac{1+7|W(w_0)|^2}{8}=\frac14 .
\]
Both upper-unipotent invariant coordinates contribute to the Whittaker evaluation. Comparing with the value \(1\) from the original endomorphism lattice gives the linear multiplier \(+4\).

### The oriented 32 flag

At 2 choose the two eigenlines in the order that makes the starting Eichler lattice
\[
 R_2=
 \begin{pmatrix}\mathfrak o&\mathfrak o\\2^5\mathfrak o&\mathfrak o\end{pmatrix}.
\]
Use \(1_{R_2}1_{\mathfrak o^\times}(u)\). Its binary positive and negative norm lattices are respectively \(\mathfrak o^2\) and \(\mathfrak o\times 2^5\mathfrak o\). Both inducing characters are unramified; write \(\xi_i=(\xi_{i+},\xi_{i-})\). The first theta factor is spherical and the second is the endpoint of a length-five segment. The scalar is fixed directly in the unramified Whittaker model. At \(a=2^k\), with \(k\ge5\), the two component valuations of \(t_1\) have sum \(k\) and the first runs from 0 to \(k\). For \(t_2\) its first component runs instead from 5 to \(k\). Each unit orbit has mass one. Thus (1) factors as the standard spherical Whittaker sum at \(2^k\) in the first representation, times
\[
 2^{-k/2}\sum_{j=5}^{k}\xi_{2+}(2)^j\xi_{2-}(2)^{k-j}
 =2^{-5/2}\xi_{2+}(2)^5\,
       W^0_{\xi_2}(d(2^{k-5}))
\]
in the second representation. For \(k<5\) the second sum is empty. The factorization is vectorial: on each binary split norm plane scaling the second lattice coordinate by \(2^5\) is the correspondingly translated unramified binary Schwartz vector with determinant similitude \(2^5\). Equivalently factor the split norm-orbit Kirillov integrals separately on \(F^\times\); they give these two Whittaker functions on every diagonal, which determine the vectors by the Kirillov model. Thus the second factor is \(2^{-5/2}\xi_{2+}(2)^5\,\pi_{\xi_2}(d(2^{-5}))v^0\) relative to the first spherical vector. Opposite flags interchange the two split coordinates. This is the oriented pair of distinct endpoints used by the conductor-five elliptic newvector; [Dimitrov--Nyssen, Th. 3 and §1.2](https://arxiv.org/pdf/1005.0724).

To fix the angular phase at 2 one may impose \(d_\ell(\mathfrak p_2)=0\), where \(\mathfrak p_2\) is the chosen prime above 2. Add the radical of \(\alpha_2/\bar\alpha_2\) for \(\mathfrak p_2=(\alpha_2)\) to the regular-prime construction. Its valuations at 2 and those of \(\beta/\bar\beta\) at \(p\) are independent over \(K\); the cyclotomic injection and the Frobenius-square argument give trivial symbol on the former and primitive symbol on the latter. Then \(\xi_{2+}(2)=\nu(\mathfrak p_2)\in\{\pm1\}\), since \((2/137)=1\). Without this optional prescription retain the actual \(\eta(\mathfrak p_2)^{1/2}\) factor. All scales in this paragraph are \(p\)-units. The formulas fix the finite theta vectors; the full signed global period still uses the original 136 flags and the complete moving circle.
