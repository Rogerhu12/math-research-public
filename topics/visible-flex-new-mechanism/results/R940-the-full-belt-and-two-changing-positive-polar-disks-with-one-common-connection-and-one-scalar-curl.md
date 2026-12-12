# One common connection from the whole moving belt to genuinely moving positive polar disks

**Proved for normal fields and formal differentials.** Start with the [actual translated belt](./R940-one-static-tensor-can-prescribe-the-entire-stress-moment-on-an-exact-thick-hyperbolic-motion.md) of half-width $.425$. One can attach unit normal fields on the entire sphere with the following simultaneous properties.

* On the **whole belt** they are the actual normals. On each polar disk of intrinsic radius $.27$ they are normals of explicit smooth isometric immersions at the same material labels. Those disks vary even in their unordered principal curvatures at the pole. Their metric is spherical of radius $\rho=.6$.
* The signed Gauss areas on the **entire sphere** all coincide and equal the curvature form of one smooth metric $g$ extending both true metrics. The tangent frames match by parallel transport, including the polar phases and the full material period.
* There are explicit globally nonsingular $\mathbb R^3$-valued one-forms $\Xi_t$ of metric $g$ with exactly these normals. They equal the actual position differentials on the belt and on both polar disks. The only remaining integrability errors are a **single scalar per point and time** on the two transition strips, given below. No tangential curl equation or further period condition on the sphere remains.

These are formal differentials on the transition strips. Closing their scalar errors while retaining the geometric tests still requires work. In particular the signed-area construction does not by itself assert an immersed transition.

## A longitude variable on the actual normals

Use the upper disk, waist arclength $s$ of period $2\pi C$, $C=1.0477$, and radial distance $r$ increasing toward the pole. Write
$$
  n=(\sqrt{1-p^2}\cos q,\sqrt{1-p^2}\sin q,p),\qquad
                    n^*\omega=dq\wedge dp .
$$
On the whole belt $q_s>0$. In fact, using $E_1=X_s/a,E_2=X_r$, the [wide-belt estimates](./R940-a-fixed-wide-hyperbolic-belt-with-reach-including-the-edges-and-an-initial-rolling-ball-budget.md) give $|p|<.036$, $|h|<.064$, $|L|\le.054$ for the mixed and radial second forms, and $k\ge .064/.84375$. These follow from the two tangent bounds there and $|n-n_0|\le .084 r$. Also $|(E_2)_r|=|L|$, so $E_2$ is within $.023$ of $e_3$ and $|(E_1)_3|\le .023$. Therefore
$$
     (1-p^2)q_s=(n\times n_s)_3=a(k E_2-h E_1)_3>0.
$$
The waist has degree one so this holds as a circle coordinate. The strict bounds needed for this coordinate persist on a small additional collar by the same characteristic continuation and compactness. We use only this extra normal data, without extending any geometric estimate beyond the original width.

Choose $s=0$ on the positive first axis. The two vertical mirrors imply $q(0,r)=0$, by continuity and absence of a pole. Let $S_t(q,r)$ be the inverse longitude $s$ lifted with $S_t(0,r)=0$, of increment $2\pi C$ per turn. In formulas using $q,r$ regard $p$ as a function of these variables. For a desired metric
$$
        g=a(r)^2 ds^2+dr^2,\qquad \eta=-a',\qquad J=\eta',
$$
the signed-area equation is exactly
$$
                       p_r=J S_{t,q}.                            \tag{1}
$$
Here and below the derivative on the left is at fixed $q$. On the belt $a=\cosh(.064 r)$ so (1) gives $p<0$ for $r>0$. The mean of $p$ in $q$ is $C\eta$, starting from zero.

## A moving exact polar input

Put $u=(L_*-r)/\rho,\ \phi=s/C$, with pole at $L_*$. In a neighborhood of $0\le u\le .45$ use the coordinates $X,Y$ defined by
$$
    (\cos X\sin Y,\sin X,\cos X\cos Y)
               =(\sin u\cos\phi,\sin u\sin\phi,\cos u).
$$
Use the branches near zero. For $c=1+\delta(t+1/2)$, $-.5\le t\le .5$, with $\delta>0$ small, prescribe, up to translation,
$$
 D_c=\rho\left(c\cos X\sin(Y/c),\
          \int_0^X\sqrt{1-c^2\sin^2 v}\,dv,\
                        c\cos X\cos(Y/c)\right).
$$
Its squared differential is $\rho^2(dX^2+\cos^2 X\,dY^2)$ by direct differentiation. Thus $a=\rho\sin u/C$, $\eta=\cos u/C$, $J=\sin u/(\rho C)$. With normal toward the positive third axis at the pole the principal curvatures there are $c/\rho,1/(c\rho)$ by evaluating the two derivatives at $X=Y=0$. The two vertical mirrors are respected. These disks are smooth embeddings for small $\delta$ since at $c=1$ this is the ordinary round disk. On an open collar of $u=.45$ we have $q_s>0$, $q(0,r)=0$, and $.86<p<.94$, uniformly for small $\delta$ by continuity. The mean of $p$ is again $C\eta$ by integrating (1) back from its polar limit 1. Only the regular collar is needed in the inverse-longitude construction.

## Actual interpolation of the density and inverse longitude

