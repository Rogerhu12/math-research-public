# A true degree-four cap jointly pins both four-cycles and annihilates the sixteenth mixed waist harmonic

Take $\lambda=1/2$, $d=4$, $\alpha_0=9/8$, $T=\pi/2$, $p=4/25$ as in R204. For every sufficiently small $\varepsilon>0$ there is a true R198 longitude-reflecting upper disk whose actual complete four-return obeys
$$ G^4(\pm p)=\pm p+T,\qquad (G^4)'(\pm p)=1, $$
and whose physical mixed shape coordinate at the waist has **exactly zero sixteenth sine coefficient**. This adds a physical matching row to R204. Its controls are the radial action parameter $\alpha-\alpha_0$, the non-Neumann standing $m=16$ amplitude $\tau$, and the intrinsically Neumann $m=20$ amplitude $\sigma$, all $O(\varepsilon^2)$. Its leading real $m=4$ field and its finite eight-visit Jacobian gap are unchanged. Each disk is exactly isometric to its selected rotational metric. The other odd waist harmonics still have to vanish on the same finite disk to close it.

## The geometric mixed Neumann response

Use real cosine standing modes normalized to physical $b_m(0,\theta)=\cos(m\theta)$, with their own mixed sine components. The R198 auxiliary incoming is the sum of their true baseline incoming banks with amplitudes $\varepsilon,\tau,\sigma$ for $m=4,16,20$. In particular the $m=16$ incoming includes its mixed sine term. Divide R176's $(y,r)$ by the fixed $a=\lambda^{-1/2}$; write $H_e=H/a=h/(1+4U^2)$ and $C=-4h y_g U/(1+4U^2)$, with $(h,y_g)$ now the *unit-initial-value* geometric auxiliary solutions and $U=hy_g'-h'y_g$. Also $\ell=h'/h$, $q=1-(81/64)\operatorname{sech}^2x$, $k=\operatorname{sech}^2x/4$. The two real Neumann scalar profiles at $\alpha_0$ are
$$ l=\operatorname{sech}^4x,\quad v=\operatorname{sech}^{20}x(1-43\tanh^2x),\qquad
 t_l=(l'-\ell l)/4,\quad t_v=(v'-\ell v)/20. $$
They solve their separated radial equations, have value one and derivative zero at zero, and decay at the physical pole.

For the mixed coefficient use a unit complex input with indices $-4$ and $20$ and keep the resulting complex index $16=20-4$. Its physical real cosine/cosine displacement coefficient is one half the real part of this complex-amplitude mixed field times $e^{16i\theta}$; this normalization follows by expanding each cosine into its two half-amplitude exponentials. After annihilating the sixteenth mixed waist sine row, the separated second-order R176 pair $(y_2,-it_2)$ for this complex coefficient has the exact forced equations
$$
 y_2'=\ell y_2+16t_2+CN,\quad
 t_2'=-\ell t_2+16q y_2-16N,\qquad
 N=\frac{2(q l v+t_lt_v)}{H_e},\quad t_2(0)=0 . \tag{1}
$$
The product of the two mixed first-order Fourier amplitudes is $(-it_v)(it_l)=t_vt_l$, giving the sign shown. The pole condition is the true decaying one. This Neumann solution is unique because the homogeneous regular $m=16$ mode $Z$ has $Z(0)=1$ and $Z'(0)\ne0$, by R204. With $B=(Z'-\ell Z)/16$ one has $(Zt_2-B y_2)'=-(16Z+BC)N$. Thus
$$ y_2(0)=-B(0)^{-1}\int_0^\infty(16Z+BC)N\,dx . \tag{2}$$
This computation selects the actual shape coefficient after the $m=16$ physical waist row is eliminated. An arbitrary choice of an $m=16$ homogeneous addition would alter the answer.

## The complete mixed four-return

On the positive outgoing meridional ray the actual angular speed is $(c-z)/(1+b)$, $c=\sqrt{-q}$. With $S' =c$, the linear coefficient functions for the signed input modes before multiplication by their angular phases are
$$ V_l=(-cl-it_l)/H_e,\qquad V_v=(-cv+it_v)/H_e. $$
The direct mixed velocity from (1) and the quadratic speed terms is
$$ V_2=\frac{-cy_2+it_2}{H_e}
 +\frac{2clv+i(t_l v-t_v l)}{H_e^2}. $$
