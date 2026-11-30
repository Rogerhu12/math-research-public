# R1194. A calibrated cap-to-cap distance obstruction and two full intrinsic rectangles restored by one physical shoulder profile

We keep the R1176 initial closed metric and the two finite R1184 graph caps with $\lambda=1+.01t^2$, upper translation $-1.92t^2e_z$, and the original open lower grip. First the terminal R1190 images, including every provisional horizontal expansion, have a true shortcut between two fixed cap marks. It persists on the area- and curvature-balanced terminal images in R1192 for the sufficiently large finite frequency used there. The estimate excludes a relative metric tolerance of $10^{-6}$ for **those** images and marks, without differentiating the metric error.

We then replace the entire axial potential by an explicit inverse construction. The new single embedded closed field has all three original metric coefficients on both entire finite caps **and** two complete open two-dimensional axial strips extending from pole to pole. For every pair of marks on either complete developed rectangle its full-shell intrinsic distance, allowing shortcuts through any chart or either cap, is exactly its initial intrinsic distance. In particular this includes pairs on different caps with different transverse material labels. Every route between the two pole rectangles, including the marks of the preceding obstruction, has length at least the original length of its shortest meridian. We do not infer all other distances from these properties. Upper and lower height, grip and the macroscopic held displacement persist. The area and the signed normal tube from R1190/R1192 have not been transferred to the changed image.

## 1. The old prescribed images have a metric gap between real cap marks

Use $A=1.04,B=.08$, the identical one-variable shoulder potential $L$, $G=L((|X|-A)_+)$, $J=L((|Y|-B)_+)$, and the initial axial potential $H_0=M((|z|-2.90)_+)+p(z)$ of R1176. As in R1192, $0\le L''\le1$, $L'^2\le2L$, $2L-.0001\le L'^2$, $L(u)\le u^2/2$, $L(u)\ge(u-.01)_+^2/2$. The inverse on $b>0$ is single valued with $L^{-1}(b)\in[\sqrt{2b},.01+\sqrt{2b}]$; put $L^{-1}(0)=0$. Write $b_0(z)=.98-H_0(z)$. The two marked points are $(0,B,\pm4.385)$ on the original pole rectangles. At terminal phase their true finite-cap locations have $x=0,y=B$ and vertical separation $6.85$.

The ambient map $(X,Y,z)\mapsto(\sqrt{2(G+J)},z)$ is nonexpanding since $G'^2+J'^2\le2(G+J)$. At horizontal potential zero continuity and integration along line segments give the same Lipschitz bound. Every material path between the marks must traverse the entire graph of $\sqrt{2b_0(z)}$ versus height. By the triangle inequality on successive first passages of $z=-4.385,-3.91,-2.90,0,2.90,3.91,4.385$, and projecting onto height alone on the central two subarcs, its original length is at least
$$
 2[2.90+\sqrt{1.01^2+(1.40-\sqrt{.95})^2}+
                \sqrt{.475^2+.95}]>10.15.                           \tag{1}
$$
Here $M(1.01)=.505$ and the old waist vanishes at $\pm2.90$.

On a terminal R1190 body use the positive $Y$ meridian in the plane $x=0$. Its centered upper half goes from $Z=0$ to $3.425$. Until the flat end, $J=\lambda(.98-H)$ and the physical derivative on this curve obeys
$$
       |dy/dZ|^2=H'^2[\lambda^2/J'^2+\lambda^2-1].
$$
For $0\le Z\le1.9501=c'$ the narrow waist height is at most $.4(.12015)$ and all blends have height no larger. Hence $J'^2\ge2\lambda(.98-.4\cdot.12015)-.0001$, and the square root of the bracket is below $.752$. On $0\le Z\le.30$, $|H'|\le\max(.082,.30/.61)<.492$, and $|H'|\le1$ throughout. On $1.9501\le Z\le 2.9399=c'+1.01\rho$ we have $.98-H\ge.4851$ and the square root of the bracket is below $1.033$. The remaining cap is the actual finite isometric graph. Its meridian from the pole flat edge to the last section has length at most $u+u^3/6$, $u=.01+\sqrt{2\lambda(.4851)}<1.001$, by integrating $\sqrt{1+L'^2}$ on the original graph. The whole physical comparison path therefore has half-length at most
$$
 .30\sqrt{1+(.752\cdot.492)^2}+1.6501\sqrt{1+.752^2}
       +.9898\sqrt{1+1.033^2}+1.17<5.01 .                            \tag{2}
