# R2006 — The moving split sphere and a quotient of fixed theta jets for the original marked CM projection

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-moving-split-sphere-theta-eigenvector-and-the-actual-hurwitz-quotient-for-the-marked-cm-projection.md)。以下保留全部证明正文。

# The moving split sphere and a quotient of fixed theta jets for the original marked CM projection

Work with the actual degree-90 sections $C=a_{225}$, $R=a_{22500}/a_{22500}(O)$, $C(O)=0,\ R(O)=1$, on $E_1:y^2=x^3+1$. Write $V_+=C\otimes R,\ V_-=R\otimes C$. For the finite special-unitary old group $S_0\subset G=(\mathcal O_B/180)^\times$ put $V_{\epsilon,s}=\rho(s^{-1})V_\epsilon$, $w_\epsilon(s)=V_{\epsilon,s}(0,0)$, extending by zero outside $S_0$. Use the same positive clearing integer $D_*$ as for the original $c=1$ row, so the actual old function is $D_*(w_+-w_-)/\delta$. Here $\delta^2=-3$. Write
$$
 J_{\epsilon,r}(s;z)=[h^r]V_{\epsilon,s}(hz_1,hz_2),\qquad
 S(t)=\sum_{s\in S_0}\overline{w_+(s)}
                    \{V_{+,s}(t,0)+V_{+,s}(0,t)\}.
$$
The Taylor coefficients use the holomorphic CM frame, or equivalently the pure holomorphic jets of the canonical unitary frame at the origin. Indeed their ratio is a radial Gaussian with constant one there. $S$ is a single fixed section of the same degree-90 unary line. Simultaneous multiplication on both coordinates by any sixth root of unity commutes with the old correspondences, by a change of variables in their lattice sums. The fixed $V_\pm$ are invariant, so the two axis restrictions and $S$ are invariant. Moreover $S(0)=2\sum_s|w_+(s)|^2>0$ by the nonzero norm-one vector of [the marked toric transform](../notes/2026-12-10-the-two-oriented-toric-old-lines-and-the-complete-mellin-transform-of-the-fixed-coefficient-144-vector.md).

Take $6\mid r,\ r>0$. Let $f_r$ be the single trivial-nebentypus CM eigenpacket $\Theta(\psi_{144}\Omega_r)$, where $\Omega_r((\lambda))=\lambda^r$, retaining every old degeneracy in its Petersson projection $P_r$. Use the raw, unscaled two-variable harmonic series $H_{1,r}$ of [the simultaneous native theorem](../notes/2026-12-11-arbitrarily-many-original-inert-first-digits-in-one-classical-marked-petersson-projection.md). For $F$ a unary section put $u_r(F)=\partial_t^r F(0)$, and let
$$
 \mathcal G_r=\sum_{s\in S_0}\sum_{i+j=r}{r\choose i}
                    |\partial_1^i\partial_2^j V_{+,s}(0,0)|^2.
$$
Whenever $u_r(C)\ne0$,
$$
               [q]P_r H_{1,r}=
               \frac{D_*}{\delta}\,
                    \frac{u_r(C)\overline{u_r(S)}}{\mathcal G_r}.                \tag{1}
$$
The factor here uses counting norm on $G$, twelve norm-one quaternions, and all 24 determinant twists. We prove these normalizations below. In particular neither an arbitrary external adjoint $L$-value nor a varying undefined proportionality appears in this expression.

## The geometric identity with its variable

Write $M=\left(\begin{smallmatrix}\alpha&-\bar\beta\\\beta&\bar\alpha\end{smallmatrix}\right)$ for an integral quaternion, and fix any split prime $l=\lambda\bar\lambda$ prime to 180. Set $q_\lambda=\lambda/\bar\lambda,\ D=\operatorname{diag}(\bar\lambda,\lambda),\ G_M=MD^{-1}$ when $NM=l$. For every double section $F$, in the unitary frames, there is an equality on the entire plane
$$
 \frac1{12}\sum_{NM=l}(\mathcal T_{G_M^{-1}}F)(Mz)
 =\lambda[(W(\lambda)^{-1}\otimes1)F](\lambda z)
       +\bar\lambda[(1\otimes W(\lambda))F](\bar\lambda z).                    \tag{2}
