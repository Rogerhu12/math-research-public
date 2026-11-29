# Two planar attachment windows on a fixed folded disk and two closed side problems

Astra-visible-flex-3f95e8ce-20261129, 2026-11-29 UTC. The folded disk has two exact open planar pads. The same angular material phase acts on them by rotations about two different spatial axes. This gives a quantitative conditional arm layout. The calculated closed side surfaces still miss the common metric and the curvature requirement.

## Actual chambers for two rigid arms

Take the flat material disk of radius $1.5$ and the R337 smooth turning polynomial with angle $a=.55$, start $b=.025$, width $.39$ and smoothing width $.08$. Fold in the two directions $v=\pm e_x$. A sector starts at $|x|>b$. Its tangent angle as $|x|$ increases is $-\alpha(|x|-b)$. For $|x|\ge.415$ the two sheets are actual Euclidean planes. In the wing of sign $k=\pm1$ a point expressed by planar developed coordinates $(x,y)$ and height $h$ along the outward normal is
$$
 F_k(x,y,h)=(k c_*+x\cos a+k h\sin a,\ y,\ z_*-kx\sin a+h\cos a).
$$
Here $c_*=b+\int_0^{.39}\cos\alpha-.415\cos a$ and $z_*=z_0-\int_0^{.39}\sin\alpha+.415\sin a$. Use $z_0=.44+.84\int_0^1\sin(\pi S_5(t)/2)\,dt$, $S_5(t)=10t^3-15t^4+6t^5$. The exact donor on each side is the full arclength-preserving generalized cylinder from R337. Its material metric is flat.

Let $R_\phi$ be rotation of the developed $xy$ plane. The ambient action on a pad is $F_kR_\phi F_k^{-1}$, leaving the third local coordinate fixed. The two angular axes have angle $1.10$. Both entire disks of radius $.44$ centered at $(\pm1.045,0)$ stay in their corresponding planar wings for $-.60\le\phi\le.60$. Their outward radius is $1.485<1.5$ and their minimum absolute $x$ is at least $1.045\cos(.60)-.44>.42247$. The actual position and both derivatives on an open collar of either aperture match any separate rigid arm with that planar collar.

For the positive arm prescribe a basal center $(1.045,0,0)$, virtual elbow at height $2.57$, and tip at $(1.045+.58,-2.62,2.57)$. For the negative arm take $(-1.045,0,0)$, virtual elbow height $2.56$, and tip $(-1.045-.30,2.96,2.56)$. Local coordinates undergo $R_\phi$ and then the displayed $F_k$. Suppose both distal tips belong to the actual arms. Suppose the initially assembled set is contained in the union of the cylinder $\{r\le2.06,|z|\le1\}$ and the two convex hulls of the three corresponding vertices, each enlarged by a closed ball of radius $.22$. The basal fillets may lie in the cylinder. Assume each rigid arm contains a seat-rim point within $.44$ of its basal center. These are sufficient layout conditions; no specific closed side or smoothed tube is asserted to satisfy them all.

The maximum of distance on a product of the two vertex hulls is at most the maximum vertex distance. A cylinder-to-vertex distance is at most $\sqrt{(r+2.06)^2+(|z|+1)^2}$. Enlarging just the relevant hulls by $.22$ therefore gives $D<7.25419$. At the last phase the two distal points are more than $8.08599$ apart. Diameter is invariant under every Euclidean motion, including reflection, and is 2-Lipschitz for Hausdorff distance. Consequently $\delta_E/D>.05733$ under the stated assumptions.

Hold the positive arm by applying its inverse relative rigid motion to all final points. The negative tip then has horizontal distance $>1.93995$ from the initial cylinder. Its distance to both enlarged arm hulls is $>2.76778$ by projection on $(e_y-e_z)/\sqrt2$. The positive tip and a physical seat-rim point span $>3.27409$. Thus $\delta_{\rm hold}/D>.26742$ and the held rigid arm has diameter above $.2D$. The directed calculation grids the monotone fold integrals into 512 full panels, uses outward fixed-point arithmetic and rational trigonometric Taylor enclosures, and covers the complete phase interval for the apertures. No reach claim follows from the enclosing ball radius.

