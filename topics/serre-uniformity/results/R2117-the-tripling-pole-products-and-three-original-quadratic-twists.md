# R2117 supplement. The two pole products, the fixed level-96 system, and three twists at an original half

**Status: proved.** This is the original rational-half branch with $3\mid N$ and all of its stated hypotheses. Failure of a half condition excludes the original exceptional curve only when the previously established original class-group or matched-Selmer implication forces that half. The proof keeps this implication separate.

Let $p>37$ be an exceptional first prime on the original negative-square family with $K=k=M=\mathbf Q(\sqrt{-3})$. Write $u=a^{2p}$ and $v=b^{2p}$ for distinct, coprime positive endpoints prime to six. Put $S=u^2-v^2$, $L=\max(a,b)$ and use $P_-=(-S,2uS)$ on the original curve $C:y^2=x^3-3S^2x+2(u^2+v^2)S^2$. Write $E:Y^2=X^3+3X$, $G=(1,2)$, and $B_n$ for the positive square root of the reduced denominator of $X(nG)$, for $n\ne0$. Set $d_q=\operatorname{ord}_{E(\mathbf F_q)}G$ at $q\ge5$. At every $q\mid ab$ the actual first-layer Tate condition is $q\equiv\chi_M(q)\pmod p$, where $\chi_M(q)=(-3/q)$. The prime $p$ is $2\bmod3$.

Suppose $P_-$ has a rational half whose signed odd index $N$ is divisible by three. The calculations below apply to $P_+$ with $a,b$ exchanged. The triple-index hypothesis is forced whenever $3\nmid v_3(S)$ or $v_p(S)<6$, and also whenever $3\nmid v_p(S)$. These sufficient conditions follow from the two multiplicity-three identities in the branch $3\nmid N$ of the [original three-form calculation](../notes/2026-12-08-the-three-quadratic-forms-at-an-original-half-point.md).

Define two coprime positive integers directly from the tested endpoint by
$$
 b_0=\prod_{\substack{q^e\Vert b\\3\nmid d_q}}q^e,\qquad b_1=b/b_0 .
$$
With $\mathcal D(n)=\log(2+|n|)\{\log\log(10+|n|)\}^4$, there are effective absolute constants such that
$$
 \begin{split}
 p\log b_0&=\tfrac19p\log L+O(\mathcal D(N)),\\
 p\log b_1&=\tfrac89p\log L+O(\mathcal D(N)),\\
 p|\log(b_1/b_0^8)|&\ll\mathcal D(N).
 \end{split}                                                       \tag{1}
$$
Every $q\mid b_1$ has $(3/q)=1$. There is a one-sided bound without the growing error in (1):
$$
 \prod_{\substack{q^e\Vert b\\(3/q)=-1}}q^e\ \le b_0
       \le L^{1/9}\exp(O(1)/p).                                   \tag{2}
$$
For example if the leftmost product exceeds the rightmost bound, $P_-$ cannot have a half in this branch. The existence of any such prime in $b$ also excludes a half of $P_+$ by its three-form condition $(3/q)=1$ on the opposite endpoint. Inequalities (1) apply even when all primes of $ab$ split in $\mathbf Q(\sqrt3)$. A measured endpoint with $|\log(b_1/b_0^8)|\ge c>0$ and largest prime factor $B$ then requires
$$
     p\ll_c\log(2B)\{\log\log(10+B)\}^4.                            \tag{3}
$$
This test is independent of $|\log(a/b)|$.

In fact the odd-valuation part of the second block has a uniform lower bound. Define $d=\operatorname{sf}(C_1)$ with its sign as in (5). Then for every $\epsilon>0$,
$$
       |d|=\prod_{\substack{q\mid b,\ 3\mid d_q\\v_q(b)\ {\rm odd}}}q
               \gg_\epsilon p^{8-\epsilon},
       \qquad \operatorname{rank}_{\mathbf Z}(Y^2=X^3+d^3)(\mathbf Q)>0.
$$
For $d>0$ the analytic rank of this quadratic twist is at least two. The size constant here inherits the ineffectivity of Siegel's theorem. The last two sections prove the bounds and the nonzero rational point directly from the same triple index.

## The order and the exact denominators

