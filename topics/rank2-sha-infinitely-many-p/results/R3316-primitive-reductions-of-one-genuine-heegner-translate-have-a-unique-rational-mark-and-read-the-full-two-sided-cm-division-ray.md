# R3316 — Primitive reductions of one genuine Heegner translate have a unique rational mark and read the full two-sided CM division ray

**状态：已证明（以文内引用的 sharp higher abc 定理为输入的推论；单列该外部依赖）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-primitive-reductions-of-one-genuine-heegner-translate-have-a-unique-rational-mark-and-read-the-full-two-sided-cm-division-ray.md)。以下保留全部证明正文。

# Primitive reductions of one genuine Heegner translate have a unique rational mark and read the full two-sided CM division ray

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathbf Z[\omega]$. Take a sufficiently large ordinary study prime $p$, $b\ge1$, $N=p^b$ and the actual point $Y_b\in A(L_b)$ of the [integral Stickelberger theorem](../notes/2026-12-13-one-ordinary-integral-stickelberger-numerator-on-the-fixed-elliptic-curve-and-its-exact-division-depth.md). Here $L_b$ is the projective CM division field there, cyclic over $K$ with full ratio character modulo $N$, and Galois over $\mathbf Q$. Fix any two independent original rational points $P,Q$. Put
$$
             t_b=\min\big(b,e_p+\tfrac12\ell\Sha(A/\mathbf Q)[p^\infty]\big),
$$
allowing infinite length. One can choose $u\in\{0,1\}$ so that the fixed point $Z$ and the family $W_{m,l}$ below have the following properties:
$$
         Z=Y_b+[Nu\omega]Q,\qquad
         W_{m,l}=Z+[N](mP+lQ),\qquad m,l\in\mathbf Z.                   \tag{1}
$$

Fix any positive integer $n$ with $v_p(n)=e\ge1$. There is a finite set $S_{p,b,n}$ of rational primes described below. If $q\notin S_{p,b,n}$ is the prime below a place $w$ of $L_b$ at which $[n]W_{m,l}$ reduces to zero for some fixed pair $(m,l)$, then $q$ splits completely in $L_b$ and $w$ is the unique such mark over $q$ for that pair. If the actual reduction has annihilator $(n)\subset\mathcal O$, then $q$ splits completely in
$$
                            K(A[p^{e+t_b}]).                              \tag{2}
$$
In fact both CM coordinates of $\psi(\mathfrak q)$ are one modulo the respective primes above $p$ to exponent $e+t_b$.

For fixed $p,b,n$, there are $\gg_{p,b,n,P,Q}\log X$ different $q\le X$ satisfying this exact annihilator condition for some pair in (1), with formal depth of $[n]W_{m,l}$ exactly one. When $n=N$, a single such primitive mark outside $S_{p,b,N}$ for which $q$ does not split completely in $K(A[p^{2b}])$ proves that the original usual primary is finite. In the infinite case every primitive mark outside the finite exclusions splits in that entire field; in particular $q\equiv1\bmod p^{2b}$. The [primitive Miller shift criterion](../notes/2026-12-13-almost-all-height-in-each-primitive-miller-shift-is-squarefree-and-its-rational-primes-read-the-original-cyclotomic-frobenius-digit.md) used different numbers and allowed all $p-1$ Teichmüller classes modulo $p^{b+1}$ in the infinite case. Formula (2) uses the original elliptic reduction, and retains the two separate CM congruences. The lower count here is for fixed $p,b,n$ and supplies no exception to the full splitting on its own.

## Removing the nonidentity Frobenius stabilizers

Let $G=\operatorname{Gal}(L_b/K)$, $\Gamma=\operatorname{Gal}(L_b/\mathbf Q)$, and work temporarily in $V=A(L_b)\otimes_\mathbf Z\mathbf Q$. This space has a $K$-action. The $\Gamma$-action is semilinear for it and $G$ acts linearly. The [occupied faithful shell with the genuine Stickelberger multiplier](../notes/2026-12-13-every-integral-lift-of-the-fixed-curve-stickelberger-division-has-large-fourier-mass-on-each-genuinely-occupied-conductor-shell.md) gives a faithful character of $G$ with nonzero component of $Y_b$. In particular $Y_b-gY_b$ is nontorsion for every $1\ne g\in G$. Adding the point $[Nu\omega]Q$, which belongs to $A(K)$, preserves these differences.

Among $\sigma\in\Gamma\setminus G$ there is at most one for which $Y_b-\sigma Y_b$ lies in $V^G$. Indeed if $\sigma,\tau$ both have this property, then $\sigma Y_b-\tau Y_b$ is $G$-invariant. Write $\tau=g\sigma$ with $g\in G$. The $G$-average of $\sigma Y_b-g\sigma Y_b$ is zero, so in fact the difference is zero in $V$. As $\sigma Y_b$ still has a faithful character component, $g=1$. For this one possible $\sigma$ we have
$$
                 Z-\sigma Z=Y_b-\sigma Y_b+[Nu(\omega-\bar\omega)]Q.
