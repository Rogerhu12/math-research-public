# The native tame projection on every wild cylinder and its exact limiting Gram mass

Let $\phi=\phi_+$ or $\phi_-$ be the fixed physical old vector in $\pi_{144}^B$ on the definite quaternion algebra $B$ of discriminant $3$. We use its full principal old level $180$, with right toric character at the old places specified in [the two oriented toric lines](2026-12-10-the-two-oriented-toric-old-lines-and-the-complete-mellin-transform-of-the-fixed-coefficient-144-vector.md). Its marked value is $\phi(1)=0$. On the old norm-one fiber $\mathcal X_1$ of $H\backslash G$, put
$$
               A=\operatorname{avg}_{s\in\mathcal X_1}|\phi(s)|^2>0 .
$$
Here and below $H$ is the group of twelve integral quaternion units, and $G=(\mathcal R/180)^\times$. The fiber average of $\phi$ itself is zero: the indicator of a norm fiber is a linear combination of norm characters, orthogonal to this cuspidal component. Average on $\mathcal X_1$ is uniform, since the finite principal-level model is $H\backslash G$ with its invariant measure.

Fix a sufficiently large good inert $p$. Set $e=2h-1$, $m=(p+1)/6$, $g=(1+p\delta)/(1-p\delta)$ for $\delta^2=-3$. For a Teichmüller norm-minus-one $x_0$, write $x=x_0\epsilon g^{-j}\bmod p^{2h}$ with $\epsilon\in\mu_{p+1}$ and $j\in\mathbf Z/p^e$. The actual value $X_h(\epsilon,j)$ is $\phi(p^{-h}M\bmod180)$ at the primitive quaternion of norm $p^{2h}$ whose kernel is $x$. Put
$$
       B_h(j)=\frac1{p+1}\sum_{\epsilon\in\mu_{p+1}}X_h(\epsilon,j).
$$
This average uses the trivial tame character throughout. By the actual six rotations proved in [the full-shell energy, last section](2026-12-10-the-exact-primitive-fourier-energy-and-the-old-state-frequencies-of-the-physical-coefficient-144-periods.md), it equals $m^{-1}\sum_{\epsilon\bmod\mu_6}X_h(\epsilon,j)$. Its relation to the original oriented graph is $b_h^{C,R_*}(j)=24(-1)^h(p+1)B_h(j)$ for the positive orientation, with $b_h^{R_*,C}$ for the negative one. The corresponding probability-normalized Fourier coefficient is
$$
                I_h(1,\chi)=p^{-e}\sum_j B_h(j)\chi(j).
$$

### Joint law retaining every physical old state

Fix $k\ge0$ and an index $j_*\bmod p^k$. As $h\to\infty$ with $p$ fixed and $j$ drawn uniformly from $j\equiv j_*\bmod p^k$, the old states of the $m$ selected lifts, one lift for each $\epsilon\bmod\mu_6$, converge jointly in distribution to $m$ independent uniform elements of $\mathcal X_1$. In particular the vector of their evaluations converges to $m$ independent copies of $\phi$ on that fiber. The assertion is about the selected representatives; the evaluations at the other five lifts of each are exactly equal to those of the representative. Individual old states of the six lifts need not be equal.

