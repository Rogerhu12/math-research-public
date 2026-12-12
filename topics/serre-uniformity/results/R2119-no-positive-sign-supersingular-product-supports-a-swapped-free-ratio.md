# Positive-sign supersingular products cannot support a swapped free ratio

Use the notation of the [supersingular bound on the free orbit](R2119-a-half-level-bound-at-every-supersingular-product-with-unequal-swapped-valuations.md). Assume $q>3$, $q\ne p$, potential good supersingular reduction, and $r\ge5$. Work at a fixed geometric place where the marked free pair has unequal valuation and the geometric principal polarization is a product. The sign refers to a chosen lift of arithmetic Frobenius as in §0 of that bound.

**Theorem (proved).** Every lift of arithmetic Frobenius has negative sign. For each such lift there must be a Frobenius-fixed elliptic projection with rationally independent binary row. In particular $K$ is unramified and inert at $q$, and each lift of Frobenius acts on $E[2]$ by a transposition.

## 1. Two binary axes and a pair exchanged by Frobenius

Suppose Frobenius exchanges two of three factors and the projection onto the remaining factor has dependent binary row $f=(w_1g,w_2g,h)$. As usual write $d=\deg g$ odd, $m=\deg h=n-dL$, $\beta=g^*h$, and $\mathcal O=\operatorname{End}(E)\cap\mathbf Q(\beta)$. The equal vertical degrees of the other two factors give $m$ even. Thus $w_2$ is even, $w_1$ odd, and $h$ zero on $E[2]$. Write $R=\mathcal O/2\mathcal O$ and $S$ for the last-two swap. By §1 of the [ordinary free-orbit calculation](R2119-unequal-swapped-theta-valuations-on-ordinary-products.md) applied in $\mathbf Q(\beta)$ the fixed plane $P$ at two has a generator $(1,y,\bar y)$ in $R^3$.

In all cases $y=\bar y$ and $y$ is the sum of $(d-1)/2\bmod2$ and a square-zero element. For even discriminant this is formula (2) of that calculation. For odd discriminant $\beta$ is an even multiple of $\sqrt{\operatorname{disc}\mathcal O}$ since its norm is even. Thus $\beta/2$ reduces to a scalar, and the same calculation gives $y=(d-1)/2\bmod 2$. Explicitly in either case the intermediate row after dividing by the two-graph and normalizing by $g$ is $(1,s,s)$ with $s=w_2/2+\beta/2\bmod2$. The resulting dot-product row is $(1,y,y)$ with $y=s+(c+1)/2+1$. Reducing $n=dL+m$ modulo eight yields $w_2/2+\operatorname{Norm}(\beta/2)=(1-dc)/2\bmod2$. This gives the assertion because the reduction of $\beta/2$ differs from its norm by a square-zero element.

Write $T$ for the action on $V=E[2]$. If the sign is positive, $T$ is nonidentity because a trivial action cannot exchange two planes. For negative sign a trivial $T$ would give the pure swap, incompatible with the unequal valuations. As $\Pi^2=-q$, $T$ is a transposition with fixed nonzero point $N$. On $V^3$ the action $G_0$ is simultaneous $T$, followed by $S$ exactly in the negative case. The characteristic vector $k_0$ of this involution is specified by
$$
      \langle x,G_0 x\rangle=\langle x,k_0\rangle .
$$
It equals $(N,N,N)$ for positive sign and $(N,0,0)$ for negative sign. This follows on $V$ from $\langle v,Tv\rangle=\langle v,N\rangle$, and in the negative case the two exchanged contributions cancel. It belongs to $P$ because on the sum of the exchanged planes the two contributions to this pairing again cancel. Therefore $yN=N$ in the positive case and $yN=0$ in the negative case. The square-zero description just proved gives respectively
$$
                   d\equiv3\pmod4,\qquad d\equiv1\pmod4.
$$

