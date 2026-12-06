# The selected Gaussian coordinate at every positive contact and an all-primes family

Let $E/\mathbf Q$ be non-CM, $J=j(E)$, and $\delta=\operatorname{sgn}(E[2])=\chi_{J-1728}$. For a prime $p>37$ with nonsurjective mod-$p$ representation, use the original nonsplit Cartan normalizer, its quadratic character $\varepsilon_p$ and its quadratic field $K_p$. Write $d_p$ for the depth up to which the original representation lies in the integral nonsplit Cartan normalizer. The assertions about $p^{d_p}$ also apply to every specified finite depth with this property.

## 1. A prime dividing the numerator of $J-1728$

Put $c=\operatorname{sf}(\operatorname{den}J)>0$. Take any prime $q\equiv1\bmod4$ such that $v_q(J-1728)>0$. Write $q=U_q^2+V_q^2$ with $U_q$ positive odd and $V_q$ positive even. For every exceptional $p\equiv1\bmod4$ one has
$$
 p^{d_p}\ \mid\
 \begin{cases}
 V_q,&(c/q)=+1,\\
 U_q,&(c/q)=-1 .
 \end{cases}                                                     \tag{1}
$$
All such primes $p$ select the same integer, so their depth product divides that integer. This test includes an even positive valuation of arbitrary size. At an even contact there is a second assertion for all exceptional $p$: if $\varepsilon_p(\operatorname{Frob}_q)=-1$, then $p^{d_p}$ divides $V_q$ when $\delta(\operatorname{Frob}_q)=-1$, and divides $U_q$ when $\delta(\operatorname{Frob}_q)=+1$.

First, $q=p$ is impossible. In that case $J$ is integral with ordinary reduction $1728$ because $p\equiv1\bmod4$, whereas an original nonsplit-normalizer point at $p>37$ cannot have potentially ordinary reduction (R15, §6). Thus good specialization at $q$ can use both the actual $p$-power torsion and the actual two-torsion.

Suppose $v_q(J-1728)$ is even. A minimal model at $q\ge5$ has
$$
 v_q(\Delta)=3v_q(c_4),\qquad
 2v_q(c_6)=v_q(\Delta)+v_q(J-1728).
$$
Minimality rules out $v_q(\Delta)\ge12$, since the invariants of the short equation would both allow division by the respective fourth and sixth powers of $q$. The valuation of $\Delta$ is therefore $0$ or $6$. In the latter case the quadratic twist by $q$, followed by integral minimization, has discriminant valuation zero. This twist has the same projective action at level $p^{d_p}$ and identical action on $E[2]$. In particular $\varepsilon_p$ and $\delta$ are both unramified at $q$, and we can use arithmetic Frobenius on this one good model over $\mathbf F_q$.

Its reduction has $j=1728$ and its order-four automorphism $i$ is defined over $\mathbf F_q$. The reduction is ordinary; its endomorphisms contain $\mathbf Z[i]$, already the maximal order of its endomorphism algebra. Its actual Frobenius is consequently $\pi=a+bi$ with $a,b\in\mathbf Z$ and $a^2+b^2=q$. This also follows from the centralizer argument of R119, §3. On the two-adic Tate module $i$ cannot be the identity modulo two: the square of a matrix congruent to $1$ modulo two is congruent to $1$ modulo four, whereas $i^2=-1$. Its action on the three nonzero two-torsion points is thus a transposition. Since $a,b$ have different parities,
$$
 \delta(\operatorname{Frob}_q)=(-1)^b.                          \tag{2}
$$
Changing the good quadratic twist by an unramified quadratic twist changes only the common sign of $a,b$.

