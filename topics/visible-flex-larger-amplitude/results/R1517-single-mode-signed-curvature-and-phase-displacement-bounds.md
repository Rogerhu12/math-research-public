# R1517 — Signed-curvature compatibility bounds a compact angular Jacobi phase motion

Let a C^2 disk in a closed oriented reference surface be the radial graph S(r,q)=(r e_r(q),f(r)); write t=f'. Take an integer k>=2, nonzero beta, and a regular real displacement
Y=-kB cos(kq)e_r+B sin(kq)e_theta+u cos(kq)e_z.
Use C^2 coefficient functions with B=u=0 on the outer collar and at the center. It suffices that they have compact annular support; regular nonzero cores meeting the center are allowed. Assume the three first-variation equations, equivalently
k B'=t u',  rB'+(k^2-1)B=k t u.
In particular B''=k t'u/r and t u''=t'(k^2u/r-u') for r>0, including t=0, by differentiating the two identities without division. They imply that X_+=S+beta Y and X_-=S-beta Y induce the same full tensor. Assume the closed extensions are oriented immersions and the disk normal on both has the same material orientation. To allow end registration by arbitrary Euclidean motions, assume the extensions have a common exterior positive-K material point with the same orientation sign (for example, an unchanged convex neighborhood). Write D0 for the diameter of either chosen initial endpoint, including its extension.

**Compatibility test.** A strong-C^2 path of immersions with this single fixed metric joining the registered ends preserves the sign of II at each positive-K material point for the continuous orientation. An improper terminal ambient registration changes all such signs simultaneously. The exterior anchor excludes this simultaneous reversal. The test has no quantitative conclusion for a merely approximately preserved metric.

At q=0 choose a=beta u' and W=sqrt((1+t^2)(1+a^2)). The radial and angular tangents are (1-/+t a)e_r+(t+/-a)e_z and r e_theta. Mirror symmetry makes the mixed II coefficient zero. For t nonzero put h=(1+t^2)(k^2 beta u/r-a)/(t(1+a^2)). The two signed physical principal curvatures are
k_r^+/-=t'(1+/-h)/[(1+t^2)W],
k_q^+/-=t(1+a^2)(1-/+h)/(rW).
Indeed the continuous meridian tangent angle is arctan t+/-arctan a and its proper speed is W. The second angular derivative is (-r+/-k(k^2-1)beta B)e_r-/+k^2 beta u e_z. These give the displayed formulas by differentiation and the two Jacobi identities. In particular K=(1-h^2)tt'/[r(1+t^2)^2]. If tt'<0 and |h|>1 the two second forms are definite of opposite sign, so compatibility fails.

**Vertical coefficient.** Pick the last radius r_* achieving the nonzero maximum of |u|, and change the sign of u,B if needed. It is an interior positive maximum. There are radii decreasing to r_* with u u''<0: otherwise on one right neighborhood u>0, u''>=0, and the zero derivative at the maximum makes it nondecreasing there, contrary to the last-maximum choice. There u' tends to zero and k^2u/r-u' has the sign of u. At points with t nonzero, tt'<0 by the undivided identity. The compatibility test requires
|(1+t^2)(k^2 beta u/r-a)|<=|t|(1+a^2).
At points with t=0 the same identity gives t'=0, and hence B'=B''=B=0 there. The two curvatures become +/-beta u''/(1+a^2)^(3/2) and +/-(r a-k^2 beta u)/(r^2 sqrt(1+a^2)). Since u u''<0 and u' tends to 0, both products are positive and the two forms have opposite signs at every sufficiently close such point. Thus these points cannot accumulate at r_* in a compatible pair. Taking the limit of the inequality gives
|beta| max|u| <= r_* |t_*|/[k^2(1+t_*^2)] <= r_*/(2k^2).

**Horizontal coefficient.** Apply the same last-maximum argument to nonzero |B| at r_B; B'=0 there. The second identity implies t_B is nonzero, u'_B=0 and (k^2-1)B=k t_B u. Nearby Bu has the sign of t. On a sequence with B B''<0, the identity B''=k t'u/r consequently gives tt'<0. The same orientation inequality, taken to the limit, gives
k|beta|max|B| <= r_B t_B^2/[(k^2-1)(1+t_B^2)] <= r_B/(k^2-1).

Every radius satisfies D0>=2r. For odd k the two horizontal displacements at antipodal q are identical in world coordinates, leaving a chord with horizontal length 2r. For even k choose q=0 or pi/k so the chosen initial endpoint has horizontal radius r+k|beta B| on this axis; the antipodal point gives twice that radius as horizontal chord. Consequently the vertical pair-displacement bound 2|beta|max|u|/D0 <=1/(2k^2) concerns only the proposed vertical witness, in particular 1/8 at k=2.

For the particular compensated phase motion Rot(-h) (S+beta Y)(r,q+h) the positional change is at most 2|beta|sqrt(k^2B^2+u^2) at each point, since S is rotational and |Y|^2=(k^2B^2+u^2)cos^2(kq)+B^2 sin^2(kq). The same bound covers two such disks with opposite phases and an unchanged circular connecting piece (use the larger componentwise maxima). The identity rigid motion is allowed, so the material amplitude, relative to the initial body, divided by D0 is at most sqrt(1/(k^2-1)^2+1/(4k^4)). For k>=3 it is below .137 and cannot attain .2. This is a restriction on this specific phase trajectory under endpoint compatibility; an arbitrary connecting path can have larger intermediate motion. The calculation leaves the combined horizontal/vertical k=2 mechanism open.

## Exact scope and preserved original

The original 5,055-byte proof (Git blob 9803b627c51bac8e8548e7982492dfeb7b962689) is retained unchanged in notes/R1517-single-mode-signed-curvature-original.txt. The proof uses actual first and second jets of the two polarized endpoints,including the undivided Jacobi identities at t=0. No sampled signs or finite spatial scan establish its conclusion.

The endpoint matching in this theorem is at the given material labels. The exterior positive-K anchor permits arbitrary terminal ambient Euclidean motions,including an attempted reflection,but does not permit an unmentioned material isometry to permute the hypotheses. The approximate-metric case has no sign-preservation conclusion here. The whole-motion displacement estimate applies only to the displayed compensated phase trajectory. A different fixed-g path between the same compatible endpoints may leave that trajectory and may have larger intermediate displacement.

In particular,the k=2 bound of1/8 concerns the vertical pair witness. The combined horizontal and vertical k=2 mechanism is not excluded by this signed-curvature argument. A later radial-Gram estimate for a specified phase movie is a distinct quantitative result. None of these restrictions rules out the nonlinear compact branch of R1511 merely because its first variation has one angular mode: its finite physical positions need not be S+betaY.

The full goal remains open. This is a proof-only result;no scientific numerical budget was run or rerun for its publication.
