# One fixed disk from tip to tip of the long radial arms with a saddle strip through the pinched core

**Proved.** The [pinched strip with two long arms](R940-a-twisted-strip-with-two-long-radial-ends-and-a-true-tube-has-over-six-units-of-tip-chord-gain.md) admits smoothings and connections giving $C^2$ paths of embedded spheres, with
$$
 D_0<9.9304,\qquad \inf\operatorname{reach}>1,\qquad
                   \delta_{\rm mat}>3.349,\qquad \delta_{\rm E}>.784.
$$
The marks achieving the bound are on one closed disk of exactly common metric. The disk traverses two long radial arms and the full axial interval. Each radial part is rigid. The axial part can have any prescribed fraction less than one of its area covered by strictly negative curvature pieces. The complement is one open disk where we still need a metric construction.

We will also use the shorter motion $0\le q\le .63$. On this interval the same construction gives, at its own final pose,
$$
                 \delta_{\rm mat}>3.052,\qquad \delta_{\rm E}>.487.      \tag{1}
$$
The smaller range is useful for retaining more marks on the long arms.

## 1. Smoothing and the rigid passages

Use $F,K,\theta,n_\theta,e_\theta,E,b,H,L$ from the linked proof. All statements below are uniform over $0\le q\le .68$. Write $a_q=\theta'(H)=\theta'(-H)$. In particular
$$
             0\le a_q\le .45(17/49)<.157,\qquad |\theta'|<.347.
$$
Let $\epsilon=2H/N$ with large $N$. First smooth the level $d_K=b$ by convolving distance with a radial nonnegative smooth kernel of radius $o(\epsilon^2)$ on a fixed annulus about that level. Use the level of the convolved function obtained at a point of distance $b$ from an isolated point in three-space, for the same radial kernel. This level differs from $b$ by less than the kernel radius. It preserves exactly any spherical arc where the entire kernel sees just that point as nearest foot.

As in [the high rate construction, Section 4](R940-the-two-eccentric-caps-are-joined-by-a-single-exact-saddle-strip-at-high-twist-rate.md), on the new level the principal curvatures have absolute value at most $1/b+o(1)$. Indeed on an $o(1)$ neighborhood of the level the two tangent radius-$b$ balls of the old shell give the signed distance upper and lower supports by the corresponding sphere distances. The Hessian bounds there are $\pm(1/b+o(1))I$ in the sense of quadratic forms. The signed distance agrees with $d_K-b$ there. Convolution preserves the bounds and the gradient norm tends uniformly to one. In fixed regular transverse charts the change in position and first derivatives is $o(\epsilon^2)$ by the uniform Lipschitz gradient bound. The smoothings depend continuously on the motion parameter in every spatial derivative for fixed kernel.

At end $\sigma=\pm1$ the following meridian in the terminal frame has the desired rigid geometry before smoothing. Its coordinates are $x n_{\sigma q}+\sigma z E$. In order from the axis to the far tip use
$$
\begin{array}{ll}
 (x,z)=(b(1-\cos t),H+b\sin t),&0\le t\le \pi/2,\\
 (x,z)=(x,H+b),& b\le x\le b+L,\\
 (x,z)=(b+L+b\sin t,H+b\cos t),&0\le t\le\pi/2 .
\end{array}                                                             \tag{2}
$$
All its normal directions are admissible in that proof. Every point of the meridian except the initial point has a neighborhood where the distance function is exactly distance to the rigid terminal segment. To justify this, over the interior of the terminal segment the nearest point on that segment gives a direction perpendicular to its tangent. Wherever the two-dimensional part can also approach the foot, the direction has strictly positive pairing with $\sigma F_y$. In the one-dimensional part this last condition is unnecessary. At either endpoint the normal cone of the segment permits the additional radial component and the same assertion follows. The inequalities persist on a neighborhood by projection onto the segment and continuity. The global ball bound of the linked proof then makes this segment projection the actual foot.

Near the initial point use coordinates $\xi$ along $e_{\sigma q}$ and $Y=\sigma y-H$. In the cone $Y>2|\xi|$ with $Y$ sufficiently small and positive, the nearest foot on the original surface chart, and in a neighborhood in the ambient space, is the fixed endpoint $b n_{\sigma q}+\sigma H E$. Indeed the radial component is strictly negative and the other condition, before normalizing, is $Y+\sigma b a_q \xi>0$. The same conclusion holds after convolution on the smaller cone $Y>3|\xi|$ at sizes bounded below by a fixed multiple of $\epsilon$. The original spherical graph there is preserved exactly. These facts will join the rigid arms to flat entrances. Away from the entrances the smoothed meridian is understood as the nearby curve in the same plane on the smoothed surface, for instance by normal projection from (2) in that plane. Transversality holds uniformly, and the curve has a rigid open neighborhood extending to the tip.

