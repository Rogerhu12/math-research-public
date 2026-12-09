# R1470 — 二次序导子与两原对数的算术Frobenius检测

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-a-quadratic-order-and-an-absolute-frobenius-test-for-the-two-hamilton-logarithms.md)。以下保留全部证明正文。

# A quadratic order and an absolute Frobenius test for the two Hamilton logarithms

Let $K=\mathbf Q(\delta)$ with $\delta^2=-3$ and $\omega=(-1+\delta)/2$. Use the Hamilton vector for $E_{225},E_{400}$ in the transfer of $E_{300}$, its fixed integral coefficient $w=(f-\bar f)/(2\delta)$, and all twenty-four generators of each primitive right ideal. At $(N,30)=1$ write
$$
 F_N(T)=\prod_{q=x+by\in\mathcal P(N)}
       \left(\frac{xT-2\bar y}{yT+\bar x}\right)^{w((q^{-1})^{\rm old})},
 \qquad \bar F_N=F_N^{-1}.
$$
The bar acts on coefficients. All the old toric phases, and the relative factor of $24$ in the two native logarithms $A_p,J_w$, are those in [the second endpoint calculation](../notes/2026-12-09-the-ordinary-hamilton-logarithm-from-a-second-endpoint-and-a-rational-frobenius-test-at-both-reduction-types.md). We keep $T$ transcendental. We obtain an integer conductor from the coefficients of a primitive polynomial, and a two-variable series on which Frobenius raises **both** variables to their $p$th powers. Every sufficiently large rational prime occurs, including those which split in any particular auxiliary endpoint field.

## The generic local point

At a place $\mathfrak p$ of $K$ use the multiplicative Gauss valuation $v_G$ on $K(T)$. On a polynomial it is the minimum valuation of its coefficients. Complete for this valuation when taking a logarithm. At good $p$ normalize $v_G(p)=1$. The residue of $T$ is transcendental. At a nonsplit prime the local conjugation preserves the valuation, so $\bar F_N=F_N^{-1}$ gives $v_G(F_N)=0$. This includes the old primes $2,3,5$, without any logarithm there.

At a split prime consider either embedding $K\hookrightarrow\mathbf Q_p$. For a primitive split matrix $q_p$ write its rows $(a,b'),(c,d)$. The valuation of $qT$ is exactly $\min(v_p(a),v_p(b'))-\min(v_p(c),v_p(d))$. If $p\nmid N$ this is zero. If $p^m\parallel N$, the first minimum counts the initial axial shadows toward $0$ containing the projective image lattice, and the second counts those toward $\infty$. Every axial vertex, including the root, has value zero for $f$ and $\bar f$, since the full old torus acts by its character and $f(o)=0$. The sum of the values over descendants at a fixed depth of each axial cap is a linear combination of the axial vertex and parent values, by adjacency and deletion of backtracks. The other prime coordinates multiply that sum by the cyclic spherical eigenvalue $c(M)$ for $M=N/p^m$ and all generators give the factor $24$. Hence $v_G(F_N)=0$ also at split primes, for every $N$ under consideration. This concerns every finite place of $K$.

For a good split $p$ take a generator $\lambda$ of the corresponding prime of $K$. Write $s_p=\epsilon+\epsilon^{-1}\in\mathbf Z$ for the trace of the full old eigenvalue of $\lambda^{-1}$ on $f$, as in the cited endpoint calculation. At $p^m\parallel N$, $m\ge3$, put
$$
 D_m=\frac{F_{p^mM}F_{p^{m-2}M}}{F_{p^{m-1}M}^{\,s_p}} .
$$
To define its Gauss logarithm one must first remove possible nonconstant residues. Let $H_j$ be the product with the same integral weights restricted to generators of $p$-depth $j$ whose first image direction is in $\mathbf F_p^\times$. For $j\ge1$ each factor $qT$ in $H_j$ has a **constant** nonzero residue: modulo $p$ the rank-one matrix takes the generic input to its image line and the input is outside the kernel. The exact cap identity is
$$
                    D_m=H_m/H_{m-2}\quad\bmod\mu_6.                \tag{1}
