# A fixed plane of cubic-field units and power-residue equations at every actual pole

In the five original CM-comparison fields use $d=11,19,43,67,163$, $k=\mathbf Q(w)$, $w^2=-d$, and the bare normalization

$$

 G(X,Z)=X^3+4aX^2Z+16b_0XZ^2+16(4c_0+1)Z^3,\quad
 \alpha=AX+(B+w)Z,\quad Q=\alpha\bar\alpha.

$$

The integral coefficients in order are those of the five bare cubics, [the bare-cubic theorem](R2119-five-bare-binary-cubic-perfect-powers-and-the-original-cm-comparison-in-both-directions.md), and the quadratic block. Thus the triples $(a,b_0,c_0)$ equal $(-1,-7,10),(0,-38,90),(0,-860,9707),(0,-7370,243528),(0,-2174420,1234136692)$. The pairs $(A,B)$ equal $(-4,31),(-12,171),(-120,8127),(-660,130851),(-80040,272570067)$. The common pair $(X,Z)$ is primitive, $d\nmid G$, and $|G|=Y^{N/2}>1$ with $N$ the actual pole gcd. The true poles are exactly the primes dividing $Y$, and each satisfies $r\equiv\chi_k(r)\bmod N$ from the fixed CM comparison. The poles are away from $6d$ and $r\ge N-1$. In the converse starting simply from a primitive admissible $p$-th power, one has these Tate-type congruences modulo $p$ beyond the effective reconstruction threshold, using the simultaneous $2p$ comparison. We test a prime power $P=p^h\mid N$ with $p>37$; the characters are of order $P$, including at poles inert in $k$. The unit independence and exact frequency assertions apply for $p$ beyond an effective absolute constant for the five fields.

Let $K$ be the splitting field of $G(T,1)$; its Galois group over $\mathbf Q$ is $S_3$, and $K/k$ is cyclic of order three. Indeed its roots $x_i=2\theta_i$ are twice the integral two-division generators in §1 of the bare-cubic result. Thus $K=k(\mathcal A_d[2])$. There are three fixed algebraic units $u_1,u_2,u_3\in\mathcal O_K^\times$. Their product is one and the first two generate a finite-index subgroup of the global units modulo torsion. Write

$$

  c=\gcd(AX+(B-1)Z,2Z),\quad \xi=\alpha/c,\quad
  Q^*=\mathrm N\xi=\prod_jq_j^{m_j},\quad
  \xi=\pm\prod_j\pi_j^{m_j}

$$

with the true orientations $(\pi_j)\mid(\xi)$, $\pi_j\bar\pi_j=q_j$. Every $q_j$ splits in $k$, and $(\xi)$, $(\bar\xi)$ are relatively prime. These facts, including the absence of a factor $d$, follow in §1 of [the simultaneous quadratic-factor matrix](R2119-coupled-power-residues-at-all-primes-of-the-original-quadratic-factor.md). All $q_j$ differ from every true pole, also at the bounded normalization primes in an original $N\ge82$ record.

Define the class $b_P\in k^\times/(k^\times)^P$ by $\xi/\bar\xi$. One concrete representative is

$$

                  b_P=\prod_j(\pi_j/\bar\pi_j)^{m_j\bmod P},           \tag{1}

$$

where the remainders are in $[0,P-1]$. It has norm one. Its ramified support outside $p$ in the corresponding radical extension can only involve those $q_j$ where $P\nmid m_j$. For every true pole $r$ there is a row

$$

   \sum_j m_j\lambda_r(\pi_j/\bar\pi_j)=\lambda_r(u_{\nu(r)})
                        \quad\text{in }\mathbf Z/P.                   \tag{2}

$$

Here the logarithm is on the norm-one group at $r$, and the right-hand side is read at the cusp root chosen by the **same actual** $(X,Z)$. The logarithm is surjective at *every* true pole. In particular (2) includes $r\equiv-1\bmod P$, where additive logarithms of $\mathbf F_r^\times$ of that order are unavailable. Section 3 gives the exact proportion of surviving Frobenius elements when the complete original CM torsion data at $r$ are fixed and $b_P$ is known. Its upper bound is $3/P$ for each split admissible rational prime class and $1/P$ for each inert class. These are Frobenius densities for a specified obstruction, not a distribution assumption about the finite prime divisors of an individual solution.

