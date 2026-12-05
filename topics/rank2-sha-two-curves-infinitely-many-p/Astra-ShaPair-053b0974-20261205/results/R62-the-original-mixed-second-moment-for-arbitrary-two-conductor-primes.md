# An original mixed second moment for every two conductor primes

Fix $E=E_d,\ d=137,219$, $K=\mathbf Q(i)$, $\mathscr D=-311$, $E^-=E_d^{(\mathscr D)}$. Let $p>3$ be a good study prime outside the finite exceptions of the fixed R59 maps. Let $q_1,q_2$ be any two distinct good primes congruent to $-1\bmod1244$, different from $p$, with $p\mid q_i+1$. They may be arbitrarily large. Let $L_i/K$ be the Gaussian degree-$p$ ring-class field at $q_i$, and $L=L_1L_2$. Their distinct total ramification gives $\operatorname{Gal}(L/K)=C_p^2$. Fix generators $s_1,s_2$, and a reflection $c$ inverting them. The two ring-class coordinates are $a,b\in k=\mathbf F_p$.

Use the actual R59 quartic source $E_{0,d}:y^2=x^3+311d^2x$, its fixed indefinite quaternion algebra of discriminant $2\cdot311$, and $u^4=-311,\ \tau(\sigma)=\sigma u/u$. Take the conjugate test and old character $\bar\tau=\tau^{-1}$, and the transport to the negative elliptic curve
$$
       h_-:E_{0,d}\longrightarrow E^-,\qquad (x,y)\longmapsto(u^2x,u^3y).
$$
Indeed its target coefficient is $-311^2d^2$ and $h_-^\sigma=[\tau(\sigma)^{-1}]h_-$. Take both complete $q_i$-neighbour stars, with all original old CM parents, old Gaussian weights and multiplicities. The fibre $Y(a,b)=s_1^a s_2^b Y(0,0)$ in $E^-(L)$ is the unaveraged trace of the matching two angular classes with that fixed old test and transport. A fixed old denominator clearing is understood. Work in the free point group when taking these traces; $E^-(L)[p]=0$, since $E^-(K)[p]=0$ for sufficiently large $p$ and $L/K$ is a $p$-extension. Thus all subsequent residues modulo $p$ are unambiguous. In each coordinate the full good Hecke correspondence on the chosen eigenmap has $a_{q_i}(E_{0,d})=0$, even with the other coordinate fixed. The old Hodge-class normalization is the one of R59. In particular
$$
                   \sum_aY(a,b)=0,\qquad \sum_bY(a,b)=0.                \tag{1}
$$

Define a genuine global class in the indicated point quotient,
$$
             Z_{12}=\sum_{a,b\in k} ab\,Y(a,b)\in E^-(L)/p.             \tag{2}
$$
Integer lifts for its coefficients give the same class. If $Z_{12}\ne0$, then $\Sha(E/\mathbf Q)[p^\infty]=0$. A single nonzero specialization in $E^-(k_r)/p$ at a good remote prime is sufficient. In the contrary direction if $\Sha(E/\mathbf Q)[p]\ne0$, the class (2) itself vanishes for **every** such pair, hence simultaneously so do all of its actual finite elliptic readings. This does not rely on independently random behavior at two auxiliary primes.

**The mixed rational directions.** For each $h\in k^\times$ use the order-$p$ quotient $t=a+hb$ with field $L_h$. Let $y_h(t)=\sum_{a+hb=t}Y(a,b)$; no factor $1/p$ is used. Then $y_h(t)=s^t y_h(0)$ for the quotient generator, and has norm zero. Set $F_h=L_h^c$, $A_h=\ker(\operatorname{Res}_{F_h/\mathbf Q}E\to E)$, and $A_h^-=A_h^{(\mathscr D)}$. Put $\varpi=i(s-s^{-1})$, $D=K(\zeta_p)$, $B=D^+$, and let $\lambda$ be the unique place of $B$ above $p$. Its degree and ramification index are both $e=p-1$.

For a nonzero free $y_h(0)$ its $D$-line has nonzero Fourier components at each $j\ne0$, since $K$ and $\mathbf Q(\zeta_p)$ are linearly disjoint. These are projections of the complete toric point; one does not assume in advance which entire eigenspace vanishes. Cai–Shu–Tian, Theorems 1.5–1.6, give nonzero central derivative of the full product. On the chosen Gaussian embedding the original factors for the conjugate test are
$$
 L(\psi_d(\epsilon_{\mathscr D}\circ N)\chi_h^j,z)\,
 L(\psi_d\chi_h^{-j},z),\qquad \chi_h=\chi_1\chi_2^h .