Write $b=.425$, $d=L_*-.45\rho$. Denote by $a_b,a_d$ the two prescribed values, with $a_b>a_d$, and use $\eta_b,\eta_d$ analogously. The length $d-b$ is free. Extend the two ends into the transition by short collars of a common small length $l>0$. In the left collar take $J$ equal to the belt $J$ times a smooth cutoff from one to zero, equal to one near $b$ and zero near $b+l$. On the right take the polar $J$ times the reversed cutoff. Integrate from the respective edges to get $\eta$, matching the given ends. The inner constant values $\eta_-,\eta_+$ are close to $\eta_b,\eta_d$, so $\eta_-<0<\eta_+$ with $\eta_-+\eta_+>0$.

On the central interval $b+l\le r\le d-l$ interpolate from $\eta_-$ to $\eta_+$ with a smooth nondecreasing normalized step $\chi$ which is zero near the left end, one near the right and satisfies $\chi(1-x)=1-\chi(x)$ in rescaled coordinates. Thus $J\ge0$ there. The integral of $\eta$ on this part equals $(d-b-2l)(\eta_-+\eta_+)/2$. Prescribe $\int_b^d\eta=a_b-a_d$, solving uniquely for a positive central length since the two collar integrals are $O(l)$, independent of this length. The resulting $a$ obtained from $a'=-\eta$ matches the two given functions on neighborhoods of the endpoints and stays positive: $\eta$ is first negative and then nonnegative. This constructs a common smooth metric, with spherical pole charts.

In each end collar retain the given extended inverse longitude as long as $J$ has support, then change it smoothly, in the part with $J=0$, to the central one about to be specified. Such a change is a convex interpolation of increasing lifts with the same increments and symmetry. Use (1) with the known $p$ at $b$ or $d$ to obtain the inner values $p_-(q),p_+(q)$ independently of that interpolation. They differ from the edge values by $O(l)$ uniformly by boundedness of the two original $S_{t,q}$. Their means are $C\eta_-,C\eta_+$ respectively. In particular $p_+>p_-$ everywhere and both have absolute value less than one. On the central interval take
$$
       S_t(q)=\frac{1}{\eta_+-\eta_-}
                    \int_0^q (p_+(v)-p_-(v))\,dv,\qquad
       p(q,r)=(1-\chi)p_-(q)+\chi p_+(q).
$$
The increment is exactly $2\pi C$, the derivative is strictly positive, and (1) holds identically. Both mirrors are preserved by evenness and reflection of the vertical component as a function of longitude. The constants of $p$ in the zero-$J$ parts make all the joins smooth up to the inherited regularity. Inverting $S_t$ now gives actual unit normal fields on the material disk. All data depend continuously on time with at least two spatial derivatives by the regularity of the translated construction. Reflect across the waist to the lower disk. There is no change to the required metric or positions on the original belt.

## Parallel frames and the one remaining curl

In the cylindrical region put
$$
 e=(-\sin q,\cos q,0),\quad f=n\times e,\qquad
             d\beta=\eta\,ds-p\,dq .
$$
This right side is closed by (1). Its period vanishes by the computed mean of $p$. Use $\beta=0$ at $s=0$, consistent at all radii since $q=0$ there. Set
$$
  E_1=e\cos\beta+f\sin\beta,\qquad E_2=-e\sin\beta+f\cos\beta,
             \qquad \Xi_t=E_1 a\,ds+E_2\,dr .
$$
We have $\langle de,f\rangle=p\,dq$, hence $\langle dE_1,E_2\rangle=\eta\,ds$. This is the prescribed connection of the metric coframe $(a\,ds,dr)$. On the belt and the polar overlap the actual frames of the isometries satisfy this equation and have $E_1=e$ at $s=0$ by their mirrors and the choice of signs. Consequently they agree throughout these connected overlaps. Extend by the exact position differentials on the pole disks. These statements also implement the [parallel-frame reconstruction](./R940-constructing-a-common-closed-motion-from-normal-fields-by-a-linear-coframe-and-one-integral.md) with a common coframe already specified.

The tangential part of $d\Xi_t$ vanishes by $a'=-\eta$. The remaining condition is $\langle n_s,E_2\rangle-a\langle n_r,E_1\rangle=0$, or explicitly in the **material** coordinates
$$
    -(1-p^2)(\sin\beta\,q_s+a\cos\beta\,q_r)
                +\cos\beta\,p_s-a\sin\beta\,p_r=0.                \tag{2}
$$
Indeed $dn=\sqrt{1-p^2}\,e\,dq+f\,dp/\sqrt{1-p^2}$. If (2) is achieved on the transition, integration on the whole sphere recovers exact positions matching the belt and giving the prescribed polar disks up to translation. This uses simple connectivity, not a choice of unverified periods around the missing poles.

Equation (1) leaves freedom beyond the displayed interpolation. For instance on any open central strip with $J>0$, take a smooth scalar $B_t(q,r)$ compactly supported there, periodic and odd under both angular reflections. The replacements
$$
       S_t\longmapsto S_t+(\partial_r B_t)/J,\qquad
       p\longmapsto p+\partial_q B_t
$$
preserve (1) identically, all end data, and strict monotonicity and $|p|<1$ for sufficiently small $C^2$ changes. One may also redistribute the radial curvature density and the joining lengths. The particular algebraic interpolation here has **not** been shown to obey (2). In particular the strips where $J=0$ impose additional developable geometry on an actual immersion. The global tube, diameter and image displacement still have to be checked on a realized solution.
