# Fixed coefficients for the complete marked angle and its oriented Eisenstein square at every good inert prime

Keep $E_1:y^2=x^3+1$, its spherical degree-90 section $S$ for $E_{225}$, and $u_n=S^{(n)}(0)$. The invariant $N_p(0)$ is the integral endpoint of [the complete section](2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md). We give a unit test for it at every sufficiently large inert prime using one coefficient of a fixed germ, and an independent formula for its square using the six oriented Eisenstein terms. The second formula removes all half-weights. The proofs use the true interpolation at the positive integers $1,2$.

Use $x=-4/27$, $v=xt^3$, $W=(1-v)^{-1}$, the two normalized periods
$$
 A={}_2F_1(1/12,7/12;2/3;v),\qquad
 B={}_2F_1(5/12,11/12;4/3;v),\qquad U=A/B,\qquad H=W/B^2 .
$$
The Wronskian reads $(1-3\vartheta)U=H$, where $\vartheta=v\,d/dv$. Put $r=p+1$, $k=r/6$, $h=r/3$, and $b=b_{90}=90p[z^{p+1}]\log(\sigma(z)/z)$. All these primes have $p=6k-1$. By the restricted series for the unfiltered original angle, $N_p(a)\equiv N_p(0)\bmod p$ at every integral $a$. Indeed after the constant $w_r^S$ its summand with index $l\ge2$ has the factor $(p/b)^{l-1}w^S_{lr}$ and therefore positive valuation by the coefficient bound in the cited source. Exactly,
$$
     N_p(1)=[z^r]S,\qquad N_p(2)=p b^{-1}[z^{2r}]S .                 \tag{1}
$$
The tests below read the reduction of this same value. In particular a nonzero test proves finiteness of the entire usual $p$-primary group, whereas reduction to zero does not determine the full characteristic-zero endpoint.

## A single fixed coefficient

Let $F(t)=t^3 f(v)$ be the original half-weight function, $f(0)=1$, and define
$$
              \mathcal H(v)=f(v)\,W(v)\frac{\sqrt{A(v)}}{B(v)^2}
                              \quad(\sqrt A(0)=1).
$$
This is a fixed rational-coefficient analytic germ on the marked branch. Its algebraic factor $F$ comes from the entire theta vector of the section. Then
$$
 N_p(0)\equiv
     -\frac{1050}{b}\,1080^{p-2}x^{h-1}
              [v^{h-1}]\mathcal H(v)\pmod p .                         \tag{2}
$$
The displayed factor is a unit for all the indicated primes.

Indeed the heat normalization and change of residue in [the single-angle source, (1)–(3)](2026-12-09-the-single-marked-theta-angle-and-an-integral-reduction-on-its-jacobi-double-cover.md) give
$$
 u_{2j}=4200\,1080^{j-3}j!\,x^{j/3-1}
    [v^{j/3-1}]\,f W B^{-3/2} U^{j-1/2}
                           \quad(3\mid j).
$$
At $j=r$, the index is $h-1$. The coefficients of $B$ are integral through this degree: the first possible $p$-factor in $(4/3)_i$ occurs at $i=(2p-1)/3$. Those of $A$ are integral here too, since the first possible $p$-factor in $(2/3)_i$ is at $i=h$. The constant terms of the two periods are one. Hence $U^{p+1/2}\equiv U^{1/2}$ throughout this coefficient window, proving the formula for $u_{2r}/p$ using $r!/p\equiv-1$. Finally $(2r)!/p^2\equiv4$ by separating the two complete blocks of units and the factors $p,2p,2p+1,2p+2$. Equation (1) gives (2). In particular the endpoint, which required division by $p$ at the initial heat index $r/2$, becomes an integral test before the first denominator of $A$ at heat index $r$.

## A formula with the original six terms and integer powers of the periods

Use $F_2(t)=t^6 f_2(v)$ and its [oriented sum of six functions from the original Eisenstein values, (5)](2026-12-09-the-six-marked-eisenstein-terms-of-the-joint-hermite-section-for-the-curve-with-coefficient-225.md). Define $G=f_2W/B$ and $C_*=35^2\,6!(-540)^{-6}$. For a series $S$ write $S_i=[v^i]S$. In the full range $0\le i\le 2h-2$ the coefficients $G_i,H_i$ are integral: the last index precedes $(2p-1)/3$ and all old rational-coefficient algebraic series here have good integral expansions away from a fixed finite set. Thus the only possible nonintegral coefficient of $U$ in this range is $U_h=-H_h/p$, by its Wronskian. Define a polynomial $V$ by
$$
 V_i=H_i/(1-3i)\ (0\le i\le2h-2,\ i\ne h),\qquad V_h=0,
 \qquad c_p=-H_h .