Let $E,F,D$ be the coefficients in the waist-to-turn positive angular map for $-4,20,16$ respectively, initially zero. Differentiating the actual angular ray ODE twice in the two input directions gives
$$
 E'=V_l e^{-4iS},\qquad F'=V_v e^{20iS},\qquad
 D'=V_2 e^{16iS}-4i E'F+20i F'E . \tag{3}
$$
The two products in the last line are the changes of phase along the actual first-order displaced ray. Longitude reflection gives the negative ray coefficients $-\bar E,-\bar F,-\bar D$, with opposite zero-order angular shift. Thus (3), inversion and composition determine the eight real legs of $G^4$ with no turning-phase convention for waves: these are the geometric characteristic maps themselves.

More explicitly, denote a two-parameter angular map by $(A,E,F,D)$, where $A$ is its baseline shift and the other entries are the signed Fourier coefficients above. For $f\circ g$,
$$
 E=E_g+E_f e^{-4iA_g},\quad F=F_g+F_f e^{20iA_g},
$$
$$
 D=D_g+D_f e^{16iA_g}
 -4i E_f e^{-4iA_g}F_g+20i F_f e^{20iA_g} E_g .
$$
The polynomial inverse follows by setting the composed coefficients to zero. Compose the inverse negative leg after the positive leg and then iterate its resulting map four times. The certified complex coefficient $D_4$ satisfies
$$ .007153<\operatorname{Re}D_4<.007154,\qquad |\operatorname{Im}D_4|<3\cdot10^{-9}. \tag{4}$$
Each of the $-4,20$ first-order full four-return coefficients vanishes by the geometric sum of the four unperturbed angular phases. At mixed order the other pair of signed inputs yields frequency $24$ or its conjugate. Its direct mixed velocity cancels in the geometric sum since $24(2S_*)=3\pi$. For the phase-composition part a short argument accounts for all of this nonresonant frequency, even with the inter-iterate phase corrections in (3). For a circle map $G=G_0+O(\varepsilon,\sigma)$, $G_0$ a translation by $T/4$, its fourth iterate commutes with $G$. When the full fourth iterate is the identity modulo the period at zeroth order and has zero first variations, the bilinear displacement at the next order commutes with $G_0$, by comparing the two compositions. Its Fourier coefficients can therefore have only indices divisible by $16$. This excludes $24$. The same argument shows that pure $m=4$ and pure $m=20$ quadratic inputs affect the four-return at that order only by constants: their possible nonzero frequencies $8,40$ are excluded. A constant angular displacement has zero contribution to the logarithmic derivative.

It follows that the mixed $\varepsilon\sigma$ coefficient in the logarithmic derivative at $p$, *after eliminating the sixteenth physical mixed waist row*, is
$$ K=\frac12\operatorname{Re}\big(16iD_4 e^{16ip}\big),\qquad |K|>.0285 . \tag{5}$$
Here $\sin(16p)>1/2$ by R204 and (4) makes the possible imaginary contribution negligible. This is a joint-rank coefficient of the actual ray and physical trace rows.

## Finite solution of all three rows and the inverse power of amplitude

Write $u=\alpha-\alpha_0$, and let $A,L,B_{16}$ denote respectively the four-return displacement defect at $p$, its logarithmic derivative there, and the sine coefficient of the physical normalized waist mixed field. With the conventions above $B_{16,\tau}=Z'(0)/16\ne0$, and at the zero field $A_u=4\pi$, $L_u=B_{16,u}=0$. The $m=4$ and $m=20$ columns vanish to first order in these three defects: they are Neumann seeds and their four-return phase sums vanish. Set
$$ \widehat L=L-\frac{L_\tau}{B_{16,\tau}}B_{16},\qquad
 J=\begin{pmatrix}4\pi&A_\tau\\0&B_{16,\tau}\end{pmatrix}. $$
The matrix $J$ is invertible and $\widehat L$ has no linear term. For the mixed $\varepsilon\sigma$ term the subtraction precisely makes the Neumann selection (1): adding a multiple of the regular $m=16$ homogeneous standing mode to cancel its raw waist coefficient changes the ray row by that same multiple of $L_\tau$. The displacement control $u$ has no first-order derivative effect on $L$ or $B_{16}$. Pure $\varepsilon^2$ or $\sigma^2$ produce no $B_{16}$ and have zero logarithmic derivative as just proved.

