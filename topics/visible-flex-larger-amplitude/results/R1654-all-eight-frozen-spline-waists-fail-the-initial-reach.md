# R1654. All eight frozen spline waists fail the initial reach

Use the frozen inputs of [R1643](R1643-the-deep-polar-caps-constrain-the-diameter-of-every-redesigned-waist.md), with the physical initial band and two actual initial polar disks. Words 2, 3, 4, 5 and 7 were already excluded by the initial curvature and a true cap diameter. We now exclude the three other initial shapes independently of registration, later temporal choices and all metric solves. Two of them are excluded even if the caps are changed while keeping just the tested part of the initial band and its centrally opposite points.

For each word the [pointwise enclosures](../notes/2026-12-10-r1654-fixed-point-tests-on-the-three-remaining-spline-bands.md) use a label $(i/512,j\pi/1024)$. Let $C$ denote the maximum absolute principal curvature at that point and $R_b$ its distance from the origin. Write $R_c$ for the earlier cap half-chord lower bound. Products in the last two columns use unrounded directed lower bounds.

|Word|$i$|$j$|$C>$|$R_b>$|$R_c$|$CR_b>$|$C\max(R_b,R_c)>$|
|---|---|---|---|---|---|---|---|
|0|995|137|7.12075|1.47701|1.73175|10.51746|12.33137|
|1|995|348|6.73926|1.23623|1.71441|8.33134|11.55386|
|6|0|102|3.68163|1.27411|1.65583|4.69084|6.09616|

The opposite point lies in the same two-sided physical band by the equatorial and half-turn symmetries. Thus $D_0\ge2R_b$ regardless of cap replacement. With the original caps $D_0\ge2\max(R_b,R_c)$ as well. The curvature bound from a radius-$.1D_0$ tube requires $CD_0/2\le5$. For the original initial shapes the ratio of reach to diameter is less than $.04055,.04328,.08202$, respectively. For the first two even the band-only products exceed five.

These results bear on the actual eight fixed inputs. They give no lower bound for a redesigned middle or different caps in general. In particular fitting the subsequent Gram entries more accurately on one of the same initial shapes cannot restore its initial reach.
