# Bounded local logarithmic depth for fixed nontorsion points on the square-CM curves

Let $K=\mathbf Q(i)$, $\mathcal O=\mathbf Z[i]$, and let $E$ be either $y^2=x^3-137^2x$ or $y^2=x^3-219^2x$. One may use any fixed square-CM curve over $K$ with the same degree-one Frobenius property below. Fix the Néron differential at the good places and a finite list of points of infinite order in $E(K)$. The list may contain points on both curves. At a place $\mathfrak p$ over a good split rational prime use $v_{\mathfrak p}(p)=1$. The elliptic logarithm is the formal logarithm on the kernel of reduction, extended to $E(K_{\mathfrak p})$ by multiplication and division by the residue group order.

**Theorem.** For every $\epsilon>0$ there is an integer $S$, independent of $p$, such that the set of split rational primes with
$$
  v_{\mathfrak p}(\log_E P)\ge S
     \quad\text{for at least one listed }(E,P)\text{ and one }\mathfrak p\mid p
$$
has upper density among all rational primes less than $\epsilon$. Consequently any fixed positive-density Chebotarev set of good split primes of density $\delta$ contains a subset of lower prime density at least $\delta-\epsilon$ on which all the indicated logarithms have depth less than $S$. This includes the original fixed Mordell--Weil points used in the marked calculations. The conclusion permits depth greater than one.

The prime-by-prime mechanism of the fixed multiplicative logarithm theorem R1239 motivates the construction. Here the Frobenius displacement is a Gaussian integer of complex absolute value $\sqrt p$, and the sampled functions on the elliptic curve do not transform by a character under nontorsion translation. We prove a surface intersection estimate for this problem.

## The Frobenius congruence and the sites

It suffices to fix one pair $E,P$. At an unramified degree-one place $\mathfrak p$ of good reduction the $p$-power Frobenius on the special elliptic curve is the reduction of $[\pi]$, $\pi\in\mathcal O$, $N\pi=p$, $\pi\in\mathfrak p$. For the indicated curves, all $\mathcal O$-endomorphisms are defined over $K$ and specialize injectively at a good split prime. Frobenius commutes with these endomorphisms. Its centralizer condition puts it in $K$, its characteristic polynomial makes it integral and hence an element of $\mathcal O$, and its degree is $p$. Its differential on the special fibre is zero, which fixes the prime above $p$ in this statement. For clarity, the geometric rational endomorphism algebra is either imaginary quadratic or the supersingular quaternion algebra, and the centralizer of the embedded full quadratic CM algebra is that quadratic algebra. Since $\pi\in\mathfrak p$ and $N\pi=p$, its conjugate is a $\mathfrak p$-unit. The Frobenius trace is therefore nonzero modulo $p$, so the split reduction is ordinary. Since the point reduces over $\mathbf F_p$, $Q_{\mathfrak p}=[\pi-1]P$ reduces to the origin. Also $\pi-1$ is a $\mathfrak p$-unit. The formal logarithm is isometric on the first formal neighborhood at odd unramified primes: its linear term in an integral Néron parameter is a unit and its higher coefficients of degree $n$ have valuation at least $-v_p(n)$, by integrating the integral differential. Its value on $Q_{\mathfrak p}$ is $(\pi-1)\log_EP$. Thus $v_{\mathfrak p}(\log_EP)\ge S$ gives
$$
                     [\pi-1]P=O \pmod{\mathfrak p^S}
$$
as sections of the smooth proper group model. This argument also shows the logarithm is nonzero for infinite-order $P$.

For $Y<p\le2Y$ let $H=\lfloor\sqrt Y/16\rfloor$, $J=128$, $B_H=\{u+iv: |u|,|v|\le H\}$. Cover the annulus $1\le |z|\le\sqrt2$ by a fixed finite number of small boxes so that for each occupied box we can choose $L_0\in\mathcal O$ with $\|\pi-L_0\|_\infty\le H/128$ for every $\pi/\sqrt Y$ in that box, for all sufficiently large $Y$. For example use boxes of side $1/10000$, multiply their centers by $\sqrt Y$ and round to a Gaussian integer. Fix one box for this determinant. Set
$$
 \alpha=jL_0+\xi,\quad Z_\alpha=[\alpha-j]P,\qquad
  1\le j\le J,\quad \xi\in B_H,\qquad T=J(2H+1)^2 .
