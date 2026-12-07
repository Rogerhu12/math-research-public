# The larger Enneper disk gives its own macroscopic material witness and accepts two flat receivers

Take $q=23/20$ in the scale-one Enneper disk with material $\zeta=p e^{iu}$. Its exact input, with the chosen outward normal, is
$$
 F_h=\zeta-\bar\zeta^3/3,\qquad F_z=\Re\zeta^2,\qquad
 N=\frac{(-2p\cos u,\,2p\sin u,\,1-p^2)}{1+p^2}.
$$
Its first fundamental form is $(1+p^2)^2(dp^2+p^2du^2)$. Use $F_\tau=R_z(-\tau)F(p,u+\tau)$ through $\tau=\pi/4$. The terminal disk by itself forces material displacement greater than $1.666443295447$ for the full $O(3)$ and translation quotient. The disk keeps the sharp ordinary normal radius $1/2$. Every one of its outward half-radius balls is also separated from every inward half-radius ball. The disk and either one of the two receivers below keep strictly separated hard balls at $r=.49$ over the entire phase interval. A compatible closed surface still requires the full annular bridge, its common metric and its contribution to the initial diameter and whole tube.

## A pose-independent macroscopic witness at the eighth turn

Use nine equally spaced material labels on $p=q$ and put $d=q^3/3$. All trigonometric polynomials of degrees one through eight have their exact circle means on these nine samples. Both nine-point centroids vanish. In horizontal complex coordinates the two configurations have coefficients $(q,-d)$ and $(q,-d e^{-4i\tau})$ at modes $1,-3$. Their height mode is $q^2\cos(2u+2\tau)$ at phase $\tau$. By orthogonality there are no mixed height-horizontal terms. The horizontal cross covariance is one half of $q^2 I+d^2 R_{\pm4\tau}$, with the sign depending only on the order of the two configurations, and the vertical covariance is $q^4\cos(2\tau)/2$. The maximum of the mean dot product under all orthogonal alignments is the nuclear norm of this cross covariance; it includes the orientation-reversing case. At $\pi/4$ the horizontal contribution is $q^2-d^2$ and the vertical one is zero. Therefore the least root-mean-square displacement of the nine labels, after optimizing also over translations, is
$$
 \sqrt{4d^2+q^4}=q^2\sqrt{1+4q^2/9}>1.666443295447 .
$$
The supremum displacement is at least this root mean square. Applying any single rigid motion to the entire hard disk at either time leaves the lower bound unchanged. At the required normal radius $.49$, any full completion with $D_0\le4.9$ has a strict material margin exceeding $.19644$. This differs from the endpoint $\pi/2$ at which a horizontal reflection aligns the labels on one disk. By continuity, an open phase interval immediately below $\pi/4$ retains the required strict margin.

## Opposite focal balls on the entire disk

Use the real two-point change $\zeta_{\mp}=e^{i\phi}(a\mp h+i b)$ with $h>0$ and set $X=a^2,\ Y=b^2,\ Z=h^2,\ U=1+X+Y$. Both original parameters in the disk imply $X+Y+Z\le529/400$. Write
$$
 P=(U+Z)^2-4XZ,\qquad Q=(3U-Z)^2+12XZ,\qquad K=4h^2/3 .
$$
The previously derived exact difference of the squared inward/outward center separation from one, multiplied by $P/(4h^2)$, is
$$
 M+C\cos(2\phi)+E\sin(2\phi)+PK\sin^2(2\phi)
$$
with $M=PQ/9-1$, $C=-8ah(U-Z)/3$, $E=-8hb(U+Z)/3$. Completing the square in $\sin(2\phi)$ gives the lower bound $M-|C|-E^2/(4PK)$. Since $2|ah|\le X+Z$, it suffices to prove both degree-six polynomials
$$
 P(PQ-9)-12Y(U+Z)^2\ \pm\ 12P(X+Z)(U-Z)
