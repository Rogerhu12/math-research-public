# Exact Hermite contact on an off-axis positive patch using the complete planar holonomy

**Proved.** No reflection hypothesis or common principal axes are needed in the [whole-motion cap theorem](./R940-one-exact-positive-cap-motion-with-arbitrary-finite-hermite-contact-at-the-exterior.md). Replace its model matrices by a $C^N$ family of positive symmetric matrices $B(t)$ of determinant $\kappa>0$. Put
$$
 z(t)=\frac{B_{12}(t)+\mathrm i\sqrt\kappa}{B_{11}(t)},\qquad
 L(t)=\operatorname{cof}(B(t)):D^2 .
$$
Assume $z$ is an injective regular arc in the upper half-plane. Give actual exterior collars as before, with all boundary jets of the common metric fixed to the required order. Then for each fixed total multiplicity $N$, sufficiently near the rescaled models, one can complete the disk at the prescribed times through all the indicated time derivatives with **one** interior metric. There is an exact isometric disk family for that metric over the entire parameter interval, with the given Dirichlet traces. The admissible smallness for fixed $N$ is independent of node spacings. For a single list it suffices to have distinct $z$ at its distinct nodes and nonzero $z'$ at its repeated nodes.

More generally, replace actual collars by height pairs with zero projected rotation and translation defects as defined below. The same conclusion on the height pairs holds. The [join estimate](./R940-a-quadratic-scale-error-for-the-entire-closed-join-from-the-normal-trace-and-uniform-analytic-time-decay.md) applies with actual collars. These statements address moving positive patches away from the poles, where one cannot assume two independent reflections. A simple arc of the principal symbol supplies the needed rank hypothesis only. One still needs compatible actual exterior data near the models.

## The three affine constraints at each time

Use the unit disk and write $g=I+\tau(h+H)$, $\gamma=g-\tau dw^2$ as before. Start at $x_0$ on the circle, take $S_0=\gamma(x_0)^{1/2}$, and around the positive circuit propagate the matrix $S$ by
$$
 dS=S\Gamma,\qquad \Gamma^k_j=\Gamma^k_{ij}(\gamma)\,dx^i .
$$
The first lower index $i$ is summed. Define
$$
 D=S_{\rm end}-S_0,\qquad b=\oint S\,dx-Dx_0 .
$$
Use the three real defects $(D_{12},b_1,b_2)/\tau$. They are smooth through $\tau=0$ by the smooth ODE and the identically zero numerator there. On the boundary they depend only on the metric one-jet and the height one-jet as functions on the circle. Indeed by the connection difference identity of the [disk construction](./R940-simultaneous-positive-disks-with-full-height-and-all-but-finitely-many-normal-data.md) we use only Hessian entries with one tangential slot. The three defects are zero on a developed disk. They also vanish on an actual exterior collar with a single-valued locally regular horizontal projection, by multiplying its differential by a constant orthogonal matrix to set the starting value.

Here is the derivative computation that recovers all affine moments. At zero put $\eta=h+H-dw^2$. In $\Gamma=\tau\rho+O(\tau^2)$,
$$
 \rho^k_j=\tfrac12(\partial_i\eta_{jk}+\partial_j\eta_{ik}
                                  -\partial_k\eta_{ij})\,dx^i .
$$
Write $J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$. Direct differentiation gives $d\rho=J\mathcal R\eta\,dx^1\wedge dx^2$. Also $d(\rho x)=(d\rho)x$ by lower-index symmetry. Integration by parts of the primitive of $\rho$ against $dx$ yields
$$
 \lim_{\tau\to0} D/\tau=J\int_D\mathcal R\eta,\qquad
 \lim_{\tau\to0} b/\tau=-J\int_D x\,\mathcal R\eta .
$$
In these integrals $D$ denotes the unit disk. The initial frame correction drops out because $\oint dx=0$. Since $\mathcal R\eta=\mathcal R(h+H)-\det D^2w$, this is exactly the list of the constant and two linear moments of the model equation up to an invertible linear map. Consequently Green pairing of these defects against the affine corrections is an invertible Gram matrix after that change of rows. This accounts for translation as well as rotation. A curvature integral alone would leave two rows per time.

## The arbitrary-axis split inverse

Use the same real time algebra $\mathcal A=\mathbb R[T]/\prod_j(T-r_j)$ with node repetitions and the same coefficient pairing. At the model the derivative is $\mathcal RH+L(t)u$. The symbol
$$
 \ell_t(\xi)=B_{11}(t)(\xi_2-z(t)\xi_1)(\xi_2-\overline{z(t)}\xi_1)
$$
has real coefficients in $\mathcal A$. For a real homogeneous polynomial $P$ of degree $d$, the map $P\mapsto P(1,z(t))$ to $\mathcal A\otimes\mathbb C$ has real rank $\min(d+1,2N)$. Indeed vanishing means divisibility of $P(1,Z)$ by all the conjugate pairs of root factors with the prescribed multiplicities. At a repeated node this follows from the invertible local jet substitution with $z'\ne0$.

