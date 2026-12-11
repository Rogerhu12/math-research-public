# From transverse interval corrections to continuous embedded rolling annuli

Here is a sufficient, fully time-dependent test for the [four midpoint equations](./R940-an-even-roll-with-far-marks-four-midline-equations-and-only-one-free-disk.md) with the [smooth full material boundaries](./R940-a-fixed-smooth-graph-for-both-full-boundaries-and-the-two-polar-jets-on-the-even-roll.md). It uses a piecewise linear prediction, so that discontinuities of a numerical right inverse or choices of nonlinear solver branches between samples can be avoided. It also gives an injectivity test by covering only the midline of the return. This statement gives the implication from the bounds. It does not assume a successful numerical enclosure.

Write $t$ for the signed phase offset, initially restricted to $0\le t\le.43$. The symmetric 18-arc return is specified by a vector $x\in\mathbb R^{18}$ of nine mean curvatures of the material midline followed by nine ruling slopes. The other nine of each are taken in reverse order. Use a convention of signed midline coefficient $k$ with $T'=-kN$. Let $\mathcal F(t,x)$ be the four midpoint outputs, in order $X_Y,X_e,N_Y,N_e$, with the world origin translated to the mean of the two roll ends on $v=0$. This translation is on the half-turn axis. We shall use the sign convention $H=(-\sin\theta(0),0,\cos\theta(0))$.

## Continuous choice and strict bounds

Take any finite subdivision of the phase interval. At every node choose controls $x_i$ and a real $18$ by $4$ matrix $B_i$. On each piece use the affine interpolants of $t_i,x_i,B_i$ in $\lambda\in[0,1]$. The *same* node data are used on both sides of a joint. Put
$$
 G(\lambda,y)=\mathcal F(t(\lambda),x(\lambda)+B(\lambda)y).
$$
Use one positive correction radius $r$ and the maximum norm on $\mathbb R^4$. Require the following on every piece.

1. All arcs on the entire box $0\le\lambda\le1,\ |y|_\infty\le r$ have $L>.3$ and maximum absolute normal curvature at most $1.078$.
2. Let $a$ bound the larger endpoint norm $|G(0,0)|_\infty,|G(1,0)|_\infty$, $b$ bound $\tfrac18|\partial_{\lambda\lambda}G(\lambda,0)|_\infty$ on the predictor line and $l$ bound $\|I-G_y\|_{\infty\to\infty}$ throughout the box. Require
$$
 l+(a+b)/r<1.
$$
3. At zero phase offset all nine input slopes vanish. In the first nine rows of $B_0$ only columns for $X_e,N_e$ can be nonzero. In the last nine rows only columns for $X_Y,N_Y$ can be nonzero.

Then the complete return has a continuous branch of exact solutions on the whole signed interval with that curvature bound and the same flat metric. Indeed linear interpolation of each scalar residual along the predictor has error at most $b$, by the scalar second derivative remainder. For each $\lambda$ the map $y\mapsto y-G(\lambda,y)$ is a strict contraction of the closed box into its interior. Its unique fixed point is continuous by uniform contraction. At a subdivision vertex the two fixed points are for identical maps on the same box, so these solutions join exactly.

At the middle time, setting the two $Y$ corrections to zero leaves all slopes zero. The frame ODE then preserves $T_Y=N_Y=0$ and $X_Y=0$. Thus the contraction preserves that correction subspace and the unique fixed point belongs to it. Reflect across the world plane $Y=0$ with $v\mapsto-v$, $q\mapsto-q$, $t\mapsto-t$. This produces the required branch at negative offsets. The $C^2$ regularity jointly in the sense of continuous paths of spatial $C^2$ maps follows from the moving gap construction. Differentiability in time of the interpolated controls is unnecessary.

## A three-coordinate midline covering test

Here all quantities are for the physical root, and may be bounded using the same transverse box. The roll has $x_{\rm roll}\in[-4.11,4.11]$. Its planar tangent makes an angle in $[-\gamma,\gamma]$ with $e$, where
$$
 \gamma=(3.88/18)(7\cdot .9995+.18)<\pi/2.
$$
In particular the roll is injective by strict increase along $e$, with the axial coordinate free. Its $H$-coordinate is nonpositive by convexity of this graph and equality of the two endpoint heights. The projection on the right exit tangent $J=\cos\gamma\,e+\sin\gamma\,H$ attains its maximum at the right endpoint. Indeed its derivative along the planar directrix is the cosine of a monotone angle going from $-2\gamma$ to zero, so any interior change of sign is from negative to positive. The right projection exceeds the left by the positive end separation times $\cos\gamma$.

Use the longitudinal label $z=u-4.11/\cos t$ on the return, with total midline length $L_*=21-8.22/\cos t$. At fixed $v$ the actual starting and ending labels are $v\tan t$ and $L_*+v\tan t$. The difference from the midline endpoints has absolute value below $.112$. Take centers $s_i$ at every midline interval boundary including the half-turn point, starting at zero and ending at $L_*$. Use the arc and gap boundaries on the first half and reflect them in the midpoint for the second. Let $A_i$ be their physical points. Let $r_i$ dominate half the neighboring spacings and also $.112$ at the two ends. Write $d_i=\sqrt{r_i^2+.24^2}$ or use an upper bound.

Each return label is within longitudinal distance $r_i$ of some $s_i$, and spatial distance at most $d_i$ of $A_i$. In fact take a nearest center in the longitudinal coordinate. The straight segment in flat material coordinates stays in the full strip of half-width $.24$ and the map is isometric there, including any traversal of the slanted exit. For the point choose a first-half center if $z\le L_*/2$, and a second-half center if $z\ge L_*/2$.

Use these sufficient tests.

* For first-half centers with $s_i+r_i>1.87$, require $A_i\cdot H>d_i$.
* For every pair of centers with $|s_i-s_j|+r_i+r_j\ge2.81$, require $|A_i-A_j|>d_i+d_j$. Assume $r_i<1$ throughout.

The first test separates all points in those first-half cells from the whole roll by their $H$ coordinate. For the other first-half cells and points strictly outside the roll let $\ell=z-v\tan t>0$. Here $\ell<1.982$. Starting from the actual right exit at that $v$ and increasing $u$ at fixed $v$, the initial unit tangent makes angle $|t|$ with $J$. Its angular speed is at most $1.078$ by the curvature bound and the Euclidean metric. Hence the increase of projection onto $J$ is at least
$$
 \int_0^\ell\cos(|t|+1.078s)\,ds
 =\frac{\sin(|t|+1.078\ell)-\sin|t|}{1.078}>0 ,
$$
since $2(.43)+1.078(1.982)<\pi$. This again excludes every point of the roll. Half-turn symmetry supplies the other half.

For two distinct return labels at longitudinal distance at least $2.81$ the second test separates them. For smaller distance the straight segment between labels in the full strip has length below $\sqrt{2.81^2+.48^2}<\pi/1.078$. Its image has ambient curvature at most $1.078$. Its tangent projected on the tangent at the midpoint of the segment stays strictly positive, by integration of the angular speed on either half. Therefore its endpoints are distinct. This proves global injectivity. A regular injective map on the compact annulus is an embedding.

The result concerns an annulus with the large attached material flaps. Global normal-ball inequalities on more distant pairs do not follow from this separation argument. A full sphere still requires solving the one-disk problem and checking the tube of the closed surface, including contacts with the other copy.
