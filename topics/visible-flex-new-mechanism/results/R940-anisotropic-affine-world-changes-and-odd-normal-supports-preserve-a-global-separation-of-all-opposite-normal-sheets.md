# Affine physical changes and odd Gauss supports on an embedded surface

Let $X:M\to\mathbb R^3$ be a compact connected embedded oriented surface without boundary, of reach at least $R>0$. Use the outward unit normal $n$ and shape operator $S=-dn\,(dX)^{-1}$ in the world tangent plane. For a sufficiently regular odd function $h:S^2\to\mathbb R$ set
$$
b(n)=h(n)n+\nabla_{S^2}h(n),\qquad C=\nabla^2_{S^2}h+hI,\qquad Y=X+b(n).
$$
The map $b$ is even and $db=C$ on the tangent plane. Thus $dY=(I-CS)dX$. The regularity required below is $C^2$ for the resulting embedded surfaces. A $C^3$ regular parametrization of $X$ and smooth $h$ suffice. A subsequent $C^2$ change of material chart preserves that regularity.

**Opposite normal separation.** For any two points with $n_p=-n_q$, $|X_p-X_q|\ge2R$. Otherwise the reach chord-arc comparison gives a shortest geodesic of length at most $2R\arcsin(|X_p-X_q|/(2R))<\pi R$. Its Gauss image has length at most that length divided by $R$. Antipodal endpoints on the unit sphere need length at least $\pi$. This conclusion covers every pair of opposite normals, including those for which the chord has a tangential component.

For a compact embedded $C^2$ hypersurface let $r_f=1/\sup|S|$, and $d_a$ be the least chord length between points with opposite outward normals. Then its reach equals $\min(r_f,d_a/2)$. The separation just proved and the focal bound give the upper inequality. For the converse, if the reach $s$ is strictly below $r_f$, the normal exponential has no singularity at $s$. Compactness gives two distinct nearest feet at its first cut: a convergent pair of coinciding feet would contradict local invertibility at the limiting foot. Their signed distances have the same sign, by the separation into the bounded component and its exterior. At the common offset point the two sheets must be tangent. A transverse intersection of the two sheets persists for a slightly smaller signed distance by the implicit function theorem, contradicting injectivity in the open reach tube. A common normal of the same direction would force identical feet. The two base normals are opposite and the chord has length $2s$.

Take any invertible affine linear part $A$ with positive determinant. For an embedded, regularly oriented $Y$ with preserved normal $n$, the normals of $AY$ are $A^{-T}n/|A^{-T}n|$. Thus its opposite normals correspond precisely to those of $X$, and for all such pairs
$$
 |A(Y_p-Y_q)|=|A(X_p-X_q)|\ge2\sigma_{\min}(A)R.
$$
Consequently $\operatorname{reach}(AY)\ge\min(r_f(AY),\sigma_{\min}(A)R)$. The bound holds for every condition number. In particular, an expansion in just one spatial direction does not lose the old nonlocal lower bound. The final focal radius must be paid on the changed surface. The same proof works when the support is applied after $A$, using the normals of $AX$ as its argument.

**A linear sufficient condition for the local radii.** Write $S=S_+-S_-$ for its two positive semidefinite spectral parts. For a given $r>0$, impose
$$
 I-rS_+-S_+^{1/2}CS_+^{1/2}\succeq0,\qquad
 I-rS_-+S_-^{1/2}CS_-^{1/2}\succeq0.
$$
On a strictly elliptic region these are the exact signed principal-radius conditions. Where $S$ is invertible the new inverse shape operator on the same world plane is $S^{-1}-C$. On a saddle, testing its Rayleigh quotient on the old positive line and old negative line gives one eigenvalue at least $r$ and one at most $-r$. In rank one the only nonzero new curvature is $k/(1-k C_{11})$, with the first unit vector the old curved direction. Rank zero is immediate. These same arguments show $I-aCS$ is nonsingular for $0\le a\le1$: at $a=0$ the signed radii have their original strict signs, and at $a=1$ each of the two old sign subspaces has the corresponding strict sign. All surfaces $X+a b(n)$ are immersed, with the original normal and consistent orientation. They are embedded. At a first self-identification away from the diagonal the two sheets must be tangent, since a transverse crossing persists for smaller $a$. The normals agree up to sign, giving equal displacements and hence equality of the original points. The diagonal is excluded by uniform local invertibility of the immersions on the compact parameter set. Diameter also remains exactly the same, since the diameter endpoints have opposite normals, and all their candidate chord vectors are preserved in both directions. If the support follows an affine map, apply the linear windows to the actual operator of $AX$ and still use the nonlocal bound from $X$.

**Area on a torus.** A support preserving the normal also preserves the signed measure $n^*d\omega=K\,dA$ in the original material labels. In particular an unchanged Gauss map cannot correct an unequal total positive curvature between phases. An anisotropic $A$ genuinely changes the Gauss map. For a torus the exact area after the support, on the branch just proved immersed, satisfies
$$
 |Y|=|X|-2\int_M H h(n)\,dA,\qquad H=\tfrac12\operatorname{tr}S .
$$
Indeed $\det(I-CS)=1-\operatorname{tr}(CS)+\det C\,K$. The last integral is $\deg(n)\int_{S^2}\det C\,d\omega=0$. The linear integral is the first variation of area, in which the tangential divergence integrates to zero. Applied on $AX$ this gives an affine equation in $h$ with a genuine area budget for an affine stretch. Feasibility of that equation with all curvature windows, the marked periods and the complete single metric is an additional physical condition.

The physical target for the pending application is the first induced metric on the [verified 332-slab torus](R940-a-four-parameter-area-differential-and-an-adaptive-initial-diameter-bound-close-the-entire-period-informed-torus-tube.md). All support coefficients belong to one changed family. Its curvature tests, tensor error and marked-motion bounds have to use that same family.
The [closed-sphere support cone](R940-a-global-support-function-on-the-normal-sphere-yields-an-affine-inner-cone-for-both-focal-signs-and-the-flow-support.md) gives a different focal and positive-flow test. [Odd initial width control](R940-odd_initial_width_control_and_anisotropic_terminal_radius_repair_give_two_different_contact_outcomes.md) gives the width identity. The opposite-normal chord argument here applies to a closed embedded surface of arbitrary genus and includes affine maps of arbitrary condition number.