## 1. The three fixed units

In the integral identity already checked in the quadratic-factor matrix put $U=AX+BZ,\ D_0=4aA-3B$. Then

$$

         A^3G=U^3+D_0U^2Z+9dUZ^2+dD_0Z^3.                             \tag{3}

$$

At $X=x_i,Z=1$ set $t_i=(Ax_i+B)/w$ and

$$

                u_i=-\,\frac{t_i+1}{t_i-1}.

$$

No denominator vanishes since the index cubic and the quadratic contact have no common zero. In (3) the equation for $t_i$ is $t_i^3+(D_0/w)t_i^2-9t_i-D_0/w=0$. The change of variable gives the concrete monic equation

$$

         u^3-s u^2-(s+3)u-1=0,\qquad s=-(3+D_0/w)/2\in\mathcal O_k.    \tag{4}

$$

Indeed $D_0/d$ is an odd integer in each row, and $w=2\omega-1$ for an integral $\omega=(1+w)/2$, proving integrality of $s$. Both $u_i$ and $1+u_i$ are units, from the constant coefficient and the value $1$ at $-1$. The three $u_i$ are distinct because the fractional linear transformation is invertible. Their product is one. Elements of $\operatorname{Gal}(K/k)$ permute them cyclically; an element outside it which permutes the $x_i$ by $\sigma$ sends $u_i$ to $u_{\sigma(i)}^{-1}$, since it negates $w$.

Any root of unity in $K$ generates an abelian Galois subfield over $\mathbf Q$, hence lies in $k$, the maximal proper abelian subfield of an $S_3$ extension. The only roots of unity in these $k$ are $\{\pm1\}$. The $u_i$ all have degree three over $k$, and are not torsion. Their $\mathbf Q$-span in $\mathcal O_K^\times\otimes\mathbf Q$ is a nonzero quotient of the two-dimensional augmentation representation of $C_3$, using their product-one relation. This representation is irreducible over $\mathbf Q$; the rank is two. The totally imaginary field $K$ has degree six, so its unit rank is two. It follows that $u_1,u_2$ index a finite subgroup quotient modulo signs and give a full basis modulo $p^h$ for all $p$ not dividing this finite index. The five indices are effectively computable by the unit-group algorithm for each fixed number field. An elementary effective bound on each index also suffices. Enumerate the finitely many monic integral polynomials of degree at most six whose roots have all absolute values at most two (coefficient bounds $\binom{6}{i}2^i$, increasing these for smaller degrees as needed). Kronecker's theorem, root isolation and a minimum over the non-torsion units in this list give a positive effective lower bound on the Euclidean length of a nonzero logarithmic unit vector; units outside the list have a conjugate larger than two. The disk of radius half this lower bound injects in the real logarithmic plane modulo the unit lattice, so its area bounds the regulator from below. The two explicitly given units bound the area of their own parallelogram from above. Their ratio bounds the index. This supplies an effective absolute threshold, with no computation over the original primes.

For completeness one has

$$

         -A^3G(X,Z)=c^3\prod_{i=1}^3(\xi+u_i\bar\xi).

$$

In fact $\xi+u_i\bar\xi=(A/c)(1+u_i)(X-x_iZ)$, and $\prod_i(1+u_i)=-1$ by (4). This shows explicitly how the fixed units refer to the same original cubic, even when $Q^*$ has arbitrarily many split prime factors.

## 2. A full row at each true pole

A true pole $r$ does not divide $2Ad$: outside $d$ the coefficient primes are at most 29, whereas the actual $r\ge N-1$ (or $r\ge p-1$ for the single bare exponent). It does not divide $Z$ by monicity and primitivity. At $r$ the cubic $G(T,1)$ is separable modulo $r$: its discriminant is supported on $2d$ from the scaled two-division equation. Since $G(X/Z,1)\equiv0\bmod r^{v_r(G)}$, the residue $X/Z\bmod r$ is a simple rational root, with its Hensel lift congruent to $X/Z$ through that depth. At a choice of place of $K$ above $r$ it labels precisely one of the $x_i$, say $x_\nu$. Both $\alpha,\bar\alpha$ are units there: a common zero between $G$ and $Q$ is impossible modulo $r\nmid 2Ad$ by (3), or use the explicit resultant. Hence

