# R1501 — 原两theta图的整有限商、统一频带逆与不可省略的真实平移

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-exact-finite-index-and-the-translation-support-of-the-two-original-ordinary-theta-graphs.md)。以下保留全部证明正文。

# A bounded inverse on a complete primitive Fourier shell and the translations required by the native logarithm

Fix the two physical ordinary graph measures $\mu_X,\mu_S$ and a sufficiently large split study prime on the old ray. All uses of the first logarithm below refer to the original integral chart. Write $G_n=(\mathbf Z/p^n)^2$, $X,Y$ for its two standard group elements and $\mathcal O$ for the completed unramified coefficient ring. In the Amice ring write $T_1=X-1,T_2=Y-1$. Set
$$
 D_X=(X-1)(XY^{-2}-1),\qquad D_S=(X-1)^2.
$$
The [translated-component calculation](../notes/2026-12-09-the-translated-elliptic-components-and-the-integral-fourier-inverses-of-the-two-original-theta-graphs.md), (5)–(8), proves $\widehat\mu_i=D_i A_i$ with $A_i\in\mathcal O[[T_1,T_2]]$ of total order four. The quotient differs from its positive theta residual there by an integral unit. Its first homogeneous polynomial is a fixed nonzero quartic, up to scalar units from the chart. For a primitive pair $(a,b)$ the valuation of $A_i(\xi^a-1,\xi^b-1)$, where $\xi$ is a primitive $p^n$th root, is $j_i(\bar a:\bar b)/\varphi(p^n)$. One has $4\le j_i\le D$ uniformly; in the chart $\bar a=1$ at most four values of $\bar b$ can have $j_i>4$. These facts also hold on the exact zero lines of $D_i$, since the proof applies to the residual section itself. The two linear factors are the actual Fourier variables of the integral graph, including the second factor $XY^{-2}-1$ for $H_X$.

## Inverting all primitive horizontal frequencies at once

Let $e_x$ denote the indicator in the spectral algebra of the characters primitive in the first coordinate. It is $1-p^{-1}\sum_{a\bmod p}X^{p^{n-1}a}$, viewed in $\operatorname{Frac}(\mathcal O)[G_n]$. Define $e_y$ likewise. Put $e_n=e_x+(1-e_x)e_y$. It is the complete primitive shell in both variables. There are elements $C_{i,n}$ of the rational group algebra, supported spectrally on this shell, such that
$$
 C_{i,n} A_i=e_n,\qquad C_{i,n}\mu_i=D_i e_n,\qquad p^6 C_{i,n}\in\mathcal O[G_n].       \tag{1}
$$
The power six works for all sufficiently large study primes and all $n\ge1$. All coefficients are in the marked coefficient field. An individual primitive ray of level $n$ costs exactly $p^{n+1}$ even for its idempotent. Taking whole frequency strips saves this increasing denominator.

Indeed in the first strip evaluate $X$ at $\xi$ and write $\mathcal O_n=\mathcal O[\xi]$. The resulting integral algebra is $\mathcal O_n[C_{p^n}(Y)]$. Multiplication by the image of $A_i$ is represented by an integral square matrix whose determinant is its product over $Y=\xi^b$. It has valuation
$$
 \frac{\sum_{\bar b\in\mathbf F_p} j_i(1:\bar b)}{p-1}
      \le\frac{4p+4(D-4)}{p-1}<5                                           \tag{2}
$$
for all sufficiently large $p$. The characteristic polynomial or the adjugate gives an inverse with $p^5$ times its coefficients integral. Evaluation from $\mathcal O[G_n]$ onto this algebra is surjective, so lift its integral numerator and then multiply by $e_x$. Galois conjugation covers every primitive $X$ and the idempotent removes the rest. This constructs the first-strip inverse at cost at most $p^6$.

For the disjoint second strip evaluate $Y=\xi$ and impose $X^{p^{n-1}}=1$. The algebra becomes $\mathcal O_n[C_{p^{n-1}}(X)]$. Every pair has residue slope $(0:1)$, including $n=1$, so the determinant valuation is $j_i(0:1)/(p-1)<1$. The adjugate costs at most $p$. The integral numerator lifts by the same polynomial evaluation, and multiplication by $e_y(1-e_x)$ costs at most $p^2$. Adding both strips proves (1).

