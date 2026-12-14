# A finite-amplitude alternating positive waist in the static-to-moving transfer

**Proved, conditional on the static geometric, chart, arithmetic and single bordered-kernel hypotheses below.** The finite-amplitude transfer can use a positive geodesic waist with quarter-shift exchange of its two sides. The waist need not be planar or principal. The new point is the return through its entire positive collar. Separate canonical Dirichlet/Neumann projections at the physical waist would not justify this extension when its mixed second form is nonzero.

No macroscopic static sphere passing these hypotheses is asserted here.

## Static hypotheses and conclusion

Let $X$ be a smooth embedded material sphere with a rotational metric. Retain the half turn, meridian mirror, regular positive pole, unequal polar principal values, smooth analytic radial curvature germ, support separation and spare-regularity requirements of the [single bordered-kernel theorem](./R940-a-single-bordered-kernel-test-transfers-an-arbitrary-smooth-large-angular-sphere.md). Replace its permitted waist setup as follows.

The actual first and second forms are invariant under
$$
                 \mathcal J(x,\theta)=(-x,\theta+\pi/2),                 \tag{1}
$$
where $x=0$ is a geodesic waist and the rotational metric profile is even. There is a whole closed collar $|x|\le a$ on which the second form is strictly positive definite, after the chosen orientation. Beyond it each half has one full negative annulus with two simple transitions, followed by a positive terminal region and the true polar disk.

On the negative annulus and its short positive extensions use the fixed two charts, assignment normalization, fixed optical length and analytic requirements of the [two-ended belt](./R940-a-full-negative-belt-between-two-independent-positive-ends.md) and the [elliptic-waist transfer](./R940-from-a-static-sphere-with-an-elliptic-waist-to-changing-images.md). The positive extensions stop before the retained whole waist collar. Require the two shifted gaps (2) of the two-ended belt and its quadratic optical hypothesis. These sufficient assumptions are not claimed minimal. The material assignment is fixed throughout the waist collar and through a free positive band on the polar side.

Take four real metric-control tensors in a fixed positive polar band outside both the extension and the disk, two in each meridian parity, with their copies under (1). Use the genuine disk and the usual area-weighted omission of its mixed mean. The four rows are one optical row, one fixed geometric integral gauge in a free positive band, and the two physical Cartesian polar observations. Use the fixed-support gauge of the [nonplanar closed reduction](./R940-an-exact-closed-sphere-reduction-with-no-planar-waist.md), rather than a canonical component asserted to vanish at the waist.

Require the homogeneous, order-zero geometric differential, with these four controls and rows and with the **whole positive-collar transmission**, to have zero kernel. Finite internal variables and compatibility rows representing the collar are included in this test. They are described below and are not extra physical control outputs. This is the only spatial injectivity hypothesis.

Then for every $\eta>0$ there is one metric $\widehat g$, differing from the initial rotational tensor only in arbitrarily small polar neighborhoods, and actual $C^2$ embeddings $F_t$, continuous in the $C^2$ topology for $0\le t\le1$, such that
$$
 F_t^*e_{\rm Eucl}=\widehat g,\qquad
 \sup_t\|F_t-X\circ T_{\pi t/2}\|_{C^2}<\eta,\qquad
 \delta_{\rm E}(F_s,F_t)\ge c|s-t|,\quad c>0.                            \tag{2}
$$
All choices, including the new metric, are made once for the whole interval. Strict reach and marked-distance margins of the static angular movement consequently pass to this genuine image-changing motion.

## The actual positive-collar boundary problem

First work in the half-turn class, so tensor coefficients have period $\pi$ and $\mathcal J$ is an involution. The collar remains a full two-sided physical region, not a substitute planar cap.

In an orthonormal meridian/angular frame let $a,m,n$ denote the angular, mixed and meridian entries of its positive second form. For variations $p=\delta a,q=\delta m$, Gauss eliminates $\delta n$. The principal part of the two Codazzi equations is
$$
 \partial_x\binom p q
  =\frac{s}{r}
    \begin{pmatrix}0&1\\-n/a&2m/a\end{pmatrix}
       \partial_\theta\binom p q,                                     \tag{3}
