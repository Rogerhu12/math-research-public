# Unbounded Frobenius degree for the pointwise colour in the two elliptic Lang groups

**Status: proved.** The obstruction below concerns pointwise decoding by fixed covers. It does not exclude a geometric formula for the entire original product and proves no new usual-primary finiteness.

Let $K=\mathbf Q(i)$. Use the original split Hamilton coordinates of R57.124 and R57.134. At a good degree-one Gaussian prime over $q$, write $I$ for the reduction of $i$, and let $E_1:y^2=x^3-x$. For a point $Y$ with $q$-rational abscissa and $Y\notin E_1[2]$, the original line is $C_Y$ of slope $I x(Y)$. On $E^+=\ker(\Phi-1)$ and $E^-=\ker(\Phi+1)$, the original selection of its double is

$$
             [2]Y\in\mathcal K_\pm \quad\Longleftrightarrow\quad h_q(C_Y)=\mathbf k .
$$

The equivalence, including independence of the choice of preimage in the same doubling fibre, is R57.134. The negative Lang group can also be presented by the fixed nonsquare twist $E_{219}$ on the base ray.

Fix the ray $q=13\bmod24,\ (73/q)=-1,\ \pi_q=a_q+b_qi=3+2i\bmod8$ with the prescribed primary generator and Gaussian orientation of R57.136. One may impose any further fixed nonempty Chebotarev condition on Gaussian primes within this ray, including a compatible fixed choice for the old moving-fibre certificates. Include its normal defining field and the old ray in one finite normal extension $F_0/K$.

For every bound $d_0$ and every finite collection of fixed covers of degree at most $d_0$ on the abscissa line, or on the elliptic curve and the indicated twist, the following holds. There is a single $K$-rational raw slope $w$, away from the branch and exceptional sets of the covers, and two positive-density sets of degree-one Gaussian primes on the specified ray. On both sets the signed Lang group of the actual test point agrees. The entire Frobenius permutations of the specialized covers at the marked point agree, with a common choice of primes in the normal fields. Yet at $w$ the original selector has opposite values on the two sets. The covers can be applied at $Y$, at $[2]Y$, or at their abscissas. The conclusion also holds if at each fixed unbranched $w$ the proposed Frobenius datum is allowed to use its own finite normal field, provided the prime divisors of its degree have a uniform bound. This is a pointwise statement about the simultaneous selector for the two groups.

## A second prime and its complete Cartan orbit

Take a prime $p\equiv1\bmod4$ larger than $d_0,3$, the uniform prime-divisor bound if applicable, and $[F_0:K]$. Omit the finite set dividing the fixed moduli. Here $p$ measures the order of a permutation on another prime's lines. It need not be a study prime in an application to Selmer groups. Choose arbitrarily large auxiliary primes $\lambda$ of $K$ of degree one, with norm $\ell$, on the basic R57.126 ray, and with generator $\pi_\ell=a_\ell+b_\ell i$ satisfying

$$
          \pi_\ell\bmod (p)=(z,z^{-1})\in\mathbf F_p^\times\times\mathbf F_p^\times,
                         \qquad z\ne1 .
$$

Take $\ell$ unramified in $F_0$. These are compatible prime-to-each-other fixed Gaussian ray conditions by CRT and the prime ideal theorem in ray classes. The primary normalization fixes the unit ambiguity. At the two factors of $(p)$ the residue of $2a_\ell$ is $z+z^{-1}$. Consequently $\ell=1\bmod p$ and

$$
       m_\ell=\frac{\ell+1-2a_\ell}{4}\ne0\bmod p.
$$

R3 (7) and the order-three permutation of the nonzero colours in R57.126 count exactly $m_\ell$ lines of each nonzero colour in $\mathbf P^1(\mathbf F_\ell)$. The two Gaussian eigenaxes have colour $i$. Indeed their two actual normalized rows are $-\pi_\ell$ and $-\bar\pi_\ell$, with real coordinate $1\bmod4$, $i$-coordinate $2\bmod4$ and the other two coordinates zero. In particular there are exactly $m_\ell$ lines of colour $\mathbf k$ on the set

$$
                     \mathcal O_\ell=\mathbf P^1(\mathbf F_\ell)
                               \setminus\{0,\infty\}.
$$

Choose one of the $m_\ell-2>0$ off-axis lines of colour $i$. Write $g$ for its actual normalized integral quaternion of norm $\ell$, with this line as its kernel modulo $\lambda$. In particular $g$ is fixed before choosing the primes $q$ at which a cover will be evaluated.

The split Gaussian Cartan modulo $\lambda$ acts on $\mathcal O_\ell$ by the ratio of its two diagonal entries. This copy of $\mathbf F_\ell^\times$ acts simply transitively. Its subgroup of order $p$ therefore has all orbits of size $p$. Since $p\nmid m_\ell$, one orbit contains a line $x$ and its translate $s x$ with opposite $\mathbf k$-membership, for a multiplier $s$ of order $p$. This uses the count on the entire off-axis orbit with both axes already accounted for.

## The fixed physical point and its actual colour

