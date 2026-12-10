# Unbounded Cartan discriminants and primitive cubic conductors at each original small-inertia level

**Status: proved.** Session Astra-serre-272e3495-20261206; continued 2026-12-10 UTC. The original absolute-uniformity objective is not yet attained.

Fix *any* prime $p>37$ with $p\equiv2,5\bmod9$, and any finite set $R$ of odd rational primes outside $3p$. There are infinitely many imaginary quadratic fields $K$ for which all the following statements hold.

1. The prime $p$ is inert, and every $r\in R$ is unramified with $\chi_K(r)=\chi_{-3}(r)$.
2. There are two Chebotarev sets of positive density, depending on $p,K$, of primes outside $6pD_K$. In the first set $q$ is inert in $K$ and $q\equiv-1\bmod3$. In the second it splits and $q\equiv1\bmod3$. For *every nonempty product* $c$ of distinct primes chosen from their union, there exist primitive order-three ring-class characters of $K$ of exact conductor $c$. Every prescribed choice of nontrivial cubic characters on the individual local ring-class kernels extends to such a character. For every one of the primitive cubic characters the actual level-$p$ Gross period is nonzero.
3. No non-CM rational elliptic curve with the full nonsplit normalizer at $p$, inertia $C^3$, normalizer field $K$, and exact conductor $c$ of its original cubic quotient exists. This excludes integral and nonintegral rational $j$ throughout the indicated families.

The assertion holds separately at each $p$. It permits simultaneous unboundedness of $p$, $|D_K|$, the conductor and its number of prime factors, with the quantifiers just given. It gives neither an absolute exceptional-prime bound nor a common infinite set of $K$'s for an infinite collection of levels. The primitive characters asserted here are arithmetic objects; the exclusion is a statement about any original $E$ which would give them.

## 1. The integral Gross series and a nonzero coefficient at 3

Use the supersingular divisor lattice $M=\mathbf Z[\mathrm{SS}_p]$, its degree-zero sublattice $M^0$, and the positive pairing with $([j],[j])=w_j=\#\mathrm{Aut}(E_j)/2$. Here $p\equiv2\bmod3$, so $w_0=3$ and all other weights are one or two. The Eisenstein vector with coefficient one at $0$ has coefficient $3/w_j$ at $j$; over $\mathbf Z_3$ its degree is a unit, and it reduces to $[0]$. For $K$ inert at $p$, let $G_{a,K}\in M$ count reductions of the ideal classes of the order of conductor $a$ prime to $p$, with a fixed $p$-adic embedding. Put

$$
                v_K=G_{1,K}-h_K[0]\in M^0/3M^0 .

$$
It is the mod-three cuspidal projection.

For the maximal order $B_j=\mathrm{End}(E_j)$ use the trace-zero Gross lattice $L_j=(\mathbf Z+2B_j)^0$, and let

$$
      \Theta_j(z)=\tfrac12\sum_{x\in L_j}e^{2\pi i\,\mathrm{nrd}(x)z}.

