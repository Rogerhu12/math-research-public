# The arithmetic of the first period zeros and a periodic family of coefficients of the marked Euler primitive

Use the [single integral-weight primitive](2026-12-09-a-single-integral-weight-coefficient-of-the-original-six-term-primitive-for-the-complete-inert-theta-angle.md). Thus $x=-4/27$, $v=xt^3$, $\theta=v\,d/dv$, $W=(1-v)^{-1}$, $A,B$ are the two normalized Gauss periods with respective triples $(1/12,7/12;2/3)$ and $(5/12,11/12;4/3)$, and $f_2$ is the six-term algebraic old function with $f_2(0)=1$. Put
$$
 U=A/B,\quad H=W/B^2=(1-3\theta)U,\quad G=f_2W/B,\quad
 R=GU,\quad T=(3\theta+5)^{-1}R,\quad \mathfrak P=HT/U.
$$
A subscript on a series denotes its coefficient in $v$. All local assertions omit a fixed finite set of primes, including those of the algebraic old function. Write $v_p(p)=1$. We track the native coefficient in infinitely many positions, distinguish two types of period singularities of its primitive, and determine the full common coefficient denominators. The proofs below concern the complete marked functions.

## The first period zeros

At an inert prime $p=6k-1$ put $h=(p+1)/3$, $n=h-2$, $M=ph$. Then the first Newton edge of $A$ has horizontal length $h$ and height loss one. The first edge of $B$ has length $M$ and height loss one. At a split prime $p\equiv1\bmod 6$ put $m=(p-1)/3$. The first Newton edge of $B$ has length $m$ and height loss one, and $A$ has constant reduction on this scaled disk. Here the first edge is measured from the constant coefficient. The periods converge on the open $p$-adic unit disk.

Here are coefficient checks for all the edges. For a rising parameter $a/d$ the contribution of $p^e$ to its numerator product counts the $0\le j<i$ with $a+dj\equiv0\bmod p^e$. In a full block of $p^e$ successive indices the net contribution of the two upper and two lower parameters (including $i!$) is zero. In the remaining block $s=i\bmod p^e$ the contribution is the sum of the two upper-threshold indicators minus the single lower-threshold indicator. A threshold equals $1+j_0$, with $j_0$ the first nonnegative solution. In particular the contribution lies between $-1$ and $2$. Only $O(\log_p(12i+12))$ levels can contribute.

For $B$, at levels $P=p^e\equiv-1\bmod 6$, the two upper thresholds are within one of $P/12$ and $7P/12$, in either order. Both are before its lower threshold $(2P-1)/3$. At levels $P\equiv1\bmod 6$ the two upper thresholds are within one of $5P/12,11P/12$ and the lower threshold $(P-1)/3$ comes first. For $A$ the two types are interchanged: at $P\equiv-1$ its lower threshold $(P+1)/3$ precedes both upper thresholds near $5P/12,11P/12$, and at $P\equiv1$ both upper thresholds near $P/12,7P/12$ precede its lower threshold near $2P/3$. These statements follow by substituting the two possibilities modulo $12$ for each sign.

For inert $p$, no negative level for $B$ is possible until $i_0=(p^2-1)/3$. From $i_0$ through $M-1$, the residue of $i$ modulo $p$ starts at $(2p-1)/3$ and ends at $p-1$. Both upper thresholds and the lower one at level $p$ have been crossed, offsetting the negative contribution at level $p^2$. At $M$ that first-level contribution becomes zero. Therefore $v_p(B_M)=-1$ and the earlier coefficients are integral. At every $i$ the total loss is at most the number of positive $a$ with $p^{2a}\le3i+1$. Once this number is at least two one has $i>M\lfloor\log_{p^2}(3i+1)\rfloor$. Hence the only minimizing terms at valuation $v_p(v)=1/M$ are $1$ and $B_Mv^M$. For $A$ the first loss is at $h$; the next possible negative level after $p$ requires $i\ge(p^3+1)/3$. The same estimate proves its claimed edge. It also shows on the larger circle $v_p(v)=1/M$ that $A_hv^h$ is the unique dominant term of $A$: before the next negative level the loss is at most one, and beyond it the index term $i/M$ exceeds the total logarithmic loss. For split $p$, $B_m$ has valuation $-1$ and no earlier loss is possible. A second negative level requires $i\ge(p^2-1)/3$. The corresponding logarithmic bound proves the edge and its two extremal terms. All levels for $A$ are nonnegative in this split case.

Let $K=t B$, $Y=t^6 f_2 A$, $Z=K/A$. The Wronskian in the variable $t$ is $A K'-K A'=W$. The primitive whose differential is $Y\,dZ/Z^2$ equals $t^5 T$. At a zero $\tau\ne0$ of $K$ on the first $B$-circle, $K'(\tau)=W(\tau)/A(\tau)\ne0$. All the zeros counted by the edges are simple, including the $M$ roots in the inert case where $p\mid M$. Locally
$$
 \operatorname{Res}_{t=\tau}Y\,\frac{dZ}{Z^2}
       =\frac{A(\tau)^2}{W(\tau)}Y'(\tau).
 \tag{1}
