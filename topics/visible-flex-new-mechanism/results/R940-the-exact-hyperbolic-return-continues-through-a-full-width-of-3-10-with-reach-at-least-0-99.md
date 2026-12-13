# The exact hyperbolic return continues through a full width of 3.10 with reach at least 0.99

**Proved.** In the [exact screw crossing and closed return](./R940-an-exactly-isometric-thick-punctured-torus-with-a-closed-hyperbolic-return.md) one can choose the common metric across the return to be
$$
       dy^2+\cosh^2(\kappa y)\,dx^2,\qquad
            x\bmod 2\pi,\qquad \kappa=1/\sqrt{10}.
$$
The actual frame data closed there give an exact moving embedding of the **entire annulus** $|y|\le1.55$ with reach at least $.99$, including its two edges. Both ordered surface-normal center inequalities hold at $.99$. Its area is $4\pi\sinh(1.55\kappa)/\kappa>20.267$ and its integral of negative curvature in absolute value exceeds $2.0267$. The width in this statement is independent of how small the change windows are taken. At the crossing the second fundamental form stays a fixed distance from the circular reference form even as those windows shrink.

The long continuation is on the same physical return as the exactly isometric punctured torus. The estimates on its entire width are self-comparisons. The adjacent old screw arm must still be trimmed around or joined to the added region, with the mixed tests. One cannot count the whole area as part of a finished thick torus.

## Constant curvature in the common chart