$$
nonnegative. This retains the positive phase-square term which was unnecessary for the smaller disk. On the simplex of side $529/400$ the degree-six Bernstein basis has 84 terms. With common denominator $400^6\,6!=2949120000000000000$ all 168 numerators are nonnegative. The plus polynomial has just the origin index zero and minimum positive numerator $15600844800000000000$. The minus polynomial also has the first $Z$ index zero and minimum positive numerator $3438686208000000000$. At every simplex point with $Z>0$ at least the coefficient for a nonzero pure $Z$ monomial of Bernstein index two or greater is active, or the pure $Z$ degree-six coefficient if the barycentric origin weight is zero and all other coordinate weights vanish. More directly, the Bernstein basis coefficient for six copies of $Z$ is positive and its weight is strictly positive for any $Z>0$. Hence distinct ordered feet give strict separation. At equal feet the balls are tangent. This proof includes both assignments of the two signs by reversing the ordered feet. All smaller signed balls are contained in the half-radius ones. The earlier result through $p\le\sqrt{2}$ supplies the ordinary point-to-ball inequality and the complete open normal strip. [Original exact two-point identity](R940-all-opposite-half-radius-balls-on-the-complete-Enneper-hard-disk-are-separated-by-399-exact-simplex-coefficients.md) · [Ordinary focal tube](R940-the-entire-Enneper-disk-keeps-the-sharp-focal-normal-strip-through-the-optimal-parameter-radius-square-root-two.md)

## Initial convex hull of the hard interior balls

Set $r=.49$. For $v=\cos 2u$,
$$
 |F\pm rN|^2=
 (p+p^3/3)^2+r^2-\tfrac13p^4v^2
 \mp2r\,\frac{p^2(1+p^2/3)}{1+p^2}v .
$$
The maximum over $v\in\mathbb R$ at $p>0$ is at most $(p+p^3/3)^2+r^2+3r^2[(1+p^2/3)/(1+p^2)]^2$. At $p=0$ the conclusion follows directly. For $p\le1$ this is at most $(4/3)^2+4r^2$. For $1\le p\le q$ it is at most $(q+q^3/3)^2+7r^2/3$. Taking twice the square root of the larger bound and adding $2r$ gives an upper diameter $4.616341156574$ for the convex hull of all hard interior balls. The bound even works if both signs are included on the disk.

For a flat receiver take the horizontal radial interval $[a,b]$ at world height $H$ and outward normal $e_z$. For $i\in\{-1,0,1\}$ the disk point or signed center $F+irN$ has
$$
 \rho_i^2=\left[(p-p^3/3)v-\frac{2irp}{1+p^2}\right]^2
 +(p+p^3/3)^2(1-v^2),\qquad
 z_i=p^2v+ir\frac{1-p^2}{1+p^2}.
$$
The least distance to the receiver's $j$-center set is exactly the hypotenuse with legs $\operatorname{dist}(\rho_i,[a,b])$ and $z_i-H-jr$. The tests include ordinary comparisons in both directions and for both signs, both opposite-center orders, and the bare-point pair. Subtract $(|i|+|j|)r$; the tests with $i=j=\pm1$ are omitted because the interior balls on the same side may overlap. The all-phase formula follows because the receiver is a complete concentric radial interval. For the diameter use only the actual inward centers $i=j=-1$, with opposite horizontal rays, to obtain $\sqrt{(\rho_{-1}+b)^2+(z_{-1}-H+r)^2}+2r$. The receiver's own inward diameter is $2b+2r$. The diameter of a convex hull equals the supremum of the distances in the original union.

| Receiver | $[a,b]$ | $H$ | Full cross clearance lower bound | Inward hull diameter upper bound | Directed boxes, accepted leaves |
|---|---|---:|---:|---:|---:|
| Flat disk | $[0,.95]$ | 2.8 | .066889635296 | 4.849366582597 | 121, 61 |
| Flat annulus | $[1.60,1.62]$ | 2.30 | .025077692927 | 4.899603012574 | 249, 125 |

The two rows are alternative receivers. Each bound uses integer interval arithmetic with denominator $10^{12}$, directed integer square roots and a complete binary subdivision of $[0,q]\times[-1,1]$. There were no unresolved boxes. The constants refer to the actual closed hard sets; bridge centers may increase the diameter.

## Orientation and identifying the receiver

The donor starts with increasing $p$, positive angular winding and orientation $+N$. At the annular alternative the collar can continue with increasing planar radius and positive winding, giving the same outward normal $+e_z$ and a material collar fixed under the dephased action. A static complementary cap beyond that annulus would still have to be built.

For the entire flat disk, a final meridian running toward its center has decreasing radius. To have the chosen outward normal $+e_z$ one must give this end negative angular winding. Its tangents are $-e_\rho$ and $-\rho e_\theta$. The world-time action then moves this cap by $R_z(-2\tau)$ as a rigid component. The free connector has to accommodate this change of projected winding; matching the endpoint metric entries alone does not do that.

