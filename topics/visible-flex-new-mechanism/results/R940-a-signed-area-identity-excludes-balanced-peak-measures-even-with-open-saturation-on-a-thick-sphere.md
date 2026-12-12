# A signed area identity excludes balanced peak measures even with open saturation on a sphere

**Proved.** Let $F$ be a spatial $C^{1,1}$ immersion of a material sphere, $g$ a Lipschitz positive comparison metric, and let the maximum relative spectral error be $0<E<1$. Suppose some point is strictly below this peak. Write $G=dF^tdF$ and fix a continuous unit normal $n$. Use two subsets of the sphere:
$$
 \begin{split}
 I&=\{G=(1+E)g\}\cup\{G=(1-E)g\},\\
 B&=\{ \text{the two relative eigenvalues are }1+E,\ 1-E\}.
 \end{split}
$$
Assume

1. $I$ is empty, or every point of $I$ has a neighborhood on which $F$ is $C^2$ with strictly definite second form.
2. There are a constant vector $b$ and a scalar $a$ with $(aF+b)\cdot n>0$ on $B$. This is vacuous for empty $B$.

Then a smooth actual position velocity strictly reduces all active signed lengths to first order. This applies to open sets of complete double saturation and allows singular stresses, without any bounds on the area of the peak. The affine sign test includes the usual positive support function and graph tests but is required **only on $B$**. The two assumptions can be checked separately for each maximizing pose. The full continuous-time and protected-annulus consequences are given below.

## A compactly supported primitive

Suppose separation gives the [two equilibrium populations](./R940-thin-active-sets-cannot-arrest-the-entire-closed-motion-at-a-fixed-metric.md). In oriented planar coordinates on the sphere minus a point of strict slack write $S_\pm$ for the contravariant positive semidefinite tensor measures including density, $S=S_+-S_-$, and
$$
                J^i=F_j S^{ij},\qquad \partial_iJ^i=0 .
$$
They have compact support. Near an isotropic peak only its own sign can occur by continuity. Under assumption 1 testing there with the unit normal times an arbitrary cutoff shows that the second form contracts to zero with the corresponding measure, since the derivative of the cutoff contributes a normal vector orthogonal to $dF$. Definiteness implies zero mass on a neighborhood. Consequently on the entire remaining compact support the two eigenlines are simple. Locally write
$$
              S=u\otimes u\,\mu_+ -v\otimes v\,\mu_- ,
$$
with Lipschitz $g$-unit eigenvectors in descending order and $\mu_\pm$ the nonnegative trace measures. All needed estimates hold in a finite cover. Put $\mu=\mu_++\mu_-$. It is atomless. Indeed a compactly supported vector test of the form $r\psi((x-x_0)/r)$ with arbitrary first derivative at the origin shows $J(\{x_0\})=0$ as $r\downarrow0$. The immersion and the two independent lines imply both masses there vanish.

Take a nonnegative smooth mollifier of radius $r$ and integral one, positive on the concentric ball of half radius, and denote convolution by subscript $r$. There is a smooth vector field $V_r$ on the plane, constant zero outside a fixed large ball, satisfying
$$
                   (V_r)_1=-J_r^2,\qquad (V_r)_2=J_r^1 .
$$
Indeed the right side defines a closed one-form and vanishes outside the ball. Moreover $\|V_r\|_2\le C\mu(\mathbb R^2)$: for each component bound its absolute value by the line integral of the absolute first derivative and also by the corresponding vertical integral, multiply these two bounds and integrate. Also
$$
          r^2\|\mu_r\|_2^2
          \le C\mu(\mathbb R^2)\sup_x\mu(B(x,r))=o(1)               \tag{1}
$$
by compactness and absence of atoms.

Let $H=aF+b$. The signed area integral
$$
                   L_r=\int H\cdot((V_r)_1\times(V_r)_2)
$$
tends to zero. To see this, integration by parts yields
$$
     2L_r=\int V_r\cdot\big[H_1\times(V_r)_2-H_2\times(V_r)_1\big].
$$
The bracket equals $a(F_1\times J_r^1+F_2\times J_r^2)$. Before convolution $F_i\times F_j S^{ij}=0$ by symmetry. The commutator is bounded by $Cr\mu_r$ by Lipschitz continuity of $dF$. Use (1) and Cauchy–Schwarz. The argument also works for constant $H$.

## The opposite populations have vanishing mollified product

The area vector is $J_r^1\times J_r^2$. Expand it bilinearly in the two mollifier variables $y,z$ and symmetrize. For a pair of population vectors $p=p(y),q=q(z)$ with signs $\epsilon,\delta$, the integrand against the two positive measures and kernels is
$$
 \tfrac12\epsilon\delta\,\det(p,q)\,
               H(x)\cdot\big(dF_y(p)\times dF_z(q)\big).           \tag{2}
