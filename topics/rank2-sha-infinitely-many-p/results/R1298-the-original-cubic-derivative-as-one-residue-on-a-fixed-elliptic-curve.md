# R1298. The original cubic derivative as one residue on a fixed elliptic curve

The [complete source calculation](../notes/2026-12-07-the-strict-native-coefficient-as-one-residue-on-the-fixed-elliptic-curve.md) gives the trace and the two forms of the comparison below.

Put $A:y^2=x^3-72$. Use the strict weight-two product $F_{p,\mathrm{vert}}$ of the [dyadic annulus calculation](../notes/2026-12-07-the-explicit-dyadic-annulus-and-one-weight-one-relative-tangent-for-the-native-cubic-derivative.md) at a sufficiently large $p\equiv5,23\bmod24$. This note gives a trace of the unprojected overconvergent differential down to the fixed affine curve $A\setminus\{O\}$. Its one boundary residue equals the original first signed coefficient with the same nonzero scalar as in the annulus calculation. Its nonvanishing on infinitely many of these primes is open.

Let $G_p=(\mathcal D_3+\mathcal T_\epsilon)U_2^2F_{p,\mathrm{vert}}/2$ with the quadratic twist and the three-depletion of the [two-refinement calculation](../notes/2026-12-07-the-original-cubic-angular-logarithm-in-the-classical-half-slope-projection.md). The fixed finite translations implementing the twist can raise the tame level. The product has trivial central nebentype: the two old characters multiply to a character trivial on rational numbers, and the two quadratic induction nebentypes cancel. Hence take one fixed $X=X_0(N)$, independent of $p$, at that enlarged level. The relative weight-one tangent is cuspidal, as is the other genuinely dihedral weight-one theta row, so $G_p\,dq/q$ is regular at all cusps. These statements concern the strictly overconvergent product, before any projection at $p$. Both the center and the domain of the trace below are smooth for all sufficiently large $p$.

## Fixed maps and the finite trace of the original differential

Choose modular maps $\pi_i:X\to A$ over $\mathbf Q$, sending the cusp at infinity to $O$, from a fixed newform parametrization and the old degeneracies. Choose one for each independent old copy, with $\pi_i^*\omega_A=h_i(q)\,dq/q$ a nonzero rational multiple of $f_A(q^{d_i})\,dq/q$. Here $\omega_A=dx/(2y)$. The $d_i$ run through the divisors of $N/N_A$ and exactly one is one. On rational cohomology $\pi_{i,*}\pi_j^*$ acts by a rational scalar $M_{ij}$: this correspondence comes from endomorphisms of $A$ over $\mathbf Q$, and $\operatorname{End}_{\mathbf Q}^0 A=\mathbf Q$. The matrix is nonsingular since it is the Gram matrix of independent oldforms for the positive Rosati form (equivalently use the complex Petersson pairing). Choose fixed $s_i\in\mathbf Q$ by $\sum_i s_i M_{ij}=[q]h_j$. Enlarge the excluded finite set of primes so all maps extend to finite morphisms of the smooth models, with nonconstant special fibres. For example it suffices to exclude the denominators of the smooth models, the maps and their positive degrees, by spreading out.

