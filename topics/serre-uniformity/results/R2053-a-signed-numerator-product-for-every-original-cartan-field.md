# R2053: A signed numerator product for every original Cartan field

Date: 2026-12-07 (UTC+8). Status: **proved in the stated ranges; full uniformity remains open.** The root reviewer checked the full argument, the actual small-prime and residual-place hypotheses, and the density computation. The local cubic inertia rule, the odd ramification inclusion, and the dyadic inertia argument are prior results R15/R20/R1318/R1986/R294; they are inputs here, not newly counted conclusions. The new statement is their simultaneous evaluation at the same original discriminant, numerator, and denominator for varying $K$. R1579's four fixed comparison fields and R2009's discriminant-dependent class-number branch do not supply this signed identity.

Source: [complete proof note](../notes/2026-12-07-a-signed-numerator-product-for-every-original-cartan-field.md).

Let $J=m/n\in\mathbf Q$ be reduced with $n>0$, let $3\nmid mn$, and put $e=v_2(J)$. Assume $e=0$ or $e>0$ and $3\nmid e$. In particular $n$ is odd. Write $\delta_{-3}$ for the primitive quadratic character of discriminant $-3$. Let $E/\mathbf Q$ be any non-CM curve of invariant $J$. For every exceptional $p>37$ with its own imaginary quadratic Cartan field $K$, set
$$
 {\mathcal B}_{p}=
 \{q\ge5:\ v_q(m)\equiv3\bmod6,\quad
             \chi_K(q)\ne\delta_{-3}(q)\}.
$$
Then one has the exact signs
$$
 n\equiv \chi_K(n)=\delta_{-3}(m)(-1)^{|{\mathcal B}_p|}
                       \pmod p .                                      \tag{1}
$$
In the middle and on the right both quantities are integers $\pm1$ and are equal before reduction. No bound on $|D_K|,m,n$ or $|m-1728n|$ is required.

In particular, if every $q\ge5$ dividing $m$ has valuation different from $3\bmod6$, every exceptional $p>37$ divides $n-\delta_{-3}(m)$. If the denominator is a square and $m\equiv2\bmod3$, all residual representations at primes $p>37$ are surjective. When the denominator is a square and the signed condition fails because of the cube factors, (1) gives a necessary odd number of genuine disagreement primes if $m\equiv2\bmod3$. If every prime at which the exponent is $3\bmod6$ splits in $\mathbf Q(\sqrt{-3})$, at least one of these primes in the disagreeing case is $\ge p^2/4$ and contributes a nonzero ordinary Frobenius trace divisible by $p$.

## 1. Evaluating the same quadratic character on the numerator and the pole

Suppose that $p$ is exceptional. Its Cartan character $\chi_K$ is odd; $p$ is unramified and inert in $K$. Write $X=m-1728n$. At an odd prime $s$ ramified in $K$, R1318 puts $s$ among the prime divisors of the discriminant of the two-torsion sign field, whose rational square class is $J-1728=X/n$. No prime of $n$ ramifies in $K$: a potentially multiplicative local representation is, up to a quadratic character, that of a Tate curve. Its inertia on $p$-torsion is unipotent up to scalars and the order of the normalizer is prime to $p$, so its projective inertia is trivial. A pole at $p$ itself is impossible. In particular every odd prime of $D_K$ divides $X$, and neither $m$ nor $n$ meets those primes. [R1318, §1](../results/R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md).

The prime $2$ is unramified in $K$. If $e=0$, the ordinary special fibre at $2$ has geometric automorphisms $\{\pm1\}$, whence the projective inertia is trivial. One can use the good model
$$ y^2+xy=x^3-\frac{36}{J-1728}x-\frac1{J-1728},\qquad
                    \Delta=J^2/(J-1728)^3,                            \tag{2}
$$
since $J$ and $J-1728$ are units. Any curve with this invariant in characteristic zero is a quadratic twist. If $3\nmid e$ instead, $v_2\Delta_{\min}=3v_2c_4-e$ shows that the good-reduction index is divisible by three. Its projective inertia therefore contains $C_3$. It embeds in the projective normalizer, whose order-three subgroup is unique, and in the geometric supersingular automorphisms modulo $\{\pm1\}$, a subgroup of $A_4$ via the $3$-torsion. The latter has normalizer of $C_3$ equal to $C_3$. Thus the full projective inertia is $C_3$. This tame quotient is inverted by degree-one Frobenius at two. The Cartan is abelian, so that Frobenius is outside it:
$$               3\nmid e \quad\Longrightarrow\quad \chi_K(2)=-1
                              =\delta_{-3}(2).                       \tag{3}
$$
These are the local arguments of R1986 (4.4)–(4.6); the only use of $e=4$ there was $3\nmid v_2\Delta_{\min}$. [R1986, §4](../results/R1986-original-CM-local-baselines-low-conductor-reciprocity-and-two-negative-branches.md).

