# An actual family of common endpoint metrics with either sign of waist curvature

**Status: proved within the stated scope.**

The physical R1600 sphere has a family of nearby first forms realized by its two macroscopic marked endpoints. In this family the whole equator can have strictly negative curvature or strictly positive curvature. Both endpoints keep the original four material marks, exceed the required relative displacement, and have reach larger than one tenth of the initial diameter. Each of these metrics admits the whole turning motion on a common band of positive width. The frozen finite search below also evaluates the complementary polar regions. Its numerical developments leave measurable errors there.

## 1. The same marked endpoints for every trial metric

Use the rotational mother and the exact second angular mode of R1600. Write $x$ for meridian conformal coordinate on the northern half, $q$ for longitude, $T=\tanh x$, $B=.5704$, $L_0=.2415$, and $e=.332$. Keep the exact original $P_0(T)$, and use four real parameters

$$
 P=P_0+(1-T^2)(\alpha T+\beta T^3+\gamma T^5),\qquad L=L_0(1+\delta).
$$

Set $Q=P'/2-P^2$, where the prime differentiates in $x$. Integrate $u'=-Q-u^2$, $r'=-ur$, $z'=Lr^2$, $h'=-2Ph$ with waist values $(u,r,z,h)=(0,1,0,1)$. In the rotating cylindrical frame let $X=(r,0,z)$ and

