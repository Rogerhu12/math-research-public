# A local spatial affine change installs all three metric coefficients with an explicit whole-surface tube budget

Let $X:M\to\mathbb R^3$ be a closed $C^2$ embedding with two-sided reach at least $r_0>0$. Fix a material point $p$, local coordinate differential $P=dX_p$ of rank two and a positive definite target form $G_p$ on that tangent plane. Write $C=X(p)$ and choose a spatial radius $w>0$. The following finite physical change fixes $C$, agrees with the original position outside $B(C,w)$, and installs $G_p$ exactly. Its new reach and the change of the diameter admit explicit bounds.

Set
$$
 H=P^T P,\qquad U=P H^{-1/2},\qquad
 S=I_3+U\big[(H^{-1/2}G_pH^{-1/2})^{1/2}-I_2\big]U^T,\qquad
 \delta=\|S-I_3\|_{\rm op}.
$$
The matrix is independent of the choice of coordinates at $p$, since it is the positive square root of the target form expressed relative to the Euclidean form on the physical tangent plane, extended by the identity in its normal line. Direct multiplication gives $P^TS^TSP=G_p$. The largest and smallest singular values of any other ambient linear map realizing that same equality on the physical tangent plane are the square roots of the extremal eigenvalues of $H^{-1/2}G_pH^{-1/2}$ when restricted to that plane. Testing the corresponding unit tangent vectors shows that its operator distance from the identity is at least $\delta$. Thus $S$ uses the least possible central change in the physical differential.

Define
$$
 W(x)=(x-C)\left(1-\frac{|x-C|^2}{w^2}\right)_+^4,\qquad
 \Phi(x)=x+(S-I)W(x),\qquad Y=\Phi\circ X.
$$
At $C$ one has $W=0$, $DW=I$, so $Y(p)=X(p)$ and $dY_p^TdY_p=G_p$. The construction is $C^3$ across the support boundary. For multiple sites use a sum of these corrections over pairwise disjoint open spatial balls, allowing tangency of their boundaries. For a continuous time family choose continuous centers, target forms and radii with the same disjointness at each time. All the bounds below then hold uniformly with
$$
 d=\sup_{t,j}\delta_j(t),\quad k=\sup_{t,j}\frac{8.5\,\delta_j(t)}{w_j(t)},\quad
 h=\frac{(8/9)^4}{3}\sup_{t,j} w_j(t)\delta_j(t).
$$
A uniform radius can be chosen for finitely many distinct material sites on a compact embedded movie by the positive minimum of their spatial separations. To preserve prescribed hard open patches, the selected spatial balls must also avoid those patches. If $d<1$, the whole ambient map is a diffeomorphism. The resulting closed surfaces have
$$
 \operatorname{reach}(Y_t(M))\ \ge \frac{(1-d)^2}{(1+d)/r_0+k},\qquad
 |\operatorname{diam}Y_t(M)-\operatorname{diam}X_t(M)|\le2h.                 \tag{1}
$$
Marked chord witnesses at points fixed by the changes are inherited exactly. An endpoint Hausdorff displacement in the quotient by all rigid motions loses at most $h_0+h_1$, where each endpoint can use its own displacement bound.

## The derivative and two-point estimates

For $v=|x-C|^2/w^2<1$, the two tangential eigenvalues of $DW$ are $(1-v)^4$ and the radial eigenvalue is $(1-v)^3(1-9v)$. The minimum radial value is $-16/27$ at $v=1/3$. Thus $\|DW\|\le1$ everywhere. The largest displacement of $W$ is $w(8/9)^4/3$, attained at radius $w/3$. Writing $z=|x-C|/w$, differentiation twice in a unit direction gives
$$
 \|D^2W[e,e]\|\le
 \frac{24z(1-z^2)^3+48z^3(1-z^2)^2}{w}
 =\frac{24z(1-z^2)^2(1+z^2)}w<\frac{8.5}{w}.
$$
The interior maximum is at $z^2=(2\sqrt2-1)/7\in(.261,.262)$, which gives the stated bound. Disjoint supports give $\|D\Phi-I\|\le d$, $\|D^2\Phi[e,e]\|\le k$ and $\|\Phi-\mathrm{id}\|\le h$ on the entire ambient space. A perturbation of the identity with Lipschitz constant $d<1$ has a global inverse by contraction for each target point. All three bounds remain valid along a straight chord that crosses several support balls.

Take any two points $x,y$ on the same original surface, $N$ an original unit normal at $x$ and $N'$ the corresponding unit normal at $\Phi(x)$. The vector $D\Phi(x)^T N'$ is parallel to $N$ and has length at most $1+d$. The two original normal balls give $2|N\cdot(y-x)|\le|y-x|^2/r_0$. Taylor's formula on the whole chord and the global lower Lipschitz bound give
$$
 2|N'\cdot(\Phi(y)-\Phi(x))|
 \le ((1+d)/r_0+k)|y-x|^2
 \le \frac{(1+d)/r_0+k}{(1-d)^2}|\Phi(y)-\Phi(x)|^2 .
$$
This is the global ordered-point criterion for the two normal balls in (1). The upper bounds for diameter and quotient Hausdorff displacement follow from pointwise displacement and the triangle inequality.

## Improvement on a whole neighborhood

Write $e(x)=12\delta |x-C|^2/w^2$ inside a chosen ball. The formulas for $DW$ give $\|D\Phi(x)-S\|\le e(x)$ since $1-(1-v)^4\le4v$ and $8v(1-v)^3\le8v$. At a nearby material point let $P_x=dX$, and let $G_x$ be the target tensor. If $B_x=P_xG_x^{-1/2}$, the relative error at that point is at most
$$
 \|B_x^T S^T S B_x-I\|+
 \|B_x\|^2\big(2(1+\delta)e(x)+e(x)^2\big).
$$
Both terms vanish at the central site itself, apart from roundoff in a numerical construction. The bound distinguishes the mismatch of the actual nearby tangent planes from the error introduced by blending the affine correction. Between support balls the original tensor stays in force. An error or convergence statement on an entire surface still requires covering those regions and retaining positive tube and displacement margins. Refining the sites at fixed amplitude shrinks their permitted radii and increases $k$ in (1).

The [finite Cartesian curvature control](R938-one-four-by-four-hermitian-gram-matrix-controls-the-actual-principal-curvatures-of-a-finite-cartesian-shape-change.md) is complementary where sharper local normal accelerations are available. The [signed-distance transfer](R939-the-signed-distance-to-any-tubular-comparison-surface-transfers-a-full-normal-tube-from-height-angle-and-actual-curvature.md) can give a larger global tube on a particular evolved world. The compact spatial maps above give a constructive finite-amplitude option on any already thick parent and do not require a rotational material metric.