$$
Here $T\asymp Y$ with absolute constants. The patches in the additive coordinate are disjoint since $\|L_0\|_\infty\ge (1/\sqrt2-o(1))\sqrt Y>2H$; replacing $L_0$ by $L_0-1$ proves the analogous disjointness of the indices in $Z_\alpha$. A nonzero Gaussian endomorphism has finite kernel, so the $T$ values $Z_\alpha$ also are distinct. For at least $31T/32$ sites, one has $j>1$ and $\alpha-\pi$ belongs to the preceding patch: only the first patch and the two boundary strips $\xi-(\pi-L_0)\notin B_H$ are lost. At these sites $Z_\alpha-Z_{\alpha-\pi}=[\pi-1]P$. In particular the two points agree modulo $\mathfrak p^S$ for every counted prime assigned to this box.

## Full column rank over $K$

Take an integer $d\ge 16$, an integer $S\ge64$ and put
$$
         A=\lfloor ST/(4d)\rfloor,\qquad W=d(A+1).
$$
Let $s_1,\ldots,s_d$ be a basis of $H^0(E,\mathcal O(dO))$, using the usual monomials $x^u y^v,\ v=0,1,\ 2u+3v\le d$. At each $Z_\alpha$ take a primitive integral representative $(u_{\alpha,1},\ldots,u_{\alpha,d})\in\mathcal O^d$ of its image under this complete linear system; this is possible since $\mathcal O$ is principal. The linear system extends as a basepoint-free system away from finitely many places for each $d$.

Let $F_i(X)$ be any polynomials of degrees exactly $i=0,\ldots,A$, and let $l$ be a nonzero Gaussian integer. Form the $ST$ by $W$ matrix with rows $(\alpha,t)$, $0\le t<S$, and columns $(b,i)$, whose entries are
$$
                    u_{\alpha,b}\,[U^t]F_i(\alpha+lU).             \tag{1}
$$
A column relation would furnish a nonzero section $F$ on $\mathbf P^1\times E$ of $\mathcal O(A)\boxtimes\mathcal O(dO)$, with the restriction to the horizontal line $Z=Z_\alpha$ vanishing to order at least $S$ at $X=\alpha$ for every site. Indeed the multipliers identifying the projective entries with any trivialization of the $E$-line at that site are nonzero and independent of $b$.

Work over an algebraic closure. In the zero divisor of $F$ remove all fibre components $X=x_0$ and $Z=z_0$, obtaining $D$. There are at most $A$ and $d$ such fibres respectively, counting multiplicity. Each remaining component meets a generic $X$-fibre with positive degree, so there are at most $d$ remaining components. Among the translations $g_e=(e,[e]P)$, $1\le e\le d^2+1$, some $g$ makes $D$ and $t_g^*D$ have no common component. For any ordered pair of components at most one $e$ can match them: otherwise one component would be invariant under a nonzero multiple of $(1,P)$. That point generates a Zariski-dense subgroup of $\mathbf G_a\times E$. In fact the identity component of its closure surjects onto both factors. If it had dimension one, its map to $E$ would be an isogeny, so it would be proper and could not map nontrivially to $\mathbf G_a$. A component at $X=\infty$ was already removed.

