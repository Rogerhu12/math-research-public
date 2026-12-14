# R4124. The physical map uses the refined coordinates

In the R4064 run take $V^x$ of R3924 on each of $20,33,38$, in this order. In the first $192\cdot97$ controls per clock take $8(R-2M+L)$ for rows $4,5,6$ at eighths, the time derivative jump at $5/8$ in nanounits. Extend oddly in radius as in R3844, take its derivative rule three times, then right minus left at knot $16,17,19$ respectively (zero based after deleting three end knots at each end). MIXED_NEW_MODE checks that it is farther than $10^{-9}$ from the R3800 radial union.

Write $b_j$ for the resulting angular controls extended by even reflection with period 192. A centered cardinal quintic is the convolution of six unit boxes, translated here in units $\pi/192$. Thus the absolute complex Fourier coefficient at physical frequency 192 over period $\pi$, and absolute fifth derivative jump at $q=k\pi/192$, $k=41,45,59$, are
$$
 \frac{10^{-9}}{192}(2/\pi)^6\left|\sum_{j=0}^{191}(-1)^jb_j\right|>3\cdot10^{-7},\qquad
 10^{-9}(192/\pi)^5\left|\sum_{j=0}^{6}(-1)^j{6\choose j}b_{k-3+j}\right|>10^6.
$$
All operations before $\pi$ factors are rational. The last jump is on a new angle, $4\nmid k$.

Write $F\circ T=G=Y+s\,\mathrm{avg}(hN)$, $T=I+sV$, for the R3924 graph on pressure carrier $Y$ at positive attenuation $s$. By the last mixed jump, at one of the three clocks the radial third derivative jumps at the new radius for some nearby nonknot angle and the angular fifth derivative jumps at the new angle for some nearby nonknot radius. Otherwise a piecewise polynomial with nonzero derivative jump would vanish on both sides. Choosing the other argument away from the old mesh within a neighboring cell, even the images by $T$ avoid the old breaks by R3924 and angular distance at least $\pi/576-10^{-12}$ at the new angle.

For $(i,d)=(x,3),(q,5)$ respectively, $G$ is locally $C^d$ by the disk boundary formula on continuous derivatives of order $d-1$ with a sufficiently small radius. Both $T,F$ are $C^{d-1}$ with one-sided derivatives of order $d$. In the two chain rules take $d$ copies of the fixed $w=(DT)^{-1}e_i$ at the point. Lower terms agree. Only the pure derivative jumps on the input side, so at the image
$$
 [\partial_i^d F]=-DF\,[\partial_i^dT] \, w_i^d\ne0
$$
by injectivity and $w_i>0$. Thus the physical radial break is present and $F-Y$ on the indicated output latitude cannot have finite angular spectrum.

At $5/8$ take a nearby smooth-cell point with $[\partial_u V]\ne0$, existing by the same test. At fixed image label
$$
 [\partial_uF]=[\partial_uG]-DG(DT)^{-1}s[\partial_uV].
$$
As the radius decreases to zero the first term tends to $s[\partial_u h]N$, while the second has limiting tangential component of length at least $(.21-4\cdot10^{-7})s|[\partial_uV]|/(1+9.8\cdot10^{-9})$. Thus the new clock persists at small fixed radius. A finite list can use one radius. This checks actual use of resolution, with error to be bounded separately.