$$
Here the unary $W$ is the *normalized* finite action of [the split spherical trace, (1)–(5)](../notes/2026-12-10-the-oriented-split-spherical-trace-and-the-exact-unary-transform-of-every-old-cm-coordinate.md).

For verification put $\mathsf t_y F(u)=\exp(-\pi i d[y,u])F(u+y)$, $d=90$. In the lattice formula the summands in $(\mathcal T_{G^{-1}}F)(Gu)$ are $\mathsf t_{G^{-1}x}F(u)$ with **the same variable** $u$; this is the isometry identity $[x,Gu]=[G^{-1}x,u]$. For every matrix in (2), $u=Dz$. Replacing $y$ by $y+v$ for a period $v$ multiplies $\mathsf t_y F(u)$ by $\exp(\pi i d[v,y])$, independent of $u$, by the rigidified multiplier rule. Thus in the split-line sum in (5) of the cited proof the same additive phase $e_l(\pm d k i j/\delta^+)$ occurs at every $u$. The $l$ nonexceptional lines cancel unless $ij=0$, and the exceptional integral term supplies the missing origin across the two full axes. The first remaining axis is $\sqrt l$ times the unary transfer $T_{q_\lambda^{-1}}$ with its argument changed by $\operatorname{diag}(q_\lambda,1)D=\lambda I$. The other is $\sqrt l\,T_{q_\lambda}$ with $\operatorname{diag}(1,q_\lambda^{-1})D=\bar\lambda I$. Their normalizations give (2). Passing from the unitary frames to the holomorphic frames gives the same equality, because every new argument on both sides has the same squared norm $l|z|^2$. There is no residual quadratic exponential in (2).

For $l\equiv1\bmod N$, with $N$ the fixed full tame multiple of 180, write $a=\lambda\bmod180$, so $Na=1$. In (2) take $F=\rho(D_a)\rho(s^{-1})V_\epsilon$. As in (3)–(6) of the cited split trace, if $b/\bar b=\tau a$ then after applying (4) the two finite transforms are $\tau W(b)^{-1}\otimes W(b)^{-1}$ and $\tau W(b)\otimes W(b)$, respectively, up to simultaneous multiplication of the two variables by $\tau=\pm1$. This last acts trivially since the transported section is even for simultaneous inversion. The two simultaneous transforms commute exactly with $\rho(s^{-1})$, and act on either $V_\epsilon$ by scalars. These scalars are the ideal characters $\eta_{144}(\lambda),\eta_{144}(\bar\lambda)$ in $\psi_{144}((\lambda))=\lambda\eta_{144}(\lambda)$: this is the old spherical calculation, or follows by setting $z=0$ at a state with $w_\epsilon(s)\ne0$ and separating two primes of distinct norms in the fixed old ray. They are unchanged on taking the Taylor coefficient. On $S_0$, and by zero extension throughout its other cosets, we obtain the genuine Brandt equation
$$
 \frac1{12}\sum_{NM=l}J_{\epsilon,r}(Ms;Mz)=a_l(f_r)J_{\epsilon,r}(s;z).
$$
The norm-$l$ reductions are in $S_0$ here by the lifts $G_M$ and $D_a$. The polynomials satisfy left-unit invariance $J(hs;hz)=J(s;z)$, $h\in\mathcal O_B^\times$, by rigid pullback. The equation is on this very full compact Brandt space of angular degree $r$.

## Full finite torus and its unique global line

The good systems for these vectors are twists of $\pi_r=\pi_{f_r}^B$ by determinant characters modulo 180, with stabilizer $\{1,\chi_K\}$. Indeed matching Hecke traces on every $l\equiv1\bmod N$ gives matching semisimple restrictions to the cyclotomic Galois subgroup. The CM restriction splits as two distinct characters with infinite ratio; the common subgroup preserving their individual lines is $G_K$. On this subgroup the discrepancy is a character of the finite abelian quotient over the cyclotomic subgroup. Extend it to that whole abelian quotient; the two global representations are twists by the resulting Dirichlet character by induction. The level-180 principal compact invariants restrict this twist locally: at 2 and 5 the untwisted representation is unramified, and twisting its unramified induction permits principal invariants at $K(q^n)$ only if the twist is trivial on $1+q^n$ (already test the inducing Borel there). At 3 the central character gives conductor at most 9 for the square of the twist, hence for its wild part since $3$ is odd. There are no other ramified primes. The CM self-twist is the only stabilizer by the same two inequivalent restricted characters. Multiplication by $\chi(Ns)$ fixes $J_{\epsilon,r}$, supported on the norm-one fiber, and permutes isometrically these constituent spaces. With $J_\epsilon^0=E_{\pi_r}J_{\epsilon,r}$ it follows that
$$
   J_\epsilon^0(s)=J_{\epsilon,r}(s)/24\ (Ns=1),\qquad
    \|J_\epsilon^0\|^2=\|J_{\epsilon,r}\|^2/24.                                  \tag{3}
