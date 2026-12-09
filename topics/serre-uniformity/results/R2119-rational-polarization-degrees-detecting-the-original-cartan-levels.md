# Rational polarization degrees detecting the original Cartan levels

Status: proved structural reduction, with no unconditional absolute upper bound. Polarizations in this note are homomorphisms to the dual variety which are geometrically induced by ample line bundles. A polarization defined over the ground field need not be supplied together with a line bundle over that field.

This note uses the actual graph construction and the rational endomorphism conductor already proved in [R2119, a single rational abelian surface](R2119-a-single-rational-abelian-surface-and-the-global-uniformity-question.md). It does not re-count those constructions as new. The additional facts are the complete rational degree spectrum on these graph surfaces, an exact recovery of the original attained levels from its fourth-power part, and a quantitative lower bound for the smallest rational polarization.

## 1. The degree spectrum of one genuine rational graph surface

Let $E/\mathbf Q$ be non-CM. Let $\chi$ be a nontrivial quadratic character, and let $N>1$ be a product of attained Cartan powers $p^{a_p}$ at primes $p>37$ for which the original normalizer sign is this same $\chi$. At each $p^{a_p}\Vert N$ choose a unit of trace zero in the genuine unramified Cartan algebra acting on $E[p^{a_p}]$. Their product gives an invertible intertwiner
$$
 \tau:E[N]\longrightarrow E^\chi[N],
 \qquad g\tau g^{-1}=\chi(g)\tau
$$
after identifying the second factor with $E$ over $K=\mathbf Q(\chi)$. Put
$$
 B_\tau=(E\times E^\chi)/\Gamma_\tau,\qquad
 q:E\times E^\chi\longrightarrow B_\tau.
$$
This quotient and the map are defined over $\mathbf Q$. Let $u=\tau^2\in(\mathbf Z/N)^\times$. Its reduction at every prime divisor of $N$ is a nonsquare. The multiplier of $\tau$ for the Weil pairing is $\det\tau=-u$.

The complete set of rational polarizations on $B_\tau$ is in bijection, by pullback along $q$, with
$$
 (a,b)\in\mathbf Z_{>0}^2,\qquad a\equiv u b\pmod N.                 \tag{1}
$$
The corresponding pullback is $\operatorname{diag}(Na,Nb)$ relative to the product principal polarization, and its degree as a homomorphism is
$$
                         \deg\lambda=(ab)^2.                       \tag{2}
$$

Indeed $\operatorname{Hom}_{\mathbf Q}(E,E^\chi)=0$. A nonzero such homomorphism, after the twisting isomorphism over $K$, would be an integer endomorphism of $E$ fixed and negated by an element with $\chi=-1$, which is impossible in characteristic zero. Thus every rational polarization on the product is a positive diagonal pair $\operatorname{diag}(x,y)$. If it is the pullback of a homomorphism on $B_\tau$, its kernel contains $\Gamma_\tau$. Since each projection of this graph is the full $N$-torsion, $N$ divides both $x$ and $y$.

Write $x=Na,\ y=Nb$. The isogeny descent criterion now says precisely that $\Gamma_\tau$ be isotropic for this polarization. Its pairing on the graph is
$$
 e_N(x_1,x_2)^a e_N(\tau x_1,\tau x_2)^b
                         = e_N(x_1,x_2)^{a-u b}.
$$
It is trivial if and only if (1) holds. This proves necessity and sufficiency geometrically. The descended homomorphism is unique, because $q$ is an isogeny, and hence is defined over $\mathbf Q$. It is a polarization because its pullback is ample. Finally $\deg q=N^2$ and
$$
 (\deg q)^2\deg\lambda=(Na)^2(Nb)^2=N^4a^2b^2,
$$
which proves (2). Distinct pairs give distinct homomorphisms by injectivity of pullback.

These surfaces are geometrically principally polarizable; a principal polarization exists already over the actual quadratic field $K$. To check this even for non-squarefree $N$, at each $p^{a_p}$ choose a Cartan element $\alpha$ of norm $-1$ whose reduction is nonscalar. Such a reduction exists since there are $p+1$ norm-minus-one elements and at most two scalar ones; the norm lifts surjectively through the unramified quadratic algebra. The graph of $\alpha$ is maximal isotropic for $N$ times the product polarization. Its quotient has a principal polarization over $K$.

