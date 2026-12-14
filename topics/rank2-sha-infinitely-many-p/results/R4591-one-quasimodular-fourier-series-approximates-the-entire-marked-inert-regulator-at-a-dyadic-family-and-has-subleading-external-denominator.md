# R4591 — One quasimodular Fourier series approximates the entire marked inert regulator at a dyadic family and has subleading external denominator

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-quasimodular-fourier-series-approximates-the-entire-marked-inert-regulator-at-a-dyadic-family-and-has-subleading-external-denominator.md)。以下保留全部证明正文。

# One quasimodular Fourier series approximates the entire marked inert regulator at a dyadic family and has subleading external denominator

Fix $q=19$ or $37$, $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$, and a finite set $S$ of sufficiently large inert primes in $[X,3X/2]$. Let $h\ge1$, $j=h+1$ and $J=8j$. Use the full physical angular Fourier series $\mathcal H_{q,p}$ in the [two-branch formula](../notes/2026-12-14-two-ordinary-weight-one-branches-at-the-inert-study-prime-project-to-the-single-original-fermat-line-throughout-the-noncritical-spectrum.md), with its original old color, both $3$ corrections and its double depletion at the current study prime. There is a single explicitly specified sum $\mathcal Q_{S,h}$ of holomorphic quasimodular forms on a fixed tame level such that
$$
                 \mathcal Q_{S,h}\equiv \mathcal H_{q,p}
                       \pmod{p^{\,2j+1}}\quad (p\in S)                 \tag{1}
$$
on **every Fourier coefficient**. Its weights are at most $w=O_q(j\sum_{p\in S}p)$ and its depth is at most $w$. All coefficients belong to $\delta\mathbf Q$. There is a single integer $D_0$ with $D_0\mathcal Q_{S,h}\in\delta\mathbf Z[[Q]]$ and
$$
 \log D_0\ll_q J\big(\log(2L)+1\big),\qquad
 L=\operatorname{lcm}_{p\in S}\big((p+1)/6\big).                       \tag{2}
$$
For a positive proportion of inert study primes in each interval one can take $\log L\ll X^{1-\epsilon}$ for a fixed $\epsilon>0$, so (2) costs $o(j\sum_{p\in S}\log p)$. The estimate covers every finite denominator of the original, unnormalized Fourier series.

Write $n=\prod_{p\in S}p^{2j}$, $H_S=\prod_{p\in S}(-p)^j$ and $C_{q,p}=-288\log_p(\gamma_p)B'_{q,p}(0)/(p\delta)$ in the physical orientation. Then
$$
       V=\frac{a_n(\mathcal Q_{S,h})}{\delta H_S}\in\mathbf Q,\qquad
              V\equiv C_{q,p}/\delta\pmod {p^h}\quad(p\in S).            \tag{3}
$$
In particular the genuine integer $I=D_0 a_n(\mathcal Q_{S,h})/\delta$ satisfies $v_p(I)\ge h+j+v_p(D_0)$ at every $p$ with $C_{q,p}=0$. The additional denominator $H_S$ in $V$ is supported entirely at the study primes. Compared with the [simultaneous holomorphic bracket](../notes/2026-12-14-a-single-short-global-angular-product-for-every-prime-in-a-positive-proportion-inert-fermat-family.md), (1) uses polynomial weight, includes all dyadic inert primes, and compares the full pre-projection source. In addition, the same rational-target precision may be read by a common product of genuine logarithms supported at coordinate norms $O_q(w^2)$ with quantitative, larger denominator and height bounds given below.

## Compatible characteristic-zero jets at the actual tame roots

Let $\mathcal U$ be the union of the complex groups $\mu_{(p+1)/6}$, $p\in S$, with repeats removed. Put $D_{\mathcal U}(T)=\prod_{\zeta\in\mathcal U}(T-\zeta)\in\mathbf Z[T]$. Let $A(T)$ be the unique polynomial of degree $<J|\mathcal U|$ with the simultaneous congruences
$$
 A(T)\equiv\sum_{r=1}^{J-1}\frac{(-1)^{r-1}}r
                    \big((T-\zeta)/\zeta\big)^r
                   \pmod{(T-\zeta)^J}\qquad(\zeta\in\mathcal U).         \tag{4}
