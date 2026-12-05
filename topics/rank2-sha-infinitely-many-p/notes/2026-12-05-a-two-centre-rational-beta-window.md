# One rational beta moment for all the split primes in a window

This is a finite-window reduction for the fixed curve $E:y^2=x^3+17$, over $K=\mathbf Q(\omega)$, with the precise logarithmic input of R1139 and R1142. It does not establish a bound on the resulting rational number strong enough to imply finiteness for infinitely many primes.

Write $z=17/y^2$, $\alpha=1-\omega$, and $H=E[\alpha]=\{O,Q,-Q\}$. Here $Q=(0,\sqrt{17})$. At $O$ the function $z$ has a zero of order six, at $\pm Q$ the function $z-1$ has a zero of order three, and its three poles are the nonzero points of $E[2]$, each with order two. Define the fixed rational linear functional on polynomials by
$$
 c\left(\sum_j d_j z^j\right)=\sum_j d_j\frac{(1/6)_j}{(1/2)_j}.
$$
For a finite window $m<p<2m$ of sufficiently large allowed split primes, there is a single $P_m=z(z-1)Q_m$ with integer coefficients and degree at most $\max_p((p-1)/2+1)$ such that the complete old ramified logarithmic sum, in the normalization below, is congruent to $2p\,c(P_m)$ modulo $p^4$ for each such $p$. All coefficients of $Q_m$ can be taken in $[0,\prod_p p^3]$ and $c(P_m)$ can be arranged strictly negative. The local data used for the construction are the individual old unit values and the explicit inverse-character kernel, so one need not know the resulting complete sum in advance.

## The two primitive orbits

Fix one of the chosen $\mathfrak p=(\pi)$ over $p$, put $e=p-1$, and use the formal generator $T$ of R1142; $K_{\mathfrak p}=\mathbf Q_p$. Separately at each $p$, define a function on the nonzero formal kernel by
$$
 \gamma(P)=\frac1e\sum_{a\in\mathbf F_p^\times}\omega_p(a)h([a]P),\qquad h=-y/x .
$$
It satisfies $\gamma([a]P)=\omega_p(a)^{-1}\gamma(P)$ exactly and $v_{\mathfrak p}\gamma(T)=-1/e$. For the latter equality use $h=1/t$ with $t=-x/y$ and $t([a]T)/t(T)\equiv a$ in the residue field. The weighted average has leading residue one.

For $B\in H$ and $0\ne P\in E[\pi]$, set
$$
 F(B,P)=\frac16\sum_{\epsilon\in\mu_6}
 \gamma([\epsilon]P)\log_p\frac{U([\epsilon](B+P))}{U([\epsilon]B)} .
$$
These values are Galois covariant and unchanged by simultaneous $\mu_6$ rotation of the pair. All arguments of the logarithms reduce to one. At $O$ the unit has contact five with one. At both $\pm Q$ its logarithmic derivative vanishes: $D\log U$ is even by the inversion identity and $\sum_{B\in H}D\log U(B)=0$ by the constant $H$-norm; also $D\log U(O)=0$. The ratio at $\pm Q$ consequently has contact at least two with one in an integral local parameter outside finitely many fixed bad primes. In both cases the logarithm is isometric since the valuation of its increment exceeds $1/e$. Every summand of $F$ has positive valuation.

The total over the original kernel is
$$
 \sum_{0\ne P\in E[\pi]}F(O,P)=\gamma(T)\mathscr L_p(U)=:B_p.
$$
On the larger kernel the sum is zero:
$$
 \sum_{B\in H}\sum_{0\ne P\in E[\pi]} F(B,P)=0 .
$$
Indeed the multiplicative $H$-norm of the fixed $U$ is constant, and this kills the entire inner logarithmic sum over $B$ for each $P,\epsilon$ before any estimate.

Put $\xi=z(T)$ and $\upsilon=z(Q+T)$. The two local fields $K_{\mathfrak p}(\xi)$ and $K_{\mathfrak p}(\upsilon)$ are totally ramified of degrees $e/6$ and $e/3$, with uniformizers respectively $\xi$ and $\upsilon-1$. At $O$ this follows from the $\mu_6$-stabilizer and $v(\xi)=6/e$. At $Q$, if $Q$ is rational over $K_{\mathfrak p}$ its stabilizer among the tame automorphisms has order three. If $Q$ lies in the unramified quadratic extension, the Galois group of the compositum with $K_{\mathfrak p}(T)$ is $\Delta\times C_2$, and the stabilizer of $\upsilon$ consists of the six pairs $(\epsilon,\sigma)$ with $\sigma Q=[\epsilon]Q$. The degree is again $e/3$, and $v(\upsilon-1)=3/e$ gives total ramification. The stabilizer description follows because $z$ is the quotient by $\mu_6$ and the prime-to-$p$ and $p$-primary components of a point are unique. By the same invariance, $F(O,T)$ and $F(Q,T)$ lie in the indicated fields. Their positive valuations make them divisible, in their respective integer rings, by $\xi$ and $\upsilon-1$.

