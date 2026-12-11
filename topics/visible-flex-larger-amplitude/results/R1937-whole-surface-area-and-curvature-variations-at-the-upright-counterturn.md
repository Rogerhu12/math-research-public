# R1937 The two whole-surface variations at the upright counterturn

For the full R1925 filling the right derivative of **surface area** at $q=0$ is greater than 30. A change of the two arm laws alone can fix this scalar variation. It then forces a strict decrease of **integrated mean curvature**. This incompatibility holds for every interior choice of the central flat length, even with continuous onset laws lacking derivatives. The calculation uses the eight real faces, including the splitting of a four-plane vertex into two vertices. Changing the angular rounding inside the second-order layer has no first-order effect.

Use the ideal unit parallel body of R1925. Retain its $d,w,L$, the two axis formulas, $q\downarrow0$, continuous $m\to m_0$ and $\delta\to0$ with $\delta\ge0$. Assume
$$
 0<m_0<A_0=d/2-\pi/4,\qquad M\to m_0
$$
and use the continuous straight-arm branch at zero. We require that the solid core $K$ keep uniform exterior reach greater than one and its parallel boundary stay spherical. These properties are proved for the specified R1925 input. Write $\mathcal A$ for area and $\mathcal H$ for the integral of the **sum** of outward principal curvatures, with the unit sphere contributing $8\pi$. For the nearby cores in this statement,

* if $\mathcal A(q)-\mathcal A(0)=o(q+\delta)$, then $\mathcal H(q)-\mathcal H(0)\le -c(q+\delta)$ for all sufficiently small positive $q$, with $c>0$ depending on $m_0$.

Area equality is necessary under arbitrary material isometries. Integrated mean curvature is an additional condition for smooth isometric motions. For example for a smooth closed family, differentiation and integration by parts give the first variation of $\mathcal H$ as $2\int K_G V_n\,dA$ with outward velocity $V_n$. Under an infinitesimal isometry this vanishes by integrating the tangential strain equation against the divergence-free cofactor of the shape operator and using its contraction with that operator, $2K_G$. We do not assume that differentiating in time is justified under mere continuity. The joint variation statement is geometric and requires no time derivative of the deformation.

## Replacing the core to first order

Use $p_0=\pi/4$ and
$$
 b=L-\pi/2-m_0,\quad D_0^*=A_0-m_0,\quad
 t=D_0^*/b=\sin\theta,\quad g=b\cos\theta,
 \quad D=b\sqrt{1+t^2},\quad E=\arccos(t^2).
$$
Here $0<t<.39$. For brevity write $d_*=D_0^*$, unrelated to the initial diameter. At $q=0$ the core is a square prism with two square frusta. In particular
$$
\begin{split}
 A_K&=16 A_0w+8b(A_0+m_0)+8m_0^2,\\
 H_K&=4\pi w+16A_0\theta+8DE+16m_0(\pi/2-\theta),\\
 \mathcal A&=A_K+H_K+4\pi,\qquad
 \mathcal H=H_K+8\pi .
\end{split}
$$
$A_K$ is the core area and $H_K$ its edge length times exterior angle sum, with the integral of the face curvature sums added for curved cores. These relations follow by expanding the outer parallel volume
$$
 |K_s|=|K|+A_K s+H_K s^2/2+4\pi s^3/3.
$$
Indeed at any positive distance inside exterior reach the boundary is $C^{1,1}$ and the normal change of variables to a nearby level has Jacobian $(1+\lambda\kappa_1)(1+\lambda\kappa_2)$ almost everywhere. The integrated product is $4\pi$ by the degree of the outward normal. This gives one cubic throughout the interval. At level zero the linear and quadratic coefficients follow also by integrating faces and wedges, the normal arc on an edge contributing its exterior angle times edge length to $H_K$. Vertices contribute first in order three.

Put $e=q+\delta$. Form a convex polytope $P$ by continuing the low planes through the upper half, intersecting them with the two upper straight planes and $z\le H$, and repeating by reflections and $J$. More explicitly the two widths above $z=0$ are
$$
 \min(a_0+qz/h,A-\ell(z-C)),\qquad
 \min(a_0-qz/h,X+(z-V)\cot T).
