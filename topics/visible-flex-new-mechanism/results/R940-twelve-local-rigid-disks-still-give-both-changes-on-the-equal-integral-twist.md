# Twelve local rigid disks still give both changes on the equal-integral twist

**Proved.** Follow the [equal-area and equal-total-curvature branch](./R940-two-moving-sides-give-a-whole-twist-with-both-integrals-fixed.md) from $r=-.19$ to $r=.185$. The [twelve point comparison](./R940-twelve-rigid-end-marks-beat-all-reflections-on-a-twisted-shell.md) persists in a modified form. There are twelve positive-size **individually rigid** disk neighborhoods of marks. They can be followed throughout the motion, although their relative positions on an end now vary with $a,k$. The diameters at the two specified ends satisfy
$$
          9.799098<D_0<9.799099,\qquad 9.79638<D_1<9.79640 .
$$
The marked displacement is greater than $2.9616$ and the rigid Hausdorff displacement exceeds .00134. Even with Hausdorff and mark errors of at most .0002 at each end,
$$
         D_0<9.8,\qquad \delta_{\rm mat}>.302D_0,\qquad
                            \delta_{\rm E}>.00094 .
$$
The tube conclusion in the previous proof is for the actual shells. An arbitrary small Hausdorff change need not preserve it.

## Following the marks

Keep $H,b$ and the three normal angles **fixed** as in the twelve-mark proof. Use $\tau=.2019$ on row I and $\tau=.4318$ on rows II and III. Replace the base coordinates by $x=sa(r)$ and the depths by the current $-b,-b,-b-k(r)$. The cone conditions are strict since $|r|b\le.1919$ and $|r|a(r)<.426$. In a neighborhood of each point the signed distance of the shell is that of the parallel body of the end rectangle. This follows by projecting to the rectangle and using the strict axial normal inequality as in the [cap proof](./R940-smooth-rotating-end-caps-with-connected-flat-entrances-and-full-reach.md). Locally the rectangle at a corner is just a translated fixed quadrant in its rotating end frame. The widths and depths are uniformly bounded below. Thus a uniformly small open neighborhood of each mark varies only by rotation and translation. The assertion includes the marks on the boundaries between planar, spherical or cylindrical parts of this local parallel body. It also applies to local radial convolutions of the signed distance with one fixed sufficiently small kernel, using marks on the nearby zero level instead. Take disjoint closed subdisks around the marks.

For the symmetric comparison ending at $+.19$ use the original estimate greater than $3.04996$. Relative to this comparison the change of final angle moves each mark by less than .05173. In its own frame the further change of base point is at most
$$
       \sqrt{.024159^2+.027471^2}<.03659
$$
by the two endpoint enclosures. The unchanged offset lengths and angles give no further cost. Thus the lower bound is greater than $3.04996-.05173-.03659=2.96164$.

## Diameter comparison

The [corner formula](./R940-a-rounded-twisted-box-with-true-initial-diameter-and-two-sided-tube.md) applies at the new final end with its own $a,k$. Indeed $2a\tan(.185H)<b+B$, $(.185 k)^2<4$, $\cos(2\cdot.185H)>0$ and
$$
  4a\cos(.185H)\sin(.185H)+(3B+b)\sin^2(.185H)-k\cos^2(.185H)>0 .
$$
Use the certified interval values for $a,k$ at $.185$ and $.89161357<\cos(.185H)<.89161358$, $.45279712<\sin(.185H)<.45279714$ from the alternating series. Substitution in $2b+2\sqrt{H^2+(a\cos(.185H)+B\sin(.185H))^2}$ gives the asserted bounds. The initial data are unchanged. Half the diameter difference is greater than .00134 and is a lower bound under every rigid alignment. Endpoint perturbations cost at most .0004 in either displacement and .0004 in the initial diameter, proving the stated simultaneous margins.