The [division-polynomial normalizations](../notes/2026-12-08-a-division-polynomial-unit-at-the-designated-prime-of-an-original-rational-half.md), equations (2) and (3), give $N=3r$ with $3\nmid r$, an original sign $s=\pm3$, $B_N=3b^p$, and $[N]G=[s]G$ in $E(\mathbf Z/p^2\mathbf Z)$. Good reduction at $q\ge5$ and the formal logarithm give
$$
             v_q B_j=
             v_q B_{d_q}+v_q(j/d_q)\quad(d_q\mid j),
$$
and $v_q B_j=0$ for the other $j\ne0$. In particular, at every $q\mid b$, the condition $3\nmid d_q$ is equivalent to $d_q\mid r$. At those primes multiplication by three preserves the exact denominator valuation. No extra prime away from six can enter $B_r$, since $r\mid N$. Its valuations at two and three are zero because $r$ is odd and prime to three. We obtain
$$
                      B_r=b_0^p,\qquad B_{3r}/(3B_r)=b_1^p.        \tag{4}
$$

At an inert prime $q\equiv3\bmod4$ of $\mathbf Q(i)$ the fixed curve has $q+1$ points, by pairing $X$ with $-X$. If $3\mid d_q$ then $q\equiv-1\bmod3$. At a split prime the endomorphism $i$ acts on $E(\mathbf F_q)$, and a nonzero point of order three generates $E[3]$ over $\mathbf Z[i]/3=\mathbf F_9$. The Weil pairing gives $q\equiv1\bmod3$. In both cases quadratic reciprocity gives $(3/q)=1$.

Write $h$ for logarithmic Weil height and $\hat h$ for the Néron–Tate height. The [Gaussian contact identity](../notes/2026-12-08-the-two-gaussian-divisibility-sequences-in-the-original-positive-contact.md), equation (3), says that $p\log L=(N^2+3)\hat h(G)+O(1)$. The denominator inequality $\log B_r\le r^2\hat h(G)+O(1)$ proves (2). For odd or even $j\ne0$ one has exactly $2\log B_j=h(X(jG))-\log\max(1,|X(jG)|)$. The fixed-point real elliptic-logarithm bound at the origin and the double pole of $X$ give $\log\max(1,|X(jG)|)\ll\mathcal D(j)$. Thus $\log B_j=j^2\hat h(G)+O(\mathcal D(j))$. Apply this first to $r$ and then to $N$ to obtain (1). The upper bound $|N|\ll B$ from the same Gaussian calculation, enlarging the constant for its finitely many exceptional indices, gives (3). [Fixed real logarithms and the published estimates of David](../notes/2026-12-08-the-size-of-two-original-endpoints-with-a-rational-half.md)

## The signed perfect power from tripling

The abscissa square class of a nontorsion multiple of $G$ is trivial by the rational two-isogeny descent map $P\mapsto X(P)$ and $X(G)=1$. Put $B_*=B_r$ and $X(rG)=Z^2/B_*^2$, with $Z>0$ integral and coprime to $B_*$. The abscissa is odd at two, and at three the reduction of $rG$ is $G$ or $-G$ in the nonsingular locus. Hence $Z$ and $B_*$ are units at both places. From $Y(rG)^2=X(rG)(X(rG)^2+3)$ it follows that $Z^4+3B_*^4$ is an integer square. Its value modulo 16 is four. We may write $Z^4+3B_*^4=4w^2$ for an odd positive integer $w$. The composition law for division polynomials and the exact identity $|\psi_j(G)|=2^{(j^2-1)/4}B_j$ for odd $j$ give, with $F(x)=x^4+6x^2-3$,
$$
 \frac{B_{3r}}{3B_r}=\left|\frac{B_*^8F(X(rG))}{4}\right|.
$$
Indeed $\psi_3=3F$ on this model and $\psi_{3r}(G)=\psi_3(rG)\psi_r(G)^9$. The missing power of two in the composition has exponent $-2$. Consequently for a signed integer $C_1$ with $|C_1|=b_1$,
$$
 \begin{split}
  C_1^p&=\frac{Z^8+6Z^4B_*^4-3 B_*^8}{4}
       =4w^4-3 b_0^{8p},\\
  Z^4+3 b_0^{4p}&=4w^2.                                           \tag{5}
 \end{split}
