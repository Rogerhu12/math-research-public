# A whole-angle inverse with one pole condition at both actual height disks

Take either [actual Dirichlet disk](R634-both-real-height-traces-on-embedded-round-metric-disks.md). Use its own spatial edge $C$ as initial curve. The incident edge has the same height $f$ but need not have this same spatial shape. Write $w,m$ for the radius and slope at the edge, $p$ for the axial direction, $V=C'/w$, $j=|V'|$, $B=V\times V'/j$, $v=p\cdot V$, $z=p\cdot N$, $Q=w\,II(V,V)>0$. Functions below are real and invariant under the marked dihedral group of order six. Fix $k\ge1$ integral and $0<\alpha<1$.

Let $L$ be the differential of the [conormal height mismatch](R634-independent-jets-of-the-full-remaining-height-derivative.md) in the free binormal direction $\dot C=-BG$, with **all** $G\in C^{k+2,\alpha}$. The disk responds to the changed height with its entire metric fixed. Write $\mathfrak a(G)$ for the pole height variation of that disk. Then
$$
 G\longmapsto \left(LG,\mathfrak a(G)\right)
 : C^{k+2,\alpha}\ \simeq\
 \left\{r\in C^{k,\alpha}:\int_0^{2\pi} Qz^{-2}r\,d\theta=0\right\}\times\mathbb R .       \tag{1}
$$
This assertion does not assume that all such velocities can be produced by a radial pulse.

## Turning and index

Let $T$ be the unit horizontal tangent and $a=\sqrt{1-v^2}$. For a nearby curve of speed $w$ with horizontal bearing $\phi$ set
$$
 \mathcal T=\phi'-\frac{m+b v'/(1-v^2)}{\sqrt{1-v^2-b^2}},
 \qquad b=\partial_\nu F,                                                    \tag{2}
