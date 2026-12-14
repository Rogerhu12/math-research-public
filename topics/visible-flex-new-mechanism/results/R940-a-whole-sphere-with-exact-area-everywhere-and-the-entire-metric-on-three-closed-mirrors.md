# A whole sphere with exact area everywhere and the entire metric on three closed mirrors

## What holds on the full clock

**Proved by interval arithmetic and smooth registration.** Starting from the [40-span physical family](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md), there is a continuous family of $C^2$ embeddings of one sphere with a fixed smooth comparison metric $h$ such that

* The induced area form agrees with $dA_h$ everywhere and for every time.
* On the union $E$ of the three mirror circles the **full two-dimensional metric tensor** agrees with $h$ everywhere and at every time. This includes all six axial points. In particular the full relative spectral error stays below one ppm on a uniform open neighborhood of these circles.
* The physical initial diameter satisfies $D<2.986623$ and every reach is at least $.298686>.100007D$.
* At one time both $\delta_{\rm mat}>.30014D$ and $\delta_{\rm E}>0$.

The neighborhood width has no positive numerical estimate here. Inside the eight remaining disks, equality of the area forms leaves shear to control. This construction does not give a full-sphere one ppm bound or a sequence refining such a bound at fixed parameters.

The [exact physical mirror calibration](./R940-matching-the-exact-full-tensor-on-the-three-closed-mirrors-by-physical-calibration-and-material-maps.md) alone cannot supply equal areas. The [two-area obstruction](./R940-the-real-area-obstruction-after-three-exact-physical-mirror-lengths-even-with-unrestricted-registration.md) rules it out even under arbitrary registrations. The step below changes the physical images using a fourth scalar while keeping every world point of the mirror curves fixed.

## A smooth change with a flat region at the tight curvature strip

Write $Y_t$ for the physical three-scale calibration before material changes, and $A_t$ for its area. Use
$$
                      A_*=\tfrac12(\max_t A_t+\min_t A_t).
$$
By the [all-time area range](./R940-all-physical-areas-after-exact-mirror-calibration-from-one-integrated-form-per-cell.md), $|A_*-A_t|<.000366$ and $A_t<23.062$. Put $d=.27$, $b(s)=s^2/(s^2+d^2)$. Set
$$
 B_3(s)=b(s),\qquad
 B_1(s)=B_2(s)=\frac{1}{.0002}\int_{.0499}^{.0501} b((|s|-a)_+)\,da .
$$
These functions are even and $C^{2,1}$. For the averaged functions one can differentiate the difference of the two endpoint primitives, since the positive-part version of $b$ is $C^{1,1}$. In particular both horizontal factors vanish on $|s|\le.0499$. For cyclic indices $i,j,k$ define
$$
           U_i(x)=x_i B_j(x_j)B_k(x_k),\qquad
           H_\lambda(x)=x+\lambda U(x),\qquad |\lambda|\le p=.000021 .
$$
These maps commute with the three reflections and horizontal exchange. On any mirror $U$ vanishes identically. Thus no tangential speed on the mirrors changes, even before material adjustments.

### Operator estimates

