# R817. A radial screw motion of each complete material ring

Use the R743 fixed material, the R750 two prescribed open components, and the original phase schedule. At one phase let $P(\ell,s)$ be one actual right-hand world position with its two angular halves joined. The formulas apply to a literal R805 or R811 position with a measured metric defect. Work with the same position when comparing different material grids. In the R811 implementation each of two specified finite positions has both a working and a validation grid. Those are four observations of two positions. Transport the second angular half into world coordinates before acting on it. Obtain the left shell by the original reflection after acting on the whole right annulus.

## One position and its full material derivatives

Choose $L=.095, U=.598$ in the true free part of the long S. The forced basal foot ends at $.050069$. The fillet begins at $.602$. Put $z=(\ell-L)/(U-L)$, and let $f=64z^3(1-z)^3$ inside this interval and zero outside. Both of its first two derivatives vanish on its boundary. All previous fixed radial and angular open bands are disjoint from the support. In particular this single scalar acts on the entire circumference wherever active. It imposes no half-turn parity.

Fix a world point $o$, constant in the two material variables, and one vector of six *simultaneously free* real parameters $x=(v,\omega)$. Write $\Omega y=\omega\times y, K_x(p)=v+\Omega(p-o)$. Let $G_a$ denote the actual time-$a$ rigid flow of this affine field. Its rotation is $R_a=\exp(a\Omega)$, and $G_a(p)=o+R_a(p-o)+\int_0^a R_u v\,du$. This integral has no pole for zero angular velocity. Define $F(\ell,s)=G_{f(\ell)}(P(\ell,s))$. Since $K_x(G_a p)=R_aK_x(p)$, literal differentiation, with $R=R_f, c=f', e=f''$, gives
$$
\begin{aligned}
 F_s&=RP_s,& F_{ss}&=RP_{ss},\\
 F_\ell&=R(P_\ell+cK_x(P)),&
 F_{\ell s}&=R(P_{\ell s}+c\Omega P_s),\\
 F_{\ell\ell}&=R\{P_{\ell\ell}+2c\Omega P_\ell+eK_x(P)+c^2\Omega K_x(P)\}.
\end{aligned}                                                    \tag{1}
$$
These are the five derivatives of the displayed position. The two rim and seam traces match through second order, the periodic return remains exact, and adjacent fixed caps retain their whole open neighbourhoods. At a common regular material point, translation in any fixed nonzero direction moves each interior ring with $f>0$ by its literal translation $fv$. At zero new controls the old position and every old control column are inherited, including the material derivatives in (1). The new six columns can move the interior even if an unrelated R811 length branch fails at the undeformed R805 state. In this case the R805 subspace remains defined and its new six columns can be formed. An undefined independent R811 amplitude derivative cannot be counted as a column of that subspace.

## Exact finite Gram model for every sign and mixed direction

Write the fixed metric coframe as in R775,
$$
 T=P_s/h,\qquad W=(P_\ell-aT)/b,\qquad h,b>0 ,
