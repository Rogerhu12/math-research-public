# The two normal boundary maps of the common-conformal-class broad torus

**Status: proved for the complete physical movie, including both signs of the normal tube.** Let $F_h=\Gamma_h+E_hv$ be the closed broad torus of [R1607](R1607-two-macroscopic-quarter-screw-torus-families.md), and set $Y_{h,u}=F_h+u\Gamma_h$. The [R1640 family](R1640-one-marked-conformal-class-for-the-whole-broad-torus-motion.md) is a positive uniform scale $\lambda(h)$ times $Y_{h,u(h)}$. Its initial surface is unchanged. The [R1646 enclosure](R1646-a-narrow-speed-and-area-enclosure-for-the-common-conformal-motion.md) gives
$$
 .1h-.006\le u(h)\le .1h+.0045,\qquad\lambda(h)>.9979.
$$
The initial diameter is $D_0<2.974994683792$ by R1625.

## First loss of embedding for a compact closed immersion

Let $M$ be a connected closed oriented surface. Let $L_p:M\to\mathbb R^3$ be immersions continuous in spatial $C^1$ along a parameter path starting from an embedding. At the first loss of embedding there are two inverse images of the same point with opposite oriented normals.

Indeed, embeddings form an open set in this topology. Uniform local immersion charts near any limit parameter exclude inverse images meeting on the material diagonal. Compactness gives an actual multiple point at the first loss. Its fiber is finite. Any transverse crossing would persist for smaller parameters. All sheets through that point therefore have the same tangent plane. If all their oriented normals agree, a sufficiently short segment through the point in their direction meets each sheet once with the same sign, and misses the compact complement of those charts. These intersections and signs persist for earlier nearby embeddings. The winding number of an oriented embedded closed connected surface is zero outside and takes just one value $+1$ or $-1$ inside. Its change across the segment has absolute value at most one, contradicting at least two same-sign crossings.

Use $T=\operatorname{binary64}(.29814)$ and $C=\operatorname{binary64}(3.354)$. Suppose on the whole parameter strip both principal curvatures of $Y$ have magnitude below $C$ and for each fixed sign separately no pair has
$$
Y(p)+tN(p)=Y(p')+tN(p'),\qquad N(p)=-N(p'),\qquad t=+T\text{ or }-T.
$$
Because $CT<.99997$, the two maps $Y\pm TN$ are immersions with oriented normal $N$. At $(h,u)=(0,0)$ both are embeddings by [R1625](R1625-the-full-broad-quarter-screw-torus-has-a-uniform-two-sided-reach.md). The strip is convex. The first-loss result on paths from that initial point makes both boundaries embeddings throughout. Each retains its original interior winding convention; these conventions agree initially.

The differential of the normal map $(p,t)\mapsto Y(p)+tN(p)$ is nonsingular for $|t|\le T$. At a point off both boundary images, the count of its preimages for $|t|<T$ is the oriented winding difference of the positive and negative layers, with product orientation. All preimages have the same positive local degree. Because the two inside windings have the same sign, this difference has absolute value at most one. Two interior preimages lying over a boundary image would persist over nearby points off the boundary images, contradicting the same count. The open tube is one-to-one, including the middle surface. Nearest points exist by compactness and minimizing chords are normal. Thus under the two stated conditions
$$
\operatorname{reach}(\lambda Y)\ge\lambda T>.29751>.1D_0 .
$$

## The actual changed physical jets

At fixed $h,u$ the speed correction is constant over the material surface. In its true Frenet frame $Y_q=(1+u)e_1+v_q+\Omega v$. The second longitudinal derivative is $F_{qq}+u\kappa e_2$ in that frame, and $Y_r,Y_{rr},Y_{rq}$ are unchanged. Differentiating the changed first derivative in the moving frame adds $u\kappa e_2$ once. With $Z=Y_r\times Y_q$, the focal tests are positive definiteness of both matrices
$$
C\,|Z|\,(Y_i\cdot Y_j)_{ij}\ \pm\ (Z\cdot Y_{ij})_{ij}.
$$
They use outward radial integration over both complete half-meridians. Every accepted box carries its continuous parameter range, including the applicable speed range.

The contact tests use positions $(1+u)g+Ev$ in the original uncentered spatial frame. The translational part of each relative quarter motion is also multiplied by $1+u$. On an ordered pair of material cells compare $(Y+tN,N,Y+2tN,Y)$ on the first side with $(Y'+tN',-N',Y',Y'+2tN')$ on the second. An opposite-normal collision implies equality of all twelve components. The additional linear projections used in the outward integer interval trees therefore give valid exclusions. Each endpoint sign, each relative quarter, both angular variables and every ordered radial pair enter this test. The material reflection accompanying the improper quarter preserves the chosen geometric normal. Near-diagonal pairs are included.

## Complete interval coverage

The first native certificate partition uses 32 focal and 32 contact words. Its full first passes and their refinements prove both signs of every focal box in 30 words and of every contact box in 31 words. The three partly covered words retain their exact dyadic complement. A second native calculation starts from those original complements, verified against the byte length and SHA-256 of each original archive. Its 27 disjoint index classes partition those complements. It certifies

| Initial word | Original cells still open | New disjoint classes | Cells verified after subdivision | Cells still open |
| --- | ---: | ---: | ---: | ---: |
| Focal 1 | 3,059 | 8 | 3,218 | 0 |
| Focal 3 | 4,951 | 12 | 5,392 | 0 |
| Contact 3 | 3,152 | 7 | 12,332 | 0 |

Here a focal cell covers an interval of time, normalized longitude and speed fraction, and the entire continuous material meridian by interval integration. A contact cell also includes the second angular interval, both continuous meridians, and the indicated relative quarter and offset sign. Each accepted parent or child covers a closed rectangle. Bisection is at the dyadic midpoint in a single active variable, retaining both halves. The continuation verifies for each class the equality of the input volume and the sum of accepted and outstanding volumes as exact integers in units of $2^{-144}$. The outstanding cell lists are all empty. Thus the interval tests above hold throughout the strip, including all shared boundaries.

Combining the first-loss and degree arguments with the parameter enclosure proves the whole-time two-sided reach bound on the same area-normalized family that realizes the $>.411D_0$ marked displacement and $>.0186D_0$ image separation. It also proves unscaled reach at least $T$ on the *entire* indicated two-parameter strip. The [certificate record](../notes/2026-12-10-r1644-full-conformal-torus-normal-tube.md) identifies the original programs, budgets, per-job archives and checkable continuation parameters.

All certificate and diagnostic inputs refer to the physical center-corrected torus, independently of the harmonic registration. The area, marked conformal class and displacement conclusions are those of R1640. The full common metric remains a separate condition.
