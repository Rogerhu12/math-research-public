# The registered closed seed on the one-tenth-diameter sleeve

Use the [long sleeve material](R938-one-buffered-material-from-the-Enneper-disk-to-the-lower-planar-rim.md) and the [marked stationary geometry](R938-a-stationary-wall-and-the-entire-Enneper-disk-at-radius-two-fifths.md).

The new physical sleeve has only two prescribed open ends. Let $S$ be the quintic above, and define a continuation clock $c_h(x)$ equal to $x$ up to the genuine collar width $h$, then with speed $1-S((x-h)/.12)$ on the next $.12$, and thereafter constant $h+.06$. For $0\le s\le s_{\rm end}$ put
$$
 r+r^3/3=3/4+(3/4)^3/3+c_a(s),\quad
 R=R_b-c_j(s_{\rm end}-s),\quad
 v=S\!\left(\mathrm{clip}_{[0,1]}\frac{s-a}{s_{\rm end}-a-j}\right).
$$
With $E$ the true Enneper map, set
$$
 X_0(s,\phi)=(1-v)E(r,\phi)+v\,(R e_r(\phi)+Z_t e_z).
$$
At the two open ends this is precisely the original Enneper piece or the new Euclidean planar annulus, including all six traces. The profile agrees in $C^2$ at every clock break. There is no prescribed interior ring, cone, turn, or old terminal checkpoint in this new input.

For the horizontal projection write $P=Ae^{i\phi}-Be^{-3i\phi}$ where $A=(1-v)r+vR$ and $B=(1-v)r^3/3$. Since $r<.80$, $R>1.22$ and $r+r^3/3<.971$, we have $A>3B$ and $A'>|B'|$. In fact
$$
 A'\pm B'=(1-v)r'(1\pm r^2)+vR'+v'(R-r\mp r^3/3)>0 .
$$
Outside the open transition one of the two original radial derivatives is strictly positive. The horizontal determinant is affine in $\cos4\phi$ with endpoint values $(A'-B')(A+3B)$ and $(A'+B')(A-3B)$. The projection at fixed $s$ winds once and its polar argument is strictly increasing, since $\partial_\phi\arg P$ has numerator $A^2-3B^2+2AB\cos4\phi\ge(A+B)(A-3B)>0$. At fixed physical azimuth the radius increases strictly by the determinant inequality. The moving cap and its entire disk therefore form a single graph with boundary the new circle $R_b$. The rest of the stationary side and upper flange are outside this projected circle. The marked bottom is strictly below $Z_t$, while the moving graph has height $\ge Z_t$. The welded seed is a closed embedded $C^2$ surface.

For phase $\beta$ use $X_\beta(s,\phi)=R_\beta X_0(s,\phi-\beta)$ on the moving cap and fix all stationary material. On the flat end this agrees to all orders. The seed is a continuous closed embedded family for all $\beta$, and its fixed holding region includes the bottom disk. Since the moving radius is at most $R_b$ and its height lies in $[Z_t,.64]$, it lies strictly in the new stationary proof's diameter envelope. Its whole phase-zero diameter is less than four. The still open ball tests involve the moving sleeve. The full moving metric and the unaligned Hausdorff displacement also require tests.

The numerical family adds $45$ true spatial coefficients in the three Cartesian components. The scalar basis is the product of $64u^3(1-u)^3$, degrees zero through two in $2u-1$, and the five real modes through order two in $\phi$, with $u$ the clipped argument of $S$ above. Thus displacements and their full two-jets vanish on both prescribed openings. Nonzero coefficients can change the horizontal projection and all three Gram entries. The analytic injectivity proof just given concerns the zero seed. The public solve evaluates perturbed states on two distinct material grids with full closed connectivity, both ball signs and source orders, actual phase-zero mesh diameter and several unaligned phases. It records the absolute $.4$ ratios as well as those for $.1D_{\rm PL}$. The maximum over selected source vertices against the entire opposing triangulation supplies an observed lower witness for each PL comparison. Finite differences of selected rows choose candidate directions; full-grid evaluations on each trial decide the recorded working steps. All whole-continuous qualifications remain open.