One can keep some of the original factors. On the strip $e_x$ the unmodified $\mu_S$ has an inverse with denominator at most $p^8$, since each term of the fine determinant gains exactly $2/\varphi(p^n)$. The corresponding bound is $p^7$ for $\mu_X/(XY^{-2}-1)$, which keeps the factor $X-1$. The numerator estimates are unchanged by a fixed overall unit in the normalization. We do not assert that these constant bounds are sharp.

## A support condition at the actual first-axis restriction

Consider a finite operator $B_n$ purporting to invert the full first-primitive strip. It may have arbitrary coefficients, any behavior outside the strip, and any correlation between its two translation coordinates. Let
$$
                    h(T)=\widehat\mu_i(T,0)=T^d u(T),\quad u\in\mathcal O[[T]]^\times .  \tag{3}
$$
Here $d=6$ for both original graphs. Their sixth coefficient on the first axis is a fixed nonzero multiple of $7$ times the sixth power of the ordinary differential period, by the two homogeneous polynomials in the [ordinary column calculation](../notes/2026-12-09-the-native-ordinary-column-measure-and-the-complete-elliptic-directions-of-its-first-unit-mask.md), (20)–(21). Lower coefficients vanish identically and higher coefficients are integral. If the oblique linear factor alone is removed from $H_X$, then $d=5$. For the fully divided $A_i$ use $d=4$. These are the physical zero orders, not orders assigned separately at finite Fourier levels.

Fix $r\ge1$. For all sufficiently large $n$ depending on $p,r$ and the input, any $B_n$ whose readings on the primitive first axis satisfy
$$
    v_p\bigl(B_n(W,1)h(W-1)-1\bigr)\ge dr+1
           \quad\text{for every primitive }W\in\mu_{p^n}                         \tag{4}
$$
has first-coordinate support meeting every residue class modulo $p^r$. In particular this conclusion applies to any exact strip inverse. For the $H_X$ identity with the target factor $XY^{-2}-1$, apply (4) after division by $W-1$ at this axis, with the corresponding relative precision. For (1), apply it directly with $d=4$.

Put $M=p^r,\ S=(1+T)^M-1$. Expand in the integral basis for the open subgroup $M\mathbf Z_p$:
$$
 \frac{S^d}{h(T)}=\sum_{c=0}^{M-1}(1+T)^c J_c(S),\qquad J_c\in\mathcal O[[S]] .
                                                                           \tag{5}
$$
The left side is integral because $S/T$ and $u(T)^{-1}$ are integral. The freeness used here is the coset decomposition of the completed group algebra. At $S=0$ all summands can be recovered by finite Fourier inversion on $\mu_M$. The left side equals $M^d/u(0)$ at $1+T=1$ and is zero at the other $M-1$ points, by (3). Therefore every $J_c(0)$ is exactly $M^{d-1}/u(0)$. In particular every one of these series is nonzero. If $S_n=\xi^M-1$ for a primitive $p^n$th root, then $v_p(J_c(S_n))$ tends to its integral content as $n\to\infty$. To see this, divide by the lowest power of $p$ occurring in the coefficients and use the first unit coefficient. For all large $n$ its term has strictly smaller valuation than the preceding terms, which have coefficients in $p\mathcal O$, and than all following terms. Thus the limit is at most $r(d-1)$. The coefficient ring stays unramified, as in the original chart.

If every term at residue $c$ of the first exponent were absent from $B_n$, finite Fourier projection of $B_n(\xi Z,1)$ onto $Z^c$ for $Z\in\mu_M$ would be zero. The corresponding projection of $1/h(\xi Z-1)$ is precisely $\xi^c J_c(S_n)/S_n^d$. Its valuation is at most $r(d-1)+o(1)$. Condition (4), followed by this projection, bounds the valuation of the difference from below by $dr+1-r-d/\varphi(p^n)$ because the averaging denominator is $M$ and $v_p(h(\xi Z-1))=d/\varphi(p^n)$. For all sufficiently large $n$ this is a contradiction. There are finitely many $c$, which proves the simultaneous support assertion.