$$
This polynomial is rational by uniqueness and Galois equivariance. All its coefficients have common denominator dividing
$$
                      L^{2J}\operatorname{lcm}(1,\ldots,J).              \tag{5}
$$
For each node write $G_\zeta=\prod_{\xi\ne\zeta}(T-\xi)^J$. Multiply the Taylor truncation of the right side of (4) divided by $G_\zeta$ by $G_\zeta$, then sum over the nodes. Since $D_{\mathcal U}\mid T^L-1$, the algebraic integer $D'_{\mathcal U}(\zeta)$ divides $L$ in the cyclotomic integer ring. Thus $G_\zeta(\zeta)^{-1}$ costs at most $L^J$. In the remaining normalized reciprocal product, each degree $r$ term costs at most $L^r$, as each $\zeta-\xi$ separately divides $L$. All nodes and their inverses are units. This proves (5) in the integer ring and hence over $\mathbf Q$.

Let $\mathcal V=\bigcup_{p\in S}\mu_{p-1}$. With $a=\deg A$ (or the upper bound $J|\mathcal U|$), choose $s_0=6a+2J$. Let $B(Z)=Z^{s_0}H(Z)$, where $H$ is the representative of degree $<J|\mathcal V|$ of $Z^{-s_0}$ modulo $\prod_{\xi\in\mathcal V}(Z-\xi)^J$. This is an integral polynomial since the modulus is monic with constant term a unit. Thus $B$ is one to order $J$ at each radial root and has no powers below $s_0$.

No $p\in S$ divides any $p'\pm1$ with $p'\in S$: these positive even numbers are smaller than $2p$ and unequal to $p$. Thus every tame node and all differences of distinct nodes are integral units at each study place. If $\rho$ is any norm-one local unit in $K_p$, the Teichmüller lift of $\rho^6$ belongs to $\mathcal U$. By (4), (5),
$$
           A(\rho^6)\equiv\log_p(\rho^6)
                            \pmod {p^{J-\lfloor\log_p J\rfloor}}.
$$
Indeed the polynomial and the logarithm agree through order $J-1$ at that very lift, the polynomial denominators lose at most $\lfloor\log_p J\rfloor$, and the logarithmic tail obeys the same bound. For any rational local unit $z$, its Teichmüller lift belongs to $\mathcal V$, so $B(z)=1\bmod p^J$. This is one rational construction using characteristic-zero jets at roots of unity. The entire angular calibration, including its value zero at every node, will also be used at the short indices.

## A genuinely common Fourier series before the slope projection

At each nonzero marked lattice pair in the physical sum set $w_0=b\bar a$, $\rho=w_0/\bar w_0$ and $z=Nw_0=Na\,Nb$. Replace the angular logarithm by
$$
                 \frac{B(z)}{12}\big(A(\rho^6)-A(\rho^{-6})\big).        \tag{6}
$$
Use the identical fixed old operations on the pairs, including subtraction of the inverse cubic mark, the same $36/\delta$, the $3$ patches, and the terminal $q$ extraction and deletion. This defines $\mathcal Q_{S,h}$. For a pair with $p\nmid z$, (6) agrees with $\log_p(w_0/\bar w_0)$ to precision $J-\lfloor\log_p J\rfloor$. For $p\mid z$, $\rho$ is still a local unit of norm one, while $B(z)$ supplies at least $s_0$ digits. Zero coordinates contribute zero in the polynomial realization below. This proves (1), prior to any restriction on $Na+Nb$.

Indeed for each retained pair of powers $Z^sT^l$ we have $s\ge6l$ and the exact algebraic identity
$$
                 z^s\rho^{6l}=(Na\,Nb)^{s-6l}(b\bar a)^{12l}.           \tag{7}