$$
This follows by using $Z$ itself as the local parameter. At inert $p$ one has $\theta A/A=h\bmod\mathfrak m$ on this circle by the unique dominant term just proved. At split $p$ the same ratio is zero modulo $\mathfrak m$. At both kinds of prime $f_2=1\bmod\mathfrak m$ and $\theta f_2=0\bmod\mathfrak m$. Consequently the residue in (1), divided by $3\tau^5 A(\tau)^3$, reduces to $2+h$ at inert primes and to $2$ at split primes. The first value is $7/3$ in the residue field. Every one of these residues is nonzero. Multiplication by $t^5$ and the unramified change from $v$ to $t$ away from zero preserve local meromorphicity, so the primitive cannot extend meromorphically through any of the first $B$-zeros. Its Taylor radius is the first $B$-radius: on smaller disks the coefficients of $R$ converge, and division by $3i+5$ does not affect the open convergence radius.

## The complete first transverse band at an inert prime

Put $c=-H_h\in\mathbf Z_{(p)}^\times$ as in the [oriented coefficient identity](2026-12-09-fixed-coefficients-for-the-complete-marked-angle-and-its-oriented-eisenstein-square-at-every-inert-prime.md). Work over the extension with $\varpi^h=p$ and write $v=\varpi w$. For $F=\mathfrak P$ and all $j\ge0,\ 0\le s\le n$, the normalized coefficient $p^j F_{jh+s}$ is integral. The contributions of these coefficients modulo $p$ can all be read by keeping powers of $\varpi$ through $n$ in $F(\varpi w)$. Equivalently use a variable $X$ for $w^h$ and the coefficients in an auxiliary variable $v$ of degree $\le n$ for the transverse powers $\varpi^s w^s$. The multiplication rule is the ordinary one modulo $v^{n+1}$, since a carry of $h$ transverse powers has positive $p$-valuation. For an integral low-degree factor its notation on the right below means take its original truncation through $n$, reduced modulo $p$. In this convention the complete band is
$$
 \mathfrak P\longmapsto
      \frac{H(v)\big(T(v)+cX S(v)\big)}{U(v)+cX},\qquad
      S=(3\theta+6)^{-1}G\pmod {v^{n+1}} .
 \tag{2}
$$
The right side is expanded in nonnegative powers of $X$. The coefficient of $X^jv^s$ is the reduction of $p^j\mathfrak P_{jh+s}$. All the displayed denominators $3s+6$ are $p$-units in this window.

We justify the uniformity in $j$. A term of $p$-valuation $a$ at degree $i$ has transverse order $i+ha$. The first $B$ edge gives $v_p(H_i),v_p(G_i)\ge-i/M$ by integral power series multiplication and inversion in the scaled disk. Thus these two series contribute only their degrees $\le n$: for $i=h-1$ they are integral and for $i\ge h$ the transverse order is at least $h-1$. In $U_i=H_i/(1-3i)$ the only further contribution is $U_h=c/p$. For $i< M$ any other $p$ in $1-3i$ costs at most one power, and the next such index is $h+p$. For $i\ge M$ the order is at least $i(1-1/p)-h\log_p(3i+1)>h$ for all sufficiently large $p$. The truncation of $U$ is therefore $U(v)+cX$.

For $R=GU$, all coefficients with $i<M$ have valuation at least $-1$. For $i\le2h-2$ the only exceptional input to $R$ is $U_h$. In dividing by $3i+5$, the first resonance is $i=n$, where $R_n/p$ is integral by the actual rank-two specialization. The next is $n+p=4h-3$, where a second loss still leaves transverse order at least $2h-3$. For $2h-1\le i<4h-3$ there is no additional denominator and the order is at least $h-1$. For $4h-3\le i<M$, $3i+5$ has at most one factor of $p$, since its first positive multiple of $p^2$ in this residue class is $2p^2$. Finally, for $i\ge M$ express $R=f_2WA/B^2$. Each coefficient of $A$ has loss at most $\log_p(12i+12)$ and those of $B^{-2}$ lose at most $i/M$. Thus the transverse order for $T_i$ is bounded below by
$$
 i(1-1/p)-h\big(\log_p(12i+12)+\log_p(3i+5)\big)>h .
$$
The inequality holds uniformly for large $p$ by monotonicity on $i\ge M$. At $i=h+s,\ 0\le s\le n$ one has $pR_i=cG_s\bmod p$ and $3i+5\equiv3s+6$. This proves the asserted expansion for $T$ and then (2). It also identifies the earlier, meromorphic singularities from $A$ itself. On the first $A$-circle the constant transverse part of $T$ is $1/5+cX/6$. Each of the $h$ zeros of $U$ there satisfies $1+cX=0$ in the residue field, so $T$ reduces to $1/30$ at every such point. The Wronskian makes each zero simple. Hence $\mathfrak P$ has a genuine simple pole at each of them.