We use [Cornut–Vatsal, *CM points and quaternion algebras*, Documenta Math. 10 (2005), §§2.1–2.2, Definition 2.8 and Theorem 2.9](https://webusers.imj-prg.fr/~christophe.cornut/papers/documenta05.pdf). In their notation start with the actual definite rational $B$ ramified at $3,\infty$, split by $K$, and $P=p$ split in $B$. Choose the collection of reduction sets to be the singleton consisting of the empty set. The parity condition S2 is $0+1+1$ even, S1 and S3 are empty, and one can take $B_S=B$ with the identity local maps. Thus the finite-level reduction is projection from $K^\times\backslash B^\times(\mathbf A_f)$ to the actual definite Shimura set. Theorem 2.9 applies to arbitrary continuous functions at the full adelic level and hence to functions factoring through our principal compact open subgroup. Its fiber measure is the product of the invariant probabilities on the connected norm fibers (§2.2.1). No maximalization or Eichler-level assumption at $3$ is needed.

For each chosen $\epsilon$ take the reciprocity element of the idele supported at $p$ with unit component $a_\epsilon$ satisfying $a_\epsilon/\bar a_\epsilon=\epsilon$. Such a unit exists by unramified Hilbert 90; use the inverse reciprocity class if necessary to obtain the chosen geometric action. The classes used are pairwise distinct modulo the $P$-rational elements of Definition 2.8. Indeed a quotient component belongs to $K^\times\mathbf Q_p^\times$ only if its ratio to its conjugate lies in $K^\times$. Here that ratio is a root of unity, and the roots of unity of $K$ are exactly $\mu_6$. Conversely Hilbert 90 over $K/\mathbf Q$ realizes all these six rational ratios. Consequently the product-fiber conclusion of Theorem 2.9 applies simultaneously to the entire chosen set of $m$ classes.

Represent the base CM point at depth $2h$ by an adelic element trivial off $p$ whose local component carries the root to the vertex on the path to $x_0 g^{-j_*}$. One can take its determinant to be one: the primitive quaternion representative divided by $p^h$, inverted at $p$, is such a choice. These points belong to the same $p$-isogeny class and escape its compact subsets. For instance the local intersection with the CM algebra has order $\mathbf Z_p+p^{2h}\mathcal O_{K,p}$, since the torus stabilizer modulo scalars of a cyclic vertex at distance $2h$ consists of the units rational modulo $p^{2h}$. These local conductors are bounded on any compact subset at the fixed level.

For the averaging compact open subgroup of the abelian Galois group take the reciprocity image of finite idelic units, restricted at $2,3,5$ to units congruent to $1\bmod180\mathcal O_K$ and at $p$ to $1+p^{k+1}\mathcal O_{K,p}$. This is compact open: $K$ has class number one and these are finite-index restrictions on the product of local units. Off $p$ these components lie in the stabilizing level; at $p$ the ratios to conjugates range with Haar probability over $g^{p^k\mathbf Z_p}$ by the unramified logarithm. Thus the integration in Theorem 2.9 is exactly the uniform variation of the marked index in the stipulated congruence class. The finite projection of each connected-component coordinate stays equal to norm one: all changes at $p$ are units and may be removed from the norm class by the maximal level there, while the twists $a_\epsilon$ have no old components. This also keeps the old base state and its original cubic character. The probability on each finite norm fiber is the uniform one above. Applying Theorem 2.9 to the indicators of tuples of states proves the joint law.

### The native primitive Gram and a unit in every coarse cylinder

The preceding joint law gives, on each of the fixed coarse cylinders,
$$
 \lim_{h\to\infty}\operatorname{avg}_{j\equiv j_*\bmod p^k}|B_h(j)|^2
                    =\frac{A}{m}.
                                                                    \tag{1}
$$
There are $m$ diagonal contributions of size $A$ to the square of the unnormalized sum; owing to independence each distinct pair contributes $|\operatorname{avg}\phi|^2=0$. Take $k=0$ and project off the imprimitive characters. The local nonbacktracking identity for the two consecutive shells says that the expectation on residues $j\bmod p^{e-1}$ is $-B_{h-1}(j)/p$ for $h\ge2$, where the latter depends only on the index modulo $p^{e-2}$. This follows by summing the $p$ children of the odd vertex for each $\epsilon$ before taking the tame average. Parseval gives the exact difference of their two squared norms. Thus
$$
       \lim_{h\to\infty}\sum_{\operatorname{ord}\chi=p^{2h-1}}
                    |I_h(1,\chi)|^2
                =\frac{6(1-p^{-2})}{p+1} A .                         \tag{2}
$$
In particular for all sufficiently large $h$ at the fixed $p$, all primitive wild characters of that depth in the native sector give nonzero toric periods. Indeed one is nonzero by (2), and the fields of values of the untransformed rows are in $K$, disjoint from the totally ramified $p$-power cyclotomic fields. These are the periods with the given $\xi_{10}$ or its inverse and trivial additional tame character.

One also obtains an integral conclusion without estimating a complex norm by a $p$-adic one. Choose once an old state $s_*$ of norm one on which $\phi$ is nonzero. Outside a fixed finite set of primes $\phi(s_*)$ is a unit. In the joint law the event that one specified representative has state $s_*$ and *all the others* have state $1$ has limiting probability $|\mathcal X_1|^{-m}>0$. On that event $B_h(j)=\phi(s_*)/m$ exactly, since $\phi(1)=0$. Hence for every fixed coarse cylinder $j\equiv j_*\bmod p^k$, all sufficiently large $h$ have an index in it with raw oriented row
$$
                         b_h(j)=24(-1)^h\,6\,\phi(s_*).
                                                                    \tag{3}
$$
At the retained primes this is a unit. The pushforward of the $\phi$-boundary distribution onto the wild variable therefore has a depth-$e$ cylinder of exact valuation $-h$ inside every such coarse cylinder: its mass is $(-p)^{-h}(p+1)B_h(j)$. The root of unity orientation and the sixfold stabilizer have both been kept before the normalized quotient.

The convergence in (1)–(3) fixes $p$ first. No bound on the starting depth uniform in $p$ is supplied by this use of Theorem 2.9. The deep primitive mass and the unit cylinders do not determine the sum of the integer labels weighted by all the raw values, whose signed limit reads the original central derivative.
