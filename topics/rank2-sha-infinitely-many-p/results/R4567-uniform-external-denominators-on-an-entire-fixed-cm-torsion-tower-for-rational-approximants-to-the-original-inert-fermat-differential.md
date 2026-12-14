# R4567 — Uniform external denominators on an entire fixed CM torsion tower for rational approximants to the original inert Fermat differential

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-uniform-external-denominators-on-an-entire-fixed-cm-torsion-tower-for-rational-approximants-to-the-original-inert-fermat-differential.md)。以下保留全部证明正文。

# Uniform external denominators on an entire fixed CM torsion tower for rational approximants to the original inert Fermat differential

Let $q=19,37$ and $E=X_0(27):y^2=x^3-432$, $O=\infty$. Let $p$ be sufficiently large and inert in $K=\mathbf Q(\sqrt{-3})$. We replace the moving characteristic-zero Hasse poles of the actual [rational harmonic approximants](../notes/2026-12-14-linear-pole-growth-at-all-precisions-for-the-actual-inert-fermat-differential-by-two-ended-logarithmic-interpolation.md) by the nonzero points of $E[N]$, where $N=p+1$. The replacement is congruent to the actual traced differential divided by $\omega$ at prime-to-$pN$ division points to the specified precision. Its values on an entire fixed prime-division tower have one common finite denominator independent of the layer of that tower. The estimates include the contributions of primes dividing $N$, of the old level, and of the interpolation denominators.

Use $d=p^2-1$, $H\ge2$, $b=\lceil H/d\rceil$, $L=H-1+b$, $M=2(p+1)L$, $s=H-\lfloor\log_p H\rfloor-1$. Fix $1\le h\le s$. Set $k=M+h$, $U=k(N^2-1)$, and write $g$ for the rational function constructed below. The true $f=\beta/\omega$ uses $\beta=\sum_{j=1,q,q^2}e_j(\pi_j)_*\alpha$ with $\alpha=\mathcal H_{q,p}\,dQ/(p\delta Q)$ and $\omega=dx/(2y)$, in the [division-trace normalization](../notes/2026-12-14-division-averages-of-the-original-inert-fermat-differential-interpolate-one-elliptic-function-on-a-fixed-global-point-lattice.md). There is a fixed integer $C_q\ge2$, independent of $H,p$, for which the following hold, increasing it by a fixed power when needed.
    
* The poles of $g\in\mathbf Q(E)$ belong to $E[N]\setminus\{O\}$, with order at most $k$. At every integral point whose reduction avoids the nonzero $N$-torsion, including every point reducing to $O$, $g\equiv f\bmod p^h$.
* For every split prime $\ell=a\bar a$ prime to $C_q pN$ and every $j\ge0$, all $g(T)$, $T\in E[a^j]$, simultaneously belong to $\mathcal D^{-1}\overline{\mathbf Z}$, with the single denominator
$$
       \mathcal D=C_q^{\,U+dL+H+1}\,p d\,
                      \operatorname{lcm}(1,\ldots,H)\,N^k.              \tag{1}
$$
Thus the normalized trace to $O$ at that layer has denominator dividing $\mathcal D\,\ell^j$ in $\mathcal O_K$.
* At every complex embedding the same values satisfy
$$
 \log^+ |g(T)|\ll_q U\log(p+2)+dL\log(U+2)+H+kj\log\ell .            \tag{2}
$$
In particular the fixed-tower spectral reading of the two original derivatives has an entirely explicit exterior height budget. No factor from the intersection of a variable Hasse pole with these points occurs.

## Integral Hasse lifts and true cusp coefficients

