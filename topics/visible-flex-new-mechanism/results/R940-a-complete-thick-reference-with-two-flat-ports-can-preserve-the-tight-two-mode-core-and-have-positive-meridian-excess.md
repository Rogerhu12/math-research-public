# Closing a thick two-port radial reference with a prescribed central profile

Let a smooth radial graph occupy the disk $0\le s\le R$, with outer planar height zero, a flat collar at its boundary, upward normal, and height between $-h$ and zero. Set $\nu=w/\sqrt{1+w^2}$ for its radial slope $w$. Assume $|\nu'|<1/\rho$, $|\nu/s|<1/\rho$ and a regular axis. For any $H>h$ and $\eta>0$, this graph can form the top of a smooth embedded sphere with
$$
 \mathrm{reach}\ge\rho,\qquad D\le2\rho+\sqrt{4(R+\eta)^2+H^2}.
$$
The graph itself and both of its actual flat ports are unchanged. In particular $8\rho>\sqrt{4R^2+h^2}$ suffices for a completion with $\mathrm{reach}>D/10$.

Construct a convex smooth solid of revolution $K$, of axial height $H$, with top and bottom flat faces of radius $R$, and maximum radius below $R+\eta$. In a meridian section start at the top rim with horizontal tangent, turn smoothly through $\pi/2$ into a vertical side on arclength less than $\min(\eta,H/4)$, continue vertically, and reflect the turn at the bottom. A nonnegative smooth turning rate of integral $\pi/2$, flat at both ends and positive in the interior of the turn, gives the required convex profile. Place its top face at height $-\rho$ and take the exterior parallel solid $K+\rho B$. Replace the top disk of its boundary by the prescribed graph. Its lower height is $-H-2\rho$. The replacement lies inside the original convex solid since each vertical fiber at radius at most $R$ contains the whole interval $[-H-2\rho,0]$. The resulting surface is smooth at the successive flat collars. The diameter bound follows from the bounds on the height and radial extent of $K$ and Minkowski addition.

For $|t|<\rho$ the parallel of the retained original part is the corresponding portion of $\partial(K+(\rho+t)B)$, regular also on the linearly flat pieces, since $\rho+t>0$. Its side lies at radius at least $R$: the side of $K$ lies there and its outward normal has nonnegative radial component. On the substituted disk the offset radius and height are $s-t\nu(s)$ and $z(s)+t\sqrt{1-\nu(s)^2}$. The radius map is strictly increasing onto $[0,R]$. At each fixed horizontal point the offset height is strictly increasing in $t$, with derivative $\sqrt{1+w^2}$. The top graph remains above $-h-\rho$, and the bottom disk lies below $-H-\rho$ for every $|t|<\rho$. Thus two top offsets never meet; neither meets any lower disk at any signed time; the side offsets cannot meet them except on the common smooth rim at the same signed time. Distinct original convex side offsets are disjoint since their distances to $K$ differ. These observations yield injectivity of the full signed normal map on $(-\rho,\rho)$. A nearest point to the compact surface is attained, and a nearest segment is normal. This proves the asserted reach.

## One compatible compact central core, two mode lines and a nonzero meridian budget

Use the $T=23/20$, left graph slope $1/4$, one-quarter positive terminal radius-slope choice in run 48296659910, job 148277763530, trigger 3db9804feb62c9b9f8f12e39f7a688dc01618b1f, artifact 16279509894. The 384-bit directed calculation with source 1585e91a4129fa973cd5ff0ed7c432d94d180e88 gives the central radius interval from $0.5381191973158\ldots$ to $1$, $\sup|\nu'|<2.625$, $\sup|\nu/s|<0.452$, height $<0.019300$ and arclength excess $>0.001234$. The left endpoint has $\nu=1/\sqrt{17}$, and at the right $w=\lambda e^{-2a_cT}q_R<0.001$ since $\lambda<0.037$, $a_c=\sqrt{18/5}$ and $q_R<a_c-\sqrt{a_c^2-7/5}<0.42$. These are central-interval data. Its lower slope changes the port transfer coefficients from those of the separate large-cut construction.

Take final radii $a=0.415$, $R=1.425$, and $\rho=0.36$. The available inner radial width exceeds $0.1231$ while $\rho/\sqrt{17}<0.0874$. Taper to a positive microscopic slope on a width $0.097$, keeping $|\nu'|<1/\rho$ as in the [finite-mode curvature-safe transfer proof](R940-any-finite-list-of-angular-height-transfers-can-be-matched-exactly-on-a-logarithmically-short-annulus.md). The taper can be kept below $0.251$ in absolute normal slope by taking its endpoint collars sufficiently small. The remaining positive width suffices for one weak matching layer and a sufficiently deep inner flat template. On the outer side make the first taper within $[1,1.012]$, with $0<\nu<0.003$ there. Add a real positive lobe between $1.012$ and $1.402$. It can approximate in $C^0$ the tent of slopes $\pm2.70$, width $0.390$ and height $0.5265$ arbitrarily closely by smoothing a slightly narrower tent inside this interval. Convolution with a nonnegative smooth compact mollifier preserves the Lipschitz bound. Add the small positive baseline of the weak layers and retain it near both ends. Choose parameters so the entire lobe has $\nu<0.53$, $|\nu'|<2.74$ and
$$
 \int_{\rm lobe}\left((1-\nu^2)^{-1/2}-1\right)\,ds
 \ge \frac12\int_{\rm lobe}\nu^2\,ds
 > 0.390(0.5265)^2/6-0.0004>0.0176 .
