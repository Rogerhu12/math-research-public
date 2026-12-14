# R3864 — An integral polar projection on the full ordinary deck and unit rank-zero Kummer factors on both original point fibers

**已证明（本文明确陈述的中间结论），主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-an-integral-polar-projection-on-the-full-ordinary-deck-and-unit-rank-zero-kummer-factors-on-both-original-point-fibers.md)。以下保留全部证明正文。

# An integral polar projection on the full ordinary deck and unit rank-zero Kummer factors on both original point fibers

Use $f=90$, $\mathcal O=\mathbf Z[\omega]$, $\alpha=\pi^a$, $\beta=\bar\pi^a$, $n=p^a$, $N=fq$ and $\varphi=[N\beta]$ for the [ordinary Poincaré family](../notes/2026-12-14-the-original-angular-trace-and-both-true-point-kummer-rows-in-one-ordinary-poincare-family-with-unit-trace-factor.md). At the designated place $\pi$ the group $E[\varphi]$ is finite étale: $p\nmid fq$ and $[\beta]$ has unit differential. Split the marks after unramified base change as $E[f]\oplus H$, $H=E[q]\oplus E[\beta]$. Retain the pole convention $T_t=\Omega t/f$. For a residue character $\eta$ of the old units and $h\in H$ write
$$
 F_{\eta,h}(z,v)=\sum_{t\in U_f}\eta(t) k_{h-T_t}(z,v),
 \qquad \mathcal L_v=\mathcal P_{[N\alpha]v}.
$$
A section is measured in the invariant differential and in the $\varphi$-frame for the bundle. Write $A,B,G$ for the rows $\eta_1=\bar\epsilon_{5625}$, $\eta_2=\bar\epsilon_{32400}$ and $\chi=\bar\epsilon_{225}$. Write $\rho=\eta_1\eta_2/\chi=\bar\epsilon_{810000}$. All coordinates in this construction are on the actual common old curve.

## The residue projector without growing interpolation denominators

At the pole $T_t-h$ the fiber of $\mathcal L_v$ is canonically the fiber $\mathcal P_{0,v}$ by $\varphi(T_t-h)=0$. In this frame the residue of $k_{h-T_t}$ is one. This follows by translating the residue of the Kronecker section at its origin via the actual horizontal deck identity. At a double pole, use the invariant differential and obtain a first-order local frame by translating one and the same rigidified first-order frame at zero in the presentation $(\varphi\times1)^*\mathcal P$. On the collection of poles belonging to one $h$ put
$$
 c_h=\frac1{|U_f|}\sum_t\bar\chi(t)\operatorname{res}_{T_t-h}(F\,dz).
$$
A change of the chosen first-order frame, with the rigidification at the pole fixed, adds to this expression the same scalar times the $\chi$-projection of the double-pole coefficients. Thus $c_h$ is intrinsic whenever those latter coefficients have zero $\chi$-projection. This includes all simple-pole inputs and all products $A_{h_1}B_{h_2}$ below: a double pole is possible only when $h_1=h_2$, and then its leading old average is $\sum_t\rho(t)=0$. Frames for the product line may be chosen as tensor products of the frames used on its two factors.

Output $\sum_{h\in H}c_h G_h(z,v)$ in the appropriate Poincaré line. This is idempotent on the target simple-pole rows, since their sets are disjoint and each has residues $\chi(t)$. At $v=0$ it recovers the original simple-pole isogeny projector on the initial old space, including its choice of the zero constant component. It extends the actual linear map on that space by a geometric residue formula. It imposes no assertion that a fixed Lagrange polynomial in $T_\gamma$ is a projector on the enlarged space. For example on the central fiber a trace $T_l$ with $l$ prime to the modulus transports a simple residue by $l$, its old label by $t\mapsto lt$ and its new label by $h\mapsto lh$. Thus the simple-pole action on the selected rows is $l\chi(l)^{-1}$ together with this permutation, exactly as for the reconstructed functions. No condition $l\equiv1\bmod p^a$ has been imposed. All residue extractions on the étale pole sections use integral local coordinates on the good model, with a unit differential. The denominator $|U_f|$ is fixed. Consequently the operation has no additional study-prime denominator whenever the input and the indicated target sections are regular over the base away from their horizontal poles. The regular central rows and the nonzero special fibers in the unit assertion below satisfy this condition.

## Exact operation on the two rank-zero fibers

Use the canonical biextension product $\mathcal L_{v_1}\otimes\mathcal L_{v_2}=\mathcal L_{v_1+v_2}$. The actual formula is
$$
 \Pi\big(A_{h_1}(z,v_1) B_{h_2}(z,v_2)\big)
     =\mathcal K_{h_1-h_2}(v_1)\,G_{h_2}(z,v_1+v_2).                  \tag{1}
$$
To describe the scalar, extend old characters by zero off the units. Put
$$
  C_y=|U_f|^{-1}\sum_{t\bmod f}\bar\chi(t)\eta_2(t)\eta_1(t+y),
  \qquad
  \mathcal K_h(v)=\sum_{y\bmod f} C_y\, k_{h-T_y}(0,v).                \tag{2}
