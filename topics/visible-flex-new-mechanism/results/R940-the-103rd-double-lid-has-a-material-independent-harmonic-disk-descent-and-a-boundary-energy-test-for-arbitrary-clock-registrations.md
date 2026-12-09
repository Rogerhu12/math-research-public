# The actual 103rd lid has a material-independent harmonic shape direction

The disk is the 103rd accepted outward world. The material boundary is the unit circle with its actual arclength angle. Areas and test functions below refer to the entire disk, including the rigid tilted central patch. The physical upper and lower lids in the closed movie are two reflected copies. This computation changes the physical disk and determines a new interior coordinate from the resulting disk for each trial. The 77th lid's continuous embedding and the 103rd lid's three-layer orbitwise price are recorded [separately](R940-the-actual-first-finite-bend-of-the-high-excess-lid-has-a-four-mark-half-turn-witness-and-a-curvature-deficit.md).

## A boundary condition for arbitrary timewise interior registrations

Suppose the images of one material disk through a movie are congruent to a fixed Riemannian disk $(D,G)$, with relative arclength labels on its rim shifted by $\phi(t)$. Its material maps may be any diffeomorphisms of the disks that induce these boundary identifications. Assume a single metric $H$ on the material disk has $(1-e)H\preceq G_t\preceq(1+e)H$ for all $t$, $0\le e<1$. For a finite real space of boundary functions invariant under rotations, let $M$ be its quadratic form obtained by minimizing the Dirichlet energy on $(D,G)$ with each prescribed boundary value. Remove the constants so that $M$ is positive definite. Write $R_\phi$ for the corresponding rotations on boundary coefficients.

With $d=\sqrt{(1+e)/(1-e)}$, there is a common positive matrix $S$ such that
$$
d^{-1} S\preceq R_{\phi(t)}^T M R_{\phi(t)}\preceq dS
$$
at every time. Indeed the relative eigenvalues of Dirichlet coefficient matrices in two dimensions are the square roots of the two reciprocal ratios of metric eigenvalues. Integrating the resulting inequalities and minimizing over all interior extensions of each boundary datum preserves the matrix bounds. Changing variables back to the physical disk gives the conjugated boundary form above, while $S$ is the boundary form of the same fixed $H$ at every time. This proof does not prescribe an interior symmetry or a choice of harmonic coordinates for $H$.

For the span of $\cos(n\theta),\sin(n\theta)$, any interval of phase length at least $\pi/n$ already compares the largest and smallest eigenvalues $A,b$ of the same two-dimensional block on one fixed boundary vector. Hence $e\ge(A-b)/(A+b)$. More generally, if the full turn occurs, Haar average $S$ over the rotations. It retains all bounds. On the sum of distinct positive angular-frequency planes it is scalar on each plane by equivariance and symmetry. If $\kappa$ is the smallest value permitting a diagonal matrix $D=\bigoplus d_n I_2$ with
$$
M\preceq D\preceq\kappa M,
$$
then $e\ge(\kappa-1)/(\kappa+1)$. To see the scaling, take $D=d\overline S$ for a feasible common comparison. Conversely a feasible $D$ gives all compressed form inequalities with $\overline S=D/\sqrt\kappa$. This converse concerns only the tested boundary forms. The area density in the harmonic disk remains independent information. The [two-disk criterion](R940-two-harmonic-disks-and-their-area-moments-characterize-a-whole-sphere-with-the-registered-circle-action.md) treats a static target with an exact circle action; here the common tensor on a moving disk can be arbitrary. Each comparison refers to this disk and its given stationary attachment rim. Moving the material interface across the surface would change that hypothesis.

## Harmonic solve and true world directions

Let $U$ be the complex harmonic extension of $e^{i\theta}$ in the source metric. For $j=0,1,3$ and $n=1,\ldots,6$, compute
$$
Z_{jn}=|D|^{-1}\int_D U^n|U|^{2j}\,dA_G,\qquad
\mathcal J=E_G(U)/\pi-1+\sum_{j,n}|Z_{jn}|^2 .
$$
These 18 terms give a finite physical objective. Rotation invariance of the entire density requires every nonradial moment or an equivalent uniform bound. The intrinsic criterion also gives $E_G/\pi\le1/\sqrt{1-e^2}$ for a static disk within ordinary relative error $e$ of a rotational metric with this boundary parametrization.