For this $e$, at least $(1-o(1))T$ sites have $\alpha+e$ in the same patch and $Z_{\alpha+e}=Z_\alpha+[e]P$, as $Y\longrightarrow\infty$ for fixed $d$. Discard the at most $2d$ sites on a removed $Z$-fibre of either divisor. The remaining horizontal vanishing order for each divisor is at least $S$ less the multiplicity of its removed $X$-fibre there. Those losses sum to at most $2A$, since the additive coordinates are distinct. At an intersection point the local intersection multiplicity of the two effective divisors is at least the minimum of their horizontal orders: quotient the local intersection algebra further by the parameter $Z-Z_\alpha$, using a local uniformizer on $E$. This observation also gives zero lower bound when one divisor avoids the point. We obtain
$$
      (1-o(1))ST-2dS-2A\ \le\ D\mathbin{\cdot} t_g^*D\
                        \le 2Ad.                                    \tag{2}
$$
The upper bound follows from the two fibre classes on the product: the original class has self-intersection $2Ad$, and removing the pure fibres reduces the two nonnegative numerical degrees; translation preserves these classes. This contradicts $A\le ST/(4d)$ for large $Y$. In the case $D$ is empty the same lower count is already impossible. This proves full rank, providing a single nonzero $W$-minor for the box before any prime is tested.

## Integral polynomials and the size of this minor

For completeness let $g_n$ generate the Gaussian factorial ideal with prime-ideal valuations $w_q(n)=\sum_{e\ge1}\lfloor n/q^e\rfloor$, $q=N\mathfrak q$. There is a degree-$n$ Gaussian integer-valued polynomial $P_n$ with leading coefficient $1/g_n$. Locally choose a sequence whose first $n$ residues occupy each class modulo $\mathfrak q^e$ either $\lfloor n/q^e\rfloor$ or $\lceil n/q^e\rceil$ times, by writing the index in base $q$ using uniformizer digits. The Newton products $\prod_{r<n}(X-a_r)/(a_n-a_r)$ then form a regular integer-valued basis, by successive evaluation at the $a_n$. These local leading denominators give the displayed factorial; alternatively choose a monic numerator with the same local coefficient congruences as a local Newton numerator up to $\mathfrak q^{w_q(n)}$ by the Chinese remainder theorem at the finitely many dividing ideals. Subtract Gaussian integer multiples of the earlier $P_u$ in descending order to arrange $|[X^u]P_n|\le 1/(\sqrt2\,|g_u|)$ for $u<n$.

One has $\log |g_n|\ge\tfrac12\log(n!)-C n$. For example,
$\log N(g_n)-\log(n!)=\sum_{r\le n}\chi_{-4}(r)\Lambda(r)\lfloor n/r\rfloor$ follows from the Euler product of $\zeta_K$. It is $O(n)$ by the classical prime number theorem with its error term for the fixed progression modulo four (partial summation gives bounded $\sum_{r\le n}\chi_{-4}(r)\Lambda(r)/r$) and the Chebyshev upper bound. This is also the bound used in R176. It gives, for $|z|\le C_0\sqrt Y+1$, $0\le n\le k\le Y$,
$$
                    \log^+|P_n(z)|\ll_{C_0}
                            k(1+\log(Y/k))+\log(k+1).              \tag{3}
$$
Indeed the order-$u$ contribution is at most $\exp((u/2)\log(Y/u)+O_{C_0}(u))$, and $u\log(k/u)\le k/e$.

Take $k=\lceil(A+1)/S\rceil$ and choose $l$ generating $\prod_{N\mathfrak q^e\le k}\mathfrak q$, each pair $(\mathfrak q,e)$ contributing once. Thus $\log |l|\ll k$, and $l$ is a unit at rational primes exceeding $Y$ when $d$ is sufficiently large. For $n\le k$ and $\alpha\in\mathcal O$ the polynomial $P_n(\alpha+lU)$ has integral coefficients. To see this in each local Newton product, a factor evaluated at $\alpha+lU-a_r$ has Gauss-norm valuation $\min(v_{\mathfrak q}(\alpha-a_r),v_{\mathfrak q}(l))$. Summing over $r<n$ gives at least $\sum_{e\le v_{\mathfrak q}(l)}\lfloor n/q^e\rfloor=w_q(n)$. This clears the denominator in that basis. Integer-valued $P_n$ is an integral linear combination of the local basis elements up to degree $n$. Use
$$
             F_i=P_k^{\lfloor i/k\rfloor}P_{i\bmod k},
