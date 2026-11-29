# Matching whole physical metric germs at the two closing-bridge seams

The finite donor and cap data supply a test of a frozen rotational metric before any nonlinear iteration. A physical $C^2$ seam fixes nine endpoint position derivatives $X_{s^a u^b}$, $0\leq a,b\leq2$, from the specified radial P,V,A and their analytic angular derivatives. In particular the outgoing second radial derivative of the angular metric average is already determined. Increasing the number of interior bridge coefficients cannot change that endpoint value.

Write the angular arithmetic mean at the fixed 181 half-sector midpoint angles as $\langle\cdot\rangle$. Put $U=X_u$, $B=X_{su}$ and $A_u=X_{ssu}$. For the radial integral coordinate $s$, the old bridge target uses the mean of the frozen single position field, plus a compact value-and-first-derivative endpoint correction. Its quintic cutoff is $1-10t^3+15t^4-6t^5$, with zero first and second derivatives at zero. Consequently its limiting second radial derivative on the bridge side is

$$G''_{\mathrm{old}}=2\langle B\cdot B+U\cdot A_u\rangle.$$

The adjoining meridian metric is $ds^2+f^2du^2$. Its $G''$ is $2((f')^2+ff'')$. The raw donor has an exact mathematical $f$ given by the specified quartic, ramp and constant-$\mu$ continuation. At the physical receiving cap scaled by $l$, the radius as a function of the joined physical distance $x$ is $l f_{\mathrm{native}}(s_1+x/l)$, so the same $G''$ formula has its original unscaled value. The native cap comes with its own original exact-root metric.

For $g=E(s)ds^2+G(s)du^2$, write $f=\sqrt G$. In the arclength $da=\sqrt E\,ds$, $K=-f_{aa}/f$. The former rule matches $E=1,E'=0,G,G'$ at either seam. Its Gaussian curvature jump, measured from the adjoining side to the bridge side, is therefore

$$K_{\rm bridge}-K_{\rm adjoining}=-\frac{G''_{\mathrm{old}}-G''_{\rm adjoining}}{2 f^2}.$$

An exact $C^2$ immersion of this piecewise smooth metric has continuous first and second forms. The continuous quotient $\det II/\det I$ agrees on the two open sides with the intrinsic Gauss curvature there. For a direct regularity argument, approximate the immersion in a single interior coordinate patch by smooth local convolutions in $C^2$. The connection coefficients of the induced metrics then converge in $C^0$, so their derivatives converge as distributions and their quadratic products converge uniformly. The smooth Gauss identity passes to the limit, because the second forms converge in $C^0$ as well. On each open side the prescribed piecewise-smooth metric makes its intrinsic curvature classical. Thus distinct one-sided limits would exclude an exact $C^2$ immersion of that particular frozen metric. Such a small difference can coexist with a successful finite relative Gram bound. It does not give a numerical obstruction of the same size to other, newly designed metrics.

## R317 moment and the true material width

The input uses all twelve original binary64 coefficients $c_j$ in the R317 script and their signed multiples $b_j=(1-9j^2)(-1)^j c_j$. Every input word is decoded exactly. The old normal-angle transition $g$ is $S_5$ across $a=.536$ to $b=.548$, zero before and one after. Enclose both the displayed rationals and their exact binary64 values for $a,b,k=.63$. Put $H(m)=\int_0^{\pi/3}g(v)e^{imv}\,dv$. On the constant part this has the elementary sine/cosine antiderivative. On the transition use

$$
 H_{\rm ramp}(m)=(b-a)e^{ima}\sum_{n\geq0}\frac{(im(b-a))^n}{n!}
 \left(\frac{10}{n+4}-\frac{15}{n+5}+\frac6{n+6}\right).
$$

Here $|m(b-a)|<1/2$. Taylor degree 40 leaves less than $10^{-52}$ in each component before rescaling. The R317 normalization gives
$B=H(0)+\sum b_j\Re H(3j)$, $C=(\pi/3-H(0))/k$ and $\lambda=(\pi/3-C)/B$. Then the first complex moment of the normalized radius equals
$$
 I_1=\frac{\int_0^{\pi/3}e^{iv}\,dv-H(1)}k+
 \lambda\left[H(1)+\tfrac12\sum_j b_j(H(1+3j)+H(1-3j))\right].
$$
Its vertical and horizontal components give the original support $A_*=\Im I_1+\cot(\pi/3)\Re I_1$. Directed fixed-point arithmetic at 52 decimal places yields
$$.9029504732702965125<A_*<.9029504732702970198.$$

For the new material transition, on $t\in[0,1]$ write $\alpha(.89+wt)=.63(.89)+\beta(t)$ and denote the positive R351 curvature step amplitude by $c$. The ten-degree Bernstein controls of $\beta$ are $w(.63i+c\max(0,i-5))/10$, $i=0,\ldots,10$. Hence $0\leq\beta<.12$. The integral of $e^{i\beta}$ uses its degree-24 Taylor sum. Each power is multiplied in the Bernstein basis with exact rational binomial weights, and its integral is the mean of its controls. The uniform complex remainder is at most $.12^{25}/25!<10^{-47}$. The constant-curvature parts of the material moment are integrated directly. The strict monotonicity from R351 then gives
$$.05523651221783<w_*<.05523651221786.$$

The R353 Gram consumer already encloses the entire prior width interval $(.05523651,.05523652)$. Its geometry code also starts position integration from the prior genuine $A_*$ enclosure. Its independent error witness uses only radial derivatives and its exact rigid window uses the constant-curvature normal. The narrower enclosure above leaves those certificates valid. The material seed used to select the floating coefficients is a separate quantity.

## Exact signed evaluation and the adjoining replacement

For the complete incoming PVA the script reads the actual binary row and reconstructs its three angular derivatives in the rotating coordinates. For cylindrical harmonics $(r_m\cos3mu,b_m\sin3mu,z_m\cos3mu)$ their angular Cartesian derivative is $(-(3mr_m+b_m)\sin3mu,(3mb_m+r_m)\cos3mu,-3mz_m\sin3mu)$. Add the true unit material tangent to the position derivative. Enclose the 724 roots for the ideal midpoint angles, and the difference to the actual binary mean nodes by the unit Lipschitz bounds for sine and cosine. The tangent calculation includes both the true implicit width and the material seed from the file. The 52-decimal enclosure evaluates the literal $B^2+U\cdot A_u$ sums before comparing them to the exact hyperbolic radial target.

Independent V8 regeneration streamed all 385 native rows at the R353 fine dimensions. Its complete physical field SHA-256 is `ecc1b9ddb4cdebe39af06b2391f8a1b59292721adf0756d24f4b129e73c0463f`, and the final row SHA-256 is `9f420eec82245d709fc6c557b0109c2f703fa1a5d193ffeb649adaccdd9309d4`. The 145-row coarse V8 payload SHA-256 is `0240d7304c2b374b31e455fe10e923e9aa797c7e3413e519de8fef422f02b9c2`. The archived public R353 fields carry distinct complete SHA-256 values. For the stated V8 fine row the old $G''$ jump is in $(7.60\,10^{-13},1.019\,10^{-12})$, and the old $K$ jump is in $(-4.199\,10^{-13},-3.135\,10^{-13})$. These statements apply only to measured coefficient bytes. An independently generated backend can select a different field, and each archive must pass the same hash-enclosing consumer. Run `node scripts/3f95_short_r349_germ_jump.cjs MANIFEST`; only scalar interval endpoints and source/field identities are printed.

The new `3f95_short_r349_c2_metric.py` keeps the complete adjoining analytic metric germ for physical distance $d\leq10^{-4}/3$. For $10^{-4}/3<d<10^{-4}$ set $v=(d/10^{-4}-1/3)/(2/3)$ and $w=(1-v)^3(1+3v+6v^2)$. The target there is the positive convex combination $w g_{\rm side}+(1-w)g_{181}$, and beyond the window it agrees with the 181-angle frozen mean. Both transition derivatives vanish at the two endpoints. The left germ is the continuing solution $f_e\cosh(\mu d)+f'_e\sinh(\mu d)/\mu$. The right germ is the original scaled cap radius $l f_{\rm native}(s_1-d/l)$. It follows directly that both seam value, slope and curvature agree, and the metric extends with its entire adjoining germ through each seam. The generator, definition, window, registration, physical placement and frozen coefficients are included in the new target identity. Every fixed refinement of that new target retains them.

The two actual slower inputs end at .968 and 1.046 with ramp-end $f''$ of $16/25$ and $49/100$, respectively. In full periodic physical calculations on each fixed input, the selected independent interior angles and five sites in each of the native quintics gave the following preliminary numerical evidence.

| Profile | Native 3072/M500/64 | Native 6144/M960/128 | Fine maximum sampled curvature | Fine minimum sampled R347 support |
|---|---:|---:|---:|---:|
| $16/25$ | $3.532789\,10^{-7}$ | $1.337238\,10^{-8}$ | 3.620163 | .7766309784 |
| $49/100$ | $3.130903\,10^{-7}$ | $1.191056\,10^{-8}$ | 3.620163 | .7968219327 |

These are sampled donor suprema. Each slower input has its own positive target and its own two native fields. Their continuous consumers and their closing-bridge refinements must be applied to the selected actual input. Source for the complete slow PVA is `scripts/3f95_short_arc_gentle_donor.cjs`; the three-parameter actual closed assembly and new complete-germ freeze are in `scripts/3f95_short_arc_gentle_r349.py`.

## 公开真实较缓两层的有向复核

公开 run `46287528426`，job `141423459861` 的同一消费者 SHA256 `928974ad6bc3ca769b145fc69916aaddced09c959132d4a2b227bc3dbb166e44` 还分别读了实际 g07 粗细两场。以下为把旧仅一阶匹配规则套到这两个实际末口时的左侧跳跃。粗场 `054da88080ab7476dd41c66f79a1daef557549729fbed2e828a295a6dc4e5d93` 的 $G''$ 跳在 $(-2.43345,-2.43284)10^{-10}$，固有 $K$ 跳在 $(1.00330,1.00356)10^{-10}$。细场 `5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90` 的 $G''$ 跳在 $(-9.132,-2.805)10^{-14}$，固有 $K$ 跳在 $(1.1569,3.7658)10^{-14}$。两组的全向外区间均避开零。实际 fa53 一开始即使用完整端 germ，在它的两缝处 $K$ 连续；这些有向跳属于另一个明确定义的旧法目标。