$$
The coefficient of $u$ is nontorsion. At most one value of $u$ yields zero in $V$. Thus one of $0,1$ makes $Z-\sigma Z$ nontorsion for every nonidentity $\sigma\in\Gamma$. Choosing this $u$, all differences
$$
                    W_{m,l}-\sigma W_{m,l}=Z-\sigma Z                     \tag{3}
$$
are fixed actual points, independently of $m,l$.

Take $S_{p,b,n}$ to include the primes dividing $30np$, the primes ramified in $L_b$, and the rational primes below any denominator of the finitely many nonzero points $[n](Z-\sigma Z)$ for $\sigma\ne1$. At a prime $w$ outside this set where $[n]W_{m,l}$ reduces to zero, its Frobenius over $\mathbf Q$ takes it to another point reducing to zero at $w$. Equation (3) forces this Frobenius to be the identity, proving the full splitting of $q$. If another mark over $q$ also detects the same pair, transport it to $w$ using a nonidentity element of $\Gamma$. Equation (3) again contradicts the choice of $S_{p,b,n}$. This proves uniqueness.

## Two-sided division at the rational prime

The integral Stickelberger calculation gives $\operatorname{ord}(Y_b\bmod [p^b]A(L_b))=p^{b-t_b}$ and $A(L_b)[p]=0$. The latter also follows from the scalar $(-1,-1)$ on the two CM torsion lines. Therefore $Y_b\in[p^{t_b}]A(L_b)$: multiply a congruence $[p^{b-t_b}]Y_b=[p^b]B$ out and use the absence of $p$-power torsion. The corrections in (1) are $N$ times actual $L_b$-points, so the same division holds for every $W_{m,l}$.

At a primitive mark the reduction of $W_{m,l}$ has exact annihilator $(n)$, and all the points in question reduce into $A(\mathbf F_q)$ since the mark is completely split. Its $p$-primary projection in each of the two CM directions has order precisely $p^e$: a smaller order in either direction would make the annihilator strictly larger than $(n)$. A $p^{t_b}$-division in $A(\mathbf F_q)$ supplies points of order $p^{e+t_b}$ in each line, by primary decomposition and the $\mathcal O$-action. Each geometric line is cyclic, so full $A[p^{e+t_b}]$ is rational over $\mathbf F_q$. This proves (2).

## Abundance and one marked prime per pair

Fix all the parameters apart from $(m,l)$. In the square $B/2\le m,l\le B$ take returns to a fixed compact neighborhood of $Z$ at the archimedean places and the finitely many places over $S_{p,b,n}$. The multiples $[\alpha]Z$ for ideal divisors $(\alpha)\mid(n)$ are nontorsion by the faithful component. The neighborhood can therefore keep all their local denominator functions bounded simultaneously. The compact group closure of $[N](\mathbf ZP+\mathbf ZQ)$ gives $\gg B^2$ such returns, by syndeticity of a return neighborhood. Throughout the square the positive definite rational height form and the fixed translate give $\widehat h(W_{m,l})\asymp B^2$.

Use weights $\log Nw/[L_b:\mathbf Q]$. For each such return, Möbius inversion over the fixed ideal divisors of $(n)$ gives the sum of full formal depths at the places of exact annihilator:
$$
   \frac1{[L_b:\mathbf Q]}
     \sum_{\operatorname{Ann}\bar W_{m,l}=(n),\,q\notin S_{p,b,n}}
           d_w([n]W_{m,l})\log Nw
                  = \varphi_K((n))\,\widehat h(W_{m,l})+O(1).
$$
For each ideal divisor $(\alpha)$ the corresponding total denominator is $N(\alpha)\widehat h(W_{m,l})+O(1)$ by the compact bounds and the height formula for the $x$-coordinate. The formal depths of $[\alpha]W_{m,l}$ and $[n]W_{m,l}$ agree on the former's denominator support outside $n$. The [verified three-coordinate estimate](../notes/2026-12-13-a-uniform-two-point-denominator-gcd-bound-on-the-original-cm-curve-from-the-independently-checked-four-term-height-inequality.md) applied over the fixed field to $[n]W_{m,l}$ removes depths at least two at cost $o(\widehat h(W_{m,l}))$. Indeed for every $\eta>0$ they cost at most $O(\eta n^2\widehat h(W_{m,l}))+O_{\eta,A,L_b}(1)$ and $n$ is fixed. The simple-weight sum over the whole square is therefore $\gg B^4$.

At any fixed mark of an occurring $q$, two pairs from the square differ by $(s,t)$ with $[nN](sP+tQ)$ reducing to zero. Each nonzero difference satisfies $\log q\ll s^2+t^2$ by the rational height bound and independence, with constants depending on the fixed parameters. Also $\log q\ll B^2$ whenever $q$ occurs, from the denominator of $[n]W_{m,l}$. Disk packing thus bounds the total weight per mark by $O(B^2)$, and there are at most $[L_b:\mathbf Q]$ marks per rational prime. This proves the distinct-prime count on taking $B$ a sufficiently small constant times $\sqrt{\log X}$.

The count shows that the primitive test probes infinitely many rational primes already at one fixed conductor and prescribed $n$. Producing one failure of full two-sided splitting for infinitely many different study primes remains open.