$$
For the same sign both alternating factors are $O(r)$ by the local Lipschitz choice of the same eigenline, giving total error $o(1)$ by (1). For opposite signs the unsigned product before the factor $\epsilon\delta/2$ has a common strictly positive lower bound for all sufficiently small $r$. Indeed any subsequential contact is on $B$ and the limiting product there is
$$
                \det(u,v)^2\,H\cdot(F_1\times F_2)>0
$$
in coordinates oriented according to $n$. Compactness supplies uniformity, independently of the choices of vector signs. When there is no contact the mixed term is absent for small radii. Thus
$$
                   \int (\mu_+)_r(\mu_-)_r\ \longrightarrow\ 0.     \tag{3}
$$
In particular the two measures are mutually singular: any nonzero common submeasure would have its mollified squared $L^2$ norm bounded below on a fixed bounded domain by its total mass and Cauchy–Schwarz.

Mutual singularity alone does not yet give separate equilibrium. The following argument handles possible transfer of force across the two supports.

## Truncation excludes force transfer at singular interfaces

Use the [Lipschitz flow coordinates and transport of the measures](./R940-a-positive-error-plateau-needs-area-concentration-or-unbounded-metric-gradients-with-no-time-compactness-assumption.md) around each point of their common support. In a smaller rectangle the transported common divergence is a measure $T$ satisfying
$$
           T=\partial_x A=\partial_y D,\qquad |T|\le C(|A|+|D|),
$$
where $A,D$ are the two sole vector components. Their total variations are comparable to the pushforwards of $\mu_+,\mu_-$. This follows from bounded nonzero speeds, the local simplicity, and the positive surviving derivatives in the flow-coordinate approximation. The $C^{1,1}$ argument there only requires Lipschitz eigenlines. In particular $|A|,|D|$ are mutually singular and
$$
                       \int_K (|A|)_r (|D|)_r\to0                  \tag{4}
$$
on compact subrectangles $K$. Indeed the left side is bounded by $Cr^{-2}$ times the $\mu_+\otimes\mu_-$ mass of original pairs separated by at most $C'r$, by the inverse Lipschitz bound. This is bounded by a constant times the integral in (3) with radius $4(C'+1)r$, using the positive lower bound of the rescaled mollifier on a smaller ball.

For a fixed $\eta>0$ apply the Lipschitz map $P_\eta(w)=(1-\eta/|w|)_+w$, extended by zero, to $A_r$. Its differential has norm at most one and vanishes for $|w|<\eta$. On smaller rectangles the chain rule gives almost everywhere
$$
 |\partial_x P_\eta(A_r)|
 \le C (|A|)_r+C\eta^{-1}(|A|)_r (|D|)_r .
$$
This uses $|A_r|\le (|A|)_r$ on the part with $|A_r|\ge\eta$. Also $|P_\eta(A_r)-A_r|\le\eta$. Against any smooth compactly supported vector test $\psi$, let $r\downarrow0$ and use (4) to obtain
$$
              |\langle T,\psi\rangle|
                 \le C\int |\psi|\,d|A|+\eta\int|\partial_x\psi|.
$$
Let $\eta\downarrow0$. Similarly $|T|\le C|D|$, hence $T=0$ by mutual singularity. Outside the common support this is automatic. Separate equilibrium contradicts testing each current with $F$, since the two trace masses sum to one. This proves strict descent.

## Consequence for the actual fixed-input search

For spatial $C^2$ families apply the finite time cover, partition of unity, symmetry averaging and small actual step of the fixed-metric descent proof. Tests at different maximizing times may use different affine fields. For the [two exact collars and two free annuli](./R940-finite-direction-descent-on-both-remaining-annuli-of-one-thick-motion-with-exact-collars.md) one can restrict the velocities away from the exact regions and approximate by the same rational spatial list.

More precisely, in the [finite-prefix search](./R940-a-positive-error-plateau-needs-area-concentration-or-unbounded-metric-gradients-with-no-time-compactness-assumption.md) with uniform geometric margins and bounded material derivatives of the first forms, a positive error plateau requires a maximizing individual $C^{1,1}$ limit snapshot with at least one of the following properties:

* there is an isotropic peak outside the open $C^2$ strictly elliptic part;
* the convex hull of $\{(F\cdot n,n):x\in B\}$ in $\mathbb R^4$ contains the origin.

Indeed the latter alternative is exactly failure of strict separation in assumption 2 for nonempty compact $B$. Each limiting pose has a slack point on the protected data. If neither property occurs at any maximizing limit, the compact snapshot and positive-weight argument there gives a uniform decrement for all late iterations, a contradiction. There is no assumption here that the double-peak set has empty interior or that the poses have a uniform temporal modulus. The bounds needed along the whole search and the exclusion of these remaining alternatives for the given physical surfaces remain open.