# An exact inverse for the southern height, including simultaneous zeros

Keep the [projected angular chart](R634-a-fixed-plane-domain-for-the-actual-southern-height.md) at a sufficiently close positive southern cut. Write $G$ for the measured planar domain, $\nu$ for its outer unit conormal and
$$
 Y_b=x+f_b p,\qquad H_b=h_b+l_b p=N_b/u_R,\qquad P_b=-J h_b .
$$
At the boundary $x=x_b(\theta)$. The following is an equivalence for existence of a smooth positive isometric **immersion** of the full disk with these spatial rim data. It does not assert global embedding or any uniform reach estimate.

Take a $C^{2,\alpha}(\overline G)$ solution of (1),(2) of the projected chart with positive definite Hessian up to the edge, $0<\alpha<1$, and $\psi(x_b)=p\cdot X_b$. Put
$$
 P=\nabla\psi,\quad h=JP,\quad y=|x|^2,\quad
 m=\int_0^1 R'(y+s(t-y))\,ds,\qquad
 \Xi=R(y)-|P|^2-2i\sqrt m\, x\cdot h .
$$
Two further tests suffice and are necessary.

1. The nonnegative number $\displaystyle\int_{\partial G}(P_b-P)\cdot\nu\,ds$ vanishes.
2. $\Xi$ has a continuous complex square root on $\overline G$ with trace $l_b+i\sqrt m f_b$.

The second test can be phrased solely in terms of winding on the complement of the zeros. On each path component require even winding on every loop, and agreement of the prescribed endpoint signs under continuation on each path between nonzero boundary points. This is the elementary lifting criterion for squaring on the punctured plane. At any zero continuity of the extension by zero follows from the modulus.

## A one-sided boundary inequality

The tangential derivatives agree by $dX_b=dY_b\times H_b$, hence $P-P_b=d\nu$ on the boundary. There
$$
 L(P)=f_b^2|P|^2+(x\cdot JP)^2\le f_b^2 R(w_R^2)=L(P_b)
$$
by (1),(2) and monotonicity. Half the gradient of this quadratic at $P_b$ is
$$
 M=f_b J(l_b x-f_b h_b)=-w_R f_b\Pi U_b/u_R .
$$
Using $\nu=-Jx_\theta/|x_\theta|$ and $U_b\cdot\nu=-Q_b f_b/|x_\theta|$ gives
$$
 M\cdot\nu=w_R Q_b f_b^2/(u_R|x_\theta|)>0
$$
when $f_b\ne0$. Thus $d\le0$. The analytic angular data have $f_b$ nonzero on a dense set. Otherwise $V_b\cdot p\equiv0$ forces $Q_b N_b\cdot p=u_R U_b\cdot p>0$, contrary to the negative normal height at the second mirror from the [true crossing estimates](R634-exactly-six-normal-height-crossings-at-either-physical-turn.md). By continuity the inequality holds everywhere. The first test is exactly $P=P_b$ and then $t=w_R^2$ on the boundary by uniqueness of the algebraic root.

## The square root is regular automatically

Necessity follows from the chart identities with $l=p\cdot H$, $f=p\cdot Y$. Conversely define $l+i\sqrt m f$ to be the prescribed root. Since
$$
 |\Xi|=R(t)-|P|^2+m(t-y),
$$
we have $f^2=t-y$, $l^2=R(t)-|P|^2$ and $fl=-x\cdot h$. On the complement of their common zero set these functions are $C^{1,\alpha}$ locally by implicit differentiation, the nonsingular factor being $l^2+R'(t) f^2$. Put $B=Dh=J D^2\psi$, so $B^2=-R'(t)I$. Then
$$
 l\,df+f\,dl=-h^T-x^TB,\qquad
 l\,dl-R'f\,df=R'x^T-h^T B .
$$
The second right hand side is the first multiplied by $B$. Multiplying once more by $B$ if necessary gives
$$
 dl=df B,\qquad \nabla l=-JA\nabla f,\qquad A=\operatorname{cof}D^2\psi .
 \tag{3}
