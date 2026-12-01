# Three temporal rotation axes realizing a prescribed spatial first and second bending

This is an explicit positive extension of the [two-axis construction](R940B-finite-temporal-Fourier-coframes-and-their-material-rotation-axes.md). A genuine infinitesimal isometry and a compatible physical acceleration on a compact immersed surface can, after a common time scaling and a spatially constant rigid time motion, be matched pointwise by three globally regular material rotation axes. Their rotation product preserves all three tangent Gram entries at every time. Integrating these tangent planes into one physical position still requires the four higher closure equations below. The result does not construct a nonrigid exact closed family.

## Inverting the first two angular coefficients

Write $Q_a(t)$ for rotation through $t$ about a unit vector $a$. For $R_t=Q_a(t)Q_b(t)Q_c(t)$,
$$
 [w]_\times=\dot R_0,\quad [v]_\times=\ddot R_0-[w]_\times^2,\quad
 w=a+b+c,\qquad v=a\times b+a\times c+b\times c.
$$
Let $x=a\cdot b$, $y=b\cdot c$, $z=c\cdot a$, and $T=w\cdot v$. Expansion gives
$$
 S=(|w|^2-3)/2=x+y+z,\quad
 P=(|v|^2-3-2S+S^2)/4=xy-z,\quad
 T=\det(a,b,c).
$$
Indeed the mixed cross terms in $|v|^2$ are twice $(y-xz)+(xy-z)+(x-zy)$. Also $T^2=1+2xyz-x^2-y^2-z^2$. Substitution gives
$$
 z=\frac{T^2-1+S^2-2P}{2(P+S+1)},\qquad
 x+y=S-z,\qquad xy=P+z,
 \qquad P+S+1=(1+x)(1+y).
$$
On a branch with $P+S+1\ne0$ and distinct real roots choose the order of $x,y$ once. If $|x|<1$, a canonical triple with these invariants is
$$
 a_*=e_1,\qquad b_*=(x,\sqrt{1-x^2},0),\qquad
 c_*=\left(z,\frac{y-xz}{\sqrt{1-x^2}},\frac{T}{\sqrt{1-x^2}}\right).
$$
The determinant identity gives $|c_*|=1$. Compute $w_*,v_*$ from this triple. Their lengths and dot product agree with those of the desired pair $w,v$. If $w\times v\ne0$, form a positively oriented orthonormal frame from $w$, the component of $v$ perpendicular to $w$, and their unit cross product. The same construction on $w_*,v_*$ gives a unique proper rotation taking both canonical vectors to the requested pair. Apply it to all three canonical axes. All these operations are smooth wherever the denominators and discriminant obey the stated strict inequalities. The possible order exchange of $x,y$ is a discrete branch choice, independent of the orientation of material coordinates.

For a single explicit open set take $a_0=e_1$, $b_0=e_2$, $c_0=(0,3/5,4/5)$. Then
$$
 x_0=0,\quad y_0=3/5,\quad z_0=0,\quad T_0=4/5,\qquad
 w_0=(1,8/5,4/5),\quad v_0=(4/5,-4/5,8/5).
$$
All strict conditions hold; choose the smaller root for $x$. This gives a smooth right inverse on a common ordinary open neighborhood of $(w_0,v_0)$ in the six-dimensional space of ordered Cartesian vector pairs.

## Uniform global choice and actual closure

Suppose $dV=w_J\times dX$ and
$$
 dW=\big([w_J]_\times^2+[v_J]_\times\big)dX
$$
are the first two spatial derivatives of a formal physical bending at $X$. All fields are assumed sufficiently regular for these forms and for their claimed material derivatives. In particular continuous $w_J,v_J$ suffice for the uniform pointwise three-axis construction; $C^1$ fields give $C^1$ axes. This hypothesis on $W$ is substantive. The angular least-squares fit of an incompatible numerical $W$ need not satisfy the two displayed equations.

Scale the real bending time by $\alpha>0$ and apply a common ambient rotation with initial angular velocity $w_0$ and angular acceleration $v_0$. For example take the exponential of $t[w_0]_\times+t^2[v_0]_\times/2$ near zero. The new angular data are
$$
 w'=w_0+\alpha w_J,\qquad
 v'=v_0+\alpha w_0\times w_J+\alpha^2 v_J.
$$
The common rigid motion is used only to change these initial jets. The subsequent three-axis trajectory has its own fixed time law. Compactness makes both right-hand sides uniformly close to $(w_0,v_0)$ for sufficiently small positive $\alpha$. The smooth single branch of the first section therefore defines global spatial axes with precisely these velocities and accelerations. In particular both first closure equations and the actual known position derivatives, up to constant translations, are retained. A nonrigid $V$ remains nonrigid after this nonzero scaling and addition of a rigid velocity. This open six-dimensional inverse has no two-axis constraint of the form $w'\cdot v'=0$.

To specify the remaining equations let $u=\tan(t/2)$ and $P_a(u)=I+2u[a]_\times+u^2(2aa^\top-I)$. Multiply in the indicated order
$$
 P_a(u)P_b(u)P_c(u)=\sum_{j=0}^6 M_j u^j,\qquad R_t=(1+u^2)^{-3}\sum_j M_j u^j .
$$
Set $b_j=\binom{3}{j/2}$ for even $j$, and zero otherwise. The four unsolved equations are
$$
 d\big((M_j-b_jI)dX\big)=0,\qquad j=3,4,5,6.
$$
The equations for $j=1,2$ already follow from $M_1=2[w']_\times$, $M_2=3I+2([w']_\times^2+[v']_\times)$ and the known exact first and second position derivatives. On a sphere all closed vector one-forms have single-valued primitives. On other compact surfaces the periods of each remaining form must vanish independently. In either case, if primitives $B_j$ of $(M_j-b_jI)dX$ exist, with $B_1=2V'$ and $B_2=2W'$ up to translations, then
$$
 Y_t=X+\sum_{j=1}^6\cos^{6-j}(t/2)\sin^j(t/2)\,B_j
$$
has exactly the desired coframe. A numerical projection uses actual globally defined $B_j$ in the spatial dictionary. Its position is differentiable by construction; the residual between $dB_j$ and the desired differential remains to be controlled. The endpoint at $t=\pi$ is $X+B_6$, so a genuine accepted spatial endpoint can enter the joint solve together with the other, completely material-dependent position fields. Continuous embedding, reach and both rigid-removed amplitudes remain separate requirements.