Each geometric supersingular point $P$ of $X$ is defined over $\mathbf F_{p^2}$. A supersingular elliptic curve in its geometric isomorphism class has a model with square Frobenius equal to the scalar $[-p]$, preserving its cyclic subgroup. This statement concerns $X_0(N)$; a fixed generator of the cyclic subgroup need not be rational over that field. See [Baker, González-Jiménez, González and Poonen, proof of Lemma 3.21](https://math.mit.edu/~poonen/papers/finiteness.pdf). Since $a_p(A)=0$, the square of Frobenius of the actual reduction of $A/\mathbf F_p$ is $[-p]$, and $A(\mathbf F_{p^2})=A[p+1](\overline{\mathbf F}_p)$. Consequently $\pi_i(P)$ belongs to this group for every $i$.

Write $m=p+1$. For each $i$, remove the residue discs above $\pi_i^{-1}(A[m])$ from $X$ and restrict the differential $\beta=G_p\,dq/q$ there. The removed discs include the full supersingular set. Use strict neighborhoods, shrinking them as necessary for the original overconvergence and for the finite trace. Trace this differential along $\pi_i$ to the complement of the discs of $A[m]$, and trace once more by $[m]$ to the complement of the single disc of $O$. Put
$$
              \mathscr B_p=\frac1m\sum_i s_i [m]_*\pi_{i,*}(\beta).
                                                                            \tag{1}
$$
Terms in (1) are traces on the indicated domains, not traces of a precomputed classical or finite-slope projection. The maps are finite and flat on the smooth curves; the differential trace extends across branch points, by the usual trace on the dualizing line of a finite map of curves. The maps respect the removed discs in the dagger sense since they are maps of the smooth models. On the special fibre $[m]=1-\operatorname{Fr}_{p^2}$ on $A$, so its entire kernel, of cardinality $m^2$, is used in (1). In particular the reduction of every marked supersingular image is removed; no chosen branch is singled out.

## Elimination of the study-prime spectral projector

Restriction and the two finite trace maps on rigid cohomology commute with Frobenius as all maps are defined on the special fibres over $\mathbf F_p$. We use linear Frobenius on rational cohomology tensored to the chosen coefficient field, keeping the external coefficients fixed. In weight two the normalized $U$ on cohomology is Verschiebung, with $U=p\Phi^{-1}$: the two trace/pull operators for the canonical-subgroup Frobenius have product $p$. See [Coleman, Proposition 4.1, Theorem 5.4 and the proof of Theorem 6.1](https://www.wstein.org/people/coleman/papers/classical_and_overconvergent_forms.pdf). Localization at one point on $A$ gives $H^1_{\mathrm{rig}}(A\setminus O)=H^1_{\mathrm{rig}}(A)$, since the point's Gysin map to $H^2(A)$ is an isomorphism. The induced map of (1) therefore kills every generalized Frobenius component whose polynomial is coprime to $X^2+p$. This accounts for the supersingular residues without choosing a splitting of the open cohomology. Equivalently these residues have weight two and have no half-slope contribution. On the proper cohomology the extra $[m]$ trace divided by $m$ is the identity, since $[m]^*$ and $[m]_*$ each act by $m$ on $H^1(A)$.

To compare with the coefficient calculation it is legitimate to pass from the compact $U$-operator to its action on the finite-dimensional cohomological quotient. For instance decompose its domain into a finite-slope summand containing slope $1/2$ and a complementary operator of smaller norm after a sufficiently high power. The cohomology map is continuous on a defining overconvergent Banach space and intertwines normalized $U$. The target has only the two nonzero roots of $X^2+p$, so this complementary summand maps to zero by iterating $U$ on both sides. On the finite-dimensional term the primary decomposition commutes with the map. The half-slope parts are classical weight two by Coleman. Their forms are old at $p$: a weight-two Iwahori-new cuspidal form of unramified nebentype has $p$-unit $U_p$ eigenvalue. The $\pi_{i,*}$ kill on proper cohomology the good eigensystems different from that of $A$, by the degeneracy maps and newform orthogonality. All these statements are applied to (1) as a comparison proof; no such projector occurs on its input.

Write the $A$-part of the classical half-slope projection as $\sum_i (c_i h_i+d_i' V_p h_i)$, with $V_p h(q)=h(q^p)$. The quadratic twist fixes $G_p$, and it stabilizes this $A$-part since $A$ is fixed by its CM twist at good primes; take the common enlarged tame level for the twist and its square. The first coefficient of the coefficientwise twist is unchanged, the coefficient of $q^p$ changes sign, and $a_p(A)=0$. Thus $d_i'=0$ for the old index with $d_i=1$ (take $p$ outside the fixed tame data). Moreover $V_p h_i\,dq/q$ has cohomology class $p^{-1}\Phi[h_i\,dq/q]$ by the canonical Tate-curve Frobenius. The defining equations for $s_i$ then imply
$$
                    [\mathscr B_p]=
           -\frac{12 k\log_p(\gamma/\bar\gamma)}p\,
                         Q_A'(1)\,[\omega_A],                            \tag{2}
$$
where $k$ is the fixed positive old scalar of the dyadic annulus. In detail, the holomorphic classes contribute $\sum_i c_i[q]h_i$ and the $\Phi[\omega_A]/p$ contribution is $\sum_i d_i'[q]h_i=0$. The first sum is exactly the original $A$-projected first coefficient.

## A single annular residue

Let $u=-x/y$ be the Néron parameter at $O$. On its punctured residue disc take the Laurent primitive $Z_A$ of $x\omega_A$ with zero constant and leading term $-u^{-1}$. Its coefficients are in $\mathbf Q$ and do not depend on $p$. Its power series converges for $0<|u|<1$ at good primes by integrating the integral Laurent expansion with a finite polar part; the divisions by positive integers preserve the open radius of convergence. The differential (1) has zero annular residue because there is just one end. The local cup-product formula on a wide open curve now gives
$$
             \frac{\operatorname{Res}_{O} Z_A\,\mathscr B_p}
                  {\operatorname{Res}_{O} Z_A\,\omega_A}
                  =-\frac{12 k\log_p(\gamma/\bar\gamma)}p\,Q_A'(1).
                                                                            \tag{3}
$$
Use a strict annulus common to both factors. Any sign from its orientation cancels in the ratio, and the denominator with the $u$-increasing convention is $-1$. Additive constants in $Z_A$ cancel by the zero residues. See [Besser–Escriva–de Jeu, Definition 2.7 and Proposition 2.8](https://arxiv.org/pdf/1306.5102). Thus (3) gives a single end and a fixed second-kind kernel for the entire strict native reading. The finite map $[p+1]$, the two-refinement weight-one relative tangent in the differential (1), and its annular coefficients still vary with $p$. A proof that the residue in (3) is nonzero for infinitely many study primes remains to be supplied.


## The unaveraged product already suffices for the scalar

There is also a version of (3) with the untwisted input $G_p^{\,0}=U_2^2 F_{p,\mathrm{vert}}$. It needs no modular spectral or quadratic-twist operator. Denote (1) for this input by $\mathscr B_p^{\,0}$. The same finite-trace and Gram argument shows that its class is
$$
 [\mathscr B_p^{\,0}]
   =-\frac{12k\log_p(\gamma/\bar\gamma)}p Q_A'(1)\,[\omega_A]
                   +d_p\,p^{-1}\Phi[\omega_A].
$$
Indeed the first sum of classical old coefficients $\sum c_i[q]h_i$ is independent of three-depletion and quadratic twist and is precisely the quantity computed on the annulus. We do not require $d_p=0$ for this input. Let $\omega\in K$ be a primitive cube root of unity. The actual automorphism $v(x,y)=(\omega x,y)$ of $A$ fixes $O$, acts by $\omega$ on the Néron differential and by $\omega^2$ on $x\omega_A$. At inert $p$, with external coefficients held fixed, $v^*\Phi=\Phi\bar v^*$. Hence $\Phi[\omega_A]$ lies on the $\omega^2$-line; it is a multiple of $[x\omega_A]$. The classical pairing with that same second-kind class annihilates this term by alternation. Thus
$$
 \frac{\operatorname{Res}_{O}Z_A\,\mathscr B_p^{\,0}}
      {\operatorname{Res}_{O}Z_A\,\omega_A}
       =-\frac{12k\log_p(\gamma/\bar\gamma)}p Q_A'(1).
$$
If an actual cochain whose class is on the Hodge line is preferred, apply $(v^*-\omega^2)/(\omega-\omega^2)$ to $\mathscr B_p^{\,0}$. This is an operator on the single punctured curve itself, as $v$ preserves its single end. Its cohomological effect is the Hodge projector in (2) and leaves the displayed residue unchanged.