$$
up to the orientation of $x$. Its eigenvalues are
$(m\pm i\sqrt{an-m^2})/a$, uniformly off the real axis on the fixed collar. Prescribed strain and the remaining terms form the inhomogeneous and lower-order parts.

The symmetry gives
$$
 a(-x,\theta+\pi/2)=a(x,\theta),\quad
 n(-x,\theta+\pi/2)=n(x,\theta),\quad
 m(-x,\theta+\pi/2)=-m(x,\theta).
$$
Hence the principal matrix on the other side is $-PCP$,
$P=\operatorname{diag}(1,-1)$, and the full differential has this tensor equivariance. Prescribe $p$ at the upper outer edge and its translated copy at the lower edge. Solve on the entire collar in the equivariant class. The geometric tensor then has all required waist jets; no component normalization at the waist is confused with a physical trace.

The scalar Dirichlet component is complementing at both outer edges: the first component of either eigenvector in (3), normalized as $(1,\lambda)$, is nonzero. Uniform ellipticity on the compact collar gives a Fredholm boundary problem. It can also be constructed by the positive-mode argument in the [arbitrary positive-strip proof](./R940-the-positive-strip-can-have-arbitrary-elliptic-coefficients.md): use the two positive propagators, prescribe the first component at both ends, and retain the angular mean. The separated roots give the high-frequency inverse, leaving only finitely many low components.

Deform the positive principal form through positive forms to a constant one, preserving (1), and deform lower-order coefficients to zero. Complementarity and equivariance persist. The constant model is Cauchy–Riemann after a fixed rescaling. With upper real trace $f$, the lower trace is $f(\theta+\pi/2)$. Their means agree. For the homogeneous equation the harmonic real part therefore has zero total flux and admits a periodic conjugate. For general equivariant sources write the two equations as $p_x=q_\theta+h$ and $q_x=-p_\theta+k$ after rescaling. The source $h$ is odd under (1) and $k$ is even. Thus $\langle p\rangle_x=\langle h\rangle$ is odd in $x$, giving exactly the required equality of the two end means. Also $\langle q\rangle_x=\langle k\rangle$ is even and its unique odd solution has $\langle q\rangle(0)=0$. On nonzero modes the scalar Dirichlet solve and the first equation recover the periodic conjugate. Its remaining constant is uniquely fixed by anti-invariance of $q$ under (1). Equivalently, each nonzero Fourier component is an even or odd hyperbolic-cosine/sine solution with nonzero Dirichlet denominator. The mean real part is constant and the mean conjugate is zero. This model is bijective, including its mean, so the actual collar problem has index zero.

Choose a parametrix and complementary finite kernel and range spaces at the actual collar, respecting the finite symmetries, and keep these spaces fixed nearby. The augmented collar problem is invertible after adding its missing range coefficients and prescribing its kernel coordinates. In the global system set the range coefficients to zero by their compatibility equations, and retain the kernel coordinates as unknowns. There are equally many. They represent genuine homogeneous collar variations and solvability equations; no auxiliary strain source is left on the physical surface.

## The one-sided return and the opposite edge

At the upper outer edge the effective return has the one-sided principal symbol of an ordinary positive exterior. In the positive-strip normalization its decaying root for signed frequency $\sigma$ is
$$
 \lambda_- = i\sigma I/2-\sqrt{T-E-I^2/4},\qquad
 \beta_\sigma=\frac{\lambda_-+\sqrt T}{\lambda_--\sqrt T}.               \tag{4}
$$
The square-root argument is positive, so $|\beta_\sigma|<1$ uniformly on this compact edge. This is the incoming/outgoing normalization of the linked positive-strip operator at an ordinary positive cut. In physical variables one first removes the mixed-entry drift from the corresponding conormal derivative. It is not a formula for the bare physical $q$ at a nonprincipal waist, and pointwise $|\beta_\sigma|<1$ is not asserted to be contraction in an absolute Fourier multiplier norm.

