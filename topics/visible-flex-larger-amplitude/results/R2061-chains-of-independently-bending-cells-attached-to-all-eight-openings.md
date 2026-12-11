# R2061 Chains of independently bending two-dimensional cells attached to all eight openings

Each opening of the exact R2029 network admits an attached branch with any prescribed finite number of rectangular cells. Each cell has its own independent bending parameter, regions of both curvature signs and **two true negative collars** across the full working interval of a flat end, including both turn-to-plate transitions. The cells join in series on strips of positive width, with one metric on the connected assembly. They can occupy any prescribed fraction below one of a fixed sufficiently small rectangular site in an available planar extension of the arm. Their amplitudes may depend on that fraction and on the number of cells.

## A cell and its two exits

Use material coordinates u along the chain and v across it. Take an even $C^1$ function $k(v)$, zero on $|v|\le a$, positive beyond on the working interval $[-b,b]$ with $0<a<b$, smooth on each active interval and exactly a positive multiple of $(|v|-a)^2$ just outside the plate. Extend beyond the working interval. In an orthonormal frame $e_1,e_2,e_3$ let
$$
 E'=(k/\lambda)T,\quad T'=-(k/\lambda)E,\quad
 \Gamma'=T,\quad E(0)=e_3,\quad T(0)=e_2,\quad \Gamma(0)=0 .
$$
Here prime on these functions means v derivative and $\lambda$ ranges in a compact positive interval. For a smooth f supported inside the u interval let
$$
 X'=\sqrt{1-\lambda^2 f'^2},\qquad
 F=Xe_1+\Gamma(v)+\lambda f(u)E(v).
$$
Assume $X'>0$ and $G=1+k f>0$. Direct differentiation gives
$$
 g=du^2+G^2dv^2,\qquad
 \kappa_u=\lambda f''/X',\qquad
 \kappa_v=-k X'/(\lambda G),\qquad K=-k f''/G .
$$
Use the normal $X'E-\lambda f'e_1$. Nonconstant bumps give both signs of K and real changes of the second form. At each exit f vanishes on an interval. The metric is Euclidean there and the v curvature with suitable normal is $k/\lambda$, with zero tilt. The planar part $|v|\le a$ there has frame and positions independent of $\lambda$ up to an axial translation. The quadratic onset is important since $F_{vv}$ in the body of the cell involves $k'$.

## Quadratic onset in the negative collar

Use the R2025 metric for a small uniform outward distance at each exit, with longitudinal coordinate $x=v$ of the cell. In this paragraph v denotes the characteristic height $t^3/3$ of R2025 instead. We give the changes to that proof for the incoming $l=\Lambda x^2$ at a translated and oriented edge, with zero tilt. In the outer leading integral replace the inverse primitive by $(3s/\Lambda)^{1/3}$ at argument s, retaining the beta density $[u(1-u)]^{-2/3}$ after normalization. In the inner solution use
$$
 x_0=C D^{1/3} I((a-b)/D),\qquad
 I(\xi)=\int_{-1}^\xi(1-z^2)^{-1/3}\,dz ,
$$
using here the characteristic labels a,b. These solve the leading equations by the same integration by parts and homogeneous equation. Put
$$
 w_i=(r/i)^{1/3},\qquad S_i=r^{-2/3}w_i .
$$
The outer leading derivatives are comparable to $S_i$ by scaling at the endpoint of the beta integral. The inner derivatives are bounded by these weights times a constant and their difference equals $2C D^{-2/3} I'$. Thus $|J_0|\asymp S_a+S_b$ with the original signs.