$$
Every term in (2) is evaluated in the canonical fiber at $z=0$. One has $C_0=0$, and for $h=0$ that index is omitted. To prove (1), on the pole set of the second row take its residue $\eta_2(t)$ and evaluate the first row there. Horizontal deck translations compose without any multiplier among themselves. In the rigidification at $T_t-h_2$ this evaluation is $\sum_s\eta_1(s) k_{h_1-h_2+T_t-T_s}(0,v_1)$. The projected coefficient is exactly (2). At the pole set of the first row the reversed old convolution is identically zero: at the prime over three the character $\eta_1/\chi$ is invariant on the last additive lifts of the length-four local ring whereas $\eta_2$ averages to zero there. This is the genuine [moving rank-zero addition formula](../notes/2026-12-14-a-moving-addition-formula-for-the-two-rank-zero-cm-sources-and-the-complete-differential-product-module-of-the-original-rank-two-function.md), applied to the finite old coefficients before evaluating any elliptic function. If $h_1=h_2$, the two regular-part contributions have the same formulas: the terms with identical old labels have coefficient sum $\sum_t\rho(t)=0$ and their common regular parts cancel. This proves (1) including the coincident locus. The identity is meromorphic in $v_1,v_2$; the rows extend regularly to the central fiber by cancellation of their common simple pole.

Under vertical deck shifts $v_i\mapsto v_i+U_i$ with $U_i\in E[\alpha]$ the two input phases are $\langle h_1,[N]U_1\rangle_\beta\langle h_2,[N]U_2\rangle_\beta$, reading the $\beta$-components of $h_i$. The output factors in (1) have phases $\langle h_1-h_2,[N]U_1\rangle_\beta$ and $\langle h_2,[N](U_1+U_2)\rangle_\beta$. Their product is the input phase exactly. This is covariance under the integral change of the two deck coordinates and their dual coordinates. It is not an assertion that two independently displaced arguments undergo the same translation.

In particular put $v_2=-v_1$ and $[\alpha]v_1=P_i$ for either original rational point. The two sources are now sections of the true mutually dual bundles $\mathcal P_{\pm[N]P_i}$, and their product is an elliptic function. The original factor on the right of (1) is **already at its central fiber**, namely $G_{225}(z+h_2)$. Choose $h_2=X_x+T$, $h_1=X_x+T+h$ with fixed $h\in E[\beta]$. At $z=0$, summing against any genuine rational norm angle of $x$ and then over $T\in E[\beta]$ gives $\mathcal K_h(v_1)$ times the entire calibrated central trace from the Poincaré-family formula. In particular it gives $\mathcal K_h(v_1)$ times the actual quadratic reading after its specified unit calibrations. No multiplication of separate scalar rank-zero $L$-values is used here.

## Almost every mark is simultaneously a unit on the original point fibers

There is an absolute constant $d\le f^2$ such that for every sufficiently large split study prime, every $a\ge1$, every good prime $q$ with $n\mid q-1$, and each $[\alpha]v_i=P_i$, at most $d$ of the $n$ values $\mathcal K_h(v_i)$, $h\in E[\beta]$, fail to be local units at a chosen place above $\pi$. In particular one can use the same primitive $h$ at both points for all sufficiently large $p$ and at any depth. In that case the scalar in (1) is itself a true Kummer eigenvector with the full primitive character of the point on the marking-fixing subgroup.

For the proof view
$$
      \mathcal H(z,v)=\sum_{y\bmod f} C_y k_{-T_y}(z,v)
$$
as a section in $z$, with at most $d=\#\{y:C_y\ne0\}$ fixed old simple poles. The old calculation shows it has a genuine residue at every primitive $90$ mark: the primitive $45$-level function in that calculation is regular there, and its two-isogeny term has a nonzero simple residue. Equivalently use its explicit finite convolution (5)–(6) there. These are fixed nonzero algebraic residues, hence units outside fixed primes. For each sufficiently large $p$, the reductions of $[f]P_i$ are nonzero. Since both $p,q$ are odd and $p\mid q-1$, $q\ge 2p+1>\#E(\mathbf F_p)$ by Hasse for large $p$. Thus the reduction of $[N]P_i$ is also nonzero. The meromorphic Kronecker section has good integral reduction at that value of its second coordinate, with its simple first-coordinate pole and unit residue. Pullback and the canonical biextension isomorphisms preserve the integral frames, also over the field of $v_i$ if it is ramified. Consequently $\mathcal H(z,v_i)$ reduces to a nonzero section of a degree-zero line bundle with at most $d$ simple poles and hence at most $d$ geometric zeros. In the above horizontal trivialization $\mathcal K_h(v_i)$ is precisely the transported value of $\mathcal H(h,v_i)$. The $n$ points of $E[\beta]$ have distinct reductions, and none meets the pole support: its old component is zero, whereas $C_0=0$. Thus all but the claimed $d$ values are units. There are $n-n/p$ primitive choices; excluding the two sets of size at most $d$ suffices for the same $h$. The deck identity on (2) gives its stated Kummer character. No estimate on the total conductor-degree of the unprojected product has been used.

For $h=0$ there is also an old-only specialization: since each label in (2) is killed by $f$, the $\varphi$-frame descends from the $[f]$-frame by $v\mapsto[q\alpha]v$. Hence $\mathcal K_0(v_i)$ is one fixed old elliptic function evaluated at $[q]P_i$. In the central fiber $\mathcal K_0(0)=C\ne0$ is the rank-zero Jacobi constant. The unit assertion above avoids placing any uniform restriction on that one mark.

The comparison in (1) therefore keeps the genuine non-torsion point action and is integral even in the same fiber where the entire original angular table reappears. Its consequence for the original leading coefficient is still a product by that leading coefficient. In coordinates the central input to the second factor is $v_1+v_2=0$; the entire residual point eigencharacter in this specialization is carried by $\mathcal K_{h_1-h_2}$. Establishing that the native quadratic functional is nonzero for infinitely many distinct study primes would require a further estimate on the projected two-source reading that does not already contain the same original factor.