$$

               \xi/\bar\xi\equiv-u_\nu\bmod r^{v_r(G)}.                 \tag{5}

$$

This is an equality of local units in the unramified extension, valid also at an inert pole.

In the split case Frobenius on $K$ is even and fixes a root, so it is the identity and $r$ splits completely in $K$. Choose a prime of $k$ above it; the norm-one group of $\mathcal O_k/r$ is identified via this projection with $\mathbf F_r^\times$, of size $r-1$. The $u_\nu$ in this assertion is evaluated in that same residue field at the chosen place of $K$. In the inert case Frobenius on $K$ is the transposition fixing $x_\nu$. The residue field is $\mathbf F_{r^2}$; the same Frobenius inverts $u_\nu$, and it also inverts every $\pi_j/\bar\pi_j$ and $b_P$. The logarithm is then on $\ker(\mathbf F_{r^2}^\times\to\mathbf F_r^\times)$, of order $r+1$. Both groups are cyclic and the Tate-type congruence $P\mid r-\chi_k(r)$ lets us take any surjection to $\mathbf Z/P$. Because $-1$ is a $P$-th power, (5) gives (2). In the inert case $p\nmid r-1$, so a norm-one unit is a $P$-th power in the norm-one group if and only if it is a $P$-th power in the whole residue field. Equivalently at the pole chosen by the actual parameters, $b_P/u_\nu$ is a $P$-th power in the residue field of $K(\zeta_P)$.

If $b_P=1$, every true pole must therefore admit a cusp with $u_\nu$ a $P$-th power. More generally any proposed support and partial multiplicity information can be tested jointly with (4) of the quadratic-factor matrix, retaining all the off-diagonal coefficients there. Stacking these rows with (2) over $\mathbf Z/P$ gives a direct finite consistency test on the unknown exponent classes. For instance if the contact rows force $m_j\equiv0\bmod p$ on all columns but $S$, the column space of the true pole rows restricted to $S$ must contain the vector of their actual cusp logarithms modulo $p$. Any left relation on those columns with nonzero value on that vector excludes $p$. The corresponding statement over $\mathbf Z/p^h$ uses the image of the same linear map, computable by Smith reduction. This tests arbitrary supports, not just supports chosen by ray conditions. When the entire primitive pair is known, (5) by itself follows already from $r\mid G$; the restriction here is on the *residual multiplicities* allowed by the power at the contact primes and on the possible pole primes for a specified $b_P$.

For an integer version with no prechosen support primes, fix a representative $b_*\in k^\times$ of norm one, independent of the indexing of a candidate denominator. Assume $\xi/\bar\xi$ is in $b_*(k^\times)^P$ for the exponent under test, with $b_*$ a unit at the poles in question. At an unramified pole define

$$

 I(r,b_*)=\operatorname{lcm}_{\nu\text{ compatible cusp}}
 \frac{r-\chi_k(r)}
 {\operatorname{ord}_{T(\mathbf F_r)}\bigl(b_*/u_\nu\bigr)} .           \tag{6}

$$

Use all three cusps at a split pole, or the unique fixed cusp at an inert pole. If a particular actual cusp is known, only its term is needed. At a split prime evaluate these ratios at the same prime of $k$; choices of place of $K$ may permute the list, and the other orientation inverts both $b_*$ and the conjugate corresponding $u_i$. The orders and the resulting integer are unchanged. At an inert prime a simultaneous change of the place of $K$ only relabels the fixed cusp and may invert the values. Each displayed integer is the index of the subgroup generated by the residue. Its divisibility by $P\mid r-\chi_k(r)$ is equivalent to that residue being a $P$-th power. Since $P$ is a prime power, divisibility of the lcm by $P$ means that at least one compatible cusp passes. Thus