Set $w=g\infty$ in $\mathbf P^1(K)$, $U=w/i$, and take $Y=(U,\sqrt{U^3-U})$. In the matrix convention of R57.137 the first column of $g$ is a pair of Gaussian integers $(A,B)$ with $N(A)+N(B)=\ell$. Both entries are nonzero since a zero entry would force a diagonal or antidiagonal matrix and an axis as kernel. They are coprime. Indeed a Gaussian common divisor of nonunit norm would divide $\ell$ in norm and leave a nonzero pair of norm sum one. It follows that the norm sum of a primitive pair representing $w=A/B$ is exactly $\ell$. Distinct $\ell$ therefore give distinct physical slopes. We can avoid all branch values and the four branch abscissas of $E_1$, also after doubling or passage to the twist, because the maps from the fixed elliptic curve in question are finite and nonconstant. At the selected $w$ the point $Y$ is fixed over an extension of $K$ of degree at most two.

For an auxiliary prime $q\ne\ell$ of degree one on the basic ray, the true quaternion row at infinity is $\beta_\infty=-\pi_q$. Let $g'$ be the normalized norm-$\ell$ row with kernel

$$
        \ker(g'\bmod\lambda)=(\beta_\infty\bmod\lambda)\ker(g\bmod\lambda).
$$

This is where $g'$ is allowed to vary with $q$. The original norm-$q$ row at the reduction of the *same* point $w$ is exactly

$$
                          \beta_w=\frac{g'\beta_\infty\bar g}{\ell}.                  \tag{1}
$$

In the split matrix algebra modulo $\lambda$, the image of $\bar g=\operatorname{adj}(g)$ is the kernel of $g$. Thus the numerator annihilates both coordinate directions modulo $\lambda$. The four quaternion coordinates are ordinary integers, and the Hamilton matrix representation over $\mathbf F_\ell$ is injective on the four-dimensional algebra, so all four are divisible by the rational prime $\ell$. The quotient has norm $q$ and kills $g\infty$ modulo the chosen prime over $q$. Its real coordinate is $1\bmod4$ and its three pure coordinates are even. Indeed every factor has that normalization and $\ell=1\bmod4$. The original uniqueness in R57.124 proves (1).

For any such normalized integral quaternion let its additive label be the sum of its three half pure coordinates reduced modulo two, with coefficients $1,\omega,\omega^2$ as in R57.124 (2). Modulo four the label adds under products, is unchanged by quaternionic conjugation, and is unchanged under the division by $\ell$ in (1). Since $h(\beta_\infty)=h(g)=i$, formula (1) gives

$$
                        h_q(w)=h_\ell\big((\beta_\infty\bmod\lambda)\ker g\big).       \tag{2}
$$

All data in the test point and in the original row normalization are fixed as specified. The two varying colours in the preceding section are therefore values of the true $q$-selector on one point, by varying the residue of $\pi_q$.

## Indistinguishability in all bounded fields at the marked point

For completeness take a Gaussian ray field $R$ containing the normalization at $8$, the fixed ray moduli and both primes above $\ell$, with these last two primes to the first power. Since $K$ has class number one, once the old residues are fixed we may independently prescribe the primary generator at the two primes above $\ell$. In particular inertia at one of the two primes maps in $R/K$ onto the corresponding factor $\mathbf F_\ell^\times$, with the other residue and the full old modulus fixed. This also follows immediately from the ray exact sequence: a global unit congruent to one at the old modulus $8$ is one. This inertia acts by its full multiplicative ratio on $\mathcal O_\ell$, and fixes $R\cap F_0$ since $\ell$ is unramified in $F_0$. Start with any automorphism of $RF_0/K$ giving the prescribed old conjugacy condition. By this inertia change its residue so that $(\beta_\infty\bmod\lambda)\ker g=x$. Call the resulting automorphism $\tau$. There is an order-$p$ inertia element in $\operatorname{Gal}(R/K)$ acting by the multiplier $s$ above.

Adjoin to $F_0$ the normal closures of the fields of the marked point, its sign, its twist by $\sqrt{219}$, and all of the geometric specialized cover fibres being tested at those marks. Call the resulting normal field $F$. The order of $\operatorname{Gal}(F/K)$ is prime to $p$. Indeed the fields of the underlying marked points and the twist have two-power degree. Over those fields the splitting group of each degree-at-most-$d_0$ fibre is a subgroup of a symmetric group of degree at most $d_0$. Taking conjugates over $K$ and composita introduces no prime divisors outside those of these groups, the marked fields and $F_0$. Additional pointwise fields with the stated degree-prime bound are treated by exactly the same compositum. At the level of $RF/K$, the element $(s,1)$ exists because $s$ is trivial on $R\cap F$. Extend $\tau$ from $RF_0$ to $RF$, then multiply by $(s,1)$. These two automorphisms have identical restrictions to the entire field $F$, and their images in the abelian ray field $R$ send the selected $\ell$-kernel to $x$ and $sx$ respectively.

Chebotarev gives a positive-density set of degree-one primes of $K$ for each of the two resulting conjugacy classes; discard all bad reductions. Above each prime choose a place of $RF$ with the indicated representative. This gives the same Frobenius element on the labelled geometric fibres in both cases, and in particular the same permutation data under any choice-independent reading. The rational versus anti-rational signs of $Y$ agree. Equation (2) gives opposite true memberships of the original doubles. Reduction of $Y$ versus its negative creates no ambiguity for the original abscissa. This proves the assertion.

A simpler obstruction suffices just for ordinary two-descent. R57.134 at $q=157$ gives raw preimage counts $36,32$ in the two groups of orders $136,180$; their cosets modulo doubling have sizes $34,45$. On the doubled negative grid itself the order is $45$, and eight points are selected. The argument with $\ell$ supplies the unbounded pointwise obstruction even for ramified covers evaluated away from their branch sets. It leaves open whether the full marked multiplicative product has a fixed geometric realization or equals the original Miller value to the predicted power.
