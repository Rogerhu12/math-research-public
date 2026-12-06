# The locked angular return and its spatially varying first phase

Use the actual $c_*$ and the two exact analytic angular labels of [R516](../results/R516-two-analytic-angular-labels-and-the-differential-at-the-actual-physical-lock.md). Write $u$ for the **normalized true southern label**, of period $2\pi$, $\omega=2\pi\alpha$, $\alpha=(-1114+3\sqrt3)/1693$, and $R f(u)=f(u+\omega)$. With the complete directional integrals of the [material finite-part formula](2026-12-07-e68bc6c3-R515-directional-optical-phase-primitive.md), the first phase is $a/j$, $a=-(U_-+U_+\circ R)/6$, in the signed rotation convention. Here and below $g\circ R$ means $g(u+\omega)$. Its mean is $\bar a=2\pi b$. The slow foot starts at $u$, the fast foot at $u+\omega$, and their northern angle is the same. This order is the signed return of R518. What remains is
$$
 a=a_{\rm mat}-(e\circ R-e),\qquad e=-C_S/6.
$$
For the Fourier convention $\widehat f_j=\int f(u)e^{-iju}\,du/(2\pi)$, solve $g\circ R-g=\bar a-a$. The explicit solution has mean zero,
$$
 g=e-\sum_{j\ne0}\frac{\widehat a_{{\rm mat},j}e^{iju}}{e^{ij\omega}-1}.
$$
If the full slow-leg coefficients $z_j$ already contain the end values, the signed convention gives $a_j=(z_j+e^{ij\omega}\overline{z_j})/3$ for $j>0$. The corresponding **full** $g_j$ is $i\operatorname{Re}(e^{-ij\omega/2}z_j)/(3\sin(j\omega/2))$. This version uses the complete $z$ once.

## The actual southern end