$$
The other half's straight cuts are inactive there for small $e$. The second change of plane occurs at $\widehat V=V+O(e^2)$. Indeed $T\to\pi/2+\theta$ while $a\to\pi/2$, so $v=a-\delta$. The short circle tangent to the high plane departs from it by just $O(\delta^2)$ up to $V$ and the straight departs with a limiting nonzero slope difference. Beyond $V$ any positive excess of the straight over the high plane is at most this same order. Thus the actual ceiling, which includes every height below both the axial short ceiling and the high plane and never exceeds the former, differs uniformly from the polytope by $O(e^2)$. Below $V$ this uses also the $O(e^2)$ possible shift of the straight intersection. The argument covers any corner rounding with this sandwich. Consequently $d_H(P,K)=O(e^2)$.

For each fixed positive $s$ sufficiently small, $P_{s-O(e^2)}\subset K_s\subset P_{s+O(e^2)}$. The parallel volumes of the bounded convex polytopes have uniformly bounded derivatives on a common compact interval. Comparing at four distinct radii and inverting the fixed Vandermonde matrix transfers the $O(e^2)$ estimate to every coefficient, hence also to both quantities at distance one.

## The split vertex

Denote $\sigma=m+M-2m_0$ and $\eta=e+|m-m_0|+|M-m_0|$. In this section $\Delta$ means increment from zero, retaining terms through first order with error $O(\eta^2)$. The two kink heights have increments $p_0q$ and $2\delta-p_0q$. Their average increment is $\delta$ and their half-difference in absolute value is $j=|\delta-p_0q|$. The corresponding two half-widths at the kinks are $A_0\pm wq$ to this precision. The slant lengths have increments
$$
 -q-(m-m_0),\qquad q-2\delta-(M-m_0).
$$
Averaging and differencing the two squared slant equations yields
$$
\begin{split}
 g(\Delta H-\delta)&=-b\delta-(b-d_*)\sigma/2,\\
 (b-d_*)(M-m)&=2(b+d_*w-p_0g)q+2(g-b)\delta .
\end{split}
$$
In one upper quadrant the increment of the two lower lateral areas is $2A_0\delta$. The increments due to their opposite slopes cancel. For the upper trapezoids the two inner widths, extrapolating each straight to the opposite kink height, change by opposite amounts. Any error on the short interval between kink heights is $O(\eta^2)$. The combined increment of the trapezoids is $[-(2\delta+\sigma)(A_0+m_0)+b\sigma]/2$. The top rectangle contributes $m_0\sigma$. Thus
$$
 \Delta A_K/8=d_*\delta+(b-d_*)\sigma/2+O(\eta^2).
$$

For $H_K$ the Euclidean Schläfli identity cancels all angle variations weighted by lengths. This is applied on either fixed combinatorial side up to the limit at the unsplit vertex. Equivalently, connect the plane data to their limits by linear interpolation of kink heights, widths there and top data, keeping the order of heights fixed. The vanishing edge has bounded angle derivative on either side. The following are the length increments per upper quadrant and their limiting angles.

| Edge | Length increment | Exterior angle |
| --- | --- | --- |
| Low corner through the earlier kink | $\delta-j$ | $\pi/2$ |
| Between kinks | $2j\sec\theta$ | $\pi/2$ |
| Two horizontal kinks together | $-2j\tan\theta$ | $\theta$ |
| Two top edges together | $\sigma$ | $\pi/2-\theta$ |
| Upper corner | $-[b\delta+(b+d_*)\sigma/2]/D-jD/g$ | $E$ |

For the last row the vertical span changes by $\Delta H-\delta-j$ and the sum of the two horizontal spans by $-\sigma-2j\tan\theta$. Differentiate the norm of $(d_*,d_*,g)$ using these increments. Horizontal cuts through $z=0$ are only bookkeeping and contribute no dihedral angle. Summing gives
$$
\begin{split}
 \Delta H_K/8 &= U\delta+W\sigma+C_*j+O(\eta^2),\\
 U &= \pi/2-E/\sqrt{1+t^2},\\
 W &= \pi/2-\theta-(1+t)E/(2\sqrt{1+t^2}),\\
 C_*&=-\pi/2+\pi\sec\theta-P_* E-2\theta\tan\theta,\qquad
 P_*=\sqrt{1+2\tan^2\theta}.