In the full-disk row one can install three fixed, noncollinear intrinsic marks on the interior of the receiver, transported by this same rigid motion. For example use three disjoint $z$-bumps of radius $.10$ and height $10^{-5}$ with shape $(1-s^2/.10^2)_+^4$ and horizontal centers $(0,0),(.45,0),(.10,.50)$. The height change is at most $10^{-5}$, the slope at most $.0008$, and a conservative Hessian bound is $.056$. The positions of the signed $.49$-centers move by less than $.0008$, so the recorded disk-row margins remain strict. The bump plane extended by zero is a complete graph. Its tangent-plane Taylor bound with the Hessian norm $.056$ clears both ordinary $.49$ balls. Each open tangent ball lies wholly on its own side of the complete graph, so the opposite balls are disjoint also. The bumps match the outer open flat collar in both jets.

Each bump center has a locally unique Gaussian-curvature value in a small intrinsic ball about itself: its radial graph formula $K=h'h''/[s(1+h'^2)^2]$ has a strict negative derivative with respect to $s^2$ at zero. The Enneper center similarly has locally unique value $-4$. In a compact common metric the isometric images of each such material center are finite, since every image retains the same uniform isolation radius. Therefore any congruence to the initial complete surface must send the three noncollinear receiver centers to one of finitely many target triples. After applying the inverse receiver motion to all current world data, this leaves finitely many relative Euclidean motions. The Enneper pole has finitely many target points too. In those receiver-fixed coordinates the physical Enneper patch rotates by $R_z(\tau)$, so its unordered pair of distinct unoriented principal lines at the pole varies nontrivially. Only finitely many phases can match the finite possibilities. At all other phases near $\pi/4$ the strict nine-label material inequality and positive unmarked Hausdorff quotient hold simultaneously for any exact completion keeping these actual hard motions. The quotient is positive for two noncongruent compact images because a sequence of rigid registrations with Hausdorff error tending to zero has bounded translations and a convergent subsequence. This is an existence implication for a prospective closed common-metric family with the stipulated hard pieces, diameter and whole tube.

[Exact integer kernel](../scripts/r940_certify_the_larger_quarter_phase_enneper_disk_its_two_flat_receivers_and_all_opposite_focal_balls.cjs) · [Frozen input and complete output bounds](../computations/r940-larger-enneper-receivers-20261207.json). Native run **47739840256**, job **146368276803**, completed successfully. Artifact **16025372531**, 561 bytes, SHA-256 **f3f0d4a2703be9031fb5708210351d8949f0fcd9241f48326b08f971ed1a8dc7**.

## A positively wound lower polar disk

The $H=-2.50$ polar configuration below has since been excluded for every permitted diameter-scaled radius and every prospective common metric. Two forced short geodesic segments produce the obstruction. The directed component estimates here remain valid and apply to the stored hard sets. [Full two-end exclusion](R940-two-short-initial-geodesics-rule-out-every-completion-of-the-large-enneper-and-original-lower-disk-at-the-required-diameter-scaled-radius.md)

Use the same complete donor with the same outward normal and put the full disk $0\leq \rho\leq1/4$ at $H=-5/2$, with outward normal $-e_z$. Its inward centers are above the plane. An incoming meridian has $X_s=-e_\rho$ and the positive circumferential derivative is $X_u=\rho e_\theta$. Thus the cross product agrees with the assigned outward normal. The material action $R_z(-\tau)X(s,u+\tau)$ fixes this flat receiver pointwise. Its interior supplies the lower pole of the prospective sphere.

The exact lower-receiver calculation used 55 nodes and 28 accepted leaves, with zero unresolved boxes. It encloses the bare separation, both ordinary ball orders for both signs and both opposite-center orders over every radius and angle of the donor and receiver. After subtracting the relevant radii, every directed cross clearance is at least $.071681144386$. The full convex hull of their inward radius-$.49$ balls has diameter at most $4.697641801116$. The separate receiver diameter bound is $1.48$, and the donor-only bound remains $4.616341156574$. These estimates apply throughout the motion because the receiver is axially symmetric as a hard set. The free shoulder still contributes its own centers to the final diameter.

For an explicit fixed unmarked reference in this third configuration, place the three bumps described above at $(-.09,0),(.08,.02),(0,.11)$ with individual radius $.03$ and height $10^{-5}$. Each bump and its derivatives of orders one and two vanish along its rim. The global graph Hessian norm is at most $56(10^{-5})/.03^2<.623$, and the slope norm is below $.00267$. The signed centers displace by less than $.002$ from their corresponding centers on the unperturbed disk. The graph Taylor bound and separation of the two sides of the complete graph therefore give the receiver's own ordinary and opposite-ball inequalities, and the directed donor–receiver estimates retain strictly positive margins. The three fixed material centers are noncollinear and individually isolated in intrinsic curvature level sets, as shown above. At the fixed Enneper pole the spatial principal lines rotate through $-\tau$ in these stationary receiver coordinates. The same finite-registration proof applies, with simultaneous positive unmarked separation and the nine-point marked bound for a phase sufficiently close to $\pi/4$, conditional on a complete common-metric extension having the required whole-body diameter and tube.

