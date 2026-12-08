# A complete large fold changes volume and contracts the two opposite wings of a thick initial torus

Use the [closed initial torus with exact reach and diameter](R940-the-sharp-reach-and-diameter-of-a-circular-projection-with-a-second-harmonic-height-give-a-thick-nonplanar-torus-with-meridian-slack.md). Its axis is $\Lambda(t)=(2.2\cos t,2.2\sin t,.18\cos 2t)$ and its minor radius is one. The initial diameter is $6.4$ and its boundary reach is $1$. Thus the target rolling radius is $.64$ and the material-displacement threshold is $1.92$.

## Closed fibres and the world map

Let $E=(\cos t,\sin t,0)$ and $H=E\times\Lambda'/|\Lambda'|$. In the normal plane $(E,H)$ use the filled convex body
\[
D_h=(1-h(1-c))\,\mathbb B^2+h\,\mathcal E,\qquad 0\le h\le1,
\]
where $c\in\{.625,.68\}$ and the ellipse $\mathcal E$ has semiaxes $a>b$ with $b/a\in\{.12,.24\}$ and perimeter $2\pi(1-c)$. Parameterize the boundary by its true arclength measured from its positive $E$ support point. All these pre-fold fibres have perimeter $2\pi$. Their support functions and radii of curvature are smooth and strictly positive, including at $h=0$.

The maximum normal excursion is at most $1+h(a-(1-c))\le c+\pi(1-c)/2<1.215$, since the ellipse perimeter is at least $4a$ and at most $2\pi a$. The axis reach is $2.2^2/\sqrt{2.2^2+16(.18)^2}>2.09$. Hence the complete swept solid $K_h$ is embedded. Set $k=h k_1$, with $k_1\in\{.59,.63,.67\}$. In world space put
\[
\Phi_k(x,y,z)=((1/k-z)\sin(kx),y,1/k-(1/k-z)\cos(kx)).
\]
The formula extends smoothly to the identity at $k=0$. The whole swept solid satisfies $k|x|\le .67(2.2+1.215)<\pi$ and $kz\le .67(.18+1.215)<1$. Polar coordinates therefore recover $x,z$ uniquely. The positive determinant is $1-kz$. This proves smooth embedding for the whole unrescaled family at every real $h$.

## Physical image and registered displacement at the same end

Write $L$ for the length of the common axis. The Jacobian in a normal plane is the axis speed times an affine function of the normal coordinates whose constant term is one. Central symmetry of $D_h$ cancels the two linear terms after integration. The planar parallel-body formula gives
\[
\operatorname{vol}(K_h)=L\, |D_h|
=L\pi\{1-h^2[(1-c)^2-ab]\}.
\]
The bracket is strictly positive by the strict isoperimetric inequality for a noncircular ellipse. The orthogonal map $(x,y,z)\mapsto(-y,x,-z)$ preserves $K_h$, because it carries each normal section to the one a quarter-period later and reverses only its vertical normal coordinate. Consequently $\int_{K_h}z\,dV=0$. Integration of the world determinant shows that $\operatorname{vol}(\Phi_k K_h)=\operatorname{vol}(K_h)$. Thus at every $h>0$ the image differs from the initial image even after an arbitrary Euclidean isometry. The Hausdorff quotient distance is positive by compactness of the orthogonal group and boundedness of any sequence of translations realizing a bounded Hausdorff distance.

At $t=0,\pi$, the two positive $E$ support points initially have separation $6.4$. At $h=1$, their world chord length is
\[
2(1/k_1-.18)\sin\big(k_1(2.2+c+a)\big).
\]
Here $a\ge 1-c$ and the argument is at most $.67(2.2+1.215)<\pi$. For $k_1\ge.63$ the sine is at most $\sin(2.016)<.903$. The last inequality follows from $\pi<22/7$ and the alternating fourth-degree cosine upper bound at $2.016-11/7$. For either end curvature the all-$O(3)$ material quotient is therefore at least
\[
3.2-(1/.63-.18)\,.903>1.928>1.92 .
\]
This is a physical contraction of the same two support points on the actual embedded surface. No extra marked feature is added to distinguish the images. The proof concerns the unrescaled family. A second numerical variant normalizes the post-fold fibre perimeter about the folded axis, changing the actual physical surfaces and requiring its own tests.

The common-metric equation and the all-time rolling-ball radius remain independent requirements. 

There is an explicit Gram error at the wings for this registration. The material derivative in the axis coordinate is initially $3.2e_y$ at $t=0$ and becomes $(2.2+c+a)e_y$ at the end. The bend leaves that vector unchanged since both the material $x$ and $z$ derivatives vanish there. Jensen's inequality for the ellipse speed gives $a\ge (1-c)\sqrt{2/(1+(b/a)^2)}>1.375(1-c)$. Thus the squared-length ratio is above $(3.32/3.2)^2$. Even a freely selected common SPD tensor needs relative error at least $(\lambda-1)/(\lambda+1)>.0367$ along this one material direction. This bound fixes the stated fibre and axis labels. A changed embedding or a material change with nontrivial derivative can alter it.


## Complete finite experiment

Native run [47960656232](https://github.com/Rogerhu12/math-research-public/actions/runs/47960656232), job 147121882755, tested 24 complete changed shapes. Sixteen reached the two-mark threshold on the coarse endpoint check. Four selected trials were independently differentiated at 120 by 144 material points and eight positive phases. All four missed the working focal and at least one ball condition. These four used a post-fold physical normalization and arclength registration on each fibre.

| End curvature, circle radius, ellipse aspect | Two-mark lower bound | Max absolute principal curvature | Worst of the three ball margins | Wing path on the end graph |
|---|---:|---:|---:|---:|
| .59, .68, .24 | 1.812542 | 1.816057 | −.097918 | 6.084674 |
| .59, .68, .12 | 1.820940 | 1.868698 | −.109630 | 6.132979 |
| .59, .625, .24 | 1.822730 | 1.916046 | −.121662 | 6.144989 |
| .63, .68, .12 | 2.016118 | 1.902921 | −.174727 | 5.984177 |

The last endpoint has actual sampled diameter 6.759118, material Gram eigenvalues $[.23192637,2.96815743]$ relative to the original circle-tube metric, area 89.284664 and signed volume 41.084432. The initial values were 87.431041 and 43.715521. The last maximum positive curvature occurred at axis index 96 of 120 and fibre index 55 of 144. Its wing chord was 2.367764. The shortest-path routines on the two mesh layouts use Simpson estimates of edge lengths from endpoint positions and tangents. The endpoint path prices below the initial 6.4 chord identify concrete candidates for a stronger intrinsic-distance obstruction. A directed path-length bound would be needed to certify this obstruction. A second shape solve must address the intervening surface, as well as the wings and their normals.

The driver is [the complete folded torus experiment](../scripts/r940_bend_the_complete_short_nonplanar_torus_with_flattened_convex_sections_and_price_the_actual_large_wing_motion.py), commit dad24fc6b2ed1082e410d64c2620395c4dd42690. Artifact 16123840444 contains 3,326,884 bytes with SHA256 d53aeaac90eada1aa0bc9654bd6b737413c847a369f6e7266850d621ef02a98a. It retains the original coordinates, the selected endpoints, endpoint normals, path indices, phase-wise checks and all coarse candidates.