On the old source choose a level-one integral Hasse lift $A_p$ of weight $p-1$ with constant term exactly one. One construction is to express the Hasse polynomial of the short Weierstrass model in $E_4,E_6$ modulo $p$, use integer representatives between $0$ and $p-1$ for the coefficients, then correct the constant term by adding an integral multiple of $p$ times one monomial of the same weight. The Hasse polynomial is the coefficient of $x^{p-1}$ in the $(p-1)/2$ power of the cubic, with the usual unit differential scaling; it has Tate expansion one modulo $p$. Such a monomial exists for every $p\ge5$. There are $O(p)$ terms; the final integer coefficients are $O(p^2)$. Hence $A_p$ and its reciprocal have integral Fourier coefficients at infinity. One may equally obtain the Hasse polynomial from the characteristic-$p$ level-one ring of modular forms. This choice removes the rational Eisenstein normalization denominators without modifying the fixed old theta data.

Use the actual power differences $J_l$ and coefficients $c_l$ of the harmonic approximant, replacing its Hasse lift by $A_p$. Thus the rational form on the source is
$$
              \alpha_H=(p d\delta)^{-1}
                   \sum_{l=b}^{L}c_l J_l A_p^{-2(p+1)l}\,dQ/Q,
$$
with precisely its old projections. Its completed-ordinary congruence to $\alpha$ modulo $p^s$ is unchanged: $A_p\equiv1\bmod p$ at the Tate cusp, and its contribution to the two logarithms cancels. Integral $q$-expansion and the consecutive-approximation argument give the global ordinary congruence as before. On tame fine level the Hasse zero is simple in the special fibre, hence each of the new characteristic-zero zeros is an unramified section in its supersingular residue disc. The rational function
$$
                  f_H=\omega^{-1}\sum_j e_j(\pi_j)_*\alpha_H
$$
has pole order at most $M$ on each individual branch. Near each supersingular label on $E$, it is a sum of terms $(t-z)^{-M}$ times integral series, with $z\in p\mathcal O_{\rm ur}$ in an integral parameter centred at its torsion lift. Indeed after clearing the common Hasse power the numerator is $p$-integral by the harmonic congruence and the integral expansion principle. Each $\pi_j$ is étale at these geometric noncuspidal points; distinct poles in the same residue disc are treated separately. All cusps are regular for $f_H$.

We give the estimates on the first $U+1$ cusp coefficients used below. Up to an enlargement of $C_q$, a common denominator for their Laurent reconstruction after passage to $t=-x/y$ divides
$$
            C_q^{\,O_q(U+dL+H+1)}p d\,\operatorname{lcm}(1,\ldots,H).
                                                                    \tag{3}
$$
Their logarithmic complex size is $O_q(U\log(p+2)+dL\log(U+2)+H)$. Here the fixed constants in the exponent of (3) can be absorbed into the choice of $C_q$.