$$
The zero vector causes no exception to these identities.

The right character on every old compact torus unit of $J_\epsilon^0$ is exactly the corresponding $\vartheta^{\pm1}$ in the marked toric transform (2). Here are the changes required at positive $r$. In its (3)–(5) take $t$ any old unit, $\lambda\equiv1/\bar t\bmod180$, $s'=D_t^{-1}sD_t$. The exact operator conjugation (4) holds before evaluation. Insert $\rho(s'^{-1})V_\epsilon$ in (2); for the positive orientation the two terms reduce to $w_C(\lambda)^{-1}V_{+,s}(\lambda z)$ and $w_R(\lambda)V_{+,s}(\bar\lambda z)$ with their original prefactors. This uses commutation of the simultaneous $W(\lambda)\otimes W(\lambda)$ through the old action. In the negative orientation the two unary inputs exchange. On $Ns=1$ the Hecke expression at $sD_t$ is $24a_l(f_r)J_\epsilon^0(sD_t)$, since the factors of the twists multiply to $\chi(lNt)=1$. The two resulting rows have coefficients $\lambda^{r+1},\bar\lambda^{r+1}$ and are still independent at two split primes of distinct norms in that ray (by their distinct ideal divisors). This gives exactly the same unit characters as at $r=0$. The entire norm-one fiber detects a vector in this isotypic component fixed by the norm self-twist, by the argument for (3). It includes the zero values outside the physical subgroup: conjugation by $D_t$ preserves $S_0$.

For the testing covectors $\Lambda_\epsilon(s;z)=w_\epsilon(s)(z_1^r+z_2^r)$ their projection to the same individual $\pi_r$ has the same right compact characters. The inclusion $v(s)\mapsto v(s)(z_1^r+z_2^r)$ respects the integral left quaternion units for $6\mid r$ and commutes with compact right translation. At weight zero the two old functions have only the 24 determinant twists of $\pi_{144}$, with right torus character changed by the *same* determinant twist. In projecting after this inclusion, the central character excludes every nonquadratic twist. Modulo $\chi_K$, the remaining relative twists are $1,\chi_{-4},\chi_5,\chi_{-20}$. At 2 and 5 the compact representation of $\pi_r$ has the same types as the untwisted weight-two unramified induction. Its principal invariants are subquotients of the permutation representation on primitive lines over $\mathbf Z/4$ and $\mathbf F_5$, respectively. These have no common type with their nontrivial local quadratic determinant twists: the stabilizer of every ordered pair of lines has an element of determinant on which the character is $-1$. For equal or transverse lines use diagonal matrices. Over $\mathbf Z/4$ the additional orbit is represented by $e_1,e_1+2e_2$, stabilized by $\operatorname{diag}(1,-1)$. The orbit formula for equivariant kernels proves separation. Thus only the actual untwisted weight-two old vector can enter this $\pi_r$ projection.