$$
For clarity work temporarily in $K(T)^\times\otimes_{\mathbf Z}K$ with additive notation for products and weight $f$. Write $S_j$ for the whole weighted sum, $C_j$ for its nonaxial part and $A_j^\pm$ for the two first caps. Prepending $\lambda$ or $\bar\lambda$ gives a bijection on the actual generators with one fewer edge, excluding the opposite first cap. It multiplies the weight by $\epsilon$ or $\epsilon^{-1}$ and the projective argument by $\lambda/\bar\lambda$ or its inverse. The weight alone of the permitted set is zero by the total sphere and cap sums just proved. The constant contribution therefore vanishes exactly. Thus $A_j^+=\epsilon(S_{j-1}-A_{j-1}^-)$ and $A_j^-=\epsilon^{-1}(S_{j-1}-A_{j-1}^+)$ for $j\ge2$. Eliminate these terms twice. The conjugate weight has the same trace $s_p$. Subtract and divide by $2\delta$ to obtain (1) for the integer weights; the kernel of tensoring the multiplicative group with $K$ is torsion, exactly $\mu_6$ here.

Consequently the residue of $D_m$ is in $\mathbf F_p^\times$. On the units whose residues are in this group we use $\ell(z)=\log(z^{p-1})/(p-1)$. It kills the torsion in (1). There is no choice of a Teichmüller lift of a nonconstant rational function. For any nonaxial vertex of depth $j$ let $t_v$ be a unit lifting its image slope. The denominator of $qT$ has Gauss valuation zero and the two rows give $qT\equiv t_v\bmod p^j$. The logarithms agree to this precision. Subtracting the parent in the unit-root measure gives, for $\alpha$ the unit root of $\pi_{300}$ and $\beta=p/\alpha$,
$$
 \ell(H_j)-\beta\ell(H_{j-1})
       \equiv 24c(M)\alpha^j J_w\pmod{p^j},\qquad j\ge2.           \tag{2}
$$
Indeed $\ell(H_j)$ agrees with $24c(M)\sum_{v\ {\rm unit}}\varphi_w(v)\log t_v$ modulo $p^j$. Summing the representatives $t_{\rm par}+k p^{j-1}$ on all $p$ children replaces their logarithms by $p\log t_{\rm par}\bmod p^j$. The linear error has $\sum k\equiv0\bmod p$; the higher errors are in $p^j$ for good $p>3$. The coefficient of the parent is therefore $p/\alpha$, and the bounded measure on the complete unit annulus is the original one. We have $\ell(H_1)\in p\mathcal O_G$. It follows from (1),(2) that $J_w=0$ gives $\ell(D_m)\in p^{m-2}\mathcal O_G$ for every $M$, and that on the pure tower
$$
 \lim_{m\to\infty}\alpha^{-m}\{\ell(D_m)-\beta\ell(D_{m-1})\}
                   =24(1-\alpha^{-2})J_w .                          \tag{3}
$$
Here $1-\alpha^{-2}\ne0$ since the complex absolute value of $\alpha$ is $\sqrt p$.

If $p$ is inert and $p^{2m}\parallel N$, both $x$ and $y$ are $p$-units for each primitive matrix. The literal identity $qT/(q\infty)=1-N/(xy(T+\bar x/y))$ has Gauss-unit denominator. Thus $F_N(T)\equiv F_N(\infty)=V_N\bmod p^{2m}$. The latter is a unit in the unramified quadratic field. Write $\ell(z)=\log(z^{p^2-1})/(p^2-1)$ on units of constant nonzero residue. The original [signed product congruence](../notes/2026-12-08-global-norm-one-products-for-every-depth-of-the-principal-hamilton-derivative.md) gives
$$
 2\delta\ell(F_{p^{2m}M})\equiv-24(-p)^m c(M) A_p
                                                  \pmod {p^{2m}}.   \tag{4}