If $\varepsilon_p(\operatorname{Frob}_q)=-1$, every matrix of the actual external coset at level $p^{d_p}$ has trace zero: it is multiplication by a unit followed by the nontrivial automorphism of the unramified quadratic algebra. Hence $p^{d_p}\mid 2a$, and (2) identifies the parity of $a$. This proves the second assertion. If instead $\varepsilon_p(\operatorname{Frob}_q)=+1$ and $p\equiv1\bmod4$, lift the Cartan order to the saturated rank-two lattice $C\subset M_2(\mathbf Z_p)$ of an unramified quadratic order. The matrix of $\pi$ lies in $C+p^{d_p}M_2(\mathbf Z_p)$. If $v=v_p(b)<d_p$, subtraction of $a$ and saturation, $C\cap p^vM_2(\mathbf Z_p)=p^vC$, put $i\bmod p$ in $C/pC$. But $i$ has distinct eigenvalues in $\mathbf F_p$ and is nonscalar (its characteristic polynomial is $X^2+1$). A nonscalar element of $\mathbf F_{p^2}$ in its natural two-dimensional representation has irreducible characteristic polynomial. It follows that $p^{d_p}\mid b$. In both cases the parity of the divisible coordinate is
$$
 (-1)^{\text{divisible coordinate}}=(\varepsilon_p\delta)(\operatorname{Frob}_q).
$$

For odd positive contact and $p\equiv1\bmod4$, the potentially good inertia at $q\ge5$ contains an order-four automorphism (equivalently the minimal discriminant valuation is $3$ or $9$). Its determinant is one and an order-four element cannot lie in the norm-one part of the nonsplit Cartan, whose order is $p+1\equiv2\bmod4$. Thus $q$ ramifies in $K_p$. Here the same parity equality is the ramified Gaussian calculation: choose a Frobenius lift in $G_{(K_p)_q}$, possible with residue degree one, commute it with tame order-four inertia using $q\equiv1\bmod4$, and pass to its totally ramified good model. The Cartan element centralizing the external semilinear inertia is scalar to the given depth. The integral matrix of $i$ remains nonscalar modulo $p$, which gives $p^{d_p}\mid b$. The two characters agree on inertia and (2) on the chosen lift gives their unramified product. Finally R1927 gives $\varepsilon_p\delta=\chi_{-\operatorname{sgn}(J-1728)c}$; $(-1/q)=1$ and $q\nmid c$. This proves (1). R1927, §5 already gives the mod-$p$ parity and the integral even coordinate at a ramified $q$ for $p\equiv1\bmod4$. The even-contact proof here adds all unramified primes of positive even contact, with their actual normalizer depth. [R119, §§2–3](../results/R119-ramified-prime-gaussian-frobenius-square-bound.md) · [R1927, equation (1)](../results/R1927-original-denominator-squareclass-law-and-integral-entanglement.md) · [Ramified coordinate at full depth](2026-12-07-the-two-division-sign-selects-the-gaussian-coordinate-for-every-original-curve.md)

## 2. Multiplication of the selected coordinates

Take an odd-norm Gaussian integer $z=A+iB$ with $A$ odd and $B$ even. Let $N=A^2+B^2$ be prime to $c$, and assume each rational split prime dividing $N$ has positive valuation in $J-1728$. For every exceptional $p\equiv1\bmod4$ one then has
$$
 (c/N)=1\ \Longrightarrow\ p^{d_p}\mid B,\qquad
 (c/N)=-1\ \Longrightarrow\ p^{d_p}\mid A.                      \tag{3}
$$
The symbol at $N$ is the Jacobi symbol. Factor $z$ in $\mathbf Z[i]$. At a split prime choose the two conjugate prime elements with odd real part and even imaginary part. They are both real modulo $p^{d_p}$ when $(c/q)=+1$ and both purely imaginary modulo $p^{d_p}$ when $(c/q)=-1$. Inert prime factors are real and contribute even exponents to $N$. Every factor is $1$ modulo $2\mathbf Z[i]$, as is $z$, so the remaining unit is $\pm1$. Multiplication, with multiplicities, proves (3). The conclusion only uses the support of the split factors of $N$.

For instance take $n$ odd and divisible by the odd part of $c$. The odd integer $N=n^2+16$ is $1\bmod8$, and every prime $q\mid N$ splits in $\mathbf Z[i]$ because $q\nmid n$ and $n^2\equiv-16\bmod q$. Quadratic reciprocity gives $(c/N)=1$: each odd $\ell\mid c$ sees $N\equiv16\bmod\ell$, and the factor at two is positive as well. If each $q\mid N$ divides the numerator of $J-1728$, applying (3) to $n+4i$ rules out every exceptional $p\equiv1\bmod4$.

## 3. A family with surjectivity at every $p>37$

