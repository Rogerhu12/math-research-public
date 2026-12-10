# R1628 — A bounded dual Hermite reading for both study types

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-one-two-type-hermite-reading-with-a-superexponential-real-tail-and-the-exact-original-denominator.md)。以下保留全部证明正文。

# A single two-type Hermite reading with a uniformly bounded real value and a superexponential tail

Use the rational integral input $P_*$ and the primal lattices $\mathcal B_N\subset\mathcal M_N\subset W_N$ of [the simultaneous ordinary and inert comparison](R1585-the-exact-second-difference-lattice-of-the-original-ordinary-logarithm.md). Degree $N$ runs over multiples of six and $W_N$ has coordinates $w^6,\ldots,w^N$ in the marked rational frame $U=(\sigma/w)^{90}$. Let $c>0$ be the fixed integer for which $UP_*(w^6)=cC$, $C=s_{225}$. In the dual rational space use the basis
$$
    h_n(f)=n![z^n]U(z)f(w(z)^6),\qquad 6\mid n,\quad0<n\le N .
$$
These are coordinate functionals on *all* jets. In particular $h_n(P_*)=c\,h_n(C)$. Put $D_p(N)=\lfloor N/(p-\chi_K(p))\rfloor$, $e_p(N)=D_p(N)+v_p(D_p(N)!)$ and
$$
 J(n)=\prod_{\substack{p\notin S\\p\ {\rm split}}}
                    p^{e_p(n)-v_p(n!)} .
$$
The local constants $a_p^*$ are the original ordinary logarithmic moment or the marked inert first derivative in the normalization of the primal comparison. A zero is assigned infinite valuation.

For each $N$ there is one rational linear combination
$$
                  x_N=\sum_{\substack{0<n\le N\\6\mid n}} c_{N,n}\,h_n(P_*)
$$
with the simultaneous properties
$$
 \begin{split}
   {\rm den}(x_N)&=\prod_{p\notin S}p^{(e_p(N)-v_p(a_p^*))_+},\\
   |c_{N,n}|&\le [2\,n!J(n)]^{-1},\\
   \sup_N |x_N|&<\infty,\qquad
   \sum_{m<n\le N}|c_{N,n}h_n(P_*)|
        \le \exp\big(-\tfrac12 m\log m+O(m+1)\big).
 \end{split}                                                     \tag{1}
$$
The coefficients may be chosen without using $P_*$ or the values of its moments. A bound on the whole reading includes both reduction types in one rational number with an exact finite-place denominator.

For a full integral lattice $L$ in a rational space write $L^\vee$ for its $\mathbf Z$-valued dual. The finite pairing
$$
 \mathcal B_N^\vee/\mathcal M_N^\vee
      \ \times\ \mathcal M_N/\mathcal B_N \longrightarrow\mathbf Q/\mathbf Z
$$
is perfect by Smith form. The primal group is cyclic of order $\prod_{p\notin S}p^{e_p(N)}$. Choose a generator of its dual and any rational lift $\tau_N\in\mathcal B_N^\vee$. A generator of the character group of a finite cyclic group is faithful. The denominator of $\tau_N(P_*)$ is consequently **exactly** the order of $P_*$ in the primal group, including at the finite exceptional places, where it is one. This proves the first part of (1) using the actual order in R1585, not the order of the ambient cyclic group.

Here is the leading dual coefficient. The map $\mathcal M_n\to\mathcal M_{n-6}$ is onto and its kernel in the pure last $w^n$ line is $J(n)\mathbf Z$. This follows also by dividing the two determinant indices in the primal comparison. In the Hermite evaluation basis the diagonal at this pure last coordinate is $n!$. Hence
$$
                  [h_n]\mathcal M_n^\vee
                            =(n!J(n))^{-1}\mathbf Z .             \tag{2}
$$
Indeed integrality on the kernel forces that denominator. Conversely an integer linear form on the pure kernel extends to the whole lattice since its quotient is free. A lower-level dual functional, pulled back to level $N$, keeps its coefficients on $h_j$ for $j\le n$ and acquires no higher terms.

Reduce the coefficients of the chosen lift in descending order by (2), choosing at each step the representative in the half-open interval of length $1/(n!J(n))$ centered at zero. Each adjustment belongs to $\mathcal M_N^\vee$, so the same character is retained. Uniqueness for each dual class follows by considering the largest coefficient where two such representatives differ. This proves the second assertion in (1). In particular the inert places enter the leading dual basis through $v_p(n!)$ even though they impose no first primal lattice restriction. This is the difference from the only-ordinary dual estimate.