The quotients $F(O,T)/(\xi(\xi-1))$ and $F(Q,T)/(\upsilon(\upsilon-1))$ are integral. Each uniformizer generates its ring of integers over $\mathbf Z_p$, so these prescribe elements of the two monogenic orders. The minimal polynomials of $\xi,\upsilon$ reduce to powers of $z,z-1$; their resultant is a unit. Polynomial CRT over $\mathbf Z_p$ gives $Q_{\mathfrak p}\in\mathbf Z_p[z]$ of degree below $e/6+e/3=e/2$ realizing both prescribed quotient values. Thus $P_{\mathfrak p}=z(z-1)Q_{\mathfrak p}$ has degree at most $e/2+1$, vanishes at both centers and has exactly the required individual values throughout both primitive orbits. The orbit based at $-Q$ is obtained from the one based at $Q$ by simultaneous inversion and variation of $P$. Therefore its two complete unweighted traces at $O$, over $E[\pi]$ and $E[\alpha\pi]$, are $B_p$ and $0$ respectively.

## Eliminating the Frobenius angle

For any polynomial $P$ let $c$ be the constant in the normalized Eisenstein principal-part decomposition of $G=P(z)$. All poles are in $E[2]\setminus\{O\}$, and the Laurent expansion at each, in the translated additive parameter $w$, is even. Hence there are no simple-pole terms. Put $Z_k=(-1)^{k-1}D^{k-1}E_1^*/(k-1)!$ for the polar functions of leading term $w^{-k}$. Terms with $k\ge3$ give exact differentials upon multiplication by $\varpi$. The $k=2$ functions $Z_2(w-b)=x(w-b)$ have the same class as $x\varpi$, and the sum of their coefficients vanishes by $\mu_6$-invariance (the coefficients transform by $\epsilon^2$). Consequently $[G\varpi]=c[\varpi]$. In the Weber variable $\varpi$ is a fixed multiple of $z^{1/6-1}(1-z)^{1/3-1}dz$, and
$$
 d(z^{n+1/6}(1-z)^{1/3})
 =\big((n+1/6)z^n-(n+1/2)z^{n+1}\big)
     z^{1/6-1}(1-z)^{1/3-1}dz .
$$
The primitive is a fixed multiple of the meromorphic function $z^n x/y$ on $E$. This computes $c=c(P)$ exactly by induction.

For an endomorphism $\lambda$ coprime to $2$ the distribution relation gives
$$
 (\operatorname{Tr}_{E[\lambda]}G)(O)
 =N\lambda\,c+\sum_{\substack{k\ge2\\ k\ {\rm even}}}\lambda^k
        \sum_{A\in E[2]^*}a_{A,k} Z_k(-\lambda A),
$$
where $a_{A,k}$ denotes the coefficient of $w^{-k}$ at $A$. The relation follows by summing $E_1^*$ over the kernel, or by its lattice definition, and differentiating. It holds over $K$ after grouping the three points. Since the input is a polynomial, this linear identity also holds for coefficients in $K_\mathfrak p$.

For the effective local polynomial $P_{\mathfrak p}$ the pole order $d$ is at most $p+1$. At a two-torsion section take an integral local parameter $u$ over an unramified extension and integrate the invariant differential to obtain $w=u\cdot v(u)$ with $v(0)$ a unit. The coefficient
$$
 a_{A,k}=\operatorname{Res}_A(w^{k-1}P_{\mathfrak p}(z)\varpi)
$$
is integral for $k\ge4$: only the coefficients of $w/u$ through degree $d-k\le p-3$ are needed, and their denominators divide integers at most $p-2$. The values $Z_k(-\lambda A)$ are integral for $k\le p$ (differentiate $x$ in the good integral model and divide by $(k-1)!$); for $k=p+1$ the possible denominator has $p$-valuation one. Thus every even $k\ge4$ term vanishes modulo $\pi^4$ for $\lambda=\pi,\alpha\pi$.