$$

                    P\mid\gcd_{r\mid Y} I(r,b_*) .                     \tag{7}

$$

If a finite set of possibilities for $b_*$ is known, the lcm of these gcds over that set is a necessary multiple of $P$; one must use the *same* $b_*$ at all primes in each gcd. The case $b_*=1$ when all the $m_j$ are divisible by $P$ uses only the fixed units and the given denominator support. No boundedness of the support of $Y$ is assumed.

## 3. Exact conditional Frobenius counts for arbitrary residual blocks

Let $R=\mathbf Z/P$, $K_0=K(\zeta_P)$, and put

$$

 {\mathcal L}=K_0(u_1^{1/P},u_2^{1/P},u_3^{1/P},b_P^{1/P}),\qquad
 M=P/\gcd(P,m_1,\ldots,m_t).

$$

For empty support take $M=1$. The $u_i$ and $b_P$ denote elements before reduction here. The same extension results from any other representative of the multiplicative class of $b_P$. All elements being radicated are units away from the primes already described. The extension is unramified outside $2dp$ and the $q_j$ at which $P\nmid m_j$; this includes the possible ramification of the fixed cubic field and of the cyclotomic base. Away from $p$, a root of an integral local unit is obtained in an unramified extension by residue-field extension and Hensel; this proves the assertion without a discriminant estimate. The field is Galois over $\mathbf Q$ by the explicit permutations and inversions in §1 and $b_P\in k$, $\bar b_P=b_P^{-1}$.

Here are the radical-group computations at full depth. First $K\cap\mathbf Q(\zeta_P)=\mathbf Q$, since an abelian subfield of $K$ lies in $k$ and $d\ne p$. The natural map $K^\times/(K^\times)^P\to K_0^\times/(K_0^\times)^P$ is injective even though $[K_0:K]$ can be divisible by $p$. Indeed if $x^P=a\in K$ for $x\in K_0$, let $\iota\in\operatorname{Gal}(K_0/K)$ act by inversion on $\mu_P$. The ratio $\iota(x)/x\in\mu_P$ is a square in $\mu_P$, since $P$ is odd. Multiplying $x$ by a suitable $P$-th root of unity makes it fixed by $\iota$. For every other $g\in\operatorname{Gal}(K_0/K)$, commutativity makes $g(x)/x$ also fixed by $\iota$, and thus it equals one. This adjusted root is in $K$.

For $p$ beyond the index exceptions of §1, the unit images span $R^2$ in $K^\times/(K^\times)^P$. A $P$-th root of a unit in $K$ is itself a unit there, so no classes disappear by using the full multiplicative group. The valuation of $\xi/\bar\xi$ at an oriented prime of $k$ above $q_j$ is $m_j$, with its negative at the conjugate. All such primes are unramified in $K/k$ away from $2d$, and every $q_j$ is split in $k$, prime to $2d$. Thus the order of the class in $K^\times/(K^\times)^P$ is exactly $M$, by valuation for the lower bound and (1) for the upper bound. Its subgroup meets the unit plane trivially: any power whose valuations all vanish modulo $P$ already has every individual exponent divisible by $P$ and is a $P$-th power by (2) of the preceding source. Equivalently the class is $C_3$-fixed whereas the augmentation plane has no fixed vectors for $p\ne3$. Consequently Kummer theory identifies $H=\operatorname{Gal}(\mathcal L/K_0)$ by the coordinates

$$

 (t_1,t_2,t_3,z),\qquad t_i\in R,\quad \sum_i t_i=0,\quad
       z\in(P/M)R .

$$

An element acts on a chosen radical of $u_i$ or $b_P$ by multiplying it by $\zeta_P^{t_i}$ or $\zeta_P^z$, respectively. The three roots can be chosen with product one. There are $P^2 M$ choices and $z$ is independent of the unit plane. Thus the auxiliary field has only two fixed radical coordinates and at most one extra one regardless of the number of prime divisors of $Q^*$.

