# Global shape pressure for the two complete disks and a zero-defect stationarity criterion

Consider the two actual disks of a closed physical sphere cut along its registered flat waist. The boundary values on each disk are $f(s)=e^{2\pi i s/P}$. All variations used below are supported off the fixed material collar. On each disk solve $\Delta_h U=0$ with boundary $f$. We identify $U$ with two real scalar functions. Its image is the closed unit disk and its interior is mapped diffeomorphically there, by uniformization and the Radó–Kneser–Choquet theorem. Use the convention $B_{ij}=N\cdot\partial_i\partial_j F$, $H=\frac12\operatorname{tr}_h B$. Fix a positive area scale $A_*$ for each disk once for all variations.

Define
$$
 E=\tfrac12\int |dU|^2dA,\quad M_{pq}=\int U^p\bar U^q\,dA,\qquad
 J=\frac{E}{\pi}-1+\frac{\beta}{2A_*^2}\sum_{p\ne q}4^{-p-q}|M_{pq}|^2,\qquad \beta>0 .
$$
Here and below $p,q\ge0$. The two-disk objective is the sum of the hemispheric objectives. Its zero set is exactly the registered intrinsic circle condition, by [the complete disk criterion](R940-two-harmonic-disks-and-their-area-moments-characterize-a-whole-sphere-with-the-registered-circle-action.md). The area scale is fixed so a variation of the physical area is fully counted.

### One adjoint for all the area moments

Let $\mu=U_*dA$. Introduce the real potential
$$
 \Phi(z)=\frac{\beta}{A_*^2}\int_{\mathbb D}
 \left(\frac1{|1-z\bar w/4|^2}-\frac1{1-|zw|^2/16}\right)d\mu(w).
$$
The kernel is the sum of the off-diagonal monomials $4^{-p-q}z^p\bar z^q\bar w^p w^q$. It and all its derivatives converge near the closed disk. In particular $\Phi$ is real analytic, and $\int\Phi\,d\mu=2J_{\rm area}$. Solve the single two-real-component problem
$$
 -\Delta_h Z=\nabla_{\mathbb R^2}\Phi(U),\qquad Z|_{\partial D}=0 .
$$
For a symmetric tensor write $T^\circ=T-\frac12(\operatorname{tr}_hT)h$. Products of derivatives below sum over the two real components. Define
$$
 S=\Phi(U)h-\pi^{-1}(dU^\top dU)^\circ+
                  2\,\mathrm{sym}(dU^\top dZ)^\circ .
$$
Then $\operatorname{div}_h S=0$, $\operatorname{tr}_h S=2\Phi(U)$, and any interior physical velocity $V$, with normal component $w=V\cdot N$, satisfies
$$
 DJ[V]=\tfrac12\int\langle S,\dot h\rangle\,dA
      =\int w\,\mathcal P\,dA,\qquad
 \mathcal P=-S:B
 =\pi^{-1}B^\circ:(dU^\top dU)-2H\Phi(U)
                     -2B^\circ:\mathrm{sym}(dU^\top dZ).
$$
For the proof, vary the Dirichlet form under a metric increment $k$. Its tensor density varies by $\frac12(\operatorname{tr}_h k)h^{-1}-k^\sharp$. The weak harmonic equation eliminates the derivative of $U$ in the energy. In the mass variation, $\int \nabla\Phi(U)\cdot\dot U$ equals $\int dZ:d\dot U$; testing the varied equation by $Z$ gives the last trace-free term. In two dimensions the divergence of $\mathrm{sym}(du\otimes dz)^\circ$ is $(\Delta u\,dz+\Delta z\,du)/2$. Thus the Poisson source cancels $d(\Phi(U))$. Finally $\dot h=\mathcal L_{V^\top}h-2wB$ and the tangential part integrates to zero. This stress is globally divergence-free regardless of whether the physical shape is stationary. A single expanded moment array supplies the one combined right side.

On any region admitting two-sided shape variations, $\mathcal P$ different from zero gives a strictly descending complete-domain objective. At a smooth state, $w=-\chi\mathcal P$ with a nonnegative interior cutoff has work $-\int\chi\mathcal P^2$. It can also be tested with smooth compactly supported spatial vector fields whose normal components approximate this choice in the integral. Thus one need not differentiate the normal of a merely $C^2$ parametrization to generate a $C^2$ physical perturbation. If a geometric constraint is active, the candidate must lie in its actual one-sided feasible cone and admit a finite feasible step.

### When an interior stationary shape is an exact carrier

Suppose the following conditions hold on **each** disk of a smooth stationary physical sphere.

1. A free open patch is extrinsically umbilic and $H$ never vanishes there.
2. A second free patch is nonumbilic and is not isothermic on any open subpatch. It suffices that the argument of its nonzero second-fundamental-form Hopf coefficient has nonzero distributional Laplacian throughout a small conformal chart, in the sense that it cannot be harmonic on any subpatch. The same disqualification follows from nonzero classical Laplacian on such a chart.