$$
The three integers $b_0,C_1,w$ are pairwise coprime and prime to six. For the prime three use $Z,B_*$ units in the second equation. At a common prime of $C_1,w$ the first equation forces a divisor of $3b_0$. A prime common to $w,b_0$ would divide $Z$. This is a fixed simultaneous system of signatures $(p,p,4)$ and $(4,4p,2)$. All signs in it are attached to the same rational multiple $rG$.

Reducing (5) modulo three gives $C_1^p\equiv1\bmod3$. This determines the sign: $C_1=\chi_M(b_1)b_1$. For each input pole $q$ the residue of $\chi_M(q)q$ is one modulo $p$. Raising to the $p$th power now gives
$$
                   C_1^p\equiv1,\qquad B_*^8\equiv1\pmod{p^2}.     \tag{6}
$$
For the second congruence use $B_*=b_0^p$ and the even exponent eight. The real component also has a determined sign: for $x=X(rG)>0$, $\operatorname{sgn}(x^4+6x^2-3)=\chi_M(b_1)$.

## The same designated-prime orientation before tripling

Equations (5) and (6) give $F(x)=4\bmod p^2$ for the affine $p$-integral abscissa $x=X(rG)$. Thus $(x^2-1)(x^2+7)=0\bmod p^2$ and one of the two factors vanishes modulo $p^2$, since their difference is eight. In particular $F$ is a unit. The standard formula for tripling on $E$ reads
$$
 X(3R)=x\,\frac{9F(x)^2-8(x^2+3)(x^6+15x^4-45x^2-27)}
                   {9F(x)^2},\qquad x=X(R).
$$
It follows either from $X(3R)=x-\psi_4(R)\psi_2(R)/\psi_3(R)^2$ or directly from the chord law. Substituting $x^2=1$ gives $121x/9$, and substituting $x^2=-7$ gives $1369x/9$; in both computations the displayed denominator before simplification is $144$. We know $X(3rG)=X(sG)=121/9\bmod p^2$. The second possibility would force $1369x=121\bmod p$ and therefore
$$
                       p\mid121^2+7\cdot1369^2=2^3\cdot1641721.
$$
The odd factor is prime and $1\bmod3$. This is a fixed integer calculation; for example trial division by all integers $2\le t\le1281$ has no divisor, and $1282^2>1641721$. Thus $x^2=1$ and $x=1\bmod p^2$. The equation of $E$ gives $Y(rG)=\pm2\bmod p^2$. Finally $Y(3G)=-1342/27$, with $1342=2\cdot11\cdot61$. This is a unit at every $p>37$ with $p\equiv2\bmod3$. The original sign in $[3r]G=[s]G$ therefore selects the same sign before tripling:
$$
                   [r]G=[s/3]G\quad\text{in }E(\mathbf Z/p^2\mathbf Z).
                                                                        \tag{7}
$$
In particular the full order of $G$ modulo $p^2$ divides $r-s/3$, even when $E(\mathbf F_p)$ has rational points of order three. Equations (4), (5) and (7) concern a first layer; the pole congruence used in (6) is modulo $p$. They provide tests for the actual endpoints and the actual designated sign. Uniform exclusion of all solutions of (5) is not needed for the tests above.

## The same non-CM curve at every prime of the tested endpoint

The simultaneous system also specifies a global two-dimensional residual representation. Set
$$
 \mathcal A:Y^2=X(X+1)(X+3),\qquad
 \mathcal E_r:Y^2=X^3+4w^2 X^2+3b_0^{8p}X .