In particular the neighborhood precision $(p-1)r$ in [the finite split-axis filter](../notes/2026-12-09-finite-split-axis-operators-on-the-original-ordinary-table-and-the-integral-auxiliary-oldspace.md) exceeds the threshold in (4) for all large $p$. The same moment expansion controls first additive translations by a multiple of $p^r$: on units replace $\log x$ by $\log x+\log(1+c/x)$, and use the same two-sided moments. The exact cost (1) allows a bounded loss of digits as $n$ increases, but at that precision every horizontal residue class occurs in an inverse. Preserving the original conditional logarithm only for near translations does not evaluate the necessarily occurring far translates.
## The common first-axis factor at every finite level

Put $t=X-1,\ u=Y-1$, and let $\mathfrak m=(t,u)$ inside the integral two-variable Amice algebra $\Lambda$. Normalize either graph by any of its fixed unit scales and write $h_i=\widehat\mu_i/t$. For $p$ large, the degree-five homogeneous initial forms of the two $h_i$, in the common tangent coordinates $x,y$, are nonzero unit multiples of
$$
 (x-2y)F_X(x,y),\qquad xF_S(x,y),
$$
where the actual sixth-order Taylor calculation gives
$$
 F_X=7x^4+14x^3y+9x^2y^2+2xy^3+4y^4,\qquad
 F_S=7x^4+17x^3y+20xy^3-8y^4.
$$
The ordinary period is a unit at the primes being considered and the initial decision does not change upon passing from the additive chart to the two multiplicative parameters. The quartics are relatively prime at all $p>7$. In fact
$$
 F_S-F_X=3y(x-y)(x^2-2xy+4y^2).
$$
At $y=0$ the leading coefficient of $F_X$ is $7$ and $F_X(y,y)=36y^4$. At a root $z$ of $z^2-2z+4=0$ one has $F_X(z,1)=-36(z+4)$ and the quadratic takes the value $28$ at $-4$. Finally $F_X(0,1)=4$ and $F_S(2,1)=280$. These last two evaluations show that the two degree-five forms also have no common projective zero.

Thus $C=\Lambda/(h_X,h_S)$ is a free $\mathcal O$-module of rank $25$ with augmentation ideal $J=\mathfrak m C$, $J^9=0$ and $J^8\ne0$. Here is the integral argument. In the homogeneous polynomial ring the two initial forms have invertible resultant. Their homogeneous Koszul complex is exact in positive degrees, and the graded quotient has free pieces of ranks $1,2,3,4,5,4,3,2,1$ in degrees $0$ through $8$, with zero above. This follows either by reduction and the same Hilbert series over both fraction and residue fields or by division for the relatively prime primitive homogeneous forms. The initial ideal of our two formal series equals the ideal of these two forms. Indeed the first cancellation between multiples of equal order is a homogeneous syzygy and is an integral multiple of the one Koszul syzygy. Subtract the same multiple of the syzygy of the series, raising the least degree of the summands. One can stop at any specified finite degree, and lifting progressively higher degree terms converges in the $(t,u)$-adic topology. Equivalently the graded Koszul complex gives this assertion for the complete filtration. The stated free pieces then give the basis of $C$ by successive lifts, including its constant $1$. In particular the additive ideal generated by the actual pair contains $t\mathfrak m^9$ and is contained in $(t)$. Replacing $9$ by $8$ fails. For the two fully divided sections the same argument with the quartics gives length $16$ and the power $\mathfrak m^7$.

There is an exact finite-level consequence without restricting the inputs to a single primitive character. Set $R_n=\mathcal O[G_n]$, $m=p^n$ and $N_x=1+X+\cdots+X^{m-1}$. In $C$,
$$
 X^m-1=m t E_x,\qquad N_x=m E_x,\qquad
 Y^m-1=m u E_y,
$$
where $E_x,E_y$ are units. For the middle formula take the binomial expansion of $N_x$ through $t^8$; for $1\le j\le9$ the coefficient $\binom mj/m$ is integral when $p>9$ since $\binom mj/m=\binom{m-1}{j-1}/j$. Its constant term is one and the higher terms lie in $J$. The $Y$ calculation is identical. Therefore $R_n/(h_X,h_S)=C/mJ$. On the group ring $R_n$ the annihilator of $t$ is exactly $N_xR_n$: multiplication by $X-1$ on the coefficients at each fixed second exponent is the cyclic difference, whose kernel consists of the constant sequences. Multiplication by $t$ now gives an isomorphism
$$
 \frac{tR_n}{\mu_X R_n+\mu_S R_n}
 \ \simeq\ \frac{R_n}{(h_X,h_S,N_x)}
 \ \simeq\ C/mC
 \ \simeq\ (\mathcal O/p^n)^{25}.                                  \tag{6}
