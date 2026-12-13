# Joining a thin axial helicoid to both rotating caps on the true shell

**Proved.** Keep the [rounded geometry, smooth outer regularization and end labels](./R940-smooth-rotating-end-caps-with-connected-flat-entrances-and-full-reach.md). The entrance disks can be joined through a long thin central region, equal to a helicoid along most of its length. This specifies a common outer boundary condition for replacing the middle strip. It retains the full reach, diameter and both displacement conclusions of the linked result. There is still no isometry imposed on the free side wall.

Put $h=H-T\delta$, $\Omega=rH/h$, for fixed $T>0$ and sufficiently small $\delta$. The desired central reference, written in horizontal and axial coordinates, is
$$
                        (Q_{\Omega y}(x,0),y).
$$
Fix an arbitrarily large constant $C$ compared to $T+1$. In the longitudinal region use $|x|$ as transverse size. Near each end use $Y=\sigma y-h$ and the frame $Q_{\sigma rH}$. Write the transverse and height coordinates in that frame as $\xi,z$. There the central reference is $z=\xi\tan(\sigma\Omega Y)$.

## The prescribed joining surface

Near each end take the conical function $V$ of the preceding proof with $\Omega$ in place of $r$ and $\xi$ in place of $x$. Choose its smoothed profile to vanish on a neighborhood of $(-\infty,0]$ and to equal $q$ on $[1,\infty)$. This last normalization follows by replacing the smoothed profile $B(q)$ by $(1-4\epsilon)B(q/(1-4\epsilon))$. It changes the second derivative estimate by $o(1)$. We may ensure the Hessian norm is below .965 for all small $\delta$.

Use $V$ for $Y\ge-2|\xi|$. In $-3|\xi|\le Y\le-2|\xi|$ interpolate with a smooth cutoff in $Y/|\xi|$ to $\xi\tan(\sigma\Omega Y)$, then use the exact helicoid for lower $Y$. The two expressions interpolated are $\sigma\Omega\xi Y$ and $\xi\tan(\sigma\Omega Y)$, whose differences through order $j=0,1,2$ are $O(|\xi|^{4-j})$ on that transition. Thus the cutoff adds only $O(\xi^2)$ to the Hessian bound. Away from both ends the true helicoid has principal curvatures $\pm\Omega/(1+\Omega^2x^2)$ by direct differentiation. The model is exactly flat for $Y\ge0$ in the end frame. This prescription is smooth except at the two origins.

First leave the origins out with neighborhoods contained in the inner strip. For a smooth reference with planar entrance disks, flatten $V$ to zero in smaller disks by the inner logarithmic cutoff of the preceding proof. The same cutoff is used on the partially interpolated model where necessary. The origin bounds on height and first derivatives are $O(\xi^2+Y^2)$ and $O(|\xi|+|Y|)$, also on the lower helicoid sector. Choose the flattening radii first and $C$ large enough to contain these disks with collars. Alternatively supply the entire inside by any smooth replacement meeting the matching hypotheses below.

## One cutoff along the long strip

Use a smooth frame $Q_{\gamma(y)}$ equal to $Q_{ry}$ away from fixed small end neighborhoods and equal to the constant end frames on smaller such neighborhoods. For example interpolate the angles with fixed smooth cutoffs in the axial variable, keeping $|\gamma(y)-ry|<.01$ on the strip. The frames and derivatives through order two are uniformly bounded independently of $\delta$. Write the common graph map as
$$
                 \Phi(x,y,z)=(Q_{\gamma(y)}(x,z),y).
$$
In the end neighborhoods $x=\xi$. Choose a transverse size $\rho$ which is $|x|$ inside $|y|\le h$, and a positive smooth homogeneous function of $(x,Y)$ away from the origin at an end for $Y>0$. Take it equal to $|x|$ for $Y<|x|/4$ and to $Y$ for $Y>2|x|$, interpolating by an angular cutoff. It is comparable to $|x|+Y_+$ and its first two derivatives are bounded by constants times $1,\rho^{-1}$ respectively.

Write $v$ for the joining surface and $u$ for the convolved reference level of the previous proof, both in this graph system. On
$$
                  C\delta\le\rho\le Ce^J\delta
$$
for fixed large $J$ they have uniformly bounded second derivatives and satisfy
$$
                 |u-v|\le A\rho^2,\qquad |D(u-v)|\le A\rho .           \tag{1}
$$
Here $A$ can be fixed independently of $C,J$ for sufficiently small $\delta$. To see this, the old upper surface contains the axis for $|y|\le H$ with tangent plane spanned by the axial direction and $Q_{ry}(1,0)$. The normal cone proof gives uniform graph neighborhoods there, and the convolution radius can be $o(\delta^2)$. In $|y|\le h$ the new axial data have the same zero height and transverse angle $\Omega y$ rather than $ry$, differing by $O(T\delta)$. Both longitudinal derivatives at the axis are zero. Taylor's formula across $x$ gives (1), since $C>T$. The conical functions are $C^{1,1}$ with the same bounds through the origins before the omitted part is cut out. For $Y>0$ use Taylor's formula from the end origin and $Y+|x|\le A'\rho$. Uniform graph bounds follow by compactness and the explicit end formulas.

Use $v$ inside, $u$ outside, and in between use $(1-\chi)v+\chi u$ with $\chi$ the logarithmic cutoff in $\rho$ of the earlier proof. All terms from differentiating the cutoff twice in the graph Hessian cost $O(1/J)$ by (1). In the possibly moving frame the second fundamental form is affine in the height Hessian for fixed lower jet, by differentiating $\Phi(x,y,z(x,y))$ twice and dotting with the unit normal. The lower jets of the cut surface differ from both old ones by $O(\rho)$, with uniformly regular first fundamental forms. Thus for either sign the curvature inequality of the joined surface differs from the weighted sum of the two inequalities by at most $O(1/J)+O(\rho)$ on unit chart vectors. This accounts for the axial derivatives of the rotating frame even away from the end charts. Choose $J$ sufficiently large, then $\delta$ small. The reference curvatures are bounded by $1/1.01+o(1)$ and those of the joining model are uniformly strictly below one. Hence the joined surface has a uniform strict principal curvature bound below one.

In the end corridors $Y>2|x|$ the cutoff depends only on end coordinates, $v$ vanishes, and $u$ is rigid throughout the annulus as in the previous proof, since $C$ is large compared to $T$. Thus a rigid passage still connects each planar entrance to all its marks. The convergence in local $C^1$ graphs and the compactness argument for the normal balls give reach at least one, and the mark transport and displacement estimates are unchanged.

**Replacement rule.** One may prescribe the displayed joining surface also on a collar immediately inside $\rho=C\delta$. Inside that collar any family of smooth or $C^2$ graphs agreeing on the overlap, with a uniform strict principal curvature bound below one, uniformly $C^1$ close to the reference graphs as $\delta\to0$, and preserving the rigid end passages gives the same geometric result. Require continuous dependence in $C^2$ for the fixed construction. No assertion of matching side metrics follows from the graph cutoff.