Fix any odd $n$, write $N=n^2+16$, and take a prime $D\equiv3\bmod4$ such that $(D/q)=-1$ for every prime $q\mid N$. For each choice of sign and every rational $w$ with $v_2(w)=0$ and $v_q(Nw)>0$ for all $q\mid N$, set
$$
 J=1728\ \pm D(Nw)^2 .                                         \tag{4}
$$
Every non-CM elliptic curve over $\mathbf Q$ with this invariant has surjective mod-$p$ representation for **every prime $p>37$**. One may more generally take $D$ to be the product of any odd number of distinct primes $\ell\equiv3\bmod4$ satisfying $(\ell/q)=-1$ for every $q\mid N$. There are infinitely many choices at each step by the Chinese remainder theorem and Dirichlet's theorem. The conditions on $w$ allow arbitrary odd integral multipliers, and arbitrary rational multipliers with odd numerator and denominator prime to $2N$.

To prove this assume an exceptional $p$ exists and use its actual $K_p$. As $J\in\mathbf Z_2^\times$, the equation $A+432A^2=-1/J$ has a unit solution by Hensel. The good ordinary model $y^2+xy=x^3+A$ has this $j$-invariant. The source is a quadratic twist, so its projective inertia at two is trivial. Every odd prime ramified in $K_p$ must ramify in $k=\mathbf Q(\sqrt{J-1728})$. Here are the details including residue characteristic three. The place $p$ is unramified in $K_p$. A place of potentially multiplicative reduction has scalar inertia modulo $p$ in the nonsplit normalizer. At any other odd place $l\ne p$, inertia acts via a finite group on the potentially good special fiber. Its order is prime to $p>37$, so the action remains faithful modulo $p$, also after adjoining the central automorphism $[-1]$. If a lift $\tau$ in inertia acts externally, determinant one and trace zero give $\tau^2=[-1]$ on $E[p]$ and hence on that special fiber. On the integral two-adic Tate module its reduction modulo two is a nonidentity element of order two, by the modulo-four argument of §1. Thus $\delta(\tau)=-1$. This works also for the possibly wild inertia at $l=3$, since the finite automorphism group there has order at most $12$; equivalently Zywina's proof at $3$ gives projective inertia of order $1$ or $3$ when $v_3(J-1728)$ is even and nonnegative. [Zywina, *On the surjectivity of mod $\ell$ representations associated to elliptic curves*, Lemma 2.3(i) and its proof](https://pi.math.cornell.edu/~zywina/papers/EffectiveModl.pdf#page=6)

The field $K_p$ is imaginary since complex conjugation has two distinct rational eigenvalues and is outside the nonsplit Cartan. Its odd discriminant now divides the squarefree product of the primes dividing $D$. For prime $D$ this forces $K_p=\mathbf Q(\sqrt{-D})$. In the composite version its prime discriminants form a subset of the $-\ell$, of odd cardinality because the discriminant is negative. For each $q\mid N$, we have $q\equiv1\bmod4$. All $-\ell$ are nonsquares at $q$, so $\varepsilon_p(\operatorname{Frob}_q)=-1$ for every possible $K_p$. Moreover $(\pm D/q)=-1$ since $D$ has an odd number of factors. Thus $\delta(\operatorname{Frob}_q)=-1$ as well. Here $q$ has even positive contact with $1728$ and $q\ne p$ by the argument at the start of §1. The all-$p$ part of §1 gives $p^{d_p}\mid V_q$ for each $q\mid N$.

In the factorization of $n+4i$ every odd-real, even-imaginary prime factor, including its conjugate when present, is therefore real modulo $p^{d_p}$. The unit is $\pm1$ by reduction modulo two. Taking imaginary parts gives $p^{d_p}\mid4$, which is impossible. This argument applies to all representations left by the usual nonsplit-normalizer reduction for $p>37$. It does not require $J$ to be a cube or require equality of a three-division quotient with $K_p$.

All candidate quotient fields in (4) have no prime $1\bmod4$ in their ramification support. The Gaussian primes used in this proof are unramified primes of even contact. Given any finite set of odd primes, $n$ can be chosen divisible by them all, so that all prime factors of $n^2+16$ lie outside the specified set.