$$
where $F$ solves the Dirichlet problem with the new height. By the [horizontal connection formula](R634-a-one-sided-weak-darboux-test-on-both-actual-parallels.md) the second term is the bearing derivative for the responding disk. The integral of their difference is zero. The proposed curve obeys the same formula with $b$ replaced by $A=p\cdot U$, taking $Q=\sqrt{j^2-m^2},\ U=(-mV'/j+QB)/j$. Indeed $V'=-m U+Q N$ and $p\cdot(V\times V')=mz+QA$. At a matching curve
$$
                         D\mathcal T=Qz^{-2} L
$$
since $v'+mb=Qz$. The variation preserves speed to first order, and a chart realizing it is provided below.

The leading coefficient of $L$ is $z/(wj)$ by the differentiation in the cited mismatch calculation. The other terms contain at most one derivative or a Dirichlet-to-Neumann operator of order one with smooth multipliers. Thus before imposing its range condition $L$ has index zero. Indeed $[z/(wj)](\partial_\theta^2-1)$ is an isomorphism on the invariant spaces by periodic ODE uniqueness and existence. The remaining terms map boundedly into $C^{k+1,\alpha}$ by the Dirichlet Schauder estimate, hence compactly into $C^{k,\alpha}$. Iteration also gives smoothness of kernel elements. The cokernel has dimension at least one by turning.

## Counting zeros without a boundary zero hypothesis

Suppose $LG=0$. Let $Y$ be the infinitesimal isometric displacement of the disk obtained by solving with boundary height change $-(p\cdot B)G$ and differentiating its planar development. These operations are smooth on smooth one-parameter data by elliptic invertibility and integration of the flat orthonormal coframe. Put the projected pole at the origin and fix the first symmetry ray. By uniqueness of development up to plane rigid motion all disks have the same spatial dihedral symmetries. The curve variation is also equivariant.

By (2) the bearing variations of the proposed edge and the developed one differ by a constant, zero by reflection. Speed and axial component of the tangent agree to first order, so $Y_\theta=\dot C'$ on the edge. The height variations already coincide, and an equivariant constant horizontal difference is zero. Thus $Y=-BG$ on the boundary.

Use horizontal coordinates $x$ on the original strictly convex domain $\Omega$ and write the graph as $(x,H(x))$. Its pole is $0\in\Omega$ and $D^2H$ is positive definite. Write $Y=(W,h)$ in these coordinates and form the plane covector $Z=W+h\nabla H$. The strain equations and boundary equality give
$$
 \operatorname{sym} DZ=hD^2H,\qquad Z\cdot T=0\quad\text{on }\partial\Omega.       \tag{3}
$$
Equivariance gives $Z(0)=0$ and $DZ(0)$ scalar since it commutes with rotation by $2\pi/3$ and a reflection. If $\mathfrak a(G)=0$ then $h(0)=0$ and $DZ(0)=0$.

Any nontrivial plane field satisfying the interior equation in (3), with any scalar $h$, has isolated interior zeros of positive index, with index at least two if the first derivative vanishes. Indeed take oriented local isothermal coordinates for the positive metric $D^2H$. One can solve its harmonic equation with affine data on a small ball for one coordinate and integrate the rotated differential for the other. After rescaling the first solution is close in $C^1$ to the affine function by the Dirichlet estimate. Transform $Z$ as a covector. The trace-free part of its symmetrized covariant derivative for the original flat connection vanishes with respect to this new metric. Thus the complex function $q=Z_1+iZ_2$ in the new components satisfies
$$
                     \partial_{\bar\zeta}q=c q+d\bar q
$$
with smooth local coefficients, since the flat connection contributes only undifferentiated terms. Locally solve $\partial_{\bar\zeta}\psi=c+d\bar q/q$ with the quotient set to zero at zeros. Convolution of the bounded cutoff right side with the Cauchy kernel gives a continuous solution locally in $W^{1,2}$. Continuity follows from local integrability and translation continuity of the kernel, the derivative estimate from the modulus-one Fourier multiplier of $\partial_\zeta/\partial_{\bar\zeta}$. Thus $e^{-\psi}q$ is distributionally and classically holomorphic. Its order proves the assertion including continuation past an open zero set. The coordinate and covector transformations preserve index.

Let $J$ be positive right-angle rotation. For every real $\delta\ne0$ the field $Z+\delta Jx$ satisfies the same interior equation since $J$ is skew. It cannot vanish on the boundary, since $(Jx)\cdot T=x\cdot\nu_{\rm plane}>0$ by convexity and $0\in\Omega$. Its boundary degree is one by deleting $Z$ continuously there. The sum of interior indices is therefore one. If $Z$ were nonzero as a field but vanished to first order at the pole, take a small circle about that isolated zero. Its index at least two persists for small $\delta$, contradicting positivity of indices everywhere else. Thus $Z\equiv0$ when $\mathfrak a(G)=0$. Then (3) gives $h=W=0$, and the edge equality gives $G=0$.

The pole functional is injective on the kernel. The index and nonzero annihilator force kernel and cokernel both to be exactly one-dimensional. The bounded inverse theorem gives (1).

## Nonlinear chart

Write $d=p\cdot B$ and put
$$
 f_G=f-dG,\quad v_G=f_G'/w,\quad
 \psi_G=-\frac{(BG)'\cdot JT}{wa},\qquad
 V_G=\sqrt{1-v_G^2}\,\operatorname{Rot}_p(\psi_G)T+v_G p .
$$
Then $wV_G$ integrates to a closed curve. The vertical integral vanishes and the horizontal integral is invariant under threefold rotation. Choose the vertical constant by $f_G$ and horizontal center by symmetry. The differential of the curve at zero is $-BG$ by the three orthogonal components of its tangent derivative and equivariance. The map to (2) and to the change in height at the pole is smooth in the Hölder spaces of (1) by elliptic Dirichlet invertibility. Its derivative is (1) with multiplication by $Qz^{-2}$ on the first output. Thus arbitrary sufficiently small invariant mean-free angular discrepancies can be prescribed nonlinearly in this chart while fixing the pole height, with bounded local inverse.

Finally replace only the last $T$ in $V_G$ by the true incoming horizontal tangent, keeping $d,\psi_G$ from the disk. The bearings of both new curves change by exactly $\psi_G$ and both have height $f_G$. Thus (2) in this new chart equals the previous output plus the original physical discrepancy, identically. The inverse for the change of discrepancy applies at either true incident curve, without smallness of its original discrepancy. Its velocities are obtained by pointwise rotation of the **derivatives** of the disk velocities followed by integration. They need not be binormal movements of the incoming curve itself. Realization by one admissible metric and a correction of the entire finite mismatch remain separate problems.
