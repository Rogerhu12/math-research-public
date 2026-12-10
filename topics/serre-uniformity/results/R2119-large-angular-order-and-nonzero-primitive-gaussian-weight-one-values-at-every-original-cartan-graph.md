# Large angular order and nonzero primitive Gaussian weight-one values at every original Cartan graph

**Proved.** Let $p>37$ be a nonsplit Cartan exceptional prime of a non-CM elliptic curve $E/\mathbf Q$. Fix its actual Cartan algebra $\mathcal F\subset\operatorname{End}(E[p])$. For every nonscalar $\alpha\in\mathcal F$ of norm $-1$ take the principally polarised graph quotient $B_\alpha$. Use the original complex period $\tau$ in a real period basis $E(\mathbf C)=\mathbf C/(\mathbf Z+\tau\mathbf Z)$, so conjugation takes the form $C=\left(\begin{smallmatrix}1&s\\0&-1\end{smallmatrix}\right)$, with $s=0$ or $1$ after translation.

Set $\mathcal O=\mathbf Z[i]$, $T=\ker(N:(\mathcal O/p)^\times\to\mathbf F_p^\times)$, and $n=\#T=p-(\frac{-1}{p})$. We call the restriction of a local Gaussian ray character to $T$ its angular character. This Gaussian torus comes from the norm in the binary theta series, independently of the quadratic field cut out by the original Cartan normalizer. A value of a weight-one modular form is evaluated with its specified level translate. It is a holomorphic modular-form value at a marked elliptic curve, not a central $L$-value.

**Theorem.** In the Gaussian Hecke-theta expansions of the ten even theta nulls of each fixed $B_\alpha$, retain those terms with nonzero coefficient and nonzero value, reducing imprimitive theta series to primitive Hecke forms and their degeneracy translates. Give the constant term, when used, the trivial angular character. The common kernel of the quotients of all the surviving angular characters is contained in $\{1,-1,i,-i\}$. In particular their quotients generate a character group of order divisible by $n/4$. Their individual orders have least common multiple divisible by $n/4$.

Thus every odd prime power dividing $n$ occurs in the order of an actual nonzero angular character, and the full 2-part of $n/4$ also occurs. Some angular order $m$ is $\gg\log p$. The primitive weight-one modular levels have bounded 2-part and odd part dividing $p^2$. When $p\equiv3\bmod4$, any nontrivial angular character produces an actual primitive Gaussian cusp form with exact odd level $p^2$ and supercuspidal $p$-component. When $p\equiv1\bmod4$ it produces a Gaussian cusp form with principal-series $p$-component and exact odd level $p$ or $p^2$.

If $m>1$ occurs, at least $\gg\varphi(m)$ pairwise different primitive Gaussian eigensystems take nonzero values at the same translated marking as one such term, with absolute implied constant. Thus for inert $p$ the number of distinct supercuspidal eigensystems so obtained is $\gg\log p/\log\log\log p$ for sufficiently large $p$. This counts distinct complex eigensystems; they may belong to one coefficient-field orbit.

## The Gaussian rotation orbit

Write $\alpha=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$ in the chosen basis $1/p,\tau/p$. Here $c\ne0$. The [graph polarisation calculation](R2119-all-principal-polarisations-on-the-original-cartan-graph-quotient-and-its-rational-forms.md) shows that two norm-minus-one graphs give geometrically isomorphic polarised surfaces precisely when a signed permutation $M\in O_2(\mathbf Z)$ takes one graph to the other. The [cubic cross-ratio and theta calculation](R2119-cubic-cross-ratios-and-forced-reduction-divisors-for-the-original-cartan-polarisations.md) gives the period matrix
$$
      \Omega_\alpha=(\tau I+B)/p,\qquad
      B\equiv c^{-1}\begin{pmatrix}-d&1\\1&a\end{pmatrix}\pmod p .
$$
It follows directly by using the period exponents $(Y,cX+dY)$ of a graph vector with first elliptic coordinate $(X+\tau Y)/p$. The real period lattice is $\mathbf Z^2$, and the pullback of the Riemann form is $p$ times the product form.

Complex conjugation acts on the original nonsplit Cartan by its nontrivial involution. Comparing
$$
 C\alpha C=\begin{pmatrix}a+sc&s(a-d)+s^2c-b\\-c&d-sc\end{pmatrix}
       =\begin{pmatrix}d&-b\\-c&a\end{pmatrix}
