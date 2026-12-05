# An analytic waist with 128 angular harmonics gives a moving half-length shoulder and a spatial separation bound

Take $R=117/100$, $d=37/100$, $n=64$, and $m=4^{-n}\binom{2n}{n}$. Define the initial planar radius of curvature in the outer normal angle $\theta$ by
$$
R\rho_0(\theta)=d+(R-d)\frac{\sin^{2n}\theta}{m}.
$$
Set $\beta=.33\tau$ for $0\le\tau\le1$ and take the average of the two planar convex bodies rotated through $\pm\beta$. This is a new analytic input. It removes the narrow smooth cutoffs at the original waist. Its spatial position, material arclength and angular first and second derivatives are available as finite trigonometric polynomials before the Cauchy evolution. The circumference is exactly $2\pi R$ at every time.

**Hard pieces and endpoint motion.** The two actual negative-curvature shoulders extend to arclength $.50$ on the same exact prescribed metric for every $\tau$, with signed normal radius $.36$ and principal curvatures of magnitude below $2.722$. The two nonround spherical-metric polar disks may bend as $h$ increases from $.7896890059432246$ to $.97$ at fixed intrinsic radius and cut. The remaining physical bridge can complete each surface as an embedded $C^2$ sphere inside the diameter budget $D<3.60$. Across the endpoint pair, after any Euclidean rigid registration, the complete image has Hausdorff displacement $>.115$ and the terminal material discrepancy exceeds $1.087$. For the actual free bridges, a common first form and the whole-surface normal tube are still needed. [Polar disk family and global completions](../results/R939-two-oppositely-rotated-supports-widen-the-entire-waist-and-preserve-a-common-negative-shoulder-metric-and-two-visible-endpoint-gaps.md)

The normalized normal-angle density is positive, has mean one, and determines the marked arclength $u(\theta)=\int_0^\theta\rho_\beta$. The waist support $h_0$ is the unique centrally symmetric solution of $h_0+h_0''=R\rho_0$. The finite identity
$$
\frac{\sin^{2n}\theta}{m}
=1+2\sum_{j=1}^n(-1)^j\frac{\binom{2n}{n-j}}{\binom{2n}{n}}\cos(2j\theta)
$$
gives $h_0$ by dividing each nonconstant coefficient by $1-4j^2$. Multiplication of each such coefficient by $\cos(2j\beta)$ gives the actual intermediate support $h_\beta$. The scalar functions $h_\beta$ and $u-\theta$ have no frequencies above 128. Cartesian coordinates $h_\beta n+h_\beta' n'$ have no frequencies above 129. The symmetries fix the four axial marks in the original arclength coordinate.

The long and short axial supports have explicit rational values
$$
 A=d+\frac{R-d}{(2n+1)m^2},\qquad B=d+\frac{R-d}{(2n+1)m}.
$$
Indeed $A$ integrates $R\rho_0\sin\theta$ over the first quadrant and $B$ integrates $R\rho_0\cos\theta$. Integration of the odd power gives $\int_0^{\pi/2}\sin^{2n+1}\theta\,d\theta=1/((2n+1)m)$. Integer comparison of $10^4\binom{128}{64}$ with $702\,4^{64}$ and $706\,4^{64}$ gives $.0702<m<.0706$. In particular $A>1.614$, $.457<B<.459$, and $\max\rho_0<(d+.8/.0702)/1.17<10.06$. The minimum support is $B$. To see this, differentiate the support equation on $[0,\pi/2]$. The function $h_0'$ has zero boundary values and solves $(h_0')''+h_0'=(R\rho_0)'\ge0$. The Dirichlet Green kernel of $-\partial_\theta^2-1$ on this interval is nonnegative. Hence $h_0'\le0$. All rotated averages retain support at least $B$. The outer norm is at most $d+(R-d)\pi/2<1.627$, by the same quadrant integral.

Writing the waist as a disk of radius $d$ plus a centrally symmetric convex remainder shows that the remainder contains the segment of half-length $A-d$ along the long axis. The average of its two rotated copies contains a diamond with axes $(A-d)\cos\beta,(A-d)\sin\beta$. At the final time the centered disk in the complete waist accordingly has radius at least
$$
 d+(A-d)\sin(.33)\cos(.33)>.749 .
$$
The final long-axis support exceeds $d+(A-d)\cos(.33)$ with a possible non-strict inequality sufficient for all bounds here. After the same full material rotation $u\mapsto u+\pi\tau/2$, the two initially short axial points give a terminal discrepancy at least $d+(A-d)\cos(.33)-B>1.087>.3(3.60)$. Short transverse width increases by more than $.62$, using its terminal support lower bound $d+(A-d)\sin(.33)$.

The shoulder proof requires $\min\rho_\beta\ge d/R$, $\max\rho_\beta<10.546$, initial support $>.4395$, and the outer norm bound above. All hold uniformly for this family. Its smooth angular data meet the periodic derivative continuation estimate in the same diagonal Cauchy system. The clock, upper and lower transported characteristic bounds, bounds on $T_z,N_z,e_z$, and four signed-horizontal-offset inequalities from the [half-length shoulder proof](R938-the-larger-marked-shoulder-continues-to-one-half-arclength-with-a-strict-point-three-six-normal-strip.md) therefore apply. No oscillatory mark or exact circular marking interval is needed. On the initial shoulder $|y|<.459+.632(.50)^2/2<.539$. The true disks remain within $|X_h|<.553$. The positive-radius completion can keep the entire initial image inside $|y|<.56$. At $\tau=1$ every direction has supporting half-width at least $\max(.749|n_h|,H|n_z|)$ from just the terminal waist and both true poles. Its least directional value exceeds $.675$ for $H\ge1.58$, which proves the stated whole-image separation. The two endpoint arguments are invariant under arbitrary rigid motions, including reflections.