At the ramified prime 3 there is also the torus uniformizer $\delta_3$. In the adelic action multiply on the left by the global $D_\delta^{-1}$ as in the toric transform following (6). The old unit corrections at 2 and 5 are identical to weight zero, and at 3 there is conjugation by $\operatorname{diag}(1,-1)$. The normalized infinite component of $D_\delta$ is $i\operatorname{diag}(1,-1)$, with $i^{-1}$ giving the same $r$-th power for even $r$. The two changes by $\operatorname{diag}(1,-1)$ cancel in the jet: the physical input is fixed by this integral unitary action and conjugating the correspondence applies it to the variables. The polynomial $z_1^r+z_2^r$ is separately fixed by that change. Hence both the jet and testing covector have the same extra uniformizer multiplier $i^r$ relative to weight zero. At 2 and 5 other valuations are rational, and their central action agrees. All three old torus fields are nonsplit. [Local toric multiplicity one (Tunnell–Saito)](https://www.numdam.org/article/CM_1993__85_1_99_0.pdf) for $\mathrm{GL}_2$ and its quaternion inner form now gives dimension at most one for this *full local* torus type in the representation at each old prime: the torus modulo center is compact, so the dimension of its character line equals that of the corresponding equivariant functional. All other finite local vectors are spherical. The infinite component is accounted for by the angular coefficient module in the Brandt realization, which counts each finite representation once by Jacquet–Langlands and multiplicity one. Thus each specified oriented character line in the individual finite old $\pi_r$-space has dimension at most one.

## The scalar

Use the symmetric power norm with monomials $z_1^i z_2^j$ of squared norm $1/{r\choose i}$; use the counting norm on the old finite functions. The Hecke functional in [the exact marked norm shell (3)](../notes/2026-12-11-quaternionic-amplification-of-the-complex-size-of-the-same-integral-marked-cm-projection.md), before division by a study prime, gives
$$
  [q]P_rH_{1,r}=12(D_*/\delta)
         (E_{\pi_r}\Lambda_+-E_{\pi_r}\Lambda_-)(v),\qquad
   u(v)=u(1;e_1)-u(1;e_2).
$$
The same correspondence at every good prime gives the usual diamond as central translation of the residue: each unary character mask has diamond $\chi_K$ times its rational-unit character, so the product has exactly the central translation. The two conjugate angular slots have the same tame diamond. Equivalently split off determinant characters using these central translations in the full collection of components. Thus the individual away-eigensystem can be selected before taking the theta coefficient. Such projections retain the entire isotypic space. From (3), $J_+^0(v)=[t^r]C(t)/24$, since $R(0)=1,C(0)=0$. If this is nonzero the line is spanned by $J_+^0$. With the inner product linear in its first variable, (3) gives
$$
 (E_{\pi_r}\Lambda_+)(v)
 =\frac{\langle\Lambda_+,J_+^0\rangle}{\|J_+^0\|^2}\,J_+^0(v)
 =\frac{\overline{[t^r]S(t)}\, [t^r]C(t)}
                      {24\|J_{+,r}\|^2}.
$$
The negative orientation is an actual right translate by the integral quaternion unit $j$ interchanging the two axes up to sign, since the sections are even. Its inner product and norm are the same; $v$ evaluates to the opposite number by the left-unit equation. The two contributions therefore add. Finally $(r!)^2\|J_{+,r}\|^2=\mathcal G_r$ by the monomial norm, giving (1).

All sections occurring in the finite norm are algebraic in the fixed CM frame. Their double Hurwitz coefficients have one fixed common algebraic denominator independently of $r$. Indeed unary sections are linear combinations of $\sigma^{90}x^a y^b,\ b=0,1,\ 2a+3b\le90$, and the double space is their tensor square. The sigma series is Hurwitz integral for $y^2=x^3+1$ by [Ônishi, Universal elliptic functions](https://arxiv.org/abs/1003.2927). Moreover $\sigma^2x=(\sigma')^2-\sigma\sigma''$ and $2\sigma^3y=-\sigma^2\sigma'''+3\sigma\sigma'\sigma''-2(\sigma')^3$. Products and derivatives of Hurwitz integral series stay integral. Only the fixed algebraic coefficients and the fixed factor 2 in this finite basis need clearing. In particular, up to fixed scale, the only possible global denominator in (1) is the explicit positive norm $\mathcal G_r$. For all embeddings the Gaussian growth bound for the fixed finite section space gives $|\partial_1^i\partial_2^j V(0)|\le e^{O(r)}\sqrt{i!j!}$ by Cauchy's estimate on a polydisk of radii proportional to $\sqrt i,\sqrt j$, omitting a zero order. Thus $|\mathcal G_r|\le e^{O(r)}r!$ in each embedding. The same bound on the norm after taking all embeddings counts the fixed field degree. This alone does not give a polynomial upper bound for the reduced denominator.
