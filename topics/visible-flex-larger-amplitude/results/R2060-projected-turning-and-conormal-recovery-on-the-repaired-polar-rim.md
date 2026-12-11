# R2060. Projected turning and conormal recovery on the repaired polar rim

**Correction on the exact input.** The original table used the second stored copy at index 32. R2052 selects the first. Twenty Fourier trace coefficients differ there, with largest difference below $5.691\\cdot 10^{-13}$. This affects exactly the two adjacent interpolation slabs 30–32 and 32–34. The bounds below are for the original table. [R2080](R2080-exact-selection-of-the-repeated-repaired-midpoint-and-the-two-adjacent-cap-slabs.md) rechecks both affected slabs for the first copy and proves the exact R2052 version.

**Proved.** For every height trace used by the changed balanced polar disk between the stored clocks 24 and 40, the material rim has positive projected turning for all possible spacelike transverse height derivatives. On the concave elliptic branch the material conormal derivative is a strictly increasing parameter for that turning. For two exact pieces of this metric meeting along the rim, the known height and one scalar conormal trace suffice to match both full position jets through order two after a single horizontal rigid motion.

Give the oriented material rim the initial metric arclength $s$, unit tangent $T$, and unit material conormal $n$ pointing into the disk. Write $\nabla_TT=k n$ and $\phi(s)=z|_{\partial M}$. At every material angle, every $t$ in the stated window, and every balanced input in the bracket of the original interval computation, the following strict inequalities hold:
$$
 k>0,\quad q=1-(\phi')^2>0,\quad kq>|\phi''|.
$$

**Interval proof for the specified input.** The coefficients are the nine rows at indices $24,26,\ldots,40$ of the exact hexadecimal table in the workflow below. They generate the rim of a degree-3, 10-mode disk. Only the $j=-1$ entries give rim values. On each of the eight slabs the coefficients interpolate between consecutive rows with $h(u)=1/(1+\exp(1/u-1/(1-u)))$ flat at 0 and 1. Add the actual endpoint height blend divided by $\sqrt{1-(6/25)t(1-t)}$. The audited file restores the original enclosure of the ODE state at $x=16/5$ in 2048 steps of $1/640$. It uses both physical endpoint tangents and second angular derivatives there. With $v=|X_\theta|$, $a=\phi_\theta/v$ and the signed inward unit conormal, the evaluated quantities are
$$
k=X_{\theta\theta}\cdot n/v^2,\qquad
\phi''=(\phi_{\theta\theta}-(\partial_\theta v)a)/v^2.
$$
The two angular derivatives of the Fourier correction are evaluated as finite sums against outward-rounded sine and cosine. Each original angular period is partitioned into 256 arcs and each slab into eight time cells. The enclosure evaluates the monotone step at its two interval endpoints. A cell is accepted only if all three displayed inequalities are strict throughout the cell. A failed cell bisects material angle twice and time once in rotation. If any leaf is unresolved at depth 14 the job raises an error. Each of the eight jobs accepted its 2,048 original rectangles. Over all 16,384 material-time rectangles the certified lower bounds are $k>.28775$, $q>.99711$ and $kq-|\phi''|>.18982$. The weakest turning margin occurs in slab [28,30]. This proves the inequalities also on material and time boundaries. It does not require a disk-interior certificate.

**Turning and exact physical alignment.** Let a $C^2$ spacelike height $z$ extend $\phi$, write $b=dz(n)$ and $G=q-b^2>0$. The projected metric is $g_h=g-dz\otimes dz$. Christoffel's formula gives
$$
\nabla^h_TT=\nabla_TT-(\nabla_g z)\nabla^2_gz(T,T)/G,\qquad
\nabla^2_gz(T,T)=\phi''-kb .
$$
Taking oriented area with $T$ and dividing by $|T|_h^2=q$ gives the projected geodesic turning rate per unit material arclength
$$
\omega(b)=\frac{kq-b\phi''}{q\sqrt{q-b^2}},
\qquad
\frac{\partial\omega}{\partial b}=\frac{kb-\phi''}{(q-b^2)^{3/2}}.
$$
The numerator of $\omega$ is positive by the verified inequalities and $|b|<1$. An exact disk of positive curvature on its concave height branch has $\nabla_g^2z(T,T)<0$. Thus $\partial_b\omega>0$. When the height comes from an actual isometric immersion, $g_h$ is flat, and in the horizontally oriented development this is the usual signed turning of the physical projected material rim. On an entire exact disk it gives a strictly convex simple projected boundary: Gauss–Bonnet gives total turning $2\pi$, and its positively oriented tangent has degree one. The support lines in rotating normal directions then give the convex embedded boundary. Its disk development has positive Jacobian, so the degree of the developed boundary implies a single sheet over the convex interior. In particular the spatial disk is embedded.

Suppose an exact annulus also realizes $g$ to the rim, with a spacelike height in the same vertical direction and the same trace $\phi$. Use the *same material direction* $n$ for both transverse derivatives, extending the annular map to its boundary from the annulus side. After orienting the horizontal projections consistently, the projected curve has speed $\sqrt q$ and turning $\omega(b)$. If the two functions $b$ agree, one horizontal Euclidean motion aligns the two full projected curves. If $e$ is their common unit horizontal tangent and $e^\perp$ is chosen with positive orientation for $(T,n)$, the horizontal derivatives are
$$
(dX(T))_h=\sqrt q\,e,\qquad
(dX(n))_h=-\phi'b\,e/\sqrt q+\sqrt{G}\,e^\perp/\sqrt q .
$$
Consequently their full first derivatives agree. The common height Hessian in this frame then has entries
$$
H_{TT}=\phi''-kb,\quad
H_{Tn}=b'+k\phi',\quad
H_{nn}=\frac{KG+H_{Tn}^2}{H_{TT}}.
$$
The last equality is the exact Darboux equation, used where the elliptic disk makes $H_{TT}$ nonzero. For an isometric immersion, $H_{ij}$ equals the signed vertical component of its normal times its second fundamental form. The aligned first jets give that same normal with nonzero vertical component. Gauss's formula now gives identical full second jets. Conversely a genuine $C^2$ join has the same height and conormal derivative. Thus the two-boundary shoulder can use one scalar conormal residual at its polar edge once the common height and the exact equations of both pieces have been imposed. Computing this trace and realizing the full mixed annulus remain open.

**Reproduction.** The directed arithmetic and exact coefficient table are in `.github/workflows/larger-6b811939-osc-frozen-metric.yml` at [bca6a99857a08eb5e5d8252128e4afd177fae0f8](https://github.com/Rogerhu12/math-research-public/commit/bca6a99857a08eb5e5d8252128e4afd177fae0f8). The eight matrix jobs belong to [run 48886643394](https://github.com/Rogerhu12/math-research-public/actions/runs/48886643394).

Output ZIP SHA-256 digests in increasing slab order:

- 24–26 `b095c6bb96f20d7fced6e8ca9b5118558202d4657a171c65fcf3be005151bc58`
- 26–28 `500e53098583f391b725abde27821673857308330b7d0ea045f39e196ad0a940`
- 28–30 `c18aeaa704d4b512fac6134b5a440123acfb28c20f38463cc312619f5c4bbcdc`
- 30–32 `51c765a8c590385705685195d12c5a5d336d30a22be891016c273b667dcfd307`
- 32–34 `08115aad26d27e4ef7d14a84b5ab9a63fa1892e40ad157e3bce8ae56bb59565b`
- 34–36 `336cc3532a60175de8686a892b5f69b2b695812c8dcee9819b6339aad01bbe22`
- 36–38 `1cb3f123968f78a15f2a16fdfd26dab4c4a42d44c9d296b0883ab5ee1e5f16c2`
- 38–40 `364710815e9a8a1367532ad0332febd90af7bdf634d6762a2a930dc202dcd19f`
