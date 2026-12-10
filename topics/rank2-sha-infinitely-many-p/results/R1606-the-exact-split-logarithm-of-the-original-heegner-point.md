# R1606 — The exact split logarithm of the original Heegner point

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-split-serre-tate-logarithm-of-the-tame-heegner-point-and-its-exact-local-index-on-the-original-curve.md)。以下保留全部证明正文。

# The split Serre–Tate logarithm of the tame Heegner point and its exact local index on the original curve

Write $C=E_{225}, R=E_{5625}$ with $E_D:y^2=x^3+D$, and let $\psi_A$ denote the marked CM Hecke character of $A=C,R$. Work on the common indefinite quaternionic curve for $B=(-3,10)$ with the old test vectors of the [inert comparison](../notes/2026-12-10-the-same-divided-heegner-coefficient-at-every-sufficiently-large-inert-prime-on-a-common-quaternionic-curve.md). Let $\alpha_A$ be the old toric projection of the pullback of the Néron differential to this curve. Write
$$
 G_A(z)=\sum_{m\ge1}H_{A,m}z^m,\qquad dG_A=\alpha_A,\qquad G_A(0)=0
$$
in the common projective horizontal coordinate at the conductor-zero marked CM point. In particular $H_{C,1}=0$ and $H_{R,1}\ne0$ by the [fixed Waldspurger selections](../notes/2026-12-10-the-two-fixed-waldspurger-values-in-the-first-differential-of-the-actual-heegner-parametrizations.md). All finite covers, rational elliptic maps, choices of horizontal bases and denominators at the old primes are fixed before varying $p$.

Choose a sufficiently large ordinary split prime and the embedding in which $\psi_A$ is the connected Tate character. Write $u_A=[\psi_A/\psi_A^c\bmod p]$, $b_A=u_A^{-1}$. Take the actual finite-character point projected to the $u_A$-eigenspace on elliptic points, so that the coefficient in global cohomology is $\psi_A b_A$. Keep the old labels in this projector. Let $B_A$ be the finite quotient of the usual Bloch–Kato Selmer group of the rank-one form $\theta(\psi_A b_A)$, let $d_A$ be its length, and let $t_A$ denote the local index of a primitive global generator at the marked connected place. Here we give an integral comparison with this specific conductor-one point:
$$
 \begin{split}
 v_{\rm loc}(P_R)&=0,\\
 2v_{\rm loc}(P_C)&=d_C+2t_C,\qquad
 v_{\rm MW}(P_C)=d_C/2,\\
 \overline {H}_{C,p}\ne0
   &\ \Longleftrightarrow\ v_{\rm loc}(P_C)=1
   \ \Longleftrightarrow\ d_C+2t_C=2.                              \tag{1}
 \end{split}
$$
The local index is taken in the integral connected finite Kummer lattice with this actual tame character. The last condition implies $\mathrm{Sha}(C/\mathbf Q)[p^\infty]=0$ by the [ordinary residual-line comparison](../notes/2026-12-10-the-split-weight-two-companion-mordell-weil-logarithm-and-the-whole-finite-quotient-on-the-ordinary-katz-axis.md). As usual we discard a fixed finite set. It suffices throughout to take the split progression of that comparison. The same computation applies on any larger set on which its two tame companion conclusions hold. At an inert prime the corresponding member of this very same characteristic-zero sequence is $H_{C,p+2}$ by the inert comparison. The index in (1) uses a logarithm of the specific toric point, in addition to the index of a generator.

## The entire non-axis Hecke orbit

Over the completed unramified integers at $p$, frame the ordinary height-two Morita factor of the universal abelian surface at the canonical lift. The Serre–Tate parameter is $q$, with canonical value one. At the split CM source the connected-étale extension is split. Its $p+1$ lines consist of the connected line and the $p$ graphs over the étale line, with the graph of zero giving the other CM axis. The quotients by the graphs all reduce to the same quotient by the étale line. Their Serre–Tate parameters at that quotient satisfy $q^p=1$: pulling the target extension back along multiplication by $p$ on the étale part gives the split source extension. The class of the graph with connected coordinate $\zeta_p^a$ is $\zeta_p^{a}$ up to replacing the two framing generators, or changing the sign of $a$. This can also be seen by lifting an étale generator of order $p$ in the source: its image is the connected point prescribed by the graph, which is the Kummer description of the target extension class. The non-axis orbit is thus precisely $q=\zeta_p^a$, $a\in\mathbf F_p^\times$, with the multiplicative labeling, up to a common nonzero scalar in $a$. A nontrivial tame projector has no term on either axis. The split torus acts on the graphs by the ratio of its two entries. This identifies the character of inertia on their uniformizer with $\omega$, given by $a\mapsto[a]$. The matching old projection is determined integrally as well. The reference has one old choice with nonzero tangent. Combining it with the character on this uniformizer gives a nonzero first reduction, so their product is trivial on the diagonal global units. Of the two old choices $h_R^{\pm1}$ exactly one has this property, since their restrictions to $\mu_6$ are distinct conjugate cubic characters. Class number one and the trivial central character identify this pair with the full physical finite character whose inertia is $\omega$, namely $u_R$ at the marked embedding. The same argument on the diagonal units identifies the old orientation for $C$ without using a nonzero first derivative for $C$. A simultaneous reversal of the CM marking transports the coefficient prime too.

