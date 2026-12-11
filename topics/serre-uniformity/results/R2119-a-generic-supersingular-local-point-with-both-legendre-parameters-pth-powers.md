# A generic supersingular local point with both Legendre parameters p-th powers

**Proved by exact finite-field computation and the lifting argument below.** For $p=937$, there is an elliptic curve over $\mathbf Q_p$ with good supersingular reduction, reduced invariant $j=882$, and a Legendre parameter $\lambda$ in the unramified quadratic extension $F/\mathbf Q_p$ such that
$$
                  \lambda,\ 1-\lambda\in F^{\times p},
                  \qquad \lambda^\sigma=1-\lambda.                 \tag{1}
$$
Here $\sigma$ generates $\operatorname{Gal}(F/\mathbf Q_p)$. Both $882$ and $882-1728$ are nonzero modulo $p$. Its local mod-$p$ image lies in a nonsplit Cartan normalizer. Thus the simultaneous local power condition and supersingularity are compatible away from the invariants $0,1728$, including when $p\equiv1\pmod4$.

## 1. The exact finite calculation

Define in $\mathbf F_p[X]$
$$
 H_p(X)=\sum_{k=0}^{(p-1)/2}\binom{(p-1)/2}{k}^{\!2}X^k,\qquad
 \mathcal L_p(X)=\sum_{k=1}^{p-1}\frac{X^k}{k}.
$$
The first polynomial is the Legendre Hasse polynomial. Its zeros are the supersingular Legendre parameters. This follows by taking the coefficient of $x^{p-1}$ in $\{x(x-1)(x-X)\}^{(p-1)/2}$, which is $(-1)^{(p-1)/2}H_p(X)$.

The exact Euclidean algorithm at $p=937$ gives
$$
 \gcd(H_p,\mathcal L_p)
   =G(X)=X^6-3X^5+127X^4+688X^3+127X^2-3X+1.                       \tag{2}
$$
The computation is implemented in the Python-standard-library script
[serre-272e3495-finite-log-gcd.py](../notes/serre-272e3495-finite-log-gcd.py).
Its parameter was **--bound 1000**. It ran in the public repository's
[Actions run 48721688628](https://github.com/Rogerhu12/math-research-public/actions/runs/48721688628).
The SHA-256 of the canonical JSON array specified by the script is
6b3cdb906b2eabdec0d9813108c68a697aad76189e4bd13960ba2b7d4baa9c0f.

For reproducibility, the script forms the binomial coefficients by
$c_0=1$, $c_k=c_{k-1}(n-k+1)/k$ in $\mathbf F_p$, sets the coefficient of
$H_p$ to $c_k^2$, and uses ordinary polynomial division with inverses of
leading coefficients. Each remainder operation strictly lowers the
dividend degree, so the loop is the Euclidean algorithm over the stated
field. The routine normalizes its last nonzero remainder to be monic.
The other reported factors remove the two special anharmonic orbits.
In (2) both of those factors have degree zero. No floating-point arithmetic
or probable factorization is used. The script and these parameters reproduce
the finite calculation, and its output data are not stored.

Expanding the degree-six invariant map shows
$$
 G(X)=(X^2-X+1)^3-\frac{882}{256}X^2(1-X)^2
                         \quad\hbox{in }\mathbf F_{937}[X].         \tag{3}
$$
Thus all six roots have invariant $882$ and are distinct, because this is
not a branch value $0,1728$ of the invariant map. By (2), all six are
supersingular and satisfy $\mathcal L_p=0$.

Supersingular Legendre parameters lie in $\mathbf F_{p^2}$, as proved in
Roland Auer and Jaap Top, *Legendre elliptic curves over finite fields*,
Journal of Number Theory 95 (2002), Proposition 2.2,
[arXiv preprint](https://arxiv.org/abs/math/0106273).
None of these six parameters is in $\mathbf F_p$. Otherwise its Legendre
curve would have all of its two-torsion rational and, by supersingularity
for $p>3$, exactly $p+1=938$ rational points. That number is not divisible by
four. Frobenius therefore acts as a nontrivial involution of the anharmonic
orbit. Relabeling its parameters makes this involution
$a\mapsto1-a$. Choose such a root $a$ of $G$, so
$$
                         a^p=1-a,\qquad\mathcal L_p(a)=0.           \tag{4}
$$

## 2. The local lift has actual p-th powers

Let $\mathcal O_F$ be the ring of integers of the unramified quadratic
extension, and let $[a]\in\mathcal O_F$ be the Teichmüller lift. A unit $z$
of $\mathcal O_F$ is a $p$-th power if and only if
$$
                             z\equiv[\bar z]\pmod{p^2}.             \tag{5}
$$
Indeed raising to $p$ is an automorphism of the residue roots of unity,
and maps $1+p\mathcal O_F$ onto $1+p^2\mathcal O_F$ by the $p$-adic
logarithm.

The integral polynomial identity modulo $p$ is
$$
 \frac{(1-X)^p+X^p-1}{p}
                         \equiv-\mathcal L_p(X)\pmod p.            \tag{6}
$$
The polynomial on the left has integer coefficients. Substituting $[a]$
and using (4) gives
$$
                         [a]+[1-a]\equiv1\pmod{p^2}.               \tag{7}
$$
For detail, (6) says that $1-[a]$ satisfies
$z^p\equiv\sigma(z)\pmod{p^2}$. Write $z=[1-a](1+pb)$ modulo $p^2$.
The same congruence forces $\sigma(b)=0$ modulo $p$, proving (7).

Put
$$
                         c=\operatorname{Tr}_{F/\mathbf Q_p}([a])-1
                             \in p^2\mathbf Z_p,\qquad
                         \lambda=[a]-c/2 .
$$
Its trace is exactly one, and $\lambda\equiv[a]\pmod{p^2}$. Equation (7)
also gives $1-\lambda\equiv[1-a]\pmod{p^2}$. Criterion (5) proves both
power assertions in (1), while the trace identity proves the Galois
assertion.

## 3. The descended curve and the local image

The invariant
$$
                  J=256\frac{(1-\lambda+\lambda^2)^3}
                                  {\lambda^2(1-\lambda)^2}
$$
is fixed by $\sigma$ and is therefore in $\mathbf Q_p$. Its reduction is
$882$. Since $J$ and $J-1728$ are units, the model
$$
             y^2=x^3-3\frac{J}{J-1728}x-2\frac{J}{J-1728}
$$
has unit discriminant and good reduction. Its geometric reduction is the
supersingular Legendre curve from (2). Its two-division field is $F$, as
the nontrivial involution on the six parameters is the one in (1).

For good supersingular reduction over the unramified base $\mathbf Q_p$,
the mod-$p$ inertia characters are the two niveau-two fundamental
characters. Wild inertia is trivial and tame inertia acts through the
nonsplit Cartan. Frobenius normalizes it. One can see the tame statement
directly from the height-two formal group, whose nonzero $p$-torsion
parameters have valuation $1/(p^2-1)$ and split over a tame extension.
This proves the asserted local normalizer containment.

This is a local construction. It gives no rational elliptic curve with a
globally exceptional prime, and the finite calculation makes no claim
about unbounded primes. It prevents using the two local equations
$H_p(a)=\mathcal L_p(a)=0$ as a general incompatibility theorem.