$$
with at most $S$ nonconstant factors. Then (1) is an algebraic integer. Applying Cauchy's coefficient bound on $|U|=1/|l|$ and (3), with $|\alpha|\ll\sqrt Y$ uniformly over our fixed geometry, bounds the polynomial coefficient part by the exponential of $O(Sk(1+\log(Y/k)) + S\log(k+1))$.

For the elliptic part, the height of the primitive projective vector satisfies
$$
            \log\max_b |u_{\alpha,b}|\ \ll_{E,P}\ d(1+N(\alpha-j))
                                  \ll_{E,P} dY .
$$
There is just one archimedean place of $K$. For instance the monomials above bound projective height by $d$ times the height of $[1:x:y](Z_\alpha)$, which in turn is at most $3\widehat h(Z_\alpha)+O_E(1)$; the latter uses the cubic embedding of degree three. Also $\widehat h(Z_\alpha)=N(\alpha-j)\widehat h(P)$ by complex multiplication. Conjugation does not change the complex absolute value in the norm. Since $k/Y\asymp 1/d$, Hadamard gives for a fixed nonzero minor $\Delta$ from (2)
$$
 \log |N_{K/\mathbf Q}\Delta|
 \ll_{E,P} W\{dY+ SY(1+\log d)/d+S\log(Y+1)+\log W\}.            \tag{4}
$$
The implied constants are independent of $S,d,Y$ for all sufficiently large $d$; the fixed boxes and $J$ only affect absolute constants.

## Divisibility and prime density

At a paired site, equality of the two elliptic points modulo $\mathfrak p^S$ implies that their primitive projective vectors agree up to a common unit $c_\alpha$ modulo $\mathfrak p^S$. In a local ring choose one common nonzero coordinate on the reduction to see this assertion for all coordinates, including those that vanish. The comparison applies to the sections of the same integral linear system even at points specializing to $O$. The identity obtained by expanding $F_i(\alpha-\pi+l(U+\pi/l))$ gives
$$
 R_{\alpha,t}\equiv c_\alpha\sum_{t\le h<S}
              {h\choose t}(\pi/l)^{h-t} R_{\alpha-\pi,h}
                      \pmod{\mathfrak p^{\,S-t}}                   \tag{5}
$$
for the rows of (1). Terms of order $h\ge S$ have the required valuation by coefficient integrality. Subtract the right-hand rows in (5), relative to the original matrix, by a single unipotent block-lower-triangular row transformation: the target lies in the previous patch. The operation belongs to $\mathrm{GL}_{ST}(\mathcal O_{\mathfrak p})$. At most $ST/32$ transformed rows are unpaired. Among all other rows at most $T\lceil S/16\rceil$ have guaranteed valuation below $S/16$. As $W\ge ST/4$ and $S\ge64$, every maximal minor contains at least $ST/8$ rows divisible to depth at least $S/16$. Cauchy--Binet for the inverse transformation gives
$$
                  v_{\mathfrak p}(\Delta)\ge S^2T/128
$$
for the very same nonzero minor in (4). Its norm is integral, so every counted rational prime assigned to this box contributes at least that exponent times $\log p$, even when just one of its embeddings has large depth.

Divide (4) by $S^2 T Y$ and sum over the fixed finite list of boxes to obtain
$$
 \limsup_{Y\to\infty}\frac1Y\sum_{\substack{Y<p\le2Y,\ p\ {\rm split}\\
                      v_{\mathfrak p}(\log_E P)\ge S\ {\rm for\ some}\ \mathfrak p\mid p}}\log p
      \ll_{E,P} d/S+(1+\log d)/d .
$$
All integrality and rank assertions here were made with $d,S$ fixed before $Y$ grows. First choose $d$ large and then $S$ large. Dyadic summation, the prime number theorem and partial summation give the stated upper prime density. Taking the finite union over points and curves proves the simultaneous assertion.

