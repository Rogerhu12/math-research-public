# A rounded-square cylindrical belt supplies a real moving window for the moderate Smyth poles

Put a vertical cylindrical belt of half-height $.006$ between the $W=.15,h=1.17$ Smyth caps, with its center at the origin. Choose $a=.90$, $d=\beta=.004$ and write its horizontal support function as
$$
 h(\theta)=a+d\int\omega_\beta(t)
     (|\cos(\theta-t)|+|\sin(\theta-t)|)dt .
$$
Here $\omega_\beta$ is the normalized even smooth bump proportional to $\exp[-1/(1-(t/\beta)^2)]$ on $|t|<\beta$, extended by zero. The cross-section is a disk of radius $a$ added to a positively weighted average of rotated squares. Its radius of curvature is at least $a$ everywhere and its perimeter is $2\pi P_0$, where $P_0=a+4d/\pi$. The cylinder is invariant under both vertical mirrors and $Q(x,y,z)=(y,-x,-z)$. Its own two-sided rolling-ball inequalities hold for any radius below $a$ by the convex disk-sum property and extrusion.

On $\beta<\theta<\pi/2-\beta$ this is a true circle of radius $a$, centered at
$$
 c=(d m,d m),\qquad m=\int\omega_\beta(t)\cos t\,dt>\cos\beta.
$$
Its length in the uniform material angle is $a(\pi/2-2\beta)/P_0>1.55400$. Across phase $0\le t\le1$, use material shift $1.53t$, not a full quarter. The exact four hard labels still give
$$
 \delta_{\rm mat}>.88363328-(\pi/2-1.53)>.84283695 .
$$
Indeed the polar rim on each prescribed disk has $P\le1$, and the endpoint displacement bound can deteriorate by at most the change in arclength of those labels under the shorter shift. This remains true under the two equal and opposite vertical translations of the hard caps: the upper/lower centered mean-square four-label certificate uses differences of the two radial positions and drops on a single cap.

## All signed interactions of the three hard components

Every horizontal normal-$\theta$ belt point is within $\sqrt2d$ of $a(\cos\theta,\sin\theta)$ at the same height, and the same estimate holds after any signed offset in the common normal. At the original $H=1.06$, [the directed computation](../results/R938-the-fixed-moderate-smyth-poles-exclude-every-quarter-swapped-mirror-bridge-at-one-part-per-million.md) reused the whole $129^2$ integer grid of each true positive disk. With test radius $.27$, the four squared-distance tests, reported in ordinary distance above $.27$, have lower bounds

| Ball center | Other hard component | Strict clearance |
| --- | --- | ---: |
| Polar point $+.27N$ | Belt | $.0125044$ |
| Belt point $+.27N$ | Polar disk | $.3756899$ |
| Polar point $-.27N$ | Belt | $.3233351$ |
| Belt point $-.27N$ | Polar disk | $.1084509$ |

Both caps follow by the registered $Q$. For a grid point $(x,y,z)$ the nearest horizontal-circle cylinder distance is $[(\sqrt{x^2+y^2}-a)^2+(|z|-.006)_+^2]^{1/2}$. The finite errors for the polar grid, its frame and the nearest material station are subtracted before the comparison. On the outward polar offset the material net cost is multiplied by at most $1+.27(2.34)$; on the inward offset it is at most its original value. The polar-to-belt diameter is below $2.162865$ and the cross inward-center diameter plus $.54$ is below $2.318227$. These strict hard estimates persist for opposite translations of the caps **away from** the belt as far as the diameter allows: every hard cap point and both signed $.27$ cap centers have positive height on the upper cap since its true minimum height exceeds $.303930$, and the belt lies in $|z|\le .006$. The ordinary cross distances therefore increase. A cross cap-to-belt diameter can rise by at most the individual translation, and a cap-to-cap diameter by at most twice that translation. These statements concern the three complete hard pieces. The two missing connecting annuli are not included.

## A fixed material mark for a completed carrier

Assume an embedded sufficiently smooth static sphere with this precise belt and the two registered caps, a common rotational metric or a sequence of static refinements with that same reference, and a uniform strict global tube margin over $D/10$. Require the world symmetries of the hard layout on the entire unmarked body, or independently the volume centroid and its separation from the moving circle center as used below. For uniform refinements assume the belt and cap layouts stay exact on common open neighborhoods, the diameters bounded above by the chosen design, and the tube margin uniform. Under these assumptions the following *single* marking operation works for all times and refinements.

Start at normal angle $\theta_*=.012$. A smooth inward dent on the original circular cylinder, with amplitude $\mu>0$, can be supported in $|\theta-\theta_*|<.002$, $|z|<.002$. For example use the product of the two normalized even compact bumps from the first formula. A material shift $1.53t$ on this open patch is exactly the ambient rotation through $1.53t P_0/a$ about the vertical line through $c$. The entire swept patch stays on the stated circular arc: its initial angles exceed $.004$, and its final largest angle is below $\pi/2-.004$. On the fixed material patch apply this actual rigid motion to the initially dented map. Elsewhere apply the angular reparametrization to the unmarked map. The two definitions coincide on a neighborhood of their seam. The maps vary continuously in $C^2$. On the fixed patch the reference metric is the induced metric of the initial dent; on the complement it is the original rotational reference. Both agree in the open seam. Hence the marking introduces no time-dependent metric defect and does not alter any static same-reference refinement error on the free part.

Choose $\mu$ small enough that the dent stays in the convex hull of the old points on the same circular arc and height: two neighboring points at angles $\theta\pm.004$ give inward sag $a(1-\cos .004)$. The unchanged vertical neighbors at $z\pm .003$ imply every old point to be modified was strictly short of every old diameter pair, by averaging the two squared distances. Thus the diameter is unchanged. The uniform tube margin permits one fixed positive amplitude for all times; one can use the [local near-pair and separated-pair estimate](R938-one-smooth-moving-bump-and-a-uniform-reach-buffer-transfer-a-static-carrier-to-all-refinements.md) since the common open belt has a fixed material buffer on both sides of the swept patch. All four polar markers are unchanged. For $D\le2.80$ their lower bound still exceeds $.3D$.

Finally this is a genuine change of the image modulo $E(3)$. By $Q$ and the vertical mirrors the original enclosed solid has centroid zero. The removed volume $v>0$ is constant. Its horizontal centroid is $c+b(\cos\theta_t,\sin\theta_t)$ for a fixed $b>0$, with vertical coordinate zero and $\theta_t=\theta_*+1.53tP_0/a$. The even dent profile gives $b\ge(a-\mu)\cos(.002)$. The squared distance of its centroid from zero increases by $2b|c|(1-\cos(\pi/4-\theta_*))>0$ between the initial time and the time at which $\theta_t=\pi/4$. The central second volume moment of the remaining body changes by that amount times $Vv/(V-v)$ in absolute value, where $V$ is the original enclosed volume. The two compact boundary images cannot be congruent. Compactness of the relevant rigid registrations gives $\delta_E>0$; the fixed positive volume-moment difference also allows the quantitative Hausdorff conversion in the cited marker argument.

At $H=1.06$ the full two-mirror registered carrier is [excluded at one part per million](../results/R938-the-fixed-moderate-smyth-poles-exclude-every-quarter-swapped-mirror-bridge-at-one-part-per-million.md). The present belt, its genuine rigid-action patch, its mark and its hard cross clearances survive as registered input for a changed polar placement. An admissible pair of connecting annuli and a single refined static rotational metric remain essential to obtaining the full family.
