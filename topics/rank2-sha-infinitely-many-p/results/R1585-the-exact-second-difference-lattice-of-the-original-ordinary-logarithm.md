# R1585 — The exact second difference lattice of the original ordinary logarithm

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-exact-second-difference-lattice-and-its-factorial-index-for-the-original-ordinary-jets.md)。以下保留全部证明正文。

# The exact second difference lattice and its factorial index for the original ordinary jets

**Proved.** There is an optimal integral test for the split original logarithmic derivative in each Taylor window. Its extra elementary divisor is exactly
$$
                p^{e_p(N)},\qquad
 D=\lfloor N/(p-1)\rfloor,\qquad e_p(N)=D+v_p(D!).                \tag{1}
$$
It is one cyclic quotient, not one per tame character. The test below keeps the true connected Euler term and uses no reference denominators. It is optimal for the class of polynomial tests specified here, not an upper bound on the actual divisibility of the particular derivative.

## The finite lattice

Let $p\ge5$, $R$ the completed maximal unramified integer ring, $r=1+p$, and $W_N=R[1/p][t]_{\le N}/R[1/p]$. Constants are discarded. Write $\Delta_a P=P(at)-P(t)$ for $a\in\mathbf Z_p^\times$. Define
$$
 \mathcal I=\{P:P(t)-P(1)\in R\text{ on }\mathbf Z_p^\times\},
\quad \mathcal J=\{P:\Delta_a\Delta_b P(t)\in R
           \text{ on }\mathbf Z_p^\times\text{ for every }a,b\}.
$$
The first is a full lattice by interpolation. The quotient $\mathcal J/\mathcal I$ maps injectively into $R[1/p]/R$ by $P\mapsto P(r)-P(1)$. Indeed $t\mapsto P(t)-P(1)$ modulo $R$ is then a continuous homomorphism; it kills the tame subgroup and $r$ generates the principal units. Tame averaging thus gives an equivalent representative $P(t)=Q(t^{p-1})$, $\deg Q\le D$. One may equivalently work only with polynomials in $t^6$ if $6\mid p-1$.

Put $Y=t^{p-1}$ and normalize the character to $\ell(Y)=\log_p(Y)/\log_p r$. Its value at $t=r$ is $p-1$, a unit. If the character represented has order $p^a$, rescale the polynomial by a unit and by $p^a$. Then some degree $\le D$ polynomial $Q$ satisfies
$$
                 Q(rY)-Q(Y)\equiv1\pmod {p^aR}
                    \quad(Y\in1+p\mathbf Z_p).
$$
The polynomial $1+Q(Y)-Q(rY)$ has constant coefficient one. Interpolate it at $1,r,\ldots,r^D$ and evaluate at zero. The $i$th Lagrange multiplier has valuation $-D-v_p(i!)-v_p((D-i)!)$ since $v_p(r^j-1)=1+v_p(j)$ for $j\ne0$. Hence $a\le e_p(N)$.

Conversely write
$$
 \prod_{j=0}^{D-1}(1-r^{-j}Y)=1+\sum_{i=1}^D b_iY^i,\qquad
                  Q_D(Y)=-\sum_{i=1}^D\frac{b_i}{r^i-1}Y^i.          \tag{2}
$$
The product on $Y=r^z$ has valuation at least $D+v_p(D!)$, since $\binom zD\in\mathbf Z_p$ for every $z\in\mathbf Z_p$. Thus $Q_D(rY)-Q_D(Y)\equiv1$ at this precision. Telescope at nonnegative integer exponents and use continuity. We have proved
$$
             Q_D(Y)-Q_D(1)\equiv\ell(Y)\pmod {p^{e_p(N)}R}.
$$
Consequently $p^{-e_p(N)}Q_D(t^{p-1})$ represents a generator and the quotient is isomorphic to $R/p^{e_p(N)}$. This includes $D=0$.

## The actual linear form

Use $C=s_{225}$ and the Néron frame on $E_1$. Take a sufficiently large split prime with the indicated ordinary CM embedding, $p=a\pi$ with $\pi$ connected. Use the notation and the [ordinary trace identity (2)–(3)](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md). Thus the actual integral measure $\mu_C$ on $\mathbf Z_p$ has moments $\Omega^n h_n(C)$, $\Omega$ a unit, and its restriction $\nu$ to units has moments
$$
 m_n=\left(1-\frac{\eta_C}{a}\left(\frac{\pi}{a}\right)^n\right)
                      \Omega^n h_n(C),\qquad \nu(1)=m_0=0.
$$
The connected trace formula uses the genuine marked eigenvalue, not a square; the last equality uses $C(0)=0$. Define $A_p=\int\ell(t^{p-1})\,d\nu(t)$. With $n_i=(p-1)i$ this gives the sharp window congruence
$$
 -\sum_{i=1}^D\frac{b_i}{r^i-1}
       \left(1-\frac{\eta_C}{a}\left(\frac{\pi}{a}\right)^{n_i}\right)
               \Omega^{n_i}h_{n_i}(C)
          \equiv A_p\pmod {p^{e_p(N)}R}.                            \tag{3}
$$
One can use the integer ring of a larger completion throughout the lattice calculation if necessary. If $e_p(N)\le p-2$, the Euler subtraction in (3) is zero at the stated precision: its $i$th term has valuation at least $(p-1)i-1-v_p(i)$. This shortcut is not needed at any precision.

There is a completely algebraic homogeneous form of (3). Take the original $V=a_{5625}/a_{5625}(0)$, write $E_{S,n}=1-(\eta_S/a)(\pi/a)^n$ for $S=C,V$, and take any integer $M\ge (p-1)D$. In particular $M$ can be the same $N$ for all primes. Then
$$
 \mathcal T_{p,D,M}=
  -\sum_{i=1}^D\frac{b_i E_{C,n_i} E_{V,M-n_i}}{r^i-1}
                         h_{n_i}(C)h_{M-n_i}(V)
   \equiv E_{V,M}h_M(V)A_p\pmod {p^{e_p(N)}R}.                    \tag{4}
$$
Indeed integrate $y^M Q_D((t/y)^{p-1})$ against the two actual unit restrictions in that order. The constant and the term depending only on $\ell(y^{p-1})$ vanish by the first mass. Divide through by the single unit $\Omega^M$. In particular no algebraic periods occur in the left side. If $(p-1)\mid M$ and $1-\eta_V/a$ is a unit, the multiplier on the right is a unit, by the reduction of the unit moment to its mass. This unit condition is not needed for the divisibility implication. More generally the true loss is exactly the valuation of this single multiplier until the precision ceiling is reached.

In the important range $1\le D\le p-2$, $M\ge(p-1)(D+1)$, even the product weights can be chosen independently of the prime. Define once for all $k,D,M$ with $M\ge6k(D+1)$
$$
 W(k,D,M)=\sum_{i=1}^D\frac{(-1)^{i-1}}{i}\binom Di
                     h_{6ki}(C) h_{M-6ki}(V).
$$
For $6k=p-1$ one has exactly
$$
 W(k,D,M)\equiv h_M(V)(\log_p r) A_p
                           \pmod {p^{D+1}R}.                        \tag{5}
$$
Indeed truncate $\log Y$ through degree $D$ in $Y-1$. Its $Y^i$ coefficient for $i>0$ is the indicated number by the hockey stick identity. The tail valuations are at least $D+1$ since $j-v_p(j)\ge D+1$ for $j>D$ in this range. Repeat the product integral. All exponents of the nonconstant terms on both factors are now at least $p-1\ge D+1$, and the coefficients are integral at $p$, so that both Euler subtractions can be omitted, as can the one at $M$. If $M$ is not a multiple of $p-1$, there is no automatic claim that $h_M(V)$ is a unit.

## The simultaneous size

The index in (1) over the good split primes outside any fixed finite set $S$ satisfies
$$
 \sum_{p\equiv1\ (3),\ p\notin S}e_p(N)\log p
                  =\tfrac12 N\log N+O_S(N).                       \tag{6}
$$
Indeed $e_p=N/(p-1)+O(1+N/(p-1)^2)$ for $p\le N+1$, and it is zero thereafter. Use the prime number theorem in the fixed progression modulo three with its usual error term and partial summation. For this main term the subrange $p>\sqrt N+2$ contributes $\tfrac14N\log N+O_S(N)$, and one may lower $D$ by one there at a total cost $O(N)$, so (5) already accounts for that quarter in the common window $M=N$.

The [ordinary split comparison](../notes/2026-12-10-the-split-prime-support-of-the-original-hankel-ideals-from-tame-central-values.md) and the mass-zero comparison of R1567 identify a zero of $A_p$ with a vanishing linear term on the original mass-zero branch: change of principal generator is by a unit. In particular when the usual primary group is infinite the right sides of (3)–(5) vanish by the original ordinary comparison. Conversely $A_p\ne0$ is detected by (3) for all sufficiently large windows. The indices in (6) refer to local quotients. The homogeneous weights in (5) are rows depending on $k$; the product in (6) is **not** asserted to divide any one of those different rows.


## 补证：The rational filtered lattice and a simultaneous logarithmic reading

完整补证原稿见 [来源笔记](../notes/2026-12-10-one-rational-ordinary-lattice-with-an-exact-global-logarithmic-denominator.md)。以下保留全部证明正文。

# One rational ordinary lattice with an exact global logarithmic denominator

**Proved.** There is a single filtered lattice over $\mathbf Z$ on which the denominator of the original *linear* Hermite functional, at each split prime, is exactly the moving logarithmic defect. It does not require cross multiplication by a reference. We compute the complete degree indices of two lattices and the denominator of a simultaneous generator. This last denominator is that of one rational number in each window.

Use the fixed rational degree-$90$ chart $C=s_{225}$ on $E_1$, with $h_n=n![z^n]C$ in the Néron additive variable. Use the rational model of [R1567, marked central values, (5)](../notes/2026-12-10-two-ordinary-taylor-coefficients-of-the-native-unary-section-and-a-test-with-denominators-prime-to-the-study-prime.md). Equivalently fix the rational normalization in that note at the outset, absorbing the fixed rational factors into the excluded set. All indices below belong to $6\mathbf Z_{>0}$. Write
$$
        H\left(\sum c_n X^n\right)=\sum c_n h_n,\qquad
        D_p(N)=\lfloor N/(p-1)\rfloor,\quad e_p(N)=D_p(N)+v_p(D_p(N)!).