$$
The class of $t$ corresponds to $1\bmod mC$, of exact additive order $p^n$. Thus multiplying $t$ by $p^n$ gives an integral combination of the two actual original measures on the **whole** finite grid, and no smaller power does. This calculation measures the passage through all lower levels together. The frequency-shell bound (1) concerns operators that act on the top shell and vanish at the other characters.

On the whole top shell there is also a paired improvement if the desired multiplier is just $t$. Choose integral $A_i,B_i$ with $A_Xh_X+A_Sh_S=t^9$ and $B_Xh_X+B_Sh_S=u^9$. In the first primitive strip $p/(\xi-1)^9$ is integral at all large $p$. Lift it from $\mathcal O[\xi]$ to an integral polynomial in $X$. Divide this polynomial by $p$ and multiply by $e_x$. The product times $t^9$ is $e_x$, including every Galois conjugate of $\xi$. Do the same for $u^9$ on the disjoint strip $(1-e_x)e_y$ using $Y$. Combining the two pairs yields $C_X\mu_X+C_S\mu_S=t e_n$ with $p^3 C_X,p^3 C_S$ integral. On the first strip alone $p^2$ suffices. Sharpness for these strip bounds is not used.

There is no loss of first-coordinate support in the paired problem at the earlier precision. By the actual graph definition, upon division of the $i$-th input by $(c_{i,1}+c_{i,2})V_i(0)$, the two restrictions to $u=0$ agree exactly:
$$
             \widehat\mu_X(t,0)=\widehat\mu_S(t,0)=h(t),\qquad h(t)=t^6 v(t)
$$
with $v$ an integral unit after a common fixed normalization. A proposed paired inverse of $t$, tested at primitive horizontal characters, thus evaluates there as a single operator $B_X(X,1)+B_S(X,1)$ acting on $h(t)/t$. Applying (4) with $d=5$ shows that the union of the two first-coordinate supports meets every residue class modulo $p^r$ for relative precision $5r+1$ at large enough $n$. In particular (6) computes the algebraic index without granting conditional vanishing on all the translates realizing it.


Even a **strictly positive** relative precision on the primitive horizontal characters already forces support in almost every class. The following argument works for an arbitrary integral unary unit $v$ in $h_0(t)=t^d v(t)$ with $1\le d<p$, including $d=5$ for the last paired problem. Fix $M=p^r$, $n>r$, let $\xi$ have order $p^n$ and normalize the horizontal operator $B$ by
$$
             v_p(B(\xi,1)h_0(\xi-1)-1)>0 .
$$
Then its support modulo $M$ contains **all** lifts of at least $p-d+1$ classes modulo $p$. It therefore contains at least $(p-d+1)p^{r-1}$ distinct first-coordinate residue classes.

Indeed write $B(\xi,1)=\sum_{c=0}^{M-1}a_c\xi^c$, with $a_c$ in the unramified coefficient field extended by $\xi^M$. Measure valuations in the full field by $v(\xi-1)=1$. The valuations of nonzero $a_c$ are multiples of $M$. After dividing all the coefficients by a single scalar from the smaller field, their minimum is zero. Their residue polynomial $P(Z)=\sum \bar a_c Z^c$ has degree less than $M$ and is nonzero. Then the valuation of the normalized sum equals the multiplicity of the root $Z=1$ in $P$. To see this, expand $(1+(\xi-1))^c$: up to degree $M-1$, the earliest coefficient nonzero modulo the smaller uniformizer has uniquely least valuation, and terms with coefficients divisible by that uniformizer have valuation at least $M$. Before normalization our sum has valuation $-d$ by the positive-precision hypothesis. Therefore its normalized valuation is exactly $M-d$. Over the residue field,
$$
 P(Z)=\Big(\sum_{j=0}^{M/p-1} Z^{pj}\Big)(Z-1)^{p-d}Q(Z),
             \qquad \deg Q<d,\quad Q(1)\ne0.
