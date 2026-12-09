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
