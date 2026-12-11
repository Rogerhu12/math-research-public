# R1958. Full thick elliptic disks on the same moving sphere as the thick waist

**Proved.** On the actual balanced R1808 sphere, take the entire R1878 disks $|x|\ge16/5$, including their marked rims and poles. In the R1882 closed motion these disks have, uniformly in time,
$$
         \max |\kappa_i|<3.014,\qquad
         {\rm reach}(\text{each closed disk})>1/3.014 .
$$
There is a fixed positive-width R1820 waist ribbon such that, on the union of these three full-metric regions, every ordered pair of distinct points satisfies
$$
   2r\,|n(P)\cdot(Q-P)|<|Q-P|^2,\qquad r=.33143>.1D_0.                 \tag{1}
$$
Here $n$ is either unit surface normal. The two disks together also have closed-set reach greater than $1/3.014$. The ribbon claim uses the surface normals at its cuts. It requires no claim about arbitrary outward conormals of a cut ribbon.

## Strict bound through the pole

Write $\lambda$ for the larger eigenvalue of the positive cap shape with upward unit normal and $S=dn$. In downward height coordinates $y$ this form is $\nabla^2y/\sqrt{1-|dy|^2}$ as a covariant tensor. In the upward height $Z=-y$ this is exactly the convention of R1868. On the north use
$$
          B(x)=3.014-5.6(3.25-x)_+^2 .
$$
Extend the constant value to the pole. We prove the stronger inequality $\lambda<B$ on the compact time-disk product. The boundary maximum starts below $2.414335$ by R1868. This is below $2.914$, so the strict initial comparison in [R1954](R1954-first-contact-on-the-balanced-disk-with-a-shallow-rim-slope.md) applies on the whole disk. The maximum of $\lambda-B$ is continuous in time, since R1878 gives strong spatial $C^2$ continuity and the material disk includes the regular pole chart. If this maximum ever reaches zero, take the earliest such time. The interior calculation of R1954, section 4 of its directed test, excludes all interior points including the constant part and the break of the comparison function.

At the remaining contact $\lambda=3$, the tangential derivative vanishes and $D\lambda/(Dx)\le .56$, with $D$ the inward unit conormal and $Dx>0$. The positive mixed-square bound of R1868 makes its two cases exhaustive. Even the smaller global lower bound gives $D\lambda/(Dx)>1.18820$. Reflection may exchange the cases and cannot weaken this minimum. This contradiction excludes the first equality. Compactness gives a positive uniform gap. The negative cap follows by central inversion with its material identification. Each individual disk now satisfies the hypotheses of the closed-disk graph lemma of R1890, so it has the claimed reach. This step controls chords of arbitrary length including chords ending at the rim.

## Simultaneous placement and slack

In the actual aligned gauge R1864 bounds the northern height from below by $.92226621415$ and the absolute waist height from above by $.005328017884$. The minimum on a cap occurs on its boundary by strict geodesic concavity of the upward height in the northern case. A horizontal change of origin does not affect these bounds. The R1882 correction is constant on each disk, nonnegative on the north and nonpositive on the south, and vanishes on a fixed neighborhood of the waist. Thus the disk separation exceeds $1.844532$ and the disk-to-central-circle separation exceeds $.916938$ throughout this very same closed family. For two closed sets separated by $d$, a point at distance less than $d/2$ from their union cannot have nearest points on both. This proves the reach assertion for the two disks.

For the ribbon, the R1820 upper bounds at the central circle are $3.017$ for the absolute shape norm and $3.017/(1-.004^2)$ for the horizontal projected curvature. Both are strictly less than $1/.33143$. One may therefore use a rolling disk radius strictly between $.33143$ and $(1-.004^2)/3.017$ in its argument. The waist normal is horizontal, and the actual projected central circle is strictly convex. The rolling disk gives strict (1) for distinct central marks. For pairs tending to the same mark, the uniform spatial Taylor estimate bounds the limiting quotient $2|n(P)\cdot(Q-P)|/|Q-P|^2$ by $3.017$, even when the chord is taken through the ribbon. Compactness gives (1) on a single sufficiently narrow fixed ribbon at all times. Each closed disk has (1) by its reach, using approximation from the interior at the rim. Shrink the ribbon so that the remaining cross distances exceed $2r$, which gives (1) for all cross pairs by Cauchy–Schwarz. Finally $D_0<3.31327$ by R1808.

## Freedom for the actual joining problem

In the untranslated gauge one can even move the northern disk vertically **down** by up to $.25$ and the southern disk up by up to $.25$ independently, allowing arbitrary horizontal translations and rotations about vertical axes. The remaining disk-to-circle gap is greater than $.666938>2r$, and the two disks are still separated by more than $1.344532$. This statement concerns the three pieces and their contacts. It does not assert that an arbitrary such placement is compatible with the length of a connecting meridian.

Moreover there is a single positive radius for perturbations of each baseline height trace in $C^{3,\beta}$, for small fixed $\beta>0$, in which these same disk and ordered-pair conclusions hold, with a possibly narrower common ribbon. Use R1886 and its fixed horizontal normalization to obtain actual solutions near the compact path. If no common radius worked, a sequence of perturbations tending to zero and times tending to a limit would contradict continuity of the elliptic solution map at that time, the strict shape gap, strict graph hypotheses or the strict vertical gaps just proved. Constants in the trace count towards the height change when testing separation. The vertical translations described above may be applied after taking a sufficiently small such neighborhood. This gives a free boundary neighborhood for the conormal equation on the physical cap.

The closed motion used in the first assertion retains the R1808 endpoint displacement and volume difference and exact angular metric everywhere. Only the protected pieces have been shown here to have (1) in pairs and the full common metric for all times. The two open intervening annuli still require both missing metric entries and all normal-ball inequalities involving their points.
