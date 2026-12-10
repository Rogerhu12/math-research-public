# Four actual CM character spaces from one archimedean cusp

**Proved.** Put $M=\mathbf Q(\zeta_3)$, $O=\mathcal O_M$, $A=A_1$, $A_x:Y^2=X^3+x^2$, $\kappa_x(g)=g(\sqrt[3]x)/\sqrt[3]x$ on $G_M$. Use a single CM type, so $\psi_{A_x}=\psi_0\kappa_x^{-1}$ with $\psi_0$ the algebraic Hecke character of $A$. Let $E/\mathbf Q$ be non-CM with actual nonsplit-normalizer prime $p$, and suppose both its rotation field and binary sign field are $M$. Then $p$ is inert. Write
$$
                  J=j(E)=27UV,\qquad U+V=16,\qquad
                  \chi_2=\kappa_{U/V},\quad \chi_J=\kappa_J .
$$
Here the orientation of the binary character may be chosen by exchanging $U,V$. These are precisely the two marked cubic characters from the two-torsion and the three pair partitions as in [the three-pair theorem](R2119-three-fixed-pairs-for-a-rank-zero-cardano-side-of-the-original-integral-invariant.md). We use the actual characters, not independent extensions.

Let $\theta$ have order $n=p+1$ on $T=(O/p)^\times/\mathbf F_p^\times$, with $\theta(\zeta_3)=\zeta_3^{-1}$. Write $\Xi_\theta=\theta(\psi_0\bmod p)$ on $G_M$, and $\theta_E$ for the same character on the original projective rotation, in the comparison marking. Let $A(\overline{\mathbf Q})_M$ denote the point module tensored over $O$ with $\overline{\mathbf Q}$ in the indicated CM embedding, with $G_M$ acting only on points. There is an absolute $C$ such that, for all sufficiently large $p$ with
$$
                     \log^+|J|> Cp\log(2p),                       \tag{1}
$$
**each** of the following characters occurs in $A(\overline{\mathbf Q})_M$:
$$
        \left(\Xi_\theta\,\chi_2^i\,\chi_J\,\theta_E^a\right)^{-1},
               \qquad i=\pm1,\quad a=0,-2.                       \tag{2}
$$
The points needed are defined over the compositum of the original and reference $6p$-division fields. For integral $J$, (1) is automatic for sufficiently large actual $p$ by [R2061, Part A (2)](R2061-mixed-period-lower-bounds-and-exclusion-of-the-fixed-cubic-matching-field.md). In that case $\theta_E=\Xi_\theta\kappa_b$ for the oriented class $b$ of the three-pair theorem: the residual comparison with $A$ is $\kappa_b^{-1}$ times a scalar sign, and $\theta$ acts by inversion on $\mu_3$. Thus the four corresponding Hecke characters, obtained by multiplying $\psi_0$ by the inverse of (2), are
$$
                \psi_{A_x}\Xi_\theta^k,\qquad
              (x,k)=(U,1),(V,1),(U/b,-1),(V/b,-1).                \tag{3}
$$
Indeed $\chi_2^{\pm1}\chi_J$ gives $\kappa_U^{-1}$ or $\kappa_V^{-1}$, and $-2\equiv1\bmod3$.

## 1. The finite marking type

Let $f_\theta$ be the theta newform of $\psi_0\Xi_\theta$. It has trivial nebentype by transfer: $\Xi_\theta$ is anticyclotomic on a projective rotation and trivial on rational ideles, and $\psi_0$ is from $A$. The CM character of $A$ on ideals prime to six sends an ideal to its generator congruent to one modulo $2(1-\zeta_3)$, in our CM type. This follows from the CM Frobenius formula since $A[2]$ and $A[1-\zeta_3]$ are rational over $M$ and the six units give all unit residues of this modulus. Thus the conductor at three over $M$ has exponent one (the nontrivial residue sign), the finite part at two is cubic, and projectivizing kills the inertia at three. At two the inertia character of $A$ is $\kappa_4$ since $A_4$ has good reduction. It cancels against the inverse from $\Xi_\theta$. At $p$ the finite character on residue units is $\theta$ or its inverse according to reciprocity, by the good supersingular CM character. Induction gives exact level $9p^2$.

