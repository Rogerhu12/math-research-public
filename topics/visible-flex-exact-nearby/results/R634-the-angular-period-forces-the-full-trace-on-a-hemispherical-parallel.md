# The angular period forces the full Cauchy trace on a hemispherical parallel

Consider a positive rotational material disk, with regular pole, $w_r=u>0$ through its outer parallel of radius $w_b$. All data are smooth. Assume a genuine dihedrally symmetric positive spatial collar is given at the parallel with threefold rotation about $p$ and with
$$
 z=p\cdot N_b>0,\quad A_0=p\cdot U_b>0,\quad p\cdot\Omega_b>0,\quad Q_b>0.
$$
Use [the angular projection](R634-a-fixed-plane-domain-for-the-actual-southern-height.md) and require $x=\Pi Y_b$ to wind once positively. Its polar angle is then strictly increasing since $p\cdot(V_b\times(V_b)_\theta)=u z+Q_b A_0>0$. Assume $f_b=p\cdot Y_b$ is nonzero on a dense set.

A complete smooth positive immersion matching this collar to second order exists **if and only if** the scalar projected Dirichlet problem (1),(2) in the cited chart has a $C^{2,\alpha}$ solution with positive definite Hessian up to the edge. There is no separate flux, branch or normal derivative condition. Uniqueness holds with the given spatial data. Unlike the original southern simple turn, this result requires positive axial normal height on the rim. It need not be constant. The result does not assert a solution for arbitrary height data.

## All intermediate gradients lift on the rim

Necessity and uniqueness of the scalar solution follow from the hull and comparison arguments of the chart. For sufficiency write $P=\nabla\psi$, $P_b=-Jh_b$, $H_b=N_b/u=h_b+l_b p$. Let $e=x_\theta/s$ with $s=|x_\theta|$, and $\nu=-Je$. The [one-sided quadratic inequality](R634-reconstruction-from-the-southern-height-including-common-zeros.md) gives
$$
 P=P_b-d_*(\theta)\nu,\qquad d_*\ge0.
$$
For $0\le d\le d_*$ set $P_d=P_b-d\nu$, $h=JP_d=h_b-de$. By the convexity of the boundary quadratic sublevel, $P_d$ admits the selected algebraic root $t\le w_b^2$. Here $\psi$ is threefold invariant by uniqueness, so $P(0)=0$ and $x\cdot P>0$ on every outer point by positivity of the Hessian along the radial segment. Thus $x\cdot P_d>0$ throughout the interpolation.

In fact the lift $Y=x+fp,\ H=h+lp$ defined by
$$
 fl=-x\cdot h,\qquad l^2=R(t)-|h|^2,\qquad f^2=t-|x|^2
$$
exists smoothly as a function of the point and gradient with $l>0$ throughout this boundary strip. At $f_b\ne0$ use
$$
 -x\cdot h=f_b(l_b-d(f_b)_\theta/s),\qquad
 x\cdot P_d=w_b A_0/u-d\,w_b^2(uz+Q_b A_0)/s .
$$
The first formula uses $x\cdot x_\theta=-f_b(f_b)_\theta$. The bracket starts positive and cannot vanish. Otherwise $(f_b)_\theta=w_b(Q_b z-u A_0)>0$ and insertion of the required $d$ in the second formula gives $-w_b(A_0^2+z^2)/(Q_b z-u A_0)<0$. When $f_b=0$, $x=w_b\nu$ and $P_b$ points radially out. Thus $0<|P_d|\le |P_b|$ and $l\ge l_b>0$ there as well. Smooth algebraic dependence follows from $\Delta=l^2+R'(t) f^2>0$.