$$
The part $l=0$ cancels between the orientations. In the marked theta product apply $(Q\,d/dQ)^{s-6l}$ to **both** genuine harmonic rows of power $12l$. Equation (7) is their product coefficient at this pair. The corresponding form has weight $2+4s$ and depth at most $2(s-6l)$ by the transformation law of derivatives of modular forms. Perform old norm restrictions before differentiating so that the true Fourier norm, including the $9$ on a divisible patch, is used. The old extractors, translations and degeneracies preserve quasimodularity at a fixed enlarged tame level. This construction contains only nonnegative powers of algebraic integers before clearing the angular coefficient denominator (5). The marked cubic difference divided by $\delta$ is rational, and the harmonic difference changes sign under conjugation, so the Fourier coefficients are in $\delta\mathbf Q$. Taking a fixed old multiple of (5) as $D_0$ gives (2).

At $p\in S$ use the full two-branch coefficient estimate at $n/p^{2j}$. The complementary weight-two eigenvalue equals $\prod_{p'\ne p}(-p')^j$, since every $p'$ is inert and away from the old level. Thus $a_n(\mathcal Q_{S,h})\equiv H_S C_{q,p}\bmod p^{2j}$. Division by $H_S$ gives (3).

For the positive-proportion selection, discard $p$ for which some prime power $>X^{1-\epsilon}$ divides $p+1$. The proof by the two-linear-form upper-bound sieve and the separate prime-power count in the previous simultaneous bracket applies to this interval; decreasing $\epsilon$ absorbs the fixed shorter interval length. The retained inert primes have $\sum\log p\gg X$, while $L$ divides $\operatorname{lcm}(1,\dots,\lfloor X^{1-\epsilon}\rfloor)$. This proves the assertion following (2).

For clarity, an archimedean bound for the genuine integer of (3) is
$$
       \log(2+|I|)\ll_q w\big(\log(w+2)+j\sum_{p\in S}\log p\big)
                              +J\log(2L).                                \tag{8}
$$
Distinct primitive nodes of order at most $2X$ on the unit circle are separated by $\gg X^{-2}$. In the Hermite construction the reciprocal $1/G_\zeta$ on a circle of radius $cX^{-2}$ about its node has absolute value at most $(CX^2)^{J|\mathcal U|}$ for fixed $c$ small. Cauchy's bound on the local Taylor coefficients and $\|G_\zeta\|_1\le2^{J|\mathcal U|}$ give $\log(2+\|A\|_1)\ll w\log(w+2)$. The same local construction applied to $Z^{-s_0}$ gives the bound for $B$, since the circles avoid zero. Here $\|\cdot\|_1$ denotes the sum of the absolute values of the coefficients. At a pair in index $n$ or its fixed old extractions the positive powers in (7) have logarithmic size $O_q(w\log(2n))$; at most polynomially many pairs in $n$ enter. These estimates prove (8). In particular it is the size of the signed sum at infinity, even after the saving on every external denominator in (2), that is still uncontrolled at the scale $h\sum\log p$ required for a product-formula contradiction. The integer may also vanish unless a nonzero local reading or another independent argument prevents it.

## A genuinely nonzero mixed integer, with the same subleading external cost

One may enforce $I\ne0$ at both original old marks while retaining a positive proportion of the inert study primes and all the bounds above. In the interval restrict the large inert primes further by $p\equiv2\bmod11$. The prime number theorem in this fixed progression and the same sieve, with $\epsilon$ sufficiently small, still give $\gg X/\log X$ primes. Adjoin $11$ to the two sets of interpolation nodes: use the additional angular nodes $\mu_2$ and radial nodes $\mu_{10}$, and include the factor $11^{2j}$ in $n$ and $(-11)^j$ in $H_S$. None of the orders defining $\mathcal U$ is divisible by $11$, and adding a fixed number of nodes changes none of the estimates. The entire Fourier comparison before the projection applies at $11$ also. It uses only (4), the two old extractions prime to $11$, and the physical lattice sum. At every large study $p$, the extra $11^{2j}$ gives exactly the complementary eigenvalue $(-11)^j$.

