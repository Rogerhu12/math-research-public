# Two spherical translates, Fricke and the exact local period factors for the original CM triple

已证明。在原 \(K=\mathbf Q(\sqrt{-959})\) 的正则惰素，取同一三积的两个相距二的旧球向量和中央深零新向量。标记两个方向的整双线性映射、两个旧格之间的一次 \(\ell+1\) 费用、Fricke 的中心符号及归一化 Ichino、Waldspurger 局部因子均可明确计算。相应全纯乘积在指数 \(\ell^2+17\) 有一个固定模 \(p\) 单位；指定 CM 本征支的投影仍需全域论证。

Let \(q=\ell\), \(N=q+1\), with \(\ell\) inert in \(K\), split in \(I=\mathbf Q(i)\) and in \(\mathbf Q(\sqrt{-7})\), and \(q=-1\bmod p^a\). The study prime \(p\ge7\) is inert in \(I\), split in \(K\), and coprime to the fixed conductors. Let \(\kappa=p^2-1\), \(f=\theta_I(\psi^{\kappa-1})\), where \(\psi\) is the primary Gaussian character of the curve \(y^2=x^3-x\). Let \(g=\theta_K(\nu)\), with \(\nu\) an unramified quartic ideal class character whose square is the genus character \(\chi_{137}\circ N_K\). Let the high theta series be attached to the first \(K\)-character in the CM triple, with nontrivial angular character \(\eta\) at \(\ell\). We use the unitary normalizations. The unramified factor of this last character on the nonsplit local torus only affects central scalars, which we retain. Both theta representations from \(K\) have central value \(\chi_K(\ell)=-1\) on \(\ell\) in these data, while \(f\) has trivial central character.

