# Calibrating the Gauss determinant and solving finite weak Codazzi moments on one fixed recovered metric

Let $g$ be a single positive $C^2$ covariant metric on an oriented material $S^2$, independent of $t\in[0,1]$. It may be the inverse of one archived positive Galerkin field. All metric choices and chart extensions are frozen before the assertions below. Let $g_0$ be the induced metric of the archived reference immersion and $B$ its covariant second form. An exactly determinant-preserving Cayley fit $T^TBT$ has
\[
 R_{1212}(g)-\det(T^TBT)=R_{1212}(g)-\det B .
\]
A nonzero value of this density at even one material point leaves a strictly positive lower curvature bound for that fit regardless of its angular, spatial or temporal resolution. This concerns the genuine Levi-Civita connection. A bound using its curvature and a subsequent Hodge development is sufficient for a Gram error estimate; failing it does not prove that the metric has no isometric immersion.

## Correct the determinant once, with $g$ unchanged

Define the $g_0$-cofactor second form $J=(\operatorname{tr}_{g_0}B)g_0-B$, $w=|B|_{g_0}^2$, $h=\det B/\det g_0$ and $d=(R_{1212}(g)-\det B)/\det g_0$. These are intrinsic scalars and tensors. In particular the curvature convention is $R_{1212}(g)=K_g\det g$. On a region with $w>0$ and $\mathcal D=w^2+4hd>0$ set
\[
 \lambda=\frac{2d}{w+\sqrt{\mathcal D}},\qquad B_* = B+\lambda J .
\]
In a $g_0$-orthonormal eigenbasis the new eigenvalues are $k_1+\lambda k_2,k_2+\lambda k_1$, so the determinant ratio is $h+w\lambda+h\lambda^2=h+d$. The indicated root is the one continuing $\lambda=0$ at zero defect. On the parabolic locus it gives $\lambda=d/w$. For example $4|hd|<(1-\eta)w^2$, $\eta>0$, suffices for a uniformly positive discriminant when $w$ has a positive lower bound. If $B_*=0$, the two entries yield either $B=0$ or $|\lambda|=1$, $w+2h\lambda=0$, in contradiction to these hypotheses. Thus on a compact sphere under the strict conditions the corrected second form is uniformly nonzero in norm. On differentiable pieces
\[
 \partial\lambda=(\partial d-\lambda\,\partial w-\lambda^2\partial h)/\sqrt{\mathcal D}.
\]
This strong derivative is unnecessary for the finite moment solve below.

The corrected field is continuous. For a finite $C^2$ piecewise smooth material as in the actual not-a-knot construction with bounded third derivatives on its pieces, the curvature and $B_*$ are Lipschitz where the above strict inequalities hold. Its distributional exterior covariant derivative has no measure on an interpolation seam: integrating by parts on the neighboring pieces cancels equal value traces with opposite orientations. In particular the construction does not replace $g$ by a smoothed or layer-dependent metric. It can change the initial second form. If the initial embedding must be the known reference $X$, its metric is necessarily $g_0$ and its initial $B$ must be retained. For a recovered $g$ different from $g_0$, the actual initial immersion must instead be obtained by development after solving its Codazzi equation, and its own diameter and geometry must be evaluated. A strict calibration supplies only Gauss, at all times; it does not solve even the initial Codazzi equation by itself.

One can start with $B_*$ and a continuous-time congruence such as an actual Cayley seed, to obtain a time family $b$ with $\det b=K_g\det g$. Require continuous data and nonzero $b$ on the whole sphere and interval. All of the corrections below retain that determinant exactly.

## One derivative-free weak measurement and its frame-invariant correction

Write $\epsilon_g^{12}=1/\sqrt{\det g}$ in positively oriented coordinates and $d\mu_g$ for the area. Put $(Lb)_c=\epsilon_g^{ab}\nabla_a b_{bc}$. For any globally smooth spatial test vector $v_i(t)$ define
\[
 m_i(b)=-\int_0^1\!\int_{S^2}\epsilon_g^{ab}b_{bc}\nabla_a v_i^c\,d\mu_g\,dt .
\]
This is the pairing of the distribution $Lb$ with $v_i$, including across any reference spline seams. The chart weights include $d\mu_g$ exactly once. Testing orientation consistently gives $\sqrt{\det g}\epsilon_g^{12}=1$. Neither derivatives of $b$ nor $\nabla K_g$ enter this integral. With symmetric $b$ write $A_i^{bc}=-\tfrac12(\epsilon_g^{ab}\nabla_a v_i^c+\epsilon_g^{ac}\nabla_a v_i^b)$, so $m_i(b)=\int b:A_i$ using the same measure. A convenient dense system is $v_i=p_k(t)Y_{\ell m}(n)\operatorname{grad}_{r}(n\cdot e_j)$ for all scalar harmonics, time polynomials, and Cartesian unit vectors, with $r$ the fixed round metric on the native material. Indeed $\sum_j a_j\otimes a_j^\flat=I$ for $a_j=\operatorname{grad}_{r}n_j$. Smooth functions on the round sphere admit harmonic approximation in $C^1$, and polynomial approximation in time is available for smooth product tests. Vanishing of all moments therefore gives $Lb(t)=0$ distributionally for every $t$, provided $b(t)$ is continuous in the uniform spatial norm; first test against time polynomials, then use continuity.

