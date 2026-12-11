# Curvature error controls the actual shoulder return and two Cartesian Gram rows

**Status.** Proved for the true aligned belt and saddle rims and a smooth positive radial trial on their common quarter metric. Exact radial development automatically selects the physical pose of both hard rims. An inexact development gives an explicit world-space estimate, with no exponential factor, for the full rim frame and two Gram rows. A relative correction gives an exactly closed spatial $C^2$ movie with a quantitative first-form estimate. The correction may have large curvature.

## A measured failure of the spherical equation

Keep (1), (2), (4) and the even mirror extensions in [R1851](R1851-a-common-scalar-metric-and-complete-spherical-return-for-the-moving-saddle-shoulder.md). Assume the same positive $C$ and $\omega$ for every time, $\phi>0$, $p^2=2\phi-|d\phi|^2_g>0$, and the actual belt and saddle two-jets. For the correction assume smooth one-sided fields and continuous dependence on the compact time interval in the spatial norms through the derivatives used. All the estimates below apply at each time. Use their suprema in time for a movie. Write
$$
 \rho=\sqrt{2\phi},\quad b=(g-d\rho^2)/\rho^2,\quad
 E=\det_g(g-\nabla_g^2\phi)-K_g p^2 .
$$
Measure the spherical curvature defect along each meridian by
$$
 m(V)=\int_0^1 |K_b-1|\sqrt{\det b}\,dU
     =\int_0^1\frac{\rho\sqrt{\det g}}{p^3}|E|\,dU,
 \qquad M=\int_0^1m(V)dV .                                   \tag{1}
$$
The equality follows from the cone identity in R1851 and $\sqrt{\det b}=p\sqrt{\det g}/\rho^3$. The $U$ integral truncated at an intermediate point will be denoted $m_U(V)$.

Choose the spherical frame with first column $n$, second $e_1$ in the direction of increasing $U$, and third $e_2=n\times e_1$. The desired unit-sphere derivatives are $n_U=Ae_1,\ n_V=Be_1+De_2$, where
$$
 A=\sqrt{b_{UU}},\qquad B=b_{UV}/A,\qquad D=-\sqrt{\det b}/A .
$$
The minus sign agrees with the true orientation, for which $P_q\times P_s$ points outwards. The two desired connection matrices $\Omega_U,\Omega_V$ are skew matrices with rotation vectors $(l,0,A)$ and $(k,-D,B)$, respectively, in the ordered frame $(n,e_1,e_2)$. Torsion freedom gives
$$
 l=(B_U-A_V)/D,\qquad k=(D_U+B l)/A .
$$
For example, comparing $n_{UV}$ and $n_{VU}$ gives $A_V=B_U-Dl$ and $Ak=D_U+Bl$. Thus the first-column curvature vanishes, and the remaining scalar component of the connection curvature is, up to orientation, $(K_b-1)\sqrt{\det b}$. Equivalently this is the structure equation of the oriented orthonormal tangent frame of $b$, with the target unit sphere curvature subtracted. The operator norm of the skew matrix equals the absolute value of that component.

For each fixed $V$ solve the actual orthogonal matrix ODE $\mathcal F_U=\mathcal F\Omega_U$ starting with the complete true outer spherical frame. Let $Z=\mathcal F_V-\mathcal F\Omega_V$. The outer boundary equations give $Z(0,V)=0$ by the full boundary-frame comparison of R1851, which uses the true boundary two-jets but does not use $K_b=1$ in the interior. Differentiation gives
$$
 Z_U= Z\Omega_U+
 \mathcal F(\partial_V\Omega_U-\partial_U\Omega_V
                      +\Omega_V\Omega_U-\Omega_U\Omega_V).
$$
Variation of constants has orthogonal left and right factors. Hence
$$
 \|Z(U,V)\|_{\rm op}\le m_U(V).                              \tag{2}
$$
Take the actual world position $F=\rho\mathcal F(:,1)$, where column one is $n$. Its actual $U$ derivative is the desired one. Its actual $V$ derivative differs from the desired vector by at most $\rho\,m_U(V)$. The two desired vectors have Gram form $g$. In particular the first row diagonal component is exact, while
$$
 \frac{|F_U\cdot F_V-g_{UV}|}{\sqrt{g_{UU}g_{VV}}}\le\epsilon,
 \qquad
 \frac{\big||F_V|^2-g_{VV}\big|}{g_{VV}}\le 2\epsilon+\epsilon^2,
 \qquad
 \epsilon=\frac{\rho\,m_U(V)}{C e^\omega}.                  \tag{3}
$$

## Both mirror axes have the correct sign

At $V=0,1$, reflection gives $b_{UV}=0$ identically along $U$, hence $B_U=0$ and $A_V=0$. Therefore $l=0$ there. Transport along either mirror keeps $e_2$ constant and $n,e_1$ in the true vertical mirror plane, even if $E$ is nonzero. Reflection extends the developed raw position smoothly around all four sectors. This follows either by equivariance and uniqueness of the transverse ODE on the evenly extended data or by reflecting through the actual fixed planes. The product of their reflections has order two.