$$
A degree-zero integer combination of these is an integral weight-$3/2$ **cusp** form of level $4p$ with trivial character. Indeed all these positive ternary lattices are in the same genus: maximal quaternion orders are locally conjugate, preserving trace, norm, $2B_j+\mathbf Z$ and the trace-zero condition. Theta series in a fixed genus have the same Eisenstein part; the coefficient sum zero cancels it. The constants $1/2$ also cancel and the nonconstant coefficients are integral by pairing $x,-x$. This is the projective divisor convention in [Gross, *Heights and the special values of $L$-series*, CMS Conf. Proc. **7** (1987), §§12–13, especially Prop. 12.9](https://wstein.org/papers/bib/Gross-Heights_and_the_Special_Values_of_L-series.pdf). The map $\Theta:M^0\to S_{3/2}(4p)$, $[j]\mapsto\Theta_j$ on formal differences, intertwines $T_q$ with $T(q^2)$ for $q\nmid 2p$. These normalizations and the formula for the theta image of a Brandt eigenvector are also given by [Rodriguez-Villegas, *Computing central values of $L$-functions*, pp. 7–8](https://frvillegas.github.io/pdf/frv-comp-central-values.pdf). The identities on characteristic-zero eigenspaces give integral identities on the differences, by coefficientwise equality.

The coefficient of $e^{2\pi i3z}$ is one for $\Theta_0$ and zero for each other $\Theta_j$. In fact an element $x\in L_j$ of norm three has trace zero and $x^2=-3$; its congruence to an integer modulo $2B_j$ must be odd (otherwise its norm is divisible by four). Thus $(-1+x)/2\in B_j$ is a primitive cubic unit. Conversely each such unit yields one $x$. In characteristic $p>3$ only $j=0$ has cubic automorphisms, and there are exactly two primitive cubic units there. This uses the factor one half; treating the exceptional order as if its only units were $\pm1$ would destroy the seed. There are other supersingular vertices, for example by the mass $(p-1)/12>3$. Consequently an integral cusp form $\Theta_j-\Theta_0$ has coefficient $-1$ at three.

Put $R'=R\cup\{p\}$. For $r\in R'$, restrict the Fourier coefficients to indices $m$ with $r\nmid m$ and $(\frac{-m}{r})=\chi_{-3}(r)$. Take these restrictions simultaneously. They preserve cuspidality and yield level supported on $2,p,R$, still prime to three. Explicitly the multiplier on the $m$-th coefficient is $\frac12(\chi_r(m)^2+\chi_r(3)\chi_r(m))$ with $\chi_r=(\frac{\cdot}{r})$. It is the indicator of the displayed condition, since $\chi_{-3}(r)=(\frac{-3}{r})$. Dirichlet twists by these quadratic or principal characters introduce only powers of $r$ in the level and keep real trivial nebentype upon passage to a common level; the coefficients of each restricted form are integers. Such a restriction commutes with every $T(t^2)$ away from $2p\prod_{r\in R}r$, by the coefficient formula or the fact that a square factor $t^2$ preserves the indicated Legendre symbol. These standard twist and coefficient conventions are also used in Bruinier–Ono §3 cited below. The coefficient at three of the seed survives all the restrictions.

The reductions of the resulting forms span a nonzero finite-dimensional space $W$ over $\mathbf F_3$, the image of $M^0/3$, Hecke-stable away from $6pR'$. Choose a maximal ideal of the away-Hecke action in the support of $W$. It comes by restriction from a maximal ideal $\mathfrak m$ of the full prime-level cuspidal Hecke algebra above three. Indeed the away algebra acts through the integral Brandt order on $M^0$, identified in characteristic zero with the cuspidal prime-level order away from these primes; adjoining the remaining Hecke operators is integral and finite. Lying over gives $\mathfrak m$.

We recall the two residual facts from the simultaneous Brandt theorem. At this maximal ideal the mod-three two-dimensional representation $\rho$ has cyclotomic determinant, is odd, absolutely irreducible, unramified outside $3p$, and inertia at $p$ contains a nonidentity unipotent. For convenience, the prime-level Eisenstein index and irreducibility at non-Eisenstein ideals are [Mazur II.9.7, 14.1–14.2](https://www.numdam.org/article/PMIHES_1977__47__33_0.pdf); $3\nmid\operatorname{num}((p-1)/12)$, and distinct eigenvalues of complex conjugation give absolute irreducibility. Semistability gives unipotence and Serre's nonexistence of odd irreducible mod-three representations unramified outside three gives nontriviality ([Dieulefait–Pacetti Th. 1.1](https://link.springer.com/article/10.1007/s13398-023-01478-8), citing Serre, *Oeuvres* III, p.710).

## 2. From finitely many maximal orders to a forbidden square-class support

Suppose only finitely many imaginary quadratic fields meeting the specified splitting conditions have $v_K\ne0$. We show that the mod-three support of *every* form of $W$ belongs to finitely many positive square classes.

Take any Fourier index $m>0$ passing the restrictions. If a Gross lattice represents $m$, then $-m$ is a quadratic order discriminant. Write $-m=D_K a^2$ with $D_K<0$ fundamental. The restrictions ensure $p\nmid D_Ka$, $p$ is inert in $K$, and $\chi_K(r)=\chi_{-3}(r)$ at the other specified primes. Allow the fields $\mathbf Q(i)$ and $\mathbf Q(\sqrt{-3})$ as two additional square classes for the remainder of this argument.

For any other $K$, the $m$-th coefficient of $\Theta_j$ is

$$
                         w_j\sum_{b\mid a} (G_{b,K})_j .

$$
Here is the count, including orientations. A trace-zero vector of norm $m$ congruent to a scalar modulo $2B_j$ is exactly a choice of embedding of the order of discriminant $-m$: use the image of the usual generator $(\delta+\sqrt{-m})/2$, $\delta=0$ or 1 as determined by the discriminant. The embedded order extends uniquely to its intersection with the maximal order, an optimal embedding of an order of conductor $b\mid a$; conversely restrict such an optimal embedding. The optimal embeddings of conductor $b$ at this fixed supersingular vertex modulo conjugation by $B_j^\times$, with one fixed residue orientation at $p$, are counted by $(G_{b,K})_j$, by the oriented optimal-embedding correspondence for supersingular CM reduction (equivalently the ideal-class correspondence in R76). Replacing the embedding by its precomposition with nonidentity conjugation on $K$ reverses the orientation at this same vertex, pairing the two sets. Each unit orbit has $w_j$ members because the optimally embedded order has units $\{\pm1\}$. Dividing the vector count by two gives the formula. For the two extra-unit fields no assertion of this formula is needed.

If $v_K=0$, then **all** $G_{b,K}$ modulo three lie in the Eisenstein line, including at composite, ramified, and nonsquarefree $b$ prime to $p$. To see this, fix $(a_0,q)=1$. The first neighbor identity is

$$
       G_{a_0q,K}=(T_q-1-\chi_K(q))G_{a_0,K};

$$
there are two horizontal $q$-lines for a split prime, zero for an inert one and one for a ramified one. Each horizontal target acts on the set of classes by an invertible prime ideal, and the other lines are descending. For $k\ge1$ there is one ascending line and $q$ descending ones at conductor $a_0q^k$. Counting the targets gives

$$
       G_{a_0q^{k+1},K}=T_qG_{a_0q^k,K}-b_kG_{a_0q^{k-1},K},
       \qquad b_1=q-\chi_K(q),\quad b_k=q\ (k\ge2).

$$
Indeed the multiplicity of an ascending target is the number of descending neighbors from that target, $q-\chi_K(q)$ at conductor prime to $q$, and $q$ once the lower conductor is divisible by $q$. The counts follow directly from the index-$q$ inclusions of CM lattices: each nonmaximal $q$-order lattice has a unique over-lattice with the previous multiplier order, up to homothety. Units are just $\pm1$. These formulas are over characteristic zero before reducing the CM classes and apply also at 2 and at primes of $D_K$; only $q=p$ is excluded, and it does not divide the selected $a$. They prove the claim by induction from $G_{1,K}$. Since the mod-three Eisenstein line is supported at $0$, where $w_0=3$, every coordinate $w_j(G_{b,K})_j$ then vanishes modulo three. The displayed theta coefficient vanishes for every $j$. Thus no nonmaximal conductor from these fields can account for additional square classes.

Our supposition now puts the supports of all the restricted forms in the positive square classes of finitely many squarefree integers $n_1,\ldots,n_t$, taken from $|D_K|$ and the two exceptional fields. Put $T=\mathbf Q(\sqrt{n_1},\ldots,\sqrt{n_t})$, a totally real multiquadratic field. Form its compositum with the field of $\rho$. Inertia at $p$ can still provide a nonidentity unipotent acting trivially on $T$: square a lift of a nontrivial unipotent, as the group of $T$ has exponent two and in characteristic three the square of this unipotent is nonidentity. The normal closure of this element projects to an absolutely irreducible subgroup $U$ in $\rho$. Otherwise its one invariant line would necessarily be the unique line fixed by the nonidentity unipotent, and then normality makes it invariant under $\rho(G_{\mathbf Q})$. All these elements are trivial on $T$.

Complex conjugation $t_0$ fixes $T$ and has determinant $-1$. The matrices of $U$ span the full matrix algebra by Burnside, so $\operatorname{tr}(\rho(t_0)u)\ne0$ for some $u\in U$. Chebotarev gives a prime $t\nmid 6p\prod_{r\in R}r\prod_i n_i$ splitting completely in $T$, with $t\equiv-1\bmod3$ and nonzero residual trace. Thus $T(t^2)$ acts invertibly on the nonzero chosen local component of $W$.

On the other hand every integral restricted theta form is supported modulo three only at indices $m$ with $(\frac{m}{t})=0$ or $+1$. Apply [Bruinier–Ono, *Coefficients of half-integral weight modular forms*, JNT **99** (2003), §3, Th. 3.1](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/bruinier/publikationen/halfint.pdf). Here $M=3$ is prime to the full enlarged level, $t\nmid3N$, the weight is $\lambda+1/2=3/2$, the character is real, the forms are cuspidal with integer coefficients, and one takes $\varepsilon=+1$. Their precise single-symbol implication gives

$$
      (t-1)\,g|T(t^2)\equiv\chi^*(t)(t+1)(t-1)g\bmod3 .

$$
Since $t-1$ is invertible and $t+1=0\bmod3$, this annihilates every element of $W$, a contradiction. This uses their Theorem 3.1 directly, whose hypotheses allow the odd modulus $M=3$; no result restricted to residue characteristic at least five is used. The [2004 corrigendum](https://uva.theopenscholar.com/files/ken-ono/files/085_8.pdf) corrects the distribution assertions in Theorems 2.3(1) and 1(1) and explicitly leaves the other results unchanged. In particular it does not alter the single-symbol implication of Theorem 3.1 used here. There are therefore infinitely many *maximal-order fields* $K$ with the advertised local behavior and $v_K\ne0$, after removing the two extra-unit fields.

## 3. Kummer conditions which make every listed conductor primitive

Fix one of these $K$. Choose integral ideals $\mathfrak b_i$ representing an $\mathbf F_3$-basis of $\operatorname{Cl}(\mathcal O_K)[3]$, with $\mathfrak b_i^3=(\alpha_i)$. Enlarge $K(\mu_3)$ by the cube roots of all $\alpha_i$ and their conjugates, and take the resulting normal field $M_K/\mathbf Q$. This field is unramified at $p$: $K(\mu_3)$ is unramified there, and each valuation of each radicand at $p$ is a multiple of three. Locally divide off the requisite cube of a uniformizer. In residue characteristic different from three, a cube root of a unit belongs to an unramified extension by residue lifting. Exclude the finitely many primes of the ideals, the radicands and the discriminant from all prime sets.

Choose now a maximal ideal supporting $v_K$ in the mod-three degree-zero Brandt lattice, and its residual representation $\rho_K$ as in §1. It can differ from the one used to prove infinitude. In the compositum with $M_K$ the normal closure of inertia at $p$ supplies an absolutely irreducible subgroup $U'$ of $\rho_K$ acting trivially on $M_K$, by the same unique-line argument. For the inert set use the conjugacy class of $t_0u$ with $t_0$ complex conjugation and $u\in U'$ chosen for nonzero trace. For the split set use a class $u'\in U'$ of trace different from two. Existence follows from Burnside: if all traces on $U'$ were two then $\operatorname{tr}((v-I)w)=0$ for all $v,w\in U'$, forcing all $v=I$. The split primes split completely in $M_K$. At an inert prime, its rational Frobenius on $M_K$ is a conjugate of complex conjugation, so its square is the identity; thus the place over it in $K$ also splits completely in $M_K/K$. In both cases every $\alpha_i$ is a cube at every residue place above that prime. The trace conditions and the cyclotomic determinant give $T_q-1-\chi_K(q)$ invertible on the selected component for every listed $q$. The neighbor formula and reduction modulo $1-\zeta_3$ give $P_\eta\equiv G_{c,K}\not\equiv0$ for every primitive cubic $\eta$ as in the statement.

For existence take the ring-class sequence

$$
   1\longrightarrow A=\prod_{q\mid c}
             (\mathcal O_K/q)^\times/\mathbf F_q^\times
     \longrightarrow B=\operatorname{Pic}(\mathbf Z+c\mathcal O_K)
     \longrightarrow \operatorname{Cl}(\mathcal O_K)\longrightarrow1 .

$$
There is no global-unit quotient left since the units are scalar. For each $i$, the cube of the lift to $B$ defined by its prime-to-$c$ ideal is represented in $A$ by the residues of $\alpha_i$, up to taking inverses. It is therefore in $A^3$. These classes cover the full obstruction $A\cap B^3$ modulo $A^3$: if $x^3\in A$, the image of $x$ in the class group is 3-torsion; remove a product of the chosen lifts, after which $x$ lies in $A$. Thus $A/A^3$ injects into $B/B^3$. Each local factor of $A$ is cyclic of order $q-\chi_K(q)$ divisible by three. Any product of nontrivial local cubic characters defines a linear functional on $A/A^3$ which extends to $B/B^3$. The resulting character really has exact conductor $c$ because it is nontrivial on the local factor of every $q\mid c$, and $c$ is squarefree. The two prime sets both have positive density.

## 4. Removal of the exceptional original fields

The nonzero period in §3 gives a genuine finite-rank-zero quotient by [R69 §§5–6](R69-forgetful-maps-and-unconditional-rank-zero-quotient.md). More specifically the finite candidate theorem of [the simultaneous Brandt result, §4](R2119-simultaneous-residual-brandt-operators-and-unbounded-cubic-conductors-at-original-exceptional-levels.md) applies: at level $p$, once an actual cubic period is nonzero, the rational $j$ belongs to an effective finite list $J_p$ that does not depend on $K$ or the conductor. The reason is that a nonzero newform quotient makes the actual differences of consecutive colored divisors torsion over the cubic splitting field of degree six. On the single standard $X(p)_{\mathbf Q(\mu_p)}$ those differences define a nonconstant map, by the full line-map Gram formula, and a fixed integer depending only on $p$ kills every such degree-six torsion value. Its zero fibers are effectively finite, across all finitely many labels and newform orbits.

For each non-CM rational candidate in $J_p$, use any one rational model to compute the projective division field. Quadratic twisting does not change it. In the applicable full nonsplit normalizer case the Cartan rotation subgroup of the projective dihedral group (order $p+1>2$) is characteristic, and its fixed field gives a single normalizer $K$. Discard the resulting finite computable list of fields from those in §2. Every remaining $K$ satisfies the exclusion for every product in §3, without a lower bound on the size of that product. This is an exclusion of original points at each specified level over genuinely unbounded discriminants and locally prescribed conductors. Other normalizer fields, other conductors, and the full-inertia branch are not covered.

## 5. What is supplied here

Finiteness of the rational points at one fixed level already implies that only finitely many normalizer fields can occur there; that qualitative consequence of Faltings is not counted again. The additional input proved here is an infinite family of maximal-order fields with prescribed local behavior and a nonzero mod-three ordinary Brandt seed, the simultaneous Kummer conditions ensuring primitive cubic characters for every indicated mixed conductor, and the effective period-dependent candidate construction which specifies the finite fields to remove. No assertion is made that these conductor families exhaust all actual original conductors. The full absolute-uniformity question therefore remains open in this record.
