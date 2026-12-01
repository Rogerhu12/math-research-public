# Elliptic horizontal sections and a third-order tuning parameter for the threefold bending

Let $X=(\rho(z)\cos p,\rho(z)\sin p,z)$ be the round-section [threefold quartic](R935-the-higher-angular-ground-modes-of-a-closed-quartic-and-its-threefold-bending.md). Let $V$ be its normalized real threefold bending, with radial displacement $a(z)\cos(3p)$. In the continuum assertions $a$ is the exact positive ground at $b_{3,*}$. In the implementation the stored finite radial polynomial and binary $b_{3,\#}$ define separate objects. Write $\mathcal L_X W=dX^\top dW+dW^\top dX$.

## Transforming the first three equations

For a constant invertible real matrix $L$ set $X_L=LX$, $V_L=L^{-T}V$, and $P=L^{-1}L^{-T}$. Then $\mathcal L_{X_L}(L^{-T}Y)=\mathcal L_XY$. In particular $V_L$ still has zero first-order strain when $V$ does. If $W_L=L^{-T}W(P)$, the second-order equation is
$$
 \mathcal L_X W(P)=-dV^\top P\,dV .
$$
An invertible signed channel gives $W(P)$ linear in $P$, with a fixed linear choice for any rigid gauge. The third-order equation for $L^{-T}Z$ has right side $-[dV^\top P\,dW(P)+dW(P)^\top P\,dV]$. Thus evaluation of a fixed meridian self-stress on that right side is a quadratic form on the matrix coefficients. This is a second-order reduction of the problem of choosing a new material before continuation. The fixed tensor on that new material is $g_L=dX^\top L^\top L\,dX$ over the entire sphere. A nonscalar horizontal block generally makes $g_L$ depend on the bearing angle.

Take $P=\operatorname{diag}(s+q,s-q,u)$ with $s>|q|$ and $u>0$. The isotropic part $(s,s,u)$ has circular weights zero and its second forcing has frequencies $0,6$. The traceless horizontal part $(q,-q,0)$ has weights $+2,-2$. More explicitly a product of two threefold circular representations has polar frequencies $0,\pm6$. When both factors are horizontal and the contraction uses the trace-free horizontal matrix, the product acquires the additional factor $e^{2ip}$ or $e^{-2ip}$ from its two cylindrical basis vectors. The signed second-order solve therefore uses only frequencies $0,2,4,6,8$. For the axis-aligned, reflection-even first field the vertical and radial parts at positive order are cosine modes and the azimuthal parts sine modes. Polar analytic regularity and signed invertibility must be checked in those channels. From the nonnegative threefold ground form one has $Q_2=\frac38 Q_3+\frac58\int|v'|^2$, so order two is positive. The constant channel uses an axial and a rotational gauge. Higher channels can be checked by a signed spectral argument, or the residual of a finite solve can be retained explicitly in a numerical trial.

For the surviving third-order frequency $+3$, the three input velocity frequencies sum to $9,3,-3,-9$. The two factors $P$ together contribute angular weight in $\{-4,-2,0,2,4\}$. Accordingly the velocity frequencies must sum to three and the matrix weights must sum to zero. Two isotropic factors are allowed, as is a traceless factor of each of the opposite weights. A single traceless factor and two equal-sign traceless factors cannot contribute. For the specified symmetric choice of $W(P)$, the cosine coefficient has the form
$$
 C(s,q,u)=c_{hh}s^2+c_{hz}su+c_{zz}u^2+c_{\rm ell} q^2 .
$$
Reflection kills its independent sine component in the aligned frame. A horizontal orientation change of the traceless tensor multiplies its two weights by conjugate unit factors, which cancel in the displayed term. The three axisymmetric coefficients are the original separate horizontal and vertical responses in this affine normalization. One further signed secondary solve suffices for $c_{\rm ell}$. If $c_{\rm ell}\ne0$, a possible cubic cancellation at fixed positive $s,u$ is $q^2=-(c_{hh}s^2+c_{hz}su+c_{zz}u^2)/c_{\rm ell}$. Only $0\le q^2<s^2$ gives a positive definite matrix. A numerical value here requires both the actual three-equation residual and the full third-order work on that same material to be read separately.

## The discrete angular symmetry supplies an actual return

Choose $L=\operatorname{diag}((s+q)^{-1/2},(s-q)^{-1/2},u^{-1/2})$. Let $J=\operatorname{diag}(-1,-1,1)$ and let $j$ rotate the material sphere by a half-turn in the bearing angle. Then $X_L\circ j=JX_L$ and $j^*g_L=g_L$. The exact threefold first velocity satisfies $V_L\circ j=-JV_L$ and every forced secondary harmonic can be placed with $W_L\circ j=JW_L$. For any actual smooth spatial deformation $Y_t$ on $g_L$ starting at $X_L$, follow it backwards from $Y_1$ to $X_L$, then follow $JY_t\circ j$ out to the other endpoint. A quintic clock flat to order two at the join makes this a single time-smooth path for the finite fields. At every time the material Gram residual on the second leg equals the first leg's residual pulled back by the exact isometry $j$. Every absolute principal curvature and both ordered normal-ball inequalities are invariant under $J$. The first diameter and the material-labeled registration must nevertheless be evaluated on their actual endpoint configurations. The images of the two noncircular endpoints are congruent; a change of image class must be detected elsewhere on the path.

An origin-centered rotational initial body has zero centered third *volume* moment tensor. It stays centrally symmetric under any invertible linear $L$. For a small actual deformation of its image the first variation of the centered third volume tensor transforms as the material displacement $L^{-1}V_L=PV$ when pulled back to the old body, with the fixed determinant and three tensor factors of $L$. For the complex horizontal harmonic observable $(x+iy)^3$, the derivative on that old body is linear in $P$. Its isotropic horizontal/vertical terms have weight zero. A single horizontal traceless term has weight $\pm2$, which is incompatible with matching a threefold first displacement to the harmonic-three test. Hence this particular scalar only involves $s,u$. The centering term in this derivative vanishes: the covariance of the circular initial body is isotropic in the horizontal plane, so $\int(x+iy)^2=0$. Indeed for $m=3$ its derivative before the invertible tensor change is
$$
 \pi\int_{-1}^1\rho^{m+1}a
 \left[s-\frac{u(\rho^2)''}{2m^2}
 +\frac{u(m-2)(m+1)}{m^2}\rho'^2\right]\,dz .
$$
This follows from the divergence theorem, $c_0=-(\rho a'+(m^2-1)\rho'a)/m^2$ and integration by parts of $\int\rho^{m+2}\rho'a'$. The boundary term vanishes at both poles. As $(\rho^2)''\le 2(1-2b)$, the expression is strictly positive when $s>u(1-2b)/m^2$ and the ground is positive. The sign calculation uses the algebraic formula for $c_0$ and positivity of $A$, so it also applies to the retained binary ground when that positivity is certified. A rigorous nonzero derivative at the chosen material implies positive image discrepancy for some short segment of either leg.

For the middle diameter put $h=\max((s+q)^{-1/2},(s-q)^{-1/2})$, $v=u^{-1/2}$. Central symmetry gives
$$
 D_{\rm mid}=2\sqrt{\max_{0\le w\le1}
     [v^2w+h^2(1-w)(b+(1-b)w)]} .
$$
The quadratic is maximized on the closed unit interval, so the endpoints as well as the stationary point are part of the evaluation. An affine map of extreme singular values $\sigma_{\min},\sigma_{\max}$ sends a reach lower bound $r$ to $r\sigma_{\min}^2/\sigma_{\max}$: its transformed unit normal is $L^{-T}n/|L^{-T}n|$, its normal displacement is bounded by $\sigma_{\max}|n\cdot d|$, and the squared new chord is at least $\sigma_{\min}^2|d|^2$. Both source orders and both normal signs are preserved in this sufficient inequality. In relative units the direction-independent inherited lower bound is $(r/D_{\rm original})(\sigma_{\min}/\sigma_{\max})^2$, since $D_{\rm mid}\le\sigma_{\max}D_{\rm original}$. The exact displayed diameter can improve this estimate. Beyond the certified margin on the middle image, all loaded curvatures and normal balls must be recomputed from $Y_t$. A negative finite gap on a fully measured candidate is retained.

## Signed polar data for the new channels

For $k=2,2m-2,2m+2$ set $v=m-1/m$. The traceless matrix in a cylindrical frame has entries $\cos 2p,-\sin 2p,-\cos 2p$. Its real secondary source in the ordered rows $A_k=H_{pp,\cos k}/(2\rho)$, $D_k=H_{zp,\sin k}$ and $B_k=H_{zz,\cos k}/2$ is
$$
 A_k=-\frac{v^2a^2}{2\rho}\alpha_k,\quad
 D_k=v aa'\delta_k,\quad B_k=-\frac{a'^2}{2}\beta_k .
$$
In that order of frequencies the coefficient triples are
$$
 \alpha=(1/2,-1/4,-1/4),\quad
 \delta=(1/(2m),(1+1/m)/4,(1-1/m)/4),
$$
$$
 \beta=((1-m^{-2})/2,(1+m^{-2})/4+1/(2m),(1+m^{-2})/4-1/(2m)).
$$
They result from multiplying the first velocity derivatives before taking angular coefficients. The signed operator in each channel is the original $Q_k$ with the indicated right side. The analytic graph at a polar disk yields the same local determinant equation and regular extension as in the circularly forced case since the ambient affine map does not alter the reference equation for the transformed unknown.

One apparent singularity affects the largest channel. Write $\rho=sR$, $S=s^2=1-z^2$, $a=s^{m+1}A$, $a'=s^{m-1}B$, $A_k=s^{2m+1}F$, $D_k=s^{2m}J$, $T=-zR+SR'$ and $G=-(2m+1)zF+SF'$. The coefficient of its vertical field before the regular homogeneous part is $s^{2m-k}k[RG/(k-1)+TF-J]/k^2$. For $k=2m+2$ use $F=-v^2\alpha_k A^2/(2R)$ and $J=v\delta_k A[-(m+1)zA+SA']$. The two terms in $zA^2$ cancel identically because $v\delta_k(m+1)=-v^2\alpha_k$. Dividing out $S$ leaves $[RF'/(k-1)+R'F-v\delta_k A A']/k$. Together with the regular signed unknown $s^{k+1}W$, this produces the horizontal powers $\zeta^{k+1},\bar\zeta^{k-1}$ and the vertical power $\operatorname{Re}\zeta^k$ on both real pole charts.

For the exact calibration at angular order $m$ write $a=S^{(m+1)/2}A(v)$ with $v=z^2$, $U=b+(1-b)v$. After multiplication by $S U^2/S^{(m+1)/2}$ the differential residual becomes
$$
 4v S U^2 A''+[2S-4(m+1)v]U^2 A'
 +[-m(m+1)U^2+(m^2-1)Sb(1-b)-2(m^2-1)(1-b)vU]A .
$$
Here both derivatives are in $v$. Its exact endpoint zero imposes $4A'(1)+[m+2(m-1)(1-b)]A(1)=0$. The sign certificate checks the quotient by $1-v$ and the positivity of $A$ on the whole interval by rational Bernstein subdivision. It brackets the theoretical $b_{3,*}$ independently of the finite original descriptor. For $k>3$, $Q_k$ is negative on the exact threefold ground. Imposing $u(t_0)=0$ leaves a positive codimension-one subspace if $(k^2-1)\int |z-t_0|(\rho''/\rho)_+<1$ separately on either side of $t_0$ in $[0,1]$. Rational upper step functions and their zeroth and first cumulative moments permit a search over rational $t_0$ without charging the same potential cell twice. Full success establishes invertibility for the particular higher channels; a failure to verify the strict inequality leaves that exact channel open.