The signs at **both** actual rims are fixed by their material positions. At $q=0,\pi/2$ the belt lies on a true flat plate, with $P_q=L'_0 e_x,L'_0 e_y$, respectively. On the saddle the projected coordinates are the two strictly increasing primitives evaluated at $x=R\sin q,y=-R\cos q$. The derivative of the height $(a x^2+b y^2)/2$ vanishes at the two cardinal labels. Thus $P_q$ there is also a positive multiple of $e_x,e_y$, respectively; in fact its norm is $R$. At both ends $P$ lies in the corresponding mirror plane, so normalization $P\mapsto P/|P|$ preserves these tangent directions. Both true port frames satisfy $n_V\cdot e_2=D<0$. Consequently their $e_2$ at the two mirrors is $-e_x,-e_y$, respectively. This sign information uses the actual labels and the actual meridian orientation.

Let $\mathcal F_i(V)$ be the desired true inner spherical frame. It solves $\mathcal F_i'=\mathcal F_i\Omega_V(1,V)$ by the boundary jets. Define $G=\mathcal F(1,0)\mathcal F_i(0)^T\in SO(3)$. Then $G e_x=e_x$. By another orthogonal variation of constants,
$$
 \|\mathcal F(1,V)-G\mathcal F_i(V)\|_{\rm op}
              \le\int_0^V m(v)\,dv .
$$
At the other mirror the two third columns are both $-e_y$. Hence $|G e_y-e_y|\le M$. For a proper rotation fixing $e_x$, the left side equals $\|G-I\|_{\rm op}$. We have proved
$$
 \|\mathcal F(1,V)-\mathcal F_i(V)\|_{\rm op}
                      \le M+\int_0^V m(v)dv\le2M.             \tag{4}
$$
Thus $E=0$ forces the true inner return directly, without a separate pose test or a known initial reference embedding. The argument also deals quantitatively with a nonzero curvature error and uses no three-point frame fit.

## Exact attachment with a first-derivative error bound

Let $\bar F$ denote the true hard position jets at the inner rim in the time-independent intrinsic collar coordinates of R1851. Put $a_j(V)=\partial_U^j\bar F-\partial_U^j F$ there for $j=0,1,2$. From (2), (4) and the lengths of the formal derivative vectors,
$$
 |a_0|\le2\rho M,\qquad |a_1|\le2e^\omega M,\qquad
 |a_0'|\le2 C e^\omega M+\rho m(V) .                          \tag{5}
$$
The raw outer rim has the correct first jet. Its $UU$ jet also agrees because $\Omega_U$ and $\rho_{UU}$ there are determined by the true rim jets. Differentiating the already matched outer first jets along $V$ gives the remaining $UV,VV$ jets. There is no outer correction to make.

Write $y=U-1$. Let $\chi(s)=1-10|s|^3+15|s|^4-6|s|^5$ for $|s|\le1$ and zero outside. It is $C^2$, equals one to second order at zero, and $|\chi'|\le15/8$. With $w_0=1/2$, set
$$
 F^\sharp=F+\chi(y/w_0)a_0+
       y\chi(y/w_1)a_1+\tfrac12 y^2\chi(y/w_2)a_2 .            \tag{6}
$$
The corrected map matches all three true inner position jets. Its reflection and attachment to the true pieces therefore give a $C^2$ closed material map. The cutoffs are scalar and preserve both physical reflections. For any $\delta>0$ take positive fixed $w_1,w_2<1/2$ small enough that the terms $w_1\|a_1'\|$, $w_2\|a_2\|$, $w_2^2\|a_2'\|$ with the cutoff constants are together below $\delta$. These bounds exist uniformly on a compact time interval by the assumed smooth strong data. With all norms along the inner rim including time, one gets
$$
 \|\partial_U(F^\sharp-F)\|_\infty\le
 (15/4)\|a_0\|_\infty+(23/8)\|a_1\|_\infty+\delta,
 \qquad
 \|\partial_V(F^\sharp-F)\|_\infty\le\|a_0'\|_\infty+\delta .  \tag{7}
$$
Similarly the position correction is bounded by $\|a_0\|_\infty+w_1\|a_1\|_\infty+w_2^2\|a_2\|_\infty/2$. All terms sufficient for the first form in (7) are controlled by (1), (5) and arbitrarily small $\delta$. To give a coordinate-independent Gram bound, divide the first bound in (7) by $\min e^\omega$, the second by $\min C e^\omega$, and add $\sup\epsilon$ from (3) to the second. Call the results $d_U,d_V$. Relative to the intended orthonormal columns, the derivative error has operator norm at most $d=\sqrt{d_U^2+d_V^2}$. Each normalized Gram entry, and the full Gram operator error, is at most $2d+d^2$. In particular $d<1$ prevents loss of immersion. Positive radial support and global embeddedness additionally follow if the actual corrected positions and derivatives keep a positive radial Jacobian. This is a strict $C^1$ test on the same corrected object, after which the closed direction map is a covering as in R1851.

A very narrow $w_1$ or $w_2$ can yield large second derivatives. Formula (7) therefore gives no quantitative reach just from the curvature mass in (1). A full reach conclusion needs actual same-map curvature and support control, for example independent stronger estimates on the jets or a certified correction of adequate width. The exact case $E=0$ permits the uncorrected attachment with all two-jets and (6) equal to $F$. None of the numerical shoulder fits is asserted here to meet the small mass, positivity and curvature requirements simultaneously.