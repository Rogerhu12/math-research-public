# Which complete split translation families can have positive rank at every first character?

Let $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathbf Z[\omega]$ and take $E:y^2=x^3+1$ as the coordinate curve. Let $E_B:y^2=x^3+B$ denote an arithmetic label. On $E$ use the original differential $dz=dx/(2y)$ and the inversion-rigidified line of positive degree $d$. The two original first-character sections considered below are the degree-$90$ section $S$ of $E_{225}$ and the degree-$74$ section $F$ of $E_{37}$. Both are rotation invariant. Their origin values vanish and both arithmetic curves have two independent rational points.

We prove
$$
 L(E_{225\cdot13^3},1)\ne0,\qquad
 \prod_{B\in\{37,225\}}
 \left(\,|L(E_{B\cdot19^2},1)|+|L(E_{B\cdot19^4},1)|\,\right)>0.       \tag{1}
$$
Thus the quadratic completion at $13$ of the original $225$ row contains a rank-zero curve. For each of the two base curves, its cubic completion at $19$ contains a rank-zero curve. In contrast the genuine quadratic completion at $13$ of the $37$ row has two rank-at-least-two curves. All three assertions concern fixed curves. We also give a degree obstruction for candidate complete families before a rank search.

## The split-axis evaluation

Let $q=\gamma\bar\gamma\equiv1\bmod6$ be a split good prime coprime to $d$. Let $V$ be the nonzero old section, with its fixed compact first character at each old place, spherical at $q$. In degree $qd$ take
$$
 u_0=[\bar\gamma]^*V,\qquad u_t=T_{tP_0}u_0
 \quad(t\in\mathbf F_q),\qquad \langle P_0\rangle=E[\gamma].          \tag{2}
$$
Translations are lifted by the unique inversion-compatible splitting on the odd isotropic group. This lift acts on each fiber by an isomorphism. Thus $u_t(0)=0$ exactly when $V(\bar\gamma tP_0)=0$. The other isotropic acts with distinct additive characters since $q\nmid d$. These $q$ translates are the entire split Schrödinger space on the specified old vector. The six rotations preserve the lifts by uniqueness and permute $t$ by $\mu_6\subset\mathbf F_q^\times$. Evaluation at the origin is invariant under this permutation, since the linearization is fixed on the origin fiber. In particular $u_t(0)$ is constant on every unit orbit.

The torus scales the variable $t$. Relative to the common Weil splitting its trivial isotype has the two basis vectors $\delta_0$ and the constant function. Every other character of $\mathbf F_q^\times$ has multiplicity one, represented by its values on the nonzero elements and zero at $0$. Rotation invariance selects the characters trivial on $\mu_6$. In particular the nontrivial possibilities at $q=7,13,19$ number respectively zero, one, and two. On the two trivial old vectors the global first character is the original one. The origin value vanishes on both whenever $L(E_B,1)=0$. This follows directly from the global theta norm formula on that character for either local test. It does not require an eigenvalue formula for the unnormalized axis trace. When $V$ is rational in the physical frame, vanishing on $E[\gamma]$ implies vanishing on its conjugate $E[\bar\gamma]$ as well.

For clarity, if one of the numbers $u_t(0)$ is nonzero and the two old masses vanish, ordinary character orthogonality on $\mathbf F_q^\times/\mu_6$ gives a nonzero origin value on at least one *nontrivial* compact character. The underlying global assertion is the norm formula for the toric theta lift. In the adelic decomposition of the compact norm-one period the class number is one, by principality of every fractional $\mathcal O$-ideal of norm one. On the chosen compact eigenvectors the zero angular coefficient is the origin value in the physical sigma frame. A nonzero such value forces the primitive central Hecke value to be nonzero. At the new split place the nontrivial eigenvector is supported on $\mathbf Z_q^\times$, with its primitive residue character. Compact integration cancels this character, and translating the support by nonzero valuation makes it disjoint. This gives a nonzero local test factor, with primitive local Euler factor one. At the old places the prescribed compact character is transported by $[\bar\gamma]$; the new Hermitian scalar divided by the old one is the norm $q$. This is the same local transport, normalization of the splitting, and mass computation as in [the complete thirteen-translation test](2026-12-09-an-entire-thirteen-translation-test-on-two-fixed-curves-of-rank-at-least-two.md) and [its absolute theta norm comparison](2026-12-10-the-signed-selmer-orders-of-the-two-curves-in-the-full-thirteen-translation-test.md). The global norm formula is [Yang, Theorem 2.15](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf).

Here are the actual labels. At $13$ the sole new character is quadratic. The twist by $13$ has coefficient $13^3B$, with relative character $\chi_{13}\circ N_{K/\mathbf Q}$. Its split unit component is the Legendre character. The square root of $13$ belongs to $K_2$ and to $\mathbf Q_3$. At $5$ the quadratic character is unramified and stays trivial on $K_5$ since its residue degree is two. At $19$ the two characters are cubics. The extensions for coefficients $19^2B$ and $19^4B$ are given relatively by $\sqrt[3]{19}$ and its inverse Kummer character. The split uniformizer at $19$ has valuation one in $19$, hence the two local characters are the two distinct primitive cubics. The number $19$ is a cube in $\mathbf Q_2$, in $\mathbf Q_3$ since it is $1\bmod9$, and in $\mathbf Q_5$ by Hensel lifting from $\mathbf F_5^\times$. At the split old prime $37$ the relative character is unramified and leaves the old unit-orbit test unchanged. Thus the compact data, including the ramified marking at $3$, are precisely the named ones at every old place. An everywhere unramified finite ambiguity is trivial by $h_K=1$. Both first-character identifications use weight zero at infinity for the relative character.

