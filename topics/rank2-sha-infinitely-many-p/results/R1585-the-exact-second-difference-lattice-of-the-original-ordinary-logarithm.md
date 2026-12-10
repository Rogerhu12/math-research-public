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
