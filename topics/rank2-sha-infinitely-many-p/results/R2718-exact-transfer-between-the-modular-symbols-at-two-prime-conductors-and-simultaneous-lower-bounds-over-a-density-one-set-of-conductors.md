# R2718 — Exact transfer between the modular symbols at two prime conductors and simultaneous lower bounds over a density-one set of conductors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-exact-transfer-between-the-modular-symbols-at-two-prime-conductors-and-simultaneous-lower-bounds-over-a-density-one-set-of-conductors.md)。以下保留全部证明正文。

# Exact transfer between the modular symbols at two prime conductors and simultaneous lower bounds over a density-one set of conductors

Let $f$ be the rational newform and $\alpha(x)=D[x]^+_f$ the integral even modular symbol used in [R2733](../notes/2026-12-12-the-full-prime-conductor-rank-bound-and-an-untrimmed-integral-tensor-at-every-good-prime.md). Thus $\alpha(0)=0$, $\alpha(-x)=\alpha(x)$, and $\alpha$ has period one. Let $N$ be its level. Fix the period lattice $C\mathbf Z$ and the congruence level $L=L_*$ of [R2714](../notes/2026-12-12-independent-integer-values-of-the-original-modular-symbols-at-the-same-rational-marks-in-every-minus-one-progression.md), increasing $L$ by a multiple if necessary so that $L\ge3$. Write $\mu$ for the modular period homomorphism on $\Gamma_0(N)$. One has $\mu(\Gamma(L))=C\mathbf Z$.

Let $m>1$ be odd and coprime to $LC$. Fix a reduced progression of prime conductors $q$ compatible with $q\equiv1\bmod m$, and restrict to this intersection. For each such prime take any surjective index $\lambda_q:\mathbf F_q^\times\to\mathbf Z/m$. For each $\epsilon>0$, on a subset of relative natural density one, **every** pair $(u,v)\in(\mathbf Z/m)^2$ occurs at least
$$
                          (\log q)^{\log 2-\epsilon}                \tag{1}
$$
times among the distinct residues $r\in\mathbf F_q^\times/\{\pm1\}$ with
$$
                   \alpha(r/q)\equiv u\bmod m,\qquad \lambda_q(r)=v.
$$
The property is invariant under changing the orientation of the index. In each cell $q\equiv b\bmod L$, one can choose a fixed characteristic-zero value $\lambda_{b,u}\equiv u\bmod m$ and require the exact equation $\alpha(r/q)=\lambda_{b,u}$ in (1). In the cell $b=-1$ one can prescribe any fixed finite list of multiples of $C$ as the exact coefficients, simultaneously with all the indices $v$. This includes any prescribed minus-one progression coprime to $m$ upon subdividing by the finitely many cells. Any further restriction to a fixed positive-density subset of the original progression preserves these density-one assertions, including compatible Frobenius conditions in the finite division and Poincaré extensions of R2710 and R2745.

The arithmetic input consists of an exact identity between the actual coefficients at two prime conductors, elementary Kummer extensions of rational primes, and the normal order of the number of prime divisors of a shifted prime. The number of marked original summands increases with the conductor even when their integral coefficient is fixed in advance.

## Exact coefficient transfer

Fix a prime $d\nmid L$, a prime $q\ne d$ with $q\equiv-d\bmod L$, and put $n=(q+d)/L$. For every positive divisor $B$ of $n$, $c=LB$ is coprime to $d$ and $q$ as soon as $q>d$. Write $\bar c_\ell$ for the inverse of $c$ modulo $\ell$. Then
$$
                       \alpha(\bar c_q/q)=\alpha(\bar c_d/d).
                                                                    \tag{2}
$$
Indeed choose $a,b_0\in\mathbf Z$ with $ad-b_0c=1$ and take $\gamma=(\begin{smallmatrix}a&b_0\\c&d\end{smallmatrix})\in\Gamma_0(N)$. For the integer $t=-(q+d)/c$, its image is $r/q$ with $r=(aq+1)/c$. The transformation formula and translation invariance give
$$
          \alpha(r/q)=\mu(\gamma)+\alpha(t)
                    =\mu(\gamma)+\alpha(0)=\alpha(b_0/d).
$$
Now $r\equiv\bar c_q\bmod q$, and $b_0\equiv-\bar c_d\bmod d$; use the even symbol. The proof uses no averaging and no reduction in the coefficient ring.

## Choosing the exact old coefficient