Let $\omega_r$ be the native round area form. For each of the six vectors $e_1,e_2,e_3,e_1+e_2,e_2+e_3,e_3+e_1$, define
\[
 a_\nu=\operatorname{grad}_r(n\cdot e_\nu),\qquad
 U_\nu=a_\nu\otimes\iota_{a_\nu}\omega_r .
\]
These are smooth endomorphisms of the actual tangent bundle. Each has trace zero and square zero, including where $a_\nu=0$. They span the trace-free endomorphisms at every point: choose two independent projected coordinate directions $a_i,a_j$. Under the area form the three symmetric squares of $a_i,a_j,a_i+a_j$ span the three-dimensional space. For any nonzero symmetric $b$, congruence derivatives $U^Tb+bU$ with trace-free $U$ span the full two-dimensional tangent plane $\operatorname{cof}(b):e=0$. To verify this even at a parabolic point, diagonalize $b=\operatorname{diag}(k_1,k_2)$ and take $U=(u,v;w,-u)$. The entries are $2k_1u,\ k_1v+k_2w,\ -2k_2u$. They span that plane whenever $(k_1,k_2)\ne(0,0)$.

Fix finitely many tests, and put $E_\nu=U_\nu^Tb+bU_\nu$, $s_{\nu i}=E_\nu:A_i$. The colon contracts one covariant and one contravariant tensor. Choose a fixed continuous nonnegative time mask $\eta(t)$; use $\eta=1$ if no time trace has been locked. Form
\[
 T(\alpha)=\prod_{\nu=1}^6\left(I+\eta(t)\left[\sum_j\alpha_js_{\nu j}\right]U_\nu\right),
 \qquad b(\alpha)=T(\alpha)^TbT(\alpha).
\]
Each elementary factor has determinant one for every real coefficient, so there are no denominators and no Cayley pole. Each solve uses the $s_{\nu j}$ of its **incoming** field. At $\alpha=0$ the Jacobian of the real measurement $m_i(b(\alpha))$ is the explicit symmetric Gram matrix
\[
 H_{ij}=\int_0^1\!\int_{S^2}\eta\sum_{\nu=1}^6s_{\nu i}s_{\nu j}\,d\mu_g\,dt .
\]
The complete finite measurement is a polynomial of degree at most twelve in $\alpha$. This result uses actual variations of $b$ on the same fixed $g$. Sending a higher-degree representation of an uncorrected field through a finer mesh makes none of these variations.

On the active time open set, the kernel of the Gram consists exactly of the test combinations with $\sum_i\alpha_i A_i$ annihilating the pointwise determinant tangent plane. Equivalently it is a scalar multiple of the contravariant cofactor of $b$ (expressed relative to any fixed positive area density). This includes redundant tests with zero adjoint. Quotient out a linear dependence only when its moment is automatically zero or separately solved. A nonzero moment in a linearized cokernel may require a different nonlinear correction; a singular Gram does not justify deleting that compatibility equation. Setting $\eta(0)=\eta'(0)=0$ preserves an already compatible initial trace and its first temporal derivative for differentiable initial data. If the incoming $b(0)$ is incompatible, solve the spatial moments for the initial form first or allow its correction. Similarly, freezing an incompatible terminal trace cannot repair its Codazzi defect.

## A finite, certifiable right inverse

Use Euclidean norms on the coefficient and measurement spaces. Suppose the directed Gram computation gives $\lambda_{\min}(H)\ge\mu>0$ for the selected independent equations. Let $a_0$ be an upper bound on $|m(b)|$. Fix any $R>0$ and let $L_R$ bound $\|D^2_\alpha m(b(\alpha))\|$ on $|\alpha|\le R$. If
\[
 L_R R<\mu,\qquad a_0+\tfrac12 L_R R^2\le\mu R,
\]
then there exists an actual coefficient vector of norm at most $R$ annihilating all these moments. Indeed the frozen Newton map $\alpha-H^{-1}m(b(\alpha))$ maps the closed ball into itself by Taylor's formula and is a contraction there. This is an existence result for that whole set of finite measurements, not just for its Galerkin nodes. Smaller radii, a verified approximate inverse or interval Newton give the usual sharper variants.