The graph quotients for $\tau$ and for $\alpha$ are isomorphic over $K$. Locally modulo $p^{a_p}$ write $\alpha=r+s\tau$, with $s$ a unit. A matrix in $\mathrm{GL}_2(\mathbf Z/p^{a_p})$ transports the first graph to the second. Its determinant can be corrected to one by a stabilizer of the first graph: that stabilizer is the unit group of the unramified quadratic algebra, and its determinants are its surjective norms. The Chinese remainder theorem and the elementary-matrix surjectivity of
$\mathrm{SL}_2(\mathbf Z)\to\mathrm{SL}_2(\mathbf Z/N)$ lift these transporters to one integral determinant-one matrix. Acting on $E_K^2$, it gives the asserted isomorphism. Thus the rational degree restrictions above persist despite a principal polarization after a quadratic extension.

## 2. Exact fourth-power index, including every original attained depth

For every positive integer $m$,
$$
 \boxed{\quad
 B_\tau\text{ has a }\mathbf Q\text{-polarization of degree }m^4
                         \iff N\mid m .
 \quad}                                                            \tag{3}
$$
Consequently the least such $m$ is precisely $N$. It is an invariant of the unmarked rational variety $B_\tau$, since its definition refers only to degrees of its rational polarization homomorphisms. No identification of $E,\chi,\tau$ is part of that definition.

To prove the nontrivial direction, (2) gives $ab=m^2$. Fix $p^h\Vert N$. Suppose first that $e=v_p(b)<h$. Congruence (1), with $u$ a unit, gives $v_p(a)=e$. Write $a=p^e a_0,\ b=p^e b_0$. Then $a_0b_0$ is a square and
$a_0\equiv u b_0\pmod p$, so $u b_0^2$ is a nonzero square modulo $p$. This contradicts the choice of $u$. Therefore $v_p(b)\ge h$, and (1) gives $v_p(a)\ge h$ as well. Since $ab=m^2$, one has $v_p(m)\ge h$. Doing this at every prime gives $N\mid m$.

Conversely, if $N\mid m$, choose
$$
                       a=N,\qquad b=m^2/N.
$$
Both are positive multiples of $N$, so they satisfy (1) and yield degree $m^4$.

Taking $N=P_\chi(E)$, the product of all the actual highest Cartan powers with sign $\chi$ in the earlier endomorphism-order theorem, recovers that entire product from one genuine rational surface. More generally every divisor of that product is realized in the same way. The exact assertion is not just a lower bound on the number of polarizations.

## 3. Some rational forms require a large polarization of any degree

Fix one actual exceptional prime $p>37$ of $E$, and vary the nonzero trace-zero $\tau$ at this prime. Then $u=\tau^2$ runs through all nonsquares in $\mathbf F_p^\times$. All the resulting rational $B_\tau$ are isomorphic over $K$ as unpolarized varieties.

For any real $X\ge1$, the number of pairs of positive integers with $ab\le X$ is at most
$$
 \sum_{a\le X}\lfloor X/a\rfloor\le X(1+\log X).
$$
For $X<p^2$, a pair satisfying (1) cannot have $p\mid ab$: divisibility of one factor forces that of both, giving $ab\ge p^2$. Thus every such pair represents at most one candidate $u=a/b\pmod p$. If
$$
                       X(1+\log X)<(p-1)/2,                         \tag{4}
$$
some nonsquare $u$ is not represented, and the corresponding genuine rational form satisfies
$$
                \min_{\lambda/\mathbf Q}\sqrt{\deg\lambda}>X.       \tag{5}
$$
For example, for all sufficiently large $p$ one may take
$X=(p-1)/(4(1+\log p))$. This gives an absolute positive constant $c_0$ with a choice of $B_\tau$ for which the minimum in (5) is at least $c_0p/\log p$.

The choice is among rational forms arising from the same original $E$ and the same original exceptional $p$, not among independently chosen elliptic curves. This bound concerns every rational polarization, not only the fourth-power degrees in (3).