$$
In particular $U=V+(c_p/p)v^h$ through this full range as a characteristic-zero coefficient identity. Put
$$
 {\cal D}_p=[v^{2h-2}]G V^2+2c_p[v^{h-2}]G U\log U,\qquad
 T_1=-\frac{1}{C_*(-540)^r x^{h-2}}.
$$
There is an equality in the residue field
$$
                         {\cal D}_p=2c_pT_1\,N_p(0)^2 .                \tag{3}
$$
Every term on the left is evaluated directly modulo $p$. The denominator in the deleted coefficient never appears in this evaluation. The logarithm uses only the short interval below $h$ and can equivalently use $V$ there.

For the proof write $d_p=[t][X^{p-1}](X^3+tX+1)^{(p-1)/2}$. The global Cartier identity (5a) of [the Jacobi-period calculation](2026-12-09-a-jacobi-polynomial-and-fixed-cauchy-moments-for-both-periods-of-the-joint-hermite-test-through-two-digits.md), at the constant output coefficient in $t$, gives $H_h=d_p^2x^{-h}\bmod p$. Indeed the Hasse polynomial is $d_p t J_m(v)$ and $J_m\equiv B$ through index $h$: the first parameter numerator divisible by $p$ in the hypergeometric series terminates its coefficients modulo $p$, before its denominator first encounters $p$. Equivalently use the first-variation formula for $B$ or the coefficient ratio in that source. For clarity the numerator with this first zero corresponds to the rising parameter having numerator $5$ when $p\equiv5\bmod12$, and to that having numerator $11$ when $p\equiv11\bmod12$. Both give $m=\lfloor p/12\rfloor$. Thus $c_p$ is a unit.

The scalar $b$ also has an elementary comparison with $d_p$. In $s=w^6$, $w=x_E^{-1/2}$ for the elliptic coordinate $x_E$, write $D=(1+s)^{-1/2}$, $z=wV_E(s)$, $w\zeta=H_E(s)$, and $\sigma=wL_E(s)$ as in (3) of the complete section. Then $H_{E,i}=-D_i/(6i-1)$ and $6\vartheta\log L_E=DH_E-1$. Up to degree $k$ the only nonintegral contribution to $\log L_E$ is $-D_k/(6kp)$ in that last degree, while $V_E$ and $\log V_E$ are integral there. Replacing $w$ by the inverse function of $z=wV_E(w^6)$ preserves that first divided coefficient modulo integral terms. Consequently
$$
 b=-90D_k=-90\binom{(p-1)/2}{k}=-540d_p\pmod p .
$$
For the last equality the multinomial coefficient of $tX$ once, $X^3$ exactly $2k-1$ times, and 1 exactly $k-1$ times is $d_p=k\binom{(p-1)/2}{k}$, and $6k=1\bmod p$.

From [the joint Hermite formula, (1) and (6)](2026-12-09-mehlers-formula-for-the-two-separate-coefficient-225-angles-on-a-fixed-three-isogeny-curve.md) one has
$$
 u_n^2=C_*(-540)^n\,n!\,x^{n/3-2}
                       [v^{n/3-2}]G U^n \qquad(6\mid n,\ n\ge6).
$$
Let $L=[v^{h-2}]G U\log U$ and $g_1=[v^{h-2}]G V$. At $n=r$ equation (1) gives
$$
               g_1\in p\mathcal O,\qquad
                  g_1/p=T_1 N_p(0)^2-L\pmod p.                       \tag{4}
$$
This uses $U^{p+1}\equiv U(1+p\log U)\bmod p^2$ through degree $h-2<p$ where the inputs are integral. At $n=2r$ the coefficient is
$$
 [v^{2h-2}]G V^{2r}+(2r)c_p\, [v^{h-2}]G V^{2r-1}/p .
$$
Higher powers of the exceptional coefficient have degree at least $2h$. In the first summand reduction gives $G V^2$ in its whole window $2h-2<p$. In the second, $V^{2r-1}\equiv V(1+2p\log V)\bmod p^2$ through $h-2$. Substitution of (4) and the $a=2$ formula of (1) therefore gives
$$
 T_2 b^2N_p(0)^2=[v^{2h-2}]G V^2+2c_p(T_1 N_p(0)^2+L),\qquad
 T_2=4/(C_*(-540)^{2r}x^{2h-2}).
$$
The constants calculated above give $T_2b^2/(c_pT_1)=4$: use $(-540)^r=540^2\bmod p$. This proves (3); hence the two true indices do not cancel the scale of the signed square. Equation (4) also shows that an arbitrary *integral* change of $V_h$ has zero effect on (3), since its change in the high coefficient is a multiple of $g_1$.