$$
Both new local characters are nontrivial. Each inert conductor place changes each fixed sign by a minus, exactly as in R60: the anticyclotomic conductor-one Gauss phase on a trace-zero residue is one, the unitary old $\psi_d(q_i)=-1$, and the common companion twist on the uniformizer is $\epsilon_{\mathscr D}(q_i^2)=1$. The other conductor character is unramified and trivial on $K_{q_i}^\times$, since the prime $(q_i)$ is rational principal in the other ring class group. Thus the signs after both changes are the original ones: negative companion odd, positive curve even. All the displayed first factors have simple zero, all second factors have nonzero central value. The CM rank-one and rank-zero results used in R59 apply to $A_h^-$ and $A_h$, respectively. The other elliptic projection is then zero on the free group, so the full unaveraged test height is the one on the stated $E^-$-point.

At the old places the R59 toric pairings are conjugated: at 2 the order-two phase is unchanged, at 311 the conjugate eigenline is the other actual summand of the depth-zero JL type, at 3 the four-term projector for $d=219$ has real coefficients, and the split $73/137$ newvector integral is the same for the conjugate unramified branch. At each $q_i$ the torus-mass-one normalized matrix coefficient is $q_i/(q_i+1)^2$; the two unaveraged full star sums multiply this by $(q_i+1)^2$. Thus the two moving factors give exactly $q_1q_2$, a $p$-unit even when $p^2\mid q_i+1$. All old stabilizer and Gaussian-unit factors are fixed, including the bounded diagonal unit quotient on combining the two local stars.

**The depth on a nonzero direction.** The conjugation argument of R59 works on both local stars at once: the rational normalizer returns each chosen unmarked $q_i$-neighbour by some unit in its local Gaussian torus. Hence before taking the directions the old scalar and the two rotations give $cY(0,0)=[\alpha]s_1^{b_1}s_2^{b_2}Y(0,0)$, with $\alpha$ in a fixed finite set in $K^\times$. This may equivalently be checked on the nontrivial mixed characters and inverted there, since (1) annihilates both axes. On any nonzero free component $\alpha\bar\alpha=1$. Choose the fixed Hilbert-90 multiplier $\gamma/\bar\gamma=\alpha$ and halve the rotation in each $C_p$, after one fixed denominator clearing; this gives a real point up to torsion. In particular in direction $h$ the index $d_h$ of the real rephasing of $y_h(0)$ in the rank-one $A_h^-(\mathbf Q)$ coefficient lattice is integral. Its split exponents coincide, or its inert exponent in the unramified quadratic coefficient extension is $d_h$. Multiplication by the indicated rotations and $\gamma$ preserves the full completed Gaussian lattice and every $\varpi^j$-divisibility. This is why (2) uses a *single* array with its actual phases, regardless of the rotation in an individual direction.

The integral augmentation polarization, self-dual isomorphism $b=h_0/\varpi$ and Fourier regulator of R59 apply to this same degree-$p$ norm kernel, now with the rank-one group on the negative side. Full multiplication of the displayed Rankin factors over every $j\ne0$ permits relabelling $j\mapsto-j$. The real field different has valuation $e-1$; the regulator embedding denominators $\prod p\varpi_j$ have valuation $e+1$. Thus the leading product divided by the true regulator and differential area has valuation $2+2d_h$. The integral Betti period comparison costs no $p$, and the fixed differential areas of $E$ and $E^-$ differ by a fixed algebraic $p$-unit. At each $q_i$ the inertia image in $L_h/K$ is all of $C_p$. The geometric $p$-component on each is the diagonal elliptic $p$-torsion; Frobenius at the rational $q_i$ has eigenvalues $+1,-1$ there, with the fixed negative twist interchanging them. Each of $A_h,A_h^-$ therefore contributes precisely $p$ at each of the two primes, for a total of $p^4$. The fine old, other local, and torsion factors are $p$-units by the same integral comparison. The two published $p$-primary BSD inputs in R59, for rank zero and rank one with CM and $p$ of either splitting type, therefore give the exact relation
$$
     \ell_\lambda\Sha(A_h)[p^\infty]+
     \ell_\lambda\Sha(A_h^-)[p^\infty]=2d_h-2.                         \tag{3}
$$
In particular $d_h\ge1$ at every nonzero mixed direction. There is no assumption that either of the two prime rows already realizes an active one-prime packet.

Write $w=\dim_k\Sha(E/\mathbf Q)[p]$. The common diagonal $A_h[\varpi]=E[p]$ and the R53 local comparison away from the two ramified conductors identify the usual mother conditions with those of $\varpi$-Selmer there, including the finite-flat comparison at $p$. The subgroup of $\operatorname{Sel}_p(E)$ with zero restriction at *both* $q_i$ injects into $\operatorname{Sel}_\varpi(A_h)$. Each finite local mother line has dimension one; thus the strict subgroup has dimension at least $2+w-2=w$. On this nonzero direction the positive $A_h$ has rank zero and no rational $\varpi$-torsion, so the resulting group is contained in $\Sha(A_h)[\lambda]$. In particular if $w>0$ the left side of (3) is at least one, which, since $d_h$ is an integer, gives $d_h\ge2$. This argument requires no parity assertion on a possibly infinite mother Sha.