For a reduced class $b\bmod L$, choose a lift $\gamma_b\in\mathrm{SL}_2(\mathbf Z)$ of $\operatorname{diag}((-b)^{-1},-b)\bmod L$. It lies in $\Gamma_0(N)$. Values of $\mu$ on the indicated coset of $\Gamma(L)$ run over $\lambda_b+C\mathbf Z$, $\lambda_b=\mu(\gamma_b)$. This coset meets every class modulo $m$. For $b=-1$ take the identity lift, so the coset is exactly $C\mathbf Z$.

Fix one desired integer $h$ from this coset and a matrix with value $h$. We may arrange its bottom-left entry $c_0$ to be nonzero by right multiplication by a lower elementary matrix in $\Gamma(L)$ if necessary. Parabolic elements have zero period. Right multiplication by an upper elementary matrix in $\Gamma(L)$ then adds a multiple of $Lc_0$ to the lower-right entry $d_0$. Since $\gcd(d_0,Lc_0)=1$, Dirichlet's theorem supplies a fixed large positive prime $d=d_0+kLc_0$ avoiding all fixed moduli. It still satisfies $d\equiv-b\bmod L$. Set $w=c_0/L\bmod d$. This is a unit, and evaluating the matrix at zero gives
$$
                       \alpha(\overline{Lw}_d/d)=h.
$$
Consequently, for every prime $q$ in the cell and every divisor $B\mid(q+d)/L$ satisfying $B\equiv w\bmod d$, formula (2) fixes the exact coefficient at $(LB)^{-1}\bmod q$ to be $h$.

## Prime divisors supplying both congruence conditions

Combine all the fixed progression conditions, including $q\equiv b\bmod L$ and $q\equiv1\bmod m$, into one reduced residue class modulo $F$. Here $mL\mid F$ and $d\nmid F$. For density one of these $q$, the following holds simultaneously for all $(x,y)\in\mathbf F_d^\times\times\mathbf Z/m$:
$$
     \text{there is a prime } e\mid n,\qquad e\equiv x\bmod d,
                         \qquad\lambda_q(e)=y.                      \tag{3}
$$
One may exclude any fixed finite set of candidate primes $e$.

Here are the independence and orientation details. Let $K=\mathbf Q(\mu_m)$ and temporarily use degree-one primes of $K$ above rational $q$; the residue identification of $\mu_m$ supplies an orientation of the $m$th-power residue index. For a fixed finite list of distinct primes $e$ outside $Fdm$, their classes generate a free $(\mathbf Z/m)$-module of the given rank in $K^\times/K^{\times m}$, by valuation at primes above the distinct $e$. Kummer theory gives the full independent coordinates. The extension obtained by adjoining positive $m$th roots of the $e$ has maximal abelian subfield $K$ over $\mathbf Q$: conjugation by complex conjugation inverts its Kummer group, whose order is odd. Conversely its quotient by the Kummer group is abelian. Thus this extension and every cyclotomic compositum containing $K$ intersect in $K$, even if the conductor of the latter contains some of the very same primes $e$.

For each candidate $e\equiv x\bmod d$, divisibility by $e$ means $q\equiv-d\bmod e$. Conditional on the original progression the congruence has density $1/(e-1)$ and the Kummer condition has density $1/m$, independently. For finitely many candidates these events are independent by Chebotarev over $K$ and the Chinese remainder theorem. Degree-one primes of $K$ account for the prime-ideal asymptotic; above a split rational prime all their norms equal $q$. Dirichlet's theorem in reciprocal-sum form gives $\sum_{e\equiv x\bmod d}1/(e-1)=\infty$. Hence the relative upper density of missing the prescribed pair is at most the arbitrarily small finite product of $1-1/(m(e-1))$. Intersect the resulting finitely many density-one sets. Since the resulting all-pairs assertion is unchanged by multiplying the orientation by any unit modulo $m$, it descends to rational primes and holds for every choice of index. This proof needs only Chebotarev for one finite list at a time.

## Multiplication by one designated divisor

Choose one prime as in (3) for each type and call the set of chosen primes $S_q$. They are distinct, and $|S_q|=g=m(d-1)$ is fixed. In the product of the distinct primes dividing $n$ outside $S_q$, take an arbitrary squarefree divisor $B_0$. For a prescribed index $v$, choose the designated prime $e$ of type
$$
             (w B_0^{-1}\bmod d,\ -v-\lambda_q(L)-\lambda_q(B_0)).