Let $x=3\theta$ be the normalized physical angle. Write $H_S=h\circ\Phi$ for the true southern label, $\Phi'=Q_S/q_{0,S}$ and $u=H_S(x)$. In the material primitive $C_S$ a physical angle derivative equals three normalized derivatives. Radial factors are constant on this circle. Hence
$$
 e(u)=+\tfrac14\partial_u\log(W_S\circ H_S^{-1})
       +\tfrac5{72}\partial_u\log(h'\circ h^{-1}).
$$
It is the derivative of a periodic function, giving its claimed zero mean. The new [angular enclosure](2026-12-07-e68bc6c3-amplitude-locked-subprincipal-root.py) prices the only additional physical derivative, on the whole southern turning circle of the field with state SHA beginning $27{\rm cddce}$. From the exact root and the full balanced-field angular coefficients, put $p=v_\tau$, $W=2(v+c)-(p^2+v_\theta^2)/w^2$, and differentiate this expression twice in $\theta$. The checker divides by $W$ and subtracts $(W_\theta/W)^2$. It uses the parity of this even result and 32,768 closed cells per period in the material Möbius coordinate. Each angular polynomial's centre value is enlarged by half a cell times its complete Fourier derivative sum. At all $|c|\le8.959390\,10^{-11}$ it gives
$$
 -18.050063<(\log W_S)_{\theta\theta}<2.484563.
$$
The state, clock, ring, and output are in the [short receipt](2026-12-07-e68bc6c3-amplitude-locked-subprincipal-root-receipt.json). The R511 collar perturbation has support disjoint from this circle. R515 gives $|(\log W_S)_\theta|<1.390622$.

Use the actual R516 prices $p_0=.70040359<\Phi'$, $|\Phi''|<2.249091=p_2$, $h'>m=.65643044$, $|h''|<B=2.097284$, $|h'''|<C=333.93424$. For $X=H_S^{-1}$ one has
$$
 |X'|\le r_1=(p_0m)^{-1},\qquad
 |X''|\le r_2=p_2/(p_0^3m^2)+B/(p_0m^3).
$$
The absolute first two derivatives of $\log(h'\circ h^{-1})$ are bounded by $B/m^2$ and $C/m^3+2B^2/m^4$. Put $w_1=1.390622/3$, $w_2=18.050063/9$. Exact rational substitution yields
$$
 \|e\|_\infty\le w_1r_1/4+5B/(72m^2)<.590053,\qquad
 \|e'\|_\infty\le(w_2r_1^2+w_1r_2)/4+
 (5/72)(C/m^3+2B^2/m^4)<90.634 .
$$

## An operator bound on the full high block

Take one Hardy half with $P=P_{\{j\ge J\}}$, $D e^{iju}=j e^{iju}$ on its range, $\|z\|_s=\|D^s z\|_2$ and $T_f=PM_fP$. Conjugation gives the other half with the corresponding signed wave. Keep the complementary modes as separate blocks of the full operator. Suppose that, on this half, the return is $(I+iT_aD^{-1}+L)R$ and $\|L\|_{-1\to1}\le B_2$. Set
$$
 K_f=\tfrac i2(T_fD^{-1}+D^{-1}T_f),\qquad U=e^{K_g}.
$$
Extend $U$ by the identity on the complementary modes. $U$ is exactly unitary, including at the cutoff. For real $f$, put $f_0=\|f\|_\infty$, $f_d=\|f'\|_\infty$, $f_{[1]}=f_0+f_d/(2J)$. The identity $[D,T_f]=-iT_{f'}$ gives both $\|K_f\|_{0\to1},\|K_f\|_{-1\to0}\le f_{[1]}$ and $\|K_f\|_{0\to0}\le f_0/J$. It gives $\|iT_aD^{-1}-K_a\|_{-1\to1}\le a_d/2$. For either sign and $0\le t\le1$, Duhamel's commutator formula gives
$$
 \|e^{\pm tK_g}\|_{\pm1\to\pm1}\le1+t g_d/J^2,\qquad
 \|e^{\pm tK_g}-I\|_{-1\to0},\
 \|e^{\pm tK_g}-I\|_{0\to1}\le t g_{[1]}.
$$
For the first bound use $\|[D,K_g]\|_{0\to0}\le g_d/J$ and $\|z\|_0\le J^{-1}\|z\|_1$; the dual estimate follows by adjoint. For the second, write the exponential difference as the integral of $K_g e^{tK_g}$ on $L^2$, and use the adjoint for the other order.

Let $\delta=\bar a-a$, $G=K_g$, $G_+=RGR^{-1}$. Differentiating $e^{-tG}e^{tG_+}$ gives $e^{-tG}K_\delta e^{tG_+}$. On inserting the two exponential differences, the three errors in its integral have total $(-1,1)$ norm at most
$$
 g_{[1]}\delta_{[1]}+g_{[1]}^2\delta_0/(3J).
$$
The corresponding three errors in $e^{-G}K_a e^{G_+}-K_a$ have total norm at most $2g_{[1]}a_{[1]}+g_{[1]}^2a_0/J$. Since $K_\delta+K_a=i\bar aD^{-1}$, the exact conjugated return differs from $e^{i\bar aD^{-1}}R$ in $(-1,1)$ norm by at most
$$
 B'_2=(1+g_d/J^2)^2(B_2+a_d/2)
 +g_{[1]}\delta_{[1]}+g_{[1]}^2\delta_0/(3J)
 +2g_{[1]}a_{[1]}+g_{[1]}^2a_0/J+\bar a^2/2 .
$$
The last cost uses the real scalar Taylor inequality $|e^{it}-1-it|\le t^2/2$. No derivative of a Hardy projection is involved in these bounds. A separate term $L_\sigma:H^{-\sigma}\to H^1$, $0\le\sigma\le1$, retains norm at most $(1+g_d/J^2)^{1+\sigma}\|L_\sigma\|$ after this conjugation, by interpolation and duality.

The [R515 arithmetic](../results/R515-the-signed-first-phase-on-the-locked-threefold-physical-return.md) gives the signed model denominator $>.6123940/j$ for $j\ge200$. On $P$ with $J\ge200$, its inverse composed with the priced remainder therefore has $L^2$ norm at most $B'_2/(.6123940J)$, plus the independent term $(1+g_d/J^2)^{1+\sigma}\|L_\sigma\|/(.6123940J^\sigma)$. Couplings to the complementary block retain their own Schur costs.

The [rational calculator](2026-12-07-e68bc6c3-amplitude-locked-subprincipal-gauge.py) takes upper bounds on all positive coefficients through $M$, a two-sided residual $\sum_{|j|>M}j^2|\widehat a_j|$, and $B_2$. It uses the actual $2|\sin(\pi j\alpha)|$ bounds mode by mode and the all-integer lower bound $.3846/j$ on the remaining tail. Its two input conventions distinguish the material primitive and the full directional coefficient. Only the endpoint part and its two norm bounds have been evaluated on the locked field here. A complete return estimate still needs the material Fourier enclosure, directional wave remainders and complementary blocks.

## A finite gauge and a uniform material error

There is a less demanding form for an actual finite-part enclosure. Choose a real symbol $a_L$ with the exact mean $\bar a$ for which the preceding gauge is priced. It may be a finite Fourier polynomial, or may include the known end coboundary exactly. Leave $r=a-a_L$ as a function with $\|r\|_\infty\le d$. Use the same $B'_2$ formula with $a_L,g_L$ and the *physical* $B_2$ of the original return. On the conjugated **$H^{-1}$** block the additional term is $e^{-G}iT_rD^{-1}e^{G_+}R$. Its $H^{-1}\to L^2$ norm is at most $(1+g_d/J^2)d$, because $D^{-1}:H^{-1}\to L^2$ is isometric and the left exponential is unitary on $L^2$. The true model inverse maps $L^2\to H^{-1}$ with norm at most $1/.6123940$ for $J\ge200$. The sufficient contraction test on this block is therefore
$$
 (1+g_d/J^2)d+B'_2/J+
 \sum_\sigma (1+g_d/J^2)^{1+\sigma}B^{\rm adj}_{1+\sigma}/J^\sigma
 <.6123940 .
$$
Here the additional original error bound is $H^{-1}\to H^\sigma$, or equivalently its adjoint $H^{-\sigma}\to H^1$. Use that orientation for this test. No derivative or Wiener second moment of the remaining $r$ enters it. In particular one can take $a_L=\bar a$ and $g_L=0$ if the entire angular oscillation is bounded in the uniform norm. This form preserves the physical early and late endpoint contributions when the input enclosure is already the complete directional phase.

## The half-order norm of the complete caps

On the Hilbert space $H^{-1/2}$, the signed model inverse is bounded by $1/.6123940$ from $H^{1/2}$ for $J\ge200$. In this norm the forward raw multiplier $T_rD^{-1}$ has price
$$
 \|D^{1/2}T_rD^{-1/2}\|\le\sqrt{d(d+L/J)},\qquad L=\|r'\|_\infty .
$$
Indeed $T_r$ on $L^2$ has norm at most $d$ and on $H^1$ at most $d+L/J$ by the exact commutator. Interpolate at one half, on the same compressed Hardy space. Conjugation multiplies the bound by at most $m_g=1+g_d/J^2$, by separately interpolating the two bounds for $U^{\pm1}$. An independently priced cap error already in $H^{-1/2}\to H^{1/2}$ may be used directly, with the same factor. If a wave remainder is presented in the explicitly symmetric form $D^{-1/2}iT_rD^{-1/2}$, its half-order price before conjugation is at most $d$. The raw multiplier requires the displayed interpolation estimate.

For a concrete finite choice let $g_L(u)=-2\sum_{j=1}^3 d_j\sin(ju)$, where $d_j$ are exactly $.006693124823,\ .006754694398,\ .091678005965$. Set $a_L=\bar a+g_L-g_L\circ R$. These three rational constants were selected from the [directional sample](r508_physical_material_integral/directional_observation.json); the reference so defined exists for every possible actual $a$. Its costs do not assume the sample encloses any coefficient. The [integer-rational computation](2026-12-07-e68bc6c3-amplitude-locked-subprincipal-gauge-three-mode.py) uses the true angle and the R515 mean. At $J=200$ it gives
$$
 \|g_L\|_\infty<.210252,\ \|g'_L\|_\infty<.590474,\quad
 \|a_L-\bar a\|_\infty<.086471,\ \|a'_L\|_\infty<.189744 .
$$
By the full two-exponential estimate above, its physical second-order error becomes $<1.000029524 B_2+11.762916198$. The known additive part contributes less than $.058814581$ to the half-order test. For example, if the true $r=a-a_L$ is enclosed with $d\le .1$ and $L\le100$, a positive budget greater than $.3086$ remains for the $(1.000029524/200)B_2$ term and all cap and opposite-wave errors in the same norm. The [short receipt](2026-12-07-e68bc6c3-amplitude-locked-subprincipal-gauge-three-mode-receipt.json) prices only the exact chosen reference. The material enclosure and the remaining wave and cap bounds are separate inputs.
