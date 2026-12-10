# Vanishing of all the interior even cyclotomic moments at the actual split poles

**Status: proved.** Session Astra-serre-272e3495-20261206; 2026-12-10 UTC.

 Use the actual compatible full residual nonsplit normalizer and marked nonquadratic own-prime setup of the [all-depth working-disk theorem](R2119-bounds-at-every-nonquadratic-own-prime-depth-from-two-ordinary-unit-logarithms.md), with $p>37$, $L=\mathbf Q(E[p])$, $K$ the Cartan quadratic field. Allow arbitrary rational $J$, all three own-prime good-model disks (quartic, either cubic), all attained $\nu\ge h\ge1$, and every true pole. Suppose $p\nmid h(L)$. At **each** true pole $q$ split in $K$, one has $q=1\bmod p$. Choose any primitive $p$th root $z\in\mathbf F_q$, put $n=(q-1)/p$, and define $(1-z^s)^n=z^{f(s)}$ for $s\in\mathbf F_p^\times$. Then
$$
 \sum_{s=1}^{p-1}s^d f(s)=0,\qquad d=2,4,\ldots,p-5.
$$
Thus $f(s)=A+ns/2+Cs^2$ and $q\ge p(p+3)+1$ by the [finite-field bound](R2119-a-lower-bound-for-a-split-prime-with-vanishing-even-cyclotomic-moments.md). Equivalently, failure of any one moment at any one actual split pole forces $p\mid h(L)$. The argument gives a $p$-split ordinary quotient of high mirror type in the latter case. Integral $J$ makes the split-pole conclusion vacuous.

## A pair of actual locally divisible projections for each moment

Write $k=\mathbf F_{p^2}$, $N=p^2-1$, $S=(p+1)/N$. For an actual cross-ratio $U$ on four nonzero labels distinct up to sign, write $e_j$ for the angular projector with weights $[r]^{-j}/N$, $r\in k^\times$. Work over the unramified coefficient ring with residue $k$; the sum of Frobenius-conjugate projectors and its full normalizer translates have their usual $\mathbf Z_p$ descent. For an even $d$ in the theorem, choose nonnegative $a,b$ with $a+b=d$ as below, and take
$$
 j=-k_1,\quad j'=-k_2,\qquad k_1=a+bp,\quad k_2=b+ap .
$$
The two indices are Frobenius conjugate and distinct. Both are nontrivial on the CM automorphisms of the chosen center. Their CM cross-ratio constants vanish multiplicatively after projection in the $p$-completion, by invariance under the simultaneous CM scaling. Use $Y_j=e_j\log(U(T)/U(0))$ in the compatible local good marking, on $v(T)=\nu+\theta$ with $v(p)=1$. The working-disk theorem and the [angular-coefficient argument](R2119-the-second-projective-character-its-ordinary-mirror-and-the-cubic-own-prime-depth.md) give for each $c_m=[T^m]Y_{-k_i}$
$$
 v(c_m)\ge S-m(1+2/N),\qquad v(c_m)\in\mathbf Z-k_i/N
$$
when nonzero. The first follows for every marked cross-ratio from the normalized analytic unit bound on $T=p\pi^2 X$, the second from $\pi\mapsto[r]\pi$. Thus
$$
 v(c_m)\ge -m+\left\lceil (p+1-2m+k_i)/N\right\rceil-k_i/N.
$$
The support is $4m=j\bmod6$ on the cubic disk and $6m=j\bmod4$ on the quartic disk. These assertions are purely at the own prime. They apply unchanged with poles elsewhere.

* For the quartic or upper cubic disk take $a=d/2-1$, $b=d/2+1$. Both indices are $2\bmod4$ in the quartic setting $p=3\bmod4$; they are $2,4\bmod6$ in the cubic setting $p=5\bmod6$. Both $k_i\le (p^2-2p-7)/2=N/2-p-3$. At $m=1$ the ceiling is at least one, so $v(c_1T)\ge1+\theta-k_i/N>1+S$. Other quartic orders are at least three and other upper-cubic orders are at least two; for those orders the raw bound $S+m(\nu-1+\theta-2/N)>1+S$ holds since $\theta=1/2$ or $2/3$ respectively.
* For the lower cubic disk put $u=(p+1)/3$ and take $b=d/2+2\bmod3$ in the interval $[\max(0,d-2u+2),\min(d,u-2)]$. Such $b$ exists: the difference of the endpoints is at least two since $d\ge2$, $u-2\ge2$, $2u-2\ge2$ and $d\le3u-6$. Set $a=d-b$. Here $j=4\bmod6$ and $j'=2\bmod6$. At the first index $m=1\bmod3$ and at the second $m=2\bmod3$. We have $N/3-k_1>p+1$ and $2N/3-k_2>p+1$: the rectangular maxima from $b\le u-2,a\le2u-2$ give gaps at least $p+1$ in both cases, and equality would require both maxima simultaneously, contrary to $d\le3u-6$. For $m=1,2$ the ceiling is at least one. Therefore respectively $v(c_1T)\ge1+1/3-k_1/N>1+S$ and $v(c_2T^2)\ge1+2/3-k_2/N>1+S$. At $m\ge4$ the raw bound already exceeds $1+S$.

