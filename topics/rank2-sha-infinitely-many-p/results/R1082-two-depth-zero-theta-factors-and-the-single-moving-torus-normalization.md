# Two depth-zero theta factors on the same midpoint and the single-moving-torus normalization

已证明。固定原高斯 \(f_\kappa\)，两 \(K\)-theta 因子在同一正则素取不同深零角时，真实的两分裂环面新矢在球向量的整置换格上给出两个标记方向，所有其他方向及质量可同时计算。两角相同、参考环面固定为最大阶时，一个原裸和的相对平方费用为 \(\ell^2\)，是 \(p\)-单位。不同角情形有一个共振型缺失，阻止把已知的单一深零型三阶读数直接当作该三积的局部商。

Take \(q=\ell\), \(N=q+1\), \(H=\mathrm{PGL}_2(\mathbf F_q)\), \(S=\mathbf P^1(\mathbf F_q)\), with \(p\ge7\), \(p\mid N\). Keep the fixed curves, quadratic fields, tame characters, and the Gaussian form \(f=f_\kappa\) from [the two spherical arrows](R1082-both-spherical-arrows-and-the-exact-local-period-factors-for-the-original-cm-triple.md). For this local calculation factors in an unramified character on the center are kept separately from the compact type. Write \(d:T_K\to C\) for the genuine cyclic ring-class quotient of the nonsplit torus \(T_K\); fix a nontrivial \(p\)-power character \(\eta\) of \(C\). For any \(a\) prime to \(p\) let \(\tau_a\) be the finite cuspidal type of \(\eta^a d\). Use the additive Whittaker frames \(v_b^a\), \(b\in\mathbf F_q^\times\), and the simultaneous first jet from [the integral local circle](R1082-the-complete-local-circle-and-oriented-gaussian-edges-at-a-regular-prime.md). In the complex unitary calculations give each \(v_b^a\) norm one. This can be done simultaneously on each type since the diagonal acts transitively on the mutually orthogonal lines. Its split-Cartan new line at the midpoint has the unit vector \(w_a=(q-1)^{-1/2}\sum_bv_b^a\). For statements about integral vectors use \((q-1)^{-1}\sum_bv_b^a\), an equivalent primitive scale at \(p\).

## Distinct angular exponents

Suppose \(a\not\equiv\pm b\bmod\operatorname{ord}\eta\). On the upper Borel the two Whittaker representations are isomorphic, via the identity \(J(v_x^b)=v_x^a\): the upper unipotent characters are distinct and the diagonal permutes their labeled vectors in the same way. Their intertwiner module is free of rank one integrally. The two \(H\)-representations are inequivalent in characteristic zero. Thus the unique integral \(H\)-map from the old compact-picture permutation module to the tensor of the two types, up to integral scalar, is
\[
 B:\mathcal O[S]\longrightarrow\operatorname{Hom}(\tau_b,\tau_a),\qquad
 B(\delta_{k\infty})=\tau_a(k)J\tau_b(k)^{-1}.
\]
The sum of its columns is zero since it intertwines the full group. Its column at any direction reduces to the same identity in the simultaneous first jet: the full matrices for the cuspidal types are independent of the angular exponent modulo \(X^2\). This assertion about integral frames uses an actual \(q\)-neighbor label before any averaging.

In the complex normalization let \(F(e)=\langle B(\delta_e)w_b,w_a\rangle\). Then \(F(\infty)=1\). The Weyl element acts by \(-1\) on both split-Cartan lines, giving \(F(0)=1\). The diagonal acts transitively on the remaining \(q-1\) flags; their sum together with the first two values is zero. Thus exactly
\[
 F(e)=\begin{cases}1,&e\in\{0,\infty\},\\
 -2/(q-1),&e\notin\{0,\infty\}.\end{cases}                    \tag{1}
\]
If \(u_0\in T_K\) moves \(0\) to \(\infty\), every nontrivial character \(\lambda\) of the actual torus gives
\[
 \sum_{u\in T_K}\lambda(u)F(u0)=\frac{N}{q-1}(1+\lambda(u_0)).
\]
Replacing the input \(\delta_0\) by the difference \(\delta_{u_00}-\delta_0\) gives \(N(\lambda(u_0)^{-1}-\lambda(u_0))/(q-1)\). Here \(u0\) denotes the action of \(u\) on the point \(0\). This is a full torus sum and includes every element in the kernel of \(d\). In the explicit \(K\)-embedding of the linked paper \(d(u_0)\) can be chosen primitive while keeping the study-prime prescription. The unnormalized sum retains its \(N\) factor.