Put $N=6p$ and use the full arithmetic curve $X(N)$ and the product $J_X$ of its component Jacobians. There is a rational map $\delta$ to $X_0(9p^2)$: from a basis $(P,Q)$ take the quotient by $\langle Q\rangle$, with the subgroup of order $9p^2$ in the image of $[N]^{-1}\langle P\rangle$. That image is cyclic of order $N^2$, as is seen on a complex lattice. The map is invariant under independent diagonal units. In the frame $(1/N,\tau/N)$ the quotient parameter is $\tau/N$ and the new subgroup is horizontal. Write $\omega_\theta$ for the pullback of the normalized differential, thus
$$
                    \omega_\theta=2\pi i f_\theta(\tau/N)d\tau/N .
$$
Let $r_g$ denote changing the basis on the right by $g$. Work with the full span of $r_g^*\omega_\theta$ on all components.

The finite local types at $2,3,p$ on the principal-congruence invariants are respectively
$$
                 1\oplus\mathrm{St}_2,\qquad W_3,\qquad R_\theta .
$$
Here $\mathrm{St}_2$ is the standard two-dimensional type of $\mathrm{GL}_2(\mathbf F_2)=S_3$, $W_3$ is the standard two-dimensional type on the three pair partitions, and $R_\theta$ is the finite cuspidal type with parameters $\{\theta,\theta^{-1}\}$. At two use the unramified induction restricted to the maximal compact. At three an inducing character of $M_3$ of conductor one with nontrivial residue sign changes on the conjugate uniformizer, so the parameter is irreducible. The even cuspidal type is unique by [the even resolvent theorem, §1](R2119-the-even-resolvent-and-positive-zeros-through-the-tame-order-four-obstruction.md). At $p$ this is the depth-zero cuspidal correspondence for induction from the unramified quadratic extension (see Emerton–Gee–Savitt, [*Lattices in the cohomology of Shimura curves*, 2015, §§1.9, 3.1–3.3](https://math.jhu.edu/~savitt/papers/pdfs/breuil-conj.pdf#page=12)).

For clarity the entire principal-congruence space of a depth-zero supercuspidal is its inflated cuspidal type: in the compact induction from center times maximal compact, each noncentral Cartan-decomposition stratum with positive relative exponent would require a finite unipotent invariant by conjugating the principal congruence, hence contributes none. The rational isogeny map places the newvector in this arithmetic realization, with no restriction to one determinant component in forming the finite group action. Equivalently the pullback commutes with prime-to-level isogenies, so multiplicity one gives the indicated automorphic representation.

## 2. The chosen CM line and its arithmetic descent

We give details because a mere decomposition of a tensor into two CM constituents need not tell which one carries the original point. Choose a period $\Omega$ of $A$ such that its lattice for the rational invariant differential is $\Omega O$. In [the common-period theorem](R2119-a-simultaneous-integral-period-lattice-for-the-full-level-cm-theta-rows.md) this period need not be real here: the calculation first conjugates the variable on the lattice $O$, then uses $E_1^*(\Omega z,\Omega O)=\Omega^{-1}E_1^*(z,O)$. This gives the identical period formula (2) there with the actual $A$; integrality and the Galois argument use its rational differential.

On the standard component $\omega_\theta=2\pi i\,\Theta_{h_\theta}d\tau$ in that theorem with $m=N$ and
$$
        h_\theta(a)=\frac{1}{6N}\frac{(\psi_0\Xi_\theta)((a))}{a}
$$
on $a\in O$ prime to $3p$, and zero on other classes in $(\sqrt{-3})^{-1}O/NO$. This is well defined by the conductor. Indeed each ideal has six generators, and multiplication by $a$ in the harmonic theta series recovers its coefficient. On the other components choose frames $(v/N,\tau/N)$ for units $v\bmod N$. The same formula holds by the diagonal invariance of $\delta$. More generally for any $r_g$ the formula on a specified component uses a fixed integral special-linear slash transformation. In fact multiply $\operatorname{diag}(v,1)g$ on the right by a diagonal unit to give determinant one and lift modulo $N$ to $\mathrm{SL}_2(\mathbf Z)$. In the analytic basis convention this gives the corresponding change of lattice variable; the choice is independent of $\theta$. Thus all components are treated by the same finite linear combinations of translates, and the slash matrices on their rows have a common polynomial denominator.

For $\sigma\in G_M$ write $u_\sigma$ for its CM scalar on $A[3N]$. The period action of that theorem gives
$$
                A_\sigma h_\theta
                   =\theta^\sigma(u_\sigma)\, h_{\theta^\sigma}.    \tag{4}
$$
Indeed $u_\sigma$ is one modulo $2(1-\zeta_3)$, so the finite factor from $\psi_0$ at $\bar u_\sigma^{-1}$ is trivial. The factor from $\Xi_{\theta^\sigma}$ there is $\theta^\sigma(\bar u_\sigma^{-1})=\theta^\sigma(u_\sigma)$ since the character is projective. Coefficient conjugation fixes $M$. This proves (4), and it holds with the same scalar after every rational relabeling by commutation with the slash matrices.

Here is an explicit realization in
$$
          \mathcal H=\operatorname{Hom}_{\overline{\mathbf Q}}(J_X,A)
                                         \otimes_O\overline{\mathbf Q}.
$$
The integrals of $\omega_\theta/\Omega$ on integral closed cycles belong to a finite Galois field $F$ over $\mathbf Q$ containing $M$, the relevant roots of unity and the coordinates of $A[3N]$. For $b\in F$ take the trace to $M$ of $b$ times these periods. By (4) these traced periods come from the holomorphic differential given by summing the corresponding coefficient conjugates with their scalar factors. After clearing denominators the periods are in $O$, so the differential before division by $\Omega$ integrates to an actual homomorphism to $A$. This uses the Jacobian universal property, algebraicity of maps of complex abelian varieties and invariance of the Hom group under extension of algebraically closed fields. Combining these rationalized homomorphisms for a basis of $F/M$ with its trace-dual basis gives $m_\theta\in\mathcal H$ having differential $\omega_\theta$. The coefficient-linear differential map is injective: on integral cycles the normalized periods of genuine homomorphisms are in $O$ and detect the homomorphisms, and this injection into a finite free $O$-module remains injective after scalar extension.

Let $\sigma_{\rm ar}$ act on the actual homomorphisms with exterior coefficients fixed. Coefficient conjugation alone by $\sigma^{-1}$ takes $m_\theta$ to the element with differential $\theta^{\sigma^{-1}}(u_{\sigma^{-1}})\omega_{\theta^{\sigma^{-1}}}$ by (4). Applying arithmetic and coefficient conjugation jointly then acts on the algebraic differential by $\sigma$; the seed is pulled back from the rational modular map and its normalized Fourier coefficients go to those of $f_\theta$. Since $u_{\sigma^{-1}}=u_\sigma^{-1}$, this proves
$$
                  \sigma_{\rm ar}m_\theta=\Xi_\theta(\sigma)^{-1}m_\theta .
                                                                    \tag{5}
$$
The same identity holds on the full translate span at fixed $\theta$, because $r_g$ is defined over $\mathbf Q$.

Let $P_0$ be the genuine full marking of $E$. Adjust its degree by subtracting the average of all cusps on its component, so the adjusted class $Z(P_0)$ transforms equivariantly; modulo torsion this equals $[P_0]-[c]$ for any cusp on the component by Manin–Drinfeld. For a map in (5) with pullback weight $\chi_d$ on the actual marked group over $M$, evaluation satisfies
$$
       \sigma\big(m(Z(P_0))\big)=
                   \Xi_\theta^{-1}(\sigma)\chi_d(\rho_{E,N}(\sigma))
                                             m(Z(P_0)).           \tag{6}
$$
Indeed $\sigma P_0=r_{\rho_{E,N}(\sigma)}P_0$. Formula (6) explains the inverse on the physical pullback line below. In particular one cannot pick one of two algebraic summands of the tensor product without checking the differential. All actual homomorphisms in the coefficient expansion are defined over $M(A[p])$ by (5): expand over a basis of the exterior coefficient field over $M$ and restrict to $G_{M(A[p])}$. The cusp and adjusted point require no more than the stated compositum.

## 3. Which line is seen from infinity?

Choose a complex uniformization at the large cusp of $E$ with $\tau$ in the standard fundamental domain. One may change the initial frame so this is the cusp at infinity on the standard component; the true torus and the low markings are transported by this same change. Put $t=e^{2\pi i\tau/N}$. The seed has first coefficient one in $dt/t$. At the chosen cusp its first-coefficient functional transforms by the primitive additive character of translation by one. Project the seed onto that character of the entire upper unipotent product. The resulting vector $w$ still has first coefficient one. This simultaneous additive eigenspace is a line: at two only the standard summand contributes, the three-type has the two nontrivial unipotent characters once each, and at $p$ use [the cuspidal overlap theorem](R2119-the-two-true-torus-lines-and-a-uniform-cuspidal-first-coefficient.md).

The binary standard summand has the two lines of the order-three subgroup. Each has squared overlap $1/2$ with the nontrivial unipotent line since the transposition interchanges them. Keep the pullback line $\chi_2^{-i}$.

At three use the modular cube root $j^{1/3}=E_4/\eta_{\rm Ded}^8$ with leading term $q^{-1/3}$, $q=e^{2\pi i\tau}$. This is a level-three function on a fixed full component, defined over $M$. Indeed its transformation under $\mathrm{SL}_2(\mathbf Z)$ is a cubic character taking translation to $\zeta_3^{-1}$ by the expansion and the identity of cubes. It factors through level three: the abelianization has order 12 and the cubic quotient is realized by $\mathrm{PSL}_2(\mathbf F_3)=A_4$ modulo its four-group. The rational expansion at the standard full cusp gives the stated field by the $q$-expansion principle. Equivalently the cube root can be taken from the three-line resolvent. It defines a character on the special-linear marking group at 3, whose pullback along the actual marking over $M$ is $\kappa_J$, since its nonzero value at $P_0$ is a cube root of $J$.

Now translate by $2p$. It acts trivially on the other two markings. On the cube root its factor is $\zeta_3^{-2p}=\zeta_3^{-1}$, whereas the first-coefficient line has factor $\zeta_3$. Reversing the convention for the deck translation inverts both. These two characters on the cyclic order-three quotient are therefore opposite, and the retained pullback line is precisely $\chi_J^{-1}$. No choice of the orientation of a complex root of $J$ changes this conclusion.

At $p$ use the torus projector to $\theta^{-a}$ in the actual frame. Combining all three commuting projectors into $P_{i,a}$ gives, by the rank-one identity of the overlap theorem,
$$
                      a_1(P_{i,a}w)=\tfrac12 H_\theta .
$$
For each $i,a$ choose a primitive $\theta$ in the indicated half orbit with $H_\theta\ge1/(2n)$. The pullback character in (6) is exactly $\chi_2^{-i}\chi_J^{-1}\theta_E^{-a}$. The calculation does not require linear disjointness of the three marked fields.

## 4. A single quotient and a bounded torsion multiplier

Fix $i,a$ and suppose the corresponding character space in (2) is zero for one primitive $\theta$ in the indicated half orbit. It is zero for that entire half orbit: the primitive exponents in one nonzero class modulo three are transitive under coefficient conjugation fixing $M$, and the point module is obtained by scalar extension over $M$. Use all translates of the seeds for those parameters, projecting each to the corresponding three pullback lines, **without** requiring a particular additive line. By (4) these spaces in $\mathcal H$ together are stable under exterior coefficient conjugation fixing $M$: the low characters are fixed, the torus projector is conjugated along with its seed, and the extra scalar is a unit. Therefore they descend to an $M$-subspace of $\operatorname{Hom}(J_X,A)\otimes_O M$. By (5) this subspace is defined geometrically over $M(A[p])$.

Clear denominators in a basis and take $B$ to be the quotient by the identity component of the common kernel of the resulting actual homomorphisms. This quotient is defined over $M(A[p])$ and is isogenous there to a power of $A$: the image in the product of copies of $A$ has that property, or one can successively project to independent coordinates. Its differential pullback contains every selected row. By (6) the chosen $Z(P_0)$ is killed modulo torsion by all those maps. The image of $[P_0]-[c]$ in $B$ is therefore torsion over
$$
                          L=M(E[6p],A[6p]),
$$
taking the cusp of the selected component; full-level cusps are defined over the cyclotomic field. Passing to the connected-kernel quotient introduced no uncontrolled multiplier here: we now bound torsion on $B$ directly.

Choose primes $\ell_1\equiv-1\bmod 6p$ and $\ell_2\equiv-1\bmod 6p\ell_1$ of size $p^{O(1)}$ by Linnik's theorem on the least prime in a progression. They are distinct and inert in $M$. Any Frobenius lift at either prime on $E[p]$ is outside the actual Cartan and squares to $-\ell_i I=I$ modulo $p$. On $A[p]$ one has the same square by inert CM reduction. On the six-torsion the exponent divides 24 because the exponents of $\mathrm{GL}_2(\mathbf F_2)$ and $\mathrm{GL}_2(\mathbf F_3)$ divide 24. Thus each residue degree in $L$ divides 24, also in the presence of ramification. Over $L$ the quotient has good reduction there by isogeny to $A^{\dim B}$. On all prime-to-$\ell_i$ Tate modules the 24th power of rational residue Frobenius acts by $\ell_i^{12}$: this holds on the reference by $F^2=-\ell_i$ and on the isogenous quotient by the rational Tate-module identity, hence also integrally. More precisely this is the power $24/f_i$ of residue Frobenius over $L$ for residue degree $f_i$. Prime-to-residue-characteristic injection at the two primes shows that
$$
                      m_*=(\ell_1^{12}-1)(\ell_2^{12}-1)=p^{O(1)}
$$
annihilates $B(L)_{\rm tors}$.

As the kernel is connected, $H_1(J_X,\mathbf Z)\to H_1(B,\mathbf Z)$ is surjective. Thus there exists **one** integral homology vector $\gamma$ on the components of $X(N)$ with
$$
                 \int_\gamma \omega=m_*\int_c^{P_0}\omega           \tag{7}
$$
for every differential in the selected space, using one fixed path from the cusp. This follows by lifting the period represented by the multiple of the path in $B$. It is not a separately chosen period for each form.

## 5. The incompatible archimedean estimates

Use the differential $P_{i,a}w$ of §3 in (7). Its coefficients in the group operators are products of the normalized character averages for the unipotent group and the three physical projections. Their common denominator is polynomial in $p$ and their sum of absolute values is at most one at every conjugate embedding. In the theta realization of §2 each seed coefficient is bounded by $1/(6N)$ and the slash matrices are unitary with a common polynomial denominator, by the common-period theorem. Thus the coefficients of all the resulting lattice rows have a common denominator $p^{O(1)}$ and their absolute values, on every component at every conjugate, are $p^{O(1)}$. Equation (4) and the conjugation of the projectors put every such period conjugate in the same space to which (7) applies.

In the parameter $t$ at $c$ all these differentials have series $\sum_{j\ge1}b_jt^j dt/t$ with
$$
                          |b_j|\ll p^{C_1}(1+j)^{C_1}
$$
for an absolute $C_1$. Indeed in $\Theta_h$ only lattice vectors of norm $j$ can contribute, there are $O(1+j)$ such vectors even in $(\sqrt{-3})^{-1}O$, and the harmonic and change-of-parameter factors are at most $\sqrt j$ and $N$. Fractional exponents cannot remain since the differential descends at width $N$. Use the cusp path. We have $|t|=\exp(-(\log|J|+O(1))/N)$ there. Thus (1) with sufficiently large absolute $C$ makes every conjugate of the common normalized period in (7) smaller than the reciprocal of its common polynomial denominator, including the factor $m_*$ and fixed period scaling. By the common-period theorem the period is zero.

On the other hand for the chosen member the integral on the right before multiplication is
$$
                    b_1t+O(p^{C_1}|t|^2),\qquad |b_1|\ge1/(4n)
$$
by §3. Enlarging $C$ once more makes it nonzero. The contradiction applies separately to each $i,a$ and proves (2). The coefficient-conjugacy argument gives each $\theta$ in the half orbit even though the first-coefficient maximum may be attained at different members.

This is a statement of nonzero actual character spaces, not a lower bound for their multiplicities in case two characters coincide. It uses no uniform upper bound on the number or size of the primes dividing $U,V$.
