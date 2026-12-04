# Moving the two mirror curves gives five independent physical data at an interior latitude

**Conditional construction for the middle annulus.** Fix meridian arclength $s\in[0,L]$, one positive radius $p(s)$, two world mirror planes meeting along the vertical axis, and both registered endpoint germs. At a station satisfying the curvature conditions below, all sufficiently small changes of the two tangent angles and the three components of the world quarter chord can be realized simultaneously by genuinely changed unit-speed mirror curves. The input length, radius, and complete curves on neighborhoods of both hard rims remain fixed. This describes an available change of the physical input. The interior latitude and a completed sphere require their own construction.

## Correcting two positions without changing either hard germ

For each mirror use radial and vertical coordinates $(r,z)$ and a continuous angle $\theta$ with
$$
 T(\theta)=(\sin\theta,\cos\theta),\qquad N(\theta)=(\cos\theta,-\sin\theta),\qquad
 Q(s)=Q(0)+\int_0^s T(\theta(t))\,dt .
$$
Start from $C^2$ regular unit-speed curves. Fix $s_*$ strictly between the two ends. Assume on each curve there is a small curved open interval on each side of $s_*$, separated from the hard germs and from $s_*$. Here curved means that the continuous $\theta'$ is nonzero at some point of the interval. Fixing smaller intervals gives two distinct, nonparallel headings on the left and another two on the right. Choose disjoint nonnegative smooth angular perturbations $\phi_1,\phi_2$ on the left and $\phi_3,\phi_4$ on the right, each of positive integral. Their supports can be so small that the determinant of $N(\theta(t)),N(\theta(t'))$ has one strict sign on either pair. The determinants of the corresponding two integrals are the double integrals of those determinants against the nonnegative bump weights. Both $2\times2$ matrices are invertible.

In the gaps between the two pairs choose $\psi$ supported in the interior, equal to one on an open neighborhood of $s_*$. Its switch on and switch off may be placed where $|\theta'|$ has a positive lower bound. To see this using only the two original curved intervals, first subdivide the left interval into three successive subintervals and place $\phi_1,\phi_2$ before the switch; subdivide the right interval with the switch before $\phi_3,\phi_4$. The two nonparallel choices are still available since $\theta$ is strictly monotone there. With
$$
 \widehat\theta=\theta+b\psi+\sum_{\nu=1}^4 a_\nu\phi_\nu
$$
the scalar $b$ changes the actual heading at $s_*$ by exactly $b$. At fixed small $b$ the Jacobian of $(\widehat Q(s_*),\widehat Q(L))$ with respect to the four $a_\nu$ has block form $\left(\begin{smallmatrix}U&0\\ U&V\end{smallmatrix}\right)$. The matrices $U,V$ are the invertible integrals just obtained. The inverse function theorem therefore realizes every sufficiently small prescribed pair of changes in the two positions. In particular one can change the position and heading at $s_*$ while restoring the original terminal position exactly. Because the heading agrees identically with its original value before the first support and after the last one, the entire open endpoint germs, including their curvature, agree once the terminal position is restored. A small common vertical displacement of the receiving cap can alternatively be prescribed to both terminal positions.

The new curves have exactly the old speed one, since their tangents are unit vectors by construction. For sufficiently small coefficients, their signed curvature agrees in sign with the old curvature on every changed part: all derivatives of the correcting angle vanish outside compact sets where the old curvature is bounded away from zero. In particular the sets of zero radial curvature and the allowed positive-$K$ sign chambers are preserved. At a nonzero radial curvature $f_i=\theta_i'$, the required circumferential curvature on that mirror is $\ell_i=K/f_i$. At an old zero the angle perturbation is locally constant and the old extension of this quotient can be used. Uniform strict curvature and ball inequalities on a compact part persist for sufficiently small perturbations. This argument supplies no positive margin at an inequality that was already saturated.

Apply the construction to both mirror planes. The two real radial positions and the difference of the two vertical positions give the quarter chord
$$
 D=(-r_0,r_1,z_1-z_0).
$$
The difference map onto these three components is surjective. Hence $(D,\theta_0,\theta_1)$ has all five local degrees of freedom with the same two hard germs. For several selected stations, the same argument applies successively when there are enough intervening curved intervals to restore the position before each neighboring station.

## The chord to aim for at fixed endpoint headings

Use the notation of the [coupled frame and chord inequality](R938-one-spatial-rotation-error-pays-the-entire-quarter-frame-and-the-world-displacement-of-the-same-latitude.md). Set $U=F_1 E(-h)$, $V=F_0 E(h)$, $A=U-V$ and $a=\alpha b$. Its four-column norm constraint reads
$$
 AA^\mathsf T+\frac{(D-D_*)(D-D_*)^\mathsf T}{p^2t_*^2}\preceq a^2 I,\qquad
 D_*=p(F_0J(h)-F_1J(-h))-pAk .
$$
For given headings, $U,V$ are actual proper rotations. Write $\vartheta\in[0,\pi]$ and $n$ for the angle and a unit axis of $UV^\mathsf T$. Then
$$
 AA^\mathsf T=2I-UV^\mathsf T-VU^\mathsf T
             =d^2(I-nn^\mathsf T),\qquad d=2\sin(\vartheta/2).
$$
No chord satisfies this constraint when $d>a$. For $d\le a$, the acceptable chords for this one test fill the ellipsoid centered at $D_*$ with semiaxes $pt_*a$ along $n$ and $pt_*\sqrt{a^2-d^2}$ in the orthogonal plane. At equality the transverse radii vanish and the line segment is included; if $d=0$ any choice of $n$ gives the same ball. This gives an actual chord correction, with the displacement resolved into axial and transverse components. Other frame, curvature and spatial inequalities remain to be met.

The chosen endpoint lift at the original convex waist gives the signed unit quaternion
$$
 q=\frac1{\sqrt2}(\cos d_\theta,\sin d_\theta,\cos m_\theta,-\sin m_\theta),
 \qquad d_\theta=(\theta_1-\theta_0)/2,\quad m_\theta=(\theta_1+\theta_0)/2.
$$
For body velocity $\Omega=(0,-pc,-p')$, put $\eta=|\Omega|$. The comparison quaternion on the whole quarter turn is $(\cos(h\eta),h\,\operatorname{sinc}(h\eta)\Omega)$. When both headings range freely over their real lifts, $d_\theta,m_\theta$ are independent. Maximizing their dot product gives
$$
 \max q\cdot q_c=\frac{|\cos(h\eta)|+|\sin(h\eta)|}{\sqrt2}.
$$
This is a pointwise statement about unrestricted headings. For $\alpha=\pi/2$, it reduces the signed Spin condition for freely chosen headings to $\operatorname{dist}(\eta,2\mathbb Z+1)\le b$, including the automatic range of large $b$. Indeed the minimum quaternion angle is the distance of $h\eta$ to $\pi/4+(\pi/2)\mathbb Z$, and $h=\pi/4$. If the signed condition holds for chosen headings, the rotation subblock has $d\le2hb=\alpha b$, since $\sin y\le y$ and the unsigned quaternion distance does not exceed the signed distance. A chord can then be chosen in the displayed ellipsoid. The small endpoint-germ construction only realizes changes in a neighborhood of the actual data. Passing this pointwise, unrestricted test does not establish a global change satisfying all latitudes.