Since the quadratic fundamental discriminant $D_K$ is odd, its absolute value is squarefree. Thus $|D_K|\mid X$. The value of $J$ is a unit at $3$. Model (2) has good ordinary reduction over $\mathbf Q_3$ because the unique supersingular $j$ in characteristic three is zero. Its true integer Frobenius trace is prime to three, nonzero and of absolute value at most $2\sqrt3<p$. An exterior-normalizer Frobenius would give trace zero modulo $p$. Twisting leaves projective Frobenius unchanged, so $\chi_K(3)=+1$. We obtain an equality of integer signs by Dirichlet periodicity at the original conductor:
$$        \chi_K(m)=\chi_K(1728\,n)
                    =\chi_K(2)^6\chi_K(3)^3\chi_K(n)=\chi_K(n).       \tag{4}
$$
At each $s\mid n$ the Tate semisimplification has eigenvalues $1,s$ up to a common quadratic factor. If Frobenius is inside the nonsplit Cartan, its rational eigendirection makes it scalar, so $s\equiv1\bmod p$. If it is outside, its trace vanishes so $s\equiv-1\bmod p$. Multiplying with the exact denominator valuations gives $n\equiv\chi_K(n)\bmod p$.

## 2. Reading the sign on the prime factors of $m$

Let $q\ge5$ divide $m$ with $3\nmid v_qm$. If $q\ne p$, the potentially good reduction has a finite inertia group containing a $3$-part, by the same minimal-discriminant identity and the scaling law. At $q\ge5$ geometric elliptic automorphisms have order dividing six when the good special $j$ is zero. Its nontrivial projective inertia here is $C_3$. It lies in the Cartan and is acted on by the $q$th power by Frobenius. Inside the projective normalizer, Cartan elements centralize it and the other coset inverts it. This gives
$$                         \chi_K(q)=\delta_{-3}(q).                   \tag{5}
$$
When $q=p$, positive $v_pJ$ requires $p\equiv2\bmod3$ and $p$ is inert in $K$; thus (5) still holds. This uses the actual residual-place condition, not a prime-to-$p$ specialization at $p$. [R294, (294.8)](../results/R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md).

The characters agree at $-1$ since both are odd. At two the exponent is either zero or the signs agree by (3). Three does not divide $m$. At the remaining primes with even valuation, both contributions are $+1$. Among odd valuations the only ones omitted from (5) are $3\bmod6$. Comparing the two multiplicative expressions for the signed integer $m$ gives precisely (1).

For the additional ordinary conclusion, a disagreement prime $q$ that splits in $\mathbf Q(\sqrt{-3})$ is inert in $K$. It cannot equal $p$, since $v_pJ>0$ requires $p\equiv2\bmod3$. The reduction $j=0$ in characteristic $q\equiv1\bmod3$ is ordinary. Since $3\mid v_qJ$ the geometric inertia order at $q$ divides two: the tame order is $12/(12,v_q\Delta_{\min})$ and divides six for this special $j$, and $3\mid v_q\Delta_{\min}$. A quadratic twist gives actual good reduction over $\mathbf Q_q$. Its degree-one Frobenius has integer trace prime to $q$ and exterior projective character at $p$; hence $p\mid a_q\ne0$ and $p\le2\sqrt q$. This additional inequality does not apply to an inert supersingular disagreement place.

## 3. Exact density of a concrete integer set

Among positive integers, define $\mathcal S$ by the following simultaneous conditions:
$$
 m\equiv2\bmod3,\qquad v_2m=0\ \text{or}\ 3\nmid v_2m,\qquad
              v_qm\not\equiv3\bmod6\quad(q\ge5).
$$
Every non-CM invariant in $\mathcal S$ has no exceptional prime above $37$. The natural density of this specified set is
$$
       \frac{13}{42}\prod_{q\ge5\ {\rm prime}}
             \left(1-\frac{q^2}{(q+1)(q^4+q^2+1)}\right)>\frac3{10}. \tag{6}
$$
Indeed at $2$ the omitted positive multiples of three have probability $(1/2)\sum_{j\ge1}2^{-3j}=1/14$. At $q\ge5$ the omitted exponents have probability $(1-q^{-1})q^{-3}/(1-q^{-6})$, giving the displayed factor. For finitely many primes the densities multiply by CRT, by first truncating the exponents. For primes greater than $Y$, a violation requires $q^3\mid m$ and contributes at most $\sum_{q>Y}q^{-3}$ to the upper density (use $\lfloor X/q^3\rfloor$ directly). For the numerical lower bound use $\prod(1-x_j)\ge1-\sum x_j$ and $\sum_{q\ge5}q^{-3}\le\sum_{j\ge2}(2j+1)^{-3}\le 1/125+1/100$. This is the density of $\mathcal S$. It does not calculate the density of all uniformly surjective invariants.

For instance every positive cubefree odd $m\equiv5\bmod6$ belongs to $\mathcal S$. Formula (5) is the usual local cubic inertia rule; the new arithmetic implication above comes from multiplying that rule with (4), including the original conductor, the two small places, the signed numerator and the pole. It applies to varying actual $K$. It does not require a CM comparison character, a search for an auxiliary Frobenius, or a bound on its discriminant.