\end{split}
$$

## Signs and consequences

We have $0<U<1.8t^2$ from $E=\pi/2-\arcsin(t^2)$ and $1-(1+t^2)^{-1/2}\le t^2/2$. The function $W$ decreases on this interval since
$$
 W'(t)=-\frac{1-t}{(1+t^2)\sqrt{1-t^2}}
        -\frac{(1-t)E}{2(1+t^2)^{3/2}}<0 .
$$
In particular $W>W(.39)>.24$. Also $C_*(0)=0$ and
$$
 \frac{dC_*}{d\theta}
 =\tan\theta\sec^2\theta
    \left(\pi\cos\theta-2E/P_*-2\theta/\tan\theta\right)<0 .
$$
The two subtracted terms are respectively greater than 2.39 and 1.8. Since $1.8t(1-t)<.43$,
$$
 U-\frac{2tW}{1-t}<0 .
$$
Under the surface area hypothesis, $\Delta A_K+\Delta H_K=o(e)$. Its coefficient of $\sigma$ is positive. Together with the difference equation for $M-m$ this first gives $\eta=O(e)$ by absorption. Eliminating $\sigma$ now gives
$$
 \frac{\Delta\mathcal H}8
 =
 \frac{(U-2tW/(1-t))\delta+C_*|\delta-p_0 q|}
 {1+2W/(b-d_*)}+o(e).
$$
Both displayed coefficients in the numerator are strictly negative and $\delta+|\delta-p_0q|$ dominates a positive multiple of $e$. This proves the claim. The coefficient of $\sigma$ also shows the scalar first-order area equation alone can be solved formally by varying the common part of the two flat lengths.

For R1925 itself $m_0=.42$, $m-m_0=O(q^2)$ and $\delta=q$ near zero. The displayed difference equation gives $\sigma/q\to 2(d_*w+(1-p_0)g)/(b-d_*)>1.90$. Here $d_*>1.339$, $b-d_*>2.80$ and $C_*>-.7$ directly from its formula with $.32<t<.33$. Substitution gives $\mathcal A'(0+)>30$.

## Direct whole-body quadratures

The numerical checks use the core volumes and the two coefficients above. On the clipping sheet the face curvature sum is $-1/2+D_c/(2(R-D_c))$ in the interior angular region, where $D_c$ is the active R1925 minimum of the linear tests. The second term disappears on the endpoint cylinders. This follows by the meridional radius two and inner azimuthal radius $R-D_c$ of the circular parametrization. Planes contribute zero. The producer integrates the graph with factor $1/N_y$ and adds the x wall, top, central slab and dihedral integrals. The moving intersections are sensitive to the height quadrature. These are exploratory values, with no uniform numerical error bound.

* Run 48778419894, job 149960180212, used 35 inclinations in $[0,.67]$, radius cap 2.01 at Gauss orders 12 and 25, then caps 2.34, 2.97 and 9 at order 16. At cap 2.01 and order 25 the sampled areas start at 216.095768, peak at 224.750922 and end at 204.931509. The sampled integrated curvature sums range from 112.71362 to 114.99440. At order 12 the upper value is 115.26342. Artifact 16519664663 contains `core_area.json` with SHA256 `bcc2a7707830f227ac265c8b675384731e2000984dd8c6aacd50964f1d4c692e`.
* Run 48778979354, job 149962111351, varies the two arm parameters at 18 inclinations with 16 trial flats and up to 11 trial turn settings. Of 2271 retained order-nine outputs, the smallest sampled area at $q\simeq .433529$ was 217.44406, while the largest at $.67$ was 204.92203. Artifact 16520425185 contains `shape_locus.json` with SHA256 `361b8beaa0fffbf5324eb7b3d41c7fc4ba801bb3e9982ce42dc2a63dfe390e25`.

The alternate caps and arm choices are diagnostics. They have no automatic R1925 cone certificate. In particular a straight arm can cut into a required low plate outside the certified input. The separation of sampled ranges makes no continuous exclusion claim. The two source manifests [122](../notes/r1937-122.json) and [123](../notes/r1937-123.json) use the R1839 workflow-source loader.
