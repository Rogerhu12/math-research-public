# The two twisting caps are joined by a whole strip of fixed metric with independently turning stations and parallel saddle bands

**Proved.** In the [rounded twisted box](R940-a-rounded-twisted-box-with-true-initial-diameter-and-two-sided-tube.md) take the end angles $\pm rH$, $-.19\le r\le .185$, and the [twelve rigid marks](R940-twelve-rigid-end-marks-beat-all-reflections-on-a-twisted-shell.md). There is a $C^2$ continuous family of $C^2$ embedded spheres with
$$
   D_0<9.80310,\qquad {\rm reach}\ge1,\qquad
           \delta_{\rm mat}>.3054D_0,\qquad \delta_{\rm E}>.004 .
$$
Both changes are at the final pose. There is **one exact common metric on a connected disk** containing the two rigid end patches with all twelve marks, and a positive-width strip joining them over the full axial distance between their planar entrances. More than any prescribed fraction less than one of the strip area can be in strictly negative curvature regions. Both signs of the twist, including zero, use the same material surface and the same metric there. All dimensions are fixed before taking the motion.

The strip can include any sufficiently large finite number $N$ of cells, with internal rigid cross plates whose rotation angles admit independent small changes at the fixed metric. We also prove a variant with any prescribed finite number of parallel bands, each admitting independent internal bending while retaining exact common material data all the way between the caps. The latter variant permits arbitrarily narrow gaps in the region used for this extra control.

In the first statement the **one complementary disk** still lacks a common metric. In the variant there can also be small gaps between parallel bands where the metric is free. Neither assertion controls the metric error on the entire sphere.

## 1. The longitudinal strip

Use the coordinates of the twisted box. The axis is $y$, the transverse plane is $(x,z)$ with $Q_\phi(x,z)=(x\cos\phi-z\sin\phi,x\sin\phi+z\cos\phi)$, and $H=2.54$. Put
$$
           \epsilon=\frac{2H}{N+2},\qquad y_-=-H+\epsilon,\qquad
                    y_+=H-\epsilon=y_-+N\epsilon .
$$
This is the entrance choice $T=1,\delta=\epsilon$ of the [smooth rigid cap construction](R940-smooth-rotating-end-caps-with-connected-flat-entrances-and-full-reach.md).

Use $N$ copies of the [four-pulse strip](R940-four-saddle-pulses-turn-a-flat-seat-around-a-longitudinal-axis-without-changing-its-axial-position.md), in the order from $y_-$ to $y_+$. The $j$th copy, $0\le j<N$, begins at world axial coordinate $y_-+j\epsilon$, with transverse frame $Q_{\phi_j}$, where
$$
      \phi_j=-rH+(1+2/N)r j\epsilon+\epsilon b_j,\qquad
                     b_0=b_N=0,\qquad |b_j|\le .002 .
$$
Set $\omega_j=(\phi_{j+1}-\phi_j)/\epsilon$. For $N$ sufficiently large $|\omega_j|<.20$, and $\phi_N=rH$. These choices give the claimed independent station controls, with arbitrary continuous $b_j$ in the displayed box. Take the fixed small gap fraction $\mu$ in the four-pulse construction as small as desired. All copies have **exactly the same** metric and strip width. The end collars (1) there are affine with no residual translation, and therefore match over the full width at each joint, on both sides of each internal cross plate. The unscaled transverse material coordinate on the strip is the same across all cells. The negative pulses occupy at least fraction $1-\mu$ of the area, since their density is at least one whereas that of the flat gaps is one.

We will keep a slightly narrower material strip of width $2c\epsilon$ for some fixed $c>0$. In particular the center line joins the two prescribed points with their entire prescribed frames. The next steps ensure that the **sides** of the actual strip can be fitted into the shell without losing the curvature or the global tube.

## 2. A graph extension uniform across all the plates

Use $F,f,G,g$ from (2) of the four-pulse proof. Write $S=(y-y_-)/\epsilon$ for a scaled **world** coordinate. Put $F_*(S)=F(S-j)$ on each unit interval $j\le S\le j+1$ of the strip and zero outside $[0,N]$. Define $\Phi$ by
$$
       \Phi(S)=\sum_{i<j}\omega_i+\omega_j G(S-j)\quad(j\le S\le j+1),
$$
continued as constants on both ends. Thus $-rH+\epsilon\Phi(j)=\phi_j$. Each join has a constant collar for $\Phi$ and a zero collar for $F_*$. We have
$$
                 |F_*''|\le .5,\qquad |\Phi'|\le .20/.97 .