$$
Then $B=B_0e\mid n$, $B\equiv w\bmod d$, and $\lambda_q((LB)^{-1})=v$. Distinct choices of $B_0$ give distinct $B$, because deleting the designated prime recovers $B_0$. The residues $(LB)^{-1}\bmod q$ are distinct even up to sign. Indeed equality up to sign would give $B\equiv\pm B'\bmod q$, whereas $B,B'\le(q+d)/L<q/2$ for all sufficiently large $q$. This yields the simultaneous quantitative bound
$$
                  \#\{r:\alpha(r/q)=h,\ \lambda_q(r)=v\}
                       \ \ge\ 2^{\omega(n)-g}.                      \tag{4}
$$

For completeness, the shift $d$ is fixed before $q$ varies. For primes $q\le X$ in the fixed progression, count the prime factors $e\le X^{1/6}$ of $q+d$ with $e\nmid FdL$. The mean in this progression is $\sum_{e\le X^{1/6},\,e\nmid FdL}1/(e-1)+o(1)=\log\log X+O(1)$. For the off-diagonal second moment the relevant reduced classes have moduli $Fee'$ for distinct primes, each modulus occurring at most twice. The Bombieri–Vinogradov theorem up to $O_F(X^{1/3})$ gives the sum of the main terms with error $O_A((\log X)^{-A})$ after division by the number of primes in the fixed progression, with arbitrary fixed $A$. Thus the variance is $O(\log\log X)$, by comparison with the independent Bernoulli indicators of means $1/(e-1)$. Omitted fixed factors and all factors above $X^{1/6}$ change the count by $O_{F,d,L}(1)$. Chebyshev's inequality and deletion of $q\le\sqrt X$ now give, for each $\delta>0$, $\omega((q+d)/L)\ge(1-\delta)\log\log q$ on a relative-density-one subset. Substitution into (4), followed by a finite intersection over the fixed targets and cells, proves (1). For the distribution theorem used here see E. Bombieri, [On the large sieve](https://doi.org/10.1112/S0025579300005313), Mathematika 12 (1965), 201–225.

## Exact cancellation of even-order components of a full divisor sum

There is a further identity distinguishing (4) from a nonvanishing assertion for a sum over residues. Fix $d$ as in (2), put $H=\mathbf F_d^\times/\{\pm1\}$, and assume $\gcd(|H|,m)=1$. Write $A=\mathbf Z/m$ and $U=\mathbf Z/m$ additively. Form the group-ring element
$$
    Z_{q,d}=[(\bar L,\lambda_q(L))]
          \prod_{e^\nu\parallel n}\left(\sum_{j=0}^\nu
                       [(\bar e,\lambda_q(e))]^j\right)\ \in A[H\times U],
                                                                    \tag{5}
$$
where a bar here denotes the class of a unit in $H$. For $a\in H$, put $h_d(a)=\alpha((a^{-1}\bmod d)/d)$. Pairing (5) with the function $(a,y)\mapsto h_d(a)y^2$ gives exactly the quadratic moment of the **entire** set of divisors $B\mid n$, one representative per sign pair, using their actual symbols at $q$. This follows from (2) and $\lambda_q((LB)^{-1})^2=\lambda_q(LB)^2$.

For density one of the primes in the cell, every character component of (5) at a character of $H$ of even order maps into the cube of the augmentation ideal of $A'[U]$, where $A'$ is a faithfully flat splitting extension of $A$ for $H$. Indeed choose $x\bmod d$ on which a given such character has value $-1$. For infinitely many candidate primes $e\equiv x\bmod d$ the event $e\parallel n$ has probability $1/e$ in the given progression. Finite collections of these events are independent by the Chinese remainder theorem. The divergent reciprocal sum shows that density one of $q$ have at least three distinct such $e$: for example partition the candidates into three disjoint sets, each having divergent reciprocal sum. Each corresponding factor of (5) becomes $1-[\lambda_q(e)]$, which lies in the augmentation ideal. The character decomposition may equivalently be made after splitting separately over the prime-power factors of $A$, using the roots of unity of order dividing $|H|$ in an unramified coefficient extension. The function $y\mapsto y^2$ kills the cube by the third finite-difference identity over $A'$.

The constant component of $h_d$ vanishes integrally for $d\nmid N$: the Hecke relation at the cusp zero gives $\sum_{r=1}^{d-1}\alpha(r/d)=(a_d-2)\alpha(0)=0$. If $H$ is a $2$-group, all the nonconstant components have even order. It follows that the quadratic moment of the whole indicated divisor set then vanishes modulo $m$ on a relative-density-one set. For a general $H$, only its odd-order characters can contribute on that set. The argument imposes no vanishing on terms outside this explicit divisor set. Controlling cancellation with those remaining original terms is still needed to deduce nonvanishing of the full tensor or finiteness of the usual primary group.