$$
 Y=(rh\cos2q,-rh\sin2q/2,(u h-h'/4)\cos2q/L),\qquad F_\pm=X\pm eY .
$$

These are positions in one fixed material domain. The mixed first variation of the metric vanishes identically. Indeed $h''=-4Qh$, $(u h-h'/4)'=u(h'-u h)$, and the displayed formulas give $X_x\cdot Y_x=X_q\cdot Y_q=X_x\cdot Y_q+X_q\cdot Y_x=0$. Consequently both positions induce exactly the positive metric $g=g_X+e^2g_Y$ wherever $X$ is immersed. Reflection across the equator glues the southern half with the original parity. The four fixed axial labels at $x=0$ retain the alternating opposite-pair lengths $2(1+e)$ and $2(1-e)$. The labeled full-$E(3)$ supremum discrepancy is at least $2e=.664$, by applying the triangle inequality to a corresponding opposite pair.

Here is the pole and openness detail for sufficiently small parameters. The positive growing solution $G=1/r$ solves $G''=-QG$ with even waist data. With $v=e^{-Bx}$, the coefficient $Q+B^2$ is analytic in $v^{2/B}$ and vanishes to first order in that variable. The two Frobenius exponents for $G$ in $e^{-2x}$ are $\pm B/2$. Their difference $B$ is nonintegral. Thus $G=A v^{-1}(1+O(v^{2/B}))+D v(1+O(v^{2/B}))$ with convergent coefficient series near the pole, smooth in the parameters. The R1600 growing coefficient is positive. Its perturbation stays positive, as does $G$ at all finite $x$, by compactness on a bounded meridian and the uniform leading tail. Also $h=v^2(c+O(v^{2/B}))$ and $z-z_\infty=O(v^2)$. The linear leading horizontal term is $A^{-1}v e_r$. In $Y$ the leading vertical term is a constant times $v^2\cos2q$, and its horizontal angular terms start at $v^3$ in harmonics $1,3$. These are smooth homogeneous polynomials in $(v\cos q,v\sin q)$, and the remaining terms and their first two derivatives converge uniformly in parameters. This proves strong $C^2$ dependence, using $2/B>3$, and a genuine immersion at the pole.

R1600 pays $D_0<3.28$ and endpoint reach $>.329$. Choose $r_*$ strictly between $.328$ and $.329$. The compact normal tubes of radius $r_*$ of the original endpoints are embeddings. The perturbed tube maps converge in $C^1$ on that fixed compact product, preserving embedding, and therefore yield endpoint reach at least $r_*$. The diameter depends continuously on position. On a sufficiently small parameter neighborhood both $2e>.2D_0$ and $r_*>.1D_0$ follow with strict inequalities.

## 2. The full-width local motion and its forced boundary mean

Put $a=Q(0)=\alpha/2$, $k=(3e/2)\sin 2q$, $d=k'=3e\cos2q$ and $v=(1+k^2)^{1/2}$ in this section. At the waist, $g=\operatorname{diag}(L^2,v^2)$ and the common orientation is given by $F_x\times F_q$. Write $(l,m,n)$ for second-form components in $(x,q)$. Direct differentiation gives

$$
 m_\pm=0,\quad n_\pm=(v^2\pm d)/v,\quad l_\pm=-a(v^2\mp d)/v,\qquad
 K=-\frac{a}{L^2}\left(1-\frac{d^2}{v^4}\right).
$$

Since $3e=.996<1$, $K$ is strictly negative all around the waist for $\alpha>0$, and strictly positive for $\alpha<0$. This is a physical change of the induced metric at the same labels.

For $-1\le s\le1$ prescribe the turning curve by the tangent of length $v$ in direction $\cos(s\arctan k)e_q-\sin(s\arctan k)e_r$, taking its planar mean position zero and $F_x=Le_z$. The tangent is antiperiodic under $q\mapsto q+\pi$, so its primitive closes. Its curvature row is
$$
 n_s=(v^2+s d)/v>0 .
$$
The intrinsic connection has the required boundary values because the metric is equator-reflection symmetric and $g_{xx}=L^2$ is constant on the waist. The frame with this tangent, $F_x$, and its oriented normal has $m_s=0$. Gauss then gives the only possible meridional curvature at that rim,
$$
 l_s=-a\frac{v^4-d^2}{v(v^2+s d)} .
$$
In particular, if $H_{\rm lin}(s)$ is the linear interpolation of the actual two endpoint mean curvatures, their required correction is
$$
 H_s-H_{\rm lin}(s)=\frac{a(1-s^2)d^2}{2L^2v(v^2+s d)} .
$$
It vanishes identically at $a=0$ and has the sign of $a$ at every longitude with $d\ne0$ and $|s|<1$. An angularly constant correction cannot supply this rim load. The analytic Codazzi evolution of $m,n$ after $l=(K\det g+m^2)/n$ is noncharacteristic at the waist. Periodicity and uniqueness glue the local analytic solutions. Compactness of the circle, the time interval and any sufficiently small closed parameter ball supplies a common positive width. Frame development agrees with the actual endpoint collars by uniqueness. This retains the complete boundary geometry, with the rest of the closed surface still to be continued.

## 3. Original joint computations

The recorded four original words change the physical mother itself. Each reduced score uses all three positive times and the two exact endpoints for one choice of the four physical parameters. Each word completed 15 candidate evaluations, with two rounds of bounded symmetric probes and a reduced-objective update. Absolute principal curvature and weighted support were sampled on the actual closed initial input. The resulting laws and the exact turn computed above have different roles. The finite fits preserved two rim moments and allowed other angular curvature rows to move. They did not prescribe every analytic turning row from Section 2.

The two fine words recovered a separately supplied nonrigid opposite-endpoint shape with normalized second-form error below $3.28\times10^{-8}$. Their selected mothers had sampled $D_0$ in $(3.2858,3.2872)$, material ratios above $.20200$ and tube diagnostics above $.11352$. Following the complete world developments from both ends of the surface, the best half-turn word had maximum Gram errors $.004680$ and $.014822$, with position gap $.001456$. The finite mesh supplies no rigorous tube bound on those selected coefficients. The open-neighborhood result in Section 1 applies to genuinely sufficiently small parameters only. The endpoint and band statements leave the full fixed-metric movie and its refinement open.

See the [four original words](../notes/2026-12-11-r1732-realized-mother-profiles.md) and the turning, trace, and uniformization formulas in R1720, R1724, and R1728.
