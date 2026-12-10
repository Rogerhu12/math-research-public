# Many trace planes and the class-number divisor in the whole enhanced product

**Proved.** Let $E/\mathbf Q$ be non-CM and $K$ any actual nonsplit Cartan quotient field of discriminant $-D$ and ordinary class number $h>1$. Use **all** the exceptional primes $p>37$ of this curve with this quotient, or any nonempty subset. Let $h_p$ be attained depths, $N$ the gcd of the pole orders of $j(E)$ (zero for integral $j$), and put
$$
 P_0=\prod p^{h_p},\quad P=\prod p^{k_p},\qquad
 k_p=\max\{h_p,\min(2h_p,v_p(N))\},\quad v_p(0)=\infty .
$$
For every $\epsilon>0$ we have the effective estimate
$$
                        hP\ll_\epsilon D^{1+\epsilon}.                    \tag{1}
$$
Consequently
$$
       P\ll_\epsilon D^{1/2+\epsilon},\qquad
       P_0\ll_\epsilon D^{1/4+\epsilon}\quad\text{if }P_0^2\mid N.          \tag{2}
$$
The second bound includes integral $j$. Neither bound on $P$ assumes integrality. The constants in (2) need not be effective: use C. L. Siegel, [*Über die Classenzahl quadratischer Zahlkörper*, Acta Arith. 1 (1935), 83–86](https://doi.org/10.4064/aa-1-1-83-86), the class-number lower bound $h\gg_\delta D^{1/2-\delta}$ for every $\delta>0$, with smaller exponents in (1). There is no hypothesis about the residue classes of the coefficients or about other fields of the same curve.

We use [R2118, effective same-class primes](R2118-effective-same-class-primes-and-all-original-Cartan-depths.md), abbreviated SC, and [the trace-plane theorem](R2119-a-trace-plane-and-a-near-linear-discriminant-bound-for-every-nonprincipal-rotation-field.md), abbreviated TP. The point is to count the **classes represented by the dual norms** in TP, and to make the sample in each class large enough to choose the same rows at all coefficient primes.

## Enlarging the sample

Set $H=\log(2D)$, and fix $0<\delta<1/20$ to be chosen in terms of $\epsilon$. SC (D) already gives $P\ll D^{24}H^{144}$. Thus the simultaneous number of colors
$$
                         12^{\omega(P)}\le D^\delta                        \tag{3}
$$
for effectively sufficiently large $D$: a product of $s$ distinct primes is at least $s!$. We work above effective thresholds throughout, using SC (D) for the bounded range. Put
$$
            X=D^{1+6\delta},\qquad y=hH D^{2\delta},\qquad L=\pi h/\sqrt D.
$$
We first treat $h\ge H^3$. It suffices to suppose
$$
                         P>D^{1+2\delta}/h.                              \tag{4}
$$
In particular $P_0\ge\sqrt P>D^{1/2+\delta}/\sqrt h$.

For an ordinary class $C$ and dyadic interval $(T,2T]$ starting at $T=2^j y$, $j\ge0$, truncated at $X$, let $t_{C,T}$ count distinct split rational primes there, **not poles**, with at least one prime ideal in $C$. We claim that $\gg_\delta h/H^3$ different nonprincipal classes admit an interval such that
$$
                 t_{C,T}\ge D^{2\delta},\qquad
                 T/t_{C,T}\le\sqrt D H^3.                               \tag{5}
$$
Only one interval per retained class will be needed, and they need not coincide.

Let $A(W)$ count integral ideals of norm at most $W$. SC (2) gives $A(W)=LW+O(h+\sqrt{WhH})$ and $A(W)\ll WH$ for $1\le W\le X$. The identity and error estimates SC (4)–(10) with our enlarged $X,y$ give
$$
 \sum_{\substack{y<N\mathfrak q\le X\\
        \mathfrak q\ {\rm split,\ nonprincipal}}}
        (\log N\mathfrak q) A(X/N\mathfrak q)
        \ \ge\ LX(\log X-2\log y-O(1))\gg_\delta LXH.                    \tag{6}
$$
To detail the change of parameters, $\log X\asymp H$ and $h\ll\sqrt D H$, so $\log X-2\log y\ge 2\delta\log D-4\log H-O(1)$. The total logarithm of norms is $LX\log X+O(LX)$ by summation by parts. Terms of norm power $\le y$ have main term at most $LX(2\log y+O(1))$ by the rational Mertens estimate; their error $(hy+\sqrt{XhyH})O(H)$ divided by $LX$ is $O(D^{-4\delta}H^3+D^{-2\delta}H^2)$. The bounds for higher rational prime powers (including inert primes), ramified primes and principal split primes in SC (8)–(10), divided by $LX$, only decrease up to absolute factors when $X,y$ increase: the terms are constant in $X$ or contain $X^{-1/2}$ or $X^{-1}$, with logarithms $O(H)$ and $y$ only in denominators. In particular the principal term uses $H^3/h\le1$.

Removal of the split poles costs $O(XH^3/P_0)$. In fact each satisfies $q\equiv1\bmod P_0$ by the split Tate line at every attained level (SC §4). The reciprocal sum even over integers $1+nP_0\le X$ with $n\ge1$ is $O(H/P_0)$. Using $A(X/q)\ll XH/q$ proves the stated cost, which divided by $LX$ is $O(\sqrt D H^3/(hP_0))=o(1)$ by (4). This is a global subtraction before any class is chosen.

For the intervals failing (5) use $t_{C,T}\le D^{2\delta}+T/(\sqrt D H^3)$. The first summand, with $A(W)\ll LW+h+\sqrt{WhH}$, contributes over all classes and dyadic intervals
$$
 \ll hH D^{2\delta}\left(\frac{LX}{y}+hH+\sqrt{\frac{XhH}{y}}\right)
 \ll LX.                                                              \tag{7}
$$
Indeed the three ratios to $LX$ are $O(1)$, $O(D^{-4\delta}H^3)$ and $O(D^{-2\delta}H)$ respectively. For the second summand use $A(X/q)\ll XH/T$, at most two orientations per rational prime and $O(H)$ intervals; the contribution is $O(hX/\sqrt D)=O(LX)$. Thus a mass $\gg_\delta LXH$ still satisfies (5). In a retained interval SC (3) bounds the count per class by $O(1+T/\sqrt D)=O(T/\sqrt D)$, since the count is at least $D^{2\delta}$. Therefore one class over **all** its retained intervals contributes $O(XH^3/\sqrt D)$. Comparison gives even $\gg_\delta h/H^2$ classes, proving the claim.

## From a class to a norm in that same class

For each of these classes choose one interval in (5), one orientation in $C$ per rational prime, and one degree-one good-model lift with its integral Hasse trace $a_i$ per oriented prime as in SC §4. Put $\mathfrak b$ in $C^{-1}$, integral of norm $B$ prime to $P$ (the conjugate of one of the selected split ideals works), $\mathfrak b\mathfrak q_i=(\gamma_i)$, $z_i=\gamma_i/\sqrt B$ in the lattice $\Lambda=\mathfrak b/\sqrt B$. For each $p$ the ratios of enhanced scalars relative to a base row, divided by $\gamma_i/\gamma_0$, are twelfth roots of unity by SC §4. By (3) select a common color in the product of these sets, obtaining
$$
       m\ge t_{C,T} D^{-\delta}\ge D^\delta,\qquad
       T/m\le\sqrt D H^3 D^\delta .                                     \tag{8}
$$
All coordinate statements use the same orientation of the ideals; the coefficient embeddings may of course depend on $p$.

In an integral basis of $\Lambda$ let $u_i$ be the coordinates, $G$ twice the Gram matrix, $Q(u)=u^tGu/2$, so $Q(u_i)=q_i$ and $\det G=D$. By TP (4), at every coefficient prime the traces are given on these rows by a linear form $l_p$ modulo $p^{k_p}$, with $l_p^t G^{-1}l_p=2$ there. If the rows $(z_i,a_i)$ have rank three, TP (5), before its last parameter substitution, gives
$$
                P\ll\frac{T^{3/2}}{m\sqrt D}
                   \ll\sqrt D H^3 D^{4\delta}.                         \tag{9}
$$
This already gives $hP\ll D^{1+4\delta}H^4$ since $h\ll\sqrt D H$. Thus we may assume that in every selected class the rows have rank two. They cannot have smaller rank, since two distinct prime norms have nonsquare ratio.

Write the graph as $a_i=l^t u_i$ with rational coefficients, and $r$ for the index of the projected row lattice. By TP (6)–(7), $v=rl\in\mathbf Z^2$ and
$$
 r\ll H^3D^\delta,\qquad
 v^t\operatorname{adj}(G)v\ll D^{1+2\delta}H^6,\qquad
 v\equiv r l_p\pmod {p^{k_p}}.
$$
These follow by the area estimate in the graph plane, then evaluating on $r$ times each coordinate basis vector. In particular
$$
 n=\tfrac12 v^t\operatorname{adj}(G)v=Q(v_2,-v_1)
         \equiv Dr^2\pmod P.                                           \tag{10}
$$
The second equality is the binary adjugate identity. Crucially, this is a norm represented by the original integral quadratic form, not just a small integer satisfying a congruence. If $n=0$, then $P\mid r^2$ because $(P,D)=1$, already sufficient. Otherwise take $\alpha\in\mathfrak b$ with coordinates $(v_2,-v_1)$ in the basis before scaling. The ideal $(\alpha)\mathfrak b^{-1}$ is integral of norm $n$ and class $C$.

## Counting the possible classes

By (10) all the classes in (5) are represented among the ideals of norms
$$
 n=Dr^2+jP>0,\qquad 1\le r\ll H^3D^\delta,\qquad
                  |j|\ll D^{1+2\delta}H^6/P .                          \tag{11}
$$
The number of ideals of norm $n$ is at most $\tau(n)\ll_\delta D^\delta$ in this range, by prime factorization and the elementary effective divisor bound. This multiplicity estimate does not require $n$ prime to $D$, nor need the sampled split ideals be different across classes.

In (11) we can omit $j=0$: this is exactly the norm-two slope excluded in TP (7) and the paragraph following it. Explicitly, if $n=Dr^2$, then $l^tG^{-1}l=2$, so the Euclidean norm of the graph functional is two. Thus $a_i=2\operatorname{Re}(\lambda z_i)$ with $|\lambda|=1$, and each $\lambda z_i$ is an integral Weil root of norm $q_i$. Two of them, one conjugated, give $z_i\bar z_j\in K$ nonreal by their unequal ideal valuations. The two imaginary quadratic Weil fields therefore have $K$ in their compositum, forcing one of them to be $K$ (the third quadratic field, when present, is real). Its root of prime norm contradicts nonprincipality.

It follows that
$$
 \frac{h}{H^3}\ll_\delta
      (H^3D^\delta)\frac{D^{1+2\delta}H^6}{P}D^\delta,\qquad
             hP\ll_\delta D^{1+4\delta}H^{12}.                          \tag{12}
$$
This is where working in many classes at once pays the factor $h$.

## Small class numbers and conclusion

For $1<h<H^3$ use SC (B) in any nonprincipal class with $T=DH^6$ and $t\gg\sqrt D H^6/(\log(2H))^2$ primes up to $T$. If at least half are poles then two differ by $O(T/t)$, so $P\le P_0^2\ll (T/t)^2\ll D(\log(2H))^4$. Otherwise delete poles and again choose one simultaneous color, retaining $m\ge t/(2D^\delta)$. Now
$$
         T/m\ll\sqrt D\,D^\delta(\log(2H))^2 .
$$
In rank three use the first inequality of (9). In rank two TP (6)–(7) gives $P\ll(T/m)^2$, including the nonzero condition proved above. Thus $hP\ll D^{1+2\delta}H^{12}$ suffices throughout this range.

Taking, for example, $\delta=\min(\epsilon/10,1/40)$ and absorbing fixed logarithms proves (1). The realized quadratic discriminant is allowed to grow. No bound independent of $D$ follows from this argument.
