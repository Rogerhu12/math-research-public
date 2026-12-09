# Equalizing all physical meridian lengths of a cap

For a regular $C^2$ cap in material coordinates, let $X=X(s,\theta)$ and let $V$ be a periodic $C^2$ vector field supported away from the hard boundary and the pole. Put $Y=X+aV$ and let $L(a,\theta)=\int_0^S |Y_s|\,ds$. Each angular fiber has a convex length function of $a$. If a single desired length has a root on an increasing branch at every angle, the tangent speed remains positive in a neighborhood of the roots and $L_a$ is bounded below there, those roots give a unique periodic $C^2$ coefficient on that branch. The resulting physical cap has exactly that common length and preserves all boundary and polar position jets. The regularity assertion applies in polar coordinates away from the pole. Inside a previously regular planar polar patch the displacement vanishes identically.

Here are formulas using only second derivatives of the actual position. Write $T=Y_s/|Y_s|$, $P=I-TT^T$. For parameter indices $i,j\in\{a,\theta\}$,
$$
 L_i=\int T\cdot Y_{si}\,ds,\qquad
 L_{ij}=[T\cdot Y_{ij}]_0^S+
 \int\left(\frac{P Y_{si}\cdot P Y_{sj}}{|Y_s|}-T_s\cdot Y_{ij}\right)ds.
$$
For smooth data the second formula follows by integrating the term $T\cdot\partial_s Y_{ij}$ by parts. Approximation in $C^2$ on a slightly larger parameter rectangle passes these formulas to the given regularity, because the positive speed has a uniform lower bound there. The implicit derivatives are $a'=-L_\theta/L_a$ and $a''=-(L_{\theta\theta}+2L_{a\theta}a'+L_{aa}(a')^2)/L_a$. In particular the two-jet of the changed physical surface is available without differentiating a numerical angular root table or assuming third derivatives.

One source of effective physical directions uses compact radial functions $b_i(s)$. At each angle set $w_i(\theta)=\int b_i'T\,ds$ and take $V=\sum_i b_i w_i$. At $a=0$, $L_a=\sum_i |w_i|^2$. A smooth angular approximation of the $w_i$ gives a regular position field and its actual derivative still has to be checked. The computational input uses five compact radial bumps and ten angular Fourier modes. All azimuthal roots share those same fixed coefficients.

Let $\ell=\int_0^s |Y_s|\,ds$ be the arclength of the changed meridian, including the angular dependence of its coefficient. In $(\ell,\theta)$ the Gram matrix has entries $1,Q,Q^2+J^2$, where $Q=T\cdot Y_\theta-\ell_\theta$ and $J=|T\times Y_\theta|$. Any radial comparison $d\ell^2+C(\ell)^2d\theta^2$ at relative error $\epsilon\in(0,1)$ must satisfy at every angle
$$
 \frac{Q^2+J^2+Q^2/\epsilon}{1+\epsilon}
 \ \le C^2\le\
 \frac{Q^2+J^2-Q^2/\epsilon}{1-\epsilon}.
$$
These bounds are also sufficient for both Loewner inequalities at the point. They follow from the two Schur complements with radial diagonal $\epsilon$. Thus $|Q|/\sqrt{Q^2+J^2}$ is already an obstruction within this specified arclength registration. Intersecting the intervals across an entire parallel gives the exact full-angle criterion if $C$ at that radius is free. Smoothness, boundary conditions, curvature and the original closed-surface rolling checks remain separate requirements. The formulas allow subsequent changes of the actual world or of the material meridian foliation.

The input uses physical cap 34. The prior broad-mode correction [48313503310](https://github.com/Rogerhu12/math-research-public/actions/runs/48313503310), job 148336614537, tested 56 new physical columns with a measured length derivative error below $2\,10^{-9}$. Zero steps were accepted. The returned 10646-byte artifact 16291042263 has SHA256 `a02cc2fdcd720a38f5f89077088297147bd99c89a8190fa14d7c98b30aebcbaf`. The all-angle construction changes the physical fibers directly and reprices the full cap.

### Complete physical evaluation of the implicit bend

Run [48314922979](https://github.com/Rogerhu12/math-research-public/actions/runs/48314922979), job 148341651029, returned artifact 16292320539 (36520 bytes, SHA256 `1b7ac49696c2813a18a8bb3af7808a61e2d96b739cc53d4ae6b13bc9c63283bf`). The original angular length range was 5.692596 to 6.244001. Eighteen physical branches were evaluated, with three distinct families of compact fields and six prescribed lengths per family. The selected length 6.16, support width .53, gave a 256-angle checked length spread below $6.25\,10^{-13}$, radial speed above .31796 and branch derivative above .78121. The complete modified cap had sampled diameter 10.030635, focal ratio 1.924855 and ordinary/opposite ratios 1.867896/1.867912. After true arclength registration the maximum measured shear obstruction was .2480203 and the complete sampled angular-interval intersection required .2721773 relative error. The full geometry and common metric fail despite the numerical equality of all tested lengths. This finite result concerns these eighteen physical branches.
