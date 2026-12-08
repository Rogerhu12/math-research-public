# Coupled power residues at every oriented prime of the compulsory quadratic contact factor

In the five-field branch let $d=11,19,43,67,163$, $k=\mathbf Q(w)$, $w=\sqrt{-d}$, and $\omega=(1+w)/2$. The original curve is compared with the fixed elliptic curve $\mathcal A_d$ of discriminant $-d^3$. The actual comparison level $N$ is the gcd of the true pole orders and $2\mid N$. Choose the common normalization and primitive pair $(X,Z)$ of [the bare-cubic result](R2119-five-bare-binary-cubic-perfect-powers-and-the-original-cm-comparison-in-both-directions.md). Write

$$

 G(X,Z)=X^3+4aX^2Z+16bXZ^2+16(4c_0+1)Z^3,\qquad
 \alpha=AX+(B+w)Z,\qquad Q=\alpha\bar\alpha .

$$

Here $a,b,c_0$ are the long Weierstrass coefficients $a_2,a_4,a_6$; $A,B$ are the integral linear coefficients of the compulsory positive quadratic factor, [the compulsory-factor theorem](R2119-a-compulsory-positive-quadratic-factor-and-nearly-full-scalar-cm-frobenius.md). They have the following values.

| $d$ | $a$ | $b$ | $c_0$ | $A$ | $B$ |
|---:|---:|---:|---:|---:|---:|
|11|−1|−7|10|−4|31|
|19|0|−38|90|−12|171|
|43|0|−860|9707|−120|8127|
|67|0|−7370|243528|−660|130851|
|163|0|−2174420|1234136692|−80040|272570067|

For every $n\mid N$ prime to six one has $|G(X,Z)|=Y_n^n$, $d\nmid G$: the absolute bare index is the product of the actual pole primes to half their pole orders. The arguments below also apply directly to this integer equation for any $n>1$ prime to six and $d\nmid G$. The bare-cubic converse applies to each sufficiently large prime divisor of $n$. We give a necessary congruence at the *actual* oriented primes dividing $Q$, including simultaneous constraints between different rational primes dividing it. The prime choices in the construction in §3 show that these congruences exclude primitive parameters for unbounded exponents and arbitrarily many balanced contact primes. The construction does not give exceptional elliptic curves.

## 1. Scalar at the quadratic contact and the primitive norm

Put $\rho=-(B+w)/A$. The following two identities hold in all five rows:

$$

              A^3G(\rho,1)=(2w)^3,\qquad
        A^3G(X,Z)\equiv(AX+BZ)^3\pmod d .                         \tag{1}

$$

Here is an exact check, with only the five given long-model inputs. For the first identity expand the constant and $w$-coefficients using $w^2=-d$. They are

$$

 -B^3+3Bd+4aA(B^2-d)-16bA^2B+16(4c_0+1)A^3,\quad
 -3B^2+d+8aAB-16bA^2 .

$$

Their pairs in order are $(0,-88),(0,-152),(0,-344),(0,-536),(0,-1304)$. For the second identity the three differences after dividing out the displayed powers of $A$ where appropriate are

$$

         4aA-3B,\quad16bA^2-3B^2,\quad16(4c_0+1)A^3-B^3 .

$$

All reduce to zero at the corresponding $d$, and $d\nmid A$. Consequently $d\mid Q$ if and only if $d\mid G$ for a primitive input. In particular the ramified factor of the primitive norm is absent for *every* actual record and for every admissible bare power, independently of the exponents.

Write

$$

 c=\gcd(AX+(B-1)Z,\,2Z)>0,\qquad
 \xi=\alpha/c\in\mathcal O_k,\qquad Q^*=N_{k/\mathbf Q}\xi=Q/c^2 .

$$

Since $B$ is odd, $\alpha=(AX+(B-1)Z)+2Z\omega$. Primitivity gives $c\mid2|A|$: any divisor of the two coefficients divides $2AX$ and $2AZ$. The two coefficients of $\xi$ are coprime. An inert prime dividing its norm would divide both coefficients; a split prime dividing both $\xi$ and $\bar\xi$ as elements at one of its two prime ideals would do the same. The only ramified prime $d$ has already been excluded. All prime factors of $Q^*$ are therefore split, each with exactly one orientation in $(\xi)$. The identity $(\xi-\bar\xi)/w=2Z/c$ holds without a second ramified case. The two fixed normalization constants $c$ and $A$ only involve the primes $2,3,5,11,23,29$, as a direct factorization of the five values of $2A$ shows (some rows use fewer primes).