These counts remain available after fixing all the original CM torsion data. More generally take a finite extension $D/\mathbf Q$ Galois, containing $K_0$, with $D/K$ abelian. One can take $D=K(\mathcal A_d[N])$, since over $k$ the full CM torsion action is by multiplication in the commutative CM ring; the Weil pairing includes $\mu_P$. In using the single-prime converse one can take $K(\mathcal A_d[2p])$. Every automorphism of $K_0/K$ lifts to $\mathcal L/K$. In particular choose a lift of $\iota$. Since all radicands lie in $K$, conjugation by the lift inverts every coordinate of $H$. The commutators with this lift exhaust $H$, as $P$ is odd. It follows that the maximal abelian subextension of $\mathcal L/K$ is $K_0$. Hence $D\cap\mathcal L=K_0$. The elements in the Galois group of the compositum over a given Frobenius on $D$ are precisely the elements on $\mathcal L$ with the prescribed restriction to $K_0$, each occurring once as that component is varied. By Chebotarev, the following proportions hold conditionally in any compatible base conjugacy class (or union of such classes). The criteria “at least one allowed cusp” and “the unique fixed cusp” are conjugation invariant, and the counts are the same for every representative.

* Suppose the required base element fixes $K$ and $\zeta_P$. This is the split-pole type. The possible lifts on $\mathcal L$ are exactly the elements of $H$. A unit at this prime is a $P$-th power in the residue field precisely when its Kummer Frobenius value is zero, since the $P$-th roots of unity are present and $r\ne p$. For one specified root this is $t_i=z$, holding for $PM$ choices. If any possible cusp is allowed, use the union of the three hyperplanes. Each pair has intersection of size $M$, and the triple intersection has size one: $t_1=t_2=t_3=z$ and $3z=0$ imply $z=0$. The allowed fraction is exactly

$$

                 \frac{3PM-3M+1}{P^2M}
                  =\frac3P-\frac3{P^2}+\frac1{P^2M}.                  \tag{8}

$$

For a named cusp at a named place the fraction is $1/P$. This last conditional count is not used to choose after inspecting a rational Frobenius element.

* Suppose the required base element induces the transposition $\sigma$ on the $x_i$ and inversion on $\zeta_P$. This is the inert-pole type. Choose an actual complex conjugation $c_\sigma$ on $\mathcal L$ inducing this transposition (all three are conjugate), of order two. Its action on the radicands sends $u_i$ to $u_{\sigma(i)}^{-1}$ and $b_P$ to $b_P^{-1}$. Its action on values in $\mu_P$ also inverts. The two signs cancel in its conjugation action on $H$: it permutes the $t_i$ by $\sigma$ and fixes $z$. This follows directly by evaluating the character on $c_\sigma^{-1}u_i$ and applying $c_\sigma$ to the value. Any lift on $\mathcal L$ of the prescribed element on $K_0$ is $h c_\sigma$ with $h\in H$. The residue-field Frobenius after passage to $K_0$ is its square $h+\sigma h$ in additive coordinates, since the residue degree over the rational field is two. At its fixed cusp $\nu$, the unit coordinate of the square is $2t_\nu$, and the coordinate of the residual block is $2z$. Membership in the norm-one $P$-th powers is equivalent to membership in the $P$-th powers in $\mathbf F_{r^2}$ by §2. Thus one needs $2t_\nu=2z\bmod P$, i.e. $t_\nu=z$, a fraction exactly

$$

                                  1/P .                                \tag{9}

$$

There is no loss of the inert-pole row when $p\nmid r-1$.

In particular these are genuine further congruences on *potential* pole primes even after imposing any nonempty allowable splitting pattern in the complete CM torsion extension $D$. They are independent of the order of the class group of a field produced from varying numerator primes. Taking only $D=K_0$ gives a direct quantitative denominator statement. The degrees over $\mathbf Q$ are disjoint with Galois group $S_3\times(\mathbf Z/P)^\times$. The base split identity has density $1/(6\varphi(P))$; the three transpositions with cyclotomic value $-1$ together have density $1/(2\varphi(P))$. Discard all other elements since a pole must have the specified residue type and a cusp. The set of primes allowed by the fixed residual class $b_P$, with the actual cusp *unspecified*, has natural prime density exactly