Use the very same change of screw profile, but replace the quadratic in the cutoff by $j_c-j$, where $j_c$ is the solution of
$$
 j_c''-\frac{K_0'}{2K_0}j_c'=\frac{1}{10} K_0 j_c,\qquad
       j_c(w_*)=j(w_*),\qquad j_c'(w_*)=j'(w_*).
$$
Equivalently use the constant coefficient equation in arc coordinate $d\xi=\sqrt{K_0}\,dw$. Extend by $2\pi$ translation at the other window. The difference from the previous quadratic is $O(|u|^3)$ through Taylor order two, with derivatives losing one power per order. The cutoff bounds used there leave the same uniform second-jet asymptotics and *exact* central jets. All the conclusions on the two thin strips are unchanged. In the inner window the Gauss curvature is now identically $-.10$. Keep the crossing and small true geodesic segment inside this window. Its Fermi metric is the displayed one by the Jacobi equation. Thus the Cauchy strip along the return can use this metric everywhere.

Write the shape in the orthonormal frame along and transverse to the return as
$$
           S=\begin{pmatrix} c&b\\b&a\end{pmatrix},\qquad
           a=(b^2-\kappa^2)/c .
$$
At the anchor the two positive numbers $(\kappa+b)/c$ and $(\kappa-b)/c$ lie respectively in $(1.2996,3.8221)$ and $(.3364,.5596)$ for every pitch. For reproduction in the [384-bin directed calculation](../scripts/r940_orthogonal_unit_return_and_an_exact_hyperbolic_crossing_with_revised_screw_jets.js) include these two saves in the jet loop immediately after computing At, Bt, Ct and read the resulting intervals.

~~~js
save('plus',div(add(root(neg(H)),Bt),Ct));
save('minus',div(sub(root(neg(H)),Bt),Ct));
~~~

Here $H$ in the two lines is the negative curvature constant in the script. On each interpolation from the anchor pair to $(c,b)=(1,0)$ both ratios lie between their endpoint values since the denominators are positive. The small differences on the geodesic and the six closing controls tend uniformly to zero. Thus with $u=(b+\kappa)/c$, $v=(b-\kappa)/c$ the two angles $\theta=\arctan u$ and $\phi=\arctan(-v)$ satisfy at $y=0$
$$
        .305<\theta<\arctan 3.84,\qquad
        .305<\phi<\arctan .562 .
$$

## A uniform continuation despite arbitrarily sharp initial transitions

Put $H=\cosh(\kappa y)$ and $\alpha=H_y/H$. The two Codazzi equations in the preceding construction yield exactly
$$
 \begin{split}
 (\partial_y-(v/H)\partial_x)u&=-\alpha v(1+u^2),\\
 (\partial_y-(u/H)\partial_x)v&=-\alpha u(1+v^2).
 \end{split}
$$
Along the first family $\theta$ has derivative $\alpha\tan\phi$ and along the second $\phi$ has derivative $\alpha\tan\theta$. Starting in either direction away from zero gives nonnegative derivatives in the outward variable $|y|$. For an upper comparison set $\tau=\log H$ and solve
$$
        \Theta'=\tan\Phi,\quad \Phi'=\tan\Theta,\qquad
        (\Theta(0),\Phi(0))=(\arctan 3.84,\arctan .562).
$$
Then $\theta\le\Theta,\phi\le\Phi$ throughout existence while the comparison angles stay in the first quadrant. This follows by integrating along the two characteristic families and applying Gronwall to the sup of the positive excesses, or by strict upper comparison. The ratio $C=\cos\Theta/\cos\Phi$ is constant. Hence
$$
 \begin{split}
 \sin\Theta&=\sin\Theta(0)\cosh\tau+C\sin\Phi(0)\sinh\tau,\\
 \sin\Phi&=\sin\Phi(0)\cosh\tau+C^{-1}\sin\Theta(0)\sinh\tau .
 \end{split}
$$
At $|y|\le1.55$ use $H<1.12255$, $\cosh\tau=(H+1/H)/2$ and $\sinh\tau=(H-1/H)/2$. The right sides are below $.9907$ and $.8812$ respectively, so $\Theta<1.436$, $\Phi<1.09$. These elementary inequalities follow for example from the Taylor series for cosine hyperbolic with the tail from degree 10 bounded by twice its first term, and the alternating lower sine polynomial through degree 11 at the two angle bounds.

To rule out a derivative blowup write $f,g$ for the right sides of the two transport equations and $\Delta=u-v$. Applying $D_v=\partial_y-(v/H)\partial_x$ to $\Delta u_x$ cancels the quadratic derivatives exactly.
$$
       D_v(\Delta u_x)=(f-g)u_x+\Delta(f_u u_x+f_v v_x).
$$
Indeed $D_v\Delta=f-g-\Delta v_x/H$, and $H$ is independent of $x$. The identical formula with $D_u$, $v_x$ and the gradient of $g$ controls $\Delta v_x$. All coefficients are bounded and $\Delta$ stays strictly positive and bounded. Integrating along characteristics bounds both first derivatives on the finite strip by Gronwall, separately for each fixed initial profile. Spatial differentiation to higher orders gives linear systems in the highest derivatives with bounded lower-order forcing, since the first derivatives are now bounded. The smooth initial data thus allow continuation beyond the two specified endpoints by the local transport construction, uniformly over the compact pitch parameter for each fixed choice. Continuous dependence and periodic immersion follow as in that construction.

The eigenvalues of $S$ are
$$
            \kappa\cot((\theta+\phi)/2),\qquad
                  -\kappa\tan((\theta+\phi)/2)
$$
by their product and trace. Since $.61<\theta+\phi<2.526$, both magnitudes are below $1.005<1/.99$. This bound also holds on a slightly larger common strip by strictness of the comparison inequalities.

## Control of the full physical annulus

The limiting circular data $c=1,b=0$ give the surface of revolution in the original anchor frame
$$
       F_*(x,y)=O+H(y)d(x)+Z(y)e,\qquad
       N_*=Z'd-H'e,\quad Z(0)=0,\quad Z'=\sqrt{1-H'^2},
$$
where $d$ is the rotating unit radial vector in the circle plane. Here $N_*$ denotes the full reference normal. This solves the same problem with $c_*=Z'/H$, $b_*=0$, $a_*=-\kappa^2/c_*$. We claim uniform $C^1$ convergence of the actual immersions to this reference as the pulse windows shrink, in the corresponding anchor frames. Convergence of the data in uniform second derivatives is neither needed nor true.

Write $U,V$ for the reference invariants corresponding to $u,v$. They are independent of $x$. The positive density $c=2\kappa/\Delta$ is bounded above and below and satisfies $c_y=b_x/H+\alpha(a-c)$. Because $cv=b-\kappa$, $cu=b+\kappa$,
$$
 \begin{split}
 \partial_y\{c(u-U)^2\}
  &=H^{-1}\partial_x\{cv(u-U)^2\}+\alpha(a-c)(u-U)^2\\
  &\qquad+2c(u-U)(f(u,v)-f(U,V)).
 \end{split}