$$
gives $d=a+sc$. Also $r=b/c$ is independent of the nonscalar element of $\mathcal F$, as $\mathcal F$ is spanned by the identity and any one such element. Consequently all the matrices $B$ have trace $-s$, determinant $-r$, and nonsquare discriminant $s^2+4r$. Indeed the discriminant of $\alpha$ is $c^2(s^2+4r)$. Every symmetric matrix with this trace and determinant occurs: its off-diagonal entry is nonzero because its characteristic polynomial is irreducible; that entry recovers $1/c$ and the diagonal entries recover $a,d$, with $b=rc$. These data give an element of $\mathcal F$ of determinant $-1$.

Identify $T$ with $SO_2(\mathbf F_p)$ acting by multiplication on $\mathcal O/p$. For $u\in T$, $B_u=u^tBu$ again gives an actual polarised graph. If this graph is geometrically isomorphic to the one for $B$, then $B_u=M^tBM\bmod p$ for some $M\in O_2(\mathbf Z)$. Indeed a signed permutation transforms the graph lattice $\mathbf Z^2+(\tau I+B)\mathbf Z^2/p$ by this congruence, with transpose convention immaterial since all signed permutations and their inverses are allowed. The centralizer of $B$ in $O_2(\mathbf F_p)$ is $\{\pm I\}$: every matrix commuting with $B$ is a polynomial in the symmetric $B$, and a symmetric orthogonal matrix in the field $\mathbf F_p[B]$ has square one. Hence $u=\pm M\bmod p$; taking determinants gives $M\in SO_2(\mathbf Z)=\{\pm1,\pm i\}$. There are $n/2$ different matrices in a $T$-orbit. Only rotations in $\mu_4$ can return it to the same polarised isomorphism class.

## Character expansion with the same dyadic data throughout

Choose the symmetric integer lifts $B_u$ all congruent to zero modulo eight. Their reductions modulo $p$ are the displayed $u^tBu$, and each gives a valid period matrix of its own graph. The ten even theta values include no zero at the original points: an effective even theta characteristic of degree one on a smooth genus-two curve is impossible. For $y=(\Re z,\Im z)\in\mathbf Z^2$, the theta expansion has the form
$$
 \theta_{\epsilon,\delta}(\Omega_\alpha)
  =\sum_{z\in\mathbf Z[i]} w_{B,\epsilon,\delta}(z)\,
                 \exp(2\pi i\tau N(z)/(8p)),\qquad
 w_{B,\epsilon,\delta}(z)=
 \mathbf1_{y\equiv\epsilon(2)}e_{8p}(y^tBy+2p\,y^t\delta).
$$
The same formula applies to $B_u$. Let $\tilde u$ be the unit modulo $8p\mathcal O$ equal to $1$ at $8$ and to $u$ at $p$. Chinese remaindering and the quadratic formula show
$$
                  w_{B_u,\epsilon,\delta}(z)=
                  w_{B,\epsilon,\delta}(\tilde u z).
$$
This holds on all residue classes, including nonunits when $p$ splits.

Separate $z=0$. For each ideal $\mathfrak d\mid(8p)$, sum over $((z),(8p))=\mathfrak d$. Divide $z$ by a fixed generator $\gamma$ of $\mathfrak d$; the residual weight is a function on the units modulo $(8p)/\mathfrak d$. Expand it as a finite sum of multiplicative characters $\nu$, averaging over the four Gaussian units so that only unit-trivial global characters survive. The $u$-translate multiplies the Fourier coefficient of $\nu$ by $\nu(\tilde u)$. This is exactly the restriction to $T$ of its $p$-part, with the trivial character on any missing component at $p$. The accompanying Gaussian Hecke series is evaluated at $N(\gamma)\tau/(8p)$. Removing omitted Euler factors expresses an imprimitive term in primitive series and their degeneracy translates. Neither this operation nor combining identical terms changes their angular multiplier. For the trivial character one can equivalently keep the unweighted binary theta series with its usual constant term.

