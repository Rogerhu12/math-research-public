# The first angular coefficient on the full Hermitian line–circle incidence module

**已证明。** 在固定 \(K=\mathbf Q(\sqrt{-7})\)、\(137\) 导子、\(p^a\parallel\ell+1\) 的原四元格上，同时搬运 \(\ell^2+1\) 个 Hermitian 旗得一条完整群环等式。模 \((p^a,(Z-1)^2)\) 的首项等于原始固定旗角系数的两倍。在物理局部函数格上，该首项脱离旧标量 incidence 的像。对每个非平凡 \(p\) 幂角，这个局部 incidence 矩阵有且仅有一个非单位初等因子，其理想恰由 \(\eta(\text{generator})-1\) 生成。结论给原有号乘积在作全局 Hecke 投影以前的整等式。

Use the input (1) of [the fixed quaternary lattice](R1082-the-complete-gaussian-product-on-a-fixed-quaternary-lattice-and-its-two-cartier-steps.md). Thus \(I=\mathbf Q(i)\), \(K=\mathbf Q(\sqrt{-7})\); the tame marking on the \(K\)-coordinate includes the quartic character at the 136 descending \(137\) flags. The ring prime \(q=\ell\) is split in \(I\) and inert in \(K\), \(m=p^a\parallel q+1\), \(p>137\) odd. Put \(k=\mathbf F_q,\ k'=\mathbf F_{q^2}\); bars at this place mean the automorphism of \(k'/k\). Use the original surjective \(d:k'^\times/k^\times\longrightarrow\mathbf Z/m\), including its chosen Artin sign. Set \(C=\langle Z\rangle\) of order \(m\), \(R=\mathcal O[C]\) for an unramified \(p\)-adic coefficient DVR containing the tame values, \(\epsilon(u)=Z^{d(u)/2}\), and \(N_C=\sum_{j=0}^{m-1}Z^j\).

## The physical flag and every translated flag

At this place the marked lattice is the sum of a split Gaussian plane and the anisotropic norm plane of \(K\). Identify its reduction with the Hermitian matrices
\[
 H=\begin{pmatrix}a& b\\\bar b&d_0\end{pmatrix},\qquad
 a,d_0\in k,\quad b\in k' .
\]
For example, for the two split components \(X_1,X_2\) and \(y\in k'\), take \(a=X_1,d_0=-X_2,b=y\), so that \(-\det H=X_1X_2+y\bar y\). Choose \(X_1\) to match the fixed Gaussian prime \(\varpi\mid\ell\) of (1). The original \(\ell\)-test is exactly \(1_{a=0,\ b\ne0}\epsilon(b)\). The dyadic primary condition on \(X/\varpi\), the unit/weight factor at \(p\), and both \(137\) factors stay on their actual arguments. The prime-to-\(\ell\) part of \(X/\varpi\) makes sense on all the translated finite Schwartz functions.

For \(e=e_t=(t,1)^t,\ t\in k'\), take \(f_t=(1,0)^t\); for \(e=e_\infty=(1,0)^t\), take \(f_\infty=(0,1)^t\). Use \(H(e,f)=\bar e^t H f\). Put
\[
 \Phi_{e,\epsilon}(H)
   =1_{H(e,e)=0,\ H(e,f_e)\ne0}\ \epsilon\bigl(H(e,f_e)\bigr).
\]
These are actual translates in the matrix action \(H\mapsto g^* H g\). The two displayed frames have determinant \(\pm1\) and preserve the norm. A finite frame can use \(-f_t\) throughout to make determinant 1; signs have trivial \(\epsilon\). Such a residual frame has a determinant-one integral lift over the unramified quadratic local field. In particular the translates are local changes of the same Schwartz function, without a translation at any other place. The formulas use this entire specified system of frames. If \(H\) is singular then all the \(\Phi_e\) vanish: an isotropic line for a rank-one Hermitian form is its radical.

For nonsingular \(H\) its isotropic lines constitute a circle of \(q+1\) points in \(\mathbf P^1(k')\). If \(a\ne0\), they are all in the finite chart and
\[
 H(e_t,f_t)=a\bar t+\bar b,\qquad
 (a\bar t+\bar b)(at+b)=-\det H .
\]
Consequently these entries run over a complete fiber of the norm \(k'^\times\to k^\times\). The norm-one subgroup maps onto \(C\) under \(\epsilon\), because its image in \(k'^\times/k^\times\) has index two and \(m\) is odd. Each value occurs \(h=(q+1)/m\) times. If \(a=0,\ b\ne0\), the finite chart on the circle consists of the \(q\) solutions of \(\bar t b+\bar b t+d_0=0\), with entry \(\bar b\) at every one; the remaining entry at infinity is \(b\). Since \(d(\bar b)=-d(b)\), this gives an exact identity in the whole group ring:
\[
 \sum_{e\in\mathbf P^1(k')}\Phi_{e,\epsilon}(H)=
 \begin{cases}
 0 & \det H=0,\\
 hN_C & \det H\ne0,\ a\ne0,\\
 q\,\epsilon(b)^{-1}+\epsilon(b) & a=0,\ b\ne0 .
 \end{cases}                                                     \tag{1}
\]
At a nontrivial character of any order dividing \(m\), (1) is \(q\Phi_{\infty,\epsilon^{-1}}+\Phi_{\infty,\epsilon}\) on every matrix. At the trivial character it is \((q+1)1_{\det H\ne0}\). These are evaluations of the single identity (1).

Write \(X=Z-1\). In \((R/p^aR)/(X^2)\) the faithful generator has expansion \(1+X\), and \(N_C\) has both coefficients zero since \(m\) divides \(m(m-1)/2\). Also \(q\equiv-1\bmod m\). We obtain
\[
 \sum_e \Phi_{e,\epsilon}(H)
   = X\,1_{a=0,b\ne0}d(b)
   =2\big(\Phi_{\infty,\epsilon}(H)-\Phi_{\infty,1}(H)\big).       \tag{2}
\]
Thus the single original angular digit has a complete signed flag realization even at the integral first-order precision \(p^a\). Keeping only two selected lines or dropping the constant or norm in (1) before taking the indicated quotient gives no such exact identity.

These identities hold term by term on the actual marked \(I\oplus K\) theta series: apply the other marked factors of (1) in the linked paper and theta summation. At primes other than \(\ell\) retain the original functions, including the actual \(137\)-character and the \(\varpi\)-unit in the Gaussian variable. Summing just the \(\ell\)-translated Schwartz functions in (2) gives twice the first-order part of the same product \( (d^{-1}f^{[p]})(z^\ell)\,G^{[p]}\), where \(z\) here denotes the formal Fourier variable. The finite linearity also permits applying the exact two Cartier steps and any further coefficientwise integral operator. Using (2) on the input alone does not compute its projection on a \(Z\)-dependent system whose eigenfunctional also varies.

## The two integral invariant-factor calculations

Fix the residue field of \(\mathcal O\), or extend it algebraically; all ranks below hold already over the residue field. At \(\epsilon=1\) the matrix \(A\) with columns \(\Phi_{e,1}\) is the incidence operator from functions on the \(q^2+1\) points to functions on the nonsingular Hermitian matrices. Each column is a function on circles, and scalar multiples of a matrix have the same incidence data. Every circle occurs. Its reduction has kernel the constant line. Here are details of the representation used to show this. The space of functions on the points splits as the constants plus the sum-zero subspace \(S\) because \(q^2+1\) is a unit. Under \(G=\mathrm{PGL}_2(k')\) the latter representation is absolutely irreducible. Its restriction to the translations \(U=(k',+)\) contains the trivial character once and every nontrivial additive character once, by using the finite chart and the infinity point. The diagonal group permutes all the nontrivial additive characters transitively. Thus any proper nonzero \(G\)-submodule is a line or a hyperplane. A \(G\)-stable line would be fixed by \(U\): a nontrivial additive character cannot be fixed by that diagonal group. All conjugates of \(U\) would then fix the line pointwise, so the line would be fixed by \(\mathrm{PSL}_2(k')\), which is transitive and fixes only the constants in the permutation module. This is impossible in \(S\). The same proof applies to hyperplanes by the perfect dot product on \(S\). The operator \(A\) is equivariant, has constant-column sum \(q+1=0\bmod p\), and does not kill \(S\): two distinct points have different circle incidence since there is an isotropic circle containing either chosen first point and omitting the second. For \(\infty,0\) take \(a=0,b\ne0,d_0\ne0\); all pairs follow by projective transport. It follows that \(\ker\bar A\) consists precisely of constants.

Even before specializing, the right-hand side of (2) divided by its formal \(X\) has a residue outside \(\mathrm{im}\,\bar A\). Indeed \(D(H)=1_{a=0,b\ne0}\overline{d(b)}\) is invariant under the translations \(e_t\mapsto e_{t+s}\) on matrices: they preserve \(a\), and when \(a=0\) they preserve \(b\). The averaging idempotent of \(U\) has \(p\)-unit denominator \(q^2\). If \(D\) were in this image it would have an invariant preimage, necessarily constant on the finite chart and possibly a different constant at \(\infty\). Its image would be constant on all circles through \(\infty\). The value \(\overline{d(b)}\) varies there, since \(b\) ranges over \(k'^\times\) while \(a=0,d_0=0\) still gives nonsingular matrices. This proves the assertion on the entire physical space.

Specialize at a character of exact order \(p^j\), \(1\le j\le a\), over the unramified coefficient ring with a primitive \(p^j\)-th root \(\zeta\) adjoined, and put \(\lambda=\zeta-1\). A different indexing of the chosen primitive root multiplies the first digit by a unit. The specialized matrix has precisely \(q^2\) unit elementary divisors and one more elementary divisor generating \((\lambda)\). Its reduction is \(\bar A\). Replace a source basis vector by the sum of all the basis vectors, completing it by a basis for the sum-zero module (the sum of coordinates on the constant vector is \(q^2+1\)). Its column is divisible by \(\lambda\) by (1); divided by \(\lambda\) its residue is a nonzero scalar multiple of \(D\). Indeed \(v_\lambda(q+1)\ge v_\lambda(p)>1\), and for \(a\ne0\) the norm term specializes to zero. The reduction of all these columns after division has independent columns by the preceding paragraph. An invertible minor gives the claimed invariant factors, retaining the complete integral domain and all matrix arguments. In particular no use of an inverse positive Gram matrix, with a denominator involving \(q+1\), is required.

This is a statement on the actual local functions and yields (1)–(2) on the original global theta input. It proves that the angular line survives integral local incidence. A complete global theta sum can still have cancellations and the required specified global eigenprojection can introduce additional vanishing.