$$

## An integer conductor for each shell

For $(n,30)=1$ use the finite product of index operators
$$
 \widehat F_n=\left.\left(\prod_{\substack{r\ {\rm split\ in}\ K\\r^2\mid n}}
                  (1-s_r E_r^{-1}+E_r^{-2})\right)F\right|_n,\qquad
 e_n=\prod_{r\mid n}(r^2-1),\qquad
 t_n=2-\widehat F_n^{e_n}-\widehat F_n^{-e_n}.
$$
An integer coefficient on a shift is an exponent on the original function at the shifted index. All operators are selected at $n$ and expanded before making the shifts. In particular the other factors in the product preserve the full $p$-part of $n$. The function $t_n$ is in $\mathbf Q(T)$ and has nonnegative Gauss valuation at every rational prime.

Here is an explicit quadratic order realizing these valuations simultaneously. In $\mathcal O_K[T]$ take a primitive polynomial $A$ for the reduced numerator of $\widehat F_n$. The ring $\mathcal O_K$ is a PID. The conjugation identity makes the reduced denominator a scalar multiple of $\bar A$, including when $\widehat F_n$ is constant. The ratio $\widehat F_n/(A/\bar A)$ has valuation zero at every finite place, by primitivity, Gauss multiplicativity and the previous section. It is a unit in $\mathcal O_K$, hence belongs to $\mu_6$. If $n>1$, $6\mid e_n$. Set $P=A^{e_n}$. This is independent of the possible unit multiple of $A$ and $\widehat F_n^{e_n}=P/\bar P$.

Write $P_i=a_i+b_i\omega$ for its coefficients, with $a_i,b_i\in\mathbf Z$, and put $c_n=\gcd_i(b_i)\ge0$. Set $c_1=0$ since all the weights of the norm-one shell vanish. If $c_n>0$ then
$$
                  \mathbf Z[P_i:\text{all }i]=
                  \mathbf Z+c_n\mathcal O_K,\qquad
                  [\mathcal O_K:\mathbf Z[P_i]]=c_n .               \tag{5}
$$
Indeed all the generators belong to the indicated order and an integral linear combination of $P_i-a_i$ is $c_n\omega$. When $c_n=0$ all the coefficients are rational and $t_n=0$. More precisely,
$$
 Q_n=(P-\bar P)/\delta\in\mathbf Z[T],\qquad
 t_n=\frac{3Q_n^2}{P\bar P},\qquad
             v_{G,p}(t_n)=v_p(3c_n^2) \quad\text{for every }p.     \tag{6}
$$
The product $P\bar P$ is primitive over $\mathbf Z$ because each factor has minimum coefficient valuation zero at every place over $p$. Hence (6) uses the exact Gauss content, even when the numerator and denominator have a common factor after reduction. Put $v_p(0)=+\infty$.

Set $O_-(n)$ equal to the product of the full powers of the inert divisors of $n$ occurring to odd exponent. The positive-rank and reference curves, not an auxiliary Chebotarev choice, are fixed for all indices. Define integers
$$
 H_n=3\operatorname{rad}(n)^4 O_-(n)^2c_n^2\quad((n,30)=1),
 \qquad H_n=0\quad((n,30)>1).
$$
For every sufficiently large $p$ the following are equivalent:
$$
 \begin{aligned}
 &p^{\,2v_p(n)}\mid H_n\quad\text{for every }n;\\
 &p^{2m}\mid H_{p^m}\quad\text{for every }m\ge1;\\
 & A_p=0\quad(p\text{ inert}),\qquad
    J_w=0\quad(p\text{ split}),\quad\text{according to the type of }p .
 \end{aligned}                                                       \tag{7}