To account for the other edge, freeze the angular variable and diagonalize the positive first-order system across the collar. The two roots have real parts separated from zero. Forward/backward propagators and each fixed angular derivative decay exponentially across a fixed positive distance, with polynomial frequency factors absorbed. The diagonal boundary response has (4) as leading term. Differentiating the variable diagonalization or retaining lower-order terms costs one inverse angular frequency. The convolution construction and fixed-bandwidth comparison in the arbitrary positive-strip proof consequently give an order-minus-one remainder in the one-sided return. Response from the disjoint other edge is smoothing. For smooth variable coefficients, gain of every prescribed finite number of derivatives suffices; no global analytic exponential estimate is needed.

These conclusions hold in the belt's absolute Fourier norms. For the order-minus-one part their Fourier matrix obeys, for every available $N$, $|K_{kl}|\le C_N\langle k-l\rangle^{-N}\langle l\rangle^{-1}$. The cross-edge part has arbitrary additional decay in the input and output frequencies. Smooth symbol coefficients therefore have arbitrarily summable angular bandwidth tails after sufficiently many derivatives. On bounded bandwidth, an inverse frequency makes the diagonal remainder compact, and arbitrary gain makes the cross-edge remainder compact. Quarter translation multiplies each Fourier coefficient by a number of modulus one; composing the cross-edge response with it preserves compactness. Finite means, kernel coordinates and compatibility rows add finite-rank modifications.

Thus the collar supplies precisely a smooth multiplication symbol (4) on each angular sign, modulo compact maps and balanced finite rows. This is a permitted positive return of the two-ended belt. A nonzero physical mixed entry cannot justify bare canonical plus/minus projections; the whole collar avoids that step.

## The full spatial inverse and physical closing

Use this return at one positive end of the negative annulus, and the true disk return at its other end. The two-ended belt gives an index-zero integral formulation. Its two negative propagators, cut matching, mean equations and arithmetic shifts are unchanged. The finite collar variables preserve the index. Four specified controls and four rows also preserve it. The stated zero-kernel test therefore gives the order-zero inverse.

High estimates and low perturbation estimates follow as in the elliptic-waist transfer. On the collar use the uniformly elliptic estimates above with fixed finite complements. On the negative pieces use the existing grouped-source estimates, two fixed shifted propagators and material-assignment inverse. Join by fixed smooth cutoffs. The losses are finite and are covered by choosing spare orders before the construction. Here analytic parameter dependence requires a separate check; it does not follow from smooth angular coefficients or from compactness. Keep the physical collar coordinates, its background coefficients, the fixed quarter translation and the finite complementary spaces fixed. The collar differential depends on the small state and load through finite differentiation, multiplication and reciprocals with denominators bounded away from zero. These operations are holomorphic on the complexified Banach spaces with the same spare orders. The augmented operator at the background has an inverse; its inverse nearby is given by the convergent Neumann series in the order-zero operator norm. For the index argument the real positive homotopy may use real tensors; for the analytic parameter solve the finite insertions and functionals are instead the complex-linear extensions of those chosen once at the real background. No adjoint depending on the state, conjugation of a complex parameter, or moving orthogonal spectral projection is used. Include the state dependence of the conormal and Dirichlet trace conversion in the operator. Elliptic differentiation and the Fourier convolution estimates give, in its order-zero trace formulation, the same one-high-factor perturbation bound as (4) of the large-background proof, with a fixed finite additional derivative allowance. Absorb its small high-field coefficient at the fixed low neighborhood. The high estimates and the inverse identity then give the same dependence at each prescribed higher order. In the large-background construction the complex phase enters the small loads and the terminal disk map. No fixed smooth angular coefficient of the collar is evaluated at $\theta+i\tau$, and its quarter shift is not a variable complex translation. The loads remain uniformly small on the whole closed critical strip, so this one complex neighborhood suffices. This proves the required analytic dependence, while real angular conjugation uses the ordinary finite-order tame estimates. Smoothness alone would not justify a complex translation of a general collar coefficient.

