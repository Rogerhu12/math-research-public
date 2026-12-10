# R1617. The broad quarter-screw torus has a uniform focal radius greater than one tenth of its true initial diameter

**Status: proved for the complete finite-width physical input below.** Let $F_h$ be the second, broad closed-meridian family of [R1607](R1607-two-macroscopic-quarter-screw-torus-families.md), with its frozen turning-density word and its own initial form. On the whole time interval $0\le h\le1$ and the whole material torus,
$$
 D_0<2.974994683792,\qquad
 \sup_{h,p,i}|\kappa_i(F_h,p)|<3.345000000001 .
$$
In particular both principal curvature inequalities hold on the entire annuli between the marked Frenet face and the opposite meridian. The true normal-coordinate map has nonsingular differential at every depth $|s|\le .2985>.1D_0$. The original four marked material points give a full-$E(3)$ comparison $>.61961483>.20827D_0$ for this same input. Its meridian speed is exactly independent of time. Global injectivity of these normal coordinates and the two remaining fixed-metric entries are separate conditions.

## Material coordinates and transverse derivatives

Write $q$ for the original arclength parameter on the Frenet core, $r$ for the period-two meridian coordinate, and $E_h=(T_h,H_h,B_h)$ in column convention. Write the physical position as $X=\Gamma_h+E_hu$. The positive half of the meridian has a prescribed velocity $p=u_r$ on $0\le r\le1$. On the second half, $u(q,1+r)=u(q,1)-u(q,r)$ and $u_r(q,1+r)=-p(q,r)$. Thus an enclosure for the second position is the suffix integral $\int_r^1p\,dr$. The same prefix and suffix formulas apply to both $u_q$ and $u_{qq}$. All computations use the original binary input coefficients, including its actual phase, torsion and smooth turning ramps.

Here are explicit details of the shape certificate. Denote by $R(q)$ the bending radius, by $d$ the original ramp width, by $e$ the density amplitude, by $L=\pi R+d+.16/(1+e)$ the local half-coordinate scale and by $x=Lr-.08/(1+e)$. The original turning angle $\beta$ runs from zero to $\pi$. On its initial ramp $R\beta=dP(x/d)$ with $P(v)=5v^4/2-3v^5+v^6$. On the middle turning part $R\beta=x-d/2$. The last ramp is the reflected first ramp. For the initial ramp, with $v=x/d$, differentiation gives
$$
 R\beta_q=P'(v)x_q-\beta R_q,\qquad
 R\beta_{qq}=P''(v)x_q^2/d+P'(v)x_{qq}
                 -\beta R_{qq}-2\beta_qR_q,\qquad
 R\beta_r=P'(v)L .
$$
Use the reflected coordinate $\pi R+d-x$ on the final ramp. The derivative $P'$ increases from zero to one and $P''=30v^2(1-v)^2$ attains its maximum $15/8$ at $1/2$. The implementation intersects each angular expression with its true piece domain and encloses every applicable one-sided jet at a shared endpoint.

Let $\eta(q)$ and $f(q,h)$ be the original tilt and rotation factor in the material word. Put $v=f\sin^3\beta$ and $w=L(1+e\cos^{2m}\beta)$. The velocity used in the proof is
$$
 p=w\big(-\sin\beta(\eta\cos v-\sin v),
           -\sin\beta(\eta\sin v+\cos v),\cos\beta\big).
$$
Two $q$ derivatives and one $r$ derivative are evaluated in interval arithmetic. With $\Omega(x,y,z)=(-\kappa y,\kappa x-\tau z,\tau y)$, the five spatial jets in the moving frame are
$$
 X_r=u_r,\quad X_q=e_1+u_q+\Omega u,\quad
 X_{rr}=u_{rr},\quad X_{rq}=u_{rq}+\Omega u_r,\quad
 X_{qq}=u_{qq}+\Omega X_q+\Omega u_q+\Omega_q u .
$$
The displayed spatial symbols denote frame coordinates in this computation. Dot products and cross products have their usual Euclidean values there.

## Strict inequalities for both principal curvatures

Put $v_1=X_r$, $v_2=X_q$, $n_*=v_1\times v_2$ and $d_A=|n_*|$. For each $q,h$ rectangle the complete radial interval is split into dyadic cells, integrating the full ranged velocity and its two $q$ derivatives on every cell. An interior radial point uses the prefix of the cell and the last fractional cell contribution enclosed between zero and the full signed cell range. Suffix sums handle the second half directly. The ordinary floating prefix additions are enlarged by $8n2^{-52}(1+\max |p|)$ after division by $n$, separately for each velocity or derivative component. This exceeds the accumulated error for the dyadic lengths and the final endpoint arithmetic.

