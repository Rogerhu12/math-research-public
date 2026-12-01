# The signed genus derivative before specialization has primitive differential at every residual place

**已证明。** 固定判别式 \(-959\) 的完整属迹可以从一张固定驯层模曲线到 \(X_0(32)\) 的同态读出。加满 \(q\) 标后，原 \(q+1\) 项的一次导数在每个指定的好 \(p\mid q+1\) 位、每个几何定向分量上都有一个尖点系数为单位。证明用实际互补理想、两条 \(32\) 方向及非分裂环面指标。回到固定最大 CM 父点所得恰为原来的 \(W_q\)；尖点单位保留在函数域上，是否在该 CM 点给出非 \(p\) 倍仍是额外问题。

Keep \(X=X_0(32)\) with origin infinity, \(D=\mathbf Q(\sqrt{-959})\), \(H=H_D\), \(A=\operatorname{Pic}\mathcal O_D\), and \(\gamma=\chi_{137}|_{G_D}\) of [the integral order criterion](R1082-one-integral-order-for-all-primes-of-the-original-elliptic-derivative.md). Write \(f\) for the normalized elliptic newform of \(X\) and \(w\) for its \(32\)-Fricke eigenvalue. Use the differential corresponding to \(f(z)\,2\pi i\,dz\); its ratio to the Néron form is a fixed nonzero rational number and we exclude its numerator and denominator. Exclude all other primes of the fixed levels below, including \(2\).

### One fixed map retaining every marked parent

For each \(a\ne1\) in \(A\) choose a split prime ideal \(\mathfrak a_a\) representing the prescribed lattice action, of rational prime norm \(\ell_a\). Choose the rational primes \(\ell_a\) all distinct and prime to \(2\cdot7\cdot137\) by Chebotarev in \(H/D\), or the prime ideal theorem for ideal classes. Use the unit ideal and \(\ell_1=1\) for \(a=1\). With the inverse ideal convention these choices mean that the quotient by \(\mathfrak a_a\)-torsion has label \(a\).

Take the compact modular curve \(C\) carrying an ordered pair of complementary cyclic \(32\)-subgroups and, for each \(\ell_a>1\), an ordered pair of complementary lines of order \(\ell_a\). One can take a full prime-to-study-prime fine cover of this curve to work with universal curves and cusps; the maps defined below already use only the cyclic lines. For a point of \(C\) let \(\phi_a^+\) quotient by the **first** \(\ell_a\)-line and retain the transported first \(32\)-subgroup, and \(\phi_a^-\) quotient by the second \(\ell_a\)-line and retain the transported second \(32\)-subgroup. For \(a=1\) omit the \(\ell_a\) quotient. These are maps \(C\to X\). Form their sum in the elliptic group
\[
                 F=2\sum_{a\in A}\gamma(a)(\phi_a^+-\phi_a^-).
                                                                  \tag{1}
\]
Let \(z_*\) be the fixed maximal-\(D\) curve \(\mathbf C/\mathcal O_D\), with the ordered \(32\) directions \((\mathfrak l^5,\bar{\mathfrak l}^5)\), and with the \(\ell_a\)-directions \((\mathfrak a_a,\bar{\mathfrak a}_a)\). These complementary cyclic markings, as subgroups, are defined over \(H\). For every large \(q\) inert in \(D,\mathbf Q(i)\), take the initial descending \(q\)-line \(L_0\) defined by the rational line in \(\mathcal O_D/q\mathcal O_D\). The quotient lattice \(q^{-1}(\mathbf Z+q\mathcal O_D)\) is stable under complex conjugation. At its image \(z_*/L_0\), the minus branch in (1) is literally complex conjugation of the plus branch in the rational modular curve \(X_0(32)\): it replaces each of the two marked ideals by its conjugate. The fixed rational origin stays fixed. Thus
\[
 F(z_*/L_0)=Y_q,\qquad
 F(z_*/L_k)=\sigma^kY_q,\quad L_k=g_0^kL_0,
                                                                  \tag{2}
\]
where \(g_0\) is the generator of the physical nonsplit Cartan \(T=(\mathcal O_D/q)^\times/\mathbf F_q^\times\) inducing the specified ring class \(\sigma\), in the consistent reciprocity convention. This torus acts freely and transitively on all \(q+1\) lines. In the second formula ring class inertia acts on the entire first value, including its conjugate summands, while fixing the original \(H\)-markings. Both maps use commuting prime-to-\(q\) isogenies. This is one allowed simultaneous choice of all the lifts in the integral order criterion.

At a complex cusp choose the ordered pair at every fixed modulus \(m\) to be \((\langle1/m\rangle,\langle z/m\rangle)\) on \(\mathbf C/(\mathbf Z+\mathbf Zz)\). Put \(L=32\prod_{a\ne1}\ell_a\). Pullback of the invariant differential by (1) is \(G(z)\,2\pi i\,dz\), with
\[
 G(z)=2\sum_a\gamma(a)\left[
       \ell_a f(\ell_a z)-\frac{w}{32\ell_a}f(z/(32\ell_a))\right].  \tag{3}
\]
For the plus quotient multiply the lattice map by \(\ell_a\); the transported first \(32\)-subgroup stays the standard one. For the minus quotient the lattice has parameter \(z/\ell_a\) and its retained subgroup is the opposite one. Switching that subgroup uses \(f|_2 S\) for \(S:z\mapsto-1/z\), and \(S=W_{32}\operatorname{diag}(1/32,1)\) gives \(f|_2S=(w/32)f(z/32)\). These transformations give exactly (3), including the differential scale. If \(\ell_*=\max_a\ell_a\), the unique smallest exponent, in the exponential parameter \(e^{2\pi i z}\) with rational exponents, is \(1/(32\ell_*)\). Its coefficient \(C_*=-2\gamma(a_*)w/(32\ell_*)\) is a unit at all the allowed primes. In particular (1) keeps its first nonzero term after the entire genus sum.