**Recovering the same global mixed moment.** For any $h\ne0$, push the natural point quotient of $L_h$ to that of $L$. In the completed free norm-zero point group $\varpi$ differs from $s-1$ by a unit. If $d_h\ge2$, write $y_h(0)=(s-1)^2 v$ with $Nv=0$ in this group. Undoing any real rephasing does not affect the assertion in the full Gaussian lattice. Directly in the elliptic point module modulo $p$,
$$
 \sum_t t^2s^t(s-1)^2v
 =\sum_t\big((t-2)^2-2(t-1)^2+t^2\big)s^tv
 =2Nv=0.                                                               \tag{4}
$$
The identity in characteristic $p$ incorporates the wraparound endpoints. Torsion $y_h(0)$ also gives zero in this quotient. By (1),
$$
 \sum_t t^2 y_h(t)=\sum_{a,b}(a+hb)^2Y(a,b)
                   =2h\,Z_{12}\qquad \text{in }E^-(L)/p.               \tag{5}
$$
Consequently $w>0$ forces (2) to vanish, as asserted. Conversely, if (2) is nonzero, (5) shows that every $h\ne0$ is nontorsion and $d_h<2$, hence $d_h=1$ by (3). Both mixed primary groups vanish at every such direction and the positive central values and negative derivatives on all mixed angles are nonzero. The mother has $w=0$, which implies vanishing of its entire usual $p$-primary group.

**Finite-field entries.** For a third distinct good checker $r\equiv3\bmod4$ with $p\parallel r+1$, both degree-$p$ ring-class fields split completely over the Gaussian place $(r)$. Choose a place with rational Frobenius the chosen reflection. Before taking the partial trace all full marked points reduce over $k_r=\mathbf F_{r^{2f}}$ with $f$ bounded in terms of the fixed old level, since the rational scalar $r$ has trivial image in each new projective ring-class torus. Take $p\nmid f$ and
$$
 H_f=((-r)^f-1)/p,\qquad
 \mathrm{Frob}_{r^2}=[-r]\text{ on }E^- .
$$
Multiplication by $H_f$ identifies $E^-(k_r)/p$ with $E^-[p]$ since $v_p((-r)^f-1)=1$. For a real rephasing of the *whole* two-star, the second moment is in the Frobenius $+1$ line: both angular indices change sign under the reflection, and the shifts and the two lower marginal terms disappear by (1). Test this line by a nonzero $R\in E^-[p]^{\mathrm{Frob}_r=-1}$ in the Weil pairing. Alternatively both Weil coordinates can be retained before rephasing. With a generator of $\mu_p$, the resulting exact scalar is
$$
 \sum_{\text{old }b_0,\;u_1\in U_{q_1},\;u_2\in U_{q_2}}
     \operatorname{ind}_{q_1}(u_1)\operatorname{ind}_{q_2}(u_2)\,
     \log_{\zeta_p}e_p\big([H_f]\operatorname{red}_r
       F_{b_0}(x_{b_0;u_1,u_2}),R\big),                               \tag{6}
$$
where $U_{q_i}=\mathbf F_{q_i^2}^\times/\mathbf F_{q_i}^\times$, $F_{b_0}$ retains the actual elliptic map, transport and old Gaussian coefficients including the chosen common rephasing, and $x_{b_0;u_1,u_2}$ is the actual two-neighbour tuple. Each $\operatorname{ind}_{q_i}$ is the original quotient exponent. A different label origin contributes only the zero marginals. Residues may be computed after grouping the two traces; (2) itself is independent of $r$. The second local kernel orientation at a definite residual vertex is the transport of the original Gaussian torus along the first isogeny. Replacing (6) by an ordinary product of two unweighted Brandt matrices loses these exponents and that marking.

This is a common bilinear constraint on all pairs of moving conductors on the fixed negative elliptic word. The nonvanishing of such a complete mixed moment for infinitely many study primes remains open. Private R188 includes a prescribed mixed-direction point-depth comparison and a later arbitrary-pair scalar XY comparison on E39 at first tame depth (commit df274076ffcda6cf18ee567e9df4f18c2b9bd862, R188-appendix-original-fixed-kernel-and-first-tame-depth.md, blob 2429be38a14248bc188579bf7bc4831e8009c7ca), building on 957/R89 and its credited predecessors. Equations (1)–(6) here concern the global negative elliptic point quotient of the two present curves, allow arbitrary conductor p-valuations and retain its actual remote Weil entries. No general two-prime criterion is claimed as new. Sources for the fixed tests and primary formulas are R53, R57, R59 and R60, Cai–Shu–Tian (ANT 8 (2014), Thms 1.5–1.6), [Burungale–Skinner–Wan, Thm 2.11](https://doi.org/10.1007/s40316-026-00278-x), and [Burungale–Flach, Cor. 8](https://arxiv.org/pdf/2206.09874).