## Frobenius on the two old theta generators

The entire Cartier image and the divided calculation in [the canonical isogeny formula (1)–(8)](2026-12-09-the-full-cartier-image-of-the-marked-unary-theta-form-and-its-canonical-isogeny-through-the-first-divided-coefficient.md) also apply to every sufficiently large inert prime, with a common unit allowed on the transformed theta series. Here are the signs and the finite-level extension needed for this assertion.

The two standard symmetric Heisenberg lifts $U_0,V_0$ on $\mathcal O_{E_1}(90[O])$ can be obtained from the ordered half-period basis in $E_1[180]$. For each generator choose a symmetric lift of its half point to the theta group of the squared line and take its square followed by the canonical transfer to the original line. The two choices of symmetric lift differ by $-1$ and give the same result. Replacing both half points by their multiples by the same odd integer $a$ takes the two resulting generators to $U_0^a,V_0^a$: taking that power of either half lift is a symmetric lift of the new half point and transfer commutes with it. This construction is algebraic and commutes with Galois; the symmetric line here is a ninetieth power and is totally symmetric. See [Mumford, Section 3 and Remark 3 on p. 319](https://pazuki.perso.math.cnrs.fr/index_fichiers/Mumford66.pdf), [Robert, Theorem 1.1 and its squared-lift proof](https://www.math.u-bordeaux.fr/~damienrobert/pro/publications/notes/2013-04-theta-sym.pdf), and [Le Fourn, Section 8A and (8-11), for the standard analytic translation law](https://msp.org/ant/2019/13-1/ant-v13-n1-s.pdf#page=201). In that law the standard period basis gives exactly shift and diagonal character on the Fourier basis: translation by $1/90$ multiplies the $\ell$th series by the $\ell$th power of $\exp(2\pi i/90)$ and the normalized $\tau_0/90$-translation shifts its index by one. The normalization of the reduced theta by its Gaussian simply conjugates these two operators.

Write $a=-p$. At every good inert prime Frobenius squared on the old $180$-torsion is multiplication by $a$. This follows from $a_p(E_1)=0$ and the characteristic polynomial on the prime-to-$p$ Tate module; alternatively the cube map on $\mathbf F_p$ is bijective and gives the trace zero directly. Thus $\sigma^2$ takes the two actual lifted operators to their $a$th powers and sends the $90$th root $\zeta$ to $\zeta^{a^2}$. In a basis with $V_0e_j=\zeta^j e_j$ and $U_0e_j=e_{j+1}$ the simple eigenspaces imply $\sigma^2e_j=\lambda_j e_{aj}$. The shift makes all $\lambda_j$ equal. The section $S$ is defined over $\mathbf Q$: in the algebraic frame of the divisor $90[O]$ it is $P_{225}(x_E^3)$ times the canonical section. Hence $\sigma^2c_j$ is a common nonzero multiple of $c_{aj}=c_{pj}$ by evenness. This statement is independent of the common normalization of the coordinates. All these possible constants are units after removing finitely many primes: the old coordinates and all their Galois conjugates lie in one fixed number field, and only finitely many nonzero coordinate ratios occur.

Consequently the transformed Fourier vector $c'_j=\sigma^{-2}c_{pj}$ is projectively the original one at every such $p$. The transported normalized branch $F'$ is a nonzero unit times $F$, so the exact order $6p$ of the complete first Cartier image at the center and the vanishing of the constant term of the canonical trace through the next digit hold there. The common scalar drops out of the divided coefficient because that target constant is zero. No assertion of infinitude for the nonzero values in (2) or (3) follows from the projective invariance.

There is also a fixed coefficient version of the single-angle formula (8) there. Put $M=k-1$, $K_0=3k-1$ and $G_0=fW/B^{3/2}$. Through degree $K_0$ one has $B=J_m\bmod p$, since $K_0<(2p-1)/3$. The reduced complementary ratio with its resonant summand removed has coefficients $H_i/(1-3i)$ for every $i\ne h$ in this window, by differentiating the ratio as in that proof (the omitted primitive only changes the equation in degree $h$). Its coefficient at $h$ does not affect $[v^{K_0}]G_0 V$ since $K_0-h=M$ and $[v^M]G_0=0\bmod p$ by the first Cartier formula. Its short logarithm is simply $\log U$. In particular the two terms of the original undoubled formula can be evaluated with fixed $G_0,H,U$ and the one removed index. Equation (2) gives a single fixed coefficient at the intermediate index $h-1$ for the same unit test. What is still needed is a cross-prime nonvanishing result for this specific marked function or a corresponding higher-precision result.