$$
This is uniform in the R1190 area control. The R1192 perturbation changes the position and first axial derivative uniformly by $O(1/m)$ on its compact support only. Its new area parameter is still in the same rectangle. Its uniform large integer can therefore also be taken so that (2)'s half-length stays below $5.02$ for all amplitudes. This supplies a true physical route shorter than $10.04$. Pulling the route back by any diffeomorphic marking fixing the two prescribed cap maps, a relative metric error $\epsilon$ must satisfy $10.04>\sqrt{1-\epsilon}\,10.15$. In particular $\epsilon>.02$. The pointwise area and terminal signed curvature totals of the previous constructions do not control this distance.

## 2. A nonexpanding projection to an actual physical meridian and its full strip

We need an exact calibration to ensure that restoring a long curve pays the distance against every physically available shortcut. At any fixed $\lambda\in[1,1.01]$ use the R1184 primitives $x_\lambda,y_\lambda$ and spatial potentials $U(x_\lambda(X))=\lambda G(X)$, $V(y_\lambda(Y))=\lambda^{-1}J(Y)$. For the two one-sided excess coordinates outside the flat halfwidths these start at zero. Write
$$
 f(b)=L'(L^{-1}(b))^2,\qquad
 f_U(b)=\frac{\lambda^2 f(b/\lambda)}
                  {1-(\lambda^2-1)f(b/\lambda)},\qquad
 f_V(b)=\frac{\lambda^{-2} f(\lambda b)}
                  {1+(1-\lambda^{-2})f(\lambda b)}.
$$
These are the squared spatial slopes at potential $b$ on the corresponding axes. Only the increasing real branch before a zero primitive radicand is used. Since $f'=2L''(L^{-1}(b))$ is nondecreasing, $f$ is increasing and convex and $f(0)=0$. Also $bf'(b)/f(b)=2LL''/L'^2\le2$. Here is a proof of the latter inequality on the whole easing interval. The step $Q(t)$ for $0<t<1$ is the integral of $30t^2(1-t)^2$, a log-concave function, from zero. Integration from the left preserves log-concavity of a positive differentiable log-concave function $F$ on an interval with zero continuation to its left: $\int_0^s F(s-h)/F(s)\,dh$ is increasing since each ratio is increasing in $s$ by monotonicity of the log derivative. Hence the log derivative of the integral is decreasing. Extending $Q$ constantly past one preserves this property because its left log derivative tends to zero. Applying the integration observation to $L''$ and then $L'$ gives $LL''\le L'^2$. Thus $f(\lambda b)\le\lambda^4f(b/\lambda)$. In particular $f_V(b)\le f_U(b)$. The function $f_U$ is itself convex, as the composition of positive scaling and $f$ with an increasing convex fractional function. Consequently
$$
   U'^2+V'^2=f_U(U)+f_V(V)\le f_U(U+V).                              \tag{3}
$$

Define $R(b)=x_\lambda(A+L^{-1}(b/\lambda))-A$, so $R'(b)=1/\sqrt{f_U(b)}$ for $b>0$. Write $c_B(y)=\min(B,\max(-B,y))$. The actual ambient projection
$$
       (x,y,Z)\longmapsto (R(U(x)+V(y)),\,c_B(y),\,Z)                 \tag{4}
$$
is nonexpanding on any convex sublevel covered by (3). In $|y|>B$ the middle component is constant and (3) bounds the first gradient norm by one. In $|y|<B$ we have $V=0$, so the first component equals $(|x|-A)_+$ and is orthogonal to the middle coordinate. Across the two lines and the common flat rectangle continuity gives the same global bound, by integration on straight segments, or by splitting them along these convex sets. On any physical surface $U+V=b(Z)$ the first projected coordinate is a function of $Z$ alone. If $s$ is arclength of the graph $(R(b(Z)),Z)$ on the complete regular meridian, every material path has length at least that of its projection to the flat rectangle with coordinates $(s,c_B(y))$. Formally the last comparison uses the product of a plane curve with an interval: its induced length element is $ds^2+dc_B^2$, and therefore length bounds the Euclidean distance of the two endpoint coordinates. Extend by continuity to flat pole endpoints. Both physical panels with $|y|\le B$ and $x=\pm(A+R(b(Z)))$ realize this rectangle isometrically; its straight segments give global minimizing paths between any two points on one panel. At the original $\lambda=1$ the same proof applies also with the horizontal axes interchanged. In particular the actual initial distance of the two marks in (1) is the complete meridian length $2S$ defined below, because their original positive-$Y$ panel attains it.