The action of $\alpha$ on $E[2]$ is multiplication by $\omega^2$ since $1-\omega\equiv\omega^2\bmod 2$; also $(\alpha/\omega^2)^2=-3$. Homogeneity gives $Z_2([\omega^2]A)=(\omega^2)^{-2} Z_2(A)$. Write $S=\sum_A a_{A,2}Z_2(-\pi A)$. The two exact source traces now imply
$$
 B_p\equiv p\,c(P_{\mathfrak p})+\pi^2 S,\qquad
 0\equiv 3p\,c(P_{\mathfrak p})-3\pi^2 S
 \pmod{\pi^4}.
$$
Adding one third of the second congruence gives $B_p\equiv2p\,c(P_{\mathfrak p})\bmod p^4$.

## One common rational number and its cost

Every beta coefficient $(1/6)_j/(1/2)_j$ belongs to $\mathbf Z_p$ for every $j$ at every split $p>3$. For each $p^k$, the first nonnegative solution index in the numerator products satisfies $i=(p^k-1)/6$, earlier than the first denominator index $(p^k-1)/2$; counts over every initial segment give the assertion. Thus it suffices to match all coefficients of $Q_{\mathfrak p}$ modulo $p^3$. Ordinary integer CRT over the whole window, with the shorter local polynomials padded by zeros, gives $Q_m$ and the stated common scalar. If one also uses $P_m$ in the unweighted traces, its difference from $P_{\mathfrak p}$ is $p^3$ times an integral polynomial. On each of the relevant kernels all its Weber arguments are integral, and all $p$ points above a given $B$ have the same reduction. The complete sum reduces to zero in the residue field; it lies in $K_{\mathfrak p}$ after summing by Galois stability. This supplies the additional factor $p$.

Choose nonnegative CRT representatives of $Q_m$ and, if they are all zero, add the product modulus to its constant term. Then
$$
 c(P_m)=\frac{1}{\mathrm B(1/6,1/3)}
 \int_0^1 z(z-1)Q_m(z)z^{-5/6}(1-z)^{-2/3}\,dz<0.
$$
By R1142 the original sufficient test is $v_{\mathfrak p}B_p<4$, now equivalently $v_p c(P_m)<3$. This holds at each prime separately as an equivalence of tests. The cost of the coefficient CRT alone has logarithm $3\sum_p\log p$, while failure at every prime in the window would require precisely the same prime product to divide the numerator of $c(P_m)$. The sign can be imposed even for source data giving zero in all the tested residues. It provides no surplus against that cost.

## Denominators of the actual common origin germ

Use the additive parameter $w(t)=\log_E(t)$ for $\varpi$, and put
$
 A(t)=\frac16\sum_{\epsilon\in\mu_6}\epsilon^{-1}\log U([\epsilon]t),
 \qquad F(z)=A(t)/w(t)=\sum_{j\ge0} f_j z^j .
$
The expression is taken first as a formal series with zero integration constant in $A$. By R1139, $dA=Mg\varpi$ with $Mg$ rational over $\mathbf Q$ and $g(O)=0$. The weight of $A$ is one, so its order in $t$ is at least seven. The quotient by $w$ is invariant under $\mu_6$, giving the displayed rational coefficients in the Weber variable. This is the quotient by the **elliptic logarithm**, distinct from a numerator integral divided by a fixed rational function.

It is genuinely the common initial origin germ in the interpolation above. The formal height-one group admits the scalar actions $[\omega_p(a)]$ over $\mathbf Z_p$ at a good split prime, obtained by the continuous integer multiplication action in each Taylor coefficient. On the first layer these actions equal $[a]$. Normalize the inverse-character kernel by the displayed $1/e$, and in its formal expansion replace $[a]$ by $[\omega_p(a)]$. In the $w$ parameter the sum keeps from $h$ only its terms of exponents $-1\bmod e$. The first term is $1/w$, and the next possible exponent is $e-1$. Multiplication by $A$ and division by $z(z-1)$ therefore preserve the coefficients of $F(z)/(z(z-1))$ through exponent $e/6-1$. These coefficients are integral at this $p$. In passing to the primitive integer order modulo $p$, the order relation is $z^{e/6}=0$. For the unit logarithm this reduction is legitimate even for its tail: in $\log U=\sum_{j\ge1}(-1)^{j+1}(U-1)^j/j$, any $j$ divisible by $p$ contributes at valuation at least $5j/e-v_p(j)$ before multiplication by the kernel and division by $z(z-1)$. The latter operations lose only $7/e$, so these terms have valuation greater than one for all sufficiently large $p$. The other terms have integral series, as does the inverse kernel after multiplication by $t$. This proves the common residue assertion on the origin window; it makes no uniform denominator assertion for the rational coefficients $f_j$.