In the transpose equations $L(t)^*p=0$, $D^2p(1)=0$, the notation $L(t)^*$ means transpose multiplication of the coefficients acting on dual-valued test polynomials. In homogeneous degree $d\ge2$ the first equation leaves $2N$ real coefficients. One way to see both the dimension and the effect of the second equation is to pair polynomials by applying their constant coefficient differential operator at the origin. The transpose-harmonic subspace pairs perfectly with degree $d$ symbols over $\mathcal A$ modulo multiples of $\ell_t$. This quotient has basis $\xi_1^d,\xi_1^{d-1}\xi_2$ over $\mathcal A$ by division in $\xi_2$. Evaluation at $(1,z(t))$ identifies it with the complexification as a real vector space, because $\Im z(t)$ is a unit. The condition $p(1)=0$ in this degree annihilates exactly the real scalar symbols in the quotient. This leaves $\max(0,2N-d-1)$ tests. In degrees zero and one all $3N$ affine tests are retained. Thus for $N\ge2$ the additional count is $(2N-3)(N-1)$, and for $N=1$ it is zero.

The same real-symbol rank in degree $2N+1$ realizes every class by a scalar polynomial and hence by the symbol of $\mathcal R$ on a real tensor. The remaining polynomial is divisible by $\ell_t$. This supplies the homogeneous operator identity for the supported divergence construction. The boundary normal coefficient is again a unit. The transpose Dirichlet system in each jet algebra is triangular with an elliptic diagonal. Thus the trace subtraction, finite moment subtraction, supported right inverse and boundary Gram construction in the earlier proofs all apply without averaging over any symmetry.

## The nonlinear directions remain two-sided

For a real compactly supported scalar $\psi$ set
$$
      H=2B(r_1)\prod_{j>1} L(r_j)\psi,\qquad
      u=\left(\prod_j L(r_j)\bigg/L(t)\right)\psi .
$$
Division is polynomial over $\mathcal A$ because evaluation of the numerator at either root of $\ell_t$ vanishes to the required orders. These pairs are in the exact linear kernel. Test the quadratic correction against the Gram complement of the affine tests. We verify the two-sign assertion, the step where arbitrary-axis dependence matters.

At a fixed $x$, write $p_{ij}$ for the three dual-valued Hessian entries of the test. Put $\mu=\Re z,\ \lambda=\Im z,\ a=B_{11}$. For real slope $s$ the rational expression after removing the nonzero common product of squared symbols and the fixed signed packet factor is
$$
       f(s)=p_{22}(1/\ell^2)-2s\,p_{12}(1/\ell^2)
                        +s^2 p_{11}(1/\ell^2),\qquad \ell=\ell_t(1,s).
$$
Using $p_{22}=2\mu^*p_{12}-(\mu^2+\lambda^2)^*p_{11}$, this becomes
$$
 \beta\left(\frac{(s-\mu)^2-\lambda^2}{((s-\mu)^2+\lambda^2)^2}\right)
 +\gamma\left(\frac{2\lambda(s-\mu)}{((s-\mu)^2+\lambda^2)^2}\right),
$$
where $\beta=(a^{-2})^*p_{11}$ and
$\gamma=(a^{-2}/\lambda)^*(\mu^*p_{11}-p_{12})$.
These kernels are the real and imaginary parts of $(s-z)^{-2}$ in the complexified algebra. Thus the integral over $\mathbb R$ is zero by the primitive of this resolvent. Also $f\equiv0$ forces $\beta=\gamma=0$. Indeed $f$ is the real part on the real line of the rational function $(\beta-\mathrm i\gamma)((s-z)^{-2})$ with complex-linear extensions. Its poles are all strictly above the real line. If its sum with the reflected conjugate vanishes, neither can have poles, and decay makes each zero. The Laurent coefficients at infinity then annihilate every power of $z$. These span the entire complexified algebra by the ordinary complex Hermite interpolation with the distinct root jets and regular substitution. Hence the Hessian at $x$ would vanish.

For a nonzero test in the complement of the affine tests one can always choose $x$ with nonzero Hessian in any open interior subdisk. The sign assertion follows. Use the same disjoint packets as in the [regular zero argument](./R940-completing-any-finite-set-of-near-parabolic-collars-by-one-positive-metric.md), now without any reflected copies. This multiplies the quadratic normalization by a fixed positive factor and does not change the convex hull argument. All nonaffine components can therefore be eliminated. For the affine components the three projected defects give exactly the invertible derivative computed above, now with the $\mathcal A$ coefficients. Their vanishing for the original data and for the solved disks forces the remaining corrections to be zero. The algebra calculation of the defects is justified by taking ordinary smooth lifts and evaluating the boundary ODE in the jets at the nodes.

Finally the transpose tests have constant dimensions through all allowed collisions and form locally continuous bases by finite-dimensional constant rank. All other inverses are as in the Hermite proof. For $C^N$ model data the coefficient functions of the time algebra depend continuously on the nodes, sufficient for the implicit solves with parameters, which are smooth in the unknowns. Compactness of the node tuples and ordinary Dirichlet continuation give the asserted uniform neighborhood for fixed $N$ and the entire disk motion. The first-order and second-order matching of the horizontal development uses the same boundary parallel transport as before.

The relevance of using an off-axis disk is illustrated by the [actual 118-chord symbol calculation at commit 9aab070c](https://github.com/Rogerhu12/math-research-public/commit/9aab070c027a9c4b1f00235565b4a1e55b292bc8). Distinct symbols and regularity on individual time pieces are geometric inputs. The piecewise path at a corner need not be differentiable, and the given physical immersions do not already have the exact common exterior metric needed here.