$$
All derivatives used through order two are uniformly bounded, except for the potentially large **value** of $\Phi$. Use the following rotating graph coordinates, writing the displayed pair in the world $(x,z)$ plane:
$$
    y=y_-+\epsilon S,\qquad
    (x,z)=Q_{-rH+\epsilon\Phi(S)}(\epsilon X,\epsilon^2 U(X,S)).             \tag{1}
$$
On each cell one may instead use a fixed frame $Q_{\phi_j}$. In its scaled planar coordinates the first coordinate is $X+o(1)$ and the height after division by $\epsilon^2$ is
$$
                     U(X,S)+X(\Phi(S)-\Phi(j))+o(1).                        \tag{2}
$$
The estimates hold through order two for the coordinate expressions at fixed $(X,S)$ on any fixed bounded $X$ range, uniformly on that cell when $U$ is bounded in $C^2$. Indeed these are Taylor expansions of sine and cosine with bounded scaled arguments and derivatives after subtracting $\Phi(j)$. The same proof works outside the axial interval in the frame of the nearest end. In using a Hessian bound one can compute the graph Hessian at the corresponding point by the chain rule, since the planar coordinate change has derivative $I+o(1)$ and second derivative $o(1)$. No modulus of continuity of third derivatives is needed. Conversely a bounded scaled graph in those fixed frames gives (1) on a slightly smaller window by the same calculation.

In (1) the actual strip is a graph $U_{\rm strip}$ on some fixed small scaled width about $X=0$, including the affine collars extended to the outside. Indeed projection on each cell in its fixed frame is uniformly close in first derivative to the identity in physical length coordinates by the four-pulse proof. It covers a smaller common rectangle. The end edges project to the two lines of constant $y$, and the interior is between them because the longitudinal $y$ derivative is positive. The changes to the coordinates (1) preserve these properties. By (7) of that proof and (2),
$$
 \begin{split}
       U_{\rm strip}(0,S)&=F_*(S)+O(\epsilon),\\
       (U_{\rm strip})_S(0,S)&=F_*'(S)+O(\epsilon),\qquad
       (U_{\rm strip})_X(0,S)=O(\epsilon).
 \end{split}                                                                \tag{3}
$$
Its fixed-frame scaled graph Hessian has norm below $.81$, and (1) has uniformly bounded derivatives of the height through order two on this window.

For all $X$ use the auxiliary height
$$
 U_{\rm ext}(X,S)=F_*(S)+\frac12\int_{S-X}^{S+X}\Phi(v)\,dv-X\Phi(S).          \tag{4}
$$
It vanishes whenever $S\le-|X|$ or $S\ge N+|X|$. In a fixed frame its leading height (2) is $F_*$ plus the integral with $\Phi(j)$ subtracted from the integrand. The Hessian of the integral term including the factor $1/2$ has eigenvalues $\Phi'(S+X)$ and $-\Phi'(S-X)$, in the two diagonal directions. The Hessian norm of the leading height is therefore below $.71$. This bound holds for any fixed large scaled width, with the $o(1)$ conversion error to the physical graph taken after fixing that width. The value and gradient on the axis in (1) equal the leading terms of (3).

We can now join the two graphs. Choose a fixed small $d_0$ within the strip window, smaller than the half-length of the scaled flat collars at the two ends. On $d_0 e^{-J_1}\le |X|\le d_0$ take a smooth cutoff in $\log(|X|e^{J_1}/d_0)/J_1$ between the strip and (4), constant near its endpoints. On the inner part retain the exact strip. Their difference in (1) is $O(X^2+\epsilon)$ and its gradient is $O(|X|+\epsilon)$ by (3) and uniform second derivative bounds. Derivatives of the cutoff are bounded by $C/(J_1 |X|)$ and $C/(J_1 X^2)$. Hence by (2) in fixed frames the graph Hessian is a convex combination up to $O(1/J_1)+o(1)$ as $\epsilon\to0$ for fixed $J_1$. Choose $J_1$ large enough for a norm below $.88$ for small $\epsilon$. The retained exact portion contains a positive material half-width $c\epsilon$, because the central projected transverse position is $O(\epsilon^3)$ and the transverse derivative is near one in the corresponding fixed frame. Take $c$ small enough, for instance less than $d_0 e^{-J_1}/4$ after reducing the initial graph window if needed.

Near each entrance the inner part and (4) are both zero on a common open collar of the edge for $|X|\le d_0$ after decreasing $d_0$ once before the cutoff. This holds for (4) because $\Phi$ is constant on the end collar. Beyond the ends the resulting surface in the outward sector of axial distance greater than $|X|$ in scaled units is exactly a plane with the rigid end rotation.

## 3. Joining the actual twisted shell