In fact, writing $D_J$ for the least positive common denominator of $f_0,\dots,f_J$, one has
$
 v_p(D_J)=\frac{6J}{p-1}+O_p(1)
 \quad\text{for every fixed sufficiently large split }p,\qquad
 \lim_{J\to\infty}\frac{\log D_J}{J}=+\infty .
$
Here $p$ is held fixed before $J$ grows in the first assertion.

To prove it, on the open $p$-adic formal disk the integral model makes $U(t)-1$ topologically nilpotent at every point. Thus the logarithms defining $A(t)$ converge on every strictly smaller closed disk. The zeros of $w$ there are precisely the formal $p$-power torsion points: multiplication by sufficiently large powers of $p$ takes each point into a disk on which the logarithm is injective, and $w([p]t)=p\,w(t)$. Every zero is simple since $dw=\varpi$ never vanishes. For good split ordinary reduction the points of exact formal level $p^a$ have $v_p(t)=1/(p^{a-1}(p-1))$, by the height-one formal multiplication equation, equivalently by the integral multiplicative formal trivialization over the completed maximal unramified extension. In particular there is a strict gap between the first and second nonzero levels.

The first-level poles do persist for the actual numerator. If $A(T)=0$, all $A([a]T)$ are zero by Galois covariance of $A$ and the transitive tame action. But reindexing its defining $\mu_6$ sum gives
$
 \sum_{a\ne0}\omega_p(a)^{-1}A([a]T)=\mathscr L_p(U)\ne0
$
by the nonvanishing part of R1142. Thus $A$ is nonzero at every first-level point. A high finite valuation of the specified complete character sum leaves this reasoning intact. The map to $z$ identifies precisely the six unit multiples, is unramified at nonzero points in this annulus and satisfies $v_p(z)=6v_p(t)$. Indeed $[\epsilon]t=\epsilon t$ and $z$ equals a fixed $p$-unit times $t^6$ times an invertible power series in $t^6$; at good $p$ it is an analytic coordinate on the quotient formal disk. Hence $F$ has $n=e/6$ actual simple poles $\xi_1,\ldots,\xi_n$ of valuation $1/n$ on its first polar circle, and no others up to a strictly larger radius.

Choose a closed disk of radius $R$ strictly between the first and second circles, passing to a finite extension for the radius when necessary. Subtract the principal parts $d_i/(1-z/\xi_i)$ at its $n$ poles. The remainder is analytic on that disk, so its $j$th coefficient has absolute value at most $C_pR^{-j}$. The polar part has coefficients $r_j=\sum_i d_i\xi_i^{-j}$, where every $d_i$ is nonzero. The upper bound $|r_j|_p\le C'_p|\xi_1|_p^{-j}$ is immediate. For every $J\ge n-1$, the vector $(r_{J-h})_{0\le h<n}$ is the fixed Vandermonde matrix $(\xi_i^h)_{h,i}$ applied to $(d_i\xi_i^{-J})_i$. Its inverse has finite norm for this fixed $p$, giving
$
 \max_{0\le h<n}|r_{J-h}|_p\ge c_p|\xi_1|_p^{-J}
$
with $c_p>0$. The analytic remainder is strictly smaller for all sufficiently large $J$. Taking the maximum of the actual coefficients through $J$ proves the asserted formula for $v_p(D_J)$. Applying it to each member of an arbitrary fixed finite set of split primes, then enlarging the set, proves the limit since $\sum_{p\equiv1(6)}\log(p)/(p-1)$ diverges by the prime number theorem in this fixed progression. Division by $z(z-1)$, with the removable origin zero canceled, preserves all these first-level poles and the same conclusion. Thus the raw rational common prefix does not provide a linear total denominator bound as its length grows.

## Sources

- [R1139, the fixed rational unit and its norm identities](../results/R1139-one-fixed-rational-elliptic-unit-has-the-original-cls-derivative.md).
- [R1142, the original ramified logarithm and the fourth-digit comparison](../results/R1142-the-original-fourth-digit-is-a-ramified-elliptic-unit-logarithm.md).
- [A fixed-field Hecke trace for the complete original fourth digit](2026-12-05-a-fixed-field-hecke-trace-for-the-original-fourth-digit.md).
- [Fixed torsion support for the whole-window Hecke trace](2026-12-05-fixed-torsion-support-for-the-full-window-hecke-trace.md), for the general Riemann–Roch and fixed-pole formulation.