The five $k$ have class number one and units $\{\pm1\}$. Write the actual rational support as $Q^*=\prod_{j=1}^t q_j^{m_j}$. Pick $\pi_j$ generating the prime ideal $\mathfrak q_j\mid q_j$ in $(\xi)$. Then

$$

                    \xi=\pm\prod_{j=1}^t\pi_j^{m_j},\qquad
                    \pi_j\bar\pi_j=q_j.                             \tag{2}

$$

The choices of generator signs will not affect any odd quotient below.

## 2. The simultaneous character equations and a loss of original level

The local formula also has a rational polynomial certificate. Put $U=AX+BZ,\ D_0=4aA-3B,\ L_0=9U+D_0Z$. In all five rows,

$$

            A^3G+8U^3=(U^2+dZ^2)L_0=Q L_0 .                         \tag{2a}

$$

Indeed the cubic on the left vanishes at both conjugate roots of $Q$ by (1), hence is divisible by $Q$ over $\mathbf Q$; comparison of the $X^3,X^2Z$ coefficients gives $L_0$. Thus the residue being tested at all the split primes below is the single rational number $-2U/A$. Moreover the same local $n$-th-power test holds at every rational $r\mid L_0$, $r\nmid 2AU$, including primes outside the quadratic norm. If $r\nmid n$, testing its nonzero residue in the field suffices by Hensel. This latter test concerns $L_0$ and makes no claim that such an $r$ is itself an elliptic contact. The intersections of the supports of $L_0,Q$ outside a fixed set are empty: for $r\nmid 3Ad$, $r\mid Q,L_0$ implies $Z$ a unit and hence $r\mid D_0^2+81d$. This is a positive nonzero constant in each row.

At $q_i\nmid 2Ad$, primitivity implies $q_i\nmid Z$. Modulo $\mathfrak q_i^{m_i}$ the relation $X\equiv \rho Z$ holds. Applying (1) before dividing by fixed units yields

$$

       G(X,Z)\equiv (2wZ/A)^3
           \equiv(-c\,\bar\xi/A)^3\pmod{\mathfrak q_i^{m_i}}.         \tag{3}

$$

All factors on the right are units there. In particular every such $q_i$ is away from $G$, so the test takes place at a genuine good contact in the original normalization. More explicitly the previously proved divisibility $Q/4\mid c_4(E)^3-c_4(\mathcal A_d)^3G^2$ as integral binary forms gives positive $v_{q_i}(J-j(\mathcal A_d))$ at every such prime; alternatively one can discard the finitely many bad resultants in statements involving only the contact interpretation, without discarding (3).

Let $\ell_i=(q_i-1,n)$ and choose any surjective discrete logarithm $\lambda_i:\mathbf F_{q_i}^{\times}\to\mathbf Z/\ell_i\mathbf Z$. Regard it as a function on local units using $\mathcal O_k/\mathfrak q_i=\mathbf F_{q_i}$. Taking (3) modulo this field and using the coprimality $(3,n)=1$ gives the actual necessary equations

$$

        \boxed{\quad
        \lambda_i(c/A)+\sum_{j=1}^t m_j\lambda_i(\bar\pi_j)=0
                    \quad\bmod\ell_i,\quad q_i\nmid 2Ad .\quad}      \tag{4}

$$

Indeed the three signs, including the sign of $G$, are all $n$-th powers. The kernel of $\lambda_i$ is exactly the $n$-th powers in the finite field; a unit change of logarithm does not affect the row. The diagonal entry is $\lambda_i(\operatorname{Tr}\pi_i)$, since $\pi_i=0$ at $\mathfrak q_i$. Its trace equals $\pm a_{q_i}(\mathcal A_d)$ for the actual ordinary Frobenius, since generators of either norm-$q_i$ prime ideal differ only by sign. When $q_i\nmid n$, Hensel gives that (4) is equivalent to $G(X,Z)$ being an $n$-th power in $\mathbf Q_{q_i}^{\times}$. For actual levels $q_i\nmid n$ because the $q_i$ are split while the prime factors of $N$ are inert. For original primes $p>37$ dividing $n$, each row omitted at $q_i\mid 2A$ has trivial $p$-part, as is also clear from the table. The other primes $q_j$ in the sum are retained even if their *own* row is trivial.

