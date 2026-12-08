# R57 — Thirty-fourth supplement: a linear Fourier window and an integral cyclotomic coefficient for the original two-angle trace

Keep the hypotheses, old curve $X_o=X(M)$ with $M=4d$, old cusp $c_0$, its chosen Tate frame, and marked native point $x_0$ of the [fixed-weight trace and its cusp formula](R57-thirtieth-supplement-a-fixed-weight-modular-trace-of-the-two-original-tame-angles.md). Write $n=s\ell$, $m=p^a$, and $\pi:Y\to X_o$ for the quotient by the full auxiliary nonsplit Cartan on all auxiliary determinant components. We use the unnormalized original $W=W_d(O)$ for $d=137,219$ in its respective Néron differential. Its positive numerator in the native conventions is $W/(2f_dn)$. The construction below works for both splitting types of the study prime. It uses one algebraic coefficient for a fixed auxiliary pair at all allowed study primes and depths.

The [original Euler transposes](R178-supplement-complete-hecke-transposes-of-the-two-original-euler-rows.md), the [short integral original component](R186-the-integral-original-component-in-the-short-common-window.md), and the [fixed ordinary projector](R192-the-two-original-first-derivatives-on-one-fixed-ordinary-weight-two-form.md) treat the wild or ordinary tangent on its fixed tame level. Here the changing degree is the product of the two tame primes indexing the actual angular maps. The pointwise selector is constructed on their full Cartan quotient, with the same positive and negative orientation test as in the cusp formula.

**Integral interpolation.** Put $D_o=\deg\omega_{X_o}$ on the selected geometric old component and $d_Y=\deg\pi=n\varphi(n)$. The old cusp has $\varphi(n)$ geometric cusps above it, each of relative ramification index $n$. These statements follow also by taking the product of $|\mathrm{SL}_2(\mathbb F_q)|/(q+1)=q(q-1)$ for $q=s,\ell$ and the free action of the Cartan on the cusps of the full-level cover. The log Kodaira–Spencer isomorphism gives $2g_Y-2\le 2d_YD_o$, since the Hodge line on $Y$ is $\pi^*\omega_{X_o}$ and the log-canonical line is $\omega_Y^2$. Put $D=(E_6=0)$ on $Y$.

Work on the old integer ring $S=\mathcal O_{L_0}[1/(B n)]$, where the fixed $B$ excludes the old primes of bad reduction and denominator, including $6M$. Enlarge it by fixed primes to preserve the chosen old cusp parameters, split old markings and interpolation as before. The compact modular curve and its finite free Cartan quotient exist over this ring: the interior action is free by old fineness, the relative cusp inertia is unipotent at $s,\ell$, and is disjoint from the Cartan. One may check smoothness and the log-canonical formula after this étale covering. The fibre $D$ is finite étale over $S$. The section on $D$ prescribed by the preceding cusp formula is integral over $S$: it is zero except for the two points over $x_0$ represented by the simultaneous Gaussian-linear and simultaneous conjugate-linear markings, where it equals $\omega_d^{-1}$. The Gaussian action is defined over the chosen old field; over $S$ it extends on all prime-to-$Bn$-model fibres, and on the $n$-torsion since $n$ is inverted. Thus these two disjoint classes are open and closed in the finite étale scheme. Alternatively the previously constructed integral selector $\beta\Lambda|_D$ gives exactly this section. It does not use the angle coefficients.

Take $k=9D_o+1$ and set $\mathcal L=\omega_Y^{-1}(k\,\pi^*[c_0])$. On every geometric fibre
$$
 \deg\mathcal L(-D)=d_Y(k-7D_o)>2g_Y-2.
$$
Consequently $H^1(\mathcal L(-D))=0$ fibrewise. Cohomology and base change give $R^1f_*(\mathcal L(-D))=0$ over $S$ for $f:Y\to\operatorname{Spec}S$. The restriction to $D$ is surjective on global sections, since the base is affine. Choose once a lift $b_n$ of the prescribed section. This is an integral weight $-1$ section regular away from the one arithmetic cusp, with pole order at most $kn$ at each geometric cusp above $c_0$. Its choice depends on the old curve and $s,\ell$. Neither $p$, $a$, nor $J_s,J_\ell$ is used in the lift. No division by the order of any group is required.