The orientation also imposes a useful width cost when a radial metric carries the transition. In orthogonal unit Fermi coordinates let $L$ denote the actual arc length of the connector meridian from the high donor point $u=0$ to the receiving rim. The tangent at the donor makes angle $\alpha=\arccos(-2q/(1+q^2))$ with $-e_z$. The receiving tangent is horizontal, making angle $\pi/2$ with the same direction. Increasing the common angular coordinate by a radial phase removes a radial mean shear and gives the same normal geodesic directions at the hard circles. Under the radius-$.49$ tube constraint each unit-speed geodesic has space curvature at most $1/.49$. Over its initial $.49\alpha$ units of arc its height-progress deficit relative to vertical descent is at least $.49(\alpha-\sin\alpha)$. The final deficit is at least $.49(\pi/2-1)$. The two payment intervals are disjoint since the bare height change is $2.5+q^2> .49(\alpha+\pi/2)$. Consequently
$$
L\ \geq\ 2.5+q^2+.49\left(\arccos\frac{-2q}{1+q^2}
-\frac{|1-q^2|}{1+q^2}+\frac{\pi}{2}-1\right)>5.50526821 .
$$
This bound concerns the geodesic width of this radial-metric construction. A printed interpolation-parameter length is not itself a physical geodesic length.

[Lower polar disk integer kernel](../scripts/r940_certify_the_larger_quarter_phase_enneper_disk_its_two_flat_receivers_and_all_opposite_focal_balls.cjs) · [Frozen third input and output](../computations/r940-larger-enneper-receivers-20261207.json). Native run **47740801555**, job **146371294531**, completed successfully. Artifact **16025058341**, 327 bytes, SHA-256 **4b12f8380c41fd1ef3bd315bff80db4d91cd659a54fe44367a3e7ebda42d1b33**.

### A shorter hard window that cannot preserve one metric

For comparison put the flat receiver at $H=-1.80$ with radius $.12$ and the same downward outward normal. The same integer kernel, with exact arguments $\mathrm{certifyReceiver}(\text{shorter},0,12/100,-180/100,30/1000,454/100,-1)$, accepted all 107 leaves in 213 visited boxes. Its six signed cross clearances are at least $.030021134436$, and the cross part of the inward hull diameter is at most $4.483198821217$. The donor alone has the stated $4.616341156574$ upper bound.

Nevertheless **every closed completion with the stipulated motion, reach and one common metric fails**, including the stipulated one-part-per-million uniform metric tolerance. Put $r=D_0/10$. The center's principal curvatures have magnitude $2$, hence $r\le 1/2$. At opposite donor labels $u=\pi/4,5\pi/4$ write $b=q+q^3/3$. The horizontal positions have radius $b$ and their horizontal normal corrections are perpendicular to those positions. Thus the separation between the two inward $r$-ball centers is at least $2b$, independently of the global sign of the donor normal. Both balls lie in the bounded solid and its convex hull. Hence $10r\ge 2b+2r$, or $r\ge b/4>.414$.

Choose the fixed labels $p=(q,\pi/2)$ on the donor and $y=(0,.12,-1.80)$ on the receiver. Their initial Euclidean separation is
$$
c=\sqrt{(q-q^3/3-.12)^2+(1.80-q^2)^2}<.71<2r.
$$
At $\tau=\pi/4$ the same donor label has height zero, whence the same pair's Euclidean separation is at least $1.80$. The initial closed surface of reach at least $r$ has intrinsic distance at most $2r\arcsin(c/(2r))<\pi r$ between these two material labels. The ratio between final and initial intrinsic lengths is at most $\sqrt{(1+10^{-6})/(1-10^{-6})}$ under the allowed two-sided comparison to one metric. Its product with $\pi r$ is less than $1.571$, a contradiction. This argument uses neither a radial-metric assumption nor symmetry of the free connector. For the certified lower pole at $H=-2.50$ all donor–receiver chords, with every $p,u$ and receiver point and at every phase, are at least $2.50-q^2=1.1775>.98$ by vertical separation alone. The complete lower-pole window therefore passes this particular short-chord test.

The closed-set metric distortion estimate used here is Theorem 1 and Lemma 3 of Boissonnat, Lieutier and Wintraecken, *The reach, metric distortion, geodesic convexity and the variation of tangent spaces* (2019). [Primary source](https://doi.org/10.1007/s41468-019-00029-8).
