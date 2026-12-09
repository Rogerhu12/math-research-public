# The complete third-order reflection obstruction and the physically varied positive disk

On a rotational meridian with nonzero downward speed, the complete metric equations at each order reduce to scalar ordinary differential equations. For the focused second-harmonic flex the first surviving resonant scalar is a cubic integral over the positive donor and the entire outer meridian. This scalar has the same value for all choices of an added homogeneous second-harmonic term at cubic order. A zero does not control the subsequent odd resonances.

Use downward height $d$ and write the base as $(f(d)e_r,d)$. At order $j$ let the displacement in angular mode $n>0$ have components $(u\cos n\theta,v\sin n\theta,w\cos n\theta)$ in the cylindrical frame. In each of the equations for $G_{\theta\theta},G_{d\theta},G_{dd}$ take the Fourier coefficient of the sums of products of lower-order derivatives, denoted $A,B,C$ respectively. The middle projection uses sine; the others use cosine. Set $a_0=A/(2f)$, $b=u+a_0$, $p=w+f'u$. Expanding the three exact dot products gives
$$v=-b/n,\qquad b'=(f'b-n^2p+nB)/f,\qquad p'=f''(b-a_0)-C/2.$$
Equivalently
$$f u''+(n^2-1)f''u=nB'+f''a_0-f a_0''+n^2 C/2.$$
In the zeroth angular mode the azimuthal equation fixes $u=-A/(2f)$. The axial equation gives $w'=-f'u'-C/2$; the additive translation is free. The reflection-symmetric inputs have zero azimuthal displacement in this mode. For $n>0$, if all lower coefficients have already been reflected, their boundary radial and azimuthal derivatives vanish, and their height agrees with the constant median plane. The lower-order products give $A'=B=0$ there. With $f'=0$, the new reflection condition is precisely $p=0$, or $u'=0$. Its second axial derivative then has the required odd trace by differentiating the meridional equation.

Let $U$ denote the nonrigid, regular focused order-one radial coefficient in mode $n=2$. The normalized direction at the donor is the derivative of $T=\operatorname{diag}(e^t,e^{-t})$. For the complete initial positive disk of radius $r$, the regular homogeneous response in each higher mode is
$$U_n(r)=r^{n+1}{}_2F_1((n+1)/2,(n-2)/2;n+1;2r^2).$$
Indeed the homogeneous equation there becomes
$$U_{rr}-\left({1\over r}-{2r\over1-2r^2}\right)U_r-
{n^2-1\over r^2(1-2r^2)}U=0.$$
The regular solution follows by substituting $r^{n+1}H(2r^2)$ into the ordinary hypergeometric equation. The second independent solution is singular for the modes used here. For the actual second-order fourth harmonic the explicit donor already supplies a particular solution with $u=-2r^3/(3B_*)$, $v=2r^3/(3B_*)$, $w=-r^4/[2B_*\sqrt{1-2r^2}]$ in the downward orientation. Its radial zeroth harmonic is $-2r^3/B_*$. Here $B_*$ denotes the positive disk scale, distinct from the lower-order shear coefficient $B$. A nonzero fourth-harmonic homogeneous response $p_4$ at the mirror therefore permits adjusting this second-order whole disk to kill its complete terminal fourth harmonic. Opposite parity removes the other nonconstant second-order resonance.