For every factor $B$,
$$
 0\le B\le1,\quad d|B'|\le1-B,\quad
 d^2(B')^2\le(1-B^2)/2,\quad d^2|B''|\le2.
$$
For $b$ the first derivative squared, multiplied by $d^2$, is $4b(1-b)^3$. The estimate $4b(1-b)^2\le(1+b)/2$ follows for $b\ge5/27$ by the maximum $16/27$ on the left, and for smaller $b$ by monotonicity up to $5/27$ and the value there below $1/2$. The other bounds follow directly by differentiation. They apply almost everywhere to the clipped factors and survive averaging, using convexity of $2d^2(B')^2+B^2$.

Let $V_i=B_jB_k$ and $g=1/(\sqrt2\,d)$. Then
$$
                           |DV_i|\le g,\qquad \|D^2 V_i\|\le 2/d^2 .
$$
For the first inequality use $(1-u^2)v^2+(1-v^2)u^2\le1$ on the unit square. The second follows by bounding absolute row sums, for instance by $[2B_k+(1-B_k)]/d^2$. On $|x|\le1.6$ this gives
$$
             \|DU\|\le\sqrt{3+1.6^2g^2}<4.535,\qquad
             \|D^2U\|\le 2(1.6)/d^2+\sqrt{8/3}\,g<48.18 .               \tag{1}
$$
The first bound uses the Frobenius norm and the disjoint diagonal term in each row. For the second apply the Hessian to a repeated unit vector $v$. The terms $2v_i DV_i(v)$ have squared norm at most $4g^2\sum v_i^2(1-v_i^2)\le8g^2/3$, and the terms $x_iD^2V_i(v,v)$ have norm at most $2|x|/d^2$. The repeated-vector bound gives the bilinear bound by polarization.

Where $|x_2|<.0499$ only the second output of $U$ can be nonzero locally. On this strip we may use
$$
       \|DU\|\le\sqrt{1+.05^2g^2}<1.009,\qquad
       \|D^2U\|\le 2g+.10/d^2<6.62.                                   \tag{2}
$$
Use the exchanged version on the second half.


## Actual verification of the area derivative and strip

Use the [full derivative program](../scripts/r940_the_area_response_with_separate_endpoint_rounding_and_quarter_link_enclosures.py) at 3cad7b475461ec0be54bafe9f6fc80ed9fd5be7b, [run 49275835480](https://github.com/Rogerhu12/math-research-public/actions/runs/49275835480), job 151605663284. The parameters and input displacement archive are those of the 40-span proof. This computation obtains the following bounds for every physical three-scale position:
$$
                   |Y_t|<1.6,\qquad
                   |(Y_t)_2|<.0499 \quad\text{on the critical strip},\qquad
        \left.\frac{d}{d\lambda}\operatorname{area}(H_\lambda Y_t)
                \right|_{\lambda=0} > 17.59.                           \tag{3}
$$
The critical strip consists of the two original material cells $j=4$, $k=19,20$ at links 30 and 31, with the reflected and exchanged versions understood. These are the only exceptions to the previously proved $.29895$ lower bound on focal radius.

On every original panel-span, including all genuine cubic temporal controls, use the position and first derivatives from the same source. Apply the common interval containing all three physical multipliers including the position scale. Use the six radial and four angular Bernstein controls, with the angular tail enclosed as before. Split the radial span in four and the angle in two. Hull the three positions and six derivative components over each resulting rectangle separately for each temporal Bernstein control. Split the temporal control lists twice at the midpoint by de Casteljau interpolation on these intervals and take each quarter-link hull separately. Each such hull contains the pointwise evaluation, since the spatial point is fixed throughout an evaluation of the temporal polynomial. Let $W$ be the cross product of the two derivative columns and write $x$ for the position. For a pointwise nonzero $W$, the first derivative of the area integrand is
$$
 \frac{1}{|W|}\sum_{i,j,k\ {\rm cyclic}}
 \left[(W_j^2+W_k^2)B_jB_k-
 x_i W_i\big(B'_j B_k W_j+B_jB'_k W_k\big)\right].                    \tag{4}
$$
This is the tangential divergence of $U$ times $|W|$. Enclose each horizontal factor using the entire threshold interval. For a fixed threshold $a$, use
$$
 y=(x_i-a)_+-(-x_i-a)_+,\quad
 B=1-d^2/(d^2+y^2),\qquad B'=2d^2 y/(d^2+y^2)^2.
$$
These ranges contain the corresponding uniform averages as well. Use $a=0$ for the vertical factor. A rectangle with an inconclusive lower norm may use the bound $12|W|$ on the absolute derivative by (1) and the position test, independently of the cross-product interval. Sum over the physical domain with the two material units, the angular and radial widths, the correct integrated pole factor and all eight octants. The position scale is already included. The sum for each panel is serialized by its separate lower and upper endpoints, then the 240 panel intervals are added while retaining the quarter-link index.

There are $240\cdot102\cdot71=1\,738\,080$ original space-time cells in this half and $55\,618\,560$ subcell evaluations in (4). No lower norm test was inconclusive. The radius is below $1.573421$ and the strip component is below $.034550$. The 284 separate sums of the derivative intervals all lie inside $(17.59643119,25.04967228)$. The minimum lower end is in quarter-link 0 and the maximum upper end in quarter-link 279, numbering from zero.

| Output | SHA-256 |
|---|---|
| Archive 16749955785 | 47fd8a7ce918d0ed9a5952f1eac25dbe996686872f3c1576935521fe49f89e54 |
| slope-refined.json | e7d3a7ea100022f29247022926631954c51a378bcd41241111d6633bddc09587 |

## Closing the fourth scalar equation continuously

Let $a_t(\lambda)=\operatorname{area}(H_\lambda Y_t)$. The maps are immersions throughout the indicated interval by (1). At a fixed point with orthonormal tangent vectors $e_1,e_2$, put $B=DU$ and
$$
                  Z(\lambda)=(I+\lambda B)e_1\times(I+\lambda B)e_2 .
$$
Then $|Z|\ge(1-pb)^2$, $|Z'|\le2b(1+pb)$ and $|Z''|\le2b^2$ for $b=4.535$. Differentiating the norm gives
$$
        \big|(|Z|)''\big|
          \le2b^2+4b^2(1+pb)^2/(1-pb)^2 <124 .
$$
Integrate on $Y_t$ to get $|a_t''|<2860$. Consequently $a_t'(\lambda)>17.59-2860p>17.529$ and $17.529p>.000366$. Thus for every time there is a unique $\lambda_t\in(-p,p)$ with $a_t(\lambda_t)=A_*$. It is continuous by strict monotonicity and compactness, and obeys the exchange and reversal by uniqueness. The physical family $Z_t=H_{\lambda_t}Y_t$ is continuous in spatial $C^2$.

## Curvature and the full tube

Under a deformation with $\|D(H-I)\|\le pC_1$ and $\|D^2H\|\le pC_2$, a local lower bound $r$ on focal radius transfers to
$$
                \frac{r(1-p C_1)^2}{1+p C_1+r p C_2}.                   \tag{5}
$$
Indeed the normal acceleration of the image of a unit-speed surface geodesic is bounded by $(1+pC_1)/r+pC_2$ and its speed is at least $1-pC_1$. This is a local estimate. The global tube argument follows separately.

The previous diagonal deformation has minimum singular value at least $e^{-.0000332}$ and maximum at most $e^{.0000332}$. It multiplies the focal lower bounds by at least $e^{-3(.0000332)}$. Apply (5) after this linear change.

| Original region | $r$ after diagonal calibration | $C_1$ | $C_2$ | Final focal radius lower bound |
|---|---:|---:|---:|---:|
| Ordinary cells | $.29895 e^{-3(.0000332)}$ | 4.535 | 48.18 | $.298744$ |
| Critical strip | $.298749 e^{-3(.0000332)}$ | 1.009 | 6.62 | $.298687$ |

To exclude global tube collisions use the [one-sided matching and anisotropic flow criterion](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md) for the original physical 142-link family. Before both physical changes, the 40-span sphere lies within $.00014$ of that original, at the same time, with curvature bounded by $1/.298749$. By the signed-distance argument there it can be oriented with each point matched to a nearest old point, and the unit normal difference is at most
$$
     2\sin\left(\tfrac12\arcsin\sqrt{2(.00014)(6.6977)}\right)<.0434 .
$$
In detail the second derivative of old signed distance on any unit-speed geodesic is bounded by $6.6977$. The uniform absolute height bound gives the displayed bound on the sine of the normal angle by integrating along whichever geodesic direction heads toward the nearer extreme. The normal pairing stays nonorthogonal, so its sign is constant on the sphere.

The additional position change from both physical maps is at most $2(e^{.0000332}-1)+1.6p<.000101$, since the original 40-span radii are below two. The ambient differential differs from the identity by at most
$$
              e^{.0000332}-1+4.535p e^{.0000332}<.000129.
$$
The sine of the angle between the new and previous normals is at most this number by projecting the new unit normal onto the old tangent plane. The angle is acute by the invertible straight-line interpolation of the two differential matrices. Thus the added normal difference is less than $.000130$. The combined changes remain inside the $.0054$ position and $.054$ normal window. The criterion at $.298686$ gives embedding and reach at least $.298686$ over the whole interval.

## Initial diameter, displacements and registration

Since $|U_i|\le |x_i|$ componentwise, the initial maximum radius grows by a factor at most $1+p$. The diameter equals twice this radius by central symmetry. Therefore $D<2.986560(1+p)<2.986623$. The six axes and every mirror point are unchanged by the fourth adjustment. The [penultimate gap and final half-chord argument](./R940-matching-the-exact-full-tensor-on-the-three-closed-mirrors-by-physical-calibration-and-material-maps.md#the-physical-diameter-reach-and-two-displacements-after-calibration) still gives marked gain larger than $.896425>.30014D$ throughout the same final range of width $.0000005$. Use the critical values of the **new** initial radial distance in the Sard argument. The two inversion centers are still zero, so positive unmarked displacement holds simultaneously with that gain.

Finally each adjusted family member has the same total area and the three exact mirror lengths. The $C^{2,1}$ spatial regularity of the world map preserves the uniform spatial regularity used in the [area and mirror prescription](./R940-an-exact-area-form-and-the-sharp-transverse-mirror-comparison-by-material-Hamiltonian-flows.md). Apply that result to get a continuous family of equivariant spatial $C^2$ registrations with one common smooth comparison metric, its area form everywhere and its full tensor on $E$. The resulting material maps preserve the marked axis labels. Compactness and continuity give the stated uniform open neighborhood. The [spherical midpoint correction](./R940-exact-spherical-midpoint-corrections-are-dense-with-the-whole-mirror-jet-fixed.md) describes the remaining area-preserving material search with the mirror jets held fixed.