We recall the finite first-moment reason that the mixed coefficient is nonzero at $11$. No Selmer or high-prime modularity comparison at $11$ is required. In the original signed [tree polynomial](../notes/2026-12-14-the-original-inert-rubin-quadratic-coefficient-from-one-unstabilized-definite-first-moment-with-an-exact-half-slope.md), at level $2j-1$ the primitive factors of all positive even levels divide $T_{2j-1}(Y)$. Let $Q_{2j-1}$ be their monic product. At $Y=1$ it equals $11^{j-1}$, and $(Y^{11^{2j-1}}-1)/Q_{2j-1}$ has derivative $11^j$ there. The backwards two-step tree trace multiplies by $-11$ at each pair of levels, since $a_{11}(f_0)=0$. After division by the primitive factors the alternating quotients are compatible down to level one in the complementary quotient. The total old mass is zero. Differentiation at $1$ thus yields
$
         D_{q,2j-1}/(-11)^{j-1}\equiv D_{q,1}\pmod{11}.
$
This integral calculation uses $11\nmid3q(q-1)$ for either mark. The two original first-level readings $D_{q,1}$ are units by the independent first-circle evaluation recorded in [the split-denominator theorem, final paragraph](../notes/2026-12-14-all-actual-split-denominator-primes-of-the-original-fermat-products-admit-finite-integral-depletion-with-a-nonzero-native-multiplier.md). The [public Actions run 49311870396, job 151731299185](https://github.com/Rogerhu12/math-research-public/actions/runs/49311870396/job/151731299185#step:4:1) used the [script at commit aa9d0305f7f8644366d74d3cfeda250467b12d86](https://github.com/Rogerhu12/math-research-public/blob/aa9d0305f7f8644366d74d3cfeda250467b12d86/topics/rank2-sha-infinitely-many-p/scripts/verify_fermat_anti_cubic_norm_one_and_toric_moment.py). In the conventions $\delta=1+2\omega$, $\gamma_{11}\equiv1+11\delta\bmod11^2$, and the fixed old embeddings $\omega\mapsto7,10$ at $q=19,37$, it verifies $(V_1-1)/11=288D_{q,1}\bmod11$. The left side has $\delta$ coefficients $7,4$; since $288\equiv2\bmod11$, the values of $D_{q,1}/\delta$ are $9,2$ respectively. This finite verification supplies only these two units; the all-depth conclusion here uses the preceding integral recurrence. In the [raw norm-one comparison](../notes/2026-12-14-one-fixed-norm-one-sequence-for-each-original-fermat-cubic-and-the-all-depth-inert-supercongruences-equivalent-to-vanishing-of-its-rubin-quadratic-coefficient.md), the coefficient of the physical $11$-depleted logarithm at $11^{2j}\prod_{p\in S}p^{2j}$ agrees modulo $11^{2j}$ with $288\log_{11}(\gamma_{11})D_{q,2j-1}/\delta$ times $\prod_{p\in S}(-p)^j$. The last factor is an $11$-unit, and the generator logarithm has valuation one. Thus the true coefficient has valuation exactly $j$, and so does $a_n(\mathcal Q_{S,h})$ by (1) before the projection. This proves $I\ne0$ and $v_{11}(I)=j+v_{11}(D_0)$.

If all original derivatives vanish at the large retained study primes, the lower bound $\log|I|\ge(h+j)\sum_{p\in S}\log p$ now applies **unconditionally to a nonzero integer** under that hypothesis. This construction makes the external denominator in the full series subleading, while the archimedean estimate (8) remains larger than this forced mass.

## A shared genuine logarithm with polynomial support and all short-lattice costs

We record a quantitative short version of (3). There are one integer $D>0$ and one norm-one element $\Theta\in K^\times$ with $D^{-1}\log_p\Theta\equiv C_{q,p}\bmod p^h$ simultaneously. The argument is a product solely of the true angles at coordinate norms $\le C_q w^2$. For a uniform coarse bound, increase $w$ to a fixed $q$-dependent multiple of $2+6a+J|\mathcal V|+2J$. For all sufficiently large $X$ one has
$$
           \log D+\log(2+h_{\rm abs}(\Theta))\ll_q (w+2)^{12}.           \tag{9}
$$
Here the separate small denominator bound (2) refers to $\mathcal Q$ itself. The extra determinant divisors of $D$ in (9) need not be supported below $O_q(w^2)$. It is the actual *angular argument* in (9) whose support is confined to that range.

For each occupied $s$, use the full holomorphic quasimodular space of weight $k=2+4s$ and depth at most $r=\lfloor k/2\rfloor$ on the fixed subgroup. Its Fourier coefficients up to $c_q k(r+1)$ separate the space. To check this directly, use the transformation coefficients $F_i$ of $F=F_0$, with
$$
              (F|_k\gamma)(z)=\sum_{i=0}^r F_i(z)
                                      (c/(cz+d))^i .
$$
The monomials $(z,1)^{r-i}(1,0)^i$ times $F_i$ give the holomorphic vector form of weight $k-r$ with representation $\operatorname{Sym}^r$. The transformation follows by expanding $\gamma(1,0)=c(\gamma z,1)+(cz+d)^{-1}(1,0)$ and comparing coefficients by the cocycle law. Its bottom coordinate is $F$. For nonzero $F$ the coordinates are linearly independent over the constants: their value vectors span an invariant nonzero subspace of the irreducible symmetric power under the Zariski-dense finite-index subgroup. Thus the Wronskian of these $r+1$ coordinates is nonzero in characteristic zero. It is scalar modular of weight $(r+1)k$ by the chain rule and $\det(\operatorname{Sym}^r)=1$. At each cusp its polynomial-in-$z$ Fourier expansions have moderate growth, hence the scalar form has no pole there. At infinity its order is at least $\operatorname{ord}_\infty F$, by the bottom row. The valence bound proves the claim.

A rational spanning set is given by $E_2^i$ times the holomorphic modular spaces of weight $k-2i$, as follows by subtracting their leading transformation coefficient successively. Use the fixed-level rational cusp bases of the single-prime linear window, allowing sections regular rather than cuspidal at the other cusps; the same construction and forward integral $q$-expansion bounds apply. In the noncuspidal case the Fourier growth bound follows by bounding the fixed generators on a fixed compact part of the fundamental domain and at the cusps, using $\max(1,y^{-k})$ after transformation when $y<1$. For $E_2$ its elementary Fourier series or its transformation law gives the same polynomial growth at small height. Consequently one can select a rational basis of size $O_q(w^2)$ with common Fourier denominator $c_q^{O_q(w)}$ at every index, and logarithmic coefficient house $O_q(w(\log(w+2)+\log(m+2)))$ at index $m$. Alternatively the product Fourier bound follows by convolution from the modular coefficient bounds: for $i$ positive $E_2$ factors their coefficients and the number of compositions contribute $O(i\log(m+2))$ to the logarithm. If the old projectors use a nonrational cusp frame, work on the fixed full level over its fixed cyclotomic field, include all conjugate bases and descend the coefficient functional on the rational subspace by normalized trace. All costs change by a fixed factor. The same argument applies if $F$ has coefficients in $\delta\mathbf Q$ by scalar extension.

The short matrix has a nonzero square minor of full rank. After clearing its basis denominator the logarithm of the absolute norm of this determinant is $O_q(w^3\log(w+2))$ by Hadamard's inequality. Inverting it and using $a_n$ on the same basis gives a common-denominator short formula on the whole weight space for $a_n$. Its coefficient logarithmic house is $O_q(w^3\log(w+2)+w\log(2n))$. Over the $O(w)$ occupied weights the joint denominator and its every study valuation are bounded, respectively in logarithm and valuation, by $O_q(w^4\log(w+2))$. One applies this formula **after** combining all angular degrees at the same radial exponent $s$. The coefficient at each short pair is then exactly (6) with $B(z)$ replaced by its single monomial and coefficient at $s$.

Here is why an arbitrary denominator loss at this stage does not require changing the input weights. Put $P(T)=A(T)-A(T^{-1})$. Each $\zeta\in\mathcal U$ satisfies $P(\zeta)=0$ exactly, so $P(T)/\log(T/\zeta)$ is regular as a formal series at $\zeta$. Form its common rational Hermite interpolant $H(T)$ through order $b-1$ at these same nodes, now choosing $b=C_q\lceil(w+2)^5\rceil$ with a sufficiently large fixed constant. For every study-place unit $T=\rho^6$ one has
$$
             P(T)\equiv H(T)\log_p T
                                 \pmod {p^{\,b/2-v_p(D_0)-2}}.           \tag{10}
$$
Indeed in $u=T/\zeta-1$ the inverse $u/\log(1+u)$ has coefficients $\int_0^1\binom{z}{i}\,dz$, of valuation at least $-i/(p-1)-\log_p(i+1)$. The Taylor coefficients of $P(T)/u$ have denominator $D_0$ at $p$, including the negative powers of $T$. Each coefficient of the quotient through order $b$ therefore loses at most $v_pD_0+b/(p-1)+\log_p(b+1)$. To make this integrality assertion explicit, take $e=v_pD_0+\lfloor b/(p-1)\rfloor+\lfloor\log_p(b+1)\rfloor+1$. Over an unramified coefficient ring containing the nodes, multiplication by $p^e$ makes every truncated jet integral. The ideals $((T-\zeta)^b)$ are pairwise comaximal in that integral polynomial ring. Its Chinese remainder theorem followed by reduction modulo their monic product constructs $p^eH$ integrally; uniqueness identifies it with the rational Hermite interpolant already chosen. There is no loss multiplied by the number of nodes. The quotient tail at the actual unit and the polynomial terms of degree $\ge b$ have valuation at least $b/2-v_pD_0-2$ for sufficiently large $x=\min S$. Multiplication by $\log_pT$ preserves the estimate. This proves (10), including the case of exact torsion.

The degree of $H$ is $<b|\mathcal U|\ll_q bw$. Its coefficients have a global common denominator dividing a fixed old factor times
$$
      D_0\, b!\operatorname{lcm}(1,\ldots,b+1)L^{2b}.
$$
This follows from the integral formula for $u/\log(1+u)$ and the node calculation proving (5). Their logarithmic house is $O_q(bw\log(w+2))$: on the circle of radius $cX^{-2}$ about each node the complex analytic function $u/\log(1+u)$ is bounded, $P/u$ has the preceding coefficient house bound with at most an additional $O_q(w\log(w+2))$, and the same Hermite estimates apply. Replace $H(\rho^6)$ by $(H(\rho^6)+H(\rho^{-6}))/2$, using (10) at both orientations and $\log_p(\rho^{-6})=-\log_p(\rho^6)$. This makes its multiplier of $6\log_p\rho$ rational. At short pairs the rational denominators of these evaluations are cleared by $\operatorname{lcm}(1,\ldots,\lceil C_q w^2\rceil)^{\,O_q(bw)}$: both coordinate norms are at most $C_qw^2$, and $(Na\,Nb)^{6\deg H}$ suffices per pair. The old constants, the radial monomial, and $D_0$ have all been accounted for. Thus evaluation contributes $O_q(bw^3+b\log b)$ to the logarithm of a joint denominator. The short determinant, $H_S$, and the Fourier combination add at most $O_q(w^4\log(w+2)+w\log(2n))$ to the total denominator and logarithmic exponent house, after also bounding the angular numerators from the same short norms. There are polynomially many short terms in $w$, and $\log(2n)\ll_q w^2$ here. These costs imply (9). Equation (10), with the indicated choice of $b$, absorbs all study-place denominator losses including $H_S$ in (3). The resulting product uses the same exponent vector at every place in $S$.

The full-source comparison (1), the external denominator bound (2), and the short product (9) give different height statements. In particular (9) bounds the logarithm of the logarithmic height of $\Theta$; it does not give an archimedean bound of the size needed to force one of the target derivatives to be nonzero.