$$

     \delta(P,M)=
       \frac1{\varphi(P)}\left(\frac1P-\frac1{2P^2}
                                       +\frac1{6P^2M}\right).           \tag{10}

$$

This is an upper bound for the density after additional original torsion requirements are imposed absolutely. If $b_P$ is specified as a class, $M$ is its order and neither the field nor the criterion uses the full original $(X,Z)$. In particular for $M=1$ all fields in (10) are fixed solely by $d,P$. For arbitrary $M$, only one radical varies and (8)–(10) have the displayed uniform numerical values.

For fixed $d,P,b_P$, the logarithmically weighted count of possible positive integer denominator bases $Y\le x$ subject to this obstruction is at most $(\log x)^{\delta(P,M)+o(1)}$: explicitly this bounds $\sum 1/Y$ over such a set. To see it, bound the sum by the finite Euler product $\prod_{r\le x,\ r\ {\rm allowed}}(1-1/r)^{-1}$. Chebotarev and partial summation give $\sum_{r\le x,\ r\ {\rm allowed}}1/r=(\delta(P,M)+o(1))\log\log x$; the prime-power tail is bounded. Finitely many exceptional primes could be allowed without affecting this exponent. The error is for the fixed field and is not uniform as the input class or exponent varies. In particular it concerns integer denominator bases, not a positive-density or zero-density assertion about curves ordered by height. A finite set of true poles can consist entirely of allowed primes. Neither this count nor (7) on its own proves that an unrestricted actual record has a forbidden pole.