$$
Outside a fixed finite set $S$, retain the primes $p\equiv1\bmod3$. Use the $\Omega_p$, the Euler multiplier $E_{C,n}$ and the actual $A_p$ of the [second difference calculation, (3)](../notes/2026-12-10-the-exact-second-difference-lattice-and-its-factorial-index-for-the-original-ordinary-jets.md). Write $a_p=v_p(A_p)$, with $+\infty$ for a zero.

First,
$$
                    a_p<\infty\iff
          \Sha(E_{225}/\mathbf Q)[p^\infty]\text{ is finite}.      \tag{1}
$$
For clarity, take $m=(p-1)p^j$ in the actual Katz comparison (5) cited above. The valuation of the Katz value is $2v_p(h_m)$; the primitive Euler factors and scaling factors there are units. The ordinary unit Mellin series of $C$ has valuation $v_p(h_m)$ at $(1+p)^m-1$, by the connected trace identity, with its separate Euler multiplier also a unit. Both parameters tend to zero at valuation $j+1$. For any nonzero analytic series the valuation of such values, for all large $j$, is the order times $j+1$ plus a fixed constant, by the unique leading term. The same argument works if a series vanishes identically, since then both have accumulating zeros. Thus the Katz order is twice the unit Mellin order, whose mass is zero and whose linear coefficient times $p-1$ is $A_p$. Now apply the [fixed mixed height comparison (10)](../notes/2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md) as in R1567. This proof of (1) does not infer a derivative from one positive weight.

## The rational lattices

Work in $\mathscr P_N=X^6\mathbf Q[X^6]_{\deg_X\le N}$, meaning the span of the indicated positive monomials of degree at most $N$. At each retained $p$ put
$$
      B_p P(t)=\sum_{6\mid n,\ n>0}
                    c_n\Omega_p^{-n} E_{C,n}^{-1}t^n .
$$
Use the two local conditions
$$
 \begin{aligned}
 I_{p,N}:\ &B_pP(t)-B_pP(1)\text{ integral on }\mathbf Z_p^\times;\\
 J_{p,N}:\ &\Delta_u\Delta_v B_pP(t)\text{ integral there
                         for all }u,v\in\mathbf Z_p^\times .
 \end{aligned}
$$
At all other primes impose integral coefficients in both cases. Intersect with the rational space to obtain $I_N,J_N$. These are lattices: at the retained places the maps are diagonal unit changes and for $p>N+1$ both conditions are exactly integral coefficients (interpolate on distinct nonzero residues). In particular all monomials belong to $I_N$.

Here are details of descent. The formal isomorphism from the multiplicative group exists over the completed maximal unramified integers. Its conjugate by Frobenius differs by an automorphism of the multiplicative formal group, hence the period ratio is in $\mathbf Z_p^\times$. The Euler multiplier is fixed at our split embedding: the CM unit from the fixed sextic marking is in $K$, as are the two generators. Alternatively its invariance follows directly from conjugating the connected trace formula for the rational section: changing the formal parameter by a unit preserves the restriction to the inner ball and commutes with the homothety. Both lattices over the completed unramified integers are therefore stable under Frobenius, as the definitions are invariant under a unit rescaling of $t$.

For completeness, this last stability gives descent without a trace index. Sandwich the two lattices between $p^bR^d$ and $p^{-b}R^d$, $R$ the completed unramified integers and $d=N/6$ for $6\mid N$. Modulo the smaller lattice finite generators have coordinates defined at a finite unramified level. Over that finite ring the module they generate is Frobenius stable, by faithful flatness and the stability after extension. Finite étale Galois descent for modules and passage back to the inverse image give precisely the asserted $\mathbf Z_p$ lattices, with no length change. The integral conditions are checked after extension: for instance a bounded set of linear forms on the monomial coordinates generates a finite submodule of the integral dual, so the conditions persist under flat extension. Finally, the rational intersections have all the prescribed completions, by the Chinese remainder theorem between common integral multiples and fractional multiples of the monomial lattice.

By the local calculation, taking account of this descent,
$$
                  J_N/I_N\simeq\mathbf Z/B_N\mathbf Z,\qquad
                 B_N=\prod_{p\ {\rm retained}}p^{e_p(N)}.           \tag{2}
$$
Indeed each nonzero local quotient becomes cyclic of the given length after extension and hence is cyclic already, by reduction modulo $p$. The two conditions for a polynomial of smaller degree are exactly the restrictions of the larger-degree conditions. Thus $J_{N-6}/I_{N-6}\to J_N/I_N$ is injective.

## Exact leading coefficient and image

For $6\mid N>0$ put
$$
       M_N=\prod_{\substack{p\ {\rm retained}\\p-1\mid N}}p^{1+v_p(N)}.
$$
Then
$$
                    [X^N]I_N=B_N^{-1}\mathbf Z,\qquad
                    [X^N]J_N=(B_N M_N)^{-1}\mathbf Z.              \tag{3}
$$
To prove the first equality work after the unramified extension, so the diagonal units do not affect the leading coefficient ideal. The values of $t^6$ on $\mathbf Z_p^\times$ comprise $s=(p-1)/6$ distinct unit residues, each a whole ball, since $p>3$. Order them cyclically by residues and inside each residue list its Teichmüller representative plus $pj$ for $j=0,1,\ldots$. Denote the resulting sequence by $x_0,x_1,\ldots$. The polynomial $\prod_{j<d}(Y-x_j)$ has minimum valuation $\lfloor d/s\rfloor+v_p(\lfloor d/s\rfloor!)=e_p(N)$ on this domain, attained at $x_d$. Indeed only the points of the same residue contribute, and the product of $k$ consecutive differences on $\mathbf Z_p$ is divisible by $k!$. Successive evaluation gives the integer-valued basis of the normalized products up to degree $d$ by triangular elimination. Subtracting the value at $1$ and discarding constants does not change the leading ideal. For the second equality take the quotient of (2) by the preceding degree: its order $B_N/B_{N-6}=M_N$ equals the index of the two leading ideals by exactness. In particular the entire per-degree excess is supported only on the divisors $p-1$ of the actual degree, even though the original local condition tested every unit translate.

Take any simultaneous generator $P_N\in J_N$ of (2). It can in addition have leading coefficient exactly $1/(B_N M_N)$. Indeed any lift of that coefficient generates the local quotient at a prime dividing $M_N$, since its class generates the nonzero cyclic quotient by the preceding degree. At all other primes dividing $B_N$ the preceding quotient already maps onto the entire local quotient. Adjust by a member of $J_{N-6}$ using CRT at these latter primes. For that lift, or any generator, we have
$$
        \operatorname{den}_{\rm retained}H(P_N)=
          \prod_{p\ {\rm retained}}p^{\max(0,e_p(N)-a_p)}.           \tag{4}
$$
Here the denominator means the positive denominator in lowest terms restricted to these primes, with denominator one for zero.

Indeed for the actual restricted measure $\nu_p$ of $C$ one has $H(P)=\int B_pP\,d\nu_p$. Because its mass vanishes, the pairing is integral on $I_{p,N}$. On $J_{p,N}$ its reduction modulo integral values is the evaluation of the cyclic class at the genuine logarithmic moment. More explicitly after extension to $R$ a generator has transform equal to
$$
     u p^{-e_p(N)}Q_{D_p(N)}(t^{p-1})
       \quad\text{modulo the first lattice},\qquad u\in R^\times,
$$
by (2) of the second difference calculation. Its integral is $u p^{-e_p(N)}A_p$ modulo $R$, proving (4). No assertion on a unit representative when $e_p(N)=0$ is needed.

Consequently the union over $N$ of the retained denominator supports of these **single rational readings** is exactly the set of retained good ordinary study primes of (1). The denominator at any such prime has slope $p/(p-1)^2$ per unit degree. The choice of lifts needs neither the logarithmic moments nor knowledge of which of them vanish. Formula (4) measures an image of (2); the order of (2) is not the order of its image. To obtain the infinite-prime conclusion one must still rule out finite prime support of these images.


## 补证：Compatible generators and the ordinary Hermite character at every place

完整补证原稿见 [来源笔记](../notes/2026-12-10-coherent-rational-generators-with-small-coordinates-and-the-ordinary-hermite-character.md)。以下保留全部证明正文。

# Coherent rational generators with small coordinates and the ordinary Hermite character

**Proved.** Use the [ordinary lattices and linear functional](../notes/2026-12-10-one-rational-ordinary-lattice-with-an-exact-global-logarithmic-denominator.md). One can impose compatibility at **all** multiples of six, coefficient bounds independent of subsequent degrees, and removal of every external denominator, simultaneously. In fact the full quotient has an explicit identification with the split part of $\mathbf Q/\mathbf Z$, not just an abstract isomorphism.

At a retained $p$ write $F=B_pP$, $r=1+p$. Define
$$
           \lambda_p(P)= \frac{F(r)-F(1)}{p-1}\pmod R,
       \qquad R=\widehat{\mathbf Z_p^{\rm nr}} .
$$
Here $p-1$ is the value of $\ell(t^{p-1})$ at $r$ for $\ell(Y)=\log_p Y/\log_p r$. This is independent of the ordinary isomorphism: replacing the formal parameter by a unit rescaling changes the numerator by a second difference, integral on $J_N$. Consequently $\lambda_p(P)$ is fixed by Frobenius modulo $R$. The fixed group in $\operatorname{Frac}(R)/R$ is $\mathbf Q_p/\mathbf Z_p$ (reduce to a finite power of $p$ and use the Witt coordinates, each fixed in $\mathbf F_p$). Its kernel on $J_N$ is exactly the $I_{p,N}$ condition. By the local lengths proved there, taking the sum of the primary parts in $\mathbf Q/\mathbf Z$ yields
$$
   \lambda:J_N/I_N\xrightarrow{\sim}B_N^{-1}\mathbf Z/\mathbf Z .
                                                                    \tag{1}
$$
This respects the natural inclusions with no choice of a local unit.

The scalar $A_p$ is itself in $\mathbf Z_p$: in the integral against the unit-restricted measure of $C$, conjugating the ordinary isomorphism translates the logarithm by a constant and does not change the integral, by mass zero. More directly, the homomorphism on units represented by $F(t)-F(1)$ modulo $R$ is precisely $\lambda_p(P)\ell(t^{p-1})$. Integration gives the **oriented** equality
$$
                          H(P)\equiv \lambda_p(P) A_p\bmod R.       \tag{2}