For $j\ge1$ put $m_j=p^j\mathfrak P_{jh+n}$. Expanding (2) gives
$$
 \frac{m_j}{(-c)^j}=[v^n]\,U^{-j}(\mathfrak P-HS)\pmod p .
 \tag{3}
$$
In the residue field this is a polynomial in $j$ of degree at most $n$. A direct calculation by parts at the original index gives
$$
 [v^n]HS=[v^n](U-3\theta U)S=R_n-(3n+5)[v^n]US\equiv0\bmod p .
$$
Here only coefficients through $n$ are used, so the truncation has no effect. For $p\mid j$ one has $U^{-j}=1\bmod (p,v^{n+1})$. With $\tau_p=-1/(35^2\,6!(-540)^{r-6}x^n)$, $r=p+1$, this proves the native infinite family
$$
 p^{pL}\mathfrak P_{n+phL}\equiv(-c)^{pL}\tau_p N_p(0)^2
                       \pmod p,\qquad L\ge0 .
 \tag{4}
$$
For $L=0$ this uses the original single-coefficient identity. Formula (4) retains the one extra power of $p$ at every indicated index when the endpoint reduces to zero. At $s=0$ the constant transverse row in (2) gives independently
$$
 p^j\mathfrak P_{jh}\equiv(-c)^j/30\pmod p,\qquad j\ge1 .
 \tag{5}
$$
Thus an entire family of pole coefficients stays present regardless of (4).

## Common denominators at all primes

For a fixed rational series $F$ let $d_N(F)$ be the least common positive denominator of $F_0,\ldots,F_N$. Then
$$
 \log d_N(T)=\tfrac32 N\log N+O(N),\qquad
 \log d_N(\mathfrak P)=3N\log N+O(N).
 \tag{6}
$$
At split $p$ take $\varpi^m=p$ and $b=p B_m\bmod p\ne0$. The initial face gives $B(\varpi w)=1+bw^m\bmod\varpi$, whereas $A,W,f_2$ all reduce to one. Consequently
$$
 p^j R_{jm}\equiv(j+1)(-b)^j\bmod p .
$$
Of the two largest nonnegative $j$ with $jm\le N$, one satisfies $p\nmid j+1$ whenever both exist. Division by $3jm+5$ cannot lower the required denominator. This gives the lower bound $N/m-O(1)$ for the exponent of $p$ in $d_N(T)$ when $m\le N$. Since $T=(1-v)AB\mathfrak P$ and the loss of each raw period coefficient is $O(\log_p(12N+12))$, the same lower bound for $\mathfrak P$ has an additional error of that order. For upper bounds, multiplication and unit inversion on the first $B$-circle give the loss $N/m$ for $B^{-1}$. The same bound holds for $A^{-1}$ since $A$ reduces to one there. Thus $N/m+O(\log_p(12N+12))$ bounds both losses, including the single Euler denominator.

At inert $p$ the loss for $T$ is at most $N/M+O(\log_p(12N+12))$ by the first $B$-edge and the raw bound for $A$. Its $N/M$ part sums to $O(N)$ after weighting by $\log p$. For $\mathfrak P$, the corresponding upper bound is $N/h+O(\log_p(12N+12))$ using the first $A$-edge, and (5) gives a lower bound $N/h-O(1)$ for $h\le N$. In all bounds primes over $12N+12$ have no loss, apart from the fixed exceptions. Each fixed exceptional prime costs $O(N)$: the algebraic old function has exponentially bounded local denominators by Eisenstein's theorem, and the hypergeometric parameters, unit series inversions and the Euler denominator also give at most a linear loss at any fixed prime. The sum of the logarithmic errors for the other primes is $O(N)$ by the elementary prime counting upper bound. Finally partial summation in the prime number theorem for the two fixed reduced classes modulo $3$ gives $\sum_{p\le X,\,p\equiv a\ (3)}\log(p)/p=(\log X)/2+O(1)$ for $a=1,2$ (equivalently use the first Mertens estimate for progressions). This proves (6).

The primitive kernel is transcendental in $v$. Indeed the joint monodromy on the two periods $(A,K)$ and their derivatives is Zariski dense in $\mathrm{SL}_2$, also after a finite algebraic covering; see [the monodromy calculation for the two marked kernels](2026-12-09-the-infinite-monodromy-span-of-the-fixed-inert-coefficient-kernels.md). If $\mathfrak P$ were algebraic, pass to a finite cover fixing it, $t$ and $f_2$. In the identity
$$
 B^2(3\theta+5)\big(\mathfrak P AB/W\big)= f_2 WA
$$
the left transforms as a homogeneous expression of degree four in the period entries and their derivatives, and the right as one of degree one. The equality after continuation would hold on the Zariski closure. Its central element $-I$ fixes the left and negates the nonzero right, a contradiction. Transcendence gives unbounded Hankel rank. The prefix denominator estimates in (6) concern individual entries collectively; determinants allow additional cancellation. Formula (4) specifies exactly which periodic copies of the original residue have been obtained and leaves its nonvanishing for infinitely many inert primes open.