### The actual weighted correspondence and each physical residual place

Give the source additional full projective \(q\)-marking, identifying its lines with \(\mathbf P^1(\mathbf F_q)\). Denote the \(q\)-quotient with all the original tame markings transported by \(d_L\). Define \(w_T(L_k)=k\) using integer representatives \(0\le k\le q\), and the elliptic map
\[
                  \mathcal W_q=\sum_{L} w_T(L)\,F\circ d_L .
\]
By (2) its value at the physical full \(q\)-frame of \(z_*\) is precisely \(W_q\). The unweighted sum is zero integrally as an elliptic map. Indeed the \(\ell_a\) quotient and both \(32\) markings commute with \(d_L\), and on \(X\) each sum of the \(q+1\) pointed neighbors is \(T_q(x-\infty)=a_q(f)(x-\infty)=0\). Here \(T_q[\infty]=(q+1)[\infty]\) and \(a_q(f)=0\) by Gaussian CM.

Fix any \(p\mid q+1\) outside the fixed exclusions and any prime above \(p\) in the tame and \(q\)-marking coefficient field. In the cusp chart of (3) write \(L_\infty=\langle1/q\rangle\), and
\[
       L_t=\langle(z+s_t)/q\rangle,\qquad
           s_t=L t,\quad 0\le t<q .
\]
These give every other line once. The choice \(s_t\equiv0\bmod L\) ensures that in the quotient with parameter \((z+s_t)/q\) the two specified tame cyclic lines remain the first and second standard lines, separately at every fixed prime and at \(32\). For \(L_\infty\) the parameter is \(qz\) with the same property. Thus the cusp differential of the weighted map has scalar
\[
     w_T(L_\infty)\,qG(qz)+\frac1q\sum_{t\in\mathbf F_q}
                         w_T(L_t)\,G((z+L t)/q).
\]
Its coefficient of rational exponent \(1/(32\ell_*q)\) equals
\[
             \frac{C_*}{q}\sum_{t\in\mathbf F_q}w_T(L_t)
                                      \zeta_q^{(L/(32\ell_*))t}.     \tag{4}
\]
Scaling the projective coordinate at \(q\) changes the nonzero additive frequency in (4). On one geometric determinant component the available projective deck transformations include \(\operatorname{PSL}_2(\mathbf F_q)\) while leaving the fixed tame data unchanged, by the Chinese remainder theorem in \(\operatorname{SL}_2(\mathbf Z)\). This suffices for **all** frequencies at the chosen prime. In fact \(g_0\) has nonsquare determinant class: under \(\mathbf F_{q^2}^\times\to\operatorname{PGL}_2(\mathbf F_q)\) the determinant class is the norm modulo squares, and a generator of the projective torus maps nontrivially. Also
\[
                w_T(g_0 L)=w_T(L)+1\pmod p
\]
including wrap-around. For a nonsquare scaling \(h\) of the affine projective coordinate take \(g_0^{-1}h\in\operatorname{PSL}_2(\mathbf F_q)\). Its relabeled weights differ from those of \(h\) by only an additive constant modulo \(p\). This constant contributes zero at (4), equivalently by the full unweighted Hecke relation. Use inverse relabelings throughout if the deck action is written on the right. Hence vanishing at all the actual same-component translates of this cusp would give
\[
             \sum_{t\in\mathbf F_q}w_T(L_t)\bar\zeta_q^{u t}=0
                              \quad\text{for every }u\ne0
\]
over the residue field closure at the **specified** prime. Here \(\bar\zeta_q\) still has exact order \(q\), and \(q\) is invertible. Additive Fourier inversion forces all the \(w_T(L_t)\) to be equal mod \(p\). They are the \(q+1\) successive residues with just one entry omitted, so for these large odd primes they are not constant. This contradiction supplies a unit cusp coefficient on that component. On another determinant component one can use the same standard tame cyclic lines (scaling a generator preserves the line) and the possibly relabeled nonsplit torus; the norm determinant and transitivity arguments apply verbatim. The conclusion holds on each component.

The good fine modular curve at \(p\nmid qL\) and \(X\) are smooth and proper after the indicated prime-to-\(p\) level base change. A morphism dividing \(\mathcal W_q\) by \(p\), even after a finite extension, would give a divisible invariant differential on the integral model: pass to the induced homomorphism of Jacobians with good reduction and use extension of homomorphisms of abelian schemes, then pull back along the pointed source curve. Translations do not change the differential. Formula (4) and its actual cusp translates rule out that divisibility. The universal map has exact order \(p^j\) in the geometric group of maps modulo \(p^j\) and translations, for \(p^j\parallel q+1\), by torsion-freeness of the homomorphism group. An integral specialization can kill the class of an indivisible homomorphism in the group of points modulo \(p\). The outstanding arithmetic question concerns its value in (2) for the specified CM frame.