Finally on the complex plane the fixed degree-$90$ section has $|C(z)|\le A\exp(B|z|^2)$ in the reduced frame, by the Gaussian metric and compactness of a lattice fundamental parallelogram. Cauchy's inequality at radius proportional to $\sqrt n$ gives $|[z^n]C|\le\exp(-\tfrac12 n\log n+O(n))$. Since $J(n)\ge1$, (2) bounds each summand of (1) by $|c|\,|[z^n]C|/2$. The resulting series is absolutely summable and its tail has the last bound in (1).

If only finitely many study primes have finite usual primary group, then (1) puts $x_N$ on a rational grid of denominator at most $\exp(O_T(N))$, where $T$ is that finite set. The superexponential error in (1) measures approximation to the *actual low partial reading with the same $N$-dependent coefficients*. Those coefficients need not agree when $N$ changes. Bounding the distance to that partial reading is not a bound on the distance to an integer. This distinction persists even though the whole real reading is now bounded independently of the window.


## 补证：The forced denominators at every native position

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-forced-denominators-of-the-low-hermite-coefficients-in-a-simultaneous-two-type-reading.md)。以下保留全部证明正文。

# The forced denominators of low Hermite coefficients in a simultaneous two-type reading

Use $\mathcal B_N\subset\mathcal M_N\subset W_N$ from [the primal comparison](R1585-the-exact-second-difference-lattice-of-the-original-ordinary-logarithm.md). In rational linear coordinates $h_n(f)=n![z^n]U(z)f(w(z)^6)$, $U=(\sigma/w)^{90}$, take any rational lift
$$
 L_N=\sum_{6\mid n,\ 0<n\le N}c_{N,n}h_n\in\mathcal B_N^\vee,\qquad
 [L_N]\text{ generates }\mathcal B_N^\vee/\mathcal M_N^\vee .
$$
This includes the lift of each faithful character with the superexponential tail on the original section in [the real estimate](../notes/2026-12-10-one-two-type-hermite-reading-with-a-superexponential-real-tail-and-the-exact-original-denominator.md).

For a retained study prime let $r=p-\chi_K(p)$, $D=\lfloor N/r\rfloor$, $e=D+v_p(D!)$. For $1\le j\le D$ take $u_{p,j}=1$ at a split prime and $u_{p,j}=(rj)![z^{rj}]U(z)$ at an inert prime. The latter number is nonzero. Then
$$
 v_p(c_{N,rj})=-e+v_p\binom Dj-1-v_p(j)-v_p(u_{p,j}).       \tag{1}
$$
The minimum valuation of that coefficient on $\mathcal M_N^\vee\otimes\mathbf Z_p$ is
$$
                 -e+v_p\binom Dj-v_p(u_{p,j}).               \tag{2}
$$
Consequently even an adjustment involving all other degrees preserves the valuation (1).

## Split primes

Extend scalars to the completed unramified integers. The original diagonal change from $h_n$ to moments multiplies the coordinate by the unit $\Omega^n E_{C,n}$. In these transformed coordinates the first dual lattice consists of polynomials in $t^6$ which are integer-valued on $\mathbf Z_p^\times$ up to a constant. Tame averaging preserves the $rj$ coefficients and reduces the computation to polynomials of degree at most $D$ in $X=t^r$ on $1+p\mathbf Z_p$.

Put $v=1+p$. An integer-valued basis before discarding constants consists of
$$
 I_l(X)=\frac{\prod_{k=0}^{l-1}(X-v^k)}
                {\prod_{k=0}^{l-1}(v^l-v^k)},\qquad 0\le l\le D .
$$
Indeed $v_p(v^z-v^k)=1+v_p(z-k)$ on $\mathbf Z_p$, and triangular evaluation at the first $D+1$ nodes proves spanning. For $1\le j\le l$ the numerator's $X^j$ coefficient is a power of $v$ times a signed Gaussian binomial $\left[{l\atop j}\right]_v$. Its product formula and $v_p(v^a-1)=1+v_p(a)$ give valuation $v_p\binom lj$. The denominator has valuation $l+v_p(l!)$. The coefficient valuation $-l-v_p(j!)-v_p((l-j)!)$ decreases strictly with $l$, attaining its minimum at $D$. This proves (2).

