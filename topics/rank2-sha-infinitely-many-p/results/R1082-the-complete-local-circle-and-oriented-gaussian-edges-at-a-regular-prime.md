# The full finite circle in the physical Whittaker frame at a regular conductor prime

已证明。在原 \(\mathbf Q(\sqrt{-959})\) 正则惰素的任意预定 \(p^a\) 商上，深零局部型的完整一阶矩阵是标记星形纤维的常矩阵，两个高斯水平方向的差给出真正整的分裂环面读数。更深合同给完整有限群环表示。一个固定的交叉嵌入可使两方向之间的原环类对数为单位。后一有向读数使用一个增广为一的标记，本文同时计算换成两个增广零输入所付的二阶代价。

## Local coefficients

Let \(p\ge7\) be a research prime for \(I=\mathbf Q(i)\), \(K=\mathbf Q(\sqrt{-959})\), with \(p\) inert in \(I\), split in \(K\), and prime to \(2\cdot7\cdot137\). Fix \(m=p^a\), \(a\ge1\). Assume also \(p\nmid h_K\), as in the [original regular ring-class construction](R1082-a-regular-inert-ring-prime-with-prescribed-study-prime-frobenius.md). Let \(\ell\) be a rational prime inert in \(K\), split in \(I\) and in \(\mathbf Q(\sqrt{-7})\), with \(m\mid\ell+1\). Retain the actual quotient \(d:T_K=\mathbf F_{\ell^2}^{\times}/\mathbf F_\ell^\times\to C=\mathbf Z/m\) from the ring class construction, the two oriented Gaussian lines in the split torus \(D\), and all other conductor and infinity data. Write \(s\) for the distinguished generator in the group algebra, \(X=s-1\), \(N_C=\sum_{i=0}^{m-1}s^i\). The compact local type at a nontrivial angular character \(\eta:C\to\mu_m\) is the cuspidal type attached to \(\eta d\) on \(T_K\). Unramified twists are trivial on this compact group.