$$
Here the first factor equals $(Z-1)^{M-p}$ in characteristic $p$. In each block of $p$ consecutive coefficients one sees the same nonzero polynomial of degree less than $p$ having a root of order $p-d$ at one. Such a polynomial has at least $p-d+1$ nonzero terms: the first $s$ Hasse derivatives on $s\le p-d$ distinct exponents would otherwise give the invertible Vandermonde determinant on these exponents, since the degrees are below $p$. This proves the support assertion and also allows arbitrary correlations with the second-coordinate supports. For the pair take $B=B_X+B_S$ after the fixed unit normalizations. At least $(p-4)p^{r-1}$ classes occur even for this positive relative precision.

One can also lower the precision threshold in (4) to $(d-1)r+1$ if the coefficients belong to the prescribed unramified base field, as they do here. The powers $1,(\xi-1),\ldots,(\xi-1)^{M-1}$ form an integral basis over the smaller cyclotomic ring: the relative extension is totally ramified of degree $M$ and its generator is a uniformizer. The powers $1,\xi,\ldots,\xi^{M-1}$ give an integral basis as well by the triangular binomial change. For an error of valuation at least $v$ (in the original $v_p(p)=1$ convention), its coordinates in this basis have valuations at least $v-(M-1)/\varphi(p^n)$. This follows by using the uniformizer-power basis, in which the term valuations are pairwise distinct modulo $M/\varphi(p^n)$, followed by the integral binomial matrix. In the notation of (5) the coordinate of the true inverse is $J_c(S_n)/S_n^d$, whose valuation is bounded above by $r(d-1)+o(1)$. Thus omitting a class is impossible at the improved threshold for large $n$. The positive-precision bound and the all-class bound use the actual relative extension, independently of a trace-average estimate.

## Integral preimages for genuine continuous tests

There is a different result when the preimage of a test need not factor through the same finite grid. For either original measure $\mu_i$ every continuous integral test $f$ on $\mathbf Z_p^2$ has an integral continuous preimage for the operator
$$
             g\ \longmapsto\ \bigl(z\longmapsto\int g(z+a)\,d\mu_i(a)\bigr).
                                                                    \tag{7}
$$
In particular this includes the full original logarithm times *any* continuous complementary test, with its unit mask. The preimage has sup norm at most that of the given test.

Indeed put $R=\mathcal O[[u]]$. The full original series is regular of order six in $t$ modulo the maximal ideal $(p,u)$ of $R$. Weierstrass division over the complete ring $R$ gives for every integral $b\in\Lambda$ a unique
$$
       b=\widehat\mu_i Q_i(b)+r_i(b),\qquad r_i(b)\in R[t],\quad \deg_t r_i<6.
$$
The quotient operator is integral, $R$-linear, continuous for the $(p,t,u)$-adic topology, and $Q_i(\widehat\mu_i b)=b$. For example, factor the series as a unit times a monic polynomial with lower coefficients in $(p,u)$. During monic division each removal of six units of $t$-degree from a sufficiently high-degree monomial gains at least one unit of $(p,u)$-order, which gives continuity even for arbitrary high $t$-tails. Multiplication by the fixed inverse unit preserves this topology. The two-variable Mahler expansion of a continuous integral $f$ has coefficients tending to zero off finite sets. Thus $b\mapsto\langle b,f\rangle$ is continuous for this topology on the integral measures. The measures $\delta_z=(1+t)^{z_1}(1+u)^{z_2}$ vary continuously in it, so $g(z)=\langle Q_i(\delta_z),f\rangle$ is integral and continuous, with the stated bound. Finite sums of integral Dirac measures are dense there, by polynomial truncation in $t,u$ and $t=X-1,u=Y-1$. Evaluating $Q_i(\widehat\mu_i\,\delta_z)=\delta_z$ against $f$ therefore proves (7). Using this preimage to infer a new original logarithmic value would require the actual pairings with the translated $g$; the first-slot bad condition supplies its prescribed logarithm at the original marking.

## The two opposing horizontal pencils and the three-division marks on the coefficient-225 axis

