# The rolling ball consumes the apparent surplus of the terminal polar area

Use the [fifteen-area formulas](R940-the-fifteen-coupled-boundary-areas-share-one-positive-weight-without-a-second-form-derivative-at-the-parabolic-edge.md), including their hypotheses for a supported positive disk. Let the whole body be in the Euclidean ball of radius $H$ at the origin, with an interior tangent ball of radius $r$ at every point. Let $h$ be the **largest** rim height, $\rho$ the centered inradius of the convex hull of the horizontal rim projection, $d$ its height oscillation, $T$ the top of the disk on the axis. Take $0\le h<H$, $d\ge0$, $\rho>0$ and a support lower bound $T-h\ge b>0$. The last bound can be verified without solving for the top: for $S_h>0$ use $b=A_h/S_h$ by comparison with the top. For this prior step the point at height $h$ on the axis is in the rim hull by half-turn symmetry.

Put $P=X_1N_1+X_2N_2$, $n=N_3$, $Z=X_3$, $s=P+(Z-h)n$, $u=H-Z$. We have $P\ge0$ by the two mirrors, $s\ge0$ by support. For $0<\alpha<1$,
$$
 R_1+R_2\le L\big((H-h)S_h-A_h\big),\quad
 L=\max\left\{ {H\over r\rho},\ {1\over r(1-\alpha)},\
 {1+d/b\over H-h},\ {2\sqrt{H/r}\over b\alpha} \right\}.
$$
Indeed $u\ge r(1-n)$ by containment of the inner ball below the highest allowed plane. We show $P\le Lus$ pointwise.

* If $n\le0$, compare with actual rim points to obtain $s\ge\rho\sqrt{1-n^2}$ since their heights do not exceed $h$. But $P\le H\sqrt{1-n^2}$ and $u\ge r$.
* For $0<n<\alpha$, $Z\ge h$ gives $P\le s$ and $u\ge r(1-\alpha)$. If $Z<h$, the support comparison with the top gives $s\ge b n$, and $P\le s+dn$ since the minimum height occurs on the rim. Here $u\ge H-h$.
* For $n\ge\alpha$, $s\ge b\alpha$. Containment in the outer ball gives $|X_{\rm hor}|\le\sqrt{2Hu}$ and rolling gives $|N_{\rm hor}|\le\sqrt{2u/r}$.

Integrate with the **same** nonnegative measure. This bound does not cost any unknown derivative of the cap at the mouth. The degree assumptions used to obtain that measure remain essential.

For the [first positive uncorrected gap](../notes/2026-12-10-the-actual-waist-with-the-prescribed-intercept-difference-crosses-the-first-polar-area-test.md) take $H=1.475$, $r=.295$, $b=1$, $\alpha=.5$, $\rho\ge.5$, $h<.26$ and $d<.02$. The two mirrored intercepts alone give the inscribed diamond with inradius $(1.423049^{-2}+.600154^{-2})^{-1/2}>.55$. The 4096 polygon gives $A_h/S_h>1.19$ and $L\le10$, requiring a gap at least .36775 against .06886 available. This is a numerical diagnosis for this class of completion, not an interval enclosure for the continuum boundary. Under central symmetry of the initial surface the diameter bound implies the outer ball; a general diameter bound with no center does not.