Here “free” means that every sufficiently localized smooth spatial variation representing a normal test function is allowed in both signs for some nonzero time. An imposed spherical patch whose coordinates or shape have to stay fixed does not satisfy this hypothesis.

Stationarity gives $\mathcal P=0$ on both patches. On the umbilic patch $\mathcal P=-2H\Phi(U)$, so $\Phi$ vanishes on an open subset of the image disk. Real analyticity gives $\Phi\equiv0$, and $2J_{\rm area}=\int\Phi\,d\mu$ then forces all nonradial moments to vanish. Also $Z=0$. The trace-free stress of a harmonic map from a surface is the real part of a holomorphic quadratic differential. Its pairing with $B^\circ$ now vanishes on the second patch. If this holomorphic differential is nonzero, it is nonzero on a smaller simply connected neighborhood, where its holomorphic square root defines a conformal coordinate. In that coordinate the vanishing pairing puts $B^\circ$ in the orthogonal trace-free line. A fixed rotation of the coordinate by $\pi/4$ makes $B$ diagonal there, furnishing conformal curvature-line coordinates. This contradicts the second hypothesis. The harmonic Hopf differential is therefore zero on the entire disk. The degree-one map $U$ is conformal and $E=\pi$. Applying the argument on both disks gives the exact whole carrier. Equivalently it is enough to know that no nonzero holomorphic quadratic differential on the whole disk has the stated orthogonality on the permitted free set.

This supplies a sufficient way to prove the [attained variational minimum](R940-a-minimizer-of-the-two-disk-symmetry-defect-exists-among-thick-spheres-with-a-geometric-mean-curvature-budget.md) equals zero. One must prove these geometric and feasible-variation hypotheses at a minimizing limit, or exclude its alternative nonzero equilibrium by another argument. A freely chosen initial patch can lose its umbilicity under descent. Intrinsic positive constant curvature of a locked spindle alone supplies neither hypothesis. Diameter, reach, regularity budgets and physical hard data can create constrained stationary points. The sixteen-step shape has not been shown to meet the zero-defect stationarity assumptions.

There is also a finite controllability statement at the umbilic patch. A supported normal variation there changes the metric by the conformal tensor $-2Hw\,h$, so the harmonic register has zero first variation everywhere in the disk. For any finite independent list of real and imaginary off-diagonal monomials $\phi_j(U)$, after keeping one representative for each complex conjugate pair, the area moment increments are $-\int 2Hw\phi_j(U)dA$. Their Gram matrix
$$
 C_{ij}=\int\chi(2H)^2\phi_i(U)\phi_j(U)\,dA
$$
is positive definite for nonnegative $\chi$ positive on an open subpatch. A real polynomial with zero weighted norm vanishes on the open set $U(\{\chi>0\})$ and hence identically. This gives a constructive finite right inverse by solving $C$ and taking a linear combination of $-2\chi H\phi_j(U)$. Actual finite nonlinear targets near the base follow by the finite-dimensional implicit function theorem, with corresponding border and geometric margins. There is no degree-independent bound on this inverse in the argument.

### Reproducible complete physical diagnostic

The first actual run restores the entire sixteen-step parent world, solves the two P1 problems on each material disk, assembles the full nodal derivative by differentiating the triangle stiffness and lumped physical area, and compares against a fresh finite difference through both full disk solves. The discrete boundary is its true polygon of area $A_\partial$; the discrete energy baseline is $A_\partial$, while the smooth continuum statement uses $\pi$. The finite diagnostic uses $1\le p+q\le8$, $\beta=32$ and $A_*$ equal to the original area of each P1 disk. The pressure is a global material load; the finite polygon, lumped moments and nodal derivatives carry no one-ppm continuum certification. [Physical source](../scripts/r940_descend_the_complete_two_disk_registration_energy_and_pushforward_area_on_the_sixteen_step_closed_shape.py) · [run 47916243893](https://github.com/Rogerhu12/math-research-public/actions/runs/47916243893).

Each half has 270593 material vertices and 540928 triangles. The fundamental harmonic maps have no reversed discrete faces. The respective relative energy excesses are $.0014318455073984993$ and $.0014318455074047165$, and the largest normalized nonradial moments are $.010791904620670026$ and $.010791904754426235$. The total objective is $.0033470805767582224$. The full discrete derivative for the first real physical field was $-.0002567934462$ versus the independent centered value $-.0002567902094$, a relative difference of $1.261\times10^{-5}$. All 18 finite trial sizes for that field violated a geometric pencil, including a violation of $30.6943$ at $2^{-17}$. Its completed harmonic potentials, adjoints, loads, field and checks are held in artifact 16100664929, 72884736 bytes, SHA-256 50790952b20b108bfaf60619411e7b0d506fba86e3350d4a1c769bb9ab2ef26d. The continuation recovers those fields and chooses a new physical control supported in world regions separated from the original hard-mask transition. It does not replay the preceding solve.
