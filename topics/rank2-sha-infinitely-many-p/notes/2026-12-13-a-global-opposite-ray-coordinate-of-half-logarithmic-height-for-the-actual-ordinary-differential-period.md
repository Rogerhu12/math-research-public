# A global opposite-ray coordinate of half logarithmic height for the actual ordinary differential period

Let $A:y^2=x^3+225$, $U=(0,15)$, $K=\mathbf Q(\sqrt{-3})$, and $dz=dx/(2y)$. The same statements hold for $E_1:y^2=x^3+1$ with $U=(0,1)$, the curve carrying the [actual unary central derivative](2026-12-13-the-original-unsquared-central-derivative-from-one-rational-frobenius-trace-and-positive-derivatives-of-the-target-section-alone-at-every-precision.md). Let $p=\pi\bar\pi$ be a sufficiently large ordinary split prime, with $\pi$ connected at the marked place. Write $N=p^b$ and take $T_b$ primitive in the **opposite** line $A[\bar\pi^b]$. For the normalized rational function and its scalar put
$$
 \operatorname{div} h_{b,T}=N([U+T]-[U]),\quad h_{b,T}(O)=1,\qquad
 c_b(T)=(\partial h_{b,T})(O),\qquad d_b(T)=c_b(T)/\bar\pi^b .
$$
Here $\partial$ is dual to $dz$. Both numbers generate the full one-sided field $K(T_b)$ over $K$. There is a fixed nonzero integer $D$, independent of $p,b,T_b$, for which $D d_b(T_b)$ is an algebraic integer. At every place above $\pi$, $c_b(T_b)$ is a unit, and at **every** place above $\bar\pi$ it is divisible by $\bar\pi^b$. In absolute logarithmic height,
$$
     h\big(d_b(T_b)\big)=\tfrac12 b\log p+O_A(1),\qquad
     h\big(c_b(T_b)\big)=b\log p+O_A(1).                              \tag{1}
$$
Thus the half saving holds for a number with globally bounded denominator.

With $[p]T_{b+1}=T_b$, the $h_{b,T_b}$ converge coefficientwise in the completed unramified integer ring at $\pi$ to an actual isomorphism from the formal group to the multiplicative formal group (subtract one for its zero-based coordinate). More precisely, in a fixed integral parameter $t$ with $dz/dt(O)=1$,
$$
     h_\infty(t)=\exp(\eta_p\ell_A(t)),\qquad
     \eta_p\in\widehat{\mathcal O}^{\rm nr,\times},\qquad
     \eta_p\equiv \bar\pi^b d_b(T_b)\pmod{p^b},                       \tag{2}
$$
where $\ell_A$ is the elliptic formal logarithm with differential $dz$. In this marking the $j$th moment of any integral physical measure arising from the original formal series is $\eta_p^{-j}$ times its $j$th invariant derivative. The *same* scalar in (2) works at every integral weight. For positive $j$ the accuracy in $\eta_p^{-j}$ is at least $b+v_p(j)$ digits. The results below construct the scalar globally from the original curves.

## Opposite divisibility from the order-three symmetry

At the good model above either study place $U$ and $U+T$ are disjoint from $O$. Indeed their nonzero prime-to-$p$ component is $U$. The function with the displayed divisor exists by the elliptic divisor class criterion, and normalization gives descent. Its formal expansion is integral with constant one, as the special fiber is irreducible and evaluating at $O$ determines the vertical normalization. Put $h_{b,0}=1$. For any integer $k$ the divisor of $h_{b,kT}/h_{b,T}^k$ is $N$ times a principal divisor, by the same criterion. Its uniquely normalized $N$th root is a rational function whose formal expansion is also integral with constant one, at both study places. Logarithmic differentiation therefore gives
$$
                    c_b(kT)\equiv k c_b(T)\pmod{p^b}.                 \tag{3}
$$
At the marked place $T$ stays primitive, and its two divisor sections are disjoint. Reduction of $h_{b,T}$ cannot be a $p$th power, since $(N/p)([U+\bar T]-[U])$ is not principal on the special fiber. Its nonzero logarithmic differential is holomorphic there, hence its value at $O$ is nonzero. The same residue calculation in the globally logarithmic differential sheaf over the good model gives
$$
                     d\log h_{b,T}\equiv c_b(T)dz\pmod{p^b}
$$
at the marked place, as in the [étale Miller coordinate](2026-12-13-an-actual-etale-miller-coordinate-for-the-original-ordinary-critical-value-and-a-two-pole-correction-using-only-first-layer-torsion.md).

Let $\omega$ be a primitive cube root acting with pullback $\omega dz$. It fixes the rational point $U$. Uniqueness gives $h_{b,\omega T}=h_{b,T}\circ[\omega^{-1}]$ in characteristic zero, whence $c_b(\omega T)=\omega^{-1} c_b(T)$. Choose $k\in\mathbf Z$ mapping to $\omega$ in $\mathcal O_K/\bar\pi^b$. At every place over $\bar\pi$ the number $k-\omega^{-1}$ is a unit, since $p>3$. Apply (3) to get $c_b(T)\in\bar\pi^b\mathcal O$ at all those places. This step uses the order-three symmetry **before** taking valuations. At the marked place (3) instead distinguishes all the $\varphi(N)$ possible labels by their residues modulo $p^b$. Galois acts compatibly on $T,c_b(T)$, so $K(c_b(T))=K(T)=K(d_b(T))$. For large $p$ all primitive labels are indeed conjugate over $K$: the CM character is the identity on principal generators equal to one at its fixed conductor, and the Chinese remainder theorem gives every residue unit at $\bar\pi^b$.