The local representations of \(f,g\) are unramified principal series. Write their unitary Satake parameters as \((\alpha_i,\beta_i)\). For \(g\), the parameters are \(1,-1\) in either order, because the inert trace is zero and the determinant is \(-1\). The high representation is depth-zero cuspidal, with the finite \(\mathrm{GL}_2(\mathbf F_\ell)\)-type \(\tau_{\eta}\) of the nontrivial angular character (or its inverse, according to the pairing). The diagonal line in this type transported from the middle vertex gives its conductor-\(\ell^2\) newvector: the \(\ell^2\)-Iwahori subgroup, conjugated to the midpoint, has diagonal image modulo \(\ell\); its principal congruence intersection acts trivially on the type. The invariant line in the type has rank one, and its translate is nonzero. The three local tests below have the two spherical centers at distinct neighbors of the midpoint, and the newvector there. These are specified pure tensors. [Cai–Fan–Jiang, Theorems 1.1 and 1.4](https://arxiv.org/pdf/2310.02801) compare global and local periods for matching Schwartz lifts. The calculations below do not assert a choice of matching global Schwartz preimage.

## The integral map on two marked directions

Use \(H=\mathrm{GL}_2(\mathbf F_\ell)\), \(S=\mathbf P^1(\mathbf F_\ell)\) and the permutation lattice \(P=\mathcal O[S]\). The unramified coefficient extension contains the additive character as in [the integral local circle](R1082-the-complete-local-circle-and-oriented-gaussian-edges-at-a-regular-prime.md); enlarge it by the angular values where necessary. The diagonal action on \(S^2\) has two orbits. Stabilizers are the Borel on the diagonal and the split torus times center off the diagonal. The former has no fixed vector in \(\tau_\eta\). The latter fixes the primitive vector \(w=e_Dv_1=(q-1)^{-1}\sum_{b\ne0}v_b\) in the Whittaker basis. Hence
\[
 b:P\otimes P\longrightarrow\tau_\eta,\quad
 b(\delta_i,\delta_i)=0,\qquad b(\delta_{k\infty},\delta_{k0})=\tau_\eta(k)w       \tag{1}
\]
generates the full integral module of \(H\)-maps. Both the sum along each row and the sum along each column are zero, since either such sum is fixed by a Borel. In the integral first jet of the linked construction this map on a distinct pair is \((\delta_i-\delta_j)/(q-1)\), up to the chosen common orientation. It kills constants in either input.

The ordinary Weyl element interchanging the lines acts on the fixed line by \(-1\) in characteristic zero at every nontrivial angular character. To see this compute \(\operatorname{tr}(we_D)\), here writing \(w\) temporarily for the interchange. Representatives have the form \(\left(\begin{smallmatrix}0&u\\1&0\end{smallmatrix}\right)\), \(u\in\mathbf F_q^\times\). The half with square \(u\) have trace zero on \(\tau_\eta\). For nonsquare \(u\) an eigenvalue \(z\) has \(z^q=-z\), and its class modulo scalars has order two, so the two angular values are both one and the type trace is \(-2\). Division by \(q-1\) gives \(-1\). The determinant sign convention for the Weyl representative only reorders this sum.

At the actual end of the geodesic take \(W_{q^2}=\left(\begin{smallmatrix}0&1\\-q^2&0\end{smallmatrix}\right)\). Conjugation by \(\mathrm{diag}(q,1)\) gives \(q\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\). Its action on the new line is \(+1\), since its central scalar acts by \(-1\). It interchanges the two spherical endpoints in each old representation, with the square-central-character factor equal to one for each. In particular the two old products project with the same sign when the normalized determinant slashes and tame marks are transported together. Here the specified adelic representative equals this matrix at \(\ell\) and the identity at every other finite place; the positive determinant diagonal translates used below keep all other markings in that same frame. No assertion about an additional exchange of tame flags is made.

## Spherical lattices at the midpoint

In normalized induction put \(u_i=q^{-1/2}\alpha_i\), \(v_i=q^{1/2}\beta_i\), \(\Delta_i=v_i-u_i\). In the compact picture a neighbor translate of the spherical vector is the function \(u_i\mathbf1+\Delta_i\delta_e\) on \(S\). Indeed for right translation by \(\mathrm{diag}(q,1)\) the valuations of the bottom row are both positive precisely on one of the \(q+1\) residue flags. On the remaining flags the upper triangular Iwasawa representative has diagonal valuations \((1,0)\), on the exceptional one \((0,1)\). Conjugation transports that flag. Thus (1) on the actual pair of physical spherical translates takes the value \(\Delta_f\Delta_g\,b(\delta_e,\delta_j)\). The \(g\) coefficient is \(\pm(q+1)/\sqrt q\). The \(f\) coefficient is a \(p\)-unit: \(q\beta_f-\alpha_f\) reduces to minus the Satake trace, and this trace is a unit. Indeed if the reduction of a primary Gaussian generator \(\lambda\) of a prime over \(q\) has norm \(-1\) and trace zero in \(\mathbf F_{p^2}\), then \(\bar\lambda=-\lambda\) and \(\lambda^2=1\), a contradiction. The sum of its inverse conjugates is also nonzero and the power \(\kappa-1\) on the residue field is inversion. All unitary normalization factors are \(p\)-units. This accounts for exactly one \(q+1\) in the physical old-to-type map in these lattices.

## Normalized local integrals

Give the image of the maximal compact in \(\mathrm{PGL}_2\) volume one and the compact nonsplit torus modulo the center probability measure. All three vectors have Hilbert norm one for these integral calculations; the normalization of the coefficient in (1) is immaterial here. In either principal series the Hilbert norm on \(P\) is the probability norm, so \(\sqrt{N}\delta_e\) are orthonormal. Rescale the image of one distinct pair in (1) to Hilbert norm one. Then the Hilbert–Schmidt norm squared of \(b\) is
\[
 N^2\,\#\{(e,j):e\ne j\}=qN^3 .
\]
The matrix coefficient of the newvector is supported on center times maximal compact by compact induction of the depth-zero type. The local triple matrix coefficient integral is therefore the squared norm of the projection onto the \(H\)-invariants of the tensor. This invariant space, restricted to the two permutation modules and the finite type, has dimension one by (1). Consequently for distinct endpoints its value is
\[
 J=\frac{|\Delta_f\Delta_g|^2}{qN^3}
   =\frac{|\Delta_f|^2}{q^2N}.
\]
It vanishes for equal endpoints. Here the absolute squares are complex unitary ones, so \( |\Delta_f|^2=q+q^{-1}-\alpha_f/\beta_f-\beta_f/\alpha_f\) is algebraic.

For the new local type, the adjoint inertia invariants are the trace-free diagonal with Frobenius sign \(-1\), and the triple tensor has no inertia invariants, since \(\eta^2\ne1\). The local triple \(L\)-factor is one. At \(s=1\) the three adjoint factors are respectively
\[
 \frac{q}{(1-q^{-1})|\Delta_f|^2},\qquad
 \frac{1}{(1-q^{-1})(1+q^{-1})^2},\qquad
 \frac{1}{1+q^{-1}} .
\]
Thus the Ichino factor, with \(\zeta_\ell(2)^{-2}\prod_i L_\ell(1,\operatorname{Ad}\pi_i)\) multiplying \(J\), is exactly \(N^{-2}\).

For either original nontrivial \(K_\ell\)-character the one-neighbor spherical test in \(f\) has toric integral \(J_T=|\Delta_f|^2/N^2\). Indeed the torus acts regularly on the \(N\) directions, and the spherical matrix coefficients between distinct translates have a common value \(c_2\) with \(1-c_2=|\Delta_f|^2/N\), by the compact picture. Averaging with a nontrivial character gives \((1-c_2)/N\). The normalized toric factor multiplies \(J_T\) by \(\zeta_\ell(2)^{-1}L_\ell(1,\operatorname{Ad} f)L_\ell(1,\chi_K)\); the twisted base change has trivial local Euler factor. This gives \(q/N^2\) for each of the two original toric periods. The ratio of the two toric squared-period factors to the triple squared-period factor is \(q^2/N^2\). If each toric local probability sum is replaced by its full bare sum, the squared-product ratio acquires \(N^4\), giving \(q^2N^2\). All these computations retain the full \(q+1\) directions, including the kernel of the selected cyclic quotient. They determine the local cost only.

## An integral coefficient of the two holomorphic products

With the other marks held in common, take the normalized diagonal oldforms \(f(q^2z)q^\kappa\) and \(g(q^2z)q\). The plus combination of the two explicit spherical-arrow products is
\[
 H^+(z)=q f(z)g(q^2z)+q^\kappa f(q^2z)g(z).
\]
Both normalized new cusp forms have initial coefficient one. At index \(q^2+1\) the coefficient is \(q+q^\kappa\), divisible by \(p^a\). For \(q^2>17\) the coefficient at \(q^2+17\) is \(q\,a_{17}(f)+q^\kappa a_{17}(g)=q\,a_{17}(f)\). Indeed \(17\) is inert in \(K\) and splits in \(I\), with primary factors \(1\pm4i\). Hence \(a_{17}(f)\equiv 2/17\bmod p\). The resulting unit belongs to the complete explicitly displayed holomorphic form. A projection to the specified ramified CM system and a comparison of its global integral period with the original signed genus moment would be required to infer nonvanishing of that moment.