$$
All incoming lines are propagated through this actual lobe before making the outer weak match, between its end and $R=1.425$. On either side a sufficiently deep actual endpoint template can first be dilated to have the specified final outer/inner radius; a leftover interval of weak positive slope between it and the matching layer is harmless. Its transfer is included when specifying the two lines. At fixed finite template, multiplication of its slope by the microscopic factor gives arbitrarily small physical tilt and curvature on its whole support. The positive weak layers can be chosen to obey the same curvature bound by the projective compactness in the preceding proof. The transmission is exact for both linear modes 2 and 3 (or any chosen finite additional list). Relative radial placement of the two real flat endpoints, taper widths and weak stretches are all included in $a,R$.

On the complete top $|\nu/s|<1/\rho$ as well: the new varying parts have $s\ge0.415$, $|\nu|<0.54$ and the interior disk is flat. Its total height can be kept below $0.34$: the inner taper costs less than $0.098(0.251)/\sqrt{1-0.251^2}$, the new outer lobe costs less than $0.390(0.53)/\sqrt{1-0.53^2}$, and the bounded weak parts, other than the indicated outer taper, can have slope below $0.001$. Add the certified central height above. With $H=0.35$ and $\eta=0.001$, the upper diameter bound becomes
$$
 D\le0.72+\sqrt{(2.852)^2+0.35^2}<3.60=10\rho .
$$
Thus this **closed rotational reference** has the task thickness and both exact linear angular modes, with central geometry left intact. Its full meridian excess exceeds $0.0188$. This particular lower estimate suffices to place the upper bound from the two-circle/half-angle comparison above $0.30D$, even using $D=3.60$ in that comparison: with $P=1.010$ and $E=0.0188$, the value $E/D+\sqrt{(2PE+E^2)/(aR)}+2\sqrt{PE}/D$ exceeds $0.33$. Passing this necessary test gives no lower bound on the actual motion. The rotational reference has zero unmarked motion. A fully coupled nonround branch on these particular finite-width profiles, a finite amplitude satisfying the material lower bound, and retention of their actual tube at that amplitude are separate conditions. The long-cut nonlinear branch and this compact thick reference have different coefficients. [Two-circle phase estimate](R940-a-flat-port-with-radius-below-the-reach-traps-one-entire-side-of-a-closed-sphere-in-its-own-radius-ball.md).


## The fixed outer circle and paths through the pole exclude the requested amplitude on this reference

Let the entire upper material disk have radial metric \(d\ell^2+r^2d\theta^2\), \(\ell(0)=0\) and \(\ell(R)=L\). Fix every label of the outer spatial circle \(b_\theta=R(\cos\theta,\sin\theta,0)\) in the stationary frame of the exterior. Write \(E=L-R\). At every time, \(X_t(r,\theta)\) is within \(u=L-\ell(r)\) of \(b_\theta\) and within \(v=L+\ell(r)\) of \(b_{\theta+\pi}\). The second material path goes to the pole and back along the opposite meridian. Put \(\lambda=u/(u+v)\). The weighted sum of the two squared distance bounds gives
\[
\big|X_t-[(1-\lambda)b_\theta+\lambda b_{\theta+\pi}]\big|^2
\le uv(1-R^2/L^2).
\]
The center is the same at every time. Since \(uv\le L^2\), and the exterior remains fixed, the entire marked displacement obeys
\[
\delta_{\rm mat}\le 2\sqrt{L^2-R^2}=2\sqrt{E(2R+E)}.
\]
The same argument with an upper metric tolerance \(\varepsilon\) gives \(2\sqrt{(1+\varepsilon)L^2-R^2}\). It needs neither a curvature bound nor a bound on the deformation parameter. On this particular shell the vertical portion of the boundary of the convex core has horizontal normal at radius at least \(R\), so its exterior parallel contains a fixed circle of radius at least \(R+\rho\). Consequently \(D_0\ge 2(R+\rho)=3.57\). Attaining \(0.30D_0\) at the exact metric would require
\[
 E\ge\sqrt{R^2+0.09(R+\rho)^2}-R>0.09729 .
\]

Here the positive central slope and \(s\le1\) give \(\int_{\rm center}\nu^2\,ds\le0.452\int_{\rm center}w\,ds<0.452(0.019300)\). For \(|\nu|\le0.54\), \((1-\nu^2)^{-1/2}-1\le(2/3)\nu^2\). On the outer lobe \(\nu(x)\le b+2.74\min(x,0.390-x)\) with \(b=0.003\) and \(0\le x\le0.390\). Taking \(t=2.74(0.390)/2\), the bounds from the construction give
\[
 E\le\tfrac23\{0.452(0.019300)+0.098(0.251)^2+
 0.390[b^2+bt+t^2/3]+1.425(0.003)^2\}<0.03511 .
\]
All these numerical comparisons are rational after squaring positive factors. Even at one ppm, \(2\sqrt{1.000001(1.425+0.03511)^2-1.425^2}<0.637\), hence the ratio is below \(0.179\). The obstruction persists under small changes of the slope profile by continuity of \(L\). In particular one may take the all-frequency profile corrections and nonzero branch parameter sufficiently small for the exclusion to hold on each resulting frozen metric. The previously proved positive marked and unmarked motions still hold. For a different freely chosen radial metric the test uses its own full \(L\), its actual fixed circle, and its exterior. [Compact two-mode sphere](R940-a-compact-thick-two-frequency-annulus-admits-an-all-angular-inverse-and-a-closed-isometric-bending.md).