## Heights at all places

At a good prime not above $3p$, $U+T$ retains its nonzero $3$-component and misses $O$, as does $U$. The same vertical normalization proves $c_b(T)$ integral. To include the finitely many old places, use the completed Weierstrass zeta $E_1^*$ of the fixed complex lattice. The logarithmic derivative formula is
$$
              c_b(T)=N\big(E_1^*(U)-E_1^*(U+T)\big).                  \tag{4}
$$
Indeed $d\log h_{b,T}$ has the prescribed residues and purely imaginary periods. The difference of the two translated completed zetas times $Ndz$ has the same properties: its real part is exact by the logarithmic Green function on the torus. A holomorphic differential with purely imaginary periods on the whole lattice is zero. This proves (4) including the constant.

The old coefficients of $E_1^*(U)$ have a fixed denominator. For $S=U+T$, use the [Miller logarithmic derivative and chord formula](2026-12-13-a-degree-two-correction-to-the-genuine-fourier-radical-and-two-conductor-lengths-of-simultaneous-miller-precision.md) with the order $3N$ of $S$. After a fixed good reduction extension at each old place, $S$ has nonzero reduction because its prime-to-old $p$-component retains order $N$. In the good model its coordinates are integral. The vertically normalized logarithmic derivative of the Miller function is integral at the generic point of the good special fiber, and the chord is vertically bounded in the fixed original coordinates. Thus $3N E_1^*(S)$ has bounded denominator at these old places independently of $b,p$. Together with (3) and the divisibility at $\bar\pi$, this proves the assertion on $D$ and bounds all finite contributions to (1).

For the archimedean calculation let $F(Z)=E_1^*(U)-E_1^*(U+Z)$ and use a flat metric on the fixed complex torus. The full one-sided $N$-grid is a rotation and dilation of the period lattice modulo the period lattice. It has spacing $\gg_A N^{-1/2}$; the primitive orbit has $\varphi(N)\gg N$ points. The pole $-U$ is excluded and has distance $\gg_A N^{-1/2}$ from every grid point, by multiplying the difference by $3$ and using $p\ne3$. A disk of radius $r$ contains $O_A(1+Nr^2)$ grid points. Integration of this count near the unique simple pole bounds the primitive average of $\log^+|F|$ absolutely.

For the lower bound, away from its pole $F$ is real analytic and $\partial_{\bar z} F$ is a nonzero constant, by the antiholomorphic linear term of the completed zeta. At every zero at least one component of its real differential has rank one. Compactness and the real implicit function theorem cover the small sublevel sets $\{|F|<\delta\}$ by a fixed finite number of strips of width $O_A(\delta)$ about Lipschitz graphs of bounded length. By packing disjoint disks of radius $\asymp N^{-1/2}$, such a set contains $O_A(N\delta+\sqrt N)$ grid points, also when it contains an actual zero. For $1\le M\le N$, integrate this bound at $\delta=e^{-s}$ from $0$ to $\log M$. The average deficit from $\log M$ of $\log^+|MF|$ is at most $O_A(1+N^{-1/2}\log N)$. Together with the upper bound this gives $\log M+O_A(1)$ for its primitive average. Apply it to $M=N,\sqrt N$ in (4), since $|\bar\pi|=\sqrt p$. The conjugate embedding of $K$ has the same estimates. This proves (1).

## One global tower gives the differential period

Write $h_b=h_{b,T_b}$ in the compatible tower. The divisor of $h_{b+1}/h_b$ is $p^b$ times a principal divisor, its class after division being $[p]T_{b+1}-T_b=O$. Its uniquely normalized $p^b$th root is again an integral formal unit with constant one at the marked place. In particular $c_{b+1}\equiv c_b\bmod p^b$, and their limit is a unit $\eta_p$. For a fixed coefficient $i\ge1$ of a unit power $(1+tV(t))^{p^b}-1$ with $V$ integral, its valuation is at least $b-\lfloor\log_p i\rfloor$ when $i<p^b$, by the binomial expansion. Thus the $h_b$ themselves converge coefficientwise. Their logarithmic differential comparison yields $d\log h_\infty=\eta_p dz$. The constant term is one, so characteristic-zero integration gives (2). Its linear coefficient is a unit, giving an integral inverse to $h_\infty-1$, and the formal logarithm proves the group law. If arithmetic Frobenius acts on the opposite line by the unit $\alpha_p$, then (3) gives $\mathrm{Fr}_p(\eta_p)=\alpha_p\eta_p$. At each finite stage the least residue extension containing $c_b\bmod p^b$ has degree precisely $\operatorname{ord}_{p^b}(\alpha_p)$, by primitivity at $\pi$.

The height and the two local divisibilities are unconditional. Replacing the period in a moment by (2) still requires a bound on the valuation of the original central derivative to deduce whole-primary finiteness for infinitely many different primes.