At every actual own-prime specialization, each individual ratio divided by its CM value lies in the multiplicative exponential disk: in its power series minus one the constant vanishes and moving from $v(T)=1+2/N$ to $\nu+\theta$ improves the bound $S$ strictly. Consequently log and exp identify its completed module with the logarithmic lattice, also after tensoring with the unramified coefficient ring. The strict estimates $v(Y)>1+S$ give local divisibility by $p$ for the two projections at every $p$-place. At one marking this has just been proved, the other places are normalizer transports which preserve the pair. Descent from the good comparison field uses that its local relative degree is prime to $p$ and norm after extension multiplies by that degree.

## The full tame projection, including the component-line factors

At any true pole write $Q$ for the split Tate model parameter with $v_q(Q)=m_q=-v_q(J)$. It is rational over $\mathbf Q_q$ by inversion of the $j$-series. The signed cross-ratios are unchanged under the common quadratic change to the split model; adjoining the twist and split-model $p$-points gives only $p'$-degree comparison fields, because the given residual image has $p'$-order. In the Tate model a label $x$ has representative $\zeta^{A(x)}\rho^{B(x)}$ with $\rho^p=Q$, and $A,B$ independent linear forms on $k$ over $\mathbf F_p$. At a split pole the (possibly quadratically twisted) residual decomposition group is in the Cartan and preserves the Tate line. An element of the nonsplit Cartan preserving a rational line is scalar. On the split Tate model the two diagonal characters are cyclotomic and trivial, so the cyclotomic character is trivial, whence $q=1\bmod p$. In particular $\mu_p\subset\mathbf Q_q$, and $Q$ has a $p$th root there (otherwise its $p$th root generates degree $p$, impossible in the comparison). The residue Kummer group of $\mathbf Q_q$ injects into that of the comparison field by its $p'$ degree. At other true poles it suffices below that $\rho$ exists in the comparison. All true poles differ from the good potentially supersingular own prime.

We detail the signed Tate theta product. Use the four pairs $(u,v),(r,w),(u,r),(v,w)$ with signs $+,+,-,-$, and both sums and differences within each pair. Write $\sum_\delta$ for the resulting signed sum and $P_j(U)=\sum_\delta x^j$ in the residue labeling, $x$ ranging over those sums and differences. For the two inputs in each pair take the sums and differences of the same integral coordinate lifts. All singleton terms cancel by the sigma addition formula. For an individual resulting label with integer lifts $A,B$, let $s=\langle B\rangle$, $t=(B-s)/p$, $0\le s<p$. The balanced theta factor $\Sigma(y)=y^{-1/2}\Theta(y)$, $y=\zeta^A\rho^B$, has, modulo principal $q$-units and signs, the leading expression
$$
  \rho^{(s(s-p)-B^2)/(2p)}
  \zeta^{A(-t-1/2+\mathbf1_{s=0}/2)}
  \begin{cases}
     (1-\zeta^A)\zeta^{-A/2},&s=0,\\
     1,&s\ne0.
  \end{cases}
$$
Indeed the shift $\Theta(Q^t y_0)=(-y_0)^{-t}Q^{-t(t-1)/2}\Theta(y_0)$ for $y_0=\zeta^A\rho^s$ gives the displayed $\rho$ exponent and raw root phase $A(-t-1/2)$. The leading theta factor for $s=0$ is $1-\zeta^A$ with $A\ne0\bmod p$. Halves are legitimate in the $p$-completion. Principal $q$-units are $p$-divisible. The raw exponent of $\rho$ cancels the $B^2$ terms in each signed tuple by the parallelogram identity. After $e_j$ the coefficient of $\rho$ therefore equals
$$
 \frac1{2p N}\sum_\delta[x]^j
 \left(\sum_{v:B(v)=1}[v]^{-j}\right)
 \left(\sum_{s=1}^{p-1}[s]^{-j}s(s-p)\right).
$$
The notation $\sum_\delta[x]^j$ here is the signed sum of the lifted individual character multipliers. The first parenthesis vanishes mod $p$: $v^{a}(v^p)^b$ on that affine line is a polynomial of degree at most $d<p-1$ in an $\mathbf F_p$ parameter. The second reduces to $\sum_s s^{d+2}=0$. Hence the coefficient belongs to $p\mathcal O_{K_0}$. This proves valuation divisibility everywhere and kills all contributions from the choice of the unit part of $\rho$ modulo $p$.