Now consider the first dot-product axis for positive sign and the diagonal multiplicity axis for negative sign. Both lift to binary columns $(1,z,0)^t$ in the original source coordinates. To verify this, write $j=(c+1)/2$ and use the intermediate pairing of §1 of the ordinary calculation. Its characteristic vector is $(1,j+b,j+b)$ modulo two, hence maps to the diagonal in the dot-product basis. The span of $(0,1,1)$ is the image of $S-1$, so this vector is unchanged by the basis change. Consequently the desired choice of $z$ has parity $j+b+1$ for the first axis and $j+b$ for the diagonal. Using $ac-2pb^2=1$ the degree of the polarization on this lifted column is
$$
           a+2nbz+nc z^2\equiv a+2z\equiv
                  \begin{cases}1&\text{positive sign},\\3&\text{negative sign}\end{cases}
                                                   \pmod4 .
$$
Projection onto the fixed factor has degree $d(w_1+zw_2)^2\equiv d\pmod4$. The two other projection degrees are equal because the binary column is Frobenius-equivariant in the isogeny coordinates. Each is therefore odd. In particular all three projections on this chosen axis are isomorphisms at two.

In the dot-product labeling let $Q_x=Q_0+\langle x,\cdot\rangle$, and denote by $Q_\xi$ the unique refinement odd on all three factor planes. Its restriction to the chosen axis is odd since it is a sum of three odd forms under isomorphisms of binary symplectic planes. The base $Q_0$ is also odd there. Thus $\xi_1=0$ in the positive case and $\xi_1+\xi_2+\xi_3=0$ in the negative case. On the fixed plane $P=\{(v,yv,yv)\}$ the base $Q_0$ is odd as well. Therefore $\xi$ is orthogonal to $P$.

For positive sign, Frobenius invariance of $\xi$ shows that $\xi_2,\xi_3$ belong to $\{0,N\}$. Orthogonality to $P$ gives $\bar y(\xi_2+\xi_3)=0$. Here $y$ is a unit, so $\xi_2=\xi_3$. For negative sign, $G_0\xi=\xi$ gives $\xi=(sN,v,Tv)$. Since $yN=0$, orthogonality to $P$ gives $sN=\bar y(v+Tv)=0$. Again $\xi_2=\xi_3$ by the diagonal sum. In either case $S$ fixes every vector of $\xi+P$.

The three vanishing even marks odd on the two exchanged planes and even on $P$ are precisely $\xi+P^\times$, so none is free. All other vanishing free marks are odd on $P$, a swap-stable condition since $S$ fixes $P$ pointwise and preserves $Q_0$. The Frobenius symmetry of the normal direction in §3 of the supersingular bound gives identical valuations for these six theta-nulls. Thus no exchanged triple with a dependent fixed row supports the ratio.

## 2. A mixed obstruction for three elliptic factors

Here is a deformation calculation valid in either residue type with $q\nmid 2p$. Suppose the special first row is
$$
       f=(ew_1,ew_2,h),\qquad m=\deg h=n-e^2L,
$$
after identifying its target with $E$. Assume the other two factors have vertical degrees $m'=(n-m)/2=e^2 L/2$, and that $q\nmid L$. All six theta-nulls odd on the first factor and one other then have the same valuation.

Work on a fine level chart as in §3 of the supersingular bound. Let $\mathcal R$ be the complete local base after good reduction and all identifications, $\varpi$ a uniformizer, $R_i=\mathcal R/(\varpi^i)$. Take $\nu$ to be the least valuation of the ideal of the chart keeping the first factor separate, using integral uniformizer valuations. The generic threefold is indecomposable, so $\nu$ is finite and positive. At $R_\nu$ the threefold is a polarized product of a lifted elliptic factor $D_\nu$ and a lifted surface $B_\nu$. The projection $\rho_\nu$ composed with the graph isogeny has row $(w_1 g_\nu,w_2g_\nu,h_\nu)$ by rigidity of homomorphisms and Bézout, with $g_\nu$ reducing to $[e]$. The normal vector of the actual deformation across $R_{\nu+1}\to R_\nu$ is nonzero and lies in the two-dimensional mixed component. Write $I=(\varpi^\nu)/(\varpi^{\nu+1})$.

The following description of the mixed component is useful. Choose any lift $D'$ of $D_\nu$ to $R_{\nu+1}$. The obstruction to lifting $\rho_\nu$ into $D'$ lies in
$$
             H^1(A_k,\mathcal O)\otimes\operatorname{Lie}(D_k)\otimes I .