### The same actual quadratic field gives a simultaneous linear bound

Write the common original field as $K=\mathbf Q(\sqrt{-d})$, with $d>0$ squarefree. Every actual coefficient prime $p\mid N$ is unramified and inert in $K$, by the original local theorem recalled in [R2118](R2118-full-depth-inertia-and-principal-ideals.md). In particular $p\nmid d$ and $-d$ is a nonsquare modulo $p$.

One may therefore choose the trace-zero intertwiner so that
$$
                              \tau^2=-d\pmod N.                    \tag{6}
$$
Indeed, at each $p^{a_p}$ the squares of trace-zero units in the unramified quadratic algebra are exactly the units whose reduction is nonsquare. Given one trace-zero unit, the ratio of its square with $-d$ is a square modulo $p$, hence a square modulo $p^{a_p}$ by Hensel lifting. Scaling and then applying the Chinese remainder theorem proves (6). The original character $\chi$ and the original curve have not been changed.

For this particular genuine rational surface, condition (1) becomes
$a+d b\equiv0\pmod N$. Since $a,b$ are positive integers,
$$
 d ab-(a+d b-1)=(a-1)(d b-1)\ge0,\qquad a+d b\ge N.
$$
Consequently
$$
               \min_{\lambda/\mathbf Q}\sqrt{\deg\lambda}
                              \ge \frac{N-1}{d}.                   \tag{7}
$$
The same construction applies to the entire highest-level product $P_\chi(E)$, with its fixed actual $d$. It gives a quantitative bound for a single rational polarization that simultaneously sees every attained prime power with that character.

There are also exact lower bounds on broad coefficient classes without a restriction on the varying field $K$. If a single original $p\equiv3\pmod4$, choose $\tau^2=-1$. The condition is $a+b\equiv0\pmod p$, whose smallest possible product is exactly $p-1$, attained at $(a,b)=(1,p-1)$. Thus
$$
                  \min_{\lambda/\mathbf Q}\sqrt{\deg\lambda}=p-1.
$$
If $p\equiv5\pmod8$, then $-2$ is a nonsquare. Choose $\tau^2=-2$; the same inequality with $d=2$ gives the exact value $(p-1)/2$, attained at $(1,(p-1)/2)$. These are polarizations on actual rational graph surfaces, not merely on the real examples below. More generally the first equality holds for composite $N$ all of whose prime divisors are $3\bmod4$, and the second for odd $N$ at whose prime divisors $-2$ is nonsquare. The counting argument above remains available for every original $p$, including $p\equiv1\pmod8$.

## 4. An equivalent uniform upper-bound problem

Let $\mathcal B$ consist of rational abelian surfaces which are rationally isogenous to $E\times E^\chi$ for some rational non-CM $E$ and some nontrivial quadratic $\chi$. One may restrict throughout to members which have a principal polarization over $\mathbf Q(\chi)$. The following statements are equivalent.

1. The original absolute Serre uniformity bound for all non-CM $E/\mathbf Q$ holds.
2. There is an absolute bound for $\min_{\lambda/\mathbf Q}\deg\lambda$ on this family.
3. There is an absolute bound for the least positive $m$ such that a rational polarization has degree $m^4$.

Statement 2 implies 1 by (4)–(5), applied at each actual exceptional prime. Statement 3 implies 1 directly by (3) with $N=p$. The constructions satisfy the indicated restriction to a principal polarization over the quadratic field.

For completeness the converse produces an actual rational polarization of fourth-power degree. Under Serre uniformity the already proved rational endomorphism-order result gives a fixed integer $C$ bounding the exponent $c$ of $D=B_1\cap B_2$, where $B_1,B_2$ are the intrinsic rational elliptic factors of $B$.