Write \(\alpha,\beta=\alpha^{-1}\) for the unitary Satake parameters of \(f\) at \(q\), and \(\Delta=q^{1/2}\beta-q^{-1/2}\alpha\). The spherical translate to endpoint \(e\) is a constant plus \(\Delta\delta_e\). With the probability norm on \(S\), the Hilbert–Schmidt norm squared of \(B\) equals \(N^2(q-1)\): each column has squared norm \(q-1\) and the orthonormal input vectors are \(\sqrt N\,\delta_e\). The product of the two newvector matrix coefficients is supported on the midpoint maximal compact modulo the center. The unnormalized Ichino integral with that compact of volume one is therefore \(|\Delta|^2|F(e)|^2/(N^2(q-1))\). For \((a,b)=(3/2,-1/2)\) the triple Euler factor is one, since the two angular characters and their inverses are distinct. Each cuspidal factor has adjoint Euler factor \((1+q^{-1})^{-1}\). The full prefactor \(\zeta_q(2)^{-2}\prod L_q(1,\operatorname{Ad}\pi_i)\) is \((q-1)/|\Delta|^2\). The normalized Ichino factor at either horizontal endpoint is exactly \(1/N^2\). For other endpoints one multiplies by \(4/(q-1)^2\).

The two global toric factors in this choice move with exponents \(1,2\) (up to the common sign arising from contragredients). Both are ramified at \(q\). Their individual factors for the original one-neighbor \(f\) test are \(q/N^2\). Thus the old-to-new relative squared-period factor after the two full unnormalized sums still equals \(q^2 N^2\). The local interchange of the new endpoints has both raw \(W_{q^2}\) signs positive, since the two central values on \(q\) are \(-1\) and each midpoint Weyl sign is negative. These facts concern the displayed local tensors and their indicated common tame transport.

Here is the obstruction to replacing both types by a single depth-zero one on the same group. For three nontrivial angular exponents \(a,b,c\) put \(r=\#\{(\epsilon_1,\epsilon_2,\epsilon_3)\in\{\pm1\}^3:\epsilon_1a+\epsilon_2b+\epsilon_3c=0\bmod\operatorname{ord}\eta\}\). The finite character table gives
\[
 \dim\operatorname{Hom}_H(\tau_a\otimes\tau_b^\vee,\tau_c)=1-\frac r2.
\]
Indeed the identity contributes \((q-1)^3\), the nonidentity unipotents contribute \(-(q^2-1)\), and the split regular terms vanish. The elliptic contribution is \(-q(q-1)[r(q+1)-8]/2\). This follows by summing the eight angular characters on the nonsplit torus with the identity removed. The factor \(1/2\) also counts the order-two class with its doubled centralizer. Divide by \(|H|=q(q-1)(q+1)\). In particular \((a,b)=(3/2,-1/2)\) has no quotient \(\tau_1\) or \(\tau_2\). The torus-only sums in (1) remain valid in these cases.

## Reference at maximal order

Take the two inducing characters \(\nu\Lambda\eta^{1/2}\) and \(\nu\eta^{1/2}\), where \(\Lambda\) is the original unitary anticyclotomic high-weight character, unramified at \(q\) with \(\Lambda((q))=1\). Now the two actual full local representations are equal, including the unramified central extension of the compact type. One original product character is moving and the other is independent of \(\eta\) and unramified at \(q\). Put the \(f\) sphere at the midpoint, with the two identical normalized newvectors there.

On the maximal compact the spherical matrix coefficient of \(f\) is identically one. By Schur orthogonality for the finite irreducible type of dimension \(q-1\), the compact integral of the squared absolute value of its unit newvector coefficient is \(1/(q-1)\). Outside the compact modulo the center the newvector coefficient vanishes. The inertia-invariant part of \(\tau\otimes\tau^\vee\) in the local Langlands parameter has two diagonal lines exchanged by Frobenius. Frobenius there has eigenvalues \(1,-1\). Thus
\[
 L_q(1/2,\Pi)^{-1}
 =(1-\alpha^2/q)(1-\beta^2/q)=|\Delta|^2/q .
\]
The adjoint prefactor before dividing by this triple \(L\)-factor is still \((q-1)/|\Delta|^2\), so the normalized Ichino factor is \(1/q\).

The original maximal-order unramified toric test has normalized factor one. The moving original test has factor \(q/N^2\). Only its bare torus sum restores \(N^2\) on the squared-period side. The resulting local ratio is
\[
 \frac{(q/N^2)\cdot1}{1/q}\,N^2=q^2 .
\]
In particular the full local comparison costs a \(p\)-unit even with arbitrarily large \(v_p(q+1)\). This exact local comparison preserves the full circle and the maximal-order reference. It does not identify from local data the global Schwartz vectors or the signed full Heegner numerator. Those still require the matching global integral or an independent evaluation on the original fixed \(f\).