At every real nonlinear iterate use tensors on the whole collar satisfying (1), and smooth there with a finite-group averaged kernel. This preserves all waist jets. Fixed cutoffs and the usual positive-extension smoothing handle the overlaps. The assignment stays fixed on the collar. The gauge has fixed support away from direct loads and assignment changes. Neither smoothing nor differentiation creates a new waist Lie term or an untracked boundary equation.

The physical period argument does not require small amplitude. At the embedded background development under $\mathcal J$ is an improper rigid motion $Z\mapsto OZ+b$, with fourth power identity and nonidentity square. Averaging an orbit gives a fixed point. If $O^2$ were identity then the square of the rigid motion would be identity too, contrary to injectivity of the material half turn. Thus the eigenvalues of $O$ are $-1,i,-i$. Nearby, $I-O$ has a bounded inverse. Put the origin on a fixed bounded development path, so $b$ and $(I-O)^{-1}b$ are bounded. The full-circuit translation is
$$
                    (I-O^4)(I-O)^{-1}b.
$$
It is controlled by the rotational period defect. A sufficiently small true positive polar disk has nonzero boundary vector area. The nonplanar reduction's area-weighted mixed-mean argument therefore forces the omitted scalar to vanish, also in the linearized compatible problem. The collar and the two turns add no independent loop or translation condition.

## One tensor and changing images

The rest of the single bordered-kernel theorem now applies without its old restriction on the position of the interchanging interface. Its inputs are the spatial inverse, true period conclusion and unchanged positive polar region.

Exterior cutoff strains and observations complete the finite list of regular polar stress jets from this inverse. The unequal positive pole and analytic radial germ are unchanged. The preliminary real polar preparation, persistence of the jets and finite-order phase inverse use this local disk, the bounded exterior response and translation covariance. The collar respects covariance because translation commutes with $\mathcal J$; meridian mirror conjugates it to its inverse, the same operation in the half-turn class. Finite collar coordinates are solved within the spatial system at each phase and are not extra unresolved phase functions.

Apply the fixed finite-order preparation and actual phase iteration of the single bordered-kernel proof. Vanishing of the original four metric-control outputs gives one material tensor after restoring the assignment. The non-Lie polar input and simple-turn Killing-field argument yield the positive image-distance constant in (2). Successively small preparations and final phase amplitude give the required $C^2$ proximity, including the necessary first phase derivatives of position. Compact stability of the embedded normal layer and the uniform-position estimate for optimized marked distances pass all strict geometric margins.

This proves the conditional finite-amplitude transfer for the positive alternating nonplanar waist. It supplies neither a large static embedding nor its kernel and arithmetic checks. The current finite GC approximants have not been shown to satisfy these hypotheses. In particular their spatial smoothness and the analytic metric requirements on the negative region must be checked on the eventual static input, not inferred from a small sampled Gram error.

## Replacing the kernel test by one truncated optical variation

There is a more local sufficient hypothesis. Keep all static geometric, chart, arithmetic and regularity assumptions above, but discard the chosen four controls, the scalar gauge and the entire bordered-kernel test. Let $D$ be the closed central region between the two **outermost** parabolic circles. Thus $D$ contains the positive waist collar and both negative annuli up to their outer turns. Suppose there is a smooth single-valued infinitesimal isometry $V$ of $X|_D$, with the half turn and exchange (1), such that its physical second-form variation has nonzero value under the single optical row of the half-annulus. One may take the mirror-even part. The variation can have arbitrary true boundary data; it need not extend isometrically to either pole.

Then conclusion (2) still follows. This hypothesis concerns an actual displacement on the whole indicated region, not just a formal local shape solution or a nonzero entry at one point.