$$
For split $p$ and $m=v_p n\ge3$ the $p$ factor of $\widehat F_n$ produces products of (1) at indices $p^m M'$ with the exact same $m$. Their residues are constants; after the power $e_n$ they are one. Equation (2) supplies $v_G(\ell(\widehat F_n^{\,e_n}))\ge m-2$ when $J_w=0$. The identity $2-D-D^{-1}=-(D-1)^2/D$ for $D=\widehat F_n^{e_n}$ doubles this valuation; the radical supplies four more. At $m=1,2$ only Gauss integrality is needed. Inert even exponents use (4), with $e_n$ killing the constant residues. Odd exponents have the explicit mask $O_-(n)^2$. Conversely at the pure index $p^m$, $e_n=p^2-1$ is a $p$-unit. The isometry of the logarithm on principal units now gives $v_G\ell(D_m)\ge m-2$ for split $m\ge3$, hence $J_w=0$ by (3). At inert pure even indices (4) gives $A_p=0$ by letting $m$ increase. This proves (7) using ordinary rational integers. On the inert pure even tower the congruence preceding (4) shows why a bound merely on how closely $\widehat F_n$ approaches *some* constant would not bound $c_n$: here the proximity to $V_n$ already holds independently of $A_p$. The phase of that constant relative to one is part of the order calculation.

## The absolute Frobenius lift and the complex circle

For $(n,30)=1$ set
$$
 u_n(T)=\frac{\operatorname{rad}(n)^4O_-(n)^2t_n(T)}
                     {(n^2+T^2+1)^8},\qquad
 d_n(T)=\frac{1}{n^2}\sum_{h\mid n}u_h(T),
$$
where $u_n=0$ for $(n,30)>1$ and the divisor-sum definition of $d_n$ is used for all $n$. The denominator in $u_n$ is Gauss-primitive for all $p$. Thus $v_{G,p}(u_n)=v_p(H_n)$. Write
$$
 S_n(Z)=3+Z^n+Z^{-n},\qquad
 D(T,X)=\sum_{n\ge1} d_n(T) X^n,\qquad
 \mathcal D(Z,X)=\sum_{n\ge1}d_n(S_n(Z))X^n .
$$
Let $\mathcal O_{p,G}$ be the valuation ring of the Gauss valuation in $\mathbf Q_p(Z)$ or its completion. For every sufficiently large $p$,
$$
 \mathcal D(Z,X)-p^{-2}\mathcal D(Z^p,X^p)
                \in\mathcal O_{p,G}[[X]]
              \quad\Longleftrightarrow\quad\text{condition (7).}    \tag{8}
$$
Indeed the coefficient at $p^m s$, $(s,p)=1$, $m>0$, of the difference is
$$
 \left.\frac{1}{(p^m s)^2}\sum_{h\mid s}u_{p^m h}(T)
                                                \right|_{T=S_{p^m s}(Z)}.
$$
This uses $S_{k}(Z^p)=S_{pk}(Z)$ exactly. Substitution $T\mapsto S_n(Z)$ is a Gauss isometry at every $p$: its reduction is a nonconstant rational function of a transcendental element, hence is itself transcendental even when $p\mid n$. Coefficients prime to $p$ are Gauss-integral. Formula (7) now proves sufficiency, and the pure indices give necessity.

By contrast, for the unmodified $D(T,X)$ the identical coefficient calculation fixes $T$ while sending $X$ to $X^p$. These operations on the parameter are genuinely different. Take any one nonconstant $d_n(T)$; the next section produces infinitely many. Outside a finite set its reduction stays nonconstant and $p\nmid n$. If the differences fixing $T$ and replacing $T$ by $T^p$ were both integral for $D$, their difference at $X^{pn}$ would force $\bar d_n(T)=\bar d_n(T)^p$. The only such elements of $\mathbf F_p(T)$ are constants. Formula (8) gives an absolute lift by changing the arguments of the coefficients.

