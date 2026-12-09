# A literal closed polar cap with finite angular degree admits a whole-domain fixed-metric test

The comparison metric in this construction is the unchanged material at $\beta=0.09176558865438002$. Write $s=1-y^4$, $r=\sqrt{s}$, $d=y^6+m^2s$, and $h(y)=1/40+\int_0^y2m(t)\,dt$. On each of 512 equal $y$-intervals take the quintic Hermite interpolants of the same knot values and first two jets. In the horizontal complex plane put $E=e^{i\theta}$. The new position is
$$
 X_{xy}=r(E+H),\qquad X_z=h+y^7Z,\qquad Z=Z_0+sB .
$$
The Fourier coefficients of $H$ are real, supported on odd integers from $-85$ to $85$. The scalar $B$ uses $\cos(2k\theta)$, $1\leq k\leq20$. These are *new defining finite coefficients*, fitted from the centered K20 cap. No interpolation error bound to the earlier cap is required for checking this new position directly against the original material.

The waist has $H_y=H_{yy}=0$, giving the exact two jets of vertical cylindrical continuation there. At the pole $H(1,\theta)=0$, so the horizontal field is $r e^{i\theta}+O(r^3)$ in the Cartesian material coordinates, with the differentiated remainders of the corresponding orders. All $B_k(1)$ with $k\geq2$ vanish. Thus the quadratic part of the height at the pole consists only of a circular quadratic and a second angular harmonic, both Cartesian quadratics. This gives a regular $C^2$ pole. Opposite caps are joined using the actual waist curve extruded from height $-1/40$ to $1/40$. At $y=0$ the vertical derivative is $2m(0)$ with second derivative zero. Taking that same linear normal coordinate in the cylinder matches both position jets across either circle.

## Uniform enclosure of the original mass

On complex disks of radius $1/32$ about $0\leq s\leq1$ the function $j_s$ in the frozen input has magnitude below 1000. In the source formula $|g|<1$ since $\sum|c_k|=0.85$ and $\cosh(\pi/8)<1.08$. Expand $\sin(ku)/u$ at the nearer endpoint, keeping the other denominator above $15/32$ and using $|\sin z/z|\leq e^{|\Im z|}$. This puts the reduced sine sum below 19. The factor $1+3s/4$ has magnitude below 1.8 and above 0.97, and $|\operatorname{exprel}(-g)|<2.72$. Together these inequalities give the stated bound on $j_s$. For an interval of length $h_s$, a Newton–Cotes rule exact to degree twelve therefore has error at most
$$
 h_s(1+\textstyle\sum|w_i|)\,1000(16 h_s)^{13}/(1-16h_s).
$$
The complete primitive is integrated from $s=0$, using outward enclosures at every step. Both legal removable-endpoint quotients are implemented explicitly.

For a complex $y$-disk of radius $1/160$ about a material-cell center, $|s-s_\mathrm{center}|<0.026$. The certified real center value $m<10$, $|j-j_\mathrm{center}|<26$, and the preceding bounds on the remaining factors give $|m|<10^{15}$ on the disk. On the real cell the degree-40 local Taylor tail is bounded by $10^{15}q^{41}/(1-q)$ with $q=80/512$. The degree-40 Chebyshev–Lobatto interpolation operator has sup norm at most 81, by its cosine coefficient expression. For the actual frozen degree-40 polynomial $p$, a uniform error bound is therefore 82 times that tail plus 81 times the largest outward-enclosed discrepancy $|m-p|$ at its Lobatto nodes. Run 48420032675 froze the Hermite data and certified this error on every material cell. Artifact 16341966648, 1,438,025 bytes, SHA-256 0fd58712e58a3a5c382137f80627b8dfd056e61ede7fdbbc369d7b5741e0d6a9, contains both the coefficients and the certificate.

## Three common-variable Gram numerators

Let $A=E+H$, $D=-y^3H+sH_y/2$, $L=-y^3 E+D$, $U=7Z+yZ_y$ and $w=m+y^6U/2$. Dot and determinant below are the ordinary operations on two horizontal components. In the orthonormal material frame the two world tangents are
$$
 P=(L,rw)/\sqrt d,\qquad Q=(A_\theta,r\,y^7 B_\theta).
$$
The three numerators of the errors in their Gram matrix, divided respectively by $d,\sqrt d,1$, are
$$
 -2y^3 E\cdot D+|D|^2+s y^6 U(m+y^6U/4),
$$
$$
 -y^3 E\cdot H_\theta+D\cdot E_\theta+D\cdot H_\theta+s y^7 w B_\theta,
 \qquad
 2 E_\theta\cdot H_\theta+|H_\theta|^2+s y^{14}B_\theta^2.