The new finite-element solve uses periodic bilinear elements on the actual polar annulus. The non-polynomial lifting $r e^{i\theta}$ has the required outer trace exactly. The inner boundary at $a=.02$ bounds an actual rigid planar disk. Its quadratic energy matrix is evaluated from the full harmonic extension of the periodic linear trace. In discrete Fourier mode $m$ on $M$ angular nodes the eigenvalue is
$$
\frac{2\pi}{M}\sum_{k\equiv m\bmod M}|k|\operatorname{sinc}^4(k/M),
\qquad \operatorname{sinc} x=\frac{\sin(\pi x)}{\pi x}.
$$
This follows by multiplying the Fourier coefficients of the piecewise linear hats by the exact disk symbol $|k|$. The lift on the disk is harmonic, so its constant and cross terms follow by integration on the circle. The inner moments use separate polar quadrature and the Fourier extension of that same trace. The dual trial minimizes the energy of stream potentials with the boundary linear functional obtained by integrating $e^{i\theta}\,dv$. Both energy prices here use numerical quadrature.

For the world derivative, minimize the Dirichlet problem first. Differentiate each moment with the map field and the area density as separate variables. Expose the map derivative by a second solve in the same Dirichlet stiffness matrix. If $D$ denotes the symmetric tensor obtained from the primal gradient square divided by $2\pi$ minus the symmetric primal/adjoint product, and $c$ the normalized moment derivative with respect to area, the variation against $\delta G$ has coefficient
$$
\sqrt{\det G}\left[\tfrac12 (\operatorname{tr}(G^{-1}D)+c)G^{-1}-G^{-1}DG^{-1}\right].
$$
Multiplying this by twice the two physical tangents and by the quadrature weight gives the two world first-jet loads. All active world columns are the actual 24-span, nine-mode bank; the old 16-span bank stays in the restored position. These tested corrections vanish at both ports. The central rigid disk therefore supplies its moment and adjoint contribution without any direct metric derivative there.

## Two actual quadratures and five actual new physical trials

| Radial setting × angular nodes | Quadrature points | Primal $E/\pi-1$ | Dual value minus one, normalized by $\pi$ | $\sum |Z|^2$ | Largest moment |
|---|---:|---:|---:|---:|---:|
| $42\times72$ | 27072 | .00514257676 | .00226015624 | .00038278536 | .01474683051 |
| $85\times144$ | 103680 | .00402332082 | .00337534913 | .00038368673 | .01475261815 |

Both price $\int U^2\,dA/|D|$ as the largest tested moment. The sampled signed harmonic Jacobian was positive on both grids. The common trial direction came from the coarse-grid physical derivative. On the independent finer grid its adjoint derivative was $-.07955415867$, and two actual re-solves at coefficient offsets $\pm .00002$ gave $-.07955415784$. At coefficient step $.003$, the fine objective fell from $.00440700755$ to $.00417130687$, its dual energy price from $.00337534913$ to $.00317314732$, and its moment sum from $.00038368673$ to $.00036987930$. This is a price of a real changed shape. The registered-film distortion, continuous reach and the two macroscopic tests still need to hold for a common accepted object. The positive sampled primal/dual excesses do not certify a continuous lower bound without a directed quadrature error bound.

Source and input commit `5a276462bc16ec1ad26e9870170a3a726642cce0`, run `48325647316`, job `148379872991`, artifact `16296673241` (12683 bytes), ZIP SHA256 `5202852eddcc491cdfc4b9d44275d036e5f65a91afd2e6120a3d5863767525f1`.

## Strict failure for every interior clock registration on the same 103rd physical movie

Take the initial phase and the phase at which the upper disk has rotated by $\pi/2$ relative to its attached round boundary. Let $a_G(f)$ be the scalar Dirichlet minimum without the factor $1/2$. For a boundary trace $f$ and its rotated trace $f_\phi$, a trial upper extension $P$ of $f$, and any single-valued trial stream $V$ for $f_\phi$, the variational principle and completion of the square give
$$
a_G(f)\le \int |dP|^2_G\,dA,\qquad
a_G(f_\phi)\ge 2\oint f_\phi\,dV-\int |dV|^2_G\,dA .
$$
The angular orientation was fixed when defining the stream. The preceding two-time comparison then gives $e\ge(L-U)/(L+U)$ whenever the displayed lower energy $L$ exceeds the displayed upper energy $U$. The two trial functions need only belong to $H^1$. No assumption that the common material metric is radial or has an isometry is used. The material disk and its round attachment boundary are kept as in the movie; the result allows independent changes of the interior material map at every time.