For details, at any cusp above $O$ the expansion of each fixed-level harmonic theta factor of degree $dl$ is a finite combination of sums on cosets of a fixed rational lattice, with polynomial $(x\pm iy)^{dl}$ in fixed complex linear coordinates. To see this, write the old finite characters as functions on residue classes. Under translation their theta functions acquire fixed roots of unity. Under inversion apply Poisson summation on the fixed lattice: the Fourier transform of a Gaussian times a harmonic power is a Gaussian times the same degree harmonic power on the dual lattice, times a root of unity, a fixed lattice-volume factor, and the weight power of the modular parameter cancelled by the slash operation. The formula follows by applying the linear harmonic differential operator to the Gaussian, with no factorial coefficient. For the general weighted transformation see [Elkies and Kominers, Weighted generating functions, §2](https://indico.ictp.it/event/a10157/session/3/contribution/2/material/0/0.pdf). A fixed word in translation and inversion suffices at each of the finitely many cusps. The old operators, also fixed, use only finitely many rational matrices, fixed cusp widths and their determinant powers. Thus the initial $O_q(U+1)$ coefficients have denominators dividing $C_q^{O_q(dl+1)}$ and absolute values at most $(C_q(U+2))^{O_q(dl+1)}$ at all conjugates; the usual coefficient count is bounded by a fixed power of $U+2$. Fixed widths may require a root of $Q$; taking the sum over branches of the degeneracy trace recovers integral exponents at the target cusp. Each pullback of a level-one denominator in the cusp coordinate has, apart from a fixed number to a weight power, the shape $A_p(\zeta Q^{e_1/e_2})$ with fixed positive $e_1,e_2$ and $\zeta$ a root of unity. Its reciprocal has integral coefficients in that local variable. On a circle $|Q|=c_q(p+2)^{-C_q}$ in the relevant common cusp root, it has absolute value at most two after removal of the fixed frame factor: $E_4,E_6=1+O(Q)$ and there are $O(p)$ monomials, of coefficients $O(p^2)$ and degree $O(p)$. Cauchy's estimate bounds the logarithmic contribution of its inverse powers by $O_q(U\log(p+2)+M)$ to the required finite coefficients. The coefficients $c_l$ have common denominator $\operatorname{lcm}(1,\dots,H-1)$ and logarithmic size $O(H+b)$ by their explicit binomial formula. The fixed target differential frame is invertible at the cusp; its normalization has only fixed denominators.

Finally $Q$ as a function of the fixed target parameter $t$ has coefficients with denominators dividing $C_q^{O_q(n+1)}$ through order $n$, and converges with bounded exponential coefficient growth. Indeed $j^{-1}$ is a fixed rational function on $E$, has a simple zero at this width-one cusp, and has a convergent integral expansion in $t$ away from finitely many fixed primes, with at most such exponential denominators there by the rational formula. The inverse of the level-one expansion $j(Q)^{-1}=Q+\cdots$ has integer coefficients and positive complex radius. Composing and inverting a fixed unit frame preserves the stated bounds. This proves (3) and the size estimate.

## Moving every pole to division points

Let $\psi_N$ be the standard division polynomial on $E$, with the even case including the factor $2y$. Its divisor is
$$
 \sum_{T\in E[N],\,T\ne O}[T]-(N^2-1)[O].
$$
Its leading coefficient in $t=-x/y$ is $N$ up to sign. Form $P_H$ by matching the Laurent expansion of $\psi_N^k f_H$ at $O$ through the constant term in the basis of $L(UO)$ given by $1,x^i,yx^i$ with pole orders at most $U$. Match all pole orders available (every order from $2$ through $U$) and the constant, omitting order one. The new rational approximant is $g=P_H/\psi_N^k$. It is regular at $O$. The finite procedure uses the true coefficients through degree $U$ of the rational harmonic approximant after all three proper pushforwards.

At the study prime $\psi_N$ has a simple integral zero at every nonzero $N$-torsion centre. In a parameter $t_s$ at a supersingular centre its $k$th power is a unit times $t_s^k$. For each of the actual pole branches, the negative Laurent terms of $t_s^k(t_s-z)^{-M}$ have valuation at least $k-M+1$ since $z\in p\mathcal O$. Multiplication by an integral series preserves this assertion. Modulo $p^h$ the differential quotient $\psi_N^k f_H$ consequently extends across every such centre. It is already regular elsewhere except for the allowed pole $UO$. More formally the expansion in the completed integral punctured neighbourhood is regular modulo $p^h$ at every missing point, so the resulting section glues on the proper curve modulo $p^h$. This can also be seen by algebraic formal patching on the completed local rings at the finitely many smooth special-fibre points. Now $H^1(E,\mathcal O(UO))=0$ on the good special fibre. The indicated monomial basis is an integral basis and lifts the full space modulo $p^h$. Its principal coefficients in the orders $U,\ldots,2$ and its last constant fix every element; the remaining order-one coefficient is automatically the one of this element. Therefore $P_H$ represents that global section modulo $p^h$, including the omitted coefficient. Division returns the promised congruence anywhere the reduction misses $E[N]\setminus\{O\}$; on the residue disc of $O$ use $t^U$ to clear the common pole first. The reduced $t^{N^2-1}\psi_N$ is invertible on that disc because $p\nmid N$.

We detail the size of this reconstruction. The division polynomials have integral coefficients in the chosen model. In the complex embedding their factorization into $x-x(T)$ for opposite pairs, with the additional $y$ factor at even $N$, bounds the logarithm of each coefficient and the polynomial $\ell^1$ norm by $O_E(N^2\log(N+2))$. Indeed the nonzero $N$-division points in the period lattice have distance at least $c_E/N$ from the origin, giving $|x(T)|=O_E(N^2)$. The $k$th power therefore contributes $O(U\log(N+2))$ to the logarithmic size of the needed Laurent coefficients. This estimate uses a fixed sufficiently small cusp circle, after its pole has been removed. The required coordinate denominators have at most an additional $C_q^{O(U+1)}$ cost. To see that recovering the $P_H$ monomials entails no quadratic-height triangular solver, write $z=x^{-1/2}$ with leading term $t$. Then $x=z^{-2}$, $y=-z^{-3}\sqrt{1-432z^6}$ and $t=z/\sqrt{1-432z^6}$. The even Laurent part is read as a polynomial in $z^{-2}$; the odd part after dividing by the displayed square root is read in the odd negative powers of orders at least three. The omitted order one does not affect any higher pole, or the constant. Substitution and division by this fixed unit cost only exponentially bounded coefficients and powers of fixed denominators through order $U$. The coefficients of $P_H$ now have the common denominator (3) and logarithmic size
$$
             O_q(U\log(p+2)+dL\log(U+2)+H).                            \tag{4}
$$

## Uniformity over the whole division tower

At a finite place of good reduction outside the fixed constants, scale the numerator by (3). In the affine integral Weierstrass model this is an integral polynomial of pole order at most $U$. At a place of residue characteristic outside $\ell$, a nonzero $T\in E[a^j]$ retains its $\ell$-power order. No point in the closure of $E[N]$ can have this reduction, since $(\ell,N)=1$. The vertical content $c_v$ of $\psi_N$ is nonnegative, and $c_v\le v(N)$ by the first Laurent coefficient at $O$. After removing that content, any zero on the good integral model away from $O$ belongs to the closure of its characteristic-zero horizontal zero divisor. For example this follows from the divisor of the rational function on the regular model, applied in the local ring at the special-fibre point; the vertical component has been removed. Hence $v(\psi_N(T))=c_v$ at the points in question. This argument covers places dividing $N$ without requiring the $N$-kernel to be étale there.

At a place above $\ell$, the same argument applies if the reduction of $T$ is nonzero. When $T$ reduces to $O$ the series $t^U P_H$ is integral after the same scaling, and $t^{N^2-1}\psi_N$ has unit constant since $\ell\nmid N$. There is no dependence on the depth of $T$ in the formal group. At $O$ itself use its leading quotient, paying at most $N^k$ at all places together. At a fixed old place, pass to a fixed finite extension where $E$ has good reduction; this exists since $j(E)=0$. The fixed admissible Weierstrass coordinate change and the fixed differential scaling cost at most $C_q^{O(U+1)}$ on the numerator. The transformed division polynomial differs from that on the good model by a fixed scalar to the power $N^2-1$, by its divisor and leading Laurent coefficient. The same argument on that model, using its integral general-Weierstrass division polynomial, gives (1) after increasing $C_q$. No bound for the absolute ramification of the field of the moving torsion point is needed.

For the complex comparison use the continuous Green normalization of the archimedean local height $\lambda_\infty$ on $E$, with a logarithmic pole at $O$. The usual multiplication identity is
$$
 \log|\psi_N(P)|=N^2\lambda_\infty(P)-\lambda_\infty([N]P)+O_E(N^2).
$$
To verify the constant and the size of its normalization, the difference of the two sides is harmonic with removable singularities by the division divisor and the canonical Green equation. Evaluate the constant as $P\to O$, using the leading term $\pm N t^{-(N^2-1)}$ and $t([N]P)\sim Nt(P)$. For the general division-polynomial and local-height relation see [de Jong and Müller, Canonical heights and division polynomials](https://www.math.uni-hamburg.de/home/js.mueller/CanHtsDivPolys.pdf). The Green function is bounded below. Combining (4) with compactness away from $O$ and the fixed Laurent expansion at $O$ gives
$$
 \log |P_H(P)|\le U\lambda_\infty(P)
                  +O_q(U\log(p+2)+dL\log(U+2)+H).
$$
Finally $E[a^j]=a^{-j}\Lambda/\Lambda$ on the fixed complex lattice. For $T\ne O$ of this kernel $[N]T\ne O$, and its distance from $\Lambda$ is at least the shortest nonzero lattice length times $|a|^{-j}$. The same holds at conjugate embeddings with $a$ replaced by $\bar a$. Thus $\lambda_\infty([N]T)\le j\log|a|+O_E(1)$. The pole order $U=k(N^2-1)$ of the numerator cancels the contribution $kN^2\lambda_\infty(T)$ up to a bounded multiple of $k$, and yields (2). The case $T=O$ uses the leading coefficients directly. This proves the tower bounds without a general separation inequality for algebraic numbers of increasing degree.

## Applying the budget to both original derivatives

Take $b_0=a^e$ as in the [fixed external tower theorem](../notes/2026-12-14-one-fixed-prime-to-study-cm-division-tower-recovers-both-original-fermat-derivatives-at-a-positive-upper-proportion-of-inert-primes.md), using the present letter $b_0$ to distinguish it from the interpolation index $b$. Apply that theorem's degree-$R$ spectral polynomial $Q_R$ to the actual normalized full-fibre traces $\mathcal B_{b_0}^i g(O)$, $0\le i\le R$. Write $s_R=\sum_{0\le n<R}v_p(\bar b_0-b_0^{n+1})$, and let $E_R$ denote its proved tail precision for $f$. The rational-over-$K$ finite number $Z=Q_R(\mathcal B_{b_0})g(O)$ satisfies
$$
 v_p(Z-\lambda)\ge \min(h-s_R,E_R),\qquad
 \lambda=-\frac{288\deg\Phi}{q c_M}
             \frac{\log_p\gamma}{p^2\delta^2}\,B'_q(0).
$$
It has the actual common denominator
$$
       \mathcal D\,(Nb_0)^R\prod_{n<R}(\bar b_0-b_0^{n+1})             \tag{5}
$$
in the sense that multiplication by this nonzero element of $\mathcal O_K$ is integral. Its absolute logarithmic height satisfies
$$
 h(Z)\ll_q U\log(p+2)+dL\log(U+2)+H+
                (k eR+e(R+1)^2)\log(2\ell).
$$
Indeed the normalized trace averages do not increase the largest complex absolute value, and the normalized polynomial has coefficient norm at most $\prod_{n<R}(1+|\nu_n|)/|1-\nu_n|$ with $\nu_n=b_0^{n+1}/\bar b_0$. All factors with $n\ge1$ have a bounded product for $|b_0|\ge\sqrt2$ and the first costs at most $O_K(|b_0|)$ since $b_0-\bar b_0$ is nonzero in the fixed imaginary quadratic lattice. Combine this with (1), (2) and (5). In the unnormalized polynomial $\prod_{n<R}(1-\bar b_0 b_0^{-n-1}T)$ the filter adds only the fixed prime $\ell$ to the possible denominator support; its explicitly known value at $1$ then multiplies $\lambda$. Precision increases by taking $H,R$ to infinity as specified in the fixed-tower theorem. The bounds on these actual algebraic readings exceed the study-place precision budget needed for a product-formula nonvanishing proof. In particular the change of poles does not give a uniform upper bound on $v_p(B'_q(0))$.
