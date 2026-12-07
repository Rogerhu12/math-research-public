# The secondary cup and the punctured-curve transfer for the moving angles

We compute the rational second coefficient of the [two signed global elliptic units](2026-12-07-the-two-original-signed-elliptic-units-and-a-fixed-quadratic-bockstein.md) as a triple Massey product with zero indeterminacy. A separate finite-level identity transfers the complete angular symbol on a Gaussian Weil fibre to a class on the punctured elliptic curve.

## The canonical secondary class

Keep either pair $(K,A,E,F,\eta)$ of the [signed-cup note](2026-12-07-the-two-original-signed-elliptic-units-and-a-fixed-quadratic-bockstein.md) and its [Gaussian companion](2026-12-07-a-nonzero-ordered-gaussian-elliptic-unit-boundary-on-the-same-tensor.md). Thus $K$ is imaginary quadratic of class number one, $p$ is a sufficiently large good inert prime, $p$ splits in $F/K$, and the two rational curves are quadratic twists over $K$. Use the original compatible signed classes on the anticyclotomic tower. The curve $A$ has analytic rank one and $E$ has at least two independent rational points. Write $V_A,V_E$ for the chosen one-dimensional CM factors over $\Phi=K_p$, and pair $V_A$ with $V_E^\vee(1)$ into $D=\Phi(1)\eta$. Put $G=G_{K,S}$, $t=\gamma-1$, and $\ell(g)=\log_\gamma(g|_{K_\infty})\in\mathbf Z_p$.

