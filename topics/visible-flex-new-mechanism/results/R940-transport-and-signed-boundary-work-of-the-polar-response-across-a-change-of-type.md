# Transport and exact boundary work of the polar response through a change of type

**Proved.** The inverse longitude equations of the [moving belt and caps](./R940-the-full-belt-and-two-changing-positive-polar-disks-with-one-common-connection-and-one-scalar-curl.md) admit a scalar conservation law and a symmetric equation for their variations. Unlike using $v=-a'$ as independent variable, both fluxes are regular across a whole circle or interval of zero Gaussian curvature. On an entire positive cap the normalized linearized boundary response does strictly signed work with an explicit pairing of the two incoming traces. The density of this work has determinant independent of the non-axisymmetric solution. The formulas include a direct nonlinear transfer through a flat collar, so that this part of a proposed joining strip need not be fitted numerically.

## The radial identity and its regular linearization

Use the increasing meridian variable $r$, metric $a(r)^2 ds^2+dr^2$, $v=-a'$, $J=v'$, and write $S(q,r)=s$ and $p(q,r)$ for the inverse normal longitude and normal height. Take $S_q>0$, $|p|<1$ and the mirror normalization $S(0,r)=0$. All radial derivatives below are at fixed spatial longitude. Set
$$
 P=\int_0^q p(\xi,r)\,d\xi,\qquad
 \beta=vS-P,\qquad W=1-p^2,\qquad Y=\arcsin p .
$$
The area condition $p_r=J S_q$ gives $P_r=J S$, $\beta_r=v S_r$, $\beta_q=v S_q-p$. Keep this condition even for trial fields, with no curl equation imposed yet. Assume the period of $P$ is $2\pi C v$ so fixed-metric variations are periodic. Define
$$
 M=W\cos\beta+p_q\sin\beta,\quad Q=W\sin\beta-p_q\cos\beta,\quad
 F=aM S_r-Q-aJ\sin\beta\, S_q^2 .