$$
with $h,a,b$ from the fixed source at these same physical labels. With $B_Px=v+\omega\times(P-o)$ and $D=(f'/b)B_P$ the actual amended orthogonal pair is $RT, R(W+Dx)$. In particular the full angular Gram is preserved pointwise for any $x$, including at a finite input with an angular error. The other two Gram residuals are
$$
 |W|^2-1+2W\cdot Dx+|Dx|^2,\qquad W\cdot T+T\cdot Dx.               \tag{2}
$$
All genuinely prescribed position rows are unchanged by support. Equations (1) and (2) hold for arbitrary simultaneous values of the six coordinates.

For each actual grid let $r_0$ be its original real residual rows, including both angular halves and all forced positions. Define $m(x)=(1,x_i,x_ix_j : 1\le i\le j\le6)$ in a fixed order, of length $1+6+21=28$. Write $r(x)=A m(x)$. The constant column is exactly $r_0$. In a radial row the first-order columns are $2W\cdot D_i$. Quadratic columns are $D_i\cdot D_i$ and $2D_i\cdot D_j$ for $i<j$. A mixed row has first-order columns $T\cdot D_i$ and zero quadratic columns. The angular and forced rows have only their constant value. The full real squared RMS on $n$ rows is
$$
 E(x)=m(x)^T S m(x),\qquad S=A^TA/n .                                \tag{3}
$$
A positive pre-existing row weight, when present, multiplies the complete row before accumulating this matrix. Opposite signs, translations combined with rotations, and all $15$ distinct pairs enter (3).

The quartic leading form is $n^{-1}\sum |D_i^{\rm point}x|^4$, summed over the radial rows of the grid. If the grid contains three noncollinear world points at a true free radial level with $f'\ne0$, it is coercive. Indeed a nonzero affine screw cannot vanish at three noncollinear points. A nonzero pure translation has no zero, and the zero set of an affine rotation with $\omega\ne0$ is either empty or its axis line. Thus $C=n^{-1}\sum D^TD$ is positive definite. If $n_r$ is the number of radial rows, Cauchy–Schwarz gives the explicit lower bound
$$
 n^{-1}\sum |Dx|^4\ge (n/n_r)(x^TCx)^2 .
$$
The least ordinary eigenvalue of the real $6\times6$ matrix $C$ provides a measured conditioning check. A complete regular continuous closed ring cannot be contained in a line, since its scalar projection along such a line would be a periodic scalar with nowhere vanishing derivative. This observation guarantees three points on the continuum. A numerical grid checks its own $C$. No rank assumption is silently imposed on a degenerate grid. A positive definite $C$ on one grid already makes the maximum of the four objectives coercive, so a finite global minimum of that maximum exists. No assertion of having computed that global minimum follows from a finite candidate search.

At the same original $P$, even a nonzero screw admits an exact update of the old Jacobian. Put $U=Dx$ and $c=f'/b$. With the six screw controls fixed, an old control variation gives $\delta U=c\Omega\,\delta P$ at the same material point. Add only
$
 2\,\delta W\cdot U+2(W+U)\cdot\delta U,\qquad
 \delta T\cdot U+T\cdot\delta U,\qquad 0
$
to its ordered original three Gram derivatives. Every forced-position derivative stays unchanged. An already archived complete or partial old block can therefore be retained and incremented only on the true free support. The six new derivative columns themselves have radial and mixed entries $2(W+U)\cdot D_i$ and $T\cdot D_i$. A genuinely changed underlying $P$ has its own original keys, so this identity never identifies two different old fields.

## Directions, actual trials, and physical qualifications

For any $d\in\mathbb R^6$, let $l$ and $q$ be the complete linear and quadratic row vectors of (2) along $d$, inclusive of zeros in the other rows. Along this line the exact change in $E$ is
$$
 A t+B t^2+C_3t^3+D_4t^4,\qquad
 (A,B,C_3,D_4)=n^{-1}(2r_0\cdot l,\ |l|^2+2r_0\cdot q,\ 2l\cdot q,\ |q|^2).
$$
In particular a stationary linear part does not preclude a finite improvement. If each grid satisfies either $A<0$, or $A=0, B<0$, a common strictly improving $t>0$ exists. For the first case take $t\le1$ with $t(|B|+|C_3|+D_4)\le-A/2$. For the second take $t\le1$ with $t(|C_3|+D_4)\le-B/2$. A zero denominator places no additional restriction. These inequalities also cover a direction obtained from a complete signed Hessian in the subspace annihilating all four linear forms. Closure of any model direction must still be tested on the actual material input.

First choose finite signed amplitudes using all four quartics on the same fixed labels. For any fixed $d$ and compact real interval, a minimizer of their maximum occurs at an endpoint, a stationary point of an active polynomial, or a crossing of two distinct polynomials. If an active polynomial is constant on a subinterval, its value is also attained at an endpoint or a crossing (or the full interval is constant). Identical polynomials can be merged for this one-dimensional search. The residuals of every accepted screw must be re-read from the actual transformed position on all four grids, with its actual physical curvature and ordered ball pairs whenever qualified. A rigid motion applied separately at different radii preserves neither radial curvature nor the reach of the whole shell. Common diameter and phase support therefore remain genuine gates.

For parameter derivatives use the homogeneous generator $A_x=\left(\begin{smallmatrix}\Omega&v\\0&0\end{smallmatrix}\right)$ about the fixed centre. The exponential $H=\exp(f A_x)$ satisfies $H_\ell=f'A_xH$ and $H_{\ell\ell}=(f''A_x+(f')^2A_x^2)H$. Its parameter derivative is the complete Fréchet derivative of the exponential, with increment $fA_{\delta x}$. Differentiating the two displayed radial identities adds both terms of $\delta(A_x^2)=A_{\delta x}A_x+A_xA_{\delta x}$. Applying these matrices to the homogeneous material jets, whose fourth coordinate is one for position and zero for all derivatives, supplies the full new parameter variation of all six physical quantities. At the origin $\delta H=fA_{\delta x}$. Thus all previously paid parameter columns at the identical original labels can be extended precisely, and changed nonzero fields and their corresponding Jacobians must be measured and charged. No successful isometric full shell or complete continuous phase path is asserted.