On the square-CM split ray the original quantity $t_p=\min_j v_p(\log_E P_j)$ in the integral Mordell--Weil calculation is therefore bounded on the same subset. The finite-usual-group formula involving its length and the anticyclotomic height still has those other factors. The theorem proves a transverse statement about the actual fixed elliptic points; it gives neither nonzero height nor a nonzero marked Mellin derivative.

## A quantitative tail of the limiting prime density

For the fixed finite family, let $\mathcal B_S$ denote the split primes where at least one of the indicated local logarithms has depth at least $S$. The proof also gives
$$
 \overline\delta(\mathcal B_S)
       \ll_{\{E,P\}}\sqrt{\frac{1+\log S}{S}}\qquad(S\ge64),
$$
where $\overline\delta$ is upper natural density relative to all rational primes. In the preceding estimate choose $d=\lceil\sqrt{S(1+\log S)}\rceil$. Both $d/S$ and $(1+\log d)/d$ have the displayed bound. The constants in (4) and in the fixed finite box decomposition do not depend on $d,S$; the finite excluded primes have density zero. Dyadic summation and partial summation change only the constant. For a finite family sum these bounds. For each chosen $S$, the limit in $Y$ is still taken with $d,S$ fixed. This corollary supplies no uniform threshold that would permit an arbitrary prescribed $S=S(Y)$ in the finite-$Y$ estimate.

## The actual local Kummer index

For either original curve, take the fixed rational points $P_1,P_2$ used in R155 and also their images under $[i]$. At an odd good prime the reduction has full rational 2-torsion, so its order is divisible by 4. If $p$ divided this order, it would be at least $4p$, contrary to the Hasse bound $p+1+2\sqrt p<4p$. Hence the reduction has no $p$-part. At a split prime the actual local $p$-completed Mordell--Weil group at the two places is consequently
$$
 E(K\otimes_{\mathbf Q}\mathbf Q_p)^\wedge
      =E_1(\mathbf Q_p)\times E_1(\mathbf Q_p)
      \ \xrightarrow{\ \log_E\ }\ p\mathbf Z_p^2 .
$$
Use the rational Néron differential at both places. If $\lambda_j=\log_E(P_j)$, the logarithm columns of $P_j$ and $[i]P_j$ are respectively
$$
 (\lambda_j,\lambda_j),\qquad
 (i_p\lambda_j,-i_p\lambda_j).
$$
The change-of-basis determinant is $-2i_p$, a unit. Thus, writing $t_p=\min_j v_p(\lambda_j)$, the image of the $\mathbf Z_p$-span of these fixed global points is exactly $p^{t_p}\mathbf Z_p^2$. Its cokernel in the actual local Kummer lattice has length $2(t_p-1)$, and one split CM axis has length $t_p-1$. These lengths are bounded by the theorem on the same positive-density subsets, without assuming the finiteness of any Tate--Shafarevich primary group. This bounds the local logarithm factor in [R155's integral calculation](R155-second-supplement-the-integral-mordell-weil-index-of-the-derived-robert-class.md); it does not bound the other height or derived-class factors of that formula.

**References.** The multiplicative comparison is the mother topic's [R1239](https://github.com/Rogerhu12/math-research-public/blob/main/topics/rank2-sha-infinitely-many-p/results/R1239-bounded-depth-of-fixed-algebraic-logarithms-on-prescribed-primes.md), drawing on [Jaswal's fixed-torus interpolation determinant](https://manvirjaswal.github.io/papers/largest-prime-factor/). The Gaussian integer-valued basis and factorial estimates are also in the pair topic's [R176](https://github.com/Rogerhu12/math-research-public/blob/eb304214bf87b3721e783e477d56700d95b34ea2/topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R176-rational-descent-of-the-original-marked-scalar-and-the-fractional-gaussian-cusp-coordinates.md).