$$
Then $F=0$ is the [full remaining equation](./R940-actual-isometric-polar-disks-with-a-prescribed-boundary-curve-of-the-Gauss-image.md#exact-cap-response-and-a-comparison-bound-even-for-large-data). The identity
$$
 \partial_r(aQ/\sqrt W)+\partial_q(a\cos\beta\,Y_r)
                    =v F/\sqrt W                              \tag{1}
$$
is valid on all trial fields. Indeed $Q/\sqrt W=\cos Y\sin\beta-\cos\beta\,Y_q$. Differentiate this expression. The two occurrences of $Y_{rq}$ cancel, the coefficient of $a\beta_r$ is $M/\sqrt W$, and the remaining $Y_r$ term is $-a(p+\beta_q)\sin\beta\,Y_r$. This gives (1). Where $v=0$ on an interval one must still impose $F=0$ there.

Use a dot for a variation at fixed metric. The fluxes
$$
 \begin{aligned}
  f &=\frac{a}{\sqrt W}(M\dot\beta-v\sin\beta\,S_q\dot p),\\
  k &=\frac{1}{\sqrt W}
       (v(\cos\beta+a\sin\beta\,S_r)\dot p-aJ\sin\beta\,S_q\dot\beta)
 \end{aligned}
$$
satisfy
$$
                 \partial_r f+\partial_q k
                    =v\,\delta(F/\sqrt W).                       \tag{2}
$$
In fact add $\partial_q(a\cos\beta\,\dot Y)$ to the variation of the first flux of (1) and subtract $\partial_r(a\cos\beta\,\dot Y)$ from the second. This gives exactly the displayed pair. Formulas (1) and (2) are valid in distributions with $C^1$ fields $S,p$ and $C^1$ variations, by the product rule with the mixed derivatives canceled. Neither flux divides by $J$ or $v$.

## The positive cap and the mixed boundary test

On a region with $v\ne0$, $J\ne0$ use $w=\dot P/v$. Then $\dot p=vw_q$ and $\dot\beta=v^2 w_r/J$. In the order $q,r$ one has
$$
 \binom{k}{f}=D\nabla w,\quad
 D=\frac{v^2}{\sqrt W}
 \begin{pmatrix}
  \cos\beta+a\sin\beta\, S_r & -a\sin\beta\, S_q\\
  -a\sin\beta\, S_q & aM/J
 \end{pmatrix},\qquad
 \det D=\frac{av^4}{J}\left(1+\frac{\sin\beta}{W}F\right).        \tag{3}
$$
This follows by expansion, using $M\cos\beta+Q\sin\beta=W$. On an actual solution, $M>0$ and $J>0$ give positive definiteness. The negative region has one sign of each kind. In particular on the positive branch there is a divergence equation with no first- or zeroth-order terms outside the divergence for every infinitesimal fixed-metric motion.

Take a cap from $r=r_0$ to its north pole, $v>0$, $M>0$, $J>0$ away from the pole. For example this covers the [actual response to prescribed material twist](./R940-prescribing-the-material-longitude-and-mixed-trace-on-an-entire-isometric-disk.md) near a spherical cap. Suppose the embedding is smooth in the variation parameter into $C^2$ with positive definite second form at the pole and both mirrors. For variations $i=1,2$ of a solution (also for solutions of the homogeneous linearized equations) one has
$$
     -\int_0^{2\pi} w_1(q,r_0) f_2(q,r_0)\,dq
                =\int \nabla w_1^t D\nabla w_2\,dq\,dr .          \tag{4}
$$
Here the interior integral uses all radii of the cap and for a linearized field at the pole one requires the regularity of a $C^2$ variation in a smooth chart. On a truncated cylinder this is just (2) and integration by parts, with one other end term. Near the pole write $u$ for the remaining meridian distance. The horizontal normal has the expansion $u L(\cos\phi,\sin\phi)+o(u)$ for a nonsingular linear map $L$, $\phi=s/C$. The angular derivative of the remainder is $o(u)$ by the $C^1$ expansion of the normal in the polar chart. Thus $q_s$ is bounded above and below by positive constants and $\dot S=O(1)$ by the mirrors fixing the pole normal. Further $W$ is comparable to $u^2$, $p_q,\dot p=O(u^2)$ and $a=O(u)$. Consequently $w=O(u^2)$ and $f=O(u^2)$. The end term tends to zero. For equal variations this proves convergence of the nonnegative energy, and polarization gives the mixed statement.

The bilinear expression on the left of (4) is symmetric. For one variation repeated it is strictly positive unless the normal and material longitude data are stationary. Indeed zero energy makes $w$ constant, hence zero by the pole limit, and then $\dot p=\dot S=0$. In particular for an incoming family the expression
$$
 -\int\frac{\dot P}{v}\frac{a}{\sqrt W}
       \big[M(v\dot S-\dot P)-v\sin\beta\,S_q\dot p\big]\,dq       \tag{5}
$$
is determined at the rim alone and must be positive for any nontrivial response. All entries refer to the same actual boundary, with derivatives at fixed normal longitude. The test supplements pointwise curvature and area compatibility. Even finite increments can be paired by (2): on a nonsingular strip interpolate the two pairs $(P,S)$ linearly, preserving the area identity. Integrating (2) along the interpolation gives (3) with the averaged matrix in the difference equation when both endpoints solve the curl. Positivity of that averaged matrix requires a separate check, for example on a compact strip of nearby positive solutions.

## Flat intervals are determined by the incoming jet

Let $J=0$ through a collar, $a=a_0-v(r-r_0)>0$, with $v$ constant, possibly zero. Then $p=p(q)$ is fixed there. Define
$$
   \tau(q)=\arctan(p_q/W),\qquad
   \gamma=\beta-\tau,\qquad
   \lambda(q)=a_0\sin(\beta(q,r_0)-\tau(q)).
$$
Use the branch $M>0$ so that $\cos\gamma>0$. The curl equation becomes $S_r=\tan\gamma/a$, since $M$ and $Q$ are the cosine and sine projections of the same nonzero vector. Thus
$$
   \partial_r(a\sin\gamma)=0,\qquad
   S(q,r)=S(q,r_0)+
       \int_{r_0}^r\frac{\lambda(q)}{a(z)\sqrt{a(z)^2-\lambda(q)^2}}\,dz .       \tag{6}
$$
Conversely on a collar with $a>|\lambda|$, the integral gives $\gamma_r=v S_r$ and the same branch by differentiating $\sin\gamma=\lambda/a$. This solves both equations. It is unique up to reaching $a=|\lambda|$ or loss of $S_q>0$ within these coordinates. For smooth incoming data all strict conditions persist on some positive width. Periodicity and mirrors are preserved. If attached to a regular isometric annulus along a seam where $J$ goes continuously to zero, (6) matches $S_r,p_r$ by the common equations. The differentials obtained from the parallel frames are closed, with zero period inherited from the inner boundary by Stokes, and have matching first derivatives. Thus this explicitly integrates the **physical** developable continuation on the branch.

For $v\ne0$ one has $w_r=0$ on the flat region. Since $\cos\beta+a\sin\beta\,S_r=W/M$, the tangential flux is
$$
                        k=\frac{v^2\sqrt W}{M}w_q .
$$
Therefore the contribution to the right side of (4) through any such flat collar of a positive cap is exactly the integral of $(v^2\sqrt W/M)w_{1,q}w_{2,q}$. The normal flux $f$ itself passes continuously by (2), with no singular measure at either join. In particular the zero-curvature parts of the earlier algebraic normal interpolation cannot be used for cost-free resetting of $S$ on a realized cap. Their two edge data have to be related by (6). For the actual [sign-changing open belt](./R940-the-full-wide-exact-belt-continues-across-zero-into-a-positive-shoulder-with-varying-curvature.md) one can likewise propagate through its flat option on the positive-parallel-curvature branch. The work identity does not by itself supply the positive and negative transitions with matching fluxes.
