# R412. A closed packet sphere with the exact transverse metric, ten-percent reach and one elliptic witness of fixed normal-curvature sign

For the exact 48-phase metric $g$ of R407 there is a continuous $C^2$ family of embedded spheres for which
$$
 G_t=g_{yy}\quad\hbox{throughout the moving inlay},\qquad
 I_t=g\quad\hbox{on the central strip and the static shell},
$$
$$
 \operatorname{reach}\ge .1107,\qquad D<1.106531406,\qquad
 \operatorname{reach}/D>.10004234,\qquad
 \delta_{\rm hold}>.05D,\qquad\delta_E>0 .
$$
The closed registered holding rectangle has nonempty interior and diameter at least $.2219998>.2D$. At the R409 positive-intrinsic-curvature point $(x,y)=(.252,.0096)$, the upward transverse normal curvature is strictly negative throughout $0\le t\le\pi$. This conclusion concerns this point. Other positive-curvature regions of the target still include endpoint curvature reversals. A uniform sub-$10^{-6}$ estimate of $E,F$ and convergence to an exact isometric family have not been proved for this position.

## Construction on the original metric

Use the same closed shell, $w=.0097$, taper $a$, and original physical first coordinate $X=x-a'\mathcal U$ as in R407. Put $W=X_y$ and $L=(g_{yy}-W^2)^{1/2}$. The original dimensionless signed turn is $v_0=p\operatorname{sgn}(y)c_j(t)$, with positive-side coefficients $(\cos t,\sin t,-.673\sin t,-.673\cos t)$. On the first positive packet $u=y/w$, let $B(z)=(1-z^2)^3$ for $|z|\le1$, zero elsewhere, and $J(z)=\int_{-\infty}^z B(s)\,ds$. With $k=1/(.476\cdot.985)$, define
$$
 T(u)=-\frac{k}{4000}\left[J(4000(u-96/97))-J(800(u-19965/20000))\right].
$$
Set $v=p\cos t+(.2+.8\cos^2t-\cos t)T$ on that packet, retain the other three positive turns, and extend oddly across $y=0$. At every $x,t$ integrate the actual position from $y=-4w$ by
$$
 (Y_y,Z_y)=L(\cos(a\beta v),\sin(a\beta v)).
$$
The positive scalar $\beta$ is chosen so $\langle L\cos(a\beta v)\rangle=1$ over the width. Oddness gives the other closing component. The exact boundary values and both material derivatives join to the original plane and shell. The $C^3$ taper and the vanishing native and modified turn jets at the transverse edges give $C^2$ continuity on the closed surface and in time. The scalar root satisfies $.0405391<\beta<.0406609$ throughout and $.04059797<\beta<.04060203$ on $|x|\le.111$. There the position is a generalized cylinder with common first form. Register by its actual grip center and the rotation with angle $-\beta\cos t$ to fix the full holding rectangle pointwise. The two remainder metric coefficients on the general inlay are those of this same material position.

## Sign and complete geometry

Writing $e=(\cos(a\beta v),\sin(a\beta v))$ and $(Y_x,Z_x)=B_0e+A_0e_\perp$, let $J_0=X_xL-WB_0$. The unnormalized signed second form is
$$
 (P_x\times P_y)\cdot P_{yy}
   =J_0 L a\beta v_y+A_0(WL_y-LW_y).
$$
At $u=96/97$, $v_y=-k(.2+.8\cos^2t)/w$. The absolute error divided by the coefficient of $a$ is below $.000614$, while $a(.252)\ge .240433$. The normal-curvature sign follows for all times. The horizontal determinant throughout the inlay exceeds $.9981629$. The new graph is within $3.914\,10^{-6}$ of the R407 graph at matched material points. Including the changed grip center and rotation preserves the held separation bound. Integrating both new endpoint graphs preserves an enclosed-volume difference greater than $2.68\,10^{-6}$, hence noncongruence under all rigid motions including reflections.