$$
As the right multiple is rational modulo $R$ on the left for every class $1/p^b$, this also proves the rationality assertion by taking $b\to\infty$.

## Representatives and the complete finite places

Write $w=x^{-1/2}$ on $E_1$. As in the fixed rational chart, $C$ is a fixed rational combination of terms
$$
                \sigma^{6i}(x\sigma^2)^{45-3i},\qquad 0\le i\le15 .
$$
In the reduced additive frame $x\sigma^2=(\sigma')^2-\sigma\sigma''$. By Y. Ônishi, [*Universal elliptic functions* (2010), Theorem 2.10](https://arxiv.org/pdf/1003.2927#page=7), the normalized $\sigma$ for $y^2=x^3+1$ is Hurwitz integral over $\mathbf Z$: the parameter $\mu_1$ is zero. Differentiation and multiplication preserve this ring by the binomial rule. Hence a single positive integer $c$ clearing the rational chart coefficients makes every $c h_n$ an integer. Enlarge $S$ once by its prime factors. Thus $cH(I_N)\subset\mathbf Z$, and $cH(J_N)$ is integral at every place not retained.

Choose the class $1/B_N$ in (1), with $B_0=1$. There is a unique representative $P_N=\sum_{6\mid j,\ 0<j\le N}c_{N,j}X^j$ satisfying
$$
                 -1/(2B_j)\le c_{N,j}<1/(2B_j).                    \tag{3}
$$
Indeed, reduce in descending order using the leading coefficient lattices of $I_j$. The highest nonzero coefficient of a difference proves uniqueness. The leading coefficient need not have numerator one: $B_N M_N c_{N,N}$ is an integer prime to $M_N$ when $M_N>1$, since the specified class generates the quotient by the preceding degree. If $M_N=1$, the entire polynomial agrees with $P_{N-6}$.

Define $b_N$ by $0\le b_N<B_N$ and
$$
             cH(P_N)\equiv b_N/B_N\pmod{\mathbf Z}.
$$
By (1)–(2) one has
$$
 \begin{split}
    b_N&\equiv c A_p\bmod p^{e_p(N)}\qquad(p\ {\rm retained}),\\
    b_N&\equiv b_{N-6}\bmod B_{N-6},\qquad
       M_N P_N-P_{N-6}\in I_N,\\
    \operatorname{den}(cH(P_N))
         &=\prod_{p\ {\rm retained}}p^{(e_p(N)-v_p(A_p))_+}.         \tag{4}
 \end{split}
$$
These are identities at all finite places, with the same $c$ at every degree. In the first line it is the rational fraction $1/B_N$ in the $p$-component that is multiplied by $A_p$, not $1/p^{e_p(N)}$ without the complementary unit.

## The archimedean cost

The Hermite evaluation of this representative is at most exponential:
$$
               \sum_{6\mid j,\ 0<j\le N}|c_{N,j} h_j|\le \exp(O_S(N)).
                                                                    \tag{5}
$$
Indeed in its reduced additive frame the absolute value of the original section times its Gaussian metric is lattice periodic and bounded on a compact fundamental parallelogram. Thus $|C(z)|\le C_1\exp(C_2|z|^2)$ with fixed constants. Cauchy's inequality at radius $\sqrt j$ gives $|h_j|\le\exp(\tfrac12 j\log j+O(j))$. By (6) of the local second difference calculation, $\log B_j=\tfrac12 j\log j+O_S(j)$. Apply (3) term by term. This estimate does not require cancellation between rows or an unknown sign of a central value.

If only a finite list $T$ contributes ordinary finite primary groups among the retained primes, then for every $N$ the nonzero integer
$$
         \prod_{p\in T}p^{e_p(N)}=\exp\left(
           N\sum_{p\in T}\frac{p\log p}{(p-1)^2}+O_T(\log(2N))\right)
$$
clears the denominators for the entire prefix through $N$. Indeed $e_p$ is monotone and Legendre's formula gives the displayed asymptotic. Equivalently every $b_N$ is divisible by the complementary factor of $B_N$. When $b_N\ne0$, this forces both $b_N$ and $B_N-b_N$ to be at least $B_N\exp(-O_T(N))$. An upper bound on the untreated **real** reading as in (5) is not a corresponding bound on its distance to an integer. Neither the compatibility nor (5) alone excludes these divisibilities.


## 补证：One fixed polynomial for both types with an exact factorial comparison

完整补证原稿见 [来源笔记](../notes/2026-12-10-one-rational-polynomial-and-the-two-local-jet-lattices-with-an-exact-factorial-quotient.md)。以下保留全部证明正文。

# One rational polynomial and the two local jet lattices with an exact factorial quotient

**Proved.** The two usual-primary tests can be retained in one rational lattice of coefficient vectors, with input a *single fixed polynomial*, padded by zeros. We compute both the cost of imposing ordinary unit moments and the additional exact index at both types. No evaluation of nonzero reference quotients of growing weight enters the definition of the integral inert lattice.

Use $K=\mathbf Q(\delta)$, $\delta^2=-3$, on $E_1:y^2=x^3+1$ in the Néron coordinate $z$, $w=x^{-1/2}=z+\cdots$, $U=(\sigma/w)^{90}$. In the fixed rational model
$$
         C=s_{225}=U P(w^6),\qquad P(0)=0,\qquad \deg P\le15.
$$
Clear the fixed denominators of $P$ once, writing $P_*=cP$ with $c$ a fixed positive integer. Let $N=6d$, $W_N=\bigoplus_{j=1}^d\mathbf Z X^j$; the coordinate vector $f$ means $U f(w^6)$ through degree $N$ in $w$. For such a jet let $h_n$ mean its $n$th derivative at zero in $z$. For $6\mid n$, the triangular diagonal is $n!$.

Omit a fixed finite set $S$ including $2,3,5$, primes of $c$, and the exceptional primes in the original comparisons. At primes in $S$ both conditions below mean $W_N\otimes\mathbf Z_p$. Else put
$$
    r=p-\chi_K(p),\qquad D_p(n)=\lfloor n/r\rfloor,\qquad
    e_p(n)=D_p(n)+v_p(D_p(n)!).
$$

## Split: the cost of requiring unit moments

At a split prime define $\mathcal M_{p,N}$ by asking that the following values, including the zeroth value, are moments through $N$ of an integral measure on $\mathbf Z_p^\times$ over the completed maximal unramified integers $R$:
$$
   m_0=0,\qquad m_n=\Omega_p^n E_{C,n}h_n(Uf(w^6))
                    \qquad(0<n\le N,\ 6\mid n).                      \tag{1}
$$
Here the same physical scalar $E_{C,n}=1-\kappa b^n$ is used for **every** vector, with $\kappa=\eta_C/a$ a unit, $b=\pi/a$ of valuation one. We are not asserting an eigenproperty for the other vectors. We use this diagonal linear transformation, with the constants of the actual section, only. By the [ordinary connected trace identity](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md), $P_*$ satisfies (1) using the actual unit restriction at every degree.

This condition is a sublattice of the original integral jets. Indeed average a representing measure $\nu$ by the sixth roots of unity. The sum
$$
                         \sum_{j\ge0}\kappa^j[b^j]_*\nu
$$
is a bounded integral measure on $\mathbf Z_p$: $\nu$ has mass zero and the terms are eventually zero on each locally constant test function. The positive moments are exactly $\Omega_p^nh_n$ in (1) with $E_{C,n}$ removed. Its Amice series in the ordinary formal parameter therefore agrees through the specified degree with the reduced section. The ordinary isomorphism is an integral coordinate change with invertible linear coefficient, and $U$ is an integral unit there, by the same ordinary sigma calculation. Thus all the $w$-coefficients of $f$ are integral.

Conversely every integral mass-zero unit measure averaged as above supplies an integral jet by that construction. In the moment coordinates $m_{6j}$ the determinant index of the mass-zero moment lattice has valuation $\sum_{1\le j\le d}e_p(6j)$. In fact this is the dual of integer-valued polynomials on the sixth powers of the units, modulo constants; the ordered products in the [rational lattice proof (3)](../notes/2026-12-10-one-rational-ordinary-lattice-with-an-exact-global-logarithmic-denominator.md) give these leading indices. To see actual representability, the evaluations at the first $d+1$ nodes pair with the normalized products by a triangular matrix with units on the diagonal. Thus finite linear combinations of these evaluations suffice, and killing the constant gives mass zero. The determinant of (1) on the original coefficient lattice has valuation $\sum_{j=1}^d v_p((6j)!)$. Descent to $\mathbf Z_p$ uses the same unit-rescaling invariance and unramified descent as in that proof. Consequently
$$
 v_p[W_{N,p}:\mathcal M_{p,N}]
             =\sum_{j=1}^d\big(e_p(6j)-v_p((6j)!)\big),\qquad
             W_{N,p}=W_N\otimes\mathbf Z_p.                          \tag{2}
$$
The projections onto preceding degrees are onto: extend using the same measure, then descend surjectivity by faithful flatness.

The second condition $\mathcal B_{p,N}$ on this lattice is that
$$
        \lambda_{p,N}(f)=
          \int\frac{\log_p(t^{p-1})}{\log_p(1+p)}\,d\nu(t)
                              \equiv0\pmod{p^{e_p(N)}}.               \tag{3}
$$
It is intrinsic: the [optimal multiplicative polynomial (2)](../notes/2026-12-10-the-exact-second-difference-lattice-and-its-factorial-index-for-the-original-ordinary-jets.md) computes it at that precision. Its residue descends to $\mathbf Z_p$ because changing the formal isomorphism scales the measure argument by a unit and its mass is zero. The condition gives one cyclic quotient of order $p^{e_p(N)}$: before descent the measure $\delta_{1+p}-\delta_1$ gives a unit for the integral, and the map descends by the same invariance. On $P_*$ the value is $c A_p$ at every precision.

## Inert: the cyclic companion matrix

At an inert prime take $\mathcal M_{p,N}=W_{N,p}$. Extend to $\mathcal O=\mathbf Z_p[\delta]$ and first include constant coefficients. The norm-one operators $\rho(v)$ preserve the integral $w$-jet filtration and have diagonal $v^n$ in degree $n$. Put
$$
      g=(1+p\delta)/(1-p\delta),\qquad T=\rho(g)-1,\qquad
      e=\frac1r\sum_{\epsilon\in\mu_r}\rho(\epsilon).
$$
Use the [cyclic tame-invariant module and actual ratio](../notes/2026-12-10-global-theta-sections-for-every-torsion-translated-weight-of-the-physical-ratio.md), with generator $eV$ of constant value one. In (4)–(5) use $V^{\circ}=U$ instead: it is a rational formal frame vector of constant value one. Indeed $eV^{\circ}=h(T)eV$ with $h(0)=1$, so this is still a generator. This argument can first be made over the integral coefficient extension of the marked reference and then descended by faithful flatness, since the new vector and all operators are defined over $\mathcal O$. The invariant full formal module surjects onto the invariant truncated jets, by lifting and applying $e$.

Put $D=D_p(N)$. The invariant jets have rank $D+1$, since in characteristic zero their holomorphic indices are precisely $0,r,\ldots,Dr$. On them the operator $T$ has characteristic polynomial
$$
                 Q(T)=T\prod_{j=1}^{D}(T-(g^{rj}-1)).
$$
Cayley–Hamilton and cyclicity give an **integral** isomorphism
$$
               \mathcal O[T]/Q(T)\xrightarrow{\sim}
                 e(\text{jets through }N),\qquad b\longmapsto b(T)eV^{\circ}.
                                                                    \tag{4}
$$
Indeed $Q$ is distinguished, so passing from integral power series to polynomials in this quotient is allowed. The map is onto between free modules of the same rank. Constant value zero corresponds exactly to $b(0)=0$. If $e(Uf)=b(T)eV^{\circ}$, put
$$
             \lambda_{p,N}(f)=\delta^{-1} b'(0)
                                    \pmod{p^{e_p(N)}}.              \tag{5}
$$
This is well-defined since $v_p(Q'(0))=D+v_p(D!)$, by $v_p(g-1)=1$ and $p\nmid r$. Conjugation acts on the variable by $T\mapsto(1+T)^{-1}-1$ and preserves $eV^{\circ}$; the factor $\delta^{-1}$ makes (5) rational over $\mathbf Z_p$. The map on mass-zero vectors is onto, since $T$ gives derivative one over $\mathcal O$ when $D>0$, and a rational value can be lifted then averaged with its conjugate. For $D=0$ the target is zero.

Let $\mathcal B_{p,N}$ be its kernel. On $P_*$ the value is exactly $c\delta^{-1}F'_p(0)$ reduced to this precision: the coordinate is $cF_p(T)/h(T)$, and $F_p(0)=0$. The coordinate is tested modulo $T^2$ in the companion quotient, not by deleting the eigenvalue at zero from its characteristic polynomial.

## The same fixed vector

Let $\mathcal M_N,\mathcal B_N$ denote the rational intersections of these two collections of lattices. For large split primes $p>N+1$ the moment condition costs zero, by (2). Thus they are full sublattices of $W_N$, assembled by ordinary CRT. Put
$$
 J(n)=\prod_{p\ {\rm split},\,p\notin S}p^{e_p(n)-v_p(n!)},
 \qquad B(N)=\prod_{p\notin S}p^{e_p(N)} .
$$
Then
$$
 \begin{aligned}
 [W_N:\mathcal M_N]&=\prod_{j=1}^d J(6j),\\
 \mathcal M_N/\mathcal B_N&\simeq\mathbf Z/B(N)\mathbf Z,\\
 \operatorname{ord}_{\mathcal M_N/\mathcal B_N}(P_*\bmod X^{d+1})
       &=\prod_{p\notin S} p^{\max(0,e_p(N)-v_p(a_p^*))},
 \qquad
 a_p^*=
 \begin{cases}
     A_p & p\text{ split},\\
     \delta^{-1}F_p'(0)&p\text{ inert}.
 \end{cases}                                                       \tag{6}
 \end{aligned}
$$
Indeed the CRT coordinate is simply (3) or (5) at each prime, with its own reduction map. Both commute with passage to smaller jets.

In fact both lattice projections onto the preceding degree are onto. For the kernels one must check a lift without losing the new digits. At an inert prime where $D$ increases, the preceding polynomial $Q_{\rm old}(T)$ from (4) is zero through the preceding jet, and its derivative generates $p^{e_p(N-6)}\mathcal O$. This pays every new digit. At a split prime the ideal of logarithmic integrals of measures annihilating all preceding moments including degree zero is exactly $p^{e_p(N-6)}R$. Containment is (3). For the reverse, choose the same integral evaluation basis as for (2); interpolate the logarithm on the nodes, using its value as a function of $t^6$ on the sixth powers. Subtract from each point mass the unique integral combination of the nodal masses with the same preceding moments. If all these differences integrate the logarithm to at least one extra digit, the interpolating polynomial approximates it to that precision everywhere. This contradicts the upper bound in the [optimal second difference calculation](../notes/2026-12-10-the-exact-second-difference-lattice-and-its-factorial-index-for-the-original-ordinary-jets.md). Thus arbitrary new digits can also be supplied at split primes. Surjectivity descends as before, and when $D$ is unchanged no correction is needed. Taking successive indices now gives
$$
 [X^d]\mathcal M_N=J(N)\mathbf Z,\qquad
 [X^d]\mathcal B_N=J(N)\frac{B(N)}{B(N-6)}\mathbf Z.                \tag{7}
$$

For clarity the sizes admit a factorial comparison with error below linear order. With $\chi=\chi_K$,
$$
 \begin{aligned}
 \log J(N)&= N\sum_{p\ {\rm split},\,p\notin S}
                     \frac{\log p}{(p-1)^2}+O_S(\sqrt N\log(2N)),\\
 \log B(N)&=\log(N!)+
     N\left(\sum_{p\notin S}\frac{\chi(p)\log p}{(p-\chi(p))(p-1)}
                  -\sum_{p\in S}\frac{\log p}{p-1}\right)
                    +O_S(\sqrt N\log(2N)).
 \end{aligned}                                                      \tag{8}
$$
For $p\le\sqrt N+2$ compare floors with real numbers in Legendre's sums, losing $O(\log(2N))$ after weighting at each prime. For larger primes both sums have only their first floor. A nonzero difference requires an integer $j\le\sqrt N+1$ such that $p$ is within one of $N/j$, giving the stated error by counting integers. The real sums over the same tail are bounded by $O(N\sum_{m>\sqrt N}\log(m)/m^2)$. This proves (8).

The ordinary comparison (1) in the rational lattice proof and the inert comparison of R1561 identify the nonzero $a_p^*$ with finiteness of the entire usual primary group. Thus the order of the **same fixed polynomial** in (6) must have infinitely many prime divisors in the union over $N$ to prove the desired assertion by this criterion. The ambient quotient in (6) and its size in (8) are not the order of that polynomial.


## 补证：Uniqueness of the actual polynomial among all first-lattice solutions

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-only-polynomial-in-the-common-ordinary-moment-lattice-is-the-original-section.md)。以下保留全部证明正文。

# The only polynomial line in the common ordinary moment lattice is the original section

**Proved.** Use the [two local jet lattices](../notes/2026-12-10-one-rational-polynomial-and-the-two-local-jet-lattices-with-an-exact-factorial-quotient.md) for the fixed physical $C=s_{225}=U P(w^6)$, $U=(\sigma/w)^{90}$, $w=x^{-1/2}$. Among rational polynomials $f(X)$ with $f(0)=0$ the conditions $\mathcal M_{p,N}$ for **every** $N$, at a suitable **finite** set of split primes, already force $f\in\mathbf Q P$. The finite set can be chosen outside any prescribed finite exceptional set. We use the unsaturated condition for containment, and take rational spans in the uniqueness statement. Each selected prime still tests the whole power series.

## Recovering the global eigencondition from integral moments

Let $p=a\pi$, $\pi=\bar a$ connected in the chosen ordinary embedding. Suppose $f$ satisfies the first lattice condition at this $p$ in every degree. Set $S=U f(w^6)$. The ordinary disk series gives a bounded measure $\mu$ on $\mathbf Z_p$ as in the [connected trace calculation](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md). Here global holomorphy is not required: $U$ is an integral unit on the disk and $f$ is integral at $p$. Its mass is zero, and by sixth-root symmetry it is invariant under the sixth roots of unity. Take $b=\pi/a$ and $\kappa=\eta_C/a$ with the original eigenvalue $\eta_C$. Put
$$
                  \nu=\mu-\kappa[b]_*\mu.
$$

Then $\nu$ is supported on the units. Indeed any polynomial integral against it agrees with that against a unit measure of norm at most one: go to a large enough $N$, extend to all degrees by sixth-root averaging, and use the defining moment condition. Consequently its absolute value is bounded by the supremum of that polynomial on the units. Approximate the characteristic function of any residue ball in $p\mathbf Z_p$ uniformly on $\mathbf Z_p$ by polynomials (Mahler expansion). This gives zero on each such ball. There is no compactness assumption on the coefficient ring. Since $v_p(b)=1$, we have proved
$$
              \mu|_{p\mathbf Z_p}=\kappa[b]_*\mu .
$$
Fourier inversion on the connected $p$-torsion and the rigidified trace formula, applied now **in reverse**, show on the ordinary disk that
$$
 W_{90}(a)S=\eta_C S,\qquad
     W_{90}(a)=\pi^{-1}\operatorname{Tr}_{[\pi]}[a]^*.               \tag{1}
$$
Concretely $\Phi(y)=S_{\rm hol}(\Omega_p\log(1+y))$ satisfies
$p^{-1}\sum_{D\in E_1[\pi]}\Phi(y+D)=\kappa\Phi([b]y)$ in the formal group notation of that calculation. Put $y=[a]x$ to obtain (1). Both sides are meromorphic sections on $E_1$, since
$$
               S=\sigma^{90}x^{45}f(x^{-3}).
$$
Equality of germs gives global equality.

If $\deg f>15$, the two points $R_\pm=(0,\pm1)$ have genuine poles and are the only poles. Both are of order three, by their horizontal flex tangents. Pick $Y$ above $R_+$ under $[a]$ but not in $E_1[3]$; $p>3$ and multiplication by $a$ permutes $E_1[3]$, leaving $p-1$ such choices. No other point of $Y+E_1[\pi]$ maps under $[a]$ to either pole: the image of the difference would belong both to $E_1[\pi]$ and to $E_1[3]$, and $a$ acts invertibly on $E_1[\pi]$. Moreover $[\pi]Y$ cannot be in $E_1[3]$, since then $[3]Y$ would lie in both coprime kernels. The trace is étale in characteristic zero and its rigidified line isomorphisms have no zeros. It thus has an uncancelled pole at $[\pi]Y$, impossible in (1). This proves $\deg f\le15$ from a single prime.

## Multiplicity one using all three old factors

Put $\mathcal V=H^0(E_1,\mathcal O(90[O]))$ over $\mathbf C$, of dimension $90$. For $R\in E_1[90]$ choose any lift $G_R$ to the theta group. The $90^2$ lines spanned by $G_R$ give a direct sum decomposition of $\operatorname{End}\mathcal V$. Indeed conjugation by $G_T$ acts by the Weil character of $R$ at $T$, and the pairing is perfect. The same argument makes the commutant of all the $G_T$ scalar and their action irreducible (one may choose lifts in a finite central extension).

For each prime as in (1), $W=W_{90}(a)$ satisfies
$$
                 W G_R=c(a,R)G_{(\pi/a)R} W,\qquad c(a,R)\ne0.       \tag{2}
$$
To see this, lift the input translation through $[a]$ by the unique $90$-torsion lift and project by $[\pi]$ on the output. The two line identifications over the common pullback differ by a scalar since they lift the same translation. This is also the [oriented trace argument (3)](../notes/2026-12-10-global-theta-sections-for-every-torsion-translated-weight-of-the-physical-ratio.md), with no need to normalize lifts at even order. Since $W$ is nonzero on $C$, irreducibility gives invertibility. In particular its conjugation action permutes exactly the endomorphism lines in (2).

Use distinct rational primes in selecting the operators. They commute, including with the automorphisms $\mu_6$. Indeed composing the two trace correspondences for $a_1,a_2$ gives the single correspondence for $a_1a_2$, with normalizing scalar $1/(\pi_1\pi_2)$. More explicitly in the fiber product $[a_1]Y_1=[\pi_2]Y_2$ the map $Z\mapsto([\pi_2]Z,[a_1]Z)$ is an isomorphism by Bézout for the two coprime elements. The composed identifications on the pullback line equal the rigidified identification for the product by uniqueness. Interchanging the indices gives the same formula. Unit automorphisms commute by the same uniqueness. Each operator is diagonalizable: some positive power fixes all the endomorphism lines, and its resulting scalar actions on them are a character of the finite translation group by multiplication of the lifts. A further power thus acts trivially by conjugation and is scalar on $\mathcal V$.

At modulus $90=2\cdot9\cdot5$ the classes $\pi/a$ from a finite set of such primes generate the image of $u\mapsto\bar u/u$ on $(\mathcal O_K/90)^\times$. For each needed $u$ choose a degree-one prime generator $a$ in its residue class by the prime ideal theorem in ray classes. There are infinitely many choices, so distinct rational primes suffice; if the ordinary embedding is reversed the multiplier is inverted, leaving generation unaffected. Associate changes multiply it by a sixth root of unity, which is included separately. All the corresponding operators on $C$ are the physical eigenoperators with the stated old scalars, as in the [oriented unary transform](../notes/2026-12-10-the-oriented-split-spherical-trace-and-the-exact-unary-transform-of-every-old-cm-coordinate.md).

Here is the full orbit count on the torsion, identified with $\mathcal O_K/90$. At $2,5$ the images are the norm-one subgroups of orders $3,6$, giving $2,5$ orbits respectively, including zero. These images occur independently by CRT. Adjoining $-1$ from the unit action thus also allows $-1$ confined to the $9$-factor. There write $\mathfrak r=(\delta)$; the modulus is $\mathfrak r^4$. On $(\mathcal O_K/\mathfrak r^j)^\times$ for $1\le j\le4$, the kernel of $u\mapsto\bar u/u$ consists of the rational units modulo $3^{\lceil j/2\rceil}$. Indeed the conjugation-invariant summand is the image of the rationals since two is invertible, by averaging. The image of the full unit group under the ratio map therefore has respective orders $1,3,3,9$ after dividing the unit group orders $2,6,18,54$ by those kernel sizes. The ratio is always $1$ modulo $\mathfrak r$, so $-1$ doubles each order. The nonzero strata of additive valuation $4-j$ are torsors for the unit group at level $j$, giving $1,1,3,3$ orbits. Including zero gives nine. Altogether there are at most $2\cdot9\cdot5=90$ orbits.

A simultaneous invariant in $\operatorname{End}\mathcal V$ is determined by at most one scalar per orbit, by (2). The joint commutant has dimension at most $90$. On the other hand simultaneous diagonalization gives its dimension as $\sum m_i^2$ for the joint multiplicities, with $\sum m_i=90$. Hence every multiplicity is one. The section $S$ has the same unit action as $C$, since the variable $w^6$ is invariant and the reduced frame has the same unit action. By (1) it lies on the same joint eigenline. Its rational polynomial is therefore proportional to $P$ over $\mathbf Q$.

Conversely $P$ itself satisfies the moment conditions away from the fixed exceptions. With integral coefficients at all other places imposed as in the two-lattice construction, the intersection on integer polynomials is generated by the primitive integral multiple of $P$ (enlarge the finite exceptional set once for its normalization). This identifies the entire polynomial input space of the first lattice. It does not decide whether the same vector belongs to the second lattice at all but finitely many primes.


## 补证：Every algebraic germ of the first lattice and the two original derivatives

完整补证原稿见 [来源笔记](../notes/2026-12-10-classification-of-all-algebraic-germs-in-the-first-jet-lattice-and-their-actual-two-type-derivatives.md)。以下保留全部证明正文。

# All algebraic germs in the first jet lattice and their actual two-type derivatives

**Theorem (proved).** Put $K=\mathbf Q(\sqrt{-3})$. Retain the [common jet lattices](../notes/2026-12-10-one-rational-polynomial-and-the-two-local-jet-lattices-with-an-exact-factorial-quotient.md) and the [polynomial eigenline calculation](../notes/2026-12-10-the-only-polynomial-in-the-common-ordinary-moment-lattice-is-the-original-section.md). Write $U=(\sigma/w)^{90}$ and $C=s_{225}$. Suppose $f\in X\overline{\mathbf Q}[[X]]$ is algebraic over $\overline{\mathbf Q}(X)$, and the formal section $S=U f(w^6)$ satisfies the first ordinary moment condition at every degree for all but finitely many split primes. The condition may be taken over the integral coefficient extension at a chosen place, with the original scalar of $C$. Then
$$
                 S_{\rm hol}(z)=\sum_{u\in A} c_u C_{\rm hol}(uz),
               \quad A\subset K^1/\mu_6\text{ finite},              \tag{1}
$$
where $K^1=\{u\in K^\times:u\bar u=1\}$ and the $c_u$ are algebraic. This expression is unique after combining equal classes. Conversely all such sums give algebraic germs in the displayed frame and pass the first condition away from finitely many primes. At **both** retained types the second reading on $S$ at every degree is the original reading multiplied by $\sum c_u$, outside finitely many primes. Thus the kernel contributed simply by algebraic norm-one differences is fully explicit.

## Elimination of every branch point and every pole

Let $\mathcal L=\mathcal O(90[O])$. Relative to a rational meromorphic frame the section $S$ is algebraic on $E_1$, because in the sigma frame the factor is $x^{45} f(x^{-3})$. Take the connected smooth normalization $Y\to E_1$ in the field generated by this section and fix the branch giving the indicated germ. Its degree is $d$. Write $B$ for the union of its branch locus and the images of all poles of the section, measured in regular local frames.

As in the polynomial calculation, put $p=a\pi$ with $\pi=\bar a$ connected. The same measure argument holds for this formal series. It gives on the ordinary disk the identity of algebraic germs
$$
                  \sum_{D\in E_1[\pi]} S([a](Z+D))
                         =\pi\eta_C S([\pi]Z).                     \tag{2}
$$
This uses the rigidified pullback identifications (with translations through $[\pi]$ on the left). The branches on the disk exist because of integral convergence; they are algebraic over the function field after translation and pullback. Changing to any regular local frames introduces only invertible line identifications, not new singularities.

Suppose $B\ne\varnothing$. Choose a split prime as above, $p>d$, avoiding the orders of all nonzero torsion differences between points of $B$. The sets
$$
                     [a]^{-1} B-D,\quad D\in E_1[\pi]
$$
are pairwise disjoint: a collision would give a difference of two points of $B$ equal to a nonzero point of $E_1[\pi]$, since $a$ is invertible on this group. Their union has $p^2 |B|$ points while $[\pi]^{-1}B$ has $p|B|$ points. Choose a point in the first union outside the latter set.

At this point all terms except one are regular and unramified on every branch. The exceptional translate still generates a connected extension of degree $d$: base change by $[a]$ has prime degree $p>d$ and is Galois, hence is linearly disjoint from the degree-$d$ field. Translation does not affect the assertion. Its generating section has either a pole on some branch or a genuinely ramified branch at the selected point. In the latter case if the generator were unramified on all branches, its field would be unramified there, since the residue field is algebraically closed. In either case (2) is impossible: the chosen germ identity is an identity in the compositum, and every embedding of the exceptional field into the algebraic closure of the local Laurent series field extends to this compositum. The other terms lie in the local power series ring under every such embedding. This contradiction proves $B=\varnothing$.

A connected unramified cover of an elliptic curve is an isogeny after taking the chosen point above the origin as origin (Riemann–Hurwitz and the group law). The dual isogeny therefore makes $[d]^*S$ an ordinary global holomorphic section. More generally take any $M$ clearing the cover in this way. The section $S_M=[M]^*S$ of $[M]^*\mathcal L$ has the same split eigenvalues as $C$ at all the indicated primes away from $M$. Indeed $[M]$ permutes $E_1[\pi]$, so (2) for $[M]Z$ is exactly the trace equation on the raised line. It suffices to use the local branch through zero for this identity: the algebraic pullback and the disk expansion agree near zero, hence on the whole formal disk by the power series identity. The section is invariant under the same unit automorphisms as $[M]^*C$.

## The exact joint multiplicity on a raised line

Write $H=90M^2$, and let $\mathcal V=H^0(E_1,\mathcal O(H[O]))$ with the rigidified identification of the raised line. The trace and unit operators commute and are simultaneously diagonalizable by exactly the fiber product and endomorphism-line argument of the polynomial eigenline calculation. We use distinct rational primes in a finite generating set; each trace is nonzero on $[M]^* C$. By CRT and ray primes their action on the theta translation lines contains the product of the following groups:
the groups of ratios $\bar a/a$ at every prime factor of $H$, together with $-1$ at the ramified factor alone. Indeed $-1$ is already a ratio at every other factor, including $2$ (use $\delta$ there). Global units supply the remaining sign. Having all large split primes supplies these actions even after excluding any fixed finite set.

Write $H=H_0 H_s$ with $H_s$ the part supported on split primes and $H_0$ the complementary part. The two primary translation groups are orthogonal under the perfect pairing and yield a tensor decomposition
$$
                      \mathcal V=\mathcal V_s\otimes\mathcal V_0,
                     \qquad\dim\mathcal V_i=H_i .
$$
Here are details of the split factor and its normalization. The translation subgroup $E_1[H_s]$ is a sum of two dual cyclic isotropic axes by the split CM coordinates. They are isotropic since each is cyclic; perfect duality follows from the full pairing. At odd order the inversion-symmetric lifts of odd order are canonical; on each isotropic axis they multiply as the group law, since the lifts commute and uniqueness applies to the product. The simultaneous eigenspaces of the second axis are permuted simply transitively by the first. Choose the trivial eigenspace as $\mathcal V_0$ and identify its translates using the first axis. This gives $\mathcal V_s$ as the functions on $\mathbf Z/H_s$ with translation and character multiplication. The $H_0$ translations commute with these and act in the second factor.

Every trace or unit operator acts as a permutation by a unit of $\mathbf Z/H_s$ on the first factor times an operator on $\mathcal V_0$: there are no scalar ambiguities on the two odd split axes by the symmetric lifts, as in the [raised line calculation (3)](../notes/2026-12-10-global-theta-sections-for-every-torsion-translated-weight-of-the-physical-ratio.md). Equivalently the intertwiners act exactly on odd lifts: the scalar has odd order by raising to the translation order, and equals its inverse by commuting with inversion. The subgroup acting trivially on the split axes still has the full indicated action on the $H_0$ translation lines.

This last subgroup has simple joint spectrum on $\mathcal V_0$. Indeed at an inert prime power $\ell^b$ the ratios give a group of order $(\ell+1)\ell^{j-1}$ at level $j$, $1\le j\le b$: conjugation invariants in the unramified quotient are exactly the rational units. This is true also at $2$, using the basis $1,\zeta_3$. The unit group has order $(\ell^2-1)\ell^{2j-2}$, so the number of orbits on torsion including zero is
$$
                   1+\sum_{j=1}^b (\ell-1)\ell^{j-1}=\ell^b .
$$
At $3^b$ the ramified levels $1\le j\le 2b$ have unit orders $2\cdot3^{j-1}$. The ratio image including $-1$ has order $2\cdot3^{\lfloor j/2\rfloor}$ by the rational invariant computation of the polynomial case. Thus there are $1+2\sum_{j=1}^b3^{j-1}=3^b$ orbits.

The joint commutant in $\operatorname{End}(\mathcal V_0)$ thus has dimension at most $H_0$, forcing simple spectrum. On the joint eigenspace of interest for this subgroup the remaining operators therefore act on $\mathcal V_s$ by unit permutations times scalars. Every unit occurs, since the split ratios surject. For any prescribed character there is at most one dimension per orbit in the permutation representation. The orbits are given by the gcd with $H_s$, so the full simultaneous eigenspace of the original scalars has dimension at most
$$
                  \prod_{\ell\mid H_s}(1+2v_\ell(M)).                \tag{3}
$$
There are exactly this many CM elements $b$ with $b\bar b=M^2$ up to units: the nonsplit factors are forced, the split factors give all distributions between the two prime ideals, and the class number is one. Each $[b]^* C$ is a genuine section on the same line. It has the required eigenvalues because $b$ permutes the connected kernel at all testing primes prime to $M$, and the pullback identifications are rigidified. Unit symmetry is unchanged.

These sections are independent. Take a positive index $n_0$ with $h_{n_0}(C)\ne0$ and any sufficiently large split auxiliary prime $l$. The actual connected Euler multiplier at $n_0$ is a unit, and the unit moment of $C$ at $n_0$ is nonzero. By continuity it stays nonzero at all $n=n_0+(l-1)l^j k$ for all integers $k\ge0$ and sufficiently large fixed $j$. This implies $h_n(C)\ne0$ there. In the reduced additive frame the raised sections have coefficients $b^n h_n(C)/n!$. A relation would thus contradict Vandermonde invertibility on this progression, since the quotients of distinct $b$ are not roots of unity in $K$. This proves equality in (3) and exhausts the joint eigenspace. Applying the basis result to $[M]^*S$ and dividing the additive variable by $M$ gives (1) with $u=b/M$. The Vandermonde argument also shows the coefficients are algebraic and proves uniqueness independently of the chosen level.

## Both readings on the entire algebraic space

Conversely, a norm-one $u$ can be cleared by an integer $M$ as above. The section $[Mu]^*C$ on the raised line gives an algebraic local section on the base by inverting $[M]$ through zero; dividing by the algebraic frame $U$ gives a power series in $w^6$ by unit invariance. It is algebraic over $\overline{\mathbf Q}(w^6)$ by the algebraicity of $w$ and the finite map to the $x$-line. Here $U$ is read in the line frame, namely the meromorphic section given by $x^{45}$ in the sigma trivialization.

At a good split prime away from the denominators, $u$ is a $p$-adic unit, so (1) of the common lattice calculation for this summand is obtained by pushing the original unit measure along multiplication by $u$. Its logarithmic integral is unchanged, since the extra constant integrates to zero. At an inert prime $u$ belongs to the local norm-one group. Write $u=\epsilon g^z$ with $\epsilon$ tame and $z\in\mathbf Z_p$. The averaged coordinate in the companion module is multiplied by $(1+T)^z$. Its constant term was zero, so the derivative is unchanged. The integral assertion here uses the norm-one action, not a formal inversion of a nonunit power series. Adding proves the stated scalar law at every finite precision.

In particular all combinations with coefficient sum zero are finite sums of true algebraic differences, and those with nonzero sum have precisely the same nonvanishing problem outside a finite set. This classification of possible algebraic inputs does not assert that the original nonvanishing occurs infinitely often.


## 补证：All differentially finite ordinary trace solutions

完整补证原稿见 [来源笔记](../notes/2026-12-10-all-differentially-finite-ordinary-trace-germs-for-the-original-degree-ninety-section.md)。以下保留全部证明正文。

# All differentially finite ordinary trace germs for the original degree-ninety section

Let $E=E_1:y^2=x^3+1$, $K=\mathbf Q(\sqrt{-3})$, $w=x^{-1/2}=z+\cdots$, and use the Néron additive parameter $z$, the reduced sigma function and the fixed target $C=s_{225}$. Its line is $\mathcal L=\mathcal O(90[O])$, its rotation character is trivial, and $C_{\rm hol}(z)=35z^6+\cdots$. Write $\Theta=z\,d/dz$ and $K^1=\{u\in K^\times:u\bar u=1\}$. Say that a formal section is differentially finite if its coefficient relative to an algebraic meromorphic frame satisfies a nonzero homogeneous linear differential equation over $\overline{\mathbf Q}(E)$. In particular this holds for $S=(\sigma/w)^{90}f(w^6)$ when $f\in X\overline{\mathbf Q}[[X]]$ is D-finite over $\overline{\mathbf Q}(X)$. The power series at the marked origin then has coefficients in a number field, by the polynomial recursion and finitely many initial data.

The following concerns the **same** trace scalar $\eta_C$ as the first ordinary moment lattice. Suppose that the germ $S$ in this frame is differentially finite, has the indicated rotation character, and at all but finitely many ordinary split primes has a single-valued meromorphic realization on the open ordinary formal disk satisfying the original connected trace equation. Then
$$
                 S_{\rm hol}(z)=
             \sum_{j=0}^{d}\ \sum_{u\in A_j} c_{u,j}\,
                              \Theta^j C_{\rm hol}(uz),
       \qquad A_j\subset K^1/\mu_6\ \text{finite},\quad
                                     c_{u,j}\in\overline{\mathbf Q}. \tag{1}
$$
Conversely these expressions give differentially finite trace germs at all the indicated split primes away from finitely many denominators. Their largest active index $d$ is their exact power of logarithmic Gauss growth at every such ordinary prime. In particular the all-degree **bounded first moment lattice** among differentially finite inputs consists exactly of the $j=0$ part. It is the algebraic space already classified in [the original algebraic-germ theorem](../notes/2026-12-10-classification-of-all-algebraic-germs-in-the-first-jet-lattice-and-their-actual-two-type-derivatives.md). For that lattice the actual second reading at both types is multiplied by $\sum_u c_{u,0}$. For general (1) the exact characteristic-zero jets are
$$
             h_n(S)=h_n(C)\sum_{j,u}c_{u,j}\,n^j u^n .              \tag{2}
$$
Thus allowing a logarithmically growing D-finite input identifies specific new functions on the original section. It does not turn their higher moments into additional bounded first derivatives.

## The trace in a common differential field

At a retained ordinary prime let $p=a\pi$, $\pi=\bar a$ connected. With the original ordinary coordinate $T$ let $z(T)=\Omega_p\log(1+T)$, $\Omega_p$ a unit. We use the connected trace of [the original ordinary Euler separation](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md) and its reverse implication from all degrees in [the first lattice](../notes/2026-12-10-the-only-polynomial-in-the-common-ordinary-moment-lattice-is-the-original-section.md). In algebraic line frames its equality on the disk is
$$
       \sum_{D\in E[\pi]} S([a](Z+D))=\pi\eta_C(a)\,S([\pi]Z).       \tag{3}
$$
Here the summands are transported to the same line by the rigidified identities in that trace. In rational meromorphic frames the transports are nonzero algebraic rational multipliers, defined over the algebraic closure with the old and torsion markings. In the ordinary analytic scalar frame the equation is literal substitution at $[a](T\oplus D)$ and $[\pi]T$. This distinction permits the use of rational differential modules in (3) and the direct differentiation of the scalar equation later. At a fixed $p$ everything in the identity is contained in the common field of meromorphic functions on the ordinary disk. An identity of germs of these functions extends on that disk. The bounded first-lattice condition at all degrees gives the required bounded realization and (3), by the unit moments and restriction to the inner ball in the reverse implication just cited.

Use $k=\overline{\mathbf Q}(E)$ with the invariant derivation. Let $\mathcal M$ be the $k$-linear span of a meromorphic-frame coefficient of $S$ and all of its derivatives, inside the field of formal Laurent series at the origin. It is a finite-dimensional differential module. Changing the initial frame by a nonzero rational function gives the same generated differential span. Let $B$ be its intrinsic singular set: a point is omitted from $B$ when the meromorphic connection there admits a nonsingular lattice. Apparent poles in a cyclic equation therefore do not count.

We specify why the modules generated by the actual individual terms of (3), after extending the constants, remain the full pullbacks of $\mathcal M$. One may put the single scalar solution into a Picard–Vessiot field for its annihilating operator, extending a fundamental system there with no new constants. Indeed in a no-new-constants Picard–Vessiot extension of the Laurent germ field for that equation the given scalar solution is a constant linear combination of the fundamental solutions; these solutions generate a Picard–Vessiot field already over $k$. The algebraic closure of $k$ inside this latter field has finite degree, since it is the fixed field of the identity component of the differential Galois group. The same degree bound holds after extending the algebraically closed constant field, by scalar extension of the Picard–Vessiot ring. These are the Picard–Vessiot correspondence and base change with algebraically closed constants; see [van der Put and Singer, Chapter 1, §3](https://doi.org/10.1007/978-3-642-55750-7). Equivalently the geometric component group is the same after this extension. The initial independence of the chosen derivatives over $k$ survives constant extension also directly: a putative dependence has rational coefficients of some finite degree, so clearing them gives linear conditions over $\overline{\mathbf Q}$ from all the coefficients of the formal series.

Use $p$ greater than the finite algebraic degree bound. Each isogeny $[a]$ or $[\pi]$ on the curve gives a cyclic Galois extension of function fields of degree $p$ over the algebraically closed constants. It is linearly disjoint from the Picard–Vessiot field. Consequently a basis of the indicated differential span stays independent after this isogeny base change. Pullback rescales the invariant derivation by a nonzero constant. Translation of the pullback on the ordinary disk is a differential isomorphism onto its translate. Hence the differential span of each actual term of (3) is the claimed pullback, including at the translated origin; the same is true of the right hand side. This argument does not assume semisimplicity of the module or convergence of its initial formal expansion over the complex numbers.

If $B\ne\varnothing$, select such a good split prime also avoiding the orders of nonzero torsion differences between members of $B$. The $p$ sets $[a]^{-1}B-D$, $D\in E[\pi]$, are pairwise disjoint, since $[a]$ permutes $E[\pi]$. Each has $p|B|$ points. Their union has $p^2|B|$ points against $p|B|$ on $[\pi]^{-1}B$. At a point in this union outside the last set, exactly one left term has a singular generated module. By (3) this entire differential module is contained in the sum of the modules generated by the remaining terms and the right side. That sum is a quotient of their direct sum. Its submodules have no intrinsic singularity at this point: in characteristic zero a nonsingular formal connection is trivial over the formal power series disk, and subquotients of its generic differential module are locally trivial as well. For the latter statement a differential subspace of a constant module has constant Plücker coordinates up to a common factor, as follows by differentiating a basis wedge. A meromorphic connection formally trivial over the Laurent field is regular singular with trivial local monodromy and has a nonsingular lattice. These local properties are geometric and are unchanged by the algebraically closed extension of constants. This contradicts the selected singularity and proves $B=\varnothing$.

## The only possible primitives on a fixed isogeny

Over the complex numbers the module now gives a nonsingular flat connection on the complete elliptic curve. A formal solution in a meromorphic frame at the origin is consequently convergent meromorphic there. Its local system is a finite-dimensional representation of the abelian group $\Lambda=\pi_1(E)$. Write $\rho_1,\ldots,\rho_s$ for its distinct diagonal characters; they need not initially have finite order. The module on the right side of (3) is a subquotient of the direct sum of the $p$ left modules. For this comparison one can work over algebraically closed characteristic-zero constants and transport a characteristic-zero embedding to $\mathbf C$. In detail, the rational matrices of all maps involved have finitely many coefficient constants and bounded numerator and denominator degrees. Any constant extension needed for realizing the subquotient may be embedded in $\mathbf C$ over $\overline{\mathbf Q}$ after restricting to these finitely many constants. The resulting maps preserve the displayed ranks and differential identities. Translation acts trivially on $\pi_1(E)$, so every $\rho_i\circ[\pi]$ occurs among the $\rho_j\circ[a]$. Iterating this map on the finite set of characters reaches a cycle. On a cycle of length $t$, the character is trivial on $(\pi^t-a^t)\Lambda$. This has finite index since the prime ideals $(a),(\pi)$ are different. Precomposition by a finite-index isogeny shows that the preceding characters also have finite order. Choose one fixed integer $M$ killing them all. The pullback by $[M]$ has unipotent monodromy.

For clarity, the entire field of primitives needed at this point can be exhibited. Take the two additive quasi-period functions $z$ and the Weierstrass $\zeta(z)$ with $\zeta'=-x$. Their period increments on a lattice basis are independent by the Legendre relation. They satisfy $\eta_\lambda=\bar\lambda/A_\Lambda$ on this hexagonal lattice, with the common reduced-period normalization. Take logarithms of the commuting unipotent monodromy matrices on the two generators. These commuting nilpotents give fixed commuting nilpotent matrices $N_1,N_2$ such that the monodromy along $\lambda$ is $\exp(\lambda N_1+\eta_\lambda N_2)$. In a meromorphic frame a fundamental solution matrix on the universal cover, multiplied on the right by $\exp(-zN_1-\zeta(z)N_2)$ with the consistent monodromy convention, becomes periodic and meromorphic. Its entries are elliptic functions; the exponential used here is a finite polynomial. This gives a polynomial expression in $z,\zeta(z)$ with coefficients in $\mathbf C(E)$ for every scalar solution on the raised curve. The coefficients can be taken in $\overline{\mathbf Q}(E)$ for the selected germ. To see this clear a common denominator in $x,y$ of its complex expression. Keeping the resulting finite degrees, all the formal coefficient equations in the unknown numerator and denominator coefficients are linear over $\overline{\mathbf Q}$. There is a solution over $\overline{\mathbf Q}$ with nonzero denominator, by linear algebra. The two primitives are algebraically independent over $\mathbf C(E)$: translation by the lattice adds two complex-linearly independent pairs of increments, whose integer span is Zariski dense in $\mathbf G_a^2$. A putative polynomial relation can be evaluated on their translates at any regular point, so all its coefficients vanish. In particular coefficient comparisons after this descent are unambiguous.

The raised section $S_M=[M]^*S$ lies on the line of degree $H=90M^2$. In the reduced frame it has the expression $\sum_{j,k}z^j\zeta(z)^k G_{j,k}$, with $G_{j,k}$ algebraic meromorphic sections on the raised line. The comparison of the reduced frames uses the algebraic rigidified pullback; for example $\sigma(Mz)/\sigma(z)^{M^2}$ is the division function up to its fixed scale. Equation (3) holds for $S_M$ for all retained primes prime to $M$, since $[M]$ permutes $E[\pi]$.

## The two exponents and the original theta line

On the ordinary formal disk $z(T\oplus D)=z(T)$ for every connected torsion point $D$. The group law for $\zeta$ gives $\zeta(Z+D)-\zeta(Z)$ algebraic meromorphic in $Z$ up to a constant; this remains true for the ordinary disk realization, where it follows from the addition formula by differentiation and the integration constant. For $b\in\mathcal O_K$ the function $\zeta(bz)-\bar b\,\zeta(z)$ is algebraic meromorphic: its periods cancel by the displayed quasi-period law, and its expansion is algebraic. These two facts preserve the degree in $z$ and give the leading multiplier $\bar b^k$ in degree $k$ in $\zeta$. The algebraic independence used to compare terms still holds over the local constant extension. Indeed any relation with coefficients of bounded rational degree in $x,y$ would give a homogeneous linear dependence between a fixed finite set of formal series defined over $\overline{\mathbf Q}$.

Fix $j$ with a nonzero coefficient, and take the highest such $k$ at this $j$. In (3) the highest coefficient is therefore
$$
      W_H(a)G_{j,k}
        =\eta_C(a)(\pi/a)^{j-k} G_{j,k},\qquad
       W_H(a)=\pi^{-1}\operatorname{Tr}_{[\pi]}[a]^*.             \tag{4}
$$
In particular $G_{j,k}$ has no poles in the raised line. If its pole set were nonempty, choose a retained prime avoiding its torsion differences. An actual pole of exactly one left term would lie outside every pole on the right, by the same count as for $B$. This argument uses regular invertible line identifications at the point. Hence (4) acts on the finite space of global holomorphic sections of the degree-$H$ line. There $[M]^*C$ has eigenvalue $\eta_C(a)$. The ratio of any two nonzero eigenvalues of $W_H(a)$ at $p\nmid 2H$ is a root of unity: the trace intertwines the finite theta translations, inducing the ratio $\bar a/a$ on their labels, up to the common convention. It preserves the finite group of translations with center extended by the $2H$-th roots of unity. Some power acts trivially on this finite group and is scalar by the irreducible theta representation. Nonzero and invertible follow from the same intertwining and its nonzero action on $[M]^*C$. This is the raised-line calculation of the [algebraic classification](../notes/2026-12-10-classification-of-all-algebraic-germs-in-the-first-jet-lattice-and-their-actual-two-type-derivatives.md). Since $(a)$ and $(\pi)$ differ, (4) forces $j=k$.

The highest coefficient $G_{j,j}$ has the original rotation character: the product $z^j\zeta(z)^j$ is invariant under $\mu_6$. For all the indicated primes (4) now has the original scalar. The joint raised-line eigenspace with this character has the basis $[b]^*C$, $b\bar b=M^2$, modulo units, by the cited classification. To eliminate the entire $j$ component, note that $\Theta$ on the ordinary scalar frame commutes with $T\mapsto[b]T$ and with translation by connected torsion. This follows directly from $\Theta=\log(1+T)(1+T)d/dT$. Thus $\Theta^jG_{j,j,{\rm hol}}$ satisfies the actual trace, and in a rational frame its leading $z^j\zeta^j$ coefficient is $H^jG_{j,j}$. Indeed write $G_{\rm hol}=\sigma^H R$ with $R$ elliptic rational and use $(\sigma^H)'=H\zeta\sigma^H$, $\zeta'=-x$. Starting with the largest $j$, subtract $H^{-j}\Theta^jG_{j,j,{\rm hol}}$. If a term of the same $z$-degree remained, its top $\zeta$-degree would be strictly less than $j$, contradicting (4) for the difference. The remaining lower $z$-degrees can be removed in the same way. Descending via the additive variable $Mz$ gives (1); Euler differentiation commutes with this change. This also proves uniqueness degree by degree, using independence of the raised original basis. Conversely the differentiation just proved preserves the trace of each original summand, and its expression in the two primitives proves differential finiteness in the meromorphic frame.

## Boundedness, growth, and the first Euler primitive

Use the ordinary integral sigma function, as in the proof of the first lattice and [Mazur, Stein and Tate, Theorem 1.3](https://doi.org/10.4171/DMS/4/17). On the hexagonal model the constant in its equation is zero by the order-three automorphism and uniqueness. Consequently $\sigma(z(T))/T$ is an integral unit in the Igusa parameter, up to the unit tangent scale. The meromorphic function $\zeta=D\log\sigma$ has bounded Gauss norms as the circle radius tends to one, since the invariant derivation is an integral unit times $d/dT$. Rational elliptic coefficients have bounded meromorphic Gauss norms there as well: $x,y$ have integral Laurent expansions with finite principal parts, and a nonzero bounded denominator has limiting Gauss norm finite and positive. Any nonzero polynomial in $\zeta$ with rational elliptic coefficients consequently has limiting norm finite and positive, by multiplicativity and a common denominator. The same is true after multiplying by the fixed sigma frame.

For an active highest $z$-degree $d$ the Gauss norm of (1), for all radii sufficiently close to one at that fixed prime, is the norm of the coefficient of $z^d$ times $\|z\|^d$. Here $\|z\|=\|\Omega_p\log(1+T)\|$ tends to infinity. All lower terms have smaller norm near the boundary. Pullback by a fixed $[M]$ prime to $p$ is an integral coordinate automorphism and does not change these radii. This proves the exact growth claim, so the bounded first lattice forces $d=0$. The converse, and preservation of the two actual second readings in the bounded case, follow from the algebraic classification. Formula (2) follows by Euler differentiation in the common additive parameter.

For comparison, the actual germ $\mathcal I_C(z)=\int_0^z C_{\rm hol}(v)\,dv/v$ has derivative on the ordinary disk given by the meromorphic differential $C(T)\,dz(T)/z(T)$. At every nonzero connected torsion point $T_0=\zeta_{p^n}-1$ the logarithm $z(T)$ has a simple zero. Its differential's residue there is precisely $C(T_0)$, and
$$
                    v_p(C(T_0))=6/\varphi(p^n).
$$
In fact $C(T)=T^6$ times an integral unit since its first coefficient is $35\Omega_p^6$ and the lower coefficients are zero. This is valid away from the fixed small primes. Thus this first Euler primitive has a logarithmic local term at each of those marked points; it cannot be single-valued meromorphic on the entire open ordinary disk. A vanishing moment on the native angular component is a separate condition and does not imply vanishing of these individual residues. The classification and the residue computation leave open the sought infinitude of study primes.


## 补证：Exact radii of all projected ordinary Euler primitives

完整补证原稿见 [来源笔记](../notes/2026-12-10-all-ordinary-euler-primitive-radii-and-the-actual-logarithmic-moments-at-each-connected-orbit.md)。以下保留全部证明正文。

# All ordinary Euler primitive radii and the actual logarithmic moments at each connected orbit

**Proved.** Retain the original $C=s_{225}$ in the Néron chart. At a sufficiently large split prime choose the ordinary parameter $T$, with $z=\Omega\log(1+T)$. Write $L=\log(1+T)$, $\Theta=L(1+T)d/dT=z\,d/dz$, and $I=\Theta^{-1}$ on germs of constant term zero, always taking primitive of constant zero. Let
$$
       C_0(T)=\frac{1}{p-1}\sum_{\epsilon\in\mu_{p-1}} C([\epsilon]T),
               \qquad [x]T=(1+T)^x-1.
$$
The subscript zero denotes this particular trivial tame projection. It is essential. The [full raw section](../notes/2026-12-08-a-fixed-euler-primitive-for-the-original-mellin-derivative-and-its-full-local-radius.md) already has nonzero residues before any higher test.

Let $\mu$ be the bounded measure of $C_0$. Its unit part $\nu$ is the tame average of the actual unit restriction of $C$. Both masses are zero. In the notation $p=a\pi$ use
$$
   \mu=\nu+\kappa[b]_*\mu,\qquad
       b=\pi/a\in p\mathbf Z_p^\times,\qquad \kappa=\eta_C/a
$$
by the [ordinary connected trace identity (3)](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md). In particular no term of the inner ball is replaced by a formal vanishing hypothesis. Put $\mathcal L(x)=\log_p x$ on the units, zero on Teichmüller units, and $\rho_h=p^{-1/(p^{h-1}(p-1))}$ for $h\ge1$.

For $j,h\ge1$, the following are equivalent:

* The Taylor radius of $I^j C_0$ in $T$ is greater than $\rho_h$.
* For each $t\bmod p^h$ prime to $p$ and each $0\le i<j$,
$$
                    \int_{x\equiv t\bmod p^h}\mathcal L(x)^i\,d\nu(x)=0.      \tag{1}
$$
* At each character of $1+p\mathbf Z_p$ of order dividing $p^{h-1}$ the original unit Mellin transform (trivial tame) has a zero of order at least $j$.

Whenever these hold, the primitive converges on $|T|<\rho_{h+1}$. Write $N$ for the Amice transform of $\nu$. At every $\xi^{p^h}=1$ the actual values satisfy
$$
 \begin{split}
 (I^j N)(\xi-1)&=\frac{1}{j!}
        \int_{\mathbf Z_p^\times}(\xi^x-1)\mathcal L(x)^j\,d\nu(x),\\
 (I^j C_0)(\xi-1)&=\frac{1}{j!}\sum_{l=0}^{h-1}\kappa^l
        \int_{\mathbf Z_p^\times}(\xi^{b^l x}-1)\mathcal L(x)^j\,d\nu(x).
 \end{split}                                                               \tag{2}
$$
Thus the least $h$ failing (1) gives **exactly** the radius $\rho_h$. The condition with $h=0$ is empty and $I^j C_0$ always converges on $|T|<\rho_1$ by the logarithm coordinate there.

## Calculation on a full disk

The operator $\Theta$ commutes with substitution by $[b]$, as does $I$ on the chosen germs. On any disk of radius less than one,
$$
                    I^jN=I^jC_0-\kappa(I^j C_0)([b]T)
$$
gives convergence of the left side from the right. Conversely sum the iterates with factors $\kappa^l$; the substitutions by $[b^l]$ tend uniformly to zero on smaller closed disks by the formal multiplicative group law (or the exponential of $b^lL$). The series converges there, so it is enough to treat $N$. Evaluation at the torsion points then gives the second line of (2).

Assume (1). In each unit class modulo $p^h$ choose a lift $t\in\mathbf Z_p^\times$, and for $x$ in that class write $u=\log_p(x/t)\in p^h\mathbf Z_p$. With $B_t(T)=(1+T)^t-1$, the formal exponential of $\Theta$ gives
$$
 B_x(T)=\sum_{m\ge0}\frac{u^m}{m!}\Theta^m B_t(T).
$$
This follows on each $L$-coefficient since $\exp(u)=x/t$. Integrating on the class kills all $m<j$, also for powers of $u$ by translation. Hence
$$
 I^jN(T)=\sum_{t\bmod p^h}^{*}
       \int_{x\equiv t}\sum_{m\ge j}
           \frac{u^m}{m!}\Theta^{m-j} B_t(T)\,d\nu(x).               \tag{3}
$$
The asterisk restricts to unit classes. The subtraction of $1$ in $B_t$ uses the mass zero of $\nu$ and fixes the primitive constant.

For a closed radius $R<\rho_{h+1}$, the logarithm satisfies $\|L\|_R<p^h\rho_1$: the maximum of $p^l R^{p^l}$ over $l\ge0$ at the boundary $\rho_{h+1}$ is $p^h\rho_1$ (the two maximizing indices are $h,h+1$). For $k\ge1$ one has
$$
          \Theta^k B_t=(1+T)^t\sum_{i=1}^k {k\brace i}(tL)^i
$$
with integral Stirling numbers of the second kind. The Gauss norms in (3) are therefore bounded by
$p^{-hm}p^{m/(p-1)}\max(1,\|L\|_R)^{m-j}$, tending geometrically to zero uniformly in $x$. This proves convergence on the asserted disk. At a $p^h$-torsion point $L=0$, only $m=j$ contributes. The term has $\xi^t=\xi^x$, and replacing $u^j$ by $\mathcal L(x)^j$ changes only lower moments on that class. This proves (2).

## Necessity and the designated derivative

Suppose $I^jN$ converges beyond $\rho_h$. Then $I^iN$ vanishes at every such torsion point for $0\le i<j$, since each results from applying $\Theta$ at least once. First, finite additive Fourier inversion of $N$ gives (1) in degree zero. Inductively assume the conditions below $i$; the already proved first line of (2) for $i$ now shows that every additive Fourier coefficient of the vector of $i$th moments equals the same scalar. Hence the vector is supported on the zero class. As the measure is on units this gives zero everywhere, proving (1).

Finally multiplicative Fourier inversion on the unit classes, using tame invariance, gives the stated Mellin equivalence. Indeed logarithmic differentiation in the weight character multiplies the measure by $\mathcal L(x)$, with a fixed nonzero scalar if the principal generator is changed, and the logarithmic derivatives up to degree $j-1$ detect precisely the indicated order of vanishing.

In particular at every nontrivial first-level point $\xi$ one gets
$$
      IC_0(\xi-1)=-\frac p{p-1}\int\mathcal L(x)\,d\nu(x)
                 =-\frac{p\log_p(1+p)}{(p-1)^2}A_p,                \tag{4}
$$
where $A_p$ is the actual logarithmic reading of the [ordinary comparison, (1)](../notes/2026-12-10-one-rational-ordinary-lattice-with-an-exact-global-logarithmic-denominator.md). Here $\xi^x$ has tame average $-1/(p-1)$ and the inner terms are zero. The differential of $I^2C_0$ thus has at each such point the same residue (4), of valuation $2+v_p(A_p)$ for a nonzero reading. Its radius is $\rho_1$ precisely when the whole usual primary group is finite; otherwise its radius is at least $\rho_2$. No individual value of the unprojected primitive is used.