Here is the reduction, including why the earlier optical criterion applies to the new collar. Remove all physical controls, optical rows, pole prescriptions and gauges. Keep the full collar transmission and the true disk, with the one area-weighted mixed omission. The unbordered geometric operator has index zero by the two-ended belt and the collar argument above. Its physical kernel $U$ is finite dimensional, of dimension $k$. Internal Grushin coordinates are included with their compatibility equations and hence represent actual collar solutions; they are not independent spurious elements of $U$.

The regularity argument of [positive-collar detection](./R940-a-positive-collar-detects-the-whole-unbordered-geometric-kernel-through-any-number-of-simple-turns.md) carries over. Angular translation commutes with the fixed quarter shift. The new local elliptic operator, its trace conversion and its finite fixed insertions have smooth angular conjugates in the order-zero norms, with every needed finite derivative. Kernel and complementary elliptic fields on the fixed collar are smooth by elliptic regularity. Applying the fixed-range projection argument to the whole physical problem therefore gives smoothness of every element of $U$, including through the collar. Its period is physically zero by the preceding rotation/translation calculation with free polar values; no gauge or optical condition was used for that calculation.

An element of $U$ vanishing on any open terminal positive band is zero on that entire positive end by elliptic continuation. The two-sided simple-turn continuation in the cited detection theorem crosses first the outer turn into the negative annulus and then its inner turn into the central positive region. Both turn charts have exactly the required vanishing coefficients and regularity. The ordinary elliptic continuation across the full central collar and exchange (1) finish the argument. Hence restriction of $U$ to any such open band is injective. The independent closed-surface stresses $\operatorname{cof}_g L$, for $L\in U$, and index zero then give $k$ compact metric tensors detecting the whole cokernel, as in that theorem. These are physical strains, not artificial collar right sides.

It remains to use the optical variation even if it does not extend isometrically to a positive neighborhood of $D$. The proof of [dropping the positive collar from the optical test](./R940-the-positive-collar-can-be-dropped-from-the-optical-test.md) applies here with one optical coordinate. For completeness its argument uses the just established unbordered inverse, tests supported on the connected outer positive end, elliptic continuation of the associated homogeneous stress there, and smooth extension of the displacement across the outer parabolic circle with strain flat at that circle. The forcing bound has no division by Gaussian curvature, so cutting a flat strain away from the circle converges in the required finite norm. Nothing in that argument removes or changes the retained central region. It therefore proves equality of optical images with and without any sufficiently short outer positive extension for this $D$ too.

Let $L$ denote the optical row on $U$ and put $\ell=\operatorname{rank}(L|_U)$, either zero or one. The [truncated optical construction](./R940-an-optical-variation-on-a-truncated-sphere-suffices-for-exact-image-change.md) now uses, in ordered disjoint fixed positive bands, $k-\ell$ physical integral gauges separating $\ker(L|_U)$; $1-\ell$ cutoff displacement strains supplying the remaining optical direction; $k$ cokernel-detecting metric tensors; and two cutoffs of local regular polar variations supplying the two physical pole entries. The controls and rows both number
\[
                         m=k+(1-\ell)+2 .
\]
In the homogeneous bordered problem the stress pairings kill the $k$ cokernel control coefficients. Taking the optical row modulo $L(U)$ kills the $1-\ell$ optical coefficients. The gauges then kill the remaining element of $\ker(L|_U)$, and the two polar rows kill the last two coefficients. The resulting square border is invertible. This is a proof of the existence of an appropriate finite border, without estimating $k$ numerically.

The support order, fixed geometric gauges and all physical period conclusions are those used in the new collar transfer. The exterior polar observation completion and the nonlinear phase argument permit this arbitrary finite number $m$ of outputs, exactly as proved in the truncated optical construction. Vanishing of all those outputs leaves one common metric. Thus (2) follows under the single truncated optical hypothesis.

This corollary does not prove that the optical derivative is nonzero at an arbitrary background. The separate stationary-profile perturbation argument currently registered for a planar negative waist is not invoked for this positive nonplanar setup. Nor has the required variation been certified for any current large numerical candidate.