The original split character representative in [the logarithm interpolation](../notes/2026-12-10-the-exact-second-difference-lattice-and-its-factorial-index-for-the-original-ordinary-jets.md) is
$$
 p^{-e}Q_D(X)=-p^{-e}\sum_{j=1}^D\frac{b_j}{v^j-1}X^j,\qquad
 \prod_{k=0}^{D-1}(1-v^{-k}X)=1+\sum_{j=1}^D b_j X^j .
$$
Here $v_p(b_j)=v_p\binom Dj$. The denominator $v^j-1$ contributes $1+v_p(j)$. The original diagonal unit preserves this valuation. Any generator differs from a unit multiple of this lift by a first dual vector, whose coefficients satisfy (2). Unramified scalar extension preserves the valuation of these coefficient ideals.

## Inert primes

Over $\mathcal O=\mathbf Z_p[\sqrt{-3}]$ use $g=(1+p\sqrt{-3})/(1-p\sqrt{-3})$ and $T=\rho(g)-1$ from the primal comparison. The invariant jet is generated integrally by the tame projection of $U$. In this presentation the invariant mass-zero first lattice consists of all polynomials $b(T)$ of degree at most $D$ with integral coefficients and $b(0)=0$. Put $x_i=g^{ri}-1$ for $0\le i\le D$. In holomorphic coordinates the norm-one action scales the argument by $g$, so the $ri$-th Hermite coordinate of this jet is $b(x_i)u_{p,i}$ for $i>0$. Cyclicity implies $u_{p,i}\ne0$, since over the fraction field the invariant space contains the jet with that coordinate one and all others zero. Tame averaging preserves each of these coordinates.

The jet with a single unit $h_{rj}$ coordinate and all others zero is represented by $l_j(T)/u_{p,j}$, where
$$
 l_j(T)=\prod_{\substack{0\le k\le D\\ k\ne j}}\frac{T-x_k}{x_j-x_k}.
$$
The numerator is integral, monic and divisible by $T$. Its denominator has valuation $D+v_p(j!)+v_p((D-j)!)=e-v_p\binom Dj$. Evaluation of integral duals on that jet gives precisely the ideal (2), with equality attained by extracting $[T^D]$ on the invariant component. The integral tame projector extends this functional to the whole lattice.

The original second-lattice generator is $p^{-e}(\sqrt{-3})^{-1}b'(0)$ modulo integral duals. In $l_j'(0)$ the numerator has valuation $\sum_{1\le k\le D,\ k\ne j}(1+v_p(k))=e-1-v_p(j)$. Dividing by the above denominator, by $p^e$ and by $u_{p,j}$ proves (1) since $(\sqrt{-3})^{-1}$ is a unit. The original cyclic character descends, and the unramified extension preserves the coefficient-ideal valuation.

## Fixed low terms

For each fixed $n>0$ divisible by six let $S_n$ be the retained primes for which $r\mid n$. For $j=n/r$ fixed, $v_p\binom Dj=O_{n,p}(\log N)$ and $e=pN/(r(p-1))+O_p(\log N)$. Consequently every sequence of faithful lifts through $6\mid N$ satisfies
$$
 \sum_{p\in S_n}\max(0,-v_p(c_{N,n}))\log p
       =N\sum_{p\in S_n}\frac{p\log p}{(p-1)(p-\chi_K(p))}
                  +O_n(\log(2N)).                                   \tag{3}
$$
For $h_n(P_*)\ne0$ the same asymptotic holds after multiplication by this fixed physical value. In the full reading $L_N(P_*)$, the primal comparison gives exponent $(e-v_p(a_p^*))_+$. Thus when $a_p^*=0$ the terms cancel to integral precision for every $N$. The bound on the real tail controls the distance to a partial sum whose coefficients already have the growing native denominators (3).

There is also a rational lift with the denominator of each $c_{N,n}$ supported on $S_n$. Start with any rational representative of the given faithful character. At each $p$ with $D>0$ erase its coefficients outside $r\mid n$. In the Hermite coordinates this operation is the rational projection onto those weights, preserving the local character class since the character factors through tame averaging in both constructions above. At the other places take the zero representative. Approximate these vectors coefficientwise by rational numbers integral away from the active primes, to any required finite precision, by ordinary CRT after clearing denominators. At active primes take precision sufficient to put the error in the first dual lattice and to impose integrality in every erased coordinate. At the finite exceptional places and any remaining primes where the Hermite basis is not integral, impose sufficient divisibility that the linear form is in the first dual lattice there as well. For a fixed window only finitely many primes enter these extra conditions. This yields the claimed denominator support, with exact exponents from (1). The support assertion concerns this particular lift. Formula (1) applies also to the centered lift satisfying the real tail bound.
