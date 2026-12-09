# A pole and two marked waist tips force a large intrinsic distance gap

The complete elliptic sphere is defined in [the construction](R940-an-analytic-elliptic-waist-and-two-complete-round-polar-faces-give-a-thick-moving-input-with-one-free-annulus.md). Use $a=3.65$, $b=.60$, $c=1.04$, $h=1.08$. The prescribed material quarter-clock fixes the north pole $p$ and sends the positive major equatorial tip $x$ to the positive minor tip $z$. The argument allows any angular and radial registration of the open annulus consistent with those three labels.

If two registered first forms lie in $[(1-\epsilon)g,(1+\epsilon)g]$ for one positive tensor, the ratio of their distances for each material pair is at most $\sqrt{(1+\epsilon)/(1-\epsilon)}$. The same implication holds for a static first form within that envelope of any metric for which the quarter-clock is an isometry. Thus $d(p,x)\ge A$ and $d(p,z)\le B<A$ imply
$$
\epsilon\ge \frac{A^2-B^2}{A^2+B^2}.
$$

On the unmodified parallel body $\Omega=K+\overline B_c$ the world chord gives $A=\sqrt{(a+c)^2+(h+c)^2}>5.14689$. By reflection and convexity the section of $\Omega$ in the short axial plane is exactly the planar parallel body of the section of $K$. Indeed orthogonal projection onto that plane preserves $K$ and does not increase the distance to a point of the plane. Along the resulting exterior planar meridian, including the straight pieces, the short-section boundary of $K$ from pole to minor tip has coordinatewise monotone radial and vertical coordinates. This follows directly from all three positive-part defining terms being nondecreasing in both nonnegative coordinates. Its length is at most $b+h$. Its total normal turn is $\pi/2$. The ordinary outward parallel adds $c\pi/2$ to its arc length, by integration of $1+c\kappa$. The complete path between the marked endpoints consequently gives $B=b+h+\pi c/2<3.31363$. The relative tensor error exceeds $.41393$. Only the measured hard clock and a pole fixed by it have been used. This conclusion does not impose a material registration on a different choice of hard clock.

## Transfer over the actual ideal quartic shoulder

For the ideal shoulder $J^2=1+\lambda^2s^4/6$, $\lambda=.12$, $d\ell=ds/J$, and $w=.08$, the double splice starts at axial height $.40$ and ends at $.40+2w$. On $0\le s\le.161$ the comparison estimate for both positive Riemann invariants gives
$$
M(s)\le J (M_0^{-2}-\lambda^4s^6/9)^{-1/2}<23.25,\qquad M_0=c+a^2/b .
$$
It also gives $|II(V,V)|=2\lambda^2s^2 r_+r_-/(r_++r_-)\le23.25\lambda^2s^2$, where $r_+,r_-$ denote the two Riemann invariants. The frame $V$ is unit speed along the genuine meridian and $\partial_\ell V=II(V,V)N$. Since $J\ge1$ and $\ell(.161)>.16$, the deviation $E$ of its world position from the cylinder satisfies $|E_\ell|\le23.25\lambda^2s^3/3$ and $|E|\le23.25\lambda^2s^4/12$. For any single nonincreasing cutoff from one to zero the excess length of the spliced path is bounded by
$$
\int_0^{2w}|(\chi E)_\ell|\,d\ell\le 23.25\lambda^2(.161)^4/6 < .000038 .
$$
All other pieces of the short path, and both endpoints of the long chord, are unchanged. The lower bound for the same three marked distances therefore still exceeds $.4139$. This use of the ideal Cauchy estimates is separate from the floating Hermite implementation. If a tiny moving polar surgery is required it can be taken away from the finitely many meridian traces used at the two phases. The distance calculation already excludes the required common tensor of the bare static-clock construction.

## Geometric budget for a replacement

For a north-to-minor-tip planar meridian with increasing-outward $z$ and decreasing $y$ as the forward directions, let $V^-_z$ and $V^+_y$ denote its total reverse variations. Its length is at most $b+c+h+c+2(V^-_z+V^+_y)$. Keeping both marked endpoints and the pole therefore requires $V^-_z+V^+_y>.69344$ for exact isometry to remain possible. Equivalently the prior short path requires more than $1.8332$ extra length. Other paths, other material pairs and the full tensor must still be checked. A candidate with nonplanar meridians can also spend length in the third coordinate. This estimate motivates an actual nonconvex change of the free physical annulus.

Two original native measurements on this fixed convex input used one shared finite shoulder. Run 48245546560, J148103007686, artifact 16255119055, SHA 3bb912c2b1380233ded55f55e95df168fe98c72387fb8c6cdb2e6ae779672685, sampled principal curvature .956919, twice the maximum world radius 9.54127 and relative Gram peaks 101.29 and 112.22. Run 48246371686, J148105751128, artifact 16255759027, SHA c064f8a166e423c4903121936bd1e1641b4660b386bfafb1ddb0f4fa406ab3fb, reused that position. Four true latitude-arclength registrations gave finite peaks 4.073, 3.914, 3.754, 3.840. The arclength quadratures themselves had integrand discrepancies .54 to .68. Those values establish neither continuous tensor estimates nor convergence. The marked-distance obstruction above is independent of the quadrature, the trial metric fit and the internal annulus coordinates.