Equivalently, compute $u_i$, the multiplicative order of $2wZ/A\bmod\mathfrak q_i$, from the original parameters, with the root $w\equiv-(AX+BZ)/Z\bmod q_i$ selected by them. For every original $p>37$ dividing $u_i$,

$$

                 v_p(N)\le v_p(q_i-1)-v_p(u_i).                      \tag{5}

$$

More precisely this holds whether or not $p$ divides $N$, since for $p\mid N$ one may take $n=p^{v_p(N)}$ and a power in the cyclic group has the asserted valuation bound. In particular, if $p\mid u_i$ and $v_p(u_i)=v_p(q_i-1)$, the prime $p$ is excluded outright. This applies even when the true CM Frobenius is already scalar on the tested $p$-power. Conditions (4) test the whole vector of exponents at once; replacing the off-diagonal entries by independent trace signs would lose the congruences below.

## 3. All orientations on arbitrarily large balanced support

For each of the five fields, let $n>1$ be any odd number prime to $3d$, with primes inert in $k$ if it is to be tested as an original level. Let $t\ge2$, let $\Sigma$ be any finite set of rational auxiliary primes, and let $L$ be any positive multiple of $n$. There are infinitely many choices of distinct split rational primes $q_1,\dots,q_t$ outside $\Sigma\cup\{q:q\mid 6AdL\}$, each with a generator $\pi_i\equiv1\bmod L\mathcal O_k$. In particular their CM Frobenius is scalar on the entire $L$ prime-to-$q_i$ torsion, and $q_i\equiv1\bmod n$. There are residues $e_1,\ldots,e_t\bmod n$ such that *for every choice of the orientations* of these primes the actual necessary rows (4) on support $\prod q_i^{m_i}$ become

$$

 \begin{aligned}
      e_i m_i+m_{i+1}&=0 \pmod n&& (1\le i<t),\\
      e_t m_t&=0\pmod n. &&
 \end{aligned}                                                        \tag{6}

$$

Here $c=|A|$. Each exponent vector of positive integers and each choice of orientations gives a primitive integral pair with precisely this $Q^*$. Its $G$ is an $n$-th power in $\mathbf Q_\ell^\times$ for every $\ell\in\Sigma\cup\{\ell:\ell\mid 6dn\}$. These are local statements at a prescribed set. Global $n$-th powers must satisfy (6) as well.

Here are all details of the construction. Let $M$ be a rational integer divisible by $L$ and high powers of the primes in $\Sigma\cup\{\ell:\ell\mid 6dn\}$, high enough that an integer congruent to $-1\bmod M$ is an $n$-th power at each of those primes. For example the exponent $2v_\ell(n)+1$ suffices by Hensel applied at $-1$ to $T^n-G$ since $n$ is odd. Increase $M$ further if a prescribed precision is desired. Set $D=2|A|M$. All generators to be chosen satisfy $\pi_i\equiv1\bmod D\mathcal O_k$; this also holds for their conjugates.

Suppose $i-1$ primes have been chosen, and for each previous $q_j$ fix a surjection $\lambda_j:\mathbf F_{q_j}^\times\to\mathbf Z/n$ and a rational integer $g_j$ mapping to $1$. Require the new generator also to satisfy

$$

 \pi_i\equiv
 \begin{cases}
    1\bmod q_j\mathcal O_k,&j<i-1,\\
    g_j\bmod q_j\mathcal O_k,&j=i-1 .
 \end{cases}                                                         \tag{7}

$$

These are conditions at both primes above each old rational $q_j$. Impose at the same time that the new prime split completely in

$$

 F=k(\zeta_n,\pi_1^{1/n},\bar\pi_1^{1/n},\ldots,
                    \pi_{i-1}^{1/n},\bar\pi_{i-1}^{1/n}).