Here are the regularity and remainder details. At each fixed nearby $\alpha$ expand the R198 enlarged equations to second order in the three incident amplitudes. The baseline incoming inverse and polar chart give the actual first and second linear coefficient solutions; they have finitely many angular frequencies. Their coefficient norms can be taken uniformly in $\alpha$, and their values on the compact belt depend smoothly on $\alpha$: each finite Fourier radial equation uses its uniformly invertible true far Dirichlet chart followed by a nonsingular finite incoming matching at the waist. Smooth dependence of the far bounded operators follows also by differentiating the geometric ODE at a fixed far cut and the exponentially asymptotic linear ODE there, with the same positive gap. In more detail $h$ is independent of $\alpha$; for $y_g$ use the two far solutions $e^{\pm x}$ times bounded corrections (allowing an $x e^{-2x}$ correction on the growing branch). The integral equation for $e^{-x}(y_g,y_g')$ and its $\alpha$ derivatives has integrable kernels after the constant growing/decaying splitting since $q+k-1=O(e^{-2x})$ also after parameter derivatives. The growing amplitude stays strictly positive. Hence the ratios defining $H,C$, their bounded logarithmic or ordinary coefficient derivatives, and the exponentially decaying normalized comparison coefficients in the weighted polar problem vary smoothly with uniform bounds. For finitely many physical angular modes the decaying pole solution and the inhomogeneous regular solution follow by the same bounded-inverse perturbation, also for the second-order forcing.

The sum of the first two auxiliary coefficient solutions, with quadratic coefficients in the ordinary (non-factorial mixed) convention, satisfies the exact auxiliary equations up to smooth residuals $O(\eta^3)$, $\eta=|\varepsilon|+|\sigma|+|\tau|$. Its incoming is exact and weighted polar residuals have the same bound. This follows by Taylor expanding the smooth coefficients $n_b,n_z,\bar e,\bar f$ on the small uniformly bounded normalized fields. These finite-mode coefficient solutions and their first radial derivatives are bounded in every fixed lower norm needed here, including the R173 polar weight. To bound the difference from the true solution, use the R198 difference estimate at angular orders through five, taking for instance $s\ge14$ for the true small solution. In the second equation leave the small true coefficients $e,f$ on the highest angular derivatives of the difference. The remaining differences of coefficients multiply only low background derivatives or the smooth approximate solution and its derivatives. After commuting at orders $j\le5$, any commutator has at most $j$ derivatives on the difference, with coefficient derivatives through $j+1$ small and bounded in the required compact and far scaled suprema. Terms differentiated in $x$ in the scalar elimination have the one angular inverse $I$: substitute the first-order equations and use $I(C v_\theta)=P_0^\perp(Cv)-I(C_\theta v)$, including commuting parity projections as in R198. The two backward mean estimates retain the same small factors; the additional order-three defects give bounded backwards integrals, since on the far end their true scaled products decay exponentially. The weighted polar cutoff estimate is the same perturbative full inverse, with the smooth residual added. Absorption yields $O(\eta^3)$ in compact $L_x^2H_\theta^5$; the first-order equations then yield $O(\eta^3)$ for the compact radial derivative in $L^2H^4$ and for the compact $C^2_\theta$ trace. The R204 fixed turning interval coordinate transfers the expansion with the same cubic error to the angular map and its first angular derivative. These estimates also give the needed uniformity for the linear and quadratic coefficients as $u$ varies. Uniqueness/compactness as proved in R198--R204 gives continuity, sufficient for the finite-dimensional existence argument.

In particular, with $v=|u|+|\tau|$ and $s_0=|\varepsilon|+|\sigma|+v$, for uniform constants on a fixed small neighborhood,
$$
 (A,B_{16})=J(u,\tau)^t+R_1,\qquad |R_1|\le C s_0^2,
$$
$$
 \widehat L=K\varepsilon\sigma+R_2,\qquad
 |R_2|\le C\big(s_0^3+v s_0\big).
$$
All the terms quadratic in just $\varepsilon,\sigma$ were accounted for explicitly. Define the continuous map
$$ ((u,\tau),\sigma)\longmapsto
 \big(-J^{-1}R_1,\ -R_2/(K\varepsilon)\big).
$$
Take $|(u,\tau)|\le C_1\varepsilon^2$, $|\sigma|\le C_2\varepsilon^2$. First choose $C_1$ large enough to cover the first output when $s_0\le2\varepsilon$. Then choose $C_2$ large enough for the second output, whose norm is at most $C'(1+C_1)\varepsilon^2$ after division by $\varepsilon$. Finally shrink the positive $\varepsilon$ range so that $s_0\le2\varepsilon$ on this whole box. Brouwer gives a fixed point and hence $A=L=B_{16}=0$ simultaneously. The exact longitude reflection pins $-p$ with reciprocal unit multiplier. The argument pays the order-$\varepsilon^{-1}$ inverse explicitly and does not assert a bound at $\varepsilon=0$ or a global matched waist.

## Integer certificate and the infinite polar tail

The standalone [arithmetic_d4_joint_waist_return.js](../scripts/arithmetic_d4_joint_waist_return.js) has SHA-256 cbeba0a673a3bcc7aa47cb35da664311e51a26e0e4088859aa09315933281ba0. Its one-line successful JSON output with final LF has SHA-256 4ab805e382c74d4bd94989dfc90dc1b6e2100e7e9a08739a355772e9ba2a9f85. It uses rational outward-rounded dyadics of precision 100 bits. The R204 hypergeometric evaluation for $Z'(0)$ now takes 100 terms and checks $|F(1/2)|>6\cdot10^{-7}$. On $[0,2]$ the first-order ODE of $(\tanh x,h,h',y_g,y_g',Z,Z')$ and the primitive in (2) is integrated by 512 steps of length $1/256$ using seventh-degree point Taylor polynomials and eighth-order interval remainders. At every step the Picard first-exit box verifies strict componentwise vector-field bounds before its Taylor remainder is used.