## 3. A finite full-length meridian shooting problem with fixed cap jets

On the positive initial $X$ meridian write $r_0(z)=L^{-1}(b_0(z))$ for excess radius above $A$. Parameterize its upper half $0\le z\le4.385$ by arclength $0\le s\le S$, increasing with height. The endpoint is the edge of the pole rectangle. Its tangent is $(-\sin\beta_0,\cos\beta_0)$ in $(r,z)$. Up to the graph tip $\tan\beta_0=-dr_0/dz$; on the tip graph itself the angle and arclength are regular using $r$ as coordinate. On the central $0\le z\le2.90$ we have $|\tan\beta_0|<.103$. On the outer shoulder $\tan\beta_0=M'/L'$ is nonnegative, with $L'>.974$ there up to rounding down to $.973$. In particular $S<5.3$: the core length is at most $2.90\sqrt{1+.103^2}$, the shoulder is at most $1.01+1.01^3/(6\cdot.973^2)$ since $\tan\beta_0\le(z-2.90)/.973$, and the end graph contributes at most $.985+.985^3/6$. These estimates include all original edges and lobes.

We shoot a physical tangent angle $\beta(s)$ while using exactly the same $s$. For clarity define two fixed scalar cutoffs on original height. Let $j(z)$ equal the quintic step $Q((z-3.73)/.15)$ on the upper half. Let $h$ be the convolution with an even nonnegative smooth kernel, of mass one and support of radius $.005$, of the piecewise linear function which on $z\ge0$ rises from zero to one on $[0,1.50]$, is one on $[1.50,2.70]$, falls to zero on $[2.70,3.85]$, then is zero. Extend the latter oddly before convolution. Thus $0\le h\le1$, it is linear at zero, decreases only at $z>2.695$, and vanishes for $z\ge3.855$. On the support of $j$ where $h$ can still be nonzero, $\tan\beta_0\ge(.83-.01)/1.40>.58$ because $z>3.73$. Define
$$
 \widetilde\beta=\beta_0 \text{ where }j=0,\qquad
 \widetilde\beta=\arccos[(1+(\lambda-1)j)\cos\beta_0]
                         \text{ where }j>0,\qquad
 \beta=\widetilde\beta+b h,\quad 0\le b\le1.20.                      \tag{5}
$$
The formulas agree to the needed spatial order at the support boundary. The arccosine argument stays away from one there and extends smoothly to the cap tip. On the entire active support of $h$ we have $-.103<\beta<1.32$. Before $2.90$ this follows from $|\beta_0|<.103$. Beyond $2.90$ use $\beta_0\le(z-2.90)/.973$ and $h\le(3.855-z)/1.15$ there; the upper bound is less than $1.02$. In the rest of the cap $\beta<\pi/2$ except for the horizontal endpoint at $s=S$. Thus centered spatial height will be strictly increasing up to that endpoint.

Put $\tau=t^2$. Since $\cos\widetilde\beta\,ds=[1+(\lambda-1)j]dz$, the required terminal height integral is equivalent to
$$
 D(b,\tau)=\int_0^S[\cos\widetilde\beta-\cos(\widetilde\beta+b h)]\,ds
       =.96\tau+(\lambda-1)\int_0^{4.385}j(z)\,dz.                    \tag{6}
$$
The right side lies between $.96\tau$ and $.967\tau$. On $0\le b\le1.20$ the function $D$ is strictly convex in $b$ since $\cos(\widetilde\beta+bh)>0$ on the support of $h$. We show that its right derivative at zero is strictly positive uniformly, including at $\tau=0$.

For $\widetilde\beta=\beta_0$ that derivative is $\int h\sin\beta_0\,ds=-\int h r_0'(z)dz=\int h' r_0\,dz$. The positive and negative parts of $h'$ each have mass one on the upper half. On the positive portion $r_0\ge\sqrt{1.7197}>1.311$ and on $[.90,1.495]$ it is at least $\sqrt{1.96-2(.060075)}>1.356$. Indeed that part of the central lobe is beyond the last inflection cell entrance: at $z=.90$ its height above zero is half the peak $.12015$ by symmetry of the eased cell, and it decreases to zero at $1.80$. There $h'=1/1.50$. The positive weighted average of $r_0$ is therefore at least $1.311+(.595/1.50)(1.356-1.311)>1.3288$. On the decreasing portion,
$$
 r_0(z)\le .01+\sqrt{1.96-(z-2.91)_+^2}
           \le1.41-(z-2.91)_+^2/2.8 .
