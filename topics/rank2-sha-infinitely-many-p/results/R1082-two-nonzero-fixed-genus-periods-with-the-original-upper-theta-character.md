# Two nonzero fixed genus periods with the original upper theta character

**已证明。** 在 \(K=\mathbf Q(\sqrt{-7})\) 的同一条水平 \(32\)-旗上，导子 \(5,685\) 的两个完整二次属点都非挠。它们都在复共轭正部。固定上 theta 角色 \(\nu\Lambda\) 时，取下角色 \(\nu(\chi_5\circ N_K)\) 确为尖点表示，给出这两个椭圆属作为同一线性公式的未取共轭投影的标定数据。

Write \(E_d:y^2=x^3-d^2 x\), \(K=\mathbf Q(\sqrt{-7})\), and \(\chi_d\) for the primitive quadratic Dirichlet character of positive fundamental discriminant \(d=5\) or \(685=5\cdot137\). Write \(\delta_d=\chi_d\circ N_{K/\mathbf Q}\) on ideles. Use the degree-two modular parametrization \(f:X_0(32)\to E_1\) mapping \(\infty\) to zero, or equivalently retain its actual degree explicitly in the height formula below.

## The four rational twists

For both \(d=5,685\), apply Ye Tian's Theorem 1.3 with \(p_0=5\) and \(m=n=d\). The only additional prime, when present, is \(137\equiv1\bmod8\). Tian's Lemma 5.1 identifies the required four-rank condition with oddness of the number of spanning trees of the indicated quadratic-residue graph. For \(5\) the one-vertex graph has one spanning tree. For \(685\) the two vertices have an edge since \((137/5)=(2/5)=-1\); this also gives exactly one spanning tree. Thus both curves have algebraic and analytic rank one. [Ye Tian, *Congruent numbers and Heegner points*, Theorem 1.3 and Lemma 5.1](https://archive.ymsc.tsinghua.edu.cn/pacm_download/232/8762-35_Ye_Tian_Congruent_Numbers_and_Heegner_Points.pdf)

For \(n=35,4795\), take the prime order \(5,7\) or \(5,7,137\). In Monsky's odd-\(n\) two-descent write \(A_{ij}=[p_j/p_i]\) off the diagonal, with additive Legendre symbols in \(\mathbf F_2\), and set the diagonal entries so the row sums vanish. Let \(D_a\) have diagonal \([a/p_i]\). The dimension of the 2-Selmer group modulo the rational two-torsion equals the nullity of
\[
  M_n=\begin{pmatrix}A+D_{-2}&D_2\\D_2&A+D_2\end{pmatrix}.
\]
Here \(D_2=\operatorname{diag}(1,0)\), \(D_{-2}=\operatorname{diag}(1,1)\), with a final zero appended to both for \(4795\). Since \((5/7)=-1\), \((5/137)=-1\), and \((7/137)=(4/7)=1\), one has
\[
 A_{35}=\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad
 A_{4795}=\begin{pmatrix}0&1&1\\1&1&0\\1&0&1\end{pmatrix}.
\]
For \(n=35\), solve the equations for \((x,y)\): upper row two gives \(x_1=0\); lower rows one and two give \(y_2=0,y_1=0\); upper row one gives \(x_2=0\). For \(n=4795\) the last two upper rows give \(x_1=x_3=0\). The last two lower rows give \(y_2=y_3=y_1\) and then the first lower row yields \(y_1=0\). The first upper row gives \(x_2=0\). In particular both pure Selmer groups are zero. The Kummer sequence gives rank zero and \(\Sha(E_n/\mathbf Q)[2]=0\), hence the full \(2^\infty\)-Selmer corank is zero. [D. R. Heath-Brown, *The size of Selmer groups for the congruent number problem, II*, appendix by P. Monsky](https://ora.ox.ac.uk/objects/uuid%3Ae494535c-67cd-4022-9042-f3e3f5363f78/files/m2c3a3a5b5a27021819e9f98078a124fc)

Burungale–Tian's rank-zero \(p\)-converse, Theorem 1.1, applies to rational CM curves at every prime, including \(2\) here. The descent to \(\mathbf Q\) is explicit in the last paragraph of the proof of Theorem 1.1. Thus \(L(E_{35},1)L(E_{4795},1)\ne0\). This is an application to each of the two specified curves. [Burungale and Tian, *A rank zero \(p\)-converse to a theorem of Gross–Zagier, Kolyvagin and Rubin*](https://arxiv.org/pdf/2506.03465)

## The actual genus points and the sign

The conductor of \(\delta_d\) as a ring class character is exactly \(d\). At the inert prime \(5\) its restriction to \(\mathbf F_{25}^\times/\mathbf F_5^\times\) is the nontrivial quadratic character, by surjectivity of the finite-field norm. At \(137\mid685\), \(K\) is split and the quadratic character of the product of the two unit entries induces the nontrivial quadratic character of their ratio. There is no further ramification. Class number one and \(O_K^\times=\{\pm1\}\) give \(6\) Artin classes at \(d=5\) and \(6\cdot136\) at \(d=685\).

Fix either of the two horizontal \(32\)-orientations. Let \(P_{\mathfrak a}\) denote the corresponding \(X_0(32)\) CM point for each class of the order \(O_d\). Define the actual point
\[
                 Y_d=\sum_{[\mathfrak a]\in\operatorname{Pic}(O_d)}
                    \delta_d(\mathfrak a)f(P_{\mathfrak a}).
\]
Base change and the quadratic norm character give the complete factorization
\[
 L(E_1/K,\delta_d,s)=L(E_d/\mathbf Q,s)L(E_{7d}/\mathbf Q,s).
\]
Indeed the second twist is by \(-7d\) and the equations \(E_{-7d}=E_{7d}\) agree. The derivative of this product at one is nonzero by the four rational calculations. Cai–Shu–Tian's Theorem 1.1 applies with \((32,7d)=1\) and \(2\) split in \(K\). Their divisor for the chosen ideal of norm \(32\) is exactly the full sum defining \(Y_d\). With \(\phi\) the normalized level \(32\) form, in their conventions
\[
 L'(E_1/K,\delta_d,1)
 =\frac{8\pi^2(\phi,\phi)_{\Gamma_0(32)}}{d\sqrt7}
       \frac{\widehat h_K(Y_d)}{\deg f}.
\]
In particular each \(Y_d\) is nontorsion. [Cai, Shu and Tian, *Explicit Gross–Zagier and Waldspurger formulae*, pp. 2524–2525, Theorem 1.1](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf)

Under the twist over \(\mathbf Q(\sqrt d)\) the \(\delta_d\)-line of \(E_1(H_d)\otimes\mathbf Q\) identifies with \(E_d(K)\otimes\mathbf Q\). The positive and negative complex-conjugation eigenspaces of the latter have ranks one and zero by the rank computations for \(E_d,E_{7d}\). The twist isomorphism uses \(\sqrt d\in\mathbf R\), so it preserves the complex-conjugation sign. Thus \((1+c)Y_d=2Y_d\) and \((1-c)Y_d=0\) modulo torsion. At each fixed good study prime the local elliptic logarithm of each \(Y_d\) is nonzero: a nontorsion algebraic point stays nontorsion after embedding into the completion, and the local logarithm has torsion kernel. Each chosen integral normalization must retain its actual valuation.

On the original \(137\)-packet let \(\nu\) have order four with \(\nu^2=\delta_{137}\), and write \(\Lambda\) for the fixed high weight character. Use the original upper character \(\chi_1=\nu\Lambda\) and the fixed lower character \(\chi_2=\nu\delta_5\). The latter has order four and differs from its conjugate on the \(137\)-part, so its automorphic induction from \(K\) is cuspidal. The two toric characters are \(\chi_1\chi_2=\Lambda\delta_{685}\) and \(\chi_1\chi_2^c=\Lambda\delta_5\). The two nonzero elliptic specializations just proved can calibrate a common global linear normalization when the corresponding conductor-five local tests and the original comparison of high-weight values with elliptic logarithms are used. The calibration takes the individual horizontal flag or the positive projection established above. The local level change and the valuations of the logarithms remain part of any numerical comparison. The original \(137\)-genus first derivative is still a separate value.