Here is an independent exterior bound for (2). For $x\ge2$, $h\le e^{x/2}$, $|h'|\le e^{x/2}/2$, $0<y_g\le e^x$, $|y'_g|\le e^x$ by comparison with the corresponding constant-coefficient equations and the established positivity of $y_g$. Thus $H_e^{-1}\le10e^{3x}$, $|C|\le e^{3x/2}$, $|\ell|\le1/2$ and $|q|\le1$. The explicit profiles give $|l|\le16e^{-4x}$, $|t_l|\le19e^{-4x}$, $|v|\le4.6\cdot10^7 e^{-20x}$ and $|t_v|\le6\cdot10^7 e^{-20x}$. Consequently $|N|\le4\cdot10^{10}e^{-21x}$.

For $u=(1-\tanh x)/2<.02$ use $Z=e^{-16x}F(u)/F(1/2)$ from R204. Up to $j=18$ the absolute hypergeometric coefficient ratio is at most $20/j$. For $j\ge19$ it is less than one. Therefore $|F(u)|<2$, $|F'(u)|<32$: bound the initial block by $e^{20u}$ and $20e^{20u}$, respectively, and the remaining block by geometric sums starting with $(20u)^{18}/18!$ and its differentiated bound. This gives $|Z|\le4\cdot10^6e^{-16x}$, $|Z'|\le8.1\cdot10^7e^{-16x}$ and $|B|\le6\cdot10^6e^{-16x}$. The product in (2) is bounded by $2.8\cdot10^{18}e^{-35.5x}$ and its integral from two is less than $10^{-10}$ (even $e^{70}>2^{100}>10^{30}$ suffices). The script enlarges the compact integral by this full signed tail before division by $B(0)$.

For (3) use $w\in[0,\pi/2]$ with $x=\operatorname{arsinh}(\sqrt{17}\sin w/8)$. Then $dx/dw=c=(\sqrt{17}/8)\cos w\,\operatorname{sech}x$ and $dS/dw=c^2$. This removes the square-root turn from all differentiated coefficients, including at the endpoint. The code integrates the geometric fields, (1), the phase $e^{4iS}$ and all three complex equations (3) in the rescaled interval $2w/\pi\in[0,1]$, with 256 steps using sixth-degree point Taylor polynomials and seventh-order interval remainders. Series division and the square root of $1-\tanh^2x$ are verified interval recursions with strictly positive denominators. The rational decimal bracket for $\sqrt{17}/8$ is verified by integer squaring; the bracket for $\pi$ is checked by alternating rational sums in Machin's formula. The resulting endpoint $S_*=\pi/16$ makes the exact composition phases eighth roots of unity. Outward complex interval composition gives (4); no empirical mesh convergence enters the rank test.