$$
This uses $M(v)\ge(v-.01)_+^2/2$ up to the end of this support. Convolution makes the negative average the mean of averages on intervals of length $1.15$ shifted at most $.005$ from $[2.70,3.85]$. Its upper bound is consequently $1.41-.935^3/(3\cdot2.8\cdot1.15)<1.3254$. The finite-cap adjustment to this derivative is smaller than $.0004$: it only occurs for $3.73<z<3.855$, where $h\le.125/1.15$, and
$$
 \frac{|\sin\widetilde\beta-\sin\beta_0|}{\cos\beta_0}
   =\frac{[(1+(\lambda-1)j)^2-1]\cos\beta_0}
          {\sin\widetilde\beta+\sin\beta_0}<.025
$$
by the above lower bound on $\tan\beta_0$. Thus $D_b(0,\tau)>.002$.

At $b=1.20$, the contribution of $\int(1-\cos(bh))\,dz$ for the uneased trapezoid is
$$
 2.65[1-\sin(1.20)/1.20]+1.20[1-\cos(1.20)]>1.35 .
$$
Convolution changes $h$ pointwise by at most $.005/1.15$ and this integral by less than $.021$. In expanding $D$, the coefficient of $1-\cos(bh)$ in the $dz$ integral is $1+(\lambda-1)j\ge1$. The remaining term is $\int\sin\widetilde\beta\sin(bh)ds$, nonnegative except possibly in $0\le z\le2.80$, where it is at least $-.103(2.80)$. It follows that $D(1.20,\tau)>1.04$. Equation (6) has exactly one root for every phase, $b(0)=0$, with strict positive derivative $D_b$ on its entire range by convexity. The ordinary implicit function theorem gives strong continuous parameter dependence, including at phase zero. The cap parameter and the original metric have not been varied to secure this root.

Define on the upper half
$$
       r(s)=\int_s^S\sin\beta(\sigma)\,d\sigma,\qquad
       Z(s)=\int_0^s\cos\beta(\sigma)\,d\sigma.                       \tag{7}
$$
Extend $r$ evenly and $Z$ oddly to the lower half. The angle is odd near zero under this reflection, since the reference waist is even and $h$ is odd. All spatial two-jets agree at the central circle. The half-height is exactly $4.385-.96\tau$. In the entire terminal collar $z\ge3.88$, $j=1$ and $h=0$. Here, on the graph subset $z\ge3.91$, the original identities imply
$$
  r=x_\lambda(A+r_0)-A,\qquad
  Z=4.385-.96\tau-\lambda L(r_0).
$$
Indeed $\cos\beta=\lambda\cos\beta_0$ there, while $\sin\beta\,ds=x_\lambda'(A+r_0)|dr_0|$ on that graph; integrate from the actual tip where $r=0$. For $3.88\le z<3.91$ only the tangent law is used and no affine original graph is assumed.

The excess radius is positive before the endpoint. Where $j>0$ the adjusted angle in (5) is positive. Before that range, increasing $b$ increases $\sin\beta$ wherever it acts. Adjusting the base cap angle changes the radial integral to any earlier station by at most $.03$, since on $3.73\le z\le4.385$ the above bound on the sine change divided by $\cos\beta_0$ remains valid (on the graph beyond $3.91$ the angle increases towards $\pi/2$). The original excess is $>.9$ before this collar. Finally $r\le S<5.3$. This is inside the increasing real $X$ primitive: for $\lambda>1$ its excess range before its first zero radicand is at least $\int_0^{1/\sqrt{\lambda^2-1}}\sqrt{1-(\lambda^2-1)u^2}\,du=\pi/(4\sqrt{\lambda^2-1})>5.53$, since $L'(u)\le u$. At $\lambda=1$ the range is unlimited.

## 4. The single closed sphere, its marks, and the attained distances

Invert the increasing graph $(r(s),Z(s))$ up to the horizontal endpoint and set $b_\tau(Z)$ to the unique horizontal potential for its $X$ excess, i.e. $R(b_\tau(Z(s)))=r(s)$ with $R$ from Section 2. Extend this function evenly. In an entire cap neighborhood the preceding graph identity gives $b_\tau(Z)=4.385-.96\tau-|Z|$. Thus its definition by inverse meridian causes no singular axial differentiations at the pole. At all earlier heights it is a regular smooth level profile because $\cos\beta>0$. The actual full shell has equation
$$
                U(x)+V(y)=b_\tau(Z),\qquad
                F_{\rm physical}=(x,y,Z-.96\tau).                    \tag{8}