$$
Use the corresponding identity for $v-V$. The integrals of the two left-side primitives over the full circle, summed, have absolute derivative bounded by a fixed multiple of their sum, since the ranges are compact. Initially this energy tends to zero uniformly in pitch by the shrinking support and the vanishing six controls. It therefore tends to zero uniformly throughout the strip. The shape entries are smooth functions of the invariants on the common compact range. They converge in $L^2(dx)$ uniformly in $y$. Integrating the ambient frame equations in $y$ now gives the same convergence for the frame and the positions by subtracting the linear ODEs, using bounded frames. Their $x$ derivatives are uniformly bounded by the other frame equations, so convergence is uniform by the one-dimensional Lipschitz estimate. This proves the claim since the frame gives both position derivatives. All arguments also work on a slightly larger fixed strip.

## The two balls and the edge normals

Take $r=.99$. For the reference surface all radial coordinates $H\pm r Z'$ are positive. With two different latitudes, the minimum opposite center distance occurs at equal azimuth. In that meridian plane the unit-speed generating curve has $Z'>.986$ and curvature at most $.115$ on the indicated strip, since $H''=.10 H$ and $H''/Z'<.115$. For arc difference $l$ the squared chord is at least $.986^2l^2$ and the normal difference has norm at most $.115l$. The scalar product of the chord with the sum of the two normals is bounded by $.115 l^2$ in absolute value, by integrating the tangent and subtracting twice its own orthogonal normal inside the integral. Thus the opposite residual is at least
$$
           (.986^2-r^2(.115)^2-2r(.115))l^2>0 .
$$
At identical latitudes distinct azimuths give strict separation directly. The two ordinary bounds for distinct feet are strict by the triangle inequality. At either edge the outgoing conormal has nonnegative radial component and its axial component points outward. Since $H$ is maximal at the ends and $Z$ increases strictly, its dot product with every chord from that edge is nonpositive. Therefore at distinct feet the reference satisfies
$$
                  \nu\cdot D<|D|^2/(2r)
$$
for the position chord $D$ and every unit proximal normal $\nu$ at the first point. Indeed any such vector at an edge is a linear combination of the unit normal and the outgoing conormal with nonnegative conormal coefficient. This strict inequality and the strict opposite tests transfer to pairs a fixed positive material distance apart by the uniform convergence.

Here are the near-pair details, for which convergence of the shape entries cannot be assumed. Short intrinsic geodesics of the common metric between points of the annulus remain in it. In fact the geodesic equation is $y''=HH'(x')^2$ in arc length, so neither a positive interior maximum above the two edges nor a negative interior minimum below them is possible, also by uniqueness in the constant tangent case. Use the larger strip for local charts. Along a segment of length $l$ the ambient unit tangent changes at speed at most $k_1=1.005$. The initial product with any proximal unit normal is nonpositive. Hence
$$
       \nu\cdot D\le k_1 l^2/2,\qquad |D|\ge l-k_1^2l^3/6
$$
by projection on the initial unit tangent. This yields the strict chord bound uniformly for sufficiently small $l>0$. It also gives local injection, while remote injection follows from uniform convergence to the embedding. If a point at distance less than $r$ had two nearest points, the equal squared distances would contradict the chord bound. This proves reach including the edges.

For completeness, nearby opposite centers cannot have distance $\le 2r$. There are uniform local graphs on a fixed small tangent disk on the extended annulus by the common smooth metric and the uniform shape bound, or by uniform $C^1$ convergence there to the reference. On each such graph both open tangent balls at radius $r$ are disjoint from the graph, and their closures meet it only at their own foot, by the same short chord estimate on the extension. If opposite centers of distinct nearby feet had distance $\le 2r$, their midpoint would be in both closed balls and would be $O(l)$ from both feet by the uniform normal bound. It must lie on the positive side of the graph or at the positive ball's foot, and on the negative side or at the negative ball's foot. Indeed the segment to either foot lies in the local cylinder and, except for its endpoints, strictly in the corresponding ball. Its initial direction points to the stated side. These requirements are incompatible for distinct feet. This proves strict separation. Together the near and remote arguments hold simultaneously for all sufficiently small fixed choices of the windows and all pitches.

The immersion still contains the actual open screw chart at the crossing, by local uniqueness. Thus even though these annuli approach rotation surfaces in $C^1$, for each fixed sufficiently small choice of windows the positive-pitch family has infinitely many incongruent shapes by the pitch-packing test. The changed profile still has $j'\ne0$ at the anchor and the vertical derivative is nonzero, so restricting the open chart gives the required two nonzero normal components. The uniform extension and the exact common metric are compatible with genuine bending.
