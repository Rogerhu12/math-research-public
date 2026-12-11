# R1705. Finite angular curvature on every twisted torus and between two registered circles

**Proved.** On a rotational metric torus, with any twist and any curvature changes, a $C^2$ immersion with finite angular bandwidth in just the mixed and circumferential curvatures is rotational. In particular a nontrivial twist has no such embedding. A similar conclusion holds between two circles with mixed and circumferential curvatures constant in angle at the two ends. This includes two planar ends regardless of their initial relative pose. No angular hypothesis is made on the position.

This concerns a different tensor from the height tests in R1676 and R1687. The two-pole case of the finite second form obstruction is [R1238](R1238-a-nonaxisymmetric-static-isometric-sphere-with-rotational-metric-needs-infinitely-many-angular-frequencies-in-its-second-fundamental-form.md). The torus has neither a pole nor given circles. Its obstruction below comes from a second, lower angular frequency in a frame along actual geodesics.

## Setup

Take $r(x)>0$ of class $C^2$ and metric $r^2(dx^2+du^2)$ where $u$ has period $2\pi$. For a torus require $r$ to have period $d>0$ and identify
$(x,u)\sim(x+d,u+\omega)$.
For an annulus use a compact interval of $x$ and the two end conditions above. In the unit frame of the coordinates write the second form as
$$
 \frac1r\begin{pmatrix}L&M\\M&Q\end{pmatrix},
 \qquad p=r_x/r,\quad P=p_x .
$$
Assume $M,Q$ are trigonometric polynomials in $u$ with a uniform finite degree bound. The equations are
$$
 LQ-M^2=-P,\qquad M_x=L_u-pM,\qquad Q_x=M_u+pL .
 \tag{1}
$$
At $C^2$ these are the continuous Gauss equation and weak Codazzi equations obtained from the $C^1$ moving frame by commuting derivatives in distributions. Each angular Fourier coefficient of $M,Q$ is consequently $C^1$ in $x$. The first Codazzi equation implies that $L$ has the same degree bound. Use subscripts for complex Fourier coefficients in the convention $e^{iju}$.

## The leading frequency

Suppose the greatest occurring positive frequency is $m$. The coefficient at $2m$ gives
$L_m Q_m=M_m^2$.
Where $M_m\ne0$ put $v=M_m/Q_m=L_m/M_m$. Equation (1) gives
$$
 v_x=-p v(1+v^2),\qquad
 (rM_m)_x=i m v\, rM_m.
 \tag{2}
$$
In particular $(1+v^{-2})/r^2$ is constant on each such component. The imaginary part of $v$ is either of one strict sign or identically zero, by uniqueness of the scalar ordinary equation through a real value. Thus $|rM_m|$ is monotone there, since its logarithmic derivative is $-m\,\operatorname{Im}v$.

On the annulus $M_m$ vanishes at the two ends. No component with two zero limits is possible. Then $M_m=0$ everywhere, so $L_m=0$ and $Q_m$ is constant by (1). Its end value is also zero, a contradiction.

On the torus, $|rM_m|$ is periodic. The same argument shows that either $M_m$ vanishes everywhere or it is everywhere nonzero and $v$ is real and periodic. In the former case $L_m=0$ and $Q_m$ is a nonzero constant. Set $v=0$ in that case. We now always have real periodic $v$ satisfying the first equation of (2), and $Q_m$ is everywhere nonzero.

## The lower frequency sees an incompatible period

Put
$$
 t=u+\int_0^x v(y)dy,\qquad \mathcal D=\partial_x-v\partial_u,\qquad
 B=M-vQ,\qquad A=L-2vM+v^2Q .
$$
Thus $\mathcal D$ is differentiation at fixed $t$. Its trajectories are intrinsic geodesics after arclength parametrization, since the conserved angular momentum is $-rv/\sqrt{1+v^2}$ by (2). In the new coordinates the torus twist is $\Omega=\omega+\int_0^d v\,dx$. The element $B$ has degree strictly less than $m$, and
$$
 AQ-B^2=-P .
$$
For any latitude where $A$ is not zero, the angular degree of $AQ$ is $m+\deg A$ because $Q_m$ never vanishes. Hence if $B$ has greatest positive degree $k$ then $A$ has degree at most $2k-m<k$, or vanishes. If there is no positive degree of $B$, then $A=0$ and $P=B^2\ge0$. The period of $p$ forces $P=0$, impossible on a compact immersed surface. Indeed at a farthest point from a fixed origin, the second derivative test for the squared distance implies definiteness of the second form.

It remains to exclude $1\le k<m$. Direct substitution in (1) and (2) gives
$$
 \mathcal D B=A_t-pvA-p(1+2v^2)B,\qquad
 \mathcal D Q=B_t+p(A+2vB+v^2 Q).
$$
Take coefficients in $t$, denoted now by hats. The first equation gives
$$
 (\widehat B_k)'=-p(1+2v^2)\widehat B_k .
$$
Thus $\widehat B_k$ is a fixed nonzero complex number times a positive real function. Since shifting $x$ by $d$ multiplies that coefficient by $e^{-ik\Omega}$, this multiplier must be one. Consequently $\widehat Q_k$ is also periodic. For $h=\sqrt{1+v^2}$ we have $h'=-pv^2h$, so the second equation gives
$$
 (h\widehat Q_k)'=(ik+2pv)h\widehat B_k .
$$
After division by $\widehat B_k(0)$ the imaginary part of the right side is strictly positive. This contradicts periodicity and finishes the frequency exclusion.

## Physical consequence

All three coefficients are independent of angle. Angular shifts therefore preserve the first and second forms and are realized by a continuous circle of proper Euclidean isometries. This follows directly by matching the position and oriented frame at one point and using the identical linear frame equations along every path. These isometries are unique and compose by the circle law. They have a common fixed point by averaging one orbit. The action is nontrivial since $|F_u|=r>0$. It consists of rotations about one line, through angle $j$ times the shift for a nonzero integer $j$. In an embedding $|j|=1$.

The orthogonal metric forces the azimuthal offset along $u=0$ to be constant in $x$, since the image stays off the axis. Thus $j\omega$ is a multiple of $2\pi$ for a torus. For an embedded annulus with two circular ends their axes must coincide. In particular a construction between two planar circles that transmits to a different axis needs unbounded angular frequencies of the actual shape coefficients, even across mixed curvature regimes. The theorem does not assign this property to a continuum surface on the basis of a truncated numerical representation.