Run 48326511065 selected one real boundary trace with seven Fourier frequencies and one independent stream. The 54-by-88 and 113-by-176 trials gave numerical quarter-turn ratios 1.1847833922 and 1.1863621389. The weaker, first table was frozen as exact binary coefficients for directed integration. Its value extension equals the sum of the harmonic polynomial $\sum r^n(a_n\cos n\theta+b_n\sin n\theta)$ and a bilinear correction that vanishes on the outer rim. The stream is another continuous bilinear function on the annulus. For its inner disk and for the inner disk of the correction, extend their respective traces $c(\theta)$ by $\bar c+(r/a)(c-\bar c)$ with $a=1/50$. This extension is single-valued and has energy $\tfrac12\int[(c-\bar c)^2+c_\theta^2]\,d\theta$. The cross energy with the harmonic polynomial follows by one boundary integration. For all trace evaluations, $a$ and the outer radius are exact; the stored internal finite mesh radii specify admissible trial functions. Boundary integrations of linear hats against harmonics use their exact squared sinc factors.

For each actual physical annulus cell, the code integrates an upper bound on both energy densities via
$$
\frac{|P_r F_\theta-P_\theta F_r|^2}{|F_r\times F_\theta|},\qquad
\frac{|V_r F_\theta-V_\theta F_r|^2}{|F_r\times F_\theta|}.
$$
It restores both real physical coefficient banks of the same 103rd world, encloses both de Boor splines and their derivatives on every traversed knot span, uses the previously defined directed radial height enclosure, and encloses the trigonometric functions at exact angular cell endpoints and throughout each cell. Arb encloses coefficients and radial factors. Finite array additions, multiplications, divisions and square roots use outward binary64 rounding. Positive upper summation includes the multiplicative sequential reduction bound. The computation covered **6,971,536** cells with strictly positive area denominators. It found
$$
U<1.043251966854,\qquad L>1.136650702999,\qquad
\frac{L}{U}>1.08952653732065,\qquad e>0.04284536985849 .
$$
Thus the 103rd physical film requires more than **42,845 ppm even after arbitrary interior re-registration** at the prescribed attachment boundary. Further improvement along this construction requires a change of the actual cap geometry or of the movie's geometric boundary identification. The physical directional trials above make such a change. Their own geometric and metric prices are separate.

Numerical trace and stream source `b3edd998c59068663b818f8c22f20033693af2ed`, run `48326511065`, job `148382988395`, artifact `16296267844` (800042 bytes), ZIP SHA256 `f2407ee54bfb8d892c8c52790898c7ffa69b68ed05cfb8c7b47600002d8b1c2f`. Directed integration source `5a184eb28f3457316052d8016628dff0d8a2740b`, run `48327556967`, job `148386724251`, artifact `16295143460` (1209 bytes), ZIP SHA256 `ef6bf6f851cac85e2a2ec967b26d562d00f51179e91e925db6ef9e0491f38373`.

### How much the physical geometry must change

This obstruction persists in an explicit marked conformal neighborhood of the old physical lid. For a second candidate disk $(D,G')$, write $K$ for the maximal ratio of the two length singular values of any boundary-label-preserving map from the 103rd physical disk onto it. The two scalar Dirichlet minima change by factors in $[1/K,K]$. Thus the same two-time boundary ratio on the new world is at least $1.08952653732065/K^2$. A new film with the same rim clock and common metric error $e$ necessarily satisfies
$$
K\ \ge\sqrt{1.08952653732065\,\frac{1-e}{1+e}} .
$$
This holds for every interior comparison map that preserves the rim labels, and hence for their infimum. At $e=10^{-6}$ it gives $K>1.04380283$, or Beltrami modulus supremum greater than $.02143202$. This is a scale-free obstruction to a purely conformal correction of any size. In particular if a position correction $F'-F$ has $\sup|d(F'-F)|_G\le a<1$, the singular-value ratio of its material identification is at most $(1+a)/(1-a)$, so reaching one ppm requires $a>.02143202$. Only the relative tangent distortion is constrained; the same comparison gives no positive lower bound on spatial displacement by itself.

## The actual material marks of the harmonic disk

On any regular closed physical disk with a flat circular attachment collar, strict convexity of the unit disk and the Radó–Kneser–Choquet theorem give an orientation-preserving harmonic homeomorphism for the degree-one boundary value $e^{i\theta}$. This follows in a conformal parameter of the source disk; the induced boundary parametrization is a circle homeomorphism. The interior Jacobian is positive by Lewy's theorem. On the flat outer collar the prescribed trace is smooth, and regular harmonic functions extend smoothly to its circular boundary. The globally diffeomorphic conductivity version provides the same disk-coordinate conclusion for regular positive metric coefficients. [Alessandrini and Nesi](https://link.springer.com/article/10.1007/s10231-020-01050-w). The normal derivative of the target modulus is positive at the boundary by the Hopf lemma. The material fixed point for the action $U^{-1}e^{i\phi}U$ is therefore the unique preimage of zero. It need not be the center of an independently specified rigid patch.