For the prime-distribution step we use the ordinary Chebotarev density theorem; for the degree-one and ray-class formulation see H. W. Lenstra, Jr., and P. Stevenhagen, *Primes of degree one and algebraic cases of Čebotarev's theorem*, L'Enseignement Mathématique 37 (1991), pp. 17–30, discussion following Theorem 2, [author's copy](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1991d/art.pdf). Full polynomial and normalization prerequisites are supplied above and in the two named formal sources.

## 4. A lower bound for each true pole from the smallest residual block

There is a deterministic consequence even when the support of $Y$ and the prime factors of $Q^*$ were not prescribed. Replace the remainders in (1) by the balanced representatives $e_j$ of $m_j\bmod P$ with $|e_j|\le(P-1)/2$. Define

$$

 R_P=\prod_jq_j^{|e_j|},\qquad
 B_*=\prod_{e_j\ge0}\pi_j^{e_j}\prod_{e_j<0}\bar\pi_j^{-e_j},\qquad
 b_*=B_*/\bar B_* .

$$

This has the same class $b_P$. Its absolute logarithmic height is $\tfrac12\log R_P$: the conjugate complex absolute values are one and the rational denominator-ideal norm is $R_P$. Among norm-one representatives of the class in $k$ this is minimal. At the two places over each $q_j$ any such representative has opposite valuations in the specified congruence classes modulo $P$; their least common absolute size is $|e_j|$. Contributions at further prime pairs cannot reduce these heights. This measurement permits arbitrarily many complete $P$-multiple blocks free of cost.

For $s\ge1$ form a single rational integer

$$

 D_s=\frac1w\,\operatorname{N}_{K/k}
              \bigl(B_*^s-u_1^s\bar B_*^s\bigr)\in\mathbf Z\setminus\{0\}.
                                                                        \tag{11}

$$

The norm is independent of the selected $u_i$, as $K/k$ cycles them. Conjugation over $\mathbf Q$ changes its sign, because it inverts the $u_i$ up to permutation, interchanges $B_*,\bar B_*$, and $\prod u_i=1$. Every integral element of $k$ of trace zero is an integer multiple of $w$; this gives integrality. If the factor vanished, $u_1^s=b_*^s\in k$, hence $u_1^s=u_2^s$, contradicting the independence proved in §1. There are fixed effective $C_d\ge1$ such that

$$

                  \log |D_s|\le s\left(\tfrac32\log R_P+C_d\right).
                                                                        \tag{12}

$$

Indeed both $|B_*|,|\bar B_*|$ equal $\sqrt{R_P}$. Take the product of the three archimedean bounds
$R_P^{s/2}(1+|u_i|^s)$, and absorb the fixed factor $1/\sqrt d$. The maximum $C_d$ is absolute over the five fields.

For *each* original pole use $s_r=(r-\chi_k(r))/P$. The necessary condition (2) implies $(b_*/u_{\nu(r)})^{s_r}=1$ in its residue norm-one group. Hence a prime of $K$ over the actual $r$ divides the corresponding factor of (11), so $r\mid D_{s_r}$ since $r\nmid d$. In particular

$$

      r-\chi_k(r)\ \ge\
         \frac{P\log r}{C_d+\tfrac32\log R_P},\qquad
      \sum_{\substack{r\mid Y\\s_r\le T}}\log r
           \ \le\ \frac{\lfloor T\rfloor(\lfloor T\rfloor+1)}2
                    \left(C_d+\tfrac32\log R_P\right).                 \tag{13}

$$

For the sum, each distinct $r$ at the same $s$ divides the *same nonzero* integer $D_s$. Thus the product of those rational primes divides $|D_s|$. This proves the assertion for any positive $T$. If an actual pole has $s_r\le T$ then $R_P\ge\exp(-2C_d/3)r^{2/(3T)}$. If $R_P=1$, *all* true poles obey $r\gg P\log(2P)$, a new restriction in particular on inert poles, where the original Tate congruence alone allows $r\asymp P$. If $R_P=P^{o(1)}$, every true pole has $(r-\chi_k(r))/P\to\infty$ as $P\to\infty$. These conclusions do not rely on the distribution of actual pole primes.

For example $R_P=1$ means all $m_j$ are multiples of $P$ and one can use $B_*=1$. The norm of $1-u_1$ is the value $1-s-(s+3)-1=-2s-3=D_0/w$ of the monic polynomial (4) at one (here $s$ denotes its coefficient). The norm of $1+u_1$ is $-1$. Consequently $|D_2|=|D_1|=|D_0/d|$, whose five values in order are

$$

           7,\quad 27,\quad 3^4\cdot7,\quad
           3^3\cdot7\cdot31,\quad 3^3\cdot7\cdot11\cdot19\cdot127 .

$$

No rational prime $r$ in this finite set has $(r\pm1)/2$ a power of a prime $p>37$; the only member exceeding $73$ is $127$, and $126/2=63,\ 128/2=64$. Therefore neither $2P-1$ nor $2P+1$, if prime, is a true pole when $Q^*$ is a $P$-th power, for every original $p>37$ (the identities and necessity do not require the unit-index threshold). The integer $s_r$ at any true pole is even because both $r,P$ are odd. This small-cofactor example uses the fixed unit norms, not a search over original primes.


## Verification, primary inputs, and actual-pole quantifiers

For the standard perfect Kummer pairing, see J. S. Milne, [Fields and Galois Theory](https://www.jmilne.org/math/CourseNotes/FT.pdf), Theorem 5.30 and Remark 5.32, pp. 75–76. The root directly read the theorem, its proof and the pairing. Before using that pairing here, the source proves injection of the original multiplicative classes at every prime-power depth, computes the two-dimensional unit subgroup, and proves its directness with the one varying residual class. Thus the precise order $P^2M$ is justified rather than assumed.

The original 21,736-character source was read independently by the root, global and height readers; the full 26,039-character version including §4 was read by the root and height readers. The root checked both signs in the inert Frobenius action, the three-hyperplane count including the triple intersection, the common representative across all primes in (7), and the anti-invariance that makes (11) a rational integer. Exact integer checks give $D_1=7,27,567,5859,5016627$ and $D_2=-D_1$; their prime factorizations are those displayed in §4. The largest prime occurring is $127$, with possible values $(127-1)/2=63$ and $(127+1)/2=64$, neither a power of a prime exceeding $37$.

The inequalities (13) and the resulting actual-pole exclusions are deterministic necessities for the same original primitive pair. The density (10), in contrast, is for candidate primes with a fixed residual class; all the finitely many prime divisors of an actual denominator could lie in that set. Neither argument silently assumes a forbidden prime occurs, and the unrestricted Serre-uniformity conclusion remains unpaid.