For the given $B$, let $D$ be the common kernel of quotients of all angular characters with nonzero contribution to at least one of the ten theta values. A constant contribution has the trivial character. If $u\in D$, every surviving summand in all ten coordinates is multiplied by the same scalar. The projective theta-null vectors for $B$ and $B_u$ therefore agree. The ten even theta nulls determine the polarised genus-two surface (for instance by Thomae's formula recovering the six branch points, or the theta-null map on $\mathcal A_2(4,8)$). The first section forces $u\in\mu_4$. This proves the kernel assertion. As $T$ is cyclic of order $n$, its quotient-character subgroup has order $n/|D|$. If one of its prime-power divisors divides the order of a quotient of two characters, at least one of the two already has that prime power in its order. Equivalently apply this to the exponent of the full set of individual characters. Finally $\log\operatorname{lcm}(1,\ldots,M)=O(M)$ gives the asserted lower bound on the maximum $M$ of their orders.

The primitive conductor of each finite Gaussian Hecke character divides $(8p)$. At inert $p$, a character of $\mathbf F_{p^2}^\times$ is invariant under Frobenius precisely if it is trivial on $T$. Nontrivial restriction therefore implies regularity, depth zero supercuspidal induction and conductor exponent two. At split $p$ the two characters on the two factors differ if the angular restriction is nontrivial. The representation is principal series, with conductor exponent the number of ramified factors. Global induction is cuspidal in both cases since the global character differs from its conjugate already at $p$.

## Many different primitive eigensystems at one translate

Fix a surviving primitive term of angular order $m>1$ and its nonzero value at $z_\ast=c_\ast\tau/(8p)$. The factor $c_\ast$ is $N(\gamma)$ times a product of norms of the removed Euler factors. In particular the numerator and denominator of $c_\ast/(8p)$ are supported on $2,p$ with absolutely bounded exponents. Its corresponding elliptic curve is $(2,p)$-power-isogenous to $E$ with these bounded exponents. Its order-$2^a p^2$ level marking, for the relevant bounded $a$, is defined over
$$
                  L=\mathbf Q(E[2^{a_0}p^{b_0}])
$$
for absolute $a_0,b_0$, increasing them if necessary. Indeed the isogeny kernel and its preimages of the required torsion belong to bounded powers of the original $2,p$-torsion. Choose an algebraic invariant differential over $L$ at this marking. The algebraic modular-form evaluation is the analytic one times a fixed nonzero common period normalisation there. Its Galois conjugation obeys the usual evaluation law for weight-one modular forms with algebraic Fourier coefficients; this is the full-level $q$-expansion principle.

All values of the primitive Hecke character lie in $F=\mathbf Q(\zeta_{2^{a_1}(p^2-1)})$ for a fixed $a_1$. This follows from the unit groups modulo $8$ and $p$ and the fact that $\mathbf Z[i]$ is principal. In particular $F$ is disjoint from $\mathbf Q(\zeta_p)$ and $p\nmid[F:\mathbf Q]$ for sufficiently large $p$: primes dividing $p^2-1$ are smaller than $p$. There is an absolute bound
$$
                         [L\cap F:\mathbf Q]\le C .
$$
To check it first omit $E[2^{a_0}]$. The kernel of reduction from level $p^{b_0}$ to $p$ is a $p$-group, hence does not affect the intersection. Write $G$ for the mod-$p$ image and $C'=G\cap\mathcal F^\times$. Its commutator is $(C')^{p-1}$, since an outside element acts as the $p$-power on the cyclic $C'$. Thus
$$
                 |G^{\rm ab}|=2\gcd(|C'|,p-1)\le2(p-1).
$$
The determinant already gives the cyclotomic field of degree $p-1$, so an abelian subfield disjoint from that field has degree at most two. Adding $E[2^{a_0}]$ increases the intersection degree by at most $|\mathrm{GL}_2(\mathbf Z/2^{a_0})|$. This proves the uniform bound.

The automorphisms of $F$ induced by $G_L$ consequently have index at most $C$. They give at least $\varphi(m)/C$ different angular characters from the chosen one. Each conjugate primitive theta form is nonzero at the same translated geometric marking and differential, because $G_L$ fixes those data. If desired the Fourier coefficient in the original Gaussian expansion remains nonzero under this operation: the additive phases lie in $L$ after enlarging the fixed dyadic exponent, and conjugation merely changes the multiplicative characters. At most two Gaussian ray characters induce the same primitive system, namely a character and its conjugate. This proves the multiplicity claim. Applying the standard lower bound for $\varphi(m)$ to some $m\gg\log p$ proves the last estimate.

The argument gives a growing set of genuinely nonzero weight-one theta evaluations, with primitive odd conductor $p^2$ on the inert Gaussian side. It does not prescribe a character in advance or establish central nonvanishing for the Rankin–Selberg product with a separately specified weight-two form. On the split side it leaves open whether both local character factors have to ramify.

## Sources

- G. Ţurcaş, *On Serre's uniformity question and the Bombieri–Lang conjecture*, [arXiv:2612.13015](https://arxiv.org/abs/2612.13015).
- E. Kani, *The space of binary theta series*, Ann. Sci. Math. Québec 36 (2012), 501–534, [author's text](https://mast.queensu.ca/~kani/papers/2013K.pdf).
- H. M. Farkas, S. Grushevsky and R. Salvati Manni, *An explicit solution to the weak Schottky problem*, §2, [theta-null embedding](https://content.algebraicgeometry.nl/2021-3/2021-3-009.pdf).