The three correction estimates (4) of R2025 hold with these new weights. Indeed $|x_i|\lesssim D^{-2/3}w_i$, so the v right side is bounded by $C D w_a w_b$ as before. After removal of the leading x operator the remaining terms are bounded by $C D r^{-2/3}w_a w_b$, since $v_i/v-(v_0)_i/v_0=O(D w_i)$. Integration gives at most $C D^2 S_i$ for these x terms. Outside one uses $\xi\ge a(\xi-b)/D$ when integrating in the first variable from b to a. Inside $w_aw_b=D^{2/3}(ab)^{-1/3}$. The difference estimates have the same small gains as in R2025, by the relative correction powers $D^{4/3}$ and $D^2$. For the remaining linear operator integrate $D^{1/3}(S_a+S_b)/3$ with the weights evaluated at the integration point. The two outer bounds after division by $D^{4/3}S_i$ are $(3/4+3/2)/3$ and $2/3$, the latter using $S_a\le S_b$. Inside $D^{1/3}S_i=i^{-1/3}$, giving $(1+3/2)/3$. All are strictly below one. The weighted contraction and scaled edge limits therefore follow as there.

The three turning entries in (2) are bounded by constants times $r^{2/3},p,p^2/r^{2/3}$ respectively, tending to zero at the corner. The transverse derivatives scaled by $i^{1/3}$ still have $v^{1/3}U$ tending to a nonzero constant and V tending to zero, in the notation of the seam equation of R2025. Thus the original plate construction applies without change. Keep a buffer beyond the two regular v ends of the cell when applying the regular turn argument. This constructs the full collar on the working interval, with continuous spatial second derivatives. Its width may depend on all the fixed dimensions.

## Series connection on the actual sphere

Use an available planar rectangle during the inserted straight of an R2029 arm, past its new collar and identification. Such rectangles are ordinary straight extrusions by the assembly there. Keep a narrower arm than the available width, leaving space on either side. Use u in the transverse direction and v along the arm in its moving rigid frame. Position a row in the spare part, starting with a short connection to the retained arm. All material dimensions are fixed over the clock.

Take disjoint cell intervals separated by short positive gaps. Choose one k and allow each cell its own $\lambda$ and f. Integrate $X'$ along the whole row, using derivative one in the gaps. In each gap interpolate the two $\Gamma$ curves by a smooth u cutoff, staying constant in this choice near either end. Use $v e_2$ as the preceding curve in the initial gap and as the following curve in a terminal gap. This first defines actual positions, with no common-metric assertion on the entire gap. For the fixed widths the construction is arbitrarily close to the plane in $C^2$ by making the k and f amplitudes sufficiently small. Blend into the original planar rectangle outside the working site, away from the retained arm. Through the initial connection the central slot already agrees with the old arm on an overlap.

Insert the two inward-facing negative collars in each interior gap, with the one incident cell collar in each end gap, each where the unmodified extension is still its own cylinder. Blend back beyond a retained positive height before the two collars can meet. As in R2029 these collar insertions cost $o(1)$ in $C^2$ when their heights decrease, by agreement of the two exit jets, with all cell parameters fixed first. Use a little extra v width for the outer cutoff.

The whole slot $|v|\le a$ in a gap has a common metric **even in the interpolations**. Before the collar insertion it is $Xe_1+v e_2$ with $X'=1$. In the collar its plate solution depends only on the two endpoints $\pm a$, zero tilt and the chosen sign, by the plate integral equations in R2025. The frame and position on that plate therefore have no parameter dependence except the same rigid motion and axial translation. This proves the same assertion for the interpolation back to the plane. In particular the two neighboring cells can change their bending parameters independently. Apply this to all gaps, including the contacts with the original arm, and take copies on disjoint sites facing each of the eight openings.

Gap lengths may be chosen first with arbitrarily small total fraction. For instance in the interior of a working rectangle of length D and width $2b$, gaps of total length h leave at most $2(b-a)h$ of parameter area between the cells outside the slot. The physical area there is bounded by twice this number for the small choices above. Both gap ends may be reserved within h and the outer cutoffs take additional space beyond the working rectangle. The successive small choices above preserve the strict closed tests of R2029 by $C^2$ proximity. One can leave the original marked labels and the varying-radius patch untouched. This gives attached two-dimensional arrays on the original thick moving sphere, with the entire common metric through their positive-width connections. The side regions of the gaps outside those connections and the remainder of each opening still need matching.