A literal identity on an outer open collar can be arranged while preserving every orbit in a prescribed compact subdisk. Write $U=(R,\theta+B)$ in polar coordinates on the collar, $d=1-r$. At its boundary $R=1$, $R_r>0$, $R_\theta=B_\theta=0$ and the lift of $B$ vanishes. Take $\widehat R=r+\chi(d)(R-r)$ and $\widehat\theta=\theta+\chi(d)B$, with $\chi=0$ nearest the rim and $\chi=1$ towards the disk interior. A smooth step in $\log d$ across a sufficiently large logarithmic ratio makes $\sup d|\chi'|$ arbitrarily small inside any prescribed positive collar width. There $|R-r|+|B|=O(d)$, and $R_\theta,B_\theta=O(d)$. The radial derivative of $\widehat R$ remains bounded below since it differs from $(1-\chi)+\chi R_r$ by an arbitrarily small amount. The angular derivative of $\widehat\theta$ tends uniformly to one, the angular derivative of $\widehat R$ is $O(d)$, and the radial derivative of $\widehat\theta$ stays bounded. This gives positive determinant. A proper degree-one local diffeomorphism is a global disk diffeomorphism. The resulting material movie can be glued with a literal open collar. Any proposed finite Gram bound must also hold on this correction. In a conformal radial exact solution the original harmonic map already agrees with the identity on the flat circular collar by holomorphic boundary continuation.

For reflected upper and lower copies, a probability measure on material marks invariant under the half-turn supplies a stronger version of the [four-mark calculation](R940-two-reflected-outward-lids-cancel-the-height-term-in-a-four-mark-macroscopic-witness.md). Let $c=\int F\,d\mu$ and $B=|c_\perp|$. For any ambient orthogonal pose the mean squared error of the sampled marks dominates the squared error of their barycenter. At phases $\pi,\pi$ the two reflected barycenters thus obey the same estimate as two fixed poles, namely $\delta_{\rm mat}\ge\min(B,\sqrt2 A)$ for the chosen two stationary side marks at horizontal radii $A$. If the lower phase is $\pi+\eta$, subtract at most
$$
\tfrac12\left|R_{-\eta}\int F(T_\eta p)\,d\mu(p)-c\right|,
\qquad T_\eta=U^{-1}e^{i\eta}U .
$$
The factor is the square root of the lower barycenter's weight. For a measure invariant under the full circle this term is $B|\sin(\eta/2)|$. Uniform measures on a harmonic latitude and a pair of equally weighted antipodal harmonic marks give concrete admissible tests. Any strict half-turn margin persists for sufficiently small independent phase, since this term tends to zero. The unmarked separation still needs its separate geometric certificate on the same physical disk.

For the actual 103rd cap the two numerical fixed points were near material $(r,\theta)=(.42699745,\pi)$ and $(.42716950,\pi)$, far from the literal rigid disk of radius .02. The finer computed fixed point had horizontal offset .7030079031. Using its mark changes the four-mark lower estimate from .31958748 of the measured diameter to .18527511. Differentiating $U(r,\pi)=0$ on the reflection axis gives $\delta r=-\delta(\operatorname{Re}U)/\partial_r\operatorname{Re}U$. A Dirichlet adjoint with the point interpolation functional prices this motion and the explicit world derivative together. The fine numerical derivative along the selected physical direction was 25.16571753; a complete two-sided re-solve at step $.000025$ gave 25.16621463. Source `7804d26a4750c3a622451cceb215661ab5212744`, run `48329520861`, job `148393790587`, artifact `16297568240` (11784 bytes), ZIP SHA256 `7882791d7381a7accd7d44b85a2e52d3f29895f116fc8473fd64af5f0fe0fcc3`.

A separate two-grid inverse evaluation tested 15024 physical marks, including the actual upper and reflected lower endpoints at phases $\pi$ and $\pi+1/64$. On the finer $109\times160$ harmonic solve, the maximum horizontal centroid over complete tested rings was .72310406 and over tested antipodal pairs .80610639. Weighted Procrustes witnesses gave .86104249 for positive rigid orientation and 1.64187436 for negative rigid orientation. Relative to the sampled diameter 3.76475662 these are .22871133 and .43611700. The positive-orientation witness is short of the required .30, while this lower-bound test leaves open larger witnesses from other marks. Inverse-map residuals at the tested targets were below $10^{-11}$ on the fine solve. The source of the physical improvement must account for actual harmonic material marks as well as energy, area and rolling constraints. Source `cc241c91fcd478ff07dfd1375f9174abf0587d6d`, run `48330339043`, job `148396769724`, artifact `16298078577` (454629 bytes), ZIP SHA256 `f23d23f15c6ec0f1bcffd77aed6d5cbfe638c3c5c47810e5c2b59ac07e39cf0b`.