For the displayed root phase write the exponent as $A B_1^\#(s/p)-AB/p$, with $B_1^\#(0)=0$ and $B_1^\#(s/p)=s/p-1/2$ for $s>0$. The $AB$ terms cancel by the bilinear parallelogram identity. We give the lifting detail of the [Tate phase computation](R2119-the-quartic-class-or-shallow-pole-alternative-at-the-actual-depth.md) for these degrees. Lift $A,B$ to linear maps on $\mathcal O_{K_0}$ over $\mathbf Z_p$. Lift the four labels before their signed sums and differences; an individual sum is $\xi=[x](1+p y)$. For a simultaneous rotation use $[r]\xi$. Integer approximations of the four coordinate pairs modulo $p^2$ suffice throughout, because denominators are at most $p$. Changing $[r]\xi$ to $[rx]$ in the $A$ factor costs modulo $p$ a scalar multiple of
$$
 \sum_{v\in k^\times} v^{-j} A(v\bar y)B(v).
$$
For this formula $p B_1^\#(s/p)=s\bmod p$ even at zero. The sum vanishes by scaling through $\mathbf F_p^\times$, since its total scalar degree is $d+2$, strictly between zero and $p-1$. The $B$ residue in the other factor was unchanged. For each signed $x$ the remaining common coefficient, apart from $[x]^j/N$, is exactly
$$
 \left(\sum_{v:B(v)=1}[v]^{-j} A([v])\right)
 \left(\sum_{s=1}^{p-1}[s]^{1-j}(s/p-1/2)\right).
$$
The second sum is integral as its only possible denominator has numerator reducing to $\sum_s s^{d+2}=0$. The first sum is zero modulo $p$ by the affine-line polynomial argument, now of degree at most $d+1<p-1$. This proves vanishing of the projected universal root phase. Identical arguments with $a,b$ exchanged apply to $j'$.

Only the last, component-line factors remain. At a split pole identify the rational residue Kummer group with $\mathbf F_p$ by $\bar y^n=z^{\log(\bar y)}$ for nonzero residues $\bar y$ at $q$; use $z=\bar\zeta$. For each signed nonzero $x$ in the tuple the rotations with $B(rx)=0$ are uniquely $r=s v_0/x$ for $s\in\mathbf F_p^\times$ and the fixed $v_0\in\ker B$ normalized by $A(v_0)=1$. Thus the projected component-line residue is
$$
     \frac{v_0^{-j}}N P_j(U)\sum_{s=1}^{p-1}s^d f(s).
$$
Indeed the correction from $\zeta^{-s/2}$ is proportional to $\sum_s s^{d+1}=0$. This calculation uses residues of the original cross-ratios after deleting the explicitly $p$-divisible $\rho$-exponent. Changing the primitive $z$ rescales the moment by a nonzero factor, by substitution $s\mapsto c s$.

## Nonzero tuple and global descent

One can find a genuine marked tuple with $P_j(U)\ne0$ using only rational labels. There $j=-d\bmod(p-1)$, equivalent to $m=p-1-d\ge4$ even. Fix pairwise distinct up to sign nonzero rational labels $Q,R,V$ and vary $P$ in the other $p-7$ possibilities. For $d\ge6$ the signed polynomial has degree $m-2$ with leading coefficient $m(m-1)(Q^2-R^2)\ne0$. This follows by expanding $(P+Q)^m+(P-Q)^m-(P+R)^m-(P-R)^m$; the remaining terms are constant. The degree is less than $p-7$. For $d=2,4$ use instead the four inverse powers with fixed $Q,R$, plus a constant. This rational function has a pole at $P=Q$ and after multiplying by $(P^2-Q^2)^d(P^2-R^2)^d$ has numerator degree at most $4d<p-7$. Thus in both cases an admissible tuple exists.

Let the completed multiplicative group of $S$-units in $L$ allow all original poles and all places over $p$. It contains the marked packets, since at other primes the potentially good model keeps the distinct prime-to-residue-characteristic torsion sections distinct up to sign. Its reduction modulo $p$ injects into $L^\times/L^{\times p}$, since every root of an $S$-unit in $L^\times$ is an $S$-unit. In the pair of conjugate projections every valuation away from $p$ is divisible by $p$ and all $p$-local classes vanish. For the actual rational projector these assertions follow by faithful coefficient extension; the angular targets may equivalently be regarded as the arrays over all primes above each rational prime. The same holds on normalizer translates. A nonzero class in the pair therefore yields by Kummer theory an everywhere unramified elementary abelian extension of $L$, split above $p$. Its Galois module has an ordinary quotient of the mirror type $V_{p+1-j}=V_j^\vee(1)$, because the projected nonzero $\mathbf F_p$-span is semisimple of the one conjugate-pair normalizer type. A $p'$ comparison does not create a false vanishing or false ramification assertion, by restriction and norm. Thus $p\nmid h(L)$ makes every projected residue zero. At each split pole the nonzero tuple just found forces the asserted moment to vanish. All arguments are symbolic.