## 2. A model that has no straight axial collar on the original shell

Use a ruled graph with zero height on the axis and actual transverse tangent $e_{\theta(y)}$ in the interior. In other words the model there is
$$
                          \xi e_{\theta(y)}+yE .
$$
At small transverse sizes its curvature norm is at most $.347+o(1)$ by its mixed second form on the axis. In the terminal fixed frame write transverse points as $\xi e_{\sigma q}-z n_{\sigma q}$, so the ruled graph there has height $\xi\tan(\theta(y)-\sigma q)$. Use the [conical model and outer cutoff](R940-joining-a-thin-axial-helicoid-to-both-rotating-caps-on-the-true-shell.md), with the following details for the nonconstant rate.

For $Y\ge-2|\xi|$ use the graph of
$$
       V=-\sigma a_q\,\xi|\xi| B(-Y/|\xi|).
$$
Here the smooth profile vanishes on a neighborhood of the negative half-line and equals its argument from one on. Use the profile from the linked proof. Its Hessian estimate, linear in the rate, is now below $.81$ since $a_q<.157$. For $-3|\xi|\le Y\le-2|\xi|$ join this graph to the ruled one by a fixed smooth cutoff in $Y/|\xi|$, taking the latter farther in. In the joining range the graphs differ in orders $j=0,1,2$ by $O(|\xi|^{3-j})$, from the Taylor expansion of $\theta$ at the end. Thus the extra Hessian cost is $O(|\xi|)$. Use only the portion of the model outside the inner replacement below. The model is flat on $Y\ge0$.

For any sufficiently large fixed $C$ keep that model out to size $C\epsilon$ and join it to the smoothed level over
$$
                   C\epsilon\le \rho\le C e^{J_4}\epsilon .
$$
Here $\rho$ is the absolute transverse graph coordinate except on the outside of the end, where it is a smooth homogeneous interpolation comparable to $|\xi|+Y_+$, equal to $Y$ when $Y>2|\xi|$. The chart uses a smoothly varying frame fixed on small end neighborhoods as in the linked proof. The old and new graphs differ by $O(\rho^2)$ in value and $O(\rho)$ in gradient. In the interior this follows by their matching axis position and tangent before smoothing, and beyond the ends by the matching first jet at the origin. Uniform graph bounds follow from the original tube, by compactness. The first two derivative estimates on the logarithmic cutoff are $O(1/(J_4\rho))$ and $O(1/(J_4\rho^2))$. Consequently the extra second form cost is $O(1/J_4)+o(1)$, with the lower jet differences giving the $o(1)$ also in the moving frame. The bound is uniform for fixed $C,J_4$ with $J_4$ sufficiently large. This keeps principal curvatures uniformly strictly below one. On $Y>3|\xi|$ the cutoff joins the fixed plane to the rigid spherical chart from Section 1. It is itself fixed in that frame.

## 3. The actual strip

Use the [sharp longitudinal joint](R940-a-longitudinal-twist-between-two-flat-seats-has-sharp-unit-curvature-cost.md) and Sections 1 through 3 of the high rate construction linked above. Take its $\Gamma=.73$, $p>.995$ and sufficiently small bias. Here the full interval is subdivided, with
$$
       y_j=-H+j\epsilon,\qquad \phi_j=\theta(y_j),\qquad
                 \omega_j=(\phi_{j+1}-\phi_j)/\epsilon .
$$
The rate bound is below $.347$ and successive differences are $O(\epsilon)$. All end frames match exactly. In particular the concatenation ends at $\sigma HE$ in the prescribed terminal frame, with flat collars. The small positive material half-width is a fixed multiple of $\epsilon$ after the pulse profiles have been chosen. Its central material line has first transverse coordinate $O(\epsilon^3)$ and normal displacement $O(\epsilon^2)$ in each cell frame. The inner estimates and extension of that proof only require the rate bound and slow variation between the $N$ cells. They allow affine continuation past both endpoints, including the case of a jump from the last rate to zero. In the short-interval estimate of that proof take zero pulse profiles on the continuation, bounding the remaining profiles by the nearly constant rate in the adjacent cells. Their second derivative estimates remain valid.

We spell out how to end the extension on the model of Section 2. In the scaled coordinates of the high rate proof, the transverse position is
$$
  \epsilon X e_{\gamma(S)}-\epsilon^2 U(X,S)n_{\gamma(S)},\quad
      S=(y+H)/\epsilon,\quad \gamma(S)=-q+\epsilon\Phi(S),