## Short phase intervals on each actual lid

Let the installed disk be fixed up to Euclidean motion, with a material disk and boundary arclength clock continuous from zero. Interior material maps can vary arbitrarily with time. If every induced metric is between $(1-\varepsilon)H$ and $(1+\varepsilon)H$, the composition of the inverse initial parametrization and the later parametrization, expressed on the same physical disk, is $K$-quasiconformal for $K\le(1+\varepsilon)/(1-\varepsilon)$. Indeed the two relative squared length eigenvalues lie between the reciprocal and this upper bound. The ratio of length singular values is at most $K$. Its boundary rotation is the actual clock angle up to sign. Inverting the map changes that sign and preserves $K$.

Suppose the clock reaches absolute lifted angle $\Phi>0$. Take $k=\lceil\pi/(2\Phi)\rceil$. Continuity supplies an actual time with angle $\pi/(2k)$ up to sign. Iterating the single self-map from that time gives a disk homeomorphism with boundary quarter-turn and dilatation at most $K^k$. This iteration uses only the one map at the selected time. By change of variables, either Dirichlet energy of a boundary trace is at most $K^k$ times that of its rotated trace. The directed lower and upper bounds proved above for the actual 103rd disk give $R>1.08952653732065$ in one ordering. Consequently
$$
\varepsilon\ \ge\ \tanh\!\left(\frac{\log R}{2k}\right).
$$
At one ppm this forces $k\ge42872$ and $\Phi<\pi/(2\cdot42871)<0.000036641$. Either lid separately obeys this condition regardless of its initial rigid installation. This bounds the boundary clock angle. A direct numerical bound on all interior material displacements at that tolerance would require an additional estimate.

## Independent lower installation and two terminal phases

A second experiment reused the fine harmonic field of the 103rd world. The lower copy was initially rotated by $\gamma$ before reflection. The upper/lower clocks moved through $\phi,\psi$, each compensated by the opposite rigid rotation on its installed cap. For a cap with horizontal first volume moment $b$, the change in the centered second volume moment from the two-copy cross term has absolute value $2|b|^2|\cos\gamma-\cos(\gamma+\phi-\psi)|/V$, where $V$ is the total enclosed volume. This identity applies when the copies and central connector bound the intended body with constant total volume. It permits the three angles to vary independently. Initial diameter and cross-lid clearance depend on this installation.

Run 48332020927, job 148402809217, screened 1584 installations with nonzero cosine difference, then repriced 14 with the full material marks. The largest tested two-sign lower witness used $(\gamma,\phi,\psi)=2\pi(4,40,56)/96$. Its sampled initial diameter was 3.7455440719. Positive and negative Procrustes RMS witnesses were .8921107835 and 1.1739616774, or .2381792248 and .3134288784 times that diameter. The inverse residual was below $10^{-11}$. The positive witness remains below the target. A lower witness alone gives no upper bound on marked motion. Artifact 16299386594, 5873 bytes, ZIP SHA256 85ce34f0578a7dada71a0079c2db72d7b6964884653fd23d77b5829e10de8ae5.

## Six real world changes after the 103rd disk

Run 48323556912, job 148372368193, took six further physical steps with independent polar tilt and a full three-component comparison tensor. The independent 74148-foot audit measured metric error .4309258564, scaled greatest principal curvature 1.3016872805, local and opposite-lid rolling-ball penetration .121961379 and .031861756, respective sampled diameter and radius 3.7593277665 and .3766846422. The prescribed three-layer chart gave a four-mark lower ratio .3192492683. Its material clock differs from the normalized harmonic clock. The negative half-space clearance was −.0159399202. The old polar chart and initial Fourier traces do not certify the altered disk. This return supplies a new starting physical function to the independent harmonic area, world derivative and two-lid geometry program. Member `double-cap-physical-world-and-orbit-tensor.npz`, SHA256 bc42681e77e161e906902718a83075abbb05f79f3676f8917fc2abba45a558f7, artifact 16299771772, 11358 bytes, ZIP SHA256 c6dbfdcfc24ffca1c936026932bd3bd340906d66f2d692a4f40b5b259f4a44cf.