$$
Thus $\operatorname{div}(A\nabla f)=0$ and $\operatorname{div}((A/R')\nabla l)=0$ off the common zeros. Both coefficients are uniformly elliptic.

Both functions are locally in $W^{1,2}$ throughout $G$. For example use $\eta^2(f-\delta)_+$ for a smooth compactly supported cutoff $\eta$ and $\delta>0$ as a test away from the zero set. The Caccioppoli estimate bounds the local energy of $(f-\delta)_+$ independently of $\delta$. Repeat for $-f$ and for both signs of $l$ and pass to the limit by weak compactness. Now (3) holds almost everywhere since both gradients vanish almost everywhere on their common zero set. The divergence equations hold weakly on the entire interior. Global $C^{1,\alpha}$ regularity follows by solving the linear divergence Dirichlet problems with these Hölder coefficients and smooth boundary data. Interior weak solutions continuous through the closed disk agree with those solutions by the maximum principle on interior exhaustions.

Consequently $t=y+f^2$ is $C^{1,\alpha}$. Uniformly elliptic Monge–Ampère boundary regularity gives $\psi\in C^{3,\alpha}$, directly by tangential differentiation in flattened coordinates and solving the determinant for the remaining normal derivative. Iterating the linear divergence and determinant regularity gives smoothness to the rim. No size or smoothness assumption on the common zero set was used.

## No interior loss of immersion

Define $D=l-df\,h$. On the rim (3) prescribes $df$ on both $x_\theta$ and $h_\theta$ by the given derivatives of $f_b,l_b$. These form a basis since $\det(x_\theta,h_\theta)=D^2\psi[x_\theta,x_\theta]>0$. The measured $\Omega_b$ annihilates both $dY_b$ and $dH_b$ by $\Omega_b\cdot dN_b=du_R=0$. Thus
$$
 df=-(\Pi\Omega_b)^T/(p\cdot\Omega_b),\qquad
 D=1/(p\cdot\Omega_b)>0
$$
on the rim, identifying a horizontal vector with its row covector in the first formula. In the interior
$$
 \nabla D=-D^2 f\,h,\qquad A:D^2 f=0 .
$$
Away from $h=0$ this gives $|D^2 f|\le C|\nabla D|/|h|$ by freezing $A$ and reducing to trace-free symmetric matrices. Differentiating once,
$$
 \operatorname{div}(A\nabla D)
 =(\partial_h A):D^2 f-A_{ij} f_{jk}\partial_i h_k
$$
with repeated indices summed, because $A$ has zero divergence. Thus $D$ satisfies a linear elliptic equation with locally bounded drift on this open set. Zeros of $h$ are isolated since $B$ is invertible, and the punctured domain remains connected. Any global minimum there gives constancy by the strong maximum principle.

At a zero of $h$ translate and make a determinant-one linear coordinate change putting the Hessian of $\psi$ there equal to $cI$, $c>0$. The vector $h=J\nabla\psi$ transforms contravariantly and (3) is unchanged in form. Subtract from $f$ its tangent affine function, which also solves the divergence equation. Unless $f$ is affine by strong unique continuation, the first nonzero homogeneous term of the difference is a harmonic polynomial $F_j$ of degree $j\ge2$. The leading term of $\nabla D$ is
$$
 -cD^2 F_j\,Jx=(j-1)cJ\nabla F_j .
$$
Its primitive changes sign about its central value. Hence there is no minimum at this point either. For affine $f$ the differential of $D$ vanishes identically. We have proved $D>0$ everywhere with the same lower bound as on the boundary.

## Integration and the material coordinates

Set $Y=x+fp,\ H=h+lp$. Equation (3) gives $dH=dY B$. The differential $dY\times H$ is closed since $\operatorname{tr} B=0$. Integrate it as $dX$ with one boundary value fixed. This recovers the whole boundary since the tangential differential agrees. The axial coordinate is $\psi$. Moreover $H\cdot(Y_1\times Y_2)=D>0$, so $X$ is regular with oriented normal $N=uH$, $u=R(t)^{-1/2}$. The shape is positive by the Gauss sign and boundary data, or directly from
$$
 -dN(v)\cdot dX(v)=u D\,\det(v,Bv)>0 .
$$
By uniqueness of the height problem and the threefold symmetry of the measured data, $h(0)=0$. Then $|l(0)|^2=R(t(0))>0$, hence $f(0)=0$, $l(0)=1$. This is the sole zero of $Y$.

Away from zero put $w=|Y|$, $V=Y/w$, $U=V\times N$, $\omega=dU\cdot V$. Direct expansion and then the $V$ component of closure give
$$
 dX=U\,dw/u+wV\,\omega/u,\qquad d(\omega/u)=0 .
$$
Regularity forces $dw\wedge\omega>0$. The only maximum of the radius is the boundary level $w_R$. Every intermediate level is one circle by the regular level flow from small central ellipses. On the boundary $\omega/u=d\theta_b$, so the angular period is $2\pi$ with precisely the measured parameter after a constant adjustment. The circle coordinate obtained from $\omega/u$ is degree one on every level, proving a global isometry to the punctured material disk with metric $dw^2/u^2+w^2d\theta^2$. It extends smoothly at the center by metric completion and local geodesic normal coordinates for the two smooth metrics. The original frame and angular shape column agree on the cut. The radial entry then agrees by Gauss and positive angular curvature, giving the full second jet needed for joining.

This proves the equivalence. Existence of the convex height satisfying the two tests for the given data remains to be established.