$$
Then $\mathcal E_r[p]\simeq\mathcal A[p]$ over $\mathbf Q$. The assertion uses the original half. Equation (5) gives $C_1^p+3(b_0^8)^p=(2w^2)^2$. In the notation of Bennett–Skinner the coefficients are $(A,B,C)=(1,3,1)$, the roots of the $p$th powers are $(C_1,b_0^8)$, and the square root is $2w^2$. All required coprimalities hold, including at three. The second root is $1\bmod4$, as required by their case (i) because $-BC=-3$. The curve $\mathcal E_r$ is the indicated $E_1$ with positive square root. Lemma 2.1 gives conductor $2^5\,3\operatorname{rad}(b_0b_1)$ and discriminant $2^6\,3^2(C_1b_0^{16})^p$. The tame multiplicative primes over $b$ disappear at level lowering, and three stays because $p\nmid2=v_3(\Delta)$. Corollary 3.1 and Lemmas 3.2–3.3 give an irreducible weight-two newform representation of exact level $96$ and trivial character. Here $p\nmid6b$, and $b>1$ by the two-pole theorem for a half. Even the abstract unit solution of (5) gives $\mathcal E_r=\mathcal A$. [Bennett and Skinner, Canadian Journal of Mathematics 56 (2004), 23–54, §§2–3](https://doi.org/10.4153/CJM-2004-002-2)

The complete newspace has dimension two, with two rational eigenforms. In the order 96.2.a.a, 96.2.a.b their $T_7$ eigenvalues are $4,-4$. The fixed curve $\mathcal A$ has exact conductor $96$ by the same Lemma 2.1 at the unit solution, and $a_7(\mathcal A)=-4$ by counting $12$ points on its displayed equation over $\mathbf F_7$. For the actual inputs, $7\nmid ab$ by the Tate congruence. The point $G\bmod7$ has order four, with $2G=(2,0)$ in $\mathbf F_7$. Hence $X(rG)=1\bmod7$ for every odd $r$. Away from $6b$ the integral change of scale with factor $B_*^2$ identifies the Frey curve with
$$
                 Y^2=X^3+\{X(rG)^2+3\}X^2+3X .
$$
Its trace at seven is therefore $-4$ for every such $r$. The two systems are distinct modulo $p>37$, proving the asserted identification. [Complete level-96 weight-two newspace and $T_7$](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/96/2/a/)

Write $a_q=q+1-\#\mathcal A(\mathbf F_q)$ and put $\epsilon_q=1$ at $q\mid b_0$, $\epsilon_q=(-2/q)$ at $q\mid b_1$. For every $q\mid b$ the following simultaneous divisibility holds:
$$
           p\mid a_q-T_q,\qquad T_q=\epsilon_q(1+\chi_M(q)).
                                                                    \tag{8}
$$
At $q\mid b_0$ the reduced equation has a double zero at zero and its two tangents have slopes $\pm2w$. At $q\mid b_1$ it reduces to $Y^2=X(X+2w^2)^2$, with tangent splitting character $(-2/q)$. The Tate curve in each case has residual Frobenius trace $\epsilon_q(q+1)$, giving (8) by the original Tate residue $q=\chi_M(q)\bmod p$. Thus a single fixed non-CM curve tests all the primes, including arbitrarily large primes on either side of (4).

The following lower bounds concern each prime dividing the original tested endpoint:
$$
 \begin{array}{c|c}
 \text{condition}&\text{necessary size of }q\\ \hline
 (3/q)=-1 & q\ge(p-1)^2\\
 q\equiv11\bmod24 & q\ge4p^2\\
 q\equiv25\bmod48 & q\ge(4p-1)^2 .
 \end{array}                                                       \tag{9}
$$
For the first line, the rational two-torsion of $\mathcal A$ gives $a_q=q+1\bmod4$. The prime belongs to $b_0$. If $\chi_M(q)=-1$, then $q=1\bmod4$ and $T_q=0$. If $\chi_M(q)=1$, then $q=3\bmod4$ and $T_q=2$. In either case $a_q-T_q$ is $2\bmod4$, and is also divisible by $p$. Its absolute value is at least $2p$; Hasse gives the bound. For $q=11\bmod24$, the differences $1,3$ at the two-torsion point $(0,0)$ are squares. Thus that point admits a half over $\mathbf F_q$ and $8\mid\#\mathcal A(\mathbf F_q)$. Here $T_q=0$ and $q+1=4\bmod8$, so $|a_q|\ge4p$. For $q=25\bmod48$ the elements $-1,2,3$ are squares, so all pairwise differences of the three roots are squares and $\mathcal A[4]\subset\mathcal A(\mathbf F_q)$. In (8) both blocks have $T_q=2$ and $q-1=8\bmod16$. This time $|a_q-2|\ge8p$. All bounds follow from $|a_q|\le2\sqrt q$. Combining (9) with the old condition that at least one of $-2,6$ must be a square at every prime of $b$ eliminates the class $13\bmod24$ as well. Consequently every $q\mid b$ with $q<(p-1)^2$ must satisfy $q=-1\bmod24$ or $q=1\bmod48$. [Original two quadratic-residue tests, equation (1)](../notes/2026-12-08-two-prime-divisors-and-the-prime-index-of-an-original-rational-half.md)

There is also a reciprocity test on the measured parts themselves. At every $q\mid b_0$, (5) gives $4C_1^p=Z^8\bmod q$, hence $(C_1/q)=1$. At every $q\mid b_1$, it gives $12=(2w/b_0^{2p})^4\bmod q$. In particular $(3/b_1)=1$, so $\chi_M(b_1)=(-1/b_1)$. Quadratic reciprocity for the Jacobi symbols of the positive coprime odd integers $b_0,b_1$ now yields
$$
                   (b_0/b_1)=(C_1/b_0)=1 .
$$
These congruences apply with mixed supports and without any hypothesis about the rank over the original cubic field. Equation (8) retains the single compatible level-96 representation at primes with the allowed traces.

## The signed square-free part forces a non-torsion point

Let $d$ be the signed square-free integer with $C_1=d\,e^2$, $e$ a positive integer. Since $b_1$ is supported on primes with $(3/q)=1$, one has $\chi_M(b_1)=(-1/b_1)$ and $C_1\equiv1\bmod4$. Also $C_1\equiv1\bmod3$. Therefore $d\equiv1\bmod12$ and it is coprime to six. In the field $\mathbf Q(\sqrt d)$ take
$$
 z=\frac{2 C_1^{(p-1)/2}e\sqrt d}{B_*^4},\quad
 U=2(z+x^2)+6,\quad V=2Ux,\quad x=X(rG).
$$
Then $z^2=x^4+6x^2-3$, $U^2-12U+48=4x^2U$, and $V^2=(U-4)^3+64$. Hence $P=((U-4)/4,V/8)$ lies on $E_1:Y^2=X^3+1$. The identity for $U$ rules out $U=0$. If $d=1$, then $P$ is one of the rational points $O,(-1,0),(0,\pm1),(2,\pm3)$ since $E_1$ has rank zero and torsion of order six. Only $U=4,12$ remain, and they give $x=V/(2U)=\pm1$. Positivity of the abscissa square gives $x=1$ and $rG=\pm G$. As $G$ has infinite order, this would give $N=\pm3$ and $b=1$, excluded by the original two-pole result. Thus $d\ne1$ and $d$ is a fundamental discriminant. [The rational group of $E_1$, Cremona 36a1](https://www.lmfdb.org/EllipticCurve/Q/36/a/4)

Let $P'$ denote the conjugate of $P$. Since $z\ne0$, these two points have distinct abscissas. The line $V=2xU$ through $(0,0)$ on the shifted cubic shows $P+P'=(-1,0)$ on $E_1$. In particular $P-P'$ is anti-invariant. Choose any rational prime $q\mid d$; it is at least five. In the completion of $\mathbf Q(\sqrt d)$ at $q$, the quantities $x,U,V$ are integral, $z$ has positive valuation, and all denominators of the affine change of variables are units. Thus $P$ and $P'$ have the same reduction on $E_1$, a curve of good reduction there. Their nonzero difference lies in the kernel of reduction. The ramification index is two, so the formal logarithm is injective throughout the maximal ideal, since $2<q-1$. The difference has infinite order. Descending by the sign action gives a rational point of infinite order on
$$
                            E_1^{(d)}:Y^2=X^3+d^3 .
$$
Its quadratic twist character is coprime to the original conductor $36$. The twist root-number formula gives $w(E_1^{(d)})=\chi_d(-36)=\operatorname{sgn}(d)$, using $w(E_1)=+1$. If $d>0$, analytic nonvanishing at one would imply Mordell–Weil rank zero by the rank-zero theorem of Gross–Zagier and Kolyvagin for modular elliptic curves. Consequently the vanishing order is then even and at least two. In particular any independently determined rank-zero $E_1^{(d)}$, or a positive $d$ with nonzero central value, excludes this half for arbitrary sizes of the two supports.

## Comparing two genuine Frobenius traces and bounding the discriminant

For every prime $q\nmid6d$ with $(3/q)=(d/q)=-1$, one has
$$
                                q\ge p^2/4.                          \tag{10}
$$
In fact $q$ cannot divide $b_0$, where $(C_1/q)=1$. It cannot divide $b_1$, where $(3/q)=1$, and cannot be $p$ because $C_1\equiv1\bmod p$. It is a prime of good reduction for both curves in (8). The quadratic factor in $\mathcal E_r$ has discriminant $4C_1^p$, a nonsquare modulo $q$. Hence $(0,0)$ is its only nonzero rational point of order two. Any rational half of $(0,0)$ would have abscissa squaring to $3b_0^{8p}$ by the duplication formula, impossible when $(3/q)=-1$. Thus the order of its rational two-primary subgroup is exactly two. On $\mathcal A$ the full rational two-torsion gives order divisible by four. The two Frobenius traces differ by $2\bmod4$. Their difference is divisible by $p$ by the global level-96 identification, hence has absolute value at least $2p$. Hasse bounds it by $4\sqrt q$, proving (10).

For completeness put $D=|d|$, $Q=6D$, $\chi=(12/\cdot)$ and $\eta=(d/\cdot)$. The characters $\eta$ and $\chi\eta$ are nonprincipal primitive quadratic characters of cube-free conductors $D$ and $12D$: the fundamental discriminants are coprime. When a subscript $Q$ is attached, remove the Euler factors at all primes of $Q$. At good primes the two products
$$
       \zeta_Q(s)L_Q(s,\chi\eta),\qquad L_Q(s,\chi)L_Q(s,\eta)
$$
have the same local series unless both signs are negative. We show that the least prime with the two negative signs is $\ll_\delta D^{1/4+\delta}$ for every $\delta>0$.

It suffices to consider $0<\delta<1/4$ and large $D$. Put $X=D^{1/4+\delta}$, $Z=D^{1/4+\delta/2}$. The Burgess bound for cube-free conductor yields, for $\kappa=\eta,\chi\eta$ and $V\ge Z$,
$$
        \left|\sum_{\substack{n\le V\\(n,Q)=1}}\kappa(n)\right|
                   \ll_\delta V D^{-c_\delta}
$$
for some $c_\delta>0$. For instance the bound for a primitive character of conductor $k$ is $\ll_{j,\epsilon'} V^{1-1/j} k^{(j+1)/(4j^2)+\epsilon'}$ with any positive integer $j$. Choose $j>1/(2\delta)$ and then $\epsilon'$ small. Removing the primes at $2,3$ for $\eta$ takes at most four sums of lengths $V/l$ with $l\mid6$; the constant factors in length preserve the saving. For lengths above the conductor one can also use periodicity and complete-period cancellation. [Burgess bound and the cube-free conductor hypothesis, Iwaniec–Kowalski, *Analytic Number Theory*, Theorem 12.6](https://www.ams.org/books/coll/053/)

Split both coefficient sums up to $X$ according as the variable carrying $\kappa$ is at most $Z$ or greater. On the first part the fixed variable with character $1$ or $\chi$, restricted to $(n,Q)=1$, has partial sum $\rho t+O(\tau(Q))$ or $O(12\tau(Q))$, respectively, where $\rho=\varphi(Q)/Q$. This follows from ordinary inclusion-exclusion; the sum of $\chi$ over a period is zero. The two short contributions therefore differ by
$$
             \rho X\sum_{n\le Z}\frac{(\chi\eta)(n)}n
                       +O(Z\tau(Q)).
$$
The product character already vanishes at every prime of $Q$. By partial summation on dyadic intervals between $Z$ and $D^3$, the displayed Dirichlet sum differs from $L(1,\chi\eta)$ by $O_\delta(D^{-c_\delta}\log D)$, and the tail beyond $D^3$ is $O(D^{-2})$ by periodicity. On the part with large varying-character variable, sum over the other variable $m\le X/Z$ first. The two endpoint sums in $Z<n\le X/m$ have absolute values $\ll_\delta (X/m)D^{-c_\delta}$. Summing over $m$ costs $O_\delta(XD^{-c_\delta}\log X)$ for either product.

Finally $\tau(Q)=D^{o(1)}$, $\rho\gg_{\epsilon'}D^{-\epsilon'}$, and Siegel's lower bound gives $L(1,\chi\eta)\gg_{\epsilon'}D^{-\epsilon'}$. Taking $\epsilon'$ sufficiently small relative to $\delta$ and $c_\delta$ shows that the left and right coefficient sums differ for all sufficiently large $D$. Thus their Euler factors must differ at a prime at most $X$. Finitely many remaining $d$ contribute to the implied constant by Dirichlet's theorem and CRT. Combining this bound with (10), with $\delta$ chosen in terms of the desired exponent, proves
$$
                 \prod_{\substack{q\mid b,\ 3\mid d_q\\v_q(b)\ {\rm odd}}}q
                      =D\gg_\epsilon p^{8-\epsilon}.
$$
This product uses just the odd exponents in the measured order-three block of the tested endpoint. The unaffected part of that endpoint, the opposite endpoint, and all contact primes may vary without restriction.

## Three different quadratic twists have rational points of infinite order

Keep the same signed $d$ and the same $z$ above. In fact $d=1\bmod24$. At two, (5) gives $C_1^p=4-3=1\bmod16$. Since $C_1=d e^2$ with $e$ odd, this implies $d=1\bmod8$; its residue at three was already computed. Put $t=Z/B_*$ and $z_0=Y(rG)/t$. Then
$$
            x=t^2,\qquad z_0^2=x^2+3,\qquad z^2=z_0^4-12.
$$
These identities produce points on two other fixed curves with the very same twisting character.

First set $U'=2(z+z_0^2)$ and $V'=2z_0 U'$. Since $U'^2-4z_0^2U'+48=0$, one has $V'^2=U'^3+48U'$. Thus $P_0=(U'/4,V'/8)$ lies on the fixed $E:Y^2=X^3+3X$. The conjugate $P_0'$ is obtained by replacing $z$ with $-z$ and has a different abscissa. At any $q\mid d$, the rational quantities $x,z_0$ are integral, the two points have the same reduction, and the good reduction argument at ramification index two applies verbatim to their nonzero difference. It yields a rational point of infinite order on $E^{(d)}:Y^2=X^3+3d^2X$.

For the third point take $X'=1/x^2$ and $Y'=zz_0/x^3$. This time
$$
 Y'^2=1+9X'+15X'^2-9X'^3,\qquad
 (9Y')^2=(5-9X')^3-156(5-9X')+736 .
$$
The resulting point on $\mathcal B:W^2=T^3-156T+736$ is itself anti-invariant. This is the $-3$ twist of the curve obtained by quotienting $\mathcal A$ by $\langle(0,0)\rangle$: the quotient has equation $y^2=x^3-8x^2+4x$, whose short coefficients are $-52/3,-736/27$. At a prime $q\mid d$ one has $F(x)=0\bmod q$, hence $x$ is a unit since $F(0)=-3$. Also $z_0$ is a unit, because $z_0=0\bmod q$ would give $z^2=-12\bmod q$ instead of zero. The point is integral on $\mathcal B$ at $q$, has nonzero ordinate in characteristic zero, and specializes to a point of order two. The curve has good reduction at $q$ by the displayed twist and isogeny. Its double is nonzero and belongs to the torsion-free formal group. We obtain a rational point of infinite order on $\mathcal B^{(d)}$, and hence one on $\mathcal A^{(-3d)}$.

The three fixed factors $E_1,E,\mathcal B$ have respectively CM by $\mathbf Q(\sqrt{-3})$, CM by $\mathbf Q(i)$, and no CM; for the last assertion $j(\mathcal B)=140608/3$. They are pairwise geometrically non-isogenous. The new two curves both have conductor $288=2^5\,3^2$ and root number $-1$, as can be checked from their weight-two newforms 288.2.a.a and 288.2.a.b. As $d=1\bmod8$ and $3\nmid d$, their twisted root numbers both equal $-\operatorname{sgn}d$. The third root number, for $E_1^{(d)}$, equals $\operatorname{sgn}d$. Thus all three Mordell–Weil groups have positive rank. For every one of the three factors of even root number, the analytic rank is at least two, by the same rank-zero theorem. The sum of their three analytic ranks is at least four for $d>0$ and at least five for $d<0$. This follows on three distinct curves. Establishing a second independent rational point on any individual even-sign factor would require a further argument. [The two conductor-288 systems and their Fricke signs](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/288/2/a/) · [The model of $\mathcal B$ in class 288.b](https://www.lmfdb.org/EllipticCurve/Q/288/b/)


## Fixed auxiliary calculations and exact scope

The assertion about the complete newspace of level $96$ can also be checked without a list of newforms. For $n\mid96$ the genus formula
$$
 g(X_0(n))=1+\frac{\mu(n)}{12}-\frac{e_2(n)}4-\frac{e_3(n)}3-\frac{c(n)}2,
 \quad
 \mu(n)=n\prod_{\ell\mid n}(1+\ell^{-1}),\quad
 c(n)=\sum_{d\mid n}\varphi(\gcd(d,n/d))
$$
gives genus zero except at $24,32,48,96$, whose genera are respectively $1,1,3,9$. At these four levels the indices are $48,48,96,192$, the cusp counts are $8,8,12,16$, and both elliptic-point counts vanish. Decomposing by degeneracy maps, the new dimensions at $24,32,48$ are each one and the new dimension at $96$ is
$$
                         9-3\cdot1-2\cdot1-2\cdot1=2.
$$
The two curves $\mathcal A$ and its $-1$ twist have conductor $96$ by Bennett–Skinner Lemma 2.1, using the same unit solution and the two square-root signs $c=2,-2$. The point counts at seven are $12$ and $4$, so their traces are $-4,4$. They therefore give two distinct one-dimensional new eigenspaces and exhaust the newspace. This is the completeness assertion used in (8); it leaves no unknown higher-degree newform.

For the root numbers in the last section the fixed models are $E=288.a2=[0,0,0,3,0]$ and $\mathcal B=288.b2=[0,0,0,-156,736]$. Their corresponding weight-two systems $288.2.a.a$ and $288.2.a.b$ have Fricke eigenvalue $+1$, hence functional-equation sign $-1$. This gives the stated signs after twisting, since $d\equiv1\bmod8$ and $3\nmid d$. The equation and conductor identifications are visible in the [288.a isogeny-class table](https://www.lmfdb.org/EllipticCurve/Q/288/a/) and the [288.b table](https://www.lmfdb.org/EllipticCurve/Q/288/b/); the Fricke values are in the [complete level-288 newspace](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/288/2/a/). Only these two fixed systems are used here. No assertion that level $288$ has only two newforms is needed or made.

The Burgess input used above has exactly the cube-free-conductor hypothesis stated there; the product character has conductor $12|d|$, with no cube factor. A primary-author account with this statement is Enrique Treviño, *Explicit Burgess inequalities for cubefree moduli*, West Coast Number Theory, 17 December 2025, slide 4 ([author's PDF](https://campus.lakeforest.edu/trevino/BurgessCubefreeModuli.pdf)). The argument above proves the simultaneous-negative-prime consequence rather than assuming a least-prime estimate for a growing compositum. Its constant, and consequently the $p^{8-\epsilon}$ lower bound, may be ineffective because of Siegel's lower bound.

All three rank conclusions concern explicitly constructed non-torsion points on the same signed twist $d$. A positive Mordell–Weil rank and an even functional-equation sign imply analytic rank at least two by the rank-zero theorem, but the proof does not infer a second independent rational point on that factor. Arbitrarily large $|d|$, both block sizes in (4), and simultaneous positive ranks remain possible. The branch $3\nmid N$, the absence of the original small class-group or matched-Selmer forcing condition, and general $K\ne M$ are not excluded by this result.

Source record: complete source note at commit 844e3b05327d065f71be3942d2191ef93a636f52, blob c581d1514ab4d1f536772906aa7019619b9f6384, read in full; original version acf540ab53c12b3dd5d8fb813b2abfb5eb3f6594, blob 68aa9c64d53f06f8353c3f7c54d1b636b5221ebd. The full source proof is included above. The genus/newspace argument, trace counts, exact tripling prime, and the three fixed models were checked in this session. These are fixed auxiliary calculations and do not extend the completed scan of original exceptional primes.