$$

For $i=1$ this just includes the cyclotomic condition. To prove simultaneous existence, the Chinese remainder theorem first produces a single invertible residue class modulo the full rational modulus $D\prod_{j<i}q_j$ in $\mathcal O_k$. Take the ray class of the principal ideal generated by a representative. A prime ideal in this ray class has an integral generator in the specified residue class, by the definition of the principal ray subgroup. The corresponding Frobenius element of the abelian ray class extension $R/k$ is trivial on $k(\zeta_n)$. Indeed that field is contained in the ray field (its action on roots of unity is the norm of a prime ideal modulo $n$, which is trivial on principal rays of this modulus); the selected residue is $1\bmod n$.

The extension $F/k$ is Galois; its subgroup $H=\operatorname{Gal}(F/k(\zeta_n))$ embeds by taking the ratios of the images of the chosen radicals into a product of groups of $n$-th roots of unity. Since the quadratic field has prime conductor $d\nmid n$, its intersection with $\mathbf Q(\zeta_n)$ is $\mathbf Q$ (it ramifies at $d$). There is a lift in $\operatorname{Gal}(F/k)$ of the automorphism $\zeta_n\mapsto\zeta_n^{-1}$. All radicands lie in $k$, so conjugation by this lift inverts $H$, as follows on the above ratios. The commutators with this lift give the whole $H$ because $n$ is odd. The maximal subextension of $F$ abelian over $k$ is exactly $k(\zeta_n)$. Thus $F\cap R=k(\zeta_n)$. The chosen element for the ray and the identity of $F$ extend to a common element in $\operatorname{Gal}(FR/k)$. Chebotarev gives a positive density set of unramified prime ideals realizing the two requirements. Removing the finitely many forbidden primes and all prime ideals of residue degree greater than one over $\mathbf Q$ leaves infinitely many: the latter have prime-ideal counting function $O(\sqrt{x})$ in the fixed quadratic field. The remaining primes are split and have rational prime norm, as required. This argument concerns prime ideals in ray classes; a primary account of degree-one primes in ray classes is H. W. Lenstra, Jr., and P. Stevenhagen, p. 18 of *Primes of degree one and algebraic cases of Čebotarev's theorem*, L'Enseignement Mathématique 37 (1991), 17–30, [author's copy](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1991d/art.pdf). The only distribution used here is qualitative Chebotarev. The construction can also be enumerated effectively by testing integral generators, primality, congruences and finite-field powers.

Now replace each chosen $\pi_i$ independently by $\delta_i=\pi_i$ or $\bar\pi_i$, put $\xi=\prod_i\delta_i^{m_i}=x+y\omega$, and set

$$

       Z=|A|y/2,\qquad X=-\bigl(x-(B-1)y/2\bigr).

$$

Indeed $AX+(B-1)Z=|A|x$ and $2Z=|A|y$, since $A=-|A|$. Substitution gives $\alpha=|A|\xi$. The coefficients $x,y$ have gcd one: a rational prime dividing both would put both prime ideals over it in $(\xi)$, impossible for our oriented product. The congruence $\xi\equiv1\bmod D$ gives $X\equiv-1\bmod M,\ Z\equiv0\bmod M$ and $X$ a unit at all primes of $2A$ (its difference from $-1$ is divisible by $ |A|$ and is even). A prime outside $2A$ dividing both $X,Z$ would divide both $x,y$. Therefore the pair is primitive, $c=|A|$, $Q^*=\prod q_i^{m_i}$, $d\nmid G$, and the stated local $n$-th powers follow from $G\equiv-1\bmod M$. Conversely a primitive pair of either sign with this *same exact* $Q^*$ yields $\xi=\pm\prod\delta_i^{m_i}$: now $x\equiv\pm1,y\equiv0\bmod D$, so the equation $AX=c(x-(B-1)y/2)$ forces $|A|\mid c$ and primitivity forces $c=|A|$. The signs disappear in (4).

Write $\mathfrak l_i=(\delta_i)$ for the selected prime in a row. The canonical identification $\mathcal O_k/\mathfrak l_i=\mathbf F_{q_i}$ on rational integers lets us use the *same* $\lambda_i$ for both orientations. Condition (7) gives $\lambda_i(\bar\delta_j)=0$ for $j>i+1$ and $=1$ for $j=i+1$. For $j<i$ the complete splitting in $F$ at the new prime makes both old generators $n$-th powers modulo the new prime; the conjugate new prime has the same property since the set of radicands is stable under conjugation. On the diagonal $\bar\delta_i\equiv\operatorname{Tr}\pi_i\bmod\mathfrak l_i$ is an orientation-independent rational residue. With $e_i=\lambda_i(\operatorname{Tr}\pi_i)$ and $c/A=-1$, this proves (6) in every orientation. No assertion about the distribution or nonvanishing of those diagonal residues is necessary.

In particular the number of common surviving residue classes of exponent vectors modulo $n$ is at most $n$ out of $n^t$. In fact it equals $(n,e_1\cdots e_t)$: the first $t-1$ rows determine the later coordinates from $m_1$, and the last is the single requirement $e_1\cdots e_t m_1=0\bmod n$. For $p^h\mid n$, every later exponent has $p$-adic valuation at least $\min(v_p(m_1),h)$. If $m_1\equiv0\bmod n$ and any later exponent is nonzero modulo $n$, the power equation is excluded simultaneously for *all* primitive parameters on that norm, although the full $L$ scalar test at each of its support primes succeeds. This includes arbitrarily balanced support: in any prescribed residue class of exponents choose positive representatives with $m_i\log q_i=T+O(n\log q_i)$ and let $T$ tend to infinity. Each prime then carries proportion tending to $1/t$ of $\log Q^*$. One may enlarge $t$ as well, with a fresh finite construction for each $t$. The proportion $ (n,e_1\cdots e_t)/n^t$ concerns the exponent lattice of these supports, and asserts no density for original elliptic curves.

The cubic class or Selmer matrices for the varying field $\mathbf Q(\sqrt[3]{B_0})$ appearing earlier in the topic test a different extension and different exponents. Here every row is a direct evaluation of the actual five-field integer power at a prime of its mandatory quadratic factor, with coupling through the other primes of that *same* norm. The local test generally has no row at $q\not\equiv1\bmod p$ for modulus $p$, and the construction proves no restriction on the number of arbitrary exceptional curves with all these congruences satisfied.


## Exact checks and the distinction between a necessary test and a global solution

The root, global, height and Kummer readers checked the complete 17,287-character source. Independent integer arithmetic on all five rows gives the constant and $w$ coefficients of $A^3G(-(B+w)/A,1)$ as $(0,-88),(0,-152),(0,-344),(0,-536),(0,-1304)$, respectively. It also gives the exact cubic identity (2a), not just a congruence modulo sample primes. The values of $D_0$ are $-77,-513,-24381,-392553,-817710201$; $D_0^2+81d$ is respectively $6820,264708,594436644,154097863236,668649972819473604$, so all the fixed intersection exceptions are effectively specified.

The root directly retrieved Lenstra–Stevenhagen, page 18, Theorem 2 and the following discussion. Theorem 2 states the generation assertion for ray class groups; the construction above uses the stronger qualitative Chebotarev distribution, explicitly distinguished in that discussion. In the construction it is applied to the compatible Frobenius element of $FR/k$, after the full intersection $F\cap R$ has been proved to equal the cyclotomic field. This is why prescribing both old-prime residues and splitting in the radical extension is justified.

For the converse normalization in §3, $\xi\equiv\pm1\pmod{2|A|M}$ makes $x-(B-1)y/2$ coprime to $A$, hence $|A|\mid c$. The already proved $c\mid2|A|$ leaves $c=|A|$ or $2|A|$; the latter makes both $X$ and $Z$ even and is excluded by primitivity. Thus the stated common matrix really applies to every primitive parameter with that same norm, in either sign and every orientation.

The matrix in (4) is computed from the original parameters and is a necessary local test on any actual full-level record. The recursive construction in §3 proves that this test can eliminate all primitive parameters on specified norms even after scalar Frobenius and every prescribed finite list of local tests pass. It supplies no exceptional elliptic curves and makes no general rank or nontrivial-row assertion for arbitrary supports. The full original uniformity quantifier remains open.