The center with its old marking is the conductor-zero quotient by the étale CM ideal. It has the same CM type; for class number one, identifying its underlying CM lattice with the original lattice changes the old labels by multiplication by the generator of that ideal, a unit at every old prime. The complete old toric sum changes by the value of its fixed old character on that unit. Use the differential of the isomorphism between the two CM objects to transport a common tangent, as opposed to the differential of the degree-$p$ map between their source lattices. Equivalently their projective horizontal coordinates with axes given by the two CM eigenspaces differ by a scalar, and one can use the transported algebraic tangent to set that scalar to one. The old torsion labels are retained by this translation. Finite étale local identifications of these fixed CM points yield unit changes of integral marking outside a fixed finite set: all centers up to the old level lie in a fixed finite set. On the Serre–Tate torus the resulting projective horizontal coordinate is $z=c\log q$, $c$ a unit. Indeed the unit-root eigenline is horizontal, and in a unit-root basis the Gauss–Manin connection of the ordinary extension has upper-right entry $d\log q$. Integrating with the specified complementary initial CM eigenline gives precisely the linear projective coordinate. The linear term is a unit by Kodaira–Spencer and the initial tangent normalization. The same source coordinate serves both target curves. For the ordinary deformation description see [Katz, Serre–Tate local moduli](https://web.math.princeton.edu/~nmk/old/serretatelocmod.pdf#page=31). This use of $\log q$ is an identity of germs at one. Values of the elliptic primitive at torsion are obtained by analytic continuation of its Taylor series in $q-1$, not by substituting zero for $\log\zeta_p$ in the horizontal expansion.

Let $D=q\,d/dq$, $f_A=DG_A$. It is a bounded integral Amice transform: the fixed morphism $\Phi_A=\sum_\gamma [\epsilon_A(\gamma)^{-1}]f_{A,0}\circ g_\gamma$ with its old labels has $\Phi_A^*\omega_A=f_A(q)\,d\log q$. Here the nonintegral primes of the fixed morphism and old projectors have been excluded. Write $\mu_A$ for the measure, so $f_A(q)=\int q^x\,d\mu_A(x)$. Put
$$
 S_A=\sum_{a\in\mathbf F_p^\times}[a]^{-1}G_A(\zeta_p^a),\qquad
 T_p=\sum_{a\in\mathbf F_p^\times}[a]^{-1}\zeta_p^a.
$$
The first expression is the logarithm of the actual projected point, up to the fixed admissible old normalizations, the tame averaging factor $p-1$, and the unit from the common change of generator in $a$. All have valuation zero. Every summand is evaluated in the same target differential and the same complete old orbit. The finite Fourier identity gives
$$
 \frac{S_A}{T_p}=\int_{\mathbf Z_p^\times}\frac{[x]}x\,d\mu_A(x)
   =\lim_{j\to\infty}D^{m_j}G_A(1)
   =\lim_{j\to\infty}c^{m_j}m_j! H_{A,m_j},                       \tag{2}
$$
with all old unit factors understood identically in the last expression. One can choose $m_j=p^{fj}$ for any positive fixed $f$ with $p^f=1\bmod L$, where $L$ is the fixed old weight period. In particular $m_j-1$ is a multiple of $L$ and $p-1$, and tends to $-1$ in $\mathbf Z_p$. To verify the first equality without interchanging unbounded primitives, subtract from $G_A(q)$ its average under $q\mapsto\zeta_p^a q$ over **all** $p$ roots. The derivative of the difference is the transform restricted to the units, by finite character orthogonality. Its primitive is the bounded transform $\int_{\mathbf Z_p^\times} q^x/x\,d\mu_A$ up to an additive constant, which disappears under the nontrivial character. The subtraction itself disappears under the same character, since its second term is invariant. This proves the equality on the open unit disk, where $G_A$ is the logarithm of the morphism based at the canonical center. For the second equality $x^{m_j-1}$ converges uniformly to $[x]/x$ on the units and to zero on $p\mathbf Z_p$. The final equality is an identity of derivatives at the origin in the horizontal coordinate. It involves no evaluation of a power series outside its disk of convergence.

## The integral logarithm and the divided coefficient

Set $e=p-1$. Over the completed unramified base let $w$ be an integral linearized tame parameter with linear term $q-1$, obtained by averaging the substitutions $q\mapsto q^{[a]}$ against $[a]^{-1}$. Write $w_0=w(\zeta_p)$; the $e$ actual values are $[a]w_0$, and $w_0^e=p\eta$ with $\eta$ a unit. The character sum for $T_p$ has constant coefficient zero in $\zeta_p-1$ and linear coefficient $\sum_a[a]^{-1}a=-1\bmod p$. Thus $v_p(T_p)=1/e$. For the original $C$, write $G_C(q(w))=\sum d_iw^i$. The integral differential gives $i d_i$ integral. Moreover $d_p$ is integral. For this, reduce the differential modulo $p$. By commutation of Cartier with pullback and the ordinary Cartier relation on the target elliptic curve, its Cartier image is a nonzero scalar times itself. At the mark the differential vanishes, so its coefficient of $w^{p-1}\,dw$ vanishes in the residue field. That coefficient is the reduction of $p d_p$.

Now $z=cw+O(w^p)$, with only indices congruent to $1\bmod e$, by the tame action on $\log q$. As $H_{C,1}=0$, degree $p$ gives $d_p=c^pH_{C,p}$ with the transported old phase. Consequently
$$
       \frac{S_C}{e w_0}
          = \sum_{h\ge1} d_{1+he}(p\eta)^h
          \equiv p\eta c^pH_{C,p}\pmod {p^2}.                     \tag{3}
$$
At $h=2$ the integer $1+he=2p-1$ is a unit, and for $h\ge3$ it is strictly less than $p^{h-1}$. Together with integrality of $(1+he)d_{1+he}$ this gives the full tail estimate. Formula (3) proves integrality of the fixed $H_{C,p}$ and shows that the valuation of $S_C/T_p$ is one exactly when its residue test is nonzero.

For the reference curve the actual projected point has nonzero first reduction in the formal group: its tangent is the original nonzero old period $H_{R,1}$ multiplied by units and by $e$. The connected formal logarithm on this character preserves that first graded piece. To verify the latter statement, over the tame field of ramification $e$ the ordinary logarithm is an isometry at valuations strictly greater than $1/e$. On the first graded piece at valuation $1/e$ its kernel is the reduction of formal $p$-torsion: if a logarithm is deeper, subtract the unique deeper formal point with that logarithm. The remaining point is formal torsion, and higher formal $p$-power torsion has smaller valuation than $1/e$. Taking a further unramified extension to see all formal $p$-torsion leaves this argument unchanged. If $\kappa=\psi_A^c$ denotes the unramified étale character at the marked place, formal $p$-torsion has character $\omega[\kappa]^{-1}$, whereas the actual projector has character $u_A=\omega[\kappa]^{-2}$. They differ: $[\kappa]\ne1$ for all sufficiently large split $p$, since both curves have a rational point of order three and $a_p\equiv1\bmod p$ would force $a_p=1$ by Hasse and give reduction of order $p$. The character projection of the kernel is therefore zero. This comparison keeps the unramified component of the local action; its inertia restrictions alone coincide. In the same way the connected integral logarithm lattice on this character has first valuation $1/e$, with all later values obtained by multiplying by powers of $p$. Indeed the unramified coefficient eigenspace on the first piece is one-dimensional by the normal basis theorem on a finite residue extension containing the requisite character; the unramified degree needed to split the finite character is prime to $p$. The character component of the étale $p$-primary reduction vanishes on account of nontrivial inertia. In particular
$$
               v_p(S_R/T_p)=0,\qquad v_p(S_C/T_p)=v_{\rm loc}(P_C).          \tag{4}
$$
Fixed tame or old averaging factors have no effect on (3)–(4).

## The genuine Hermite row and its two ordinary Euler factors

Here is the comparison that allows a split marked prime in (2); complex absolute values alone would not suffice. In the archimedean period disk the $m$th coefficient of the primitive, times $m$, is the $m$th angular component of the weight-two differential. The torus acts on it through the $m$th power of the CM tangent ratio. The old factors at finite places stay fixed for $m=1\bmod6$. Applying the [complex Waldspurger formula of Cai–Shu–Tian](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf) to the raised extremal component gives, for $n=m-1$, the two primitive Hecke central values
$$
               L(\psi_A^{2m+1},m+1)\,L(\psi_A^{2m-1},m).
$$
For example the inducing characters before translating the unitary center are $\psi_A(\psi_A/\psi_A^c)^m=\psi_A^{2m+1}/N^m$ and its other inducing component, conjugate up to the norm twist to $\psi_A^{2m-1}/N^{m-1}$. The Cartan weight multiplicity of the holomorphic discrete series of lowest weight two is one. The comparison between its raised normalized vector and the coefficient of $z^{m-1}\,dz$ is identical for both curves on the same disk. One can check this directly in disk coordinates: rotating the argument of the primitive projects the Taylor term at degree $m$; differentiation contributes the common factor $m$. The raising coefficient depends only on $m$ and the common weight two. Transporting an algebraic tangent rescales the two coefficients by fixed scalars to the $m$th power. The quaternion algebra, the tangent ratio and the spherical local integrals away from the conductor are the same. At the fixed bad finite places the actual toric characters for $m=1\bmod6$ stay fixed on the full local tori. The true local integrals there are nonzero constants for the chosen test vectors. Indeed at $2,5$ the projective uniformizer is rational and at $3$ the square of the ramified uniformizer is rational. Waldspurger uses primitive values with normalized local integrals; there is no varying deletion at these three places.

The quotient $\psi_C/\psi_R$ has order three. The first Hecke character above is identical for the two curves since $3\mid 2m+1$. For the other factor use $2m-1=2n+1$ and the [absolute primitive Yang square](../notes/2026-12-08-the-absolute-primitive-central-values-in-the-supersingular-newton-formula.md). In particular the factor $n!$ is the same in taking the ratio. The two algebraic conductors are fixed and the Néron period ratio is algebraic by the cubic isomorphism. Thus whenever the reference coefficient is nonzero, and with the corresponding cross-multiplied relation at zeros, the Hermitian comparison takes the form
$$
             \left|H_{C,m}/H_{R,m}\right|^2
                    =c_0 d_0^m\,\left(u_{C,n}/u_{R,n}\right)^2.   \tag{5}
$$
Here the $u_{A,n}$ are the real normalized Néron Hermite rows used in that primitive square; equivalently one can first keep the two algebraic central values in the right side and absorb their fixed normalizing phases in $c_0,d_0$. The geometric scale $d_0$ is algebraic: the archimedean form is evaluated in the *same* uniformizing disk and same tangent, and between the two CM differential lattices the only period change is the fixed cubic isomorphism. The constants in (5) are independent of $m$. If the common central value vanishes it may not be canceled; in the application below $H_{R,m}\ne0$ for all sufficiently late $m_j$, by (2) and (4), forcing this common value and $u_{R,m-1}$ both to be nonzero.

For the required real structure choose the fixed rational modular parametrizations on an old cover normal under the finite right translation by $j$, where $j^2=10$ and $jaj^{-1}=\bar a$ on $K$. Its square is the trivial action of a rational central scalar. One can take each map in an eigenspace of this right translation with sign $s_A=\pm1$: at least one of the two rational projections of any admissible test has nonzero old toric projection. The old compact torus multiplicity-one calculation compares the image of any two such tests on this old character by a fixed nonzero algebraic factor. At unramified primes $j$ can be taken integral and invertible, and the auxiliary finitely many levels, if needed, may be included in the fixed neat level. Hence the chosen vector is again an admissible test at every conductor-one neighbor at good $p$. On complex points the antiholomorphic action is $[z,g]\mapsto[\bar z,g]$. Composing with the finite right translation by $j^{-1}$ fixes the marked CM point, since left $j$ exchanges the two archimedean fixed lines. It conjugates each old torus label and interchanges the two reciprocal old characters. Complex conjugation on the coefficients of the old projector interchanges them back. Thus it takes the conjugate of the differential to $s_A$ times the differential. On the projective horizontal coordinate it acts as $z\mapsto\lambda\bar z$ with algebraic $\lambda\bar\lambda=1$: it transports the two fixed horizontal CM eigenlines separately after conjugation, and its linear coefficient is computed on the algebraic tangent. Rescale the tangent algebraically by Hilbert 90 to put $\lambda=1$. With constants of integration zero this gives $\bar H_{A,m}=s_A H_{A,m}$ for every $m$. Reversing the initial algebraic scale only introduces a scalar to the $m$th power. In this frame the Hermitian equality (5) is therefore a square equality of algebraic numbers, up to its fixed sign.

For completeness, the fixed normalization in (5) is algebraic even if the Waldspurger formula was first used with an analytic Petersson norm. Take one auxiliary sufficiently large split prime on the two-companion progression. For its sequence $m_j$ the reference coefficients are eventually nonzero by (2) and (4). In the source [on exact split orders](../notes/2026-12-10-the-exact-split-order-of-the-same-higher-weight-groups-and-one-hermite-test-at-either-type.md), both Hermite valuations along $n=m_j-1$ are eventually finite: the two Katz specializations at $\rho_A=\langle\psi_A^c/\psi_A\rangle$ are nonzero by the rank-one formula with the finite quotient and the primitive localization index. This uses only the characteristic-zero companion formulas and no index of the specific Heegner point. Thus both individual central factors in (5) are nonzero there, the original angular test is admissible and (5) determines $c_0$ by nonzero algebraic quantities. After excluding a fixed finite set, $c_0,d_0$ and all chosen old comparison factors are units at every place over $p$. We can consequently take the valuation at the *single marked split prime* in (5).

Here are the arithmetic weights in that valuation. At $n=m_j-1$ the interpolating character is $\chi_{A,n}=\psi_A(\psi_A/\psi_A^c)^n$. Its tame part is constant since $p-1\mid n$, and $\chi_{A,n}$ tends to $\psi_A^c u_A$ on the ray group. In the regular inverse convention of the Katz specialization the cohomology coefficient at that endpoint is $\mathbf Z_p(1)\chi_{\infty}^{-1}=\mathbf Z_p(\psi_A b_A)$. The two genuine split Euler factors for the high-weight primitive value are
$$
       (1-\chi_{A,n}(\mathfrak p)/p)
                 (1-\chi_{A,n}^{-1}(\bar{\mathfrak p})).
$$
The subtracted terms both have valuation $n$, so they tend to zero, and the product tends to one. The interpolation contains $\Omega_{p,A}^{2n+1}$ and the fixed conductor and period factors from the primitive Yang normalization. The ordinary period is an Igusa unit and the fixed conductor factors are units outside the old primes. As $6\mid n$, the old primitive character stays unchanged; there are no extra variable old Euler factors. Continuity, the exact integral Coleman evaluation and the ordinary residual-line formula in the two sources above now give, for $j$ sufficiently large at each retained $p$,
$$
        2v_p(u_{C,n}/u_{R,n})=d_C+2t_C,\qquad d_R=t_R=0.           \tag{6}
$$
This argument only compares integral valuations of the normalized evaluations. In particular it does not require a chosen square root of a Katz measure, or a conductor-prime-to-$p$ hypothesis on the limiting tame companion.

Combining (2), (4), (5) and (6) proves the second line of (1). The two fixed coordinates, the old phases and the common factorial change the ratio only by units. For a specific nonzero point in the rank-one global lattice its local index is its global divisibility index plus the localization index of a primitive basis. Applying this to (4) gives the asserted global index. Finally (3) gives the last equivalence of (1). At $d_C+2t_C=2$ the split residual-line comparison includes the case $d_C=2,t_C=0$ as well as $d_C=0,t_C=1$. Both give vanishing of the whole usual primary group. The infinitude of primes meeting the resulting fixed-coefficient unit test remains open.


## 补证：Real old vectors and the single-place comparison

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-real-structure-on-the-two-heegner-differentials-and-their-single-place-katz-comparison.md)。以下保留全部证明正文。