$$
These expressions are affine in $m$. Substituting both endpoint polynomials $p\pm\varepsilon_m$ therefore encloses the true numerator throughout a cell. Each resulting real polynomial has radial degree at most 64 and angular trigonometric degree at most 170. The denominator has the independent lower bound $y_-^6+(1-y_+^4)(\inf m)^2>0$.

For a real trigonometric polynomial of degree $n$, Bernstein's inequality twice gives $\|v''\|_\infty\leq n^2\|v\|_\infty$. At an absolute extremum the first derivative vanishes. If all circular points lie within distance $\delta$ of the checked grid, then $\|v\|_\infty\leq\max_\mathrm{grid}|v|/(1-n^2\delta^2/2)$ provided the denominator is positive. Apply that inequality first in the physical angle, then to the even trigonometric polynomial obtained by the local affine substitution $y=y_-+(1-\cos v)(y_+-y_-)/2$. This controls the entire continuum by two explicit factors. The common position and its derivatives are formed before taking the absolute value. Cosines, sines, Hermite basis weights and the mass are enclosed with Arb. Finite Fourier and Hermite sums use explicit dot products, each with an absolute rounding allowance derived from the sum of magnitudes.

## Radial support and the closed image

Use the orientation $Q\times P$. With $X_z=h+y^7Z$, the signed support multiplied by $\sqrt d$ is
$$
 -X_z\det(L,A_\theta)+s w\det(A,A_\theta)-s y^7B_\theta\det(A,L).
$$
Subtract $h y^3+s m$ before bounding the error. The resulting expression has degree at most 64 radially and 210 angularly after substituting $p\pm\varepsilon_m$ and either constant height endpoint enclosing $h$ on that cell. It is affine in $h$ and $m$ separately. The same argument bounds the squared-radius excess $\|X\|^2-(s+h^2)$. If the lower support is positive and the metric is positive, the radial projection of the resulting compact immersed sphere is a proper local diffeomorphism. It is a degree-one covering since the target is simply connected. Thus the actual position is embedded. The cylinder uses precisely the boundary circle of the checked cap and inherits its strict planar support. A quantitative reach claim additionally requires a principal-curvature or equivalent tube certificate. A closed position with a prescribed metric tolerance still requires the macroscopic material and image conditions on one continuous movie.


## Whole closed position on the original frozen material

Run 48420032675, job 148718458788, defined one finite position from artifact 16341966648, ZIP SHA-256 `0fd58712e58a3a5c382137f80627b8dfd056e61ede7fdbbc369d7b5741e0d6a9`. The defining array has SHA-256 `52a52281957202eb64a4aa985475bea1b5d3237dc446075e6ba8e62bf95dca19`. The uniform mass approximation error was at most $4.126795\times10^{-13}$; the accumulated directed quadrature allowance was below $2.511\times10^{-28}$.

With precisely those coefficients, run 48423446155 covered the entire 512 radial cells, including the regular pole, the waist, and the reflected second copy. In an orthonormal frame of the original material, the full relative operator error is at most **$2.110546\times10^{-10}$**. Componentwise upper bounds for the absolute radial, mixed and angular errors are $1.769262\times10^{-10}$, $3.539754\times10^{-11}$ and $1.377580\times10^{-12}$. The true outward unit support exceeds $0.74324693$ and the diameter is at most $2.16064179$. These assertions apply to the continuous sphere. The curvature certificate on the identical array gives reach greater than $0.2313824$. This supplies a single compact embedded position on the frozen material, with an explicit model of all spatial points and the connecting cylinder. A continuous path with the requested simultaneous macroscopic displacements remains open. [Same position's normal tube](R940-the-regular-polar-covariant-second-jet-and-radial-support-control-the-complete-frozen-spheres-normal-tube.md)

| Material cells (upper end excluded) | Job | Relative operator upper bound | Artifact | ZIP SHA-256 |
|---|---:|---:|---:|---|
| 0–128 | 148730614063 | 4.319340547607003e-12 | 16343229332 | b276f9c96fe46d48392acf110419fd0532180eb5745c5c75b5a1bc60ed6683c0 |
| 128–256 | 148730613633 | 3.0464492181432496e-11 | 16343346947 | ec853c13f37e95e71d4f2d9577ac6c329e585e4e3b7a2ba12b480838714e109c |
| 256–384 | 148730614028 | 3.442915183890478e-11 | 16344011385 | 1490d60f2a78363cca57da86877ac5029c20c1aa5eacc2cb2282a1a176c8c450 |
| 384–512 | 148730614158 | 2.110545408052738e-10 | 16341929035 | 2bbe47ee5f29bce3bb73b269247bf281e0f01a3414568f680b0dad256cfc2b81 |