On the full old split ray use $l(x)={\bf1}_{\mathbf Z_p^\times}\log_p x$, write $e$ for full mass, $L$ for its $l$-integral, $m(s)=L(s)/e(s)$ when defined, and write $s_D=\sum_{g\in\mu_6}[g]_*\mu_U$. Normalize the inputs by $(c_{i,1}+c_{i,2})V_i(0)$ as above. On the native horizontal axis they restrict to $s_D$, while on the output horizontal axis they restrict to opposite multiples $\lambda b$ and $-\lambda b$. The latter signs follow directly from the degree-six coefficients at $(x,y)=(1,-2)$ and $(1,0)$ of the two original Taylor polynomials: their values at $(1,0)$ agree after normalization, their values at $(1,-2)$ are $315$ and $-315$ relative to the common coefficient $7$ at $(1,0)$. Both output axes are multiples of the same nonzero $b$ by the original old projection. Thus the actual pencil with native horizontal zero is $\mu_X-\mu_S$, whereas the one with output horizontal zero is $\mu_X+\mu_S$. From the complete conditional identities one obtains
$$
 (\operatorname{Id}\otimes L)(\mu_X-\mu_S)=(m(V_X)-m(V_S))s_D ,
$$
and if $E_{225}$ is bad,
$$
 (\operatorname{Id}\otimes L)B_*(\mu_X+\mu_S)
                    =\lambda(m(j_0)-m(a_0))b.                         \tag{8}
$$
The first center pair belongs to $E_{81},E_{324}$ in the same $6z$ chart. The curve coefficients satisfy $81=1296\cdot4/2^6$, $324=1296/4$. Hence their CM characters are the opposite cubic twists of that of $E_{1296}$ by $2$. The normalized product integral of the actual two sections on the primitive unit-slope part, divided by its mass there, is $(m(V_X)-m(V_S))/(1-\bar\pi^{-1})$ by the elementary difference of the two unit logarithms. The output reference coefficients satisfy $5625=90000\cdot4/2^6$, $22500=90000/4$. Their physical arguments in (8) are $\delta z$ and $2z$. These two statements about the characters and the arguments do not identify the logarithms of the corresponding different automorphic vectors.

One can keep track of the first unmatched divisor when comparing the two graphs on the actual output axis. Use the reduced translate $S_A(v)$ of the degree-one sigma function with $S_A(0)=1$ at a nonzero mark. Its argument transforms by $S_A(gv)=S_{\bar g A}(v)$ for $g\in\mu_6$. The two second waves obey
$$
 \frac{V_X(v/6)}{V_X(0)}-\frac{V_S(v/6)}{V_S(0)}
  = S_R(v)^2\frac{x(R+v)-x(R)}{x(R)}
  = \frac{2y(R)}{x(R)}\,\sigma(v)S_{-R}(v).                         \tag{9}
$$
The Weierstrass addition formula gives the last identity because $2R=-R$ in $E$. The reduced translation accounts for the change by a period and the derivative at zero fixes the displayed scalar. At exactly matching arguments multiplying (9) by $U(v/3)=\sigma(3v)/(9S_{-R}(v))$ removes the whole denominator. The resulting $\sigma(3v)\sigma(v)$ transforms by $g^2$ under simultaneous rotation; its equal-weight $\mu_6$ sum vanishes.

For the actual coefficient-225 axis put $v=6gz$, $A=-\omega^{-j}R$, $B=-R$, and $D=2A-B=-\omega^jR$ on $E$. Since $A-B$ is a nonzero $\delta$-torsion point the zero of $x(v+A)$ removes the zero of $S_B(v)$ at $v=-B$. The other zero lies at $v=-D$ by $2A=B+D$. The normalized reduced factors have the same multipliers as $S_D$; both sides have value one at zero. This gives the separate identity for each of the original $X$ graphs,
$$
 U(2gz)\frac{V_X(-\omega^jgz)}{V_X(0)}
            =\frac{\sigma(3v)}9\,S_D(v).                             \tag{10}
$$
Indeed the normalized numerator in this expression before cancellation is $S_A(v)^2 x(v+A)/x(A)$. Summing (10) over $g$ gives a fixed common function times $\omega^j$, and the actual $X$ coefficients $\omega^2,-\omega$ cancel it exactly. For the $S$ graph the corresponding term is $\sigma(3v)S_A(v)^2/(9S_B(v))$. After taking out $\sigma(3v)$, this quotient has a genuine simple pole at $-B$ because $A\ne B$. At fixed primitive flat label $\bar g D$ the two values $j=1,2$ give distinct $\bar g B$, so neither pole can be removed by adding any of the holomorphic $X$ terms at that same label. This accounts for the two terms that remain on the true $\mu_6$-invariant output axis. It does not substitute the zero of the bare matched product for their logarithm.