$$
Its convex horizontal sections close upon the two regular graphs, with the latter filled over the original flat rectangles. It is one embedded sphere with the same regularity and strong $C^2$ phase dependence as the data. At zero (5)–(7) give exactly the original embedding and $b_\tau=b_0$.

Here are explicit global mark conventions, including the whole angular return. On $|z|\le3.92$ put $\eta(z)=\operatorname{sgn}(z)Q((|z|-3.50)/.40)$ and use the signed original meridian arclength $s_0(z)$ from the central circle. For the original point $(X,Y,z)$ prescribe
$$
          Z_{\rm out}=Z(s_0(z))+(\lambda-\lambda^{-1})\eta(z)J(Y).
                                                                    \tag{9}
$$
From $(x_\lambda(X),y_\lambda(Y))$ follow the horizontal gradient field $\nabla(U+V)/|\nabla(U+V)|^2$ for potential-time $b_\tau(Z_{\rm out})-(\lambda G+\lambda^{-1}J)$. This is the physical horizontal point in (8). These flows occur only in a compact regular annular range: for $|z|\le3.92$, original level $b_0\ge.465$ and the new heights stay strictly short of the tip. For the latter fact near the outer part use monotonicity along a flow line below and the actual top-belt rim at $z=3.92$, which has potential at least $.465/\lambda$; in the interior $Z_{\rm out}$ is bounded by those successive rims. Equivalently, before defining the outgoing position take a common regular level section as the abstract circle of horizontal gradient lines, label the input point by its line, solve (9) along this line, and only then evaluate (8). All original warped level sections are transverse to this flow. Indeed $G(x_\lambda^{-1}(x))$ and $J(y_\lambda^{-1}(y))$ are both nondecreasing along a positive gradient line, with strictly increasing sum. Each such line reaches every regular section in the ranges in use. The fixed finite primitive range in Section 3 covers all outgoing sections; the incoming levels are strictly below its maximum as well.

At fixed gradient line $0\le dJ/d(G+J)\le1$, so $|J_z|\le|b_0'|\le1$. As $\eta'\ge0$, the only possible negative contribution from differentiating the correction in (9) is bounded in magnitude by $\lambda-\lambda^{-1}<.020$. Before the true graph region $dZ(s_0(z))/dz=\cos\beta/\cos\beta_0>\cos(1.32)>.24$ on the active support by (5); off it this ratio is either one or $1+(\lambda-1)j\ge1$. Thus the outgoing height increases along each line, both on the upper and the lower half. At each fixed material height the original gradient-line label wraps around the entire angular circle precisely once by transversality and convexity. This establishes the global one-to-one regular marking of the body between the two true marked rim curves. On $|z|\ge3.91$ equation (9) gives exactly the centered height of the material finite graph, since $b_0=G+J$ and $Z(s_0(z))$ uses the $X$ cap height law there. The potential-time of its horizontal flow is then zero. Consequently (9) agrees on an open overlap with the two complete cap maps
$$
 (X,Y)\longmapsto
 (x_\lambda(X),y_\lambda(Y),
  \sigma(4.385-\lambda G(X)-\lambda^{-1}J(Y))-{\bf1}_{\sigma=+1}1.92\tau).
$$
For the entire cap $G+J\le.475$ the required physical graph is inside the affine branch because $\lambda G+\lambda^{-1}J\le .475\lambda$. All two-jets glue, including where an $X$-only material rim is the first point of the affine branch. The maps have positive chart Jacobians. The $C^2$ topology of the full compact material atlas therefore gives the claimed time continuity, including at zero.

On each of the two open strips with $-B<Y<B$ and $X=\pm(A+r_0(z))$, one has $J=0$, $y_\lambda(Y)=Y$, and horizontal gradient flow preserves $Y$. Thus the true mapped position is exactly
$$
       F_\tau^\pm(s,Y)=
        (\pm(A+r(s)),Y,Z(s)-.96\tau),\qquad -S<s<S .
$$
Its metric is $ds^2+dY^2$, identical to the original three rows. This entire strip includes every interior transition and both cap collars. Projection (4) proves, for any two labels on one closed strip and any competing path anywhere on this shell,
$$
   d_{F_\tau}((s_1,Y_1),(s_2,Y_2))
       =\sqrt{(s_1-s_2)^2+(Y_1-Y_2)^2}=d_{F_0}((s_1,Y_1),(s_2,Y_2)).