As in the smooth cap construction, start with the zero level of the radially mollified signed distance to the twisted shell, with smoothing radius $o(\epsilon^2)$. Its principal curvatures have absolute value at most $1/1.01+o(1)$, with uniform convergence in local $C^1$ graphs to the reference shell as $\epsilon\to0$. We describe the overlap with (1) to ensure that the estimate does not deteriorate on the long part of the join.

Take a smooth nonnegative $\nu$ vanishing on $(-\infty,0]$, equal to the identity on $[1,\infty)$, and put
$$
                   \rho=(1+X^2+\nu(-S)^2+\nu(S-N)^2)^{1/2}.
$$
In each fixed frame above, for $1\le\rho\le C_*$ with any fixed large constant $C_*$, the smoothed shell near the axis is a scaled height graph as in (2). Its height is $O(\rho^2)$, gradient $O(\rho)$ and Hessian norm at most $1/1.01+o(1)$, with the constants in the first two bounds independent of $C_*$ when $N$ is sufficiently large depending on $C_*$. To verify this, at each physical point on the axis with $|y|\le H$ the old shell has height zero and tangent directions $e_y,Q_{ry}e_x$. The core has a supporting normal there at depth $-1.01$ with no axial component. The chosen cell frame differs from $Q_{ry}$ by $O(\epsilon)$ on the cell, uniformly because $b_j$ is bounded. Thus in this frame the smoothed height and gradient at the axis are $o(\epsilon^2)$ and $O(\epsilon)$ in physical units, by the distance smoothing and uniform graph bounds. Taylor's formula and the curvature bound give the stated estimates. Beyond an entrance use the same argument starting at the entrance, with axial increment at most $\epsilon\rho$ up to a fixed additive multiple of $\epsilon$. In all these charts the physical slopes tend to zero for fixed $C_*$. The graph in (1) exists by the coordinate calculation above and the implicit function theorem. These charts agree as they describe the same local sheet.

For (4) the corresponding leading fixed-frame height and gradient bounds are also $O(\rho^2),O(\rho)$, by the derivative bound on $\Phi$ and the fact that $\Phi(S)-\Phi(j)$ is bounded in each chosen frame. Join the two graphs in (1) on
$$
                              M\le\rho\le M e^{J_2}
$$
by a smooth cutoff in $\log(\rho/M)/J_2$, increasing from the extension to the smoothed shell. Use $M>20$. The first and second cutoff derivatives are bounded by $C/(J_2\rho)$ and $C/(J_2\rho^2)$, respectively. The leading fixed-frame expressions (2) interpolate by exactly this same cutoff because the added term is common. Differences of the values and gradients have the bounds just proved. The chain rule in (2) therefore gives the fixed-frame graph Hessian as a convex combination up to $O(1/J_2)+o(1)$. Choose $J_2$ large, and then $N$ sufficiently large with $C_*=M e^{J_2}+2$ fixed, for a uniform absolute principal curvature bound below $.998$. This includes the narrow inner join in Section 2.

The modification has physical position and first derivative differences tending uniformly to zero in local graphs. It preserves embedding and topology. More explicitly the modified part is a graph in the coordinates (1) on the same domain as the corresponding old graph and is unchanged near its outer boundary. The changing horizontal directions in (1) are just rotations depending on $y$, so different $y$ coordinates cannot meet. Each transverse slice in the graph is single valued. No other sheet enters these uniformly shrinking graph neighborhoods, by compactness of the original embedded family and the common local charts. The uniform tube argument in the smooth cap proof now applies. A failure of a unit normal ball inequality at a pair with nonvanishing limiting separation contradicts the original radius $1.01$. At vanishing separation use a common sufficiently low-slope tangent chart. Its graph Hessian is strictly below one by the uniform curvature margin and $C^1$ graph convergence. Taylor's formula again rules out failure. In fact there is a strictly larger fixed lower bound than one by the same argument using any sufficiently close larger radius. All estimates are uniform for the station controls.

The connected rigid passages at both ends survive this join. In the outward end sector with scaled axial distance $Y>0$ from the entrance and $|X|<Y/10$, the inner formula is the rigid plane. On the outer annulus in this sector $Y$ is large and the axial distance beyond the core end in scaled units is $Y-1>.8Y$. As in the smooth cap proof the circular rounding of the end rectangle has axial to horizontal normal ratio greater than $.19$ times the transverse distance. This strict inequality persists in the smoothing ball. Thus the smoothed graph there is itself independent of the motion in the end frame. Both the cutoff and (1) in this outward sector use only that frame, so the entire passage is rigid. Along the axis it reaches the open planar entrance and the whole width of the retained strip. The same paths through the end faces reach all six marks on each end, as proved in the smooth cap construction.