The global elliptic-unit class of $E$ is divisible by $t$. Indeed the argument of [the global power test, (4)](2026-12-07-the-full-second-anticyclotomic-elliptic-unit-at-every-integral-depth.md) only needs the usual base Selmer corank to be at least two. The independent rational points remain independent over the CM field: apply complex conjugation to a CM-linear relation and separate its two rational components. The local finite condition has CM dimension one. Restriction injects the base strict Selmer group into the invariant infinite-level strict group, since the residual CM inertia character is nontrivial. [Agboola–Howard, Proposition 3.3](https://web.math.ucsb.edu/~agboola/papers/bisi_mrl_2005.pdf) equates the characteristic ideals of the strict dual and the relaxed rank-one module modulo the elliptic-unit submodule. Its localization at $(t)$ gives the asserted divisibility for every individual smoothing. In the normalized elliptic-unit convention a fixed rational smoothing prime $r$ prime to $6pf$ changes the class by a factor whose augmentation is $r^2$ minus a Frobenius character of complex absolute value $r$, invertible in the rational completed local ring at $t=0$. Complex conjugation changes $t$ to $-t/(1+t)$, preserving divisibility. All divisions in this section can be made in the rational completed local ring. Put $z_E=tZ$. The base class $B_0=Z|_{t=0}$ is strict, since the actual signed localization of $z_E$ has order at least two. Its localizations away from $p$ vanish as well. Put $A_0=\widetilde z_A|_{t=0}$ with the same complex-conjugate orientation as in the signed cup. Its localization at $p$ is finite and nonzero by [Burungale–Kobayashi–Ota, Theorems 1.1 and 1.2, Prop. 3.1 and (3.14)](https://doi.org/10.1017/S147474802300021X). Nonzero fixed smoothing factors may be retained throughout.

Represent $\widetilde z_A$ by the Iwasawa cocycle $A(t)$ with scalar action $(1+t)^{-\ell(g)}$, and $\iota Z$ by $B(t)$ with scalar action $(1+t)^{\ell(g)}$. The cup with coefficient multiplication has trivial action on the resulting group-ring variable. At each finite level its coefficient at $[\sigma]$ is $\operatorname{Cor}(\widetilde z_{A,n}\cup\sigma Z_n)$. Indeed restrict the two Shapiro modules to the layer. At index $[h]$ in the inverse-action module the restricted component is $h^{-1}\widetilde z_{A,n}$, and at index $[(h')^{-1}]$ in the direct-action module it is $(h')^{-1}Z_n$. In the product the index $h/h'=\sigma$ selects $h^{-1}(\widetilde z_{A,n}\cup\sigma Z_n)$; summing over the cosets gives the restriction of the displayed corestriction. Restriction is injective for rational coefficients at each finite level by restriction–corestriction, and the integral Shapiro formula itself is the coset transfer. This fixes the orientation of the completed pairing:
$$
             \mathcal C=\iota(t)[A(t)\smile B(t)].
$$

Use inhomogeneous cochains with $df(g,h)=g f(h)-f(gh)+f(g)$. Write $A=A_0+t A_1$ and $B=B_0+t B_1$ to first order. The cocycle conditions give
$$
      dA_1=\ell\smile A_0,\qquad dB_1=-\ell\smile B_0.
$$
For the pointwise correction $\widehat A_1(g)=A_1(g)+\ell(g)A_0(g)$ one gets $d\widehat A_1=-A_0\smile\ell$. In the cup formula the action on the second argument contributes $\ell(g) A_0(g)\otimes gB_0(h)$ at first order. The full coefficient is therefore
$$
       M=\widehat A_1\smile B_0+A_0\smile B_1.                       \tag{1}
$$
Its differential is zero by the cup rule. Also $[A_0\smile B_0]=0$: its localization vanishes at every place and the localization on $H^2(G,D)$ is injective. For the latter assertion restrict to $F$, take the $\eta$-part, apply the Kummer sequence and finiteness of the fixed $S$-class group, and use Brauer–Hasse–Noether. Since $\iota(t)=-t+t^2+O(t^3)$,
$$
                         [t^2]\mathcal C=-[M].                         \tag{2}
$$
Locally if $B_0=du$, subtract $d_{(1+t)^{\ell}}u$ from $B(t)$. Then (2) at $p$ is $-[A_0\smile B'_1]$, where $B'_1(g)=B_1(g)-\ell(g)g u$. In particular a choice of mere local primitive without its first-order correction need not compute (2).

In fact the Massey set for $(A_0,\ell,B_0)$ with the convention (1) is a singleton. Its indeterminacy consists of the sums of $H^1(G,V_A)\smile B_0$ and $A_0\smile H^1(G,V_E^\vee(1))$. The first is zero by strictness and global injectivity just used. For the second take any $y\in H^1(G,V_E^\vee(1))$ and the Kummer class of a nontorsion rational point of $E$ in $H^1(G,V_E)$. The sum of the local invariants of their cup in the untwisted $\Phi(1)$ is zero. Outside $p$ the $H^1$ groups vanish, by potential good reduction, weight one and the local Euler characteristic. Since there is only one $p$-place of $K$, the two classes annihilate each other at $p$. The first generates the one-dimensional Bloch–Kato finite line there (its elliptic logarithm is nonzero). The orthogonal complement is precisely the dual finite line by local Tate duality. Thus $y$ is locally finite. At $p$ the actual quadratic isomorphism of the two curves identifies their finite conditions, so $A_0\smile y$ has zero local invariant as well. Global injectivity in the twisted target now gives zero. This proves the assertion about all defining systems, including ones unrelated to the Iwasawa lifts.

Consequently vanishing of the actual strict class $B_0$ forces (2) to vanish, since for $B_0=0$ one may choose a zero primitive in this singleton. For a nonzero $B_0$ the two original lifts give an exact cohomological formula, but its value need not follow from the dimension of the target line.

## The complete finite-angle trace on the punctured curve

Here work on the Gaussian $C:y^2=x^3-x$. Set $F_1=U_A$, $F_2=U_E$ as in the [ordered-boundary construction](2026-12-07-a-nonzero-ordered-gaussian-elliptic-unit-boundary-on-the-same-tensor.md); throughout this section resolve their coefficient-valued formal products on integral coordinates and extend bilinearly. Their divisors are disjoint, away from $O$, and supported on old torsion of order dividing $7\cdot11\cdot340$. Let $N=p^m$, $\zeta$ primitive in $\mu_N$, and $\mathcal F_\zeta$ be the full set of primitive $Y\in C[N]$ with $e_N(Y,iY)=\zeta$ in a fixed orientation. Work over a field of definition $k$ of the tame rows and $\zeta$. Opposite points occur in pairs, so the monic polynomial
$$
             f_\zeta(X)=\prod_{\{\pm Y\}\subset\mathcal F_\zeta}
                         (X-x(Y))
$$
has divisor $\sum_{Y\in\mathcal F_\zeta}[Y]-|\mathcal F_\zeta|[O]$ when evaluated at $X=x$. Sums with transfers below use one term per closed point.

Let $w_\xi$ be the weights of a nontrivial angular character on a finite group of CM rotations modulo $N$, with $\sum w_\xi=0$. Choose $\kappa_\xi\in\mathbf Z[i]$ congruent to $\xi$ modulo $N$ and to $1$ modulo $7\cdot11\cdot340$. These endomorphisms fix each old marked point and are automorphisms on $C[N]$. Finite pushforward on Milnor $K_2$ gives the following rational-function-field class:
$$
 X_\zeta=\sum_\xi w_\xi[\kappa_\xi]_*\{f_\zeta(x),F_1\}.
$$
For an admissible divisor $D$ write $X(D)$ for the sum of its specialized symbols with their multiplicities and residue-field transfers. Then
$$
 \sum_\xi w_\xi\sum_{Y\in\mathcal F_\zeta}^{\rm closed}
   \operatorname{Cor}_{k(Y)/k}\{F_1(Y),F_2([\kappa_\xi]Y)\}
                    =-X_\zeta(\operatorname{div}F_2).                  \tag{3}
$$
Apply the residue reciprocity law for the triple $\{f_\zeta(x),F_1,[\kappa_\xi]^*F_2\}$. The first term gives the sum on the left and an $O$ term independent of $\xi$. At each point in $\operatorname{div}F_1$ the symbol of $f_\zeta$ and $[\kappa_\xi]^*F_2$ is again independent of $\xi$, since all old points are fixed. Both contributions drop out in the sum over $w_\xi$. Finally the residue at the pullback of $\operatorname{div}F_2$ is the sum of the transferred specializations of $\{f_\zeta,F_1\}$ there. Compatibility with finite pushforward gives the right side with the displayed sign. The supports in this computation are disjoint as $p$ is prime to the old level, the original tame divisors are disjoint and the rotations fix all their marks.

The total residues of $X_\zeta$ away from primitive $N$-torsion vanish. Indeed the old and $O$ residues of each summand are unchanged by $[\kappa_\xi]_*$. At a primitive point $Q$ the residue of the $\xi$-summand is supported on $[\kappa_\xi]\mathcal F_\zeta$, equivalently $e_N(Q,iQ)=\zeta^{\mathrm N\kappa_\xi}$. It depends only on $F_1([\kappa_\xi]^{-1}Q)$ and the common tame-symbol orientation. Hence changing CRT lifts changes $X_\zeta$ by an unramified class on $C$. For any such class $X$, its evaluation on $\operatorname{div}F_2$ vanishes by reciprocity for $\{F_2\}\cdot X$. Thus (3) canonically depends on the punctured-curve class modulo unramified classes. These pushforwards and their residue compatibilities are those of [Rost, *Chow groups with coefficients*, §§1–2](https://www.math-bielefeld.de/~rost/chow.html).

Formula (3) retains all independently weighted argument values on the moving finite fibre. Formula (2) uses the strict derived global elliptic-unit class and the deformation direction. Identifying the tower of transferred classes in (3), after the genuine Coates–Wiles twists, with a defining system for (1) would require matching the signed localizations, norms and the order of the augmentation derivative. No nonzero global value of (2) has been extracted by (3).

## A same-curve compact-support identity for the native second coefficient

Write $V=V_E^\vee(1)$. Choose the place of $F$ above $p$ used to trivialize $\eta$. Transport $A_0$ locally to the dual $V_E$ under the actual isomorphism of curves, and choose a nontorsion rational point $P$ of $E$. Its Kummer class in $V_E$ has nonzero localization generating the finite $\Phi$-line. Write $\operatorname{loc}_p A_0=\lambda_p\operatorname{loc}_p P$ under that identification; $\lambda_p\in\Phi^\times$.

Use compactly supported cochains with differential $d_c(b,u)=(db,\operatorname{loc}b-du)$. The strict $B_0$ has a unique compact-support lift $\widetilde B_0$ since $H^0(K_v,V)=0$ at every finite place and the rational Tate complex at a complex place is zero. At each finite $v\in S$ choose $u_v$ with $du_v=B_{0,v}$. The compact Bockstein $\beta^c_\ell$ is the connecting map for multiplication by $t$ on the deformation with scalar action $(1+t)^{\ell(g)}$ modulo $t^2$. Lift the cocycle to $(B(t),(u_v))$. Its differential divided by $t$ gives
$$
 \beta^c_\ell\widetilde B_0
       =[(0,(B'_{1,v})_v)]\in H_c^2(G,V),\qquad
 B'_{1,v}(g)=B_{1,v}(g)-\ell(g)g u_v.                               \tag{4}
$$
The global coordinate is zero because $B(t)$ is the actual lift. For the ordinary degree-one cocycle of $P$, the cup into the compact-support cone has local component $-\operatorname{loc}_v P\smile B'_{1,v}$, as follows directly from the differential $d_c$ and the product rule. Use $\operatorname{inv}_c(0,(b_v))=\sum_v\operatorname{inv}_v b_v$ for the top compact-support invariant. No finite place other than $p$ contributes, since $H^1(K_v,V)=0$ there. Comparing with (2) proves
$$
 \operatorname{inv}_p\operatorname{loc}_p[t^2]\mathcal C=
       \lambda_p\,\operatorname{inv}_c\bigl(P\smile
                        \beta^c_\ell\widetilde B_0\bigr).              \tag{5}
$$
Thus the original two-curve cup has a same-curve relaxed/strict Bockstein height. Formula (5) defines the pairing directly on cochains, independently of any choice of a de Rham splitting or local signs for geometric heights. A simultaneous reversal of the compact-support invariant and boundary convention changes their two signs together.

The point subspace already contains $B_0$ without a finiteness hypothesis. To see this, let $P,Q$ be the two independent rational points, mapped now into $V$ via polarization with its CM conjugation. If $B_0\ne0$ then $z_E\notin t^2$ in the relaxed global module. The strict main-conjecture bound $\operatorname{ord}_t z_E\ge s_K-1$ above gives $s_K=2$, where $s_K$ is the CM dimension of the usual Selmer space over $K$. Thus this space is spanned by the two Kummer classes, and its strict subspace is their localization kernel. If $B_0=0$ the same containment holds directly. Writing $l_P,l_Q$ for the images of the two points in the same one-dimensional local finite line in any basis, one therefore has $B_0=c_p(l_P Q-l_Q P)$ for a unique $c_p\in\Phi$. Formula (5) retains this scalar. The fixed-unit boundary alone does not evaluate it.