Use a finite unramified coefficient extension \(\mathcal O/\mathbf Z_p\) containing a nontrivial additive character \(\psi:\mathbf F_\ell\to\mu_\ell\). Set \(H=\mathrm{GL}_2(\mathbf F_\ell)\). Take \(n(t)=\left(\begin{smallmatrix}1&t\\0&1\end{smallmatrix}\right)\), \(d_b=\mathrm{diag}(b^{-1},1)\), and
\[
 e_1=\ell^{-1}\sum_t\psi(-t)n(t).
\]
The characteristic-zero character of the finite cuspidal type takes the four values \(\ell-1,-1,0,-\eta d(u)-(\eta d(u))^{-1}\) on central, noncentral unipotent up to center, split regular and nonsplit regular elements respectively. Here \(\eta d(u)\) denotes \(\eta(d(u))\). The type restricted to the upper unipotent group contains each nontrivial additive character once and has zero invariants. These statements also follow from the displayed character by the additive Fourier transform. See [Helm, section 3, pp. 4–7](https://arxiv.org/pdf/0909.2569).

In a stable lattice choose a primitive vector \(v_1\in e_1\tau\) and put \(v_b=d_bv_1\). These vectors give a basis, by the integral additive idempotents and conjugacy under the split diagonal. Changing \(v_1\) scales every vector by the same unit. Set
\[
 \mathcal X(g)=
 \begin{cases}
 \ell-1&g\text{ central},\\
 -1&g\text{ noncentral unipotent up to center},\\
 0&g\text{ split regular},\\
 -s^{d(u)}-s^{-d(u)}&g\text{ nonsplit regular with eigenvalue }u .
 \end{cases}
\]
In the last row the quotient by scalars and the unordered choice of the two eigenvalues leave the expression well-defined. The entries
\[
 M(g)_{ab}=\frac{1}{\ell}\sum_{t\in\mathbf F_\ell}
 \psi(-t)\mathcal X(n(t)d_a^{-1}gd_b)                         \tag{1}
\]
belong to \(\mathcal O[C]\). In each nontrivial specialization they give the actual matrices in this basis: the entry is the trace of \(e_1d_a^{-1}gd_b\) on the type. In particular (1) keeps the common frame of the two \(7\)-adic tests. All entries are invariant under \(s\mapsto s^{-1}\).

## The exact defect at the trivial angular character

Write \(L=\mathcal O[\mathbf P^1(\mathbf F_\ell)]\). Let \(P\) be the sum of the nontrivial additive idempotents and \(W=PL\). The vectors \(w_a=\sum_t\psi(-at)\delta_t\) give the corresponding basis of \(W\). At \(s=1\) the class function is the permutation character minus two trivial characters. Both constant terms drop under the Fourier projection in (1), so that
\[
 M(g)(1)=PgP|_W.
\]
In particular \(M(1)=1\) in the whole group algebra by all character specializations in characteristic zero. For every \(g,h\) the error \(M(g)M(h)-M(gh)\) vanishes at every nontrivial character. Each entry therefore equals \(cN_C\), \(c\in\mathcal O\): Fourier inversion gives a constant coefficient on \(C\), and each coefficient is integral already.

In the trivial specialization the error is \(-Pg(1-P)h|_W\). As \(hW\) has augmentation zero,
\[
 (1-P)hW\ \subset\
 \mathcal O\Big(\delta_\infty-\ell^{-1}\sum_{t\in\mathbf F_\ell}\delta_t\Big).
\]
The last generator equals \((\ell+1)\delta_\infty/\ell-\mathbf1/\ell\), where \(\mathbf1=\sum_{t\in\mathbf P^1}\delta_t\). Since \(Pg\mathbf1=0\), the entries in the trivial specialization are all in \((\ell+1)\mathcal O\). Hence
\[
 M(g)M(h)-M(gh)\in ((\ell+1)/m)N_C\,\mathrm{Mat}_{\ell-1}(\mathcal O).
                                                               \tag{2}
\]
In \(\mathcal O[C]/p^a\), \(N_C=\sum_{j=0}^{m-1}\binom m{j+1}X^j\) lies in \(X^{p-1}\). Thus (1) is a representation modulo \((p^a,X^{p-1})\). If \(v_p(\ell+1)\ge2a\) it is a representation on the entire \((\mathcal O/p^a)[C]\). In the latter case the other \(p\)-part of \(T_K\) remains in the kernel of \(d\). Its cardinality is retained in orbit sums.

## Both true horizontal edges at the first jet

Set \(R=\mathcal O[C]/(p^a,X^2)\). Since \(s^j+s^{-j}=2\) in \(R\) and \(\ell+1=0\), (1) identifies the full representation over \(R\), in its displayed frame, with the scalar extension of
\[
 V=\ker(\mathrm{aug}:R[\mathbf P^1]\to R)/R\mathbf1 .
\]
Indeed \(\mathbf1\) has augmentation zero. The inclusion of \(W\otimes R\) induces an isomorphism onto \(V\): the additive-invariant part of the augmentation kernel is spanned by \(\delta_\infty-\ell^{-1}\sum_{\rm aff}\delta_t=\mathbf1\) over \(R\). Transporting the \(H\)-action to \(W\otimes R\) is exactly \(PgP\). In particular \(V^U=0\) for the upper unipotent group \(U\), and its Borel invariants vanish as well.

In the \(D\)-eigenframe take the two lines to be \(0,\infty\). The actual split torus average on compact units \(e_D=(\ell-1)^{-1}\sum_{a\ne0}d_a\) sends \(v_1\) to \((\ell-1)^{-1}\sum_av_a\). In \(V\) this vector is
\[
 (\ell-1)^{-1}\left(\ell\delta_0-\sum_{\rm aff}\delta_t\right)
     =(\ell-1)^{-1}(\delta_\infty-\delta_0).                    \tag{3}
\]
The dot product induces a perfect pairing on \(V\), since the Fourier basis pairs \(w_a,w_{-a}\) with scalar \(\ell\). The functional in (3) takes the difference of the two horizontal coordinates and kills the local star-constant. For a quaternionic function with this local coefficient system the comparison is equivariant under transport of the frame and all prime-to-\(\ell\) marks. At each global stabilizer one takes invariants of the coefficient system and then evaluates with the marked functional. For \(p>3\) finite stabilizers modulo the center in a definite rational quaternion algebra have prime-to-\(p\) order. Indeed an element of prime order \(p\) there would have eigenvalue ratio a primitive \(p\)-th root of unity and rational \(\operatorname{trd}^2/\operatorname{nrd}=2+\zeta_p+\zeta_p^{-1}\). Consequently the stabilizer averaging preserves these subquotients. This proves the comparison for integral coefficient arrays. It gives no global integral interpolation of independently normalized Jacquet–Langlands eigenvectors.

## An orientation with primitive angular difference

Use \(B=(-1,-7)\), \(i^2=-1,\ j^2=-7,\ ij=-ji\). The maximal order \(\mathbf Z[i]+\mathbf Z[i](1+j)/2\) has reduced discriminant \(7\) (its basis contains the order generated by \(i,j\) with index \(4\)). Take
\[
 A=7i+11j+3ij,\qquad A^2=-959 .
\]
Since \((1+A)/2=(-5+2i)+(11+3i)(1+j)/2\), this is a maximal-order embedding of \(K\). At a regular prime away from \(2,5,7,13,137\), diagonalize \(i\) and use its two oriented eigenlines \(e_+,e_-\). In the basis with \(i=\mathrm{diag}(i,-i)\), the diagonal entries of \(A\) are \(7i,-7i\); the off-diagonal entries are units outside the listed primes, as their product is \(-910\). The unique class of \(T_K\) taking \(e_-\) to \(e_+\) is \(u=A+7i\), where the second summand is a scalar in \(\mathbf F_\ell\). The quotient-to-norm-one identification \(v\mapsto v/\bar v\) takes it to the reduction of
\[
 \rho=\frac{7+\sqrt{959}}{7-\sqrt{959}}\in F=\mathbf Q(\sqrt{959}),\qquad
 \sqrt{959}=\sqrt{-959}/i .
\]
The two primes over \(5\) have valuations \(1,-1\) in some order because \((7+\sqrt{959})(7-\sqrt{959})=-910\) and their sum is \(14\).

This condition is compatible with the original ring class prescription. To see this take the multiquadratic base \(L_0=KI\mathbf Q(\sqrt{-7})\) with the required cyclotomic roots adjoined to the highest prescribed depth. It is unramified at \(5\) for \(p\ne5\). The involution fixing \(K\), \(\sqrt{-7}\), and the cyclotomic field and negating \(i\) is well-defined for the present primes. It inverts \(\rho\) and fixes the Kummer ratios in \(K^\times\) of the chosen principal class relations and of the study-prime relation. As \(2\) is invertible, these Kummer subgroups intersect trivially, and the valuations at \(5\) show that \(\rho\) has exact order \(m\) modulo \(m\)-th powers, also over \(L_0\). On the Kummer extension cut out by \(\rho\), the prescribed Frobenius inverts both \(\rho\) and \(\mu_m\). Its lift can first be chosen to send \(\sqrt[m]{\rho}\) to its inverse, and its square can then be prescribed as any Kummer rotation because \(2\) is invertible. By Chebotarev this adds a primitive \(m\)-th power residue symbol of \(\rho\) at the degree-two prime while preserving the prescriptions at the old relations and at the study prime. In particular \(d(u)\) is primitive in \(C\): \(\ell-1\) is a \(p\)-unit and the norm-one subgroup accounts for the whole \(p\)-part of \(\mathbf F_{\ell^2}^{\times}\). This argument also permits the congruence \(\ell=-1\bmod p^{2a}\).

For this embedding the full oriented permutation matrix coefficient is
\[
 \sum_{v\in T_K}s^{d(v)}
       \langle\delta_{e_+}-\delta_{e_-},v\delta_{e_-}\rangle
        =s^{d(u)}-1 .                                             \tag{4}
\]
The torus acts simply transitively on the lines, so even when the kernel of \(d\) has \(p\)-torsion both selected fibers here consist of a single torus element for the fixed two lines. Modulo \(X^2\) the coefficient of \(X\) is a unit at every prescribed depth. If the input is also a difference of two lines, say \(\delta_{v_0e_-}-\delta_{e_-}\), the right side is multiplied by \(s^{-d(v_0)}-1\); all four terms then start in \(X^2\).

Equation (4) uses an augmentation-one input in the full permutation module. In characteristic zero the restriction of the actual finite cuspidal type \(\tau_{\eta d}\) to \(T_K\) is its regular representation minus the two characters \(\eta d,(\eta d)^{-1}\), as follows from its character table. In particular one cannot place the augmentation-one input in \(\tau_{\eta d}\) and use (4) as its own \(\eta d\)-period. Which oriented inputs and summands occur in the global Shimizu comparison, their integral common scales, and nondivisibility of the complete original signed genus derivative remain necessary global inputs.