The full positive angular section $\mathcal A$ modulo $m$ vanishes at *every* cusp. For any cusp and either auxiliary, shift $J_q$ by a constant so the horizontal line has weight zero. The identity with that angular factor removed and its punctured grid retained is $-(q+1)$ times the remaining section, hence the shift does not change $\mathcal A\bmod m$. In a fixed nonzero vertical slice the other $q$ projective directions occur once each. The sum of their weights is zero modulo $m$: the full projective sum before the shift is zero for an odd cyclic angle (also for its reduction), the full projective sum is unchanged by the shift since $m\mid(q+1)$, and the omitted line now has weight zero. The constant term of $E_1^*$ depends only on the total vertical coordinate unless that coordinate is zero. The latter requires all vertical coordinates zero by CRT and hence has zero weight. This proves the assertion on the full curve, and therefore on $Y$ by étale descent. In particular $b_n$ need not be further interpolated at the other cusps.

With $z$ a parameter at the chosen arithmetic cusp and $Q=z^{Mn}$ the Tate parameter, the same residue theorem as in the cusp formula now gives
$$
  4W=nM\,\operatorname{Tr}_{L_0(\zeta_n)/L_0}
       \operatorname{CT}_z\left[b_n(z)\mathcal A(z)E_4(Q)^2/E_6(Q)\right]
       \pmod m .                                                    \tag{1}
$$
Indeed $b_n|_D$ gives exactly the same two interior contributions, and at each other cusp $\mathcal A$ has zero constant term. The differential is $\tfrac12d\log(j-1728)$. The trace is over all embeddings, including in the base-changed algebra at $p$; we keep the auxiliary primes unramified in $L_0$ as in the single arithmetic cusp formulation. The right side only uses the coefficients of $\mathcal A$ through index $kn$ in $z$. It does not require truncation at the much higher pole order of the explicit division-polynomial selector.

This order of growth is sharp among independent selectors with these prescribed values at every point of $D$ and poles only above $c_0$. If such a section on a geometric fibre has pole orders at most $K$ at those $\varphi(n)$ cusps, its zero divisor contains at least $6D_od_Y-2$ different points. Its total zero degree is at most $K\varphi(n)-D_od_Y$. Thus $K\ge7D_o n$ since $\varphi(n)>2$ and $K$ is integral. This bound concerns the pointwise interpolation procedure; the scalar trace could admit computations by other means.

**All coefficients of the marked angular section at this cusp.** Use the representative where the native old point $T$ has Tate argument $\zeta_M^{u_T} Q^{v_T/M}$ and an auxiliary point with Gaussian label $x+iy$ at $q$ has argument $\zeta_q^y Q^{x/q}$. Take $\zeta_q=\zeta_n^{n/q}$. Rational changes of the auxiliary CRT generator do not change its projective angular weight. Put
$$
 X_q=\sum_{e\bmod q}J_q(1+ie)\,\zeta_q^{(Mn/q)^{-1}e},
 \qquad \Xi=X_sX_\ell ,
$$
where the inverse in the exponent is taken modulo $q$. Define $\sigma_h(\zeta_n)=\zeta_n^h$ fixing $L_0$ for $(h,n)=1$. Then the *entire* positive $z$-expansion modulo $m$ is
$$
 [z^h]\mathcal A =
 \begin{cases}
 0, &(h,n)>1,\\
 C_d(h;n)\,\sigma_h(\Xi), &(h,n)=1,
 \end{cases}
 \quad
 C_d(h;n)=-2\sum_{r\mid h}
    \sum_{v_T\equiv n^{-1}(h/r)\bmod M} w_d(T)\,\zeta_M^{\,ru_T},
 \qquad h\ge1.                                                     \tag{2}
$$
In particular the cutoff in (1) is in the original parameter $z$, not in $z^M$ or the Tate parameter $Q$.

For the derivation write the total marked argument as $\xi Q^v$ with $0\le v<1$. In $u\partial_u\log\theta(u,Q)-1/2+v$ the positive-exponent terms with $0<v<1$ are $-\xi^r Q^{r(v+j)}$ and $+\xi^{-r}Q^{r(1-v+j)}$ for $r\ge1$, $j\ge0$. The simultaneous negative of the old and both auxiliary labels interchanges the two contributions, negates the old coefficient and preserves the two projective weights; this gives the factor $-2$. The case $v=0$ requires horizontal auxiliary coordinates and has zero weight in this representative. For the first type, $r$ must divide $h$, and the group law gives the vertical CRT conditions
$$
 v_T\equiv n^{-1}h/r\bmod M,\qquad
 x_q\equiv(Mn/q)^{-1}h/r\bmod q .
$$
For a given divisor $r$ these conditions determine the vertical exponents modulo their levels; reduction of the total exponent to $[0,1)$ fixes the unique $j$ when its fractional part is nonzero. If $q\mid h$ and $q\nmid r$, the $q$-point is horizontal, and $J_q(i)=0$. If $q\mid r$, the horizontal additive character is trivial, so the sum of $J_q(x_q+iy)$ over $y$ is zero for nonzero $x_q$, and it is already zero on the horizontal row. This also deals with any vertical coordinate becoming zero for both reasons. For $(h,n)=1$ both $x_q$ are nonzero. Set $y=x_q e$. The angular value is $J_q(1+ie)$ and the additive exponent becomes $r x_q e=(Mn/q)^{-1}he$. This proves (2), including the old root of unity and all multiple-cover terms.

**One all-study-prime cyclotomic coefficient.** Write $b_{n,-h}=[z^{-h}](b_nE_4^2/E_6)$ at this cusp. These lie in the integral cusp coefficient ring over $S[\zeta_n]$: one may choose the standard Tate representative with roots $\zeta_M,\zeta_n$ and $Q=z^{Mn}$. Put
$$
  \mathfrak B_{d,n}=
  \sum_{\substack{1\le h\le kn\\(h,n)=1}}
    \sigma_h^{-1}\big(C_d(h;n)b_{n,-h}\big)\in S[\zeta_n].
$$
Trace invariance and (1)–(2) give
$$
 4W=nM\,\operatorname{Tr}_{L_0(\zeta_n)/L_0}
                   \big(\Xi\,\mathfrak B_{d,n}\big)\pmod {p^a}.      \tag{3}
$$
For each fixed $s,\ell$ the *same* coefficient works for every admissible $p^a$ and both original angular maps, in the native marking for the fixed $d$. Changes of lift may change the coefficient. Their difference pairs to zero at every allowed precision in (3); the arithmetic class thus obtained suffices for the original scalar. Complex conjugation at each one of $s,\ell$ negates $\Xi$. Hence only the component anti-invariant under each of the two independent cyclotomic involutions contributes, and it can be projected integrally away from $2$. There is no corresponding argument that this component pairs nontrivially with $\Xi$ at the required precision. Constructing $b_n$ still entails interpolation on a space whose degree grows as $n\varphi(n)$. A linear bound on the number of angular Fourier coefficients in the final trace does not bound the cost of that interpolation.

One may decrease the constant in the linear window by changing the fixed old differential. Choose an algebraic differential $\eta_o$ on $X_o$ with its only poles simple at $x_0,c_0$ and residues $1,-1$ there. Such a differential exists by the residue exact sequence and Serre duality; spread it integrally after the fixed old exclusions. Now prescribe the two values and the other zeros only in $\pi^{-1}(x_0)$, and put $k'=3D_o+2$. The same calculation gives $\deg\omega_Y^{-1}(k'\pi^*c_0-\pi^*x_0)>2g_Y-2$. Write $\eta_o=-R(u)\,du/u$ at $c_0$, where $u=z^n$ is the old parameter and $R(0)=1$. With a corresponding lift $b'_n$ the formula becomes $2W=n\operatorname{Tr}\operatorname{CT}_z(b'_n\mathcal A R(z^n))\pmod m$; the coefficients in (2) are unchanged. Its pointwise pole cap is at least $(D_o+1)n$ by the same zero count. Both versions evaluate the same original marked quantity.