$$
Its restriction to $H^1(B_k,\mathcal O)$ is precisely the mixed normal vector under the principal pairing, up to sign. This follows directly by comparison with the lift $D'\times B'$ for any polarized lift $B'$ of $B_\nu$, which exists by smoothness. The difference of the two source lifts is a Kodaira–Spencer class in $H^1(A_k,T_{A_k})\otimes I$, symmetric under polarization. Applying $d\rho$ to its tangent factor gives the stated obstruction since projection extends on the comparison lift. Its restriction to $H^1(B_k,\mathcal O)$ extracts the mixed summand. In Čech terms, local identifications of the two lifts reducing to the given identification modulo $I$ differ on overlaps by vector fields with coefficients in $I$. Composing with the lifted projection gives local lifts whose differences are these same fields followed by $d\rho$. For any morphism the obstruction so computed is additive under addition of target-valued maps and pulls back under lifted source maps. This argument concerns lifting maps of smooth schemes, which suffices for the displayed obstruction.

If $q\nmid e$, choose $D'$ so $g_\nu$ lifts as an isogeny. If $q\mid e$, then $q\nmid m$ and choose $D'$ so $h_\nu$ lifts. Both choices are possible by lifting the finite étale kernel in the given elliptic source and taking its quotient. Pull the obstruction back by the graph isogeny $\pi$, which is prime to $q$. In the first case the pullback is the obstruction of $h_\nu$ in the third component alone. In the second case it is the obstruction of $g_\nu$ multiplied by $(w_1,w_2,0)$. The single elliptic obstruction in either case is nonzero because the mixed component is nonzero.

For $j=2,3$ let the special projection row be $(f_{j,b},h_j)$ with binary row $f_{j,b}$. To restrict the obstruction to the $j$th elliptic factor, compose in the special fibre with its inclusion, represented in the source by $G^{-1}(f_{j,b},h_j)^*$. These rational maps have denominators dividing $n$, a unit at $q$. In the first case the relevant elliptic map is $h_j^*/n$ of numerator degree $m'$, a $q$-unit. In the second it is
$$
             w^t\operatorname{adj}(M)f_{j,b}^*/n
                      =-h h_j^*/(en)
$$
by orthogonality. After clearing $n$ this is an integral morphism of degree $m m'/e^2=m L/2$, also a $q$-unit. In either case pullback on $H^1(\mathcal O)$ is an isomorphism on both elliptic components. Thus the normal vector has two nonzero components, and all six indicated theta-nulls have identical order by the mixed derivative formula.

## 3. Conclusion for the two signs

Suppose the sign is positive. The split part of the [Frobenius-fixed supersingular test](R2119-frobenius-fixed-projections-and-the-supersingular-product-test.md) gives a dependent fixed projector. If two others are exchanged, §1 applies. Otherwise all projectors lie in the single field $\mathbf Q(\Pi)$ and the conjugation involution preserves them. Apply the ordinary free-mark computation with $\mathcal O=\mathcal O_\Pi$. A free zero requires even discriminant, so $\operatorname{disc}\mathcal O_\Pi=-4q$. In particular $\Pi$ acts nontrivially on $E[2]$, since otherwise $(1+\Pi)/2$ would be integral. The $1+2$ case is impossible by uniqueness of the exceptional mark in the normal derivative argument, which requires a trivial decomposition group on the marks.

On a triple, the same computation shows that the involution exchanges two factors and the fixed row has the form in §2 with $m=4q k^2$. Thus $q\nmid eL$ by $n=e^2L+m$. All free zeros are swap-stable and occur in the two groups involving the fixed plane. Section 2 gives equal valuation, as required.

For negative sign, if all fixed projections are dependent, then §1 excludes a Frobenius-exchanged pair. The case $1+2$ was excluded by §1 of the supersingular bound. If all three projections are fixed and dependent the common-field argument in §2 there shows that no free marks vanish, without any condition on $q$. Thus an independent fixed projection is necessary. Finally if there were both signs of lifts the positive case would apply, so the sign is unramified with negative Frobenius. The action on $E[2]$ must be nontrivial for every lift to avoid the pure swap.