The program checks $d_A>0$ and both signs of
$$
 c_*d_A\big(v_i\mathbin{\cdot}v_j\big)_{i,j}
        \ \pm\ \big(n_*\mathbin{\cdot}X_{ij}\big)_{i,j}>0,
 \qquad c_*=\operatorname{binary64}(3.345).
$$
On each cell it uses a real, fixed change of basis $v_2\mapsto v_2-zv_1$ with $z$ chosen from the centers of the metric ranges. The corresponding transformed second jets are $X_{rq}-zX_{rr}$ and $X_{qq}-2zX_{rq}+z^2X_{rr}$. Positive lower bounds for the first diagonal and determinant prove positive definiteness. This tests the two shape inequalities at once on both complete material halves. The binary constant $c_*$ is smaller than the stated decimal upper bound.

The root term $c(h)$ in the core curvature uses the prior whole R1607 root tube, on which the derivative of the scalar closure constraint with respect to $c$ exceeds $.1$. A new $192$-segment interpolant stays within $.01$ of the previous $48$-segment centers at all of its nodes. The segment grids are nested. Along each new affine center segment let $U$ bound $|\partial_h\kappa|$, including the center slope. The second derivative of the closure residual along that line is at most $(\pi U/4)^2+(\pi/4)\pi^2|j|$, where $j$ is the coefficient of $\sin(\pi h)$ in the angular curvature. This follows by twice varying the unit quaternion evolution on the quarter. Node residuals include the directed midpoint error with $1536$ substeps. The linear interpolation remainder and the reciprocal derivative bound $10$ give a root error smaller than $.01$ in every new time cell. The verified root is therefore the original continuous branch.

The source rounds each elementary interval endpoint outward. Trigonometric evaluation reduces a midpoint by an integer multiple of $\pi/2$, checks that the reduced magnitude is below $.8$, and uses degree-15 sine and degree-14 cosine polynomials. The absolute remainder for either is at most $.8^{16}/16!$. The implemented allowance $2\cdot10^{-13}(1+|x|)$ covers the reduction, coefficients and Horner rounding for $|x|<80$. A unit Lipschitz enclosure pays the displacement from the interval midpoint. Every determinant and area test includes a finiteness guard.

The initial eight rectangles partition $[0,1]\times[0,\pi/2]$. The radial checks cover $[0,2]$ in every accepted rectangle. The first pass completed two rectangles. Six disjoint sets of descendants for each unfinished rectangle were then checked against its exact saved list. The last collection consumed all eight originals and all thirty-six descendants. Seven rectangle trees were complete and the remaining tree needed 924 additional tests. Their accepted dyadic areas sum exactly to their respective full rectangle areas, with no pending box. The $S_4$ congruences transfer the quarter cover to the whole torus.

## True initial diameter at the normal depth

At $h=0$ the Frenet integration uses 51,840 quarter substeps. In the body-axis frame the improper quarter action is a signed coordinate permutation. Its unit axis comes directly from the skew part of the quarter matrix $J$, since the proper-plane rotation angle is a quarter turn. The projection of $e_1$ onto its orthogonal plane has length greater than $.2$ and is normalized with its directed interval. Split the quarter into 720 cells and each meridian half into 1,536 cells. Directed prefix integration, the actual frame and the angular errors $|\Gamma'|=1$ and $\|E'\|<4$ enclose every point. Integer centers use scale $2^{24}$. Including rounding and all translations to the cell center, the largest ball radius is below $.007134579090$. The sixteen independent blocks cover 8,847,360 quarter-orbit representatives counted with their four images.

Use the integer direction net on the surface of the positive octant of the cube of radius $16$. It contains 817 directions. Width is even, and the quarter action together with its square transfers the direction estimate to all octants, allowing an interchange of the two horizontal coordinates. For an arbitrary unit direction, scale to the cube and round its two nonmaximal coordinates. The perpendicular error is at most $1/\sqrt2$, so the directional cosine with some normalized net element is at least $\sqrt{1-1/(2\cdot16^2)}$. The maximal integer-center width on the net is below $2.957818837393$. The calculation keeps the unrounded interval endpoints when adding the two cell radii and dividing by that cosine. This gives the stated $D_0$ bound. The original directed four-orbit comparison of R1607 uses exactly these same physical coefficients.

Details of the [source, coverage and associated full-metric trials](../notes/2026-12-10-r1617-focal-radius-and-material-ring-development.md) include the actual endpoint layers and the separate test for their first possible self-contact. A local normal radius alone leaves this last global test open.