Consequently, for these complete tests, simultaneous positive Mordell--Weil rank of every constituent forces $V$ to vanish on both split kernels: by the rank-zero direction of Gross--Zagier and Kolyvagin, positive algebraic rank implies vanishing of the central value. Conversely, exhibiting one nonzero mark and vanishing of the old central value gives a new nonzero primitive central value, hence algebraic rank zero on a corresponding fixed curve. This argument concerns the central value in characteristic zero.

## The two old divisors

The [six-sigma divisor of $S$](2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md) is exactly
$$
 E[3\sqrt{-3}]+2E[2\sqrt{-3}]+E[5]+E[2+3\omega]+E[2+3\bar\omega].
$$
The five displayed kernels have respective sizes $27,12,25,7,7$. Their nonzero points have orders supported on $2,3,5,7$. Thus $S$ evaluates nontrivially at *every* nonzero $13$- and $19$-axis mark. The physical degree-$360$ numerator is a nonzero scalar times $S(2z)$; multiplication by $2$ permutes all these marks. Formula (2) and the two vanishing old masses now give (1) for $B=225$.

For $F$, put $X=x^3$. In the original reduced sigma frame the exact factorization is
$$
 F=\sigma^{74}xD(X)Q_1(X),\qquad D=(X+1)(7X^2-4X+16)/7,
$$
$$
 13Q_1=(13X^4+52X^3+1536X^2+1024X+256)
        (X^4-212X^3+1248X^2+3136X-512).
$$
The first quartic cuts out precisely the two nonzero $13$-kernels modulo the six rotations. All irreducible rational polynomial factors in this formula have degree at most four.

For either prime $\lambda\mid19$, the three values of $x(P)^3$ on $(E[\lambda]\setminus\{0\})/\mu_6$ form a single Galois orbit over $K$. In fact $E$ has good ordinary reduction at $\lambda$, and $E[\lambda]$ is the height-one formal CM kernel at the place with this embedding. The generator polynomial $[\lambda](t)/t$ of its nonzero formal division points is Eisenstein up to a power-series unit: the linear coefficient of $[\lambda]$ is a uniformizer and the first unit coefficient is that of $t^{19}$. Weierstrass preparation gives the Eisenstein degree $18$. Hence local inertia is transitive on the eighteen nonzero points. The six rotations account for the whole fiber of $x^3$ there, as all marks have order $19$. Conjugation interchanges the two kernels. Their images under $x^3$ are disjoint since the two kernels are stable under each rotation and intersect only in $0$. Thus each $x(P)^3$ has degree six over $\mathbf Q$. It is neither a root of $D Q_1$ nor zero. This proves the nonzero $19$ evaluations for $F$ and finishes (1) for $B=37$. The computation uses the [original degree-$74$ rows](2026-12-07-two-rank-two-lines-at-thirty-seven-and-their-common-theta-factor.md) and their marked $13$-kernel factorization cited above.

## Degree tests for complete families

A rational rotation-invariant section $V$ with zero mass has order at least six at $0$, from the Taylor expansion in the additive coordinate. Suppose that, for each of a set of distinct good split primes $q_i$, both old-axis kernels belong to its divisor. This has been proved above whenever the separately completed families have only positive-rank constituents under the specified comparison. The nonzero points of all $2s$ kernels are disjoint. Consequently
$$
                       d\ \ge\ 6+\sum_{i=1}^s 2(q_i-1).               \tag{3}
$$
In particular the separate primes $7,13,19$ require $d\ge78$. At $7$ the two rotation-invariant vectors both have the original first character, so this prime imposes its twelve nonzero zeros automatically for a good spherical positive-rank source. There is no degree-$74$ positive-rank spherical source of this type whose *separate* $13$ and $19$ completions both consist entirely of positive-rank curves.

A tensor completion imposes a different condition. Write each $q_i=\gamma_i\bar\gamma_i$. Suppose the actual complete comparisons at the product include all split-axis pullback presentations, and all of their rotation-invariant constituents have zero mass. For each choice $\beta_i\in\{\gamma_i,\bar\gamma_i\}$ apply (2) with translations in $E[\prod_i\beta_i]$ to $[\prod_i\bar\beta_i]^*V$. The pulled-back endomorphism acts bijectively on this kernel. Averaging over the *diagonal* rotations preserves evaluation at $0$, so all values of $V$ on this kernel vanish. The union as the choices vary identifies by Chinese remaindering with the product of the unions at the individual primes. Counting its points gives
$$
                     d\ \ge\ 5+\prod_i(2q_i-1).                       \tag{4}
$$
For $13$ and $19$ the bound is $930$. Equation (4) expressly concerns the full joint completion; the separate comparisons alone give (3). Mixed characters whose individual rotation weights are nontrivial but whose product is trivial can occur at the product level. Testing only the separate fixed labels cannot remove those characters.

The marked quartic at a nonzero $2$-torsion point of the $225$ section remains a genuine nonzero local coefficient. Formula (1) explains why completion at these split primes cannot turn all translated evaluations of that section into arithmetic endpoints of positive-rank curves. On the $37$ pair, finiteness of a usual primary group for infinitely many study primes still requires nonvanishing of its actual signed endpoint on that set of primes.
