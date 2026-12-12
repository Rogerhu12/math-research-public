# The binary sign at ring exponent two with the ternary division marking

**Theorem (proved).** In [the split binary sign theorem](R2119-the-split-binary-sign-in-the-norm-seven-pairing-and-an-all-level-dichotomy.md) one can replace unramifiedness at two by the following condition:
$$
          \theta|_{\mathcal O_{K,2}^\times}
             =(\chi_{-4}\circ\mathrm{Nm})\,\gamma ,
$$
where $\chi_{-4}$ is the quadratic character of conductor four over $\mathbf Q$ and $\gamma$ is any character of the cubic residue quotient at two, possibly trivial. As there, $\theta=\delta|_{G_K}\eta\psi$ is unramified at three, and its conductor away from $6p$ is cubic on local units. The same irreducible multiplicity bound and exponential-density or many-primes alternative hold at every sufficiently large inert level.

## 1. The last dyadic character

The algebra, order and markings are as in the cited proof. At the split two the local quadratic field is unramified. Take $\omega$ a primitive cube root in it and the lattice with basis $1,2\omega$. Its multiplier order has conductor two. For $x$ odd the order unit $x+2y\omega$ acts in this basis by
$$
                   \begin{pmatrix}x&-4y\\ y&x-2y\end{pmatrix}.
$$
Its sign on the three binary lines is $(-1)^y$. Its norm $x^2-2xy+4y^2$ has exactly this character modulo four, and $\gamma$ is trivial on it as an order unit (its residue in the quadratic field is one). Thus the sign line realizes the last character from ring conductor two to four. The ring exponent is exactly two. At three keep the division residue character, and at $p$ the same full marking.

The base class sum now uses conductor $2m$ for a product $m$ of extra primes. The fibre at two of the passage to $4m$ has the last character just computed; projecting onto the sign line gives its full size times that line with its transported phase. The base units are only signs, and the $p$ angular projection is unchanged. This follows directly by multiplying the local stabilizer matrices above against the inverse character in the class sum; scalar rational units contribute one. Hence the nonzero components of the resulting Fourier column again have nonzero toric period. The modular types, actual point, vanishing implications and good count are the same as in §1 of the split binary sign proof. None of these latter checks uses the choice of dyadic quaternionic lattice after the period implication.

The prime-to-three part of $\theta$ divided by $\chi_{-4}|_{G_K}$ factors through conductor $p$. Thus its angular character $\kappa$ kills the cubic units, and the index bound at $p$ is unchanged. For $B$ a positive power of three dividing the three-part of $p+1$, the character $\nu$ of [the fibre theorem](R2119-retaining-three-power-angular-fibres-at-the-entire-actual-conductor.md) still factors through conductor $p$: the new dyadic three-primary part has exponent at most three. All its indicator combinations are integral by the same termwise inversion. The split extra-prime recurrence uses the actual prime-to-three part including the quadratic character. This merely changes the horizontal value by a sign, retaining an $(p+1)$st root. At an inert prime there are no horizontal terms. In both cases the local sign at two remains in the transports, and the base order already has only the central units. Thus the projection and inverse argument giving (3) of the fibre theorem applies here.

## 2. The initial orbit

The conductor-two order has one class, by the order class number formula, or because the three lines modulo two are transitive under the cubic units. In the order $\mathcal O_K+\mathcal O_K j$ use
$$
                              y=1+j,\qquad \mathrm{Nrd}(y)=2.
$$
This represents a neighbouring lattice at two: its elementary divisors there are $1,2$, and every such neighbour of the quadratic maximal lattice has multiplier order of conductor two. All three choices are equivalent by the unit action. We may choose the lattice $y^{-1}$ times the maximal one locally (up to homothety); principalization by $y$ then gives the marking by $y$ at $p$. In the inverse convention $y^{-1}$ is projectively $y$ times a unit $j^{-1}$, so gives the same orbit. The choice of the local basis at two contributes a common scalar sign. As in the split sign proof the combined low character on the global unit group $H$ modulo signs is trivial. Up to unit scalars the initial columns with indicator $i$ are therefore
$$
                 Z=\sum_{h\in H}\pi_\alpha(hy)w_{a,i}
$$
and their duals, with the functions of (2) of the fibre theorem. There is no stabilizer division in this sum. In particular these are integral lifts of the required reductions. The binary phase of the principalized base representative and its residue factor at three are units independent of the input direction and can be removed by row or column scaling.

## 3. Identity pairing

Use the divided pairing of invariant columns, integral as before by free cubic orbits. Expansion and cancellation of $|H|/3$ give
$$
                 [Z,Z']=2\sum_{h\in H}
                          (w,\pi^\vee(y^{-1}hy)w').
$$
Writing $\varpi=\sqrt{-3}=\omega-\bar\omega$ with $\omega=(-1+\varpi)/2$, put
$$
                 a_0=y^{-1}\omega y=(-1+\varpi j)/2 .
$$
Since $y$ commutes with $j$, the six projective representatives are
$$
                      1,\quad j,\quad a_0,\quad a_0^{-1},
                               \quad a_0j,\quad a_0^{-1}j .
$$
As in §1 of [the all-level proof](R2119-unconditional-in-the-inert-level-nearly-quadratic-singular-multiplicity.md), the first two terms are zero after reduction on its blocks: the prime-to-three angles differ up to inversion or the size of a common indicator and angular fibre is divisible by three. There is no further division in this formula. Conjugation by $\varpi$ interchanges $a_0$ and its inverse and fixes $j$ projectively. On both angular vectors it has the same sign by parity, and leaves the odd-order indicators unchanged. We obtain
$$
             4\big((w,\pi^\vee(a_0)w')+(w,\pi^\vee(a_0j)w')\big).
$$
The ratios of the norms of the conjugate-linear and linear coefficients in the finite quadratic model are $-3$ and $-1/3$, respectively, because $j$ is conjugation times a multiplier of norm $-1$. Thus both graphs are off the normalizer and their torus double cosets are distinct for $p>37$.

The two graphs with these coefficients give precisely the sampling input of the all-level proof, including the indicators, with the same normalized radial ratios and unit coefficients. That proof and [the radial difference](R2119-removing-the-entire-dyadic-reducible-exception-by-a-radial-difference.md) therefore give the asserted irreducible bound. The final alternative follows from [the concentration estimate](R2119-a-nearly-linear-number-of-distinct-singular-primes-or-one-exponential-tail-prime.md).