# The real structure on the two Heegner differentials and their single-place Katz comparison

Use $C=E_{225}$ and $R=E_{5625}$, their actual Gross–Zagier parametrizations and the primitive angular coefficients $J_{W,m}$ for $W=C,R$. Put $K=\mathbf Q(\sqrt{-3})$, $\psi_W$ for the arithmetic CM characters, and $h_W=\psi_W/\psi_W^c$. For $6\mid n$ write $u_{W,n}$ for the derivative of order $n$ of the original physical degree-360 unary section. These are $s_{225}(2z)$ and the arithmetically normalized $a_{5625}(2z)$ on the same base elliptic curve. We give a choice of genuine old parametrizations and algebraic horizontal coordinates for which
$$
   J_{C,n+1}^{\,2}u_{R,n}^{\,2}
            = A B^n J_{R,n+1}^{\,2}u_{C,n}^{\,2},
           \qquad A,B\in\overline{\mathbf Q}^{\,\times}.             \tag{1}
$$
Here $n$ ranges over all nonnegative multiples of six, including those for which a central factor vanishes. Equality (1) is an algebraic identity of squares and therefore holds at a *single* prime of the coefficient field, including a split prime. The real structure of the original algebraic maps is essential for that assertion.

## Fixed old choices with a conjugation symmetry

