# An integral Hecke trace kernel for the complete genus-weighted CM pair at level 32

**已证明。** 原完整带标记 CM 乘积可由一组固定层的整代数核读出。各核的双傅里叶系数是确切整数 Hecke 迹；在研究素处可逐核约化。全部投影的整代价由同一层的整数 Gram 矩阵给出，不依赖辅助环类素。可使每个所用同源次数都与研究素互素。

Fix the good study prime \(p>137\), an even weight \(k=\kappa>4\) of the original Gaussian construction, and the rational normalized newform \(f=f_k\) of exact level \(32\). For a framed point \(P=(E,C_{32},\omega)\) in the physical family use its algebraically normalized modular value \(g(P)\). Use the conjugate elliptic curve, flag and conjugate differential to define \(\overline P\). For even \(k\) and real Fourier coefficients, \(g(\overline P)=\overline{g(P)}\) under the chosen complex embedding. Indeed the marked positive lattice parameter changes from \(z\) to \(-\bar z\), the first basis element and its differential scale are conjugated, and the two powers of \(2\pi i\) agree under conjugation since \(k\) is even.

Let \(P_i\) be the actual maximal-order flags for \(\mathbf Q(\sqrt{-7})\) and \(Q_j\) the actual \(137\ell\) descending flags, with both conjugate orientations if used. Write \(b_{ij}\) for any integer array on them. The full genus digit uses every \(u\in\mathbf F_{137}^{\times}\), every \(s\in\mathbf F_{\ell^2}^{\times}/\mathbf F_{\ell}^{\times}\), the coefficient \((u/137)\widetilde d(s)\), and the prescribed two signs from the actual parent. Here \(\widetilde d\) is an integer lift of the fixed ring-class digit. The result also applies coordinatewise over the integral group ring before taking digits. Keep the original transported primitive Hodge frames, including the frame on each conjugate.

### 1. The trace kernel

Let \(S=S_k^{\mathrm{new}}(\Gamma_0(32))\) with trivial nebentypus, and let \(\mathcal G\) be all the normalized newforms giving its complex eigenbasis. Include all conjugates of each newform. For positive \(n\) set
\[
 J_n(P,Q)=\sum_{g\in\mathcal G} a_n(g)\,g(P)g(Q).
 \tag{1}
\]
These are holomorphic cusp forms in both variables. Their coefficients are rational integers. More precisely, with independent Tate parameters \(q_1,q_2\),
\[
 [q_1^u q_2^v]J_n=\operatorname{Tr}_{S}(T_nT_uT_v).
 \tag{2}
\]
Here \(T_m\) denotes the usual Fourier-normalized endomorphism with eigenvalue \(a_m(g)\) on a normalized newform. Equation (2) follows by diagonalization. The algebraic integers in the trace are permuted by Galois. For even \(m\), \(a_m(g)=0\) throughout \(S\): the trivial-character newforms have \(a_2=0\) at exact level divisible by \(2^2\). Thus coefficients with any even index vanish.

For odd indices the Hecke relation
\[
 T_nT_u=\sum_{d\mid(n,u)}d^{k-1}T_{nu/d^2}
\]
applies twice. For each resulting odd \(h\), the exact trace in the newspace equals
\[
 \operatorname{Tr}_{S_k(32)}T_h-
 2\operatorname{Tr}_{S_k(16)}T_h+
 \operatorname{Tr}_{S_k(8)}T_h .                                      \tag{3}
\]
Indeed the multiplicity of each normalized form of conductor \(2^i\) in level \(2^j\) is \(j-i+1\) for \(i\le j\); the good Hecke action is unchanged on all its degeneracy copies. The second difference gives the displayed identity. In particular (2) can be obtained from the integer Hecke traces on three fixed modular curves, or their usual finite elliptic trace formulas, independently of \(\ell\). The valence bound in each variable implies that the rectangle \(u,v\le4k\) determines the entire kernel: the group index is \(48\). This is a characterization of an actual integral tensor.

At good \(p\), the normalized newforms over a field containing their coefficients extend integrally over the smooth integral modular curve. One can first clear a denominator, and use the integral Fourier coefficients at infinity and geometric irreducibility of the good special fiber to exclude any vertical pole. Equivalently this is the integral \(q\)-expansion principle, applied on a fine auxiliary level if desired. It applies separately in both variables. Consequently every \(J_n(P,Q)\) belongs to the appropriate valuation ring on points of good reduction with primitive Hodge frames. The finite place used for all values is the same physical embedding. Each individual kernel in (1) admits reduction at this place. The construction does not require a choice of Petersson periods.

### 2. An explicit integer and an exact projection