This $C$ bounds the whole conductor, including all small-prime depths. To recall why, use the absolute prime bound in Serre uniformity and put all smaller primes, including 2, in a fixed finite set. At each of them [Arai, Theorem 1.2](https://www.numdam.org/item/10.5802/jtnb.614.pdf#page=3) supplies a principal congruence subgroup of bounded level for every non-CM $E/\mathbf Q$. After restriction to any quadratic field, squares of image elements remain. Thus the two elementary unipotents at a uniformly bounded depth still occur, including at 2. The algebra they generate contains $\ell^{2a_\ell}M_2(\mathbf Z_\ell)$. For larger primes the full residual image gives the full matrix algebra by Nakayama. Taking $M=\prod\ell^{a_\ell}$ yields the uniform integral algebra bound at every prime. The lattice-saturation and second-factor reflection argument in the preceding endomorphism-order theorem gives $c\mid2M^2$. This is not just a bound on the prime-to-$37!$ part. Arai's Lemmas 2.3 and 2.8 also state explicitly the index-two restriction and the uniformity over all quadratic twists of a fixed non-CM invariant.

The addition map
$$
                         f:B_1\times B_2\longrightarrow B
$$
has kernel an anti-diagonal copy of $D$. Multiplication by $c$ kills that kernel and therefore descends to a genuine rational isogeny
$$
              g:B\longrightarrow B_1\times B_2,\qquad gf=[c].
$$
Writing $d=\deg g$, one has
$$
                   d=c^4/|D|\le c^4\le C^4.
$$
The rational product polarization $\operatorname{diag}(d,1)$ on $B_1\times B_2$ has degree $d^2$. Its pullback along $g$ has degree $d^4$. This proves 3, and also 2. This proof needs no descent of an individual geometric principal polarization.

The existence of the desired uniform upper bound in 2 or 3 is not established here. The earlier endomorphism conductor and invariant-class counts already supplied equivalent open upper problems; the present degree spectrum gives a numerical alternative with the original levels recovered exactly.

## 5. Why geometric principal polarizability and bounded splitting degree do not supply the upper bound

There is an explicit obstruction to an argument using only geometric principal polarizability, a product isogeny class, and quadratic splitting. Fix a non-CM real elliptic curve $E/\mathbf R$. For every prime $p\equiv3\pmod4$, choose a basis of $E[p]$ in which complex conjugation is $\operatorname{diag}(1,-1)$, and put
$$
                         \tau=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
$$
It anticommutes with complex conjugation, is invertible, has $\tau^2=-1$, and is nonsplit because $-1$ is a nonsquare modulo $p$. Thus it defines the real graph quotient using the nontrivial real quadratic twist of $E$. The same proof as §1 classifies its real polarizations by
$$
                          a,b>0,\qquad a+b=0\pmod p.
$$
Their smallest square-root degree is exactly $p-1$: every admissible pair has $a+b\ge p$ and $ab\ge a+b-1\ge p-1$, and $(1,p-1)$ attains equality. Yet the surface is principally polarizable over $\mathbf C$. These minima tend to infinity while the splitting extension has degree two.

The same construction can be realized over number fields of varying degree: start with one non-CM $E/\mathbf Q$, put $F_p=\mathbf Q(E[p])$, and take the fixed field of a genuine complex conjugation in $F_p$. Over that number field with the chosen real embedding the quadratic character is the one cutting out $F_p$, and the same matrix intertwiner works. This is not a counterexample over $\mathbf Q$ or over number fields of bounded degree. It explains why a proof of the required rational upper bound must use arithmetic beyond a real or geometric descent argument.

## 6. External upper estimates actually available

Gaudron–Rémond, [*Polarisations et isogénies*, Duke Math. J. 163 (2014), Theorem 1.1, pp. 2058–2059](https://lmbp.uca.fr/~gaudron/art13.pdf#page=2), provides a symmetric ample line bundle over the ground number field, with an explicit bound involving its degree, the dimension, and the stable Faltings height. Thus it is a genuine rational polarization bound here, but it retains the varying height of $B_\tau$.

Rémond, [*Conjectures uniformes sur les variétés abéliennes*, Q. J. Math. 69 (2018), Theorem 1.1 and the following discussion](https://www-fourier.univ-grenoble-alpes.fr/~remond/8573.pdf#page=1), derives a height-free bound from the uniform endomorphism-ring conjecture and distinguishes this from the unconditional height-dependent estimates. Neither source gives the unconditional bound needed in §4 for these varying rational surfaces. No conditional theorem in those references is used as a proved absolute exclusion.