For real $T$ the conjugation identity for $\widehat F_n$ makes its absolute value one, with neither zeros nor poles on the real axis: at a real place conjugation preserves the order of a zero or pole, whereas inversion negates it. Thus $0\le t_n(T)\le4$. For $T\in[1,5]$ the $u_n$ decay at least as $O(n^{-10})$ by the displayed denominator and $\operatorname{rad}(n),O_-(n)\le n$. When $|Z|=1$ every $S_n(Z)$ belongs to $[1,5]$, and the absolute sum defining $\mathcal D$ converges uniformly for $|X|\le1$. This assertion on the circle does not assert holomorphy on a fixed complex annulus in $Z$. At the arithmetic end, a nonintegral difference in (8) implies that the ordinary $p$-primary Tate–Shafarevich group of $E_{225}/\mathbf Q$ is finite: in the inert case use the original signed Hamilton comparison, and in the split case use [the ordinary Hamilton comparison](../notes/2026-12-09-the-ordinary-hamilton-logarithm-and-the-usual-primary-group-of-the-curve-with-coefficient-225.md).

## Horizontal places of the rational-function coefficients

There is a geometric cost even before the power substitution in (8). Use the rational function field $K(T)$ with the ground field $K$ trivially valued. At a closed point $z$ let $v_z$ be the order in $T$ normalized by the local parameter. For the relative coefficients one has
$$
 \sum_{z\in\mathbf P^1(K)}
     \sup_{n\ge1}\frac{\max(0,-v_z(d_n))}{n}=+\infty .             \tag{9}
$$
Here are the support and size arguments. Fix one good inert $p_0$ for which the original pure sphere of norm $p_0^2$ has a nonzero weight. Such a prime follows, for example, from the prime diagonals with a nonzero private valuation in [the density-one calculation](../notes/2026-12-08-a-density-one-set-of-prime-diagonals-with-many-split-prime-divisors-of-the-original-hamilton-product.md) at depth two. For $N=p_0^{2m}$ the degree of $F_N$ is $\sum_{q\in\mathcal P(N)}|W(q)|$. In fact the nonzero divisor at a label $q^{-1}0$ or $q^{-1}\infty$ consists of exactly six equal contributions. Equality of same-oriented labels would require a left multiplier in $K^\times$ which is a unit away from $p_0$. It is a rational power of $p_0$ times an Eisenstein unit. Different exponents of $p_0$ in the norms either have different parity or require a scalar power incompatible with primitivity. Opposite labels would require a relative norm in $2N_{K/\mathbf Q}(K^\times)$, impossible at $2$. These statements also separate the labels of $N$ from every smaller $p_0^j$, including odd $j$. See [the marked Hecke source and its divisor](../notes/2026-12-08-a-fixed-rational-hecke-source-for-the-hamilton-products-and-the-finite-euler-factors-of-their-split-divisors.md).

The fixed finite table gives $\sum_{q\in\mathcal P(N)}|W(q)|\gg N$ for large $m$. Indeed on the degree-one norm characters the normalized even sphere acts by one: the center acts trivially, and all those characters take the value one on square determinants. On the orthogonal complement Jacquet–Langlands and the weight-two Ramanujan bound give an operator of norm $O_{p_0}(m p_0^{-m})$ after division by the sphere size. This is the fixed-level sphere estimate used in [the two marked lines](../notes/2026-12-08-the-two-marked-line-bound-and-the-sparse-meromorphic-obstruction-for-the-compressed-product.md); the fixed old level can be reduced so that $|w|$ is a function on the same finite quotient. The projection onto norm characters averages with positive class weights on the fibers of their joint values. A nonzero value of $|w|$ reached on the norm-$p_0^2$ sphere has the root's joint values. Hence this average at the root is strictly positive. Multiplication by the size of the sphere and the fixed generator multiplicity gives the assertion.