$$
This is true across the caps as well as on a single shoulder. The lips $s=\pm S$ are included by continuity. Every point on either flat pole projects to $s=\pm S$, so all paths between opposite pole rectangles have length at least $2S$. In particular the two *same* marks tested in (1) no longer admit a route shorter than their actual original intrinsic distance $2S$, including one going all the way round the opposite side. Equality for marked pairs lying outside a common $X$ strip is not implied by this bound.

The changed meridians keep an explicit curvature allowance. On the waist $|d\beta_0/ds|\le .15/1.31+.1335^2/1.31^3<.123$; on the rising ramp $|bh_s|\le1.20/1.50=.80$. On the downward ramp the reference curvature is nonnegative: for $z\ge2.695$ the remaining small waist cell has $p''\ge0$, then comes the flat core, then the convex outer shoulder. There $bh_s\ge-1.20/1.15>-1.044$. The initial outer shoulder has curvature at most $1/\sqrt{L'^2+M'^2}<.74$, since $2M-M'^2<.021$ up to $1.01$ and $L'^2\ge1.96-2M-.0001$; use the meridian implicit Hessian restricted to its tangent, with both second derivatives at most one. In the part where $j'$ acts, $3.73<z<3.88$, both $L''$ and $M''$ equal one, so the initial curvature there is exactly $1/\sqrt{L'^2+M'^2}>1/\sqrt{1.4^2+1}>.58$. Differentiating $\cos\widetilde\beta=\mu\cos\beta_0$ in $s$, $\mu=1+(\lambda-1)j$, gives a positive curvature multiplier $\mu\sin\beta_0/\sin\widetilde\beta<1.06$ and the subtracted term $\mu_z\cos^2\beta_0/\sin\widetilde\beta<.27$, since $\mu_z\le.125$ and $\tan\beta_0>.58$. This keeps the combined curvature strictly between $-1.044$ and $.79$ there. Beyond that interval and up to $3.91$ the multiplier is still below $1.06$ and $h=0$. On the true graph cap the physical curvature is bounded by $1.01/(1-.0201)^2<1.053$. Thus both entire panels have $|\kappa_i|<1.053$; the second principal curvature is actually zero. On the two full graph caps their own R1184 bound applies. These curvature bounds alone make no assertion about distant opposing sheets or the curvature of the four intervening corner regions.

The same lower flat open grip has diameter greater than two, and the uppermost plane has been lowered by $1.92$ in the physical world. All centers in (8) have height between the two tips by construction, giving the held witness $1.92>.2D_0$. For the Euclidean quotient, note that in the original body the only planar open pieces containing a planar disk of diameter $.15$ are the two polar rectangles. Indeed any nonhorizontal planar patch intersects horizontal sections in straight segments and hence must lie on a one-coordinate strip, since where both excess coordinates are positive the horizontal section has strictly positive curvature. Its meridian must be straight on an open height interval. On the old true waist the radial excess exceeds $1.31$, so $L''=1$, and a straight nonconstant meridian there requires $p''=-r_0'^2$ constant. The nonconstant parts of the eased cells fail constancy, and on their constant portions $p''=\pm.15$ while $|r_0'|<.103$. On the convex outer shoulder a straight piece with nonzero slope is impossible from $M''+L''r_0'^2>0$, and the outer cap likewise only has planar interior where both horizontal potentials vanish. The remaining nonpolar plane pieces occur on the two straight plateaux $2.80<|z|<2.90$, of width $.10$. Thus the two new polar rectangles, each containing a planar disk of diameter $.15$, would have to map to the two old polar planes under any rigid congruence. Their terminal plane distance is $6.85$, compared with $8.77$ initially. Noncongruence includes reflections. Compactness of the orthogonal group and boundedness of translations in any sequence having bounded Hausdorff distance give $\delta_E>0$.

This restores complete metric strips and full intrinsic distances on one marked two-dimensional set in the actual closed field. The other two one-coordinate strips, the four rounded-corner regions, the global metric and the uniform numerical radius $.1D_0$ on this new closed field remain to be paid. A regular compact $C^2$ family of embeddings has some positive common tubular radius, by the inverse function theorem for the normals locally and compact separation of pairs of distant parameters; its size is not supplied by that observation. Nor do the area and the terminal curvature totals fitted on the different R1192 physical field carry over. No new numerical run is used here.