For each $W$ the indefinite quaternion algebra $B_W$ in the toric comparison contains $K$ and ramifies at a subset of the old nonsplit primes $2,3,5$. Choose a presentation $(K,d_W)$ with $d_W>0$ supported at two and five. More precisely take the product of the members of $\{2,5\}$ ramifying in $B_W$. At the inert primes this gives exactly their prescribed Hilbert symbols, it is split at infinity and away from $2,3,5$, and reciprocity fixes the symbol at three. The classification of rational quaternion algebras and Skolem–Noether allow the given embedding of $K$ to be retained. There is then a rational element $j$ with $j^2=d_W$ and $jtj^{-1}=\bar t$. Outside the old set take the spherical compact containing both the embedded integer units and $j$. Such a choice exists at each place: the order generated by the embedded integers and $j$ is contained in a maximal order and $j$ has unit reduced norm. This is an allowed fixed conjugation of the good spherical model. At the old places choose sufficiently small neat level and intersect with its conjugate by $j$. An old rational vector may now be projected to either eigenspace of right translation by $j$. This is a rational involution on the automorphic factor since $j^2$ is central. At least one projection has nonzero original toric functional, by linearity and the existence of a rational vector with nonzero functional. Fix it and denote the sign by $s_W$.

Choose the maximal-order CM point with finite coordinate one. In the canonical double-half-plane model complex conjugation acts by $[z,g]\mapsto[\bar z,g]$. This is the real-reflex-field complex-conjugation theorem of [Milne–Shih, §3](https://jmilne.org/math/articles/1981a.pdf#page=12), or the directly induced action on complex abelian surfaces with quaternionic multiplication and finite rational marking. The negative real determinant element $j$ carries the conjugate CM point in the opposite half-plane back to the original one. Thus $\kappa=R_{j^{-1}}\circ c$ fixes the original marked point, including its finite coordinate. It is an antiholomorphic involution there: its square is translation by a rational central element. Write $\nu_\varepsilon$ for the full old torus projection of the holomorphic differential, with the finite character matching the first holomorphic tangent. Conjugating the coefficients gives the inverse projector since the unprojected differential is rational. Right $j$ exchanges the two projectors since it conjugates every local torus element, and the characters are trivial on rational scalars. Consequently
$$
                     \overline{\kappa^*\nu_\varepsilon}
                                =s_W\nu_\varepsilon .                \tag{2}
$$
The conjugation outside the pullback converts an antiholomorphic form back to a holomorphic form. The use of a rational sign eigenvector preserves the primitive toric comparison and the two Waldspurger tests.

Use the algebraic Gauss–Manin period coordinate at the CM point. To specify it, over $\overline{\mathbf Q}$ split the quaternion action in the first de Rham cohomology of the universal abelian surface and take a minimal rank-two factor. Its multiplicity data do not affect its projective period line. Equivalently use the two-dimensional multiplicity space in the Morita decomposition of this cohomology. Choose its two horizontal initial directions at the point to be the Hodge line and the opposite CM eigenspace. Complete there and solve the algebraic connection recursively in characteristic zero to transport these directions as a horizontal basis. Express the moving Hodge line in this basis by the affine projective ratio $w$, normalized to be zero at the point. The nonzero Kodaira–Spencer isomorphism gives a parameter. Its formal coefficients in any algebraic uniformizer are algebraic. Over $\mathbf C$ it is a constant multiple of the disk parameter $(z-z_0)/(z-\bar z_0)$: the projective period map on the upper half-plane is fractional linear and the two chosen initial directions have projective coordinates $z_0,\bar z_0$. In the split quaternion case the same construction is the de Rham period line of the universal elliptic curve. It uses no choice of a numerical transcendental period.

The semilinear real structure $\kappa$ preserves these two algebraic directions separately. On the Hodge line this is functoriality of the algebraic Hodge filtration for the isogeny and conjugation; the other is the complementary CM eigenline, since conjugation on $K$ and conjugation by $j$ exchange the labels twice. A change of the minimal quaternion splitting transports the rank-two factor by a constant isomorphism, with its scalar disappearing projectively. Thus in this coordinate $\kappa$ acts by $w\mapsto \lambda_W\bar w$, where $\lambda_W$ is algebraic and $\lambda_W\bar\lambda_W=1$. Indeed it acts semilinearly on the algebraic initial bases, preserves the connection, and cannot introduce higher terms in this projective ratio. Hilbert 90 allows an algebraic rescaling making $\lambda_W=1$. The primitive of $\nu_\varepsilon$ with value zero at the point has algebraic coefficients $J_{W,m}$ in this frame. Equation (2) now says $\overline{J_{W,m}}=s_W J_{W,m}$ for every $m$. This is a property of the chosen original old test and its formal de Rham coordinate.

## Comparing the two archimedean formulas

Set $m=n+1$, $6\mid n$. The archimedean type in the holomorphic discrete series is $2m$. In both representations the corresponding K-type, the comparison with the $m$-th coefficient of the primitive in the standard complex disk, and its normalized local matrix coefficient are identical. Using the algebraic coordinate for each curve scales its coefficient by a fixed number to the $m$-th power. All old toric matrix coefficients are fixed for these $m$ because the full old parts of $h_W^{\pm m}$ agree with those for $m=1$. The good unramified factors are the normalized spherical factors, with the full global Euler factors in the central value. The [Cai–Shu–Tian formula (2.1)](https://arxiv.org/pdf/1408.1733#page=17) therefore expresses $|J_{W,m}|^2$ as a common nonzero archimedean factor depending on $m$, times a fixed nonzero constant for $W$, a fixed positive scale to the power $m$, and
$$
       L(\psi_W^{2m+1},m+1)L(\psi_W^{2m-1},m).
$$
The first factor is identical for $C$ and $R$ because $\psi_C/\psi_R$ has order three and $3\mid2m+1$. The second one is the original primitive physical factor at $n=m-1$. The [absolute Hermite norm formula](../notes/2026-12-08-the-absolute-primitive-central-values-in-the-supersingular-newton-formula.md) gives
$$
 H_W(n)=6n!\left(\frac{2\pi}{\sqrt3}\right)^n
   \frac{(f_W/\Omega_{\infty,W})^{2n+1}}{N(f_W)^n}
      L((\psi_W^c)^{2n+1},n+1)
       =A_W B_W^n u_{W,n}^{\,2}.                                   \tag{3}
$$
The $L$-value here is unchanged by conjugating all ideals; $f_W=90$ is a common primitive conductor generator. Cross multiplication cancels the shared factors, including at their zeros (equivalently multiply the two individual identities before any cancellation). Equations (2) and (3) give (1) first with nonzero complex constants $A,B$.

Both constants are algebraic. Choose one fixed sufficiently large inert $q$ in the reference valuation formula following (3). It gives $u_{R,n}\ne0$ for every $n$ divisible by $q+1$. The [angular-progression theorem](../notes/2026-12-10-the-nonzero-angular-differentials-in-every-progression-and-fixed-clean-conjugates-of-the-inert-companion.md) gives two different $m_i\equiv1\bmod(q+1)$ at which $J_{C,m_i}\ne0$. It applies to the chosen projected test: its toric functional is nonzero and the arithmetic point comparison verifies nonvanishing of its differential on the chosen component. For each $i$ the shared factor and $u_{C,m_i-1}$ are nonzero by its individual Waldspurger identity. The individual reference identity then gives $J_{R,m_i}\ne0$. All four quantities in (1) are now nonzero algebraic at both weights. Taking ratios gives $B^{m_1-m_2}\in\overline{\mathbf Q}^{\,\times}$, hence $B$ and then $A$ are algebraic. They are units at all places over every sufficiently large prime. No coefficient-dependent choice of square root was made.

## The ordinary interpolation point

Take a sufficiently large split $p\equiv1\bmod360$ with the ordinary nonanomalous conditions used in [the split companion and Katz comparison](../notes/2026-12-10-the-split-weight-two-companion-mordell-weil-logarithm-and-the-whole-finite-quotient-on-the-ordinary-katz-axis.md). Fix the same prime $\mathfrak p$ at which $\psi_W$ is formal. Write $h_W=\psi_W/\psi_W^c$, $b_W=[h_W^{-1}\bmod p]$, $\rho_W=\langle h_W^{-1}\rangle$, $\eta_W=\psi_W b_W$. If necessary choose the split primes where both curves are nonanomalous; they may also be required to split in the fixed cubic isomorphism field. Put $m=p^{2i}$, $n=m-1$, and
$$
               \chi_{W,n}=\psi_W^{n+1}(\psi_W^c)^{-n}.
$$
Since $p-1\mid n$, these characters lie on a single tame branch and converge to $\psi_W^c b_W^{-1}$. The integral coefficient of the specialized Robert class is $\mathbf Z_p(1)\chi_{W,\infty}^{-1}=\mathbf Z_p(\eta_W)$. This specifies the side of the Katz measure and its ordinary local place. In the two-variable normalization the specialization is exactly the one-variable anticyclotomic argument $\rho_W$ after fixing the $T^c$ twist; both come from the same smoothed Robert norm system and the integral Coleman map at $\mathfrak p$. The rational smoothing acts by a unit on this component. Changes of integral generators of the Coleman isomorphism also give units.

Apply the ordinary [Katz interpolation formula (2.2.1), Sano–Venjakob](https://arxiv.org/pdf/2610.36607#page=6), with exponents $(n+1,-n)$. The formula itself is the classical Katz interpolation in the critical range. Its inverse character is $(\psi_W^c)^{2n+1}N^{-n-1}$. The old Euler factors are primitive for $6\mid n$. Restoring both $p$-Euler factors in the displayed incomplete $L$-value leaves
$$
 E_{W,n}=(1-\chi_{W,n}(\mathfrak p)/p)
           (1-\chi_{W,n}^{-1}(\bar{\mathfrak p}))
          =(1-\pi_W^n/\bar\pi_W^{\,n+1})^2
              \longrightarrow1 ,
$$
where $\pi_W=\psi_W(\mathfrak p)$ has valuation one and $\bar\pi_W$ is a unit. In the exact fixed period choices the interpolation reads
$$
 \chi_{W,n}(\mathcal L_W^{\rm Katz})
 =\frac{E_{W,n}}6\,\Omega_{p,W}^{\,2n+1}
        \frac{N(f_W)^n}{f_W^{\,2n+1}}H_W(n).                         \tag{4}
$$
Replacing an initial Betti generator by another gives a unit common to the period conventions (and its indicated integer powers); the earlier absolute comparisons allow the same fixed conductor generator. The ordinary period is a unit in the completed unramified ring. Thus (4) holds for all these positive $n$ irrespective of simultaneous complex vanishing. By the nonzero arithmetic specializations already proved for both curves, its two sides are nonzero for all sufficiently large $i$ depending on $p$. Formula (3) now gives the single-place conclusion
$$
  2v_p\!\left(u_{C,p^{2i}-1}/u_{R,p^{2i}-1}\right)
     =v_p\mathcal K_C(\rho_C)
     =d_C+2t_C \quad(i\text{ sufficiently large}).                  \tag{5}
$$
The reference has unit specialization, and $d_C$ and $t_C$ are respectively the length of the full finite quotient and the local index of the primitive Mordell–Weil generator. Only the valuations of the fixed powers of units enter (5); a unit in a completed unramified field is not being treated as a root of unity. If the reference angular coefficient at these $m$ is nonzero, (1) gives the identical valuation for the squared ratio of the two algebraic angular coefficients. Proving nonvanishing of the *limit* of a particular linear torsion functional must use its full Serre–Tate and Gauss-sum comparison. Equation (1) alone neither determines a sign of individual moments nor proves that limit is a unit.


## 补证：The full ordinary Hecke depletion and the integral Mellin square

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-serre-tate-hecke-depletion-and-the-integral-mellin-square-of-the-original-ordinary-katz-branch.md)。以下保留全部证明正文。

# Serre–Tate Hecke depletion and the integral Mellin square of the original ordinary Katz branch

Let $W=C=E_{225}$ or $R=E_{5625}$. At a sufficiently large nonanomalous split study prime $p\equiv1\bmod360$, take the original old torus projector, rational sign choice and algebraic CM horizontal coordinate in [the single-place comparison](../notes/2026-12-10-the-real-structure-on-the-two-heegner-differentials-and-their-single-place-katz-comparison.md). Enlarge unramified coefficients to $\mathcal O=\widehat{\mathbf Z_p^{\rm ur}}$. Write $\nu_W=F_W(q)d\log q$ in an ordinary Serre–Tate parameter $q$ at the maximal-order CM point. Let $\mu_W$ be the bounded measure on $\mathbf Z_p$ with Amice transform $F_W(1+T)$. The measure is integral: the old differential and its normalization extend integrally outside a fixed finite set, and $q-1$ is an integral parameter on the ordinary deformation disk with a primitive Igusa framing. Form the principal character component on the units
$$
   M_W(Y)=\int_{\mathbf Z_p^\times}
       (1+Y)^{\log_p\langle x\rangle/\log_p(1+p)}\,d\mu_W(x)
                           \in\mathcal O[[Y]],\qquad [x]\langle x\rangle=x.
$$
On the same coordinate let $K_W(Y)$ be the Katz function whose arithmetic value at $Y_n=(1+p)^n-1$, $p-1\mid n$, is evaluation at $\psi_W h_W^n$, $h_W=\psi_W/\psi_W^c$. Equivalently interpolate $\psi_W\langle h_W\rangle^s$ in the principal weight $s$. This is a bounded power series: these continuous weights are obtained from the split two-variable Galois group by the homomorphism $\log_p\langle h_W\rangle/\log_p(1+p)$ into $\mathbf Z_p$, after twisting the measure by $\psi_W$. Use the primitive Katz period and smoothing from the single-place comparison. We prove
$$
 \begin{split}
  M_C(Y)^2 K_R(Y)
    &=e_p(1+Y)^{t_p}M_R(Y)^2 K_C(Y),\qquad
                        e_p\in\mathcal O^\times,\quad t_p\in\mathbf Z_p,\\
                M_R(0),\ K_R(0)&\in\mathcal O^\times .                \tag{1}
 \end{split}
$$
In particular $(K_C)=(M_C^2)$ in the integral Iwasawa algebra. This statement uses the invariant differential of the actual Heegner map at the fixed CM point and holds on the whole open weight disk. It gives a single logarithmic moment criterion for the whole usual primary group.

## The trace of the mixed ordinary neighbors

Write $\pi=\psi_W(\mathfrak p)$, with $\mathfrak p$ the formal CM direction, and $\pi\bar\pi=p$, $a=\pi/\bar\pi$. Multiplication by $\pi$ or $\bar\pi$ gives the two CM-returning isogenies of the maximal-order point, whose geometric endomorphism algebra there contains $K$. In the quaternionic moduli description use the two-dimensional factor for the split local quaternion action; its ordinary deformation has one connected and one étale Tate direction. The old marking of each returning branch is translated by the corresponding old units (or inverses, depending on right coordinates). Both are in the kernel of the old character: for an ideal prime to the conductor, its CM generator $\pi=\psi_W(\mathfrak p)$ has trivial finite generator character, and conjugation preserves that kernel. Thus the full old projection introduces scalar one on both returning branches. Translations at the other good places fix the spherical vector. The full spherical Hecke correspondence $T_p$ acts on the old weight-two differential by $\pi+\bar\pi$, the unnormalized degree-$p+1$ eigenvalue on differentials.

For exact tangent scaling recall the Serre–Tate lifting equation for an isogeny $f:A\to A'$:
$$
                       q_A(x,f^ty)=q_{A'}(fx,y)
$$
on the étale Tate factors. At the connected return $f=[\pi]$ the étale actions of $f$ and $f^t$ are $\bar\pi,\pi$. At the other returning reduction they exchange places. In fixed matched source and target bases the connected lift therefore has target $q^a$. The other $p$ lifts have targets $\zeta q^{a^{-1}}$, $\zeta^p=1$: they solve $q_{A'}^\pi=q^{\bar\pi}$ and comprise the étale return and the $p-1$ mixed lifts. Basis changes on a fixed component conjugate this description by powers of units and leave the displayed operator unchanged. The old markings at these $p$ lifts share their reduction, transported by the same prime-to-$p$ isogeny and the unique lift of the old étale level. These assertions can also be expressed on the correspondence by writing the source as $q^a$ and taking its $p$ possible target roots, without choosing a branch of a $p$-th root. Pullback of $d\log q$ contributes $a,a^{-1}$ respectively. Thus the Hecke trace on the ordinary disk gives
$$
 (\pi+\bar\pi)F_W(q)=
       a F_W(q^a)+a^{-1}\sum_{\zeta^p=1}F_W(\zeta q^{a^{-1}}).
$$
The sum is single-valued on the correspondence. Substitute $q^a$ for $q$. The $p$-depleted Amice transform, with $\mathscr M F(q)=aF(q^a)$, is exactly
$$
   F_W(q)-\frac1p\sum_{\zeta^p=1}F_W(\zeta q)
                =(1-\mathscr M/\pi)(1-\mathscr M/\bar\pi)F_W(q).     \tag{2}
$$
The left side restricts the original measure to $\mathbf Z_p^\times$ by finite additive orthogonality. In (2) both quotients of $\mathscr M$ are integral operators since $a/\pi$ is a unit and $a/\bar\pi$ has valuation one. This keeps the ordinary returning branches and their actual multiplicities.

Let $D=q\,d/dq$ and put $t_{W,n}=\pi^n/\bar\pi^{n+1}$. Applying $D^n$ at $q=1$ shows, for $n\ge0$ divisible by $p-1$, that
$$
 M_W(Y_n)=(1-t_{W,n})(1-t_{W,n+1})D^nF_W(1).                      \tag{3}
$$
At $n=0$ the first factor is a unit precisely outside the anomalous congruence $\bar\pi\equiv1\bmod p$; the second is always a unit. The reference differential $F_R(1)$ is a unit at all large primes by [its fixed nonzero Waldspurger period and the integral tangent comparison](../notes/2026-12-10-the-two-fixed-waldspurger-values-in-the-first-differential-of-the-actual-heegner-parametrizations.md). The target differential has $F_C(1)=0$. Accordingly $M_R(0)$ is a unit and $M_C(0)=0$.

## The square at positive weights

Let $J_{W,m}$ be the primitive coefficients in the algebraic CM horizontal frame of the single-place comparison. The ordinary horizontal frame identifies its period coordinate with $c_{W,p}\log q$ as a formal germ, where $c_{W,p}\in\mathcal O^\times$ for all our primes. For a check without integrating a differential on a ramified disk, apply the connected CM return above to the two germs. Its action in the algebraic horizontal period coordinate is multiplication by $a$, the quotient of its two CM eigenvalues. Its action on the Serre–Tate parameter is $q\mapsto q^a$. Writing the first coordinate as a characteristic-zero power series in $\log q$ forces every term of degree $i\ne1$ to vanish, since $a^i\ne a$. In this argument the fixed old-mark translation is removed from the returning branch by the old unit automorphism; that automorphism extends to the good integral local model. The first derivative compares an integral algebraic uniformizer and the primitive Serre–Tate parameter, multiplied by the fixed nonzero leading coefficient of the algebraic period coordinate. It is a unit after fixed exclusions. This is a germ argument, so it does not assert injectivity of $\log$ on a disk containing torsion. It gives
$$
                  D^nF_W(1)=(n+1)!\,c_{W,p}^{n+1}J_{W,n+1}.         \tag{4}
$$

Write $u_{W,n}$ for the original unary Hermite coefficients and $A,B$ for the fixed units outside a finite set in the real square comparison. For all $6\mid n$ one has
$$
  J_{C,n+1}^2u_{R,n}^2=A B^n J_{R,n+1}^2u_{C,n}^2.
$$
In fact this is the cross product of the two individual fixed Waldspurger formulas, with the same high central factor $L(\psi_W^{2n+3},n+2)$, after the absolute unary comparison. For the same $n$ divisible by $p-1$, the interpolation of the full ordinary Katz function in the specified period choices gives
$$
 K_W(Y_n)=(1-t_{W,n})^2
      \frac{\Omega_{p,W}^{2n+1}N(f)^n}{6f^{2n+1}}
                           A_W B_W^n u_{W,n}^2,
                   \qquad f=90 .                                    \tag{5}
$$
Here $A_W,B_W$ are the fixed absolute Hermite constants and $\Omega_{p,W}$ is an integral ordinary period unit. Equation (5) is the primitive Euler comparison of the single-place result. Thus $K_R(0)$ is a unit since $u_{R,0}=1$ and $1-t_{R,0}$ is a unit. The other factor in (3) is exactly the same for $C,R$: if $\xi=\psi_C/\psi_R$ has order three then $t_{C,n+1}/t_{R,n+1}=\xi(\mathfrak p)^{2n+3}=1$. Equations (3)–(5) give, without division at any central zero,
$$
       M_C(Y_n)^2K_R(Y_n)=e_p d_p^n M_R(Y_n)^2K_C(Y_n)               \tag{6}
$$
for all $p-1\mid n$. In particular $e_p,d_p$ are units in $\mathcal O$: the factors making them up are respectively fixed nonzero algebraic constants and powers of the ordinary frame units $c_{W,p},\Omega_{p,W}$. One may enlarge the fixed residue field for the former constants at the finitely many initially excluded ramified primes. For example the coefficient of $n$ in the unit power is $d_p=(c_{C,p}/c_{R,p})^2 B(\Omega_{p,R}/\Omega_{p,C})^2 B_R/B_C$ in these choices. The common factorial in (4) cancels integrally in characteristic zero without assuming it a unit.

## Rigidity of the exponent

Choose a positive integer $L$ prime to $p$, divisible by $p-1$ and by the order of the residue of $d_p$. On $L\mathbf Z_{\ge0}$ one has $d_p^n=\exp(n\log_p d_p)$. The bounded functions $G=M_C^2K_R$ and $H=M_R^2K_C$ are nonzero. Indeed $M_R(0)$ is a unit and $K_C$ is nonzero at the reverse argument $\rho_C$ by the [global Robert and finite-quotient calculation](../notes/2026-12-10-the-split-weight-two-companion-mordell-weil-logarithm-and-the-whole-finite-quotient-on-the-ordinary-katz-axis.md). Equation (6) then excludes identical vanishing of $G$, using the accumulation at the origin. The identity principle gives in a neighborhood of $Y=0$
$$
       G(Y)/H(Y)=e_p(1+Y)^{t_p},\qquad
                   t_p=\log_p d_p/\log_p(1+p)\in\mathcal O.
$$
The quotient is interpreted meromorphically where necessary. Both functions are analytic on the whole open unit disk, so the identity
$(1+Y)(G'H-GH')=t_p GH$ holds on that disk. A zero or pole of $G/H$ at a point there would give a pole with nonzero integral residue in its logarithmic derivative. Thus the quotient is analytic and invertible everywhere on the open disk, including at any common zero after cancellation. Its Taylor series at the origin has radius at least one. For instance on every smaller closed disk one can factor the finitely many zeros of the denominator by Weierstrass preparation and cancel them before taking the quotient.

This forces $t_p\in\mathbf Z_p$. Otherwise let $e\ge0$ be the length of its maximal initial string of $p$-adic digits in $\mathbf F_p$. Congruences $i\equiv t_p\bmod p^k$ can hold for $i\in\mathbf Z$ for $k\le e$, and for no $k>e$. For $N=p^j$ with $j>e$, counting these congruences in $0\le i<N$ and subtracting $v_p(N!)$ gives
$$
                 v_p {t_p\choose p^j}
                           =-\frac{p^{j-e}-1}{p-1}.
$$
Hence the binomial expansion would have radius strictly less than one. This contradicts the analyticity just proved. The exponent is therefore integral in the rational coefficient ring, not only in its unramified extension. Its binomial gives a genuine group-like unit of $\mathcal O[[Y]]$. This proves (1).

Finally the [ordinary height and characteristic-order theorem](../notes/2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md) identifies finiteness of $\mathrm{Sha}(C/\mathbf Q)[p^\infty]$ with order exactly two of the primitive anticyclotomic Katz branch. Our $Y$ has nonzero derivative in that line since the principal local ratio $h_C$ is nontrivial on split local units. Thus (1) gives the precise criterion
$$
 \#\mathrm{Sha}(C/\mathbf Q)[p^\infty]<\infty
 \quad\Longleftrightarrow\quad
       \int_{\mathbf Z_p^\times}
          \frac{\log_p\langle x\rangle}{\log_p(1+p)}\,d\mu_C(x)\ne0 .
$$
The measure is the integral ordinary Serre–Tate expansion of the fixed old projected weight-two holomorphic differential. Its constant term was computed in (2)–(3). Nonvanishing of this first logarithmic moment for infinitely many split primes remains to be proved.


## 补证：The first Hermite ratio in either reduction type

完整补证原稿见 [来源笔记](../notes/2026-12-10-one-primitive-hermite-ratio-at-the-first-weight-above-either-study-prime-and-the-complete-ordinary-horizontal-row.md)。以下保留全部证明正文。

# One primitive Hermite ratio at the first angular weight and the complete ordinary horizontal row

Let $p>5$ be a sufficiently large good study prime for the [split local-index theorem](../notes/2026-12-10-the-split-serre-tate-logarithm-of-the-tame-heegner-point-and-its-exact-local-index-on-the-original-curve.md) or the [inert local-index theorem](../notes/2026-12-10-the-same-divided-heegner-coefficient-at-every-sufficiently-large-inert-prime-on-a-common-quaternionic-curve.md). Use the real horizontal frame there for the original $C=E_{225}$ and the reference $R=E_{5625}$, and the fixed Néron Hermite derivatives $u_{A,n}$ of the degree-$360$ primitive square. Put $r=p-\chi_{-3}(p)$. Then
$$
 \begin{split}
   v_p(H_{R,1+r})&=-1,\\
   v_p(H_{C,1+r})&=v_p(u_{C,r}/u_{R,r})-1.                         \tag{1}
 \end{split}
$$
In particular the single actual Hermite value ratio at degree $r$ has valuation at least one. Valuation exactly one implies
$$
                        \mathrm{Sha}(C/\mathbf Q)[p^\infty]=0 .     \tag{2}
$$
One can use (1) with valuation $+\infty$ when the original characteristic-zero coefficient is zero. The denominator at the indicated index is nonzero. Condition (2) concerns the full usual primary group and requires no increasing auxiliary weight at a fixed $p$.

For a split prime, use $G_A=\sum H_{A,m}z^m$, $z=c\log q$ on the ordinary Serre–Tate disk and the integral differential $DG_A$ with $D=q\,d/dq$. Let $\mu_R$ be its Amice measure on $\mathbf Z_p$. The true tame Heegner sum divided by its primitive Gauss sum is a unit for $R$. By (2)–(4) of the split theorem this quotient is $\int_{\mathbf Z_p^\times}[x]/x\,d\mu_R(x)$. Reduction modulo $p$ agrees with $\int_{\mathbf Z_p}x^{p-1}d\mu_R(x)$, since both integrands are one on the units and zero on their complement modulo $p$, after extending the first by zero. Thus $c^p p!H_{R,p}=D^pG_R(1)$ is a unit. The frame factor $c$ is a unit, giving the first assertion of (1).

At an inert prime use the strict Honda coordinate $u$ at the Frobenius-conjugate center. The marked horizontal relation in the [full horizontal reduction](../notes/2026-12-09-the-full-horizontal-reduction-and-its-characteristic-zero-determinants-for-the-first-robert-residue.md) has $z=c u(1+u^{p+1}/p+\cdots)$ through degree $p+2$, up to adding a term integral at that degree. This follows directly by taking $x=u^{p+1}/p$: the numerator Hodge function divided by $u$ is $1\bmod p$, while the even Hodge function is $1-x\bmod p$. There are no intermediate positive degrees before $u^{p+1}$ in $z/u$. The first reference coefficient $H_{R,1}$ is a unit. The coefficient of degree $p+2$ of $G_R$ in $u$ is integral because its derivative is an integral differential and $p+2$ is a unit. Comparing degree $p+2$ gives
$$
         p c^{p+2} H_{R,p+2}^{\sigma}
                       \equiv -c H_{R,1}^{\sigma}\pmod p .
$$
Here $\sigma$ transports the old marks to the actual Frobenius quotient; it preserves the valuation upon transport of the marked embedding. This proves the claimed reference valuation at the inert primes as well.

Now apply (5) of the split local-index theorem. That equality of algebraic numbers for the two fixed toric weight-two rows and the two real Hermite rows holds in characteristic zero for every $m=1\bmod6$ at which the common factor is nonzero. The proof via the real structure of the fixed indefinite quaternionic curve is independent of the reduction type of a place at which the equality is evaluated. At $m=1+r$ the nonzero reference coefficient just proved implies that the common primitive Hecke factor and the reference Hermite entry are both nonzero. All fixed normalizations, including the fixed base to the $m$th power, are units away from a fixed finite set. Taking a marked valuation thus gives the second assertion of (1). The divided Heegner coefficient is integral for $C$ at both types. At an inert prime its nonzero reduction is equivalent to length two of the rank-zero companion's finite group. At a split prime it is equivalent to $d_C+2t_C=2$ for the rank-one companion, including both the primitive-index-zero case and the zero-finite-quotient case. The corresponding residual comparisons give (2).

## All indices on the ordinary angular row

At a split prime choose the strict Artin–Hasse parameter $u$ by
$$
 q=E_p(u)=\exp\!\left(\sum_{i\ge0}u^{p^i}/p^i\right),\qquad
 z=c\,u\,L(x),\qquad x=u^{p-1}/p .
$$
This parameter is integral with integral inverse: the classical identity $E_p(u)=\prod_{(j,p)=1}(1-u^j)^{-\mu(j)/j}$ follows by comparing logarithms and gives integrality factor by factor. It satisfies $u(q^{[a]})=[a]u(q)$, and its scaled horizontal factor is
$$
 L(x)=\sum_{i\ge0}p^{s_i-i} x^{s_i},
          \qquad s_i=(p^i-1)/(p-1).
$$
In particular $\bar L=1+x$. Write $d_i=[u^i]G_C$. Then $i d_i$ is integral, $d_1=0$, and $d_p=c^pH_{C,p}$ is integral, as follows either from (1) or by applying Cartier to $\Phi_C^*\omega_C$ and using its vanishing at the center. The following formula is valid for every $h\ge1$, with no upper bound relative to $p$. Put $N=1+h(p-1)$. Then $p^{h-1} c^{N} H_{C,N}$ is integral, with exact reduction
$$
  \overline{p^{h-1} c^{N}H_{C,N}}
   =\begin{cases}
     (-1)^{a-1}\overline{c^p H_{C,p}},&N=p^a,\ a\ge1,\\
     0,& N\text{ is not a }p\text{-power}.
     \end{cases}                                                    \tag{3}
$$
Indeed, projecting onto degrees $1\bmod(p-1)$ and putting $Y=xL(x)^{p-1}$ gives
$$
 \sum_{h\ge0}p^{h-1}c^{1+h(p-1)}H_{C,1+h(p-1)}Y^h
     = L(x)^{-1}\sum_{h\ge0}p^{h-1}d_{1+h(p-1)}x^h.
$$
At $h=2$ the index $2p-1$ is a unit. At $h\ge3$ the index is less than $p^{h-1}$, so $p^{h-1} d_{1+h(p-1)}$ reduces to zero. This proves integrality of the right side. The substitution for $Y$ has integral inverse since its linear coefficient is one. The right side reduces to $\bar d_p x/(1+x)$. Set $V=x/(1+x)$ in the residue field; then $Y=V/(1-V)^p$, or $V=Y(1-V^p)$. Its unique solution based at zero is $\sum_{a\ge1}(-1)^{a-1}Y^{s_a}$, giving (3). The corresponding inert all-order row has its own binomial factors from the height-two horizontal period map.

There is also an integral approximation at every split depth. With $S_C,T_p$ the true elliptic logarithm sum and Gauss sum of the split local-index theorem, for every $a\ge1$ one has
$$
           c^{p^a}(p^a)!H_{C,p^a}
                            \equiv S_C/T_p\pmod {p^{a+1}} .          \tag{4}
$$
Use the same old phase on both sides as in (2) there. On the units $x^{p^a-1}\equiv[x]/x\bmod p^{a+1}$, by the principal-unit binomial expansion. On $p\mathbf Z_p$ the first integrand vanishes to valuation at least $p^a-1\ge a+1$. Integration against the bounded measure of $DG_C$ gives (4), in the normalized frame at the étale center. It bounds the depth needed to recover each digit of the specific ordinary Heegner logarithm. These identities do not prove nonvanishing of (1) modulo infinitely many distinct primes.