First take \(I=\{n:1\le n\le4k,\ n\text{ odd}\}\). The matrix with rows \((a_n(g))_{g\in\mathcal G}\), \(n\in I\), has full column rank by the valence bound for the cusp space and vanishing of even coefficients. Select a set of \(d=\dim S\) independent rows \(n_1,\ldots,n_d\). Define
\[
 M_{ij}=\operatorname{Tr}_S(T_{n_i}T_{n_j}),\qquad
 v_j=a_{n_j}(f),\qquad D=\det M,\qquad c=\operatorname{adj}(M)v.
 \tag{4}
\]
All these entries are integers, including \(v_j\), which are the actual Gaussian coefficients. The newforms have real Fourier coefficients. Thus if \(A_{ig}=a_{n_i}(g)\), then \(M=AA^{\mathsf t}\) is positive definite, \(D>0\), and \(v=Ae_f\). It follows that \(A^{\mathsf t}c=D e_f\). Hence the following is an identity of algebraic modular forms in two variables:
\[
       \sum_{i=1}^d c_i J_{n_i}(P,Q)=D f(P)f(Q).
 \tag{5}
\]
The integer \(D\) is a sufficient denominator. The minimum for the whole designated set of indices is the positive generator of
\(\{h\in\mathbf Z: h e_f \in \sum_{n\in I}\mathbf Z(a_n(g))_{g\in\mathcal G}\}\).
No assertion of minimality of (4), or of \(p\nmid D\), is needed.

There is a second choice in which **all** the determinant labels avoid \(p\). Use
\[
 I'=\{n\le4kp(p+1):(n,2p)=1\}.
\]
For a combination \(g\in S\), with \(V_p h(z)=h(pz)\), the form
\[
 g^{[p]}=g-V_p(T_p g)+p^{k-1}V_p^2 g
\]
is on \(\Gamma_0(32p^2)\) with precisely the prime-to-\(p\) terms of \(g\). The Hecke coefficient recursion proves this identity. This depletion is injective on \(S\) over characteristic zero: away from \(2p\) the new eigensystems are all distinct by strong multiplicity one, and the span of the good \(T_n\) is an algebra by the Hecke relation. Its simultaneous eigencharacters separate the finitely many lines, so their coefficient rows span the full dual. A combination with all good coefficients zero must be zero. The index of the depleted level is \(48p(p+1)\). Its valence bound now proves the required full column rank using only \(I'\). Use (4) and (5) with a selection from \(I'\).

For such \(n\) each kernel is an honest finite, separable Hecke correspondence on the first argument:
\[
 J_n(P,Q)=\frac1n
       \sum_{\substack{C\subset E\\ |C|=n}}
       J_1((E/C,\ \overline{C}_{32},\omega_C),Q),
 \qquad \varphi_C^*\omega_C=\omega .                               \tag{6}
\]
The bar on the subgroup in this formula means its image under the quotient map. Include all subgroups of order \(n\), also the noncyclic ones when relevant. Formula (6) is the geometric weight-\(k\) Hecke operator on the first variable. On Tate curves it gives \(n^{k-1}\sum_{ad=n}d^{-k}\sum_{b\bmod d}g((az+b)/d)\), so its normalization agrees with (2). Since \(n\) is prime to \(2p\), all frames in (6) are primitive and \(1/n\) is integral at \(p\).

### 3. All marked values at one physical prime

Put \(F=\sum_{ij} b_{ij}\overline{f(P_i)} f(Q_j)\). With either chosen index set,
\[
 DF=\sum_{h=1}^d c_h
          \sum_{ij}b_{ij}J_{n_h}(\overline P_i,Q_j).                 \tag{7}
\]
The weights, both conjugation conventions, and every index over a digit of the large moving group stay in the equation. If \(B\ge1\), (7) gives the exact test
\[
 F\in p^B\mathcal O
 \quad\Longleftrightarrow\quad
 \sum_{h}c_h\sum_{ij} b_{ij} J_{n_h}(\overline P_i,Q_j)
       \in p^{B+v_p(D)}\mathcal O .
\]
The right side can be evaluated term by term in the valuation ring to that precision. This includes the effect of any chosen integer lifts of the digits. Changing them by multiples of \(p^B\) changes the entire right side by a multiple of \(D p^B\). The level and the loss \(v_p(D)\) are independent of the auxiliary conductor for fixed \(p,k\).

There is also a bounded rational-function model for each integrand. Let \(f_2\) be the normalized weight-two cusp form on \(X_0(32)\). It spans the regular differentials on this genus-one curve. Its primitive integral differential is nowhere zero on the smooth genus-one good fiber, by the \(q\)-expansion at infinity. The curve has no interior elliptic stabilizers on the coarse curve and has eight cusps. The weight-two section \(f_2\) vanishes simply at each cusp in characteristic zero, by the logarithmic Kodaira–Spencer identification. Thus
\[
 J_n(P,Q)\big/\left(f_2(P)^{k/2} f_2(Q)^{k/2}\right)
\]
is a rational function on \(X_0(32)^2\). Its poles in either variable are supported at the eight cusps, of multiplicity at most \(k/2-1\). At every good noncuspidal framed point the denominator is a unit at \(p\). This permits use of the algebraic elliptic curve model with the two Hodge multipliers restored. The full weighted value in (7) still requires a nonvanishing argument for the particular CM orbit at the research prime.

Sources for the fixed-space Hecke operations are Atkin and Lehner, *Hecke operators on* \(\Gamma_0(m)\), Math. Ann. **185** (1970), 134–160, and H. Hijikata, *Explicit formula of the traces of Hecke operators for* \(\Gamma_0(N)\), J. Math. Soc. Japan **26** (1974), 56–82, [original article](https://doi.org/10.2969/jmsj/02610056).