$$
where $\Phi$ is the integral of the mixed rate on the actual cells and is constant beyond them. Use the same signs of the local coordinates by a fixed orthogonal identification. In a fixed cell frame the leading scaled height is
$$
                       U+X(\Phi(S)-\Phi(j)).
$$
The exact strip is joined to the mollified convex extension by the first logarithmic cutoff of Section 4 of the high rate proof. The scaled fixed-frame leading graphs have a uniform strict Hessian bound below one. Their value and first derivative bounds are $C_0(1+X^2)$ and $C_0(1+|X|)$, including beyond the ends. The constants can be taken independent of the fixed outer scaled width by making $N$ sufficiently large after all widths are chosen.

In this second cutoff use the model of Section 2 as the outer graph, instead of the smoothed surface. Its fixed-frame scaled bounds on $20\le |X|\le X_*=20e^{J_2}$ have the same form. In the ruled portion this follows since $\gamma(S)-\theta(y)=O(\epsilon)$ and both angles vary by $O(\epsilon)$ on a cell. The conical deviation is $O(\epsilon^2 X^2)$ in physical height and $O(\epsilon|X|)$ in gradient. Beyond the ends the model has exactly zero height in the terminal frame. This last property removes any need for a cylindrical collar of the original surface. Join by the same second logarithmic cutoff over this interval. The leading curvature cost beyond the convex combination is $O(1/J_2)+o(1)$. To check the frame choice directly, at each scaled point in a cell use the fixed cell frame. The first scaled transverse coordinate in that frame is $X+o(1)$ in two derivatives on the fixed range. The height has the common additive frame term displayed above, up to $o(1)$ in two derivatives. Equivalently the physical Hessian in the fixed frame has the convex combination plus the two cutoff derivative terms and $o(1)$. This uses the scaled graph and first and second derivative bounds for the outer model, including the conical region away from its origin.

Further cut the inner part to zero over $0\le Y/\epsilon\le J_3$, with a fixed smooth axial cutoff constant near both ends, applied inside the second transverse cutoff. The cost is bounded by
$$
         O((1+X_*)/J_3+(1+X_*^2)/J_3^2)
$$
because the frame and outer model there are fixed. The affine center is unchanged. Take $J_2$ large, $J_3$ large compared with $X_*$, and $C$ larger than ten times $J_3+X_*$. Thus the full inner replacement agrees with the model on the collar of $\rho=C\epsilon$, including where the outer cutoff of Section 2 changes to the radial end coordinates. All scaled lengths here are fixed before taking $N$ large. As in the cited construction the first inner logarithmic length is taken large and the auxiliary mollification small enough for its own strict Hessian bound.

These operations give continuous dependence in spatial $C^2$ and first jet convergence to the original carrier as $N$ increases. All principal curvatures are uniformly strictly below one. A failure of embeddedness or of a radius strictly above one for arbitrarily large $N$ would contradict either the limiting tube on separated pairs or the strict curvature bounds on uniformly small tangent graphs for coalescing pairs. The latter estimate follows by integrating the Hessian in a graph with arbitrarily small slope. This proves the required uniform reach after fixing a large finite $N$.

## 4. The marked disk

Start with the material strip. Extend each end along the affine passage on its outward side, then through the rigid radial cutoff of Section 2 in $Y>3|\xi|$. The middle line there continues exactly at $\xi=0$ to (2) with the smooth continuation of Section 1. In the spherical transition at $\xi=0$ the radial position is
$$
          x=\chi(Y)\big(b-\sqrt{b^2-Y^2}\big),                         \tag{3}
$$
where $\chi$ is the outward logarithmic cutoff. This uses the exact spherical choice of the smoothing level. Before that transition use $x=0$. The middle line and a positive-width neighborhood now run rigidly through each terminal arm, ending at the genuine tip. Take a closed strip with a smooth thickening in each rigid end, keeping the entire path and tips. Its corners can be rounded inside the available open overlaps. This is one closed disk of exact common metric. The complementary open disk admits material coordinates extending this motion by small-time transverse graph identifications followed by extension of the prescribed parametrizations on the disk, as in the high rate construction. The uniform metric assertion is only on the closed disk.

The tip neighborhoods are unchanged and the rest of the surface can be made arbitrarily close to the original shell. The diameter and displacements therefore follow from the original pair calculation. For (1) use
$$
           10.9048<2\sqrt{H^2+(L+2b)^2\sin^2(.63)}<10.9049
$$
and the same initial diameter bound. The lower bound for all intrinsic distances between the tips also persists with an arbitrarily small loss by the uniform first jet approximation. No intermediate phase incurs a short route between those labels.
