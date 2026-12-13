# A long diagonal on the lower wall is too short on both twisting boxes

**Proved.** Keep only **two** marked correspondences from the twelve on the [travelling twist](./R940-a-travelling-twist-on-a-fixed-box-preserves-every-parallel-volume-and-keeps-the-twelve-end-marks.md), or on the [constant-rate shell](./R940-twelve-rigid-end-marks-beat-all-reflections-on-a-twisted-shell.md), including its [two-integral version](./R940-twelve-local-rigid-disks-still-give-both-changes-on-the-equal-integral-twist.md). Use row III with the sign of $x$ equal to the sign of the end $y$. Suppose a closed embedded initial surface of reach at least $.97$ is within Hausdorff distance $d$ of the initial reference. Allow mark errors up to $d$ at each of the two times. Individual rigid transformations of the two configurations are allowed. There is no restriction on the final surface beyond the two final marked positions. If the induced metrics at these two times both lie between $(1-e)g$ and $(1+e)g$ for any one metric $g$, then

| $d$ | travelling twist | either constant-rate initial shell |
| --- | ---: | ---: |
| .0002 | $e>.280$ | $e>.329$ |
| .05 | $e>.193$ | $e>.242$ |
| .1 | $e>.101$ | $e>.149$ |

The charge is already macroscopic before any requirements on the intermediate shapes. It applies also with an exact common upper strip or with the conserved parallel volumes. The initial Hausdorff condition can be weakened to one-sided proximity of just the path below to the actual initial surface.

## Offset path with a cancellation of the end slopes

In the initial core use a path $(Q_{\theta(y)}(x(y),-B),y)$ from $y=-H$ to $H$ with $x(\pm H)=\pm a$. Write
$$
 \lambda=\theta',\qquad V=\lambda x,\qquad W=\sqrt{1+V^2}.
$$
The outward lower normal has transverse part $Q_\theta(0,-1)/W$ and axial part $V/W$. The offset by $b$ is an actual path on the initial shell by the tube proofs. In rotating coordinates its velocity has transverse components $P,VY$ and axial component $Y$, where
$$
 P=x'+\lambda(B+b/W),\qquad Y=1+bV'/W^3 .
$$
At each end follow the rounding along the unit normal arc in the downward and axial directions to the row III mark of slope $\tau$. This arc stays in the end cone since the initial offset direction belongs to the cone and increasing the outward axial slope preserves membership. The two lengths are $b(\arctan\tau\mp\arctan V(\pm H))$ at the positive and negative ends respectively. These join the path to the exact two labels, including when the initial offset points axially inward.

For $Y>0$ we have
$$
        \sqrt{P^2+W^2Y^2}\le WY+\frac{P^2}{2WY},
 \qquad WY=W+b(\arctan V)' .
$$
The integrated derivative cancels both end corrections exactly. Hence the initial intrinsic distance is bounded above by
$$
 L=2b\arctan\tau+\int_{-H}^{H}
                 \left(1+\frac{V^2}{2}+\frac{P^2}{2WY}\right)dy .        \tag{1}
$$
This path follows the twist across the width. A path at fixed $x$ would miss the large cancellation in $P$.

## Prices of the two paths

For the travelling wave take $x=a\sin(cy)$, $c=\pi/(2H)$, $\theta=-(A/c)\sin(cy)$ with $A=.318$, $H=2.9$, $a=1.74$, $b=1.01$, $B=2.26$ and $\tau=.56$. We have
$$
 V=-\tfrac12 Aa\sin(2cy),\qquad Y\ge 1-bAac>.697,\qquad
 P=\lambda\left(B+b/W-ac/A\right).
$$
Here $2.9637<ac/A<2.9638$ and $1\le W<1.038$, so $|P|\le .307|\lambda|$. Averaging the squares on the full interval in (1) gives
$$
 L\le 2b\arctan(.56)+5.8\left(1+\frac{A^2a^2}{16}
                       +\frac{.307^2 A^2}{4\cdot.697}\right)<6.963 .
$$
For either constant-rate initial shell take $x=ay/H$, $a=2.22$, $H=2.54$, $b=1.01$, $B=2.11$, $\lambda=-.19$ and $\tau=.4318$. Then $Y\ge1-b\cdot .19 a/H>.831$, $1\le W<1.086$, $0<P<.299$, so
$$
 L\le 2b\arctan(.4318)+5.08\left(1+\frac{(.19 a)^2}{6}
                          +\frac{.299^2}{2\cdot.831}\right)<6.330 .
$$

With $q$ the **final** positive angle at the positive end, set $m=b/\sqrt{1+\tau^2}$. The final Euclidean distance between these very labels is
$$
          C=2\sqrt{(H+\tau m)^2+
                (a_{\rm end}\cos q+(B_{\rm end}+m)\sin q)^2}.
$$
It exceeds $9.290$ for the wave, using $q=A/c-.01$, and $8.921$ for both other shells with $q=.185H$. In the changing case use $a_{\rm end}>2.244$, $B_{\rm end}>2.08252$ from the two-integral enclosures. For example all rounding inequalities above follow by $3.14159265358<\pi<3.14159265360$, the alternating arctangent series through power 25, sine and cosine through powers 13 and 14 with the next terms as remainders, and outward square-root bounds to $10^{-8}$ by squaring.

## Stability and consequence for the metric

Project the reference path onto the initial surface. Join its reference endpoints to the prescribed actual marks by straight segments **before** projection, adding at most $2d$ in total. The augmented path stays within $d$ of the initial surface. Its projected length is bounded by $(L+2d)R/(R-d)$ with $R=.97$. Indeed if $P_i$ are the two nearest points for $X_i$, the two normal ball inequalities give
$$
       (X_1-X_2)\cdot(P_1-P_2)\ge (1-d/R)|P_1-P_2|^2 .
$$
For the table it even suffices to use the weaker bound $U=(L+4d)R/(R-d)$. On the final image the corresponding material path has length at least $C-2d$. For $e<1$ its length is at most $\sqrt{(1+e)/(1-e)}\,U$ by the two tensor inequalities. Substitution into
$$
            e\ge\frac{(C-2d)^2-U^2}{(C-2d)^2+U^2}
$$
gives the table. Thus an extension retaining these two correspondences must already change the initial lower wall substantially or leave the tube regime. This conclusion imposes no condition on a redesign that moves the two final feet sufficiently.