Take the two rigid patches to be closed disk neighborhoods inside those rigid regions, meeting the strip along its planar end edges, including neighborhoods of the attachment on the cap side. One can take small regular neighborhoods of finite embedded trees connecting the marks to the flat entrances, thickening the entrance intervals to one side. The union with the retained strip is a disk. The markings extend continuously to the entire sphere. For clarity, for nearby times the marked disk, with a slightly enlarged collar, is a small $C^1$ change of the earlier one. The prescribed identification there extends to an ambient map on a neighborhood by local graph charts and a transverse field, and can be cut off farther out. One may use a smooth transverse field close to the continuous normal of the earlier surface, extend the small displacement constantly on its short transverse segments, and multiply by a smooth cutoff equal to one on the disk. This yields a $C^2$ diffeomorphism for sufficiently small change. After pulling back, the surfaces agree there, and transverse graph projection from the earlier sphere identifies the rest, fixing that disk. Finite subdivision of the time interval gives the claimed continuous registration. The exact metric on the disk follows from the affine collars, rigid placements and the four-pulse construction. Endpoint errors in positions and marks can be made less than $.002$, hence the twelve-mark inequalities give the stated diameter and both changes.

## 4. Optional independent control in any finite number of parallel bands

We give a stronger version of local control than simply slicing the same strip into pieces. Freeze a sufficiently large $N$ and the corresponding positive widths. Within a possibly narrower fixed transverse interval $[-w,w]$ one may specify any finite number $m$ of disjoint closed subintervals of positive lengths separated by positive gaps. Their total length may be arbitrarily close to $2w$. The corresponding longitudinal strips, all joining the rigid caps, can undergo independent small changes in the interior of a chosen pulse, with exactly the same metric and the same data outside that pulse. If the lateral gaps are left free in the modified part, the changes still fit in a whole sphere with the preceding strict estimates.

Here is the construction. Take a compact longitudinal interval strictly inside one pulse where $k$ is bounded away from zero uniformly, first on the center line, then on a common small width. For a line of fixed transverse coordinate $x_i$ in that width use its arclength and physical frame $T,E,N$ as Cauchy data. Its geodesic curvature $-H_x/H$ and speed $H$ are prescribed by the metric. Its normal curvature and mixed rate can be changed by smooth bumps supported strictly inside the interval, using the frame equations of the four-pulse proof. The differential of the end position and frame has full rank six even with bumps in any smaller open interval. Indeed each rate variation produces a rotation of the remaining part around an axis through the current point $P$, in direction $E$ or $T$ up to a sign. If a nonzero linear functional annihilated these possible variations, constant vectors $a,b$ would satisfy
$$
                          a+b\times P=\lambda N
$$
throughout that interval. Differentiate and dot with $T$ to obtain $\lambda k=0$. Thus $a+b\times P=0$ everywhere there. Since $k$ is nonzero the curve cannot lie in a line, and $a=b=0$. The fixed geodesic curvature does not enter the axis variation argument, since it is unchanged. As in the [six-control proof](R940-a-full-width-saddle-bend-between-two-straight-flat-edges-with-exact-plate-poses-and-thirty-eight-percent-motion.md), the positive Gram matrix of the axis fields against a compactly supported weight supplies six continuous choices of controls. Apply the implicit function theorem to restore the exact end frame and position after varying a seventh bump with disjoint support. This seventh rate change survives on the central line of that band.

The transverse Codazzi equations there are strictly hyperbolic with smooth coefficients and $k$ separated from zero. The transport argument in (6) of the four-pulse proof, now on an interior rectangle, gives a uniform short transverse continuation from each line. By finite propagation it is unchanged outside a slightly wider longitudinal interval still strictly inside the pulse. Indeed the speeds are bounded on the compact data range, so that for sufficiently small width every backward characteristic from outside the wider interval meets the unchanged data region, also throughout the domain of dependence of the coupled system. The positions and frames there agree by the same transverse integration. All assertions are uniform near $x_i=0$ by compactness, and the width $w$ can be chosen smaller than a quarter of the allowed continuation width. These choices are made before selecting the finitely many subintervals.

For each band take $x_i$ in its interior and use this exact continuation across the whole band. In the gaps and just outside $[-w,w]$ interpolate the small displacement from the original strip to zero with cutoffs in the old transverse coordinate. For the fixed finitely many gaps take the perturbations small enough after fixing the cutoffs. The resulting family is arbitrarily close in $C^2$ to the preceding one, so the strict embedding, tube and numerical margins persist. The coefficients of the seventh bumps can vary independently and continuously in sufficiently small nontrivial intervals. On each band the full metric is exactly the original one. The portion where it may have changed inside the strip is confined to the chosen gaps and outside margins in the short pulse interval. The exterior complementary disk remains free as before.