For a concrete $L_R$ take all pointwise norms using one fixed tangent metric, with tensor and dual norms paired consistently. Let $v_\nu=\eta |(s_{\nu i})_i|\,\|U_\nu\|$, $\Pi(r)=\prod_\nu(1+r v_\nu)$. The order-zero, first and second directional derivatives of $T$ on the ball are bounded respectively by $\Pi(R),\Pi'(R),\Pi''(R)$. These inequalities follow by differentiating the ordered product and submultiplicativity. In orthonormal frames use Frobenius norms for $b$ and the tensors $A_i$, and induced operator norms for $U,T$. A sufficient integral bound is
\[
 L_R\le\int 2|b|\,\left(\sum_i |A_i|^2\right)^{1/2}
      \{\Pi'(R)^2+\Pi(R)\Pi''(R)\}\,d\mu_g\,dt
\]
in the sense that the right-hand side may be **taken** as $L_R$. All quantities in this bound use the given $g,b$, their genuine globally defined values, $g$'s first derivative and the finite tests. The compact chart integration can be directed by a disjoint partition up to measure-zero boundaries. Two overlapping stereographic squares used for *suprema* cannot both be integrated with unit weight over their overlap. One can instead split at an equator with exact domains or use a fixed smooth partition of unity. Exact derivation of the finite moments requires no derivatives of the calibrated curvature density. These bounds address a finite right inverse; they assert no high-frequency tame estimate as the number of tests grows.

Even without a positive full Gram, one active shear $T=I+\alpha\psi U$ gives $b(\alpha)=b+\alpha E+\alpha^2F$ exactly, where $E=\psi(U^Tb+bU)$ and $F=\psi^2U^TbU$. Every weak measurement is exactly quadratic along it. With $m,m_E,m_F$ the vectors of measured moments, the squared norm has linear coefficient $2m\cdot m_E$ and remaining coefficients $|m_E|^2+2m\cdot m_F,\ 2m_E\cdot m_F,\ |m_F|^2$. If the first coefficient is strictly signed, choosing the opposite sign and $0<|\alpha|\le1$ with $|\alpha|$ times the sum of absolute remaining coefficients strictly below its magnitude proves a strict decrease on the fixed physical input. This can be measured before attempting simultaneous inversion.

## What would prove a full isometric path

Consider a nested sequence of such true finite moment corrections on the **same** $g$, with a dense increasing test family. If the fields converge uniformly on $S^2\times[0,1]$ to $b_\infty$ and each fixed moment tends to zero, the preceding weak formula and continuity give $Lb_\infty(t)=0$ at every time. Uniform convergence also preserves $\det b_\infty=K_g\det g$. A uniform modulus of continuity and boundedness suffice for a uniformly converging subsequence by compactness. Alternatively one can certify summability of uniform increments: each solve bounded by $R_j$ gives pointwise $\|b_{j+1}-b_j\|\le \|b_j\|(\Pi_j(R_j)^2-1)$ by expanding $T=I+(T-I)$ and $\|T-I\|\le\Pi_j(R_j)-1$. Small values of a growing finite vector of moment residuals with no such compactness do not imply this conclusion.

For clarity, continuity of the limiting $b$ is sufficient here. In any smooth chart the metric Gauss-Weingarten connection has continuous coefficients and zero distributional curvature by Gauss and Codazzi. Locally mollify the connection one-form in a smaller coordinate rectangle. Its smooth curvatures converge uniformly to zero because $d\mathcal A=-\mathcal A\wedge\mathcal A$ and both coefficient products and the mollifications converge uniformly. The mollified parallel transports converge by the ODE integral equations. Homotopy variation on a fixed rectangle bounds the path error by the curvature supremum times area and bounded transport factors, hence the limiting holonomy of every such rectangle is the identity. Taking coordinate paths gives a local parallel frame, and the ODE in each coordinate direction with continuous coefficients makes it $C^1$. On $S^2$ these frames extend consistently by simple connectivity. Torsion freeness and symmetry of $b$ make the transformed solder closed; $H^1(S^2)=0$ yields a global $C^2$ position with metric $g$ and second form $b_\infty$. With one initial frame and translation fixed, uniform time-continuity of $b$ gives a continuous $C^2$ family by the transport equations and $d^2Y$ from Gauss-Weingarten. The same argument justifies piecewise strong zero Codazzi plus cancellation across the real interpolation seams.

The resulting development only gives an immersion until global injectivity is established. A shape change, material amplitude and reach require their own actual inequalities through time, with the diameter of the actual reconstructed initial surface. Collapsing every time trace to one compatible second form solves the tensor equations but supplies no material motion, so a continuation intended to retain nontrivial motion must track a marked position witness or a verified nonzero first jet and then a macroscopic bound. Verified bounds on actual endpoint positions persist with the appropriate two-position uniform error allowance. The finite inverse does not supply these quantities, a nonempty affine state, success for all finite test levels, or the compactness of its future updates.


## Impose and retain macroscopic labelled motion in the same correction

At selected times including the initial and terminal time, fix an oriented initial orthonormal frame, a common marked basepoint and piecewise smooth material paths $\gamma_i$ from it to each labelled point. Along a path use arclength for the **fixed** $g$. Use a $g$-parallel oriented tangent frame along the path. Its solder vector $\tau(s)\in\mathbb R^3$ is fixed with $|\tau|=1$. Integrate $R'=RA_b,\ Y'=R\tau$ with $R(0)=I,\ Y(0)=0$, where $A_b$ is skew and its two varying entries are the components of $b(\dot\gamma,\cdot)$. For example use $A_b=\left(\begin{smallmatrix}0_{2}&-k\\k^T&0\end{smallmatrix}\right)$, $k_a=b(\dot\gamma,e_a)$, with consistently oriented tangent and normal columns. In these frames $\|A_{b+\delta b}-A_b\|_{\rm op}=|\delta b(\dot\gamma,\cdot)|_g$. Nonflat inputs give path-dependent probes, which must be evaluated on the declared paths; flat development makes them actual marked positions.

For finite changes of $b$ and path length $\ell_i$, compare the two orthogonal transports by differentiating their relative rotation. Duhamel's formula and orthogonality give
\[
 |\Delta Y_i|\le\int_0^{\ell_i}(\ell_i-s)|\Delta b(\dot\gamma_i,\cdot)|_g\,ds
              \le \ell_i^2\|\Delta b\|_{g,\infty}/2.
\]
This is a nonlinear finite bound, independent of how many solver steps intervened. Best material registration of a finite set modulo all $O(3)$ and translations is Lipschitz with constant one for each of its two point clouds in maximum pointwise displacement. Thus one can reserve an explicit sum of endpoint corrections against a verified strictly positive macro witness. For the diameter use the **actual initial** reconstructed surface: if the initial material labels form a round $\eta_0$-net and $g\le M^2r$, its diameter is at most the largest initial chord between these labels plus $2M\eta_0$ in a flat development. The intrinsic alternative $\operatorname{diam}_{\rm extrinsic}\le\pi M$ also applies. Neither bound borrows the diameter of the old affine surface. A single pair whose length changes by $\Delta$ gives a registration lower bound $|\Delta|/2$; the full finite $O(3)$ minimax witness may be stronger.

If the current shape has no macroscopic slack, strictly decreasing Codazzi alone is insufficient. Include actual load equations in the finite correction, for instance targeted squared marked chords at both times or their differences; a single squared-chord target by itself is not automatically the requested registration threshold. For a parameter variation of the field, $Z=\dot R R^T$ satisfies $Z'=R\dot A R^T$ and
\[
 \dot Y_i(\ell_i)=\int_0^{\ell_i}R(s)\dot A(s)R(s)^T
                         [Y_i(\ell_i)-Y_i(s)]\,ds .
\]
This follows by integration in the opposite order and keeps the physical labels fixed. Enclose these rows by directed integration of the skew transport and its variational equation. Add as many independent smooth shear control amplitudes as needed for the loads, in addition to the moment directions. In the block Jacobian $\left(\begin{smallmatrix}H&C\\D&E\end{smallmatrix}\right)$, check the actual Schur complement $E-DH^{-1}C$ on the independent load equations. An invertible $H$ alone does not suffice. Load rows use the path variation above. If the full matrix has smallest singular value at least $\mu_{\rm all}$, apply the same finite contraction argument to the combined moment and load residual using $\mu_{\rm all}$. Moment entries remain polynomials of degree at most twelve in all shear coefficients. Marked loads are transport functions, not polynomials.

For an explicit Hessian budget, let $B_1,B_2$ bound the first derivative and bilinear second derivative of $b(\alpha)$ in unit parameter directions in $g$ norm along all paths and in the parameter ball. Duhamel gives $\|D R(s)\|\le sB_1$ and $\|D^2R(s)\|\le sB_2+s^2B_1^2$, the latter from the two ordered first perturbations and the one mixed second perturbation. Hence set $s_i=\ell_i^2B_1/2$, $h_i=\ell_i^2B_2/2+\ell_i^3B_1^2/3$. A bound for the Hessian of $|Y_i-Y_j|^2$ is $2(s_i+s_j)^2+2(\ell_i+\ell_j)(h_i+h_j)$. Differences of two times take the sum of their bounds. The same differentiated shear products as above give $B_1\le2|b|\Pi\Pi'$ and $B_2\le2|b|(\Pi'^2+\Pi\Pi'')$, with all control directions included. No trial metric may vary during this argument. The infinite-stage compactness and marked slack or load constraints must be proved together on the eventual actual fields; even a verified large *path-dependent* probe alone is not proof of an immersed family.