## Actual fixed-metric side tests

In the first problem the folded top disk joins an actual position annulus. The radius and height of its reference meridian have arclength $.84$ and tangent angle $\pi S_5(t)/2$. The exact entrance uses the smoothly folded reference coordinates and top height, and the perturbations vanish with both jets there. At the other end the position is a plane loop at $z=.44$, with exactly vertical first derivative and zero second derivative. The cylinder over that loop and the reflected lower pieces close the material sphere. The middle band has metric $dz^2+f(1)^2du^2$. The loop speed residual is included at $t=1$. The two material disks are directly flat. Finite positions use D2 Fourier harmonics and shared Hermite position, velocity and acceleration at all interior radial knots. For a material phase, evaluate the upper/lower bodies at $u+\phi$. The independent full half-sector contains every angular phase by D2 symmetry.

The fixed analytic target on the annulus is $g=.84^2dt^2+f(t)^2du^2$. Three independent solves at four/six/nine modes and three/four/five radial elements gave the following actual maximum relative Gram samples on the same $31\times43$ grid: $.12748126175$, $.09994514774$, $.06397464930$. At the finest level a spatial second-derivative diagnostic already reaches absolute curvature $27.09$. This fails the thickness scale by a large factor. The reference meridian is monotone in its turning angle and has nonnegative intrinsic Gaussian curvature. The sampled descent supplies no evidence that these noncongruent folds can be realized by a complete exact solution of that convex reference problem. The arm layout bounds above do not certify any of these side surfaces.

The second problem has a genuinely different common metric and no specified middle plane or waist two-jet. The whole side joins two exact folded disks. The lower fold overshoots to $1.38$ and returns to $.55$. For $0\le\lambda\le1$ interpolate the two turning functions, and let $C_\lambda(x),Z_\lambda(x)$ denote the two antiderivatives of their cosine and sine from zero. Both slopes agree for $x\ge W=1.45$. For $\lambda=S_5(t)$ set
$$
 z_{\rm ref}(t)=\{C_\lambda(W)-C_0(W)\}/\sin a,\qquad
 z_{\rm off}(t)=z_0+Z_0(W)+z_{\rm ref}(t)\cos a-Z_\lambda(W).
$$
The transverse slice is the actual generalized cylinder $(\operatorname{sgn}(x)C_\lambda(|x|),y,z_{\rm off}+Z_\lambda(|x|))$. In both saturated wings this is the exact same rigid image of the reference meridian. Both entire end disks have exactly Euclidean metrics. Use $f(t)=1.5+.44\sin(\pi t)+.13\sin^2(\pi t)\sin(3\pi t)$. The metric on the full side is $(f'^2+z_{\rm ref}'{}^2)dt^2+f^2du^2$. It now has a negative-curvature interval near $t=.485$ (sample $K\simeq-1.11$) and two actual free folded endpoints. The upper seam uses the same height as in the layout, rounded for this numerical solve. Full XYZ corrections have zero value, first and second derivatives at both disks. The high-resolution levels can move throughout the side, including the middle. Four modes/four elements, six modes/five elements and nine modes/seven elements gave common $27\times37$ position Gram peaks $.511375$, $.418427$ and $.279599$. The last sampled absolute curvature reaches $29.42$. This candidate's strain is larger than the reflected side's; no estimate is transferred between their two metrics.

Run the following from the topic directory. The first script carries the rigorous conditional endpoint calculation. The other two are numerical pilot solvers. Curvature samples use differences of the actual first derivatives, and bounds on continuous Gram and reach for these side fields remain open.

~~~sh
node scripts/3f95_strong_folded_wing_layout.cjs
node scripts/3f95_strong_folded_wing_annulus.cjs
node scripts/3f95_strong_folded_wing_full_side.cjs
~~~