After the choice of this correction take the third-order lower products using the full first and second world coefficients on the actual meridian. The Wronskian with $U$ and two integrations by parts give
$$I_3=\int \left[2{U\over f}\left(C+{f''\over f}A\right)-2\left({U\over f}\right)'B\right]\,dd.$$
At the mirror the boundary terms vanish because $U'=A'=B=0$. At the pole $f=O(\sqrt d)$, $U=O(d^{3/2})$, $A=O(d^2)$ and $B=O(d)$; the regular donor jets give vanishing one-sided terms. The resonant third-order terminal coefficient satisfies $U(V)u_3'(V)=I_3$. A homogeneous cubic adjustment of mode two changes $u_3$ by a multiple of $U$ and leaves this trace unchanged. A nonzero sixth-mode homogeneous response is also required to remove the nonresonant sixth harmonic. The same calculation gives an independent scalar interface at later resonant odd orders. Positive widths of the true domain and true graph regularity are part of a nonlinear continuation.

For subhemispherical donors bounded away from vertical tangency the vertical height solves the positive-disk Darboux equation
$$\det(\nabla_g^2 z)=K\det(g)(1-|\nabla z|_g^2).$$
At a positive graph with strictly signed Hessian and $|\nabla z|_g<1$, its linearization with zero Dirichlet data is uniformly elliptic, has no zeroth-order term, and is invertible in the usual Hölder Dirichlet spaces by the maximum principle and Schauder solvability. Consequently sufficiently small, smooth independent changes of the higher Fourier boundary heights give actual neighboring disk metrics equal to the same $g$. Normalizing a horizontal coframe of $g-dz^2$ gives the physical immersion, since the height equation makes that positive metric flat on the simply connected disk. In the finite computations the curvature equation has a residual; the recovered ray position and its transverse derivative are independently tested.

Run 48219169950, job 148014629612, used $a=.50$, width $2.4$, radial shape control $.75$, refocused the same metric once, and kept the original second-harmonic boundary height. The other three physical disk heights used modes four, six and eight. At $t=.018$, the fine disk and its continued annulus gave $m_4=.0057296859$ before correction and $-1.83\,10^{-10}$ afterwards. The surviving $m_2=-3.56082\,10^{-6}$, total peak $7.57415\,10^{-6}$, positive disk height-equation residual $3.85\,10^{-13}$, separately reconstructed angular position derivative error $1.47\,10^{-9}$ and annular Gram error $1.04\,10^{-9}$. At $.035$ the remaining second harmonic was $-2.69593\,10^{-5}$, the fourth and sixth were below $10^{-9}$, and higher harmonics left a total peak $.00035243$. At $.055$ the comparison degraded and the two larger tested phases left the numerical domain. These finite boundary calculations keep their own common metric across phases and do not prove nonlinear mirror closure. Artifact 16244917074, 625785 bytes, SHA-256 ff43d927ddb57932acd30088060eb7be1f0eade4643e7c747b351508bdcdfb8e; source 3612f4fc7537d4413e54f434e970404ab4cbf01c and trigger 6e164eeabc8072652ce833880f4d495da862ae83.

On the explicit positive disk the integrals have closed end values. Write $f=2r(1-r^2)/B_*$, $g=\sqrt{1-2r^2}$, $d_r=4rg/B_*$, $F=f'=(1-3r^2)/(2rg)$, $F'= - B_*(1-r^2)/(8r^3 g^4)$, $U=-8r^3/(3B_*)$, and $U'=-2r/g$. The second harmonic of the explicit horizontal radial coordinate is $-4r^3\sinh(2t)/(3B_*)$. Its cubic coefficient is therefore $2U/3$. Its Wronskian with $U$ vanishes at the outer end as well as at the pole. The pole-to-rim particular integral equals exactly
$$-2UB/f+U(A/2f)'-U'A/(2f)$$
at the rim. Here $A,B$ are the actual third-order lower-product coefficients defined above. There is no numerical integration over the positive disk in the resulting shooting equations.

The contribution of any homogeneous fourth-mode adjustment to the cubic integrand vanishes on this entire positive disk. To check it independently write $u,v=-u/4,w=-(15Fu+fu')/16$ for the correction and $W=-(3FU+fU')/4$ for the first-order axial displacement. Its contributions are
$$
A=(45U/8-15WF/2)u-Wfu'/2,\quad
B=-15U'(1+F^2)u/8+(-U'Ff/8+3U/4-WF)u',\quad
C=U'u'(9/8+F^2).
$$
Substitution of the displayed $f,F,F',U,U'$ makes both coefficients of $u,u'$ in
$U(C+F'A/f)/f-(U/f)'B$ identically zero, without using an endpoint condition on $u$. This identity applies only to the positive donor. Its outer mixed-curvature extension generally gives a nonzero response to the same fourth mode.

Floating-point whole-meridian integration at $R=2.6801314693134652$, $a=.55$, continuation width $1.30$, gives the following prospective two-parameter test. At radial angle controls $Y=1.19,1.28$ the first-order focused controls have $Z\simeq .4559346391,.3691651757$. After releasing the regular fourth polar mode the complete cubic integrals are approximately $+.07845,-.10325$. The interpolation points to $Y\simeq1.23214$, $Z\simeq.41556$. A sign test for the cubic alone leaves the focused branch's connectedness and nonresonance to verify. The finite-amplitude calculation must use the same selected $Y,Z$ across every time.