To prove reach, extend the same closing equation holomorphically in the independent variables $a$ and $\sigma=a_x$, dividing it by $a^2$ at the removable flat edge. On $|a|\le2$, $|\sigma|\le9.387$, the Rouché comparison on the circle $|\beta-.0406|=.0008$ has residual below $1.975\,10^{-6}$ and boundary margin greater than $3.634\,10^{-6}$. It gives one simple root and Cauchy bounds $|(a\beta)_x|<.257150$, $|(a\beta)_{xx}|<13.437$. The signed transverse primitives of the original four packets are contained in the polygonal path with vertices $0,-r,-r+ir,-r-i(1-r),(1-r)(1-i)$, $r=.673$, after division by $w(.524)$. This controls the full vertical derivative of the inlay. In the orthonormal moving frame the absolute entries of the second form are below $.74221,.27132,8.94220$. Both signs pass the Sylvester test at $K=9.025$. The moving support exceeds $.11138404$ and the unchanged static shell has support above $.1139403454$. The R397 degree-one radial projection and ordering of the normal offsets gives the uniform two-sided reach. Full details and all rational inequalities are in the three proof notes below.

## Independent physical evaluation and reproduction

Run 46447007028, job 141947007025, used the physical constructor `3f95_short_unequal_nonreflected_position.py` at `ff1b3050c0e1a7b7072cdcfb07beb8b64aa5a0f6`. At the marked point, 65 equally spaced phases gave a range $[-6.636973,-1.327394]$. The native endpoint values were $-6.6369383,+6.6369383$ and the new endpoint values were $-6.6369728,-6.6369671$. The two quadrature evaluations of the physical six-jets differed by at most $2.665\,10^{-15}$, the independent finite differences by $4.208\,10^{-8}$. On the $44\times127\times34$ material grid, the largest relative spectral error was $9.608613\,10^{-7}$, compared to the native $9.608607\,10^{-7}$. The separate absolute component maxima were $9.608627\,10^{-7},1.971761\,10^{-8},1.333\,10^{-15}$. The global assertions above for $G$, curvature, and reach use analytic proofs.

From the topic's scripts directory the two deterministic integer consumers and the two independent physical observations are:

~~~sh
node 3f95_short_unequal_nonreflected_bounds.cjs
node 3f95_short_unequal_nonreflected_reach.cjs
python 3f95_short_unequal_nonreflected_position.py --fixture
python 3f95_short_unequal_nonreflected_position.py --sample 35 71 32
~~~

The fixed-metric root construction is in `notes/2026-11-30-3f95-short-unequal-exact-transverse-metric.md` at `76a57a9cc3552fd8f389d8a078d8056360a958ef`. The modified true position, closure and held/volume bounds are in `notes/2026-11-30-3f95-short-nonreflected-elliptic-witness.md` at `3816ff509fb55ddb0f9f9b201f1c940255bf721a`. The normal-tube proof is in `notes/2026-11-30-3f95-short-nonreflected-whole-normal-tube.md` at `e07d50e8d213564c48a4d15b2fecc379b0c5b107`, using integer source `97a9db472626f671b4b8abbe9f1385728dc0d213`.

## A neighboring material point

At $x=.252$, $y=.009594=4797/500000$, the same frozen metric satisfies $.01511106<K_g<.03584078$. The directed R409 source gives this enclosure with twelve subdivisions per original subpiece by replacing the two literal evaluations `q(96,10000)` with `q(4797,500000)`. The new point lies $6\,10^{-6}$ below $y=.0096$, beyond the entire lower edge of the compact $2.425\,10^{-6}$ half-width. Here $T'=0$ and the original turn slope is $-k/w$ at $t=0$ and $+k/w$ at $t=\pi$. The uniform error estimate for the signed second form above and $a(.252)\ge .240433$ prove opposite endpoint signs. This nearby elliptic region explains why preserving the sign at the designated R409 point does not settle exact compatibility of the whole surface. The following command reproduces its metric enclosure from the unmodified R409 source.

~~~sh
node -e "const fs=require('fs'),s=fs.readFileSync('3f95_r262_unequal_elliptic_patch.cjs','utf8'),p='q(96,10000)';if(s.split(p).length!==3)throw Error('unexpected source');const obj={};Function('module',s.replaceAll(p,'q(4797,500000)'))(obj);console.log(obj.exports.run(12).target_K)"
~~~