At each horizontal zero or pole $z$ of $F_N$ the new term $u_N$ has a pole of order $e_N|v_z(F_N)|$. No denominator $h^2+T^2+1$ vanishes at a $K$-rational point: it would require $3v^2=h^2+1$ with rational $v$, incompatible with the valuation at $3$. All proper-divisor terms in $d_N$ are regular at $z$ by the separation of the pure shells. Therefore the contribution of this one level to the left hand side of (9) is at least $2(p_0^2-1)\deg(F_N)/N$. The supports are disjoint and each of these lower bounds is bounded away from zero.

One can also see the loss in an actual local analytic radius. Define the **relative** Euler product $E(T,X)=\prod_{n\ge1}(1-X^n)^{u_n(T)/n^2}$ and let $R_z$ be its centered meromorphic radius after completion at $z$, with $|h|_z=\exp(-v_z(h))$. For every point of the preceding pure shell,
$$
                  \log^+(1/R_z)\ \ge\
                  (p_0^2-1)|v_z(F_N)|/N .                         \tag{10}
$$
To check this, write $-\Theta_X E/E=\sum L_n X^n$, where $L_n=\sum_{h\mid n}h a_h$ and $a_h=u_h/h^2$. For any good inert rational prime $r\ne p_0$, all $a_h$ with $r\mid h$ are regular at $z$. A generator contributing a zero or pole at $z$ would differ from its label at norm $N$ by an element of $K^\times$ or $bK^\times$. At $r$ both $b$ and the old generator are matrix units, and any element of $K_r^\times$ is a central uniformizer power times a matrix unit. This excludes a primitive positive $r$-length. Every split index shift preserves the $r$-part. The scalar mask, trace and horizontal denominator therefore preserve regularity. It follows that $v_z(L_{c r^j})$ is bounded below for each fixed $c$ as $j$ varies.

If there were a closest nonempty circle of zeros or poles of a meromorphic continuation of $E$ at radius $\rho<\min(1,R_z)$, write its distinct points $\alpha_i$, $1\le i\le s$, with nonzero signed multiplicities $m_i$. Work in the complete algebraic closure. Factoring them on a slightly larger closed disk gives $L_n=\sum_i m_i\alpha_i^{-n}+O(r_1^{-n})$, where $r_1>\rho$. Let $w_i=\alpha_1/\alpha_i$. Choose $r$ as above, prime to the orders of all nontrivial torsion residues of $w_i/w_k$. The residue field here has characteristic zero. For distinct residues the powers $r^j$ preserve distinctness by this choice. For equal residues, $v_z((w_i/w_k)^{r^j}-1)=v_z(w_i/w_k-1)$ because $r^j$ is a valuation unit. The Vandermonde matrices with entries $(w_i^{r^j})^c$, $1\le c\le s$, thus have uniformly bounded inverses. On the other hand the bounds on $L_{c r^j}$ give $\sum_i m_i(w_i^{r^j})^c\to0$ for each $c$. This would force every $m_i$ to vanish. The argument applies whenever a positive radius of meromorphic continuation exists; radius zero already satisfies (10).

Accordingly on each closed disk of radius $r'<\min(1,R_z)$ in the value group, $E$ and $1/E$ are analytic units of Gauss norm one. The logarithmic derivative gives $|L_h|_z\le (r')^{-h}$ and divisor Möbius inversion gives $|a_N|_z\le (r')^{-N}$, since integers have trivial $z$-valuation. Let $r'$ increase and use the computed pole order to obtain (10). This radius calculation concerns the relative Euler product. It makes no assertion identifying $E$ with a two-variable exponential of (8).

The arithmetic content in (5)–(8) and the geometric place sum in (9) use different valuations. The integer $c_n$ measures the common *coefficient* divisibility after the complete toric phase is included. Its size does not follow from the absence of vertical fractional denominators. In particular a uniform upper bound for the depths of these orders at the study primes that would force the required nonintegrality for infinitely many $p$ remains open.