At the solution endpoint of the strip the loop $(l+i\sqrt{R'(t)} f)^2$ has winding zero. Apply the [local holomorphic factor](R634-three-double-zeros-or-six-simple-branches-in-the-southern-height.md), whose interior proof uses no edge matching. Every interior zero would have positive index. Consequently there are none. This gives a global lift of the endpoint data, and smoothness by the same elliptic bootstrapping as in the inverse. In particular $dl=df B$ with $B=J D^2\psi$. The function $l$ stays positive by its divergence equation and the boundary minimum principle.

## An exact signed area on the gradient strip

On the strip use the one-form
$$
 \alpha=H\cdot(Y\times dY)/t .
$$
The same formula on the lifted scalar disk away from the pole gives a closed form, since
$$
 d\alpha(v_1,v_2)=
 \big[dH(v_1)\cdot(Y\times dY(v_2))-dH(v_2)\cdot(Y\times dY(v_1))\big]/t .
 \tag{1}
$$
Indeed the term with $H$ frozen vanishes because $Y\cdot H=0$, by differentiating $Y/|Y|$. On the disk $dH=dY B$ with $\operatorname{tr} B=0$, giving closure. At the center $H=p$, $Y=0$ and $dY$ is horizontal by orthogonality. On shrinking circles the integral tends to $2\pi$ by the horizontal identity derivative. The solution's boundary period is thus exactly $2\pi$. The measured collar also has period $2\pi$ by its material angle formula.

For the interpolation, write $x=a e+b\nu$, $b>0$, $Jx=b e-a\nu$. Directly from (1), using $h_d=-e$ with subscript here denoting derivative,
$$
 t\,d\alpha(\partial_d,\partial_\theta)=
 b(f_\theta+s l_d)+ f_d\, h_\theta\cdot Jx .
$$
To include the change of radius in this formula, put $L=lx-fh$, $M=lh+R'f x$. Implicit differentiation gives
$$
 \Delta\,df=-M\cdot dx-L\cdot dh,\qquad
 \Delta\,dl=R'L\cdot dx-M\cdot dh .
$$
Thus $\Delta(f_\theta+s l_d)=-L\cdot h_\theta$ and $\Delta f_d=L\cdot e$. Substituting and using $x\cdot L=lt$ proves
$$
 d\alpha(\partial_d,\partial_\theta)=
                 -\frac{l}{\Delta}\ h_\theta\cdot\nu .
 \tag{2}
$$
The last curvature factor $-h_\theta\cdot\nu$ is affine in $d$. At $d=d_*$ it is $s D^2\psi[e,e]>0$ since the chain-rule part $-d_*'e$ is orthogonal to $\nu$. At $d=0$ it is $\det(x_\theta,(h_b)_\theta)/s>0$. Indeed on the given collar the projection is a positive chart since $u(p\cdot\Omega_b)>0$ and the local height Hessian is positive. Hence (2) is positive on the whole strip.

Stokes' formula, equivalently pullback by $d=\lambda d_*(\theta)$ for $0\le\lambda\le1$, now gives
$$
 0=2\pi-2\pi=\int_0^{2\pi}\int_0^{d_*(\theta)}
             \frac{l}{\Delta}(-h_\theta\cdot\nu)\,dd\,d\theta .
$$
Therefore $d_*\equiv0$. The full gradient and both signed lifts agree. The no-loss and polar integration arguments of the exact inverse apply unchanged, giving the claimed full immersion.

The proof also bounds the $L^1$ normal derivative deficit on any such one-sided strip by the period excess divided by the minimum integrand in (2), if the top curve is a trial gradient with positive endpoint tangential Hessian. The exact identity is used here without shrinking the permitted radius or relaxing the spatial correspondence.

## The radius can be checked solely on the rim

Put $b=w_b^2$ and $R_b=R(b)$. Extend $R$ increasingly to larger arguments. For a strictly convex solution of the extended scalar equation the condition $t\le b$ is equivalent to
$$
 \left\|\begin{pmatrix} x/\sqrt b&J\nabla\psi/\sqrt{R_b}\end{pmatrix}\right\|_{\rm op}\le1 .
$$
Indeed the two diagonal minors of the identity minus its Gram matrix and the determinant of that difference give precisely the root inequalities at $b$. For each unit real pair $(\lambda,\mu)$ the corresponding column combination has Jacobian $\lambda^2/b+\mu^2\det D^2\psi/R_b>0$ by the vanishing trace of $J D^2\psi$. Its norm can have no interior maximum. Thus if the inequality holds on the rim then it holds on the entire disk. This argument does not use any sign of $R''$.

In fact the only rim condition needed is
$$
 (\nabla\psi-P_b)\cdot\nu\le0 .
$$
In the proof above for the longer radius range, a root always exists if $R$ is extended unboundedly with positive derivative. The proof of $l>0$ on the interpolating strip used only this one-sided gradient condition and $x\cdot P>0$. At $f_b=0$ the root stays at $|x|^2$ by the indicated radial argument. Thus the period comparison works directly, forces the exact rim gradients, and only then do we use the norm test to obtain the interior radius bound. The choice of the extension beyond the prescribed radius makes no difference.
