# Matching the physical area measure in harmonic coordinates while varying the initial torus

**Status: the criterion and its shape differential are proved. The physical tests are finite calculations.**

Let $X_h$ be smooth embeddings of the same marked oriented torus, with positive first forms $g_h$. Both primitive periods use the same initial marking. The initial embedding may vary along with the other embeddings while designing a common metric. For each surface let $H_h:T^2\longrightarrow\mathbb R^2/\mathbb Z^2$ integrate the harmonic representatives of the two period classes, with some fixed additive convention. Write
$$
 E_h^{ij}=\int_{T^2}\langle dH_h^i,dH_h^j\rangle_{g_h}\,dA_h,
 \qquad A_h=\int dA_h,\qquad
 M_h(k)=\frac1{A_h}\int e^{-2\pi i k\cdot H_h}\,dA_h .
$$
The normalized coefficients $M_h$ are well defined for every $k\in\mathbb Z^2$ and use only first spatial derivatives of $X_h,H_h$. For a chosen shift $a_h$ with $a_0=0$, scale positions by $\lambda_h=\sqrt{A_0/A_h}$ and register by $\Psi_h=H_h^{-1}(H_0+a_h)$. Then these scaled and registered positions have one *full* first form if and only if
$$
 E_h=E_0,\qquad e^{2\pi i k\cdot a_h}M_h(k)=M_0(k)
 \quad\text{for every } k\in\mathbb Z^2 .
$$
Any exact isometry in the oriented identity marking between the area-normalized surfaces is among these registrations. This criterion uses the pushed-forward positive area measure. [R1636](R1636-the-full-two-mirror-metric-from-signed-gaussian-area.md) uses the signed Gaussian curvature measure for two-mirror surfaces. [R1640](R1640-one-marked-conformal-class-for-the-whole-broad-torus-motion.md) and [R1644](R1644-the-entire-marked-conformal-broad-torus-has-the-required-normal-tube.md) give one realized conformal class with a complete physical tube.

## Metric recovery, including a quantitative remainder

By uniformization, a marked flat torus of area one represents the conformal class. The two harmonic coordinate one-forms are constant on this flat torus and have unit periods. Consequently $H_h$ is a diffeomorphism. The constant flat matrix is $E_h^{-1}$: the Dirichlet integral of one-forms is conformally invariant, and the area-normalized constant flat matrix has determinant one. If $w_h(\xi)\,d\xi= (H_h)_*(dA_h/A_h)$, the full metric in these coordinates is $A_h w_h E_h^{-1}$. The Fourier coefficients of $w_h$ are $M_h(k)$. Translation by $a_h$ multiplies those coefficients by $e^{2\pi i k\cdot a_h}$. Equality of the matrices and all coefficients therefore gives sufficiency. Conversely an isometry pulls the harmonic period representatives back to those of the source by uniqueness. Its lift in the two harmonic coordinates has identity differential, hence is a translation. Integrating gives both displayed conditions.

For an explicit sufficient numerical bound let $q=\|E_0^{1/2}E_h^{-1}E_0^{1/2}-I\|_{\mathrm{op}}$, $c=\inf w_0>0$ and $v=w_h(\cdot+a_h)-w_0$. Suppose $s>1$ and $B_s^2\ge\sum_{k\ne0}|k|_\infty^{2s}|\widehat v(k)|^2$. Then for any integer $K\ge1$ put
$$
 b=c^{-1}\left(\sum_{0<|k|_\infty\le K}|\widehat v(k)|
       +\sqrt{8/(2s-2)}K^{1-s}B_s\right).
$$
There are $8m$ lattice points with $|k|_\infty=m$. Cauchy--Schwarz and the integral bound for $\sum_{m>K}m^{1-2s}$ give $\|v\|_\infty\le cb$. In the initial orthonormal basis the normalized Gram is $(w_h(\cdot+a_h)/w_0)E_0^{1/2}E_h^{-1}E_0^{1/2}$. Its difference from the identity has operator norm at most $q+b(1+q)$. The constants $c,B_s,q$ must refer to the same physical surfaces and registrations. A finite list of moments alone leaves the tail unpaid.

## Varying the physical mother

In a fixed material chart let $G=(X_i\cdot X_j)$, $D=\sqrt{\det G}$ and $P=D G^{-1}$. For any differentiable family of physical positions, write $G'=((X'_i\cdot X_j)+(X_i\cdot X'_j))$. Then
$$
 D'=\tfrac12D\operatorname{tr}(G^{-1}G'),\qquad
 P'=\tfrac12\operatorname{tr}(G^{-1}G')P-DG^{-1}G'G^{-1}.
$$
Write $H^j=x^j+p_j$ with periodic $p_j$. Fix the ordinary material mean of $p_j$ to zero. For every periodic test function $v$ the derivative satisfies
$$
 \int (dv)^T P\,dp'_j=-\int (dv)^T P'\,dH^j.
$$
Thus one positive scalar elliptic factorization supplies both harmonic coordinates and all their material-shape derivatives. It is an ordinary finite positive matrix in a Galerkin space of mean-zero periodic potentials. The differentiated outputs are
$$
 (E^{ij})'=\int (dH^i)^T P'\,dH^j,
$$
$$
 M'(k)=A^{-1}\int
 \left[(e^{-2\pi i k\cdot H}-M(k))D'
 -2\pi i\,e^{-2\pi i k\cdot H}(k\cdot H')D\right]dx .
$$
The two $dH'$ terms in the energy vanish by testing the original harmonic equations with periodic $p'_j$. Differentiation of the normalized integral gives the moment formula. A material shift adds the usual derivative $2\pi i(k\cdot a')$ of its phase. These identities apply equally to the initial mother and the positive-time surfaces. Uniform scaling handles their areas separately.

For a normalized real test function $\varphi(H)$, the normal response can also be placed wholly on the test function. In the harmonic chart let $g=D E^{-1}$, $w=D/A$, so the stiffness matrix $P=E$ is constant. Write $\overline a$ for ordinary flat-coordinate mean and solve the two periodic mean-zero adjoint equations
$
 -\operatorname{div}(E\nabla v_j)=w\partial_j\varphi-\overline{w\partial_j\varphi}.
$
For normal speed $f$, $D'=-2H_{\mathrm m}Df$ and $P'=2f(E II E/D-H_{\mathrm m}E)$, where $H_{\mathrm m}$ denotes geometric mean curvature. Testing the differentiated harmonic equations with $v_j$ gives the response $\int f\,T_\varphi\,d\xi$ with
$
 T_\varphi=-2H_{\mathrm m}w(\varphi-\langle\varphi\rangle_w)
       -2\sum_j (\nabla v_j)^T(E II E/D-H_{\mathrm m}E)e_j .
$
The chart derivative here has zero mean in these fixed material coordinates. An alternative convention adds its constant-translation derivative. This formula and the local inverse below are compatible with the force-balance stress test for the full unregistered strain.

## Which spatial frequencies can a shared mother correct?

At a collection of already conformal frames, use the harmonic coordinates (and their selected shifts) to identify their material points. At a frame vary the physical surface by a normal speed $f$ and a tangent field $Y$ that restores conformal coordinates to first order. The metric variation is $\mathcal L_Y g-2f\,II$. With periods and translations fixed, the trace-free part of the Lie derivative is the elliptic conformal Killing operator on $Y$. On the torus its finite-dimensional obstruction describes a change of the constant flat modulus. Modulus variation and translations contribute no high-frequency principal symbol.

At a nonzero covector $\xi$ choose the unit tangent $e$ perpendicular to $\xi$ in this conformal metric. The principal symbol of $\mathcal L_Yg(e,e)$ vanishes because $\xi(e)=0$. Solving for the trace-free terms therefore leaves the normal-to-logarithmic-scalar symbol $m(\xi)=-2II(e,e)$. Smooth changes of the origin of the flat chart and total-area normalization only add finite-rank terms. For $n$ positive times and one adjustable initial mother the symbol of the $n$ log-density differences on normal speeds $(f_0,f_1,\ldots,f_n)$ has rows
$$
 (-m_0,0,\ldots,m_i,\ldots,0).
$$
It is onto exactly when at most one of $m_0,\ldots,m_n$ vanishes. Indeed the diagonal alone works when all positive-time symbols are nonzero. If exactly one positive-time symbol vanishes, its row can be set by the common initial column precisely when $m_0\ne0$. Two vanishing positive-time symbols leave their rows equal. This is a pointwise test for the simultaneous design, including the case of a parabolic or hyperbolic frame with one selected asymptotic direction. For a continuum of times a simple-root calculation solves $m_t f_t-d=b_t$ wherever a direction has just one transverse zero $t_*$. Take $d=-b(t_*)$ and divide $b(t)-b(t_*)$ by $m_t$, including its derivative quotient at $t_*$. No-zero regions use $d=0$. Local smooth roots may be extended past interval endpoints and the local solutions patched in the cosphere variables by a partition of unity. This calculation has a genuine parabolic limitation. Where a smooth exactly isometric family has rank-one second forms on an interval, a null direction has $m_t=c(t)(v\cdot a(t))^2$ with smooth $a,c$ after a local frame choice. A twice-vanishing $m_t$ requires both $b(t_*)+d=0$ and $b_t(t_*)=0$ for a bounded response. It does not pay low-frequency compatibility, bounds on a global inverse, nonlinear integration, or uniformity as two times coalesce.

## A spherical patch gives an explicit inverse for every finite set of compatible moments

There is a strong spatial-$C^2$ closed torus movie, arbitrarily close in $C^1$ to the physically marked R1640 family, with its own initial diameter $D$, common marked conformal class, constant area, full reach $>.1D$, marked displacement $>.45D$ and Hausdorff image separation $>.07D$. It has an exact nonflat spherical disk and its three quarter translates at every time. On this new movie every finite collection of linearly independent, quarter-invariant real trigonometric polynomials modulo constants has independent normalized area-moment responses under physical normal variations. A sufficiently small continuous change of their values at every time is therefore realized by a further closed movie with the same strict geometric conclusions. The initial member stays fixed if the requested variation vanishes there. The allowable size can depend on the chosen polynomials.

Here a quarter-invariant polynomial is read in the harmonic coordinates of the quarter action. One may center the reflected coordinate so its origin is fixed under reflection, while retaining the desired continuous translation in the registration. Equivalently conjugate the quarter action and polynomial family by the original marking translation at each time. Fourier relations forced by symmetry are redundant. Real cosines and sines of the frequencies $4j$ in the longitudinal harmonic coordinate are invariant with either convention. One may use a fixed list of target functions whose symmetrizations are independent modulo constants at each time, in which case the same compact-parameter inverse applies to those symmetrizations.

**Grafting without using a new reach estimate by sampling.** The original simplified center-speed family has a common smooth material rectangle strictly inside its straight front strip for all times and for speeds near the simple crossing. This follows from the fixed positive length of the straight piece and the continuous positive meridian speeds on the compact parameter interval in R1607. Choose one point there whose four quarter translates have disjoint material neighborhoods. Use an orthonormal tangent-plane graph $z=b(y)$ centered at the point, with $b(0)=0$, $db(0)=0$. The frames, graph and bounds can be chosen smoothly locally in time and speed, or by choosing one continuously varying tangent basis on their contractible parameter strip. All graph estimates below are uniform. Write $s(y)$ for the same tangent graph of a sphere with normal curvature $1$ at the center. For small $R$ join them by
$
 b_{\mathrm{new}}= b+\chi(s-b).
$
Use a smooth radial cutoff equal to one on $|y|\le r$, zero for $|y|\ge R$, with $|y||d\chi|+|y|^2|D^2\chi|\le c/\log(R/r)$. A fixed smooth transition in $\log(|y|/r)/\log(R/r)$ has this property for $\log(R/r)\ge1$. Both graphs have the same first jet at the center. Hence $|s-b|=O(|y|^2)$, $|d(s-b)|=O(|y|)$, and
$
 D^2 b_{\mathrm{new}}=(1-\chi)D^2 b+\chi D^2 s+O(1/\log(R/r)).
$
In these nearly horizontal orthonormal charts the resulting shape norm is bounded by the larger of the two parent bounds plus $O(R)+O(1/\log(R/r))$. The $C^1$ change is $O(R)$. The same $C^1$ estimate holds for its speed derivative: all moving positions have the same center and tangent jets, and the derivative of the tangent chart variable while holding material fixed is $O(|y|)$. Repeat by the actual improper quarter with its material reflection, preserving the oriented normal. First choose a sufficiently large finite $\log(R/r)$ and then a sufficiently small fixed $R>0$. The four inner disks have positive physical width.

The crossing $E(h,u)=E_*$ in R1640 has $E_u<0$ uniformly along its compact graph. Energy and its speed derivative vary continuously with the coefficients and their speed derivatives in $C^0$ by the uniformly coercive weak equation. Thus the grafted family has a nearby simple speed choice, continuous in time. The invariant angular energy still determines the full flat modulus by the quarter symmetry. Renormalize the area as above. Marking translations may be taken continuously near their original values. The registered world positions are uniformly close: for example $C^1$ metric coefficients converge locally in $C^{0,\alpha}$ for some $0<\alpha<1$, since the grafted positions are uniformly bounded in $C^2$ and converge in $C^1$. The harmonic charts and their inverses converge in $C^1$ by the elliptic coefficient estimates. This uses the ordinary $C^1$ proximity of the *positions* and uniform boundedness of first derivatives of the metric; convergence of first derivatives of the metric is unnecessary.

For precision about reach, the original minimum of $\lambda T$ exceeds one tenth of the original initial diameter strictly. There is also a strict local curvature margin since $3.354T<1$. Choose intermediate radii and a curvature ceiling $C'$ such that the desired new threshold stays below the smaller intermediate radius, the larger radius is below the old reach lower bound, and $C'$ times the smaller radius is less than one. The graph estimate supplies this same curvature ceiling after scaling, and the new initial diameter converges to the original one. A uniform $C^1$ perturbation with this ceiling preserves the smaller radius. Indeed, for material pairs off a fixed neighborhood of the diagonal the continuous chord inequalities
$
 |X-X'|^2\ge 2r\, |(X-X')\cdot N|
$
have a uniform positive margin when $r$ is lowered strictly below the old reach. For near pairs the minimizing geodesic length $s$ tends uniformly to zero with their material distance because the first forms have common positive upper and lower bounds. A unit-speed geodesic has space curvature at most $C'$. Its normal height at the starting point is at most $C's^2/2$ and its chord has length at least $s\cos(C's)$ for small $s$. These imply the same chord inequality for all near pairs using the strict curvature margin. Embeddedness follows from local regularity and the separation of far material pairs. The inequalities imply uniqueness in the open normal tube by comparing squared distances to $X+tN$. All constants may be fixed uniformly in time. R1646's $>.4718D_0$ and $>.0789D_0$ marked and unmarked bounds therefore leave the stated strict margins for the changed initial diameter.

**The actual control matrix.** Write $\varphi_i$ for the selected test functions in marked harmonic coordinates, $\tilde\varphi_i=\varphi_i-\int w\varphi_i$ and let $\chi_1\ge0$ be a smooth quarter-invariant cutoff in the union of the spherical interiors, positive on a disk. Write $\kappa\ne0$ for their signed normal curvature, taking the actual area scale into account. A normal speed $f$ supported there has $g'=-2\kappa fg$ pointwise on the entire torus. Therefore $P'=0$, the mean-normalized harmonic coordinates have zero derivative and the derivative of their energy vanishes. With $f_j=-\chi_1\tilde\varphi_j(H)/(2\kappa)$ the matrix of the moment derivatives is exactly
$
 B_{ij}=\int \chi_1\,\tilde\varphi_i\tilde\varphi_j\,w\,d\xi.
$
A linear combination with zero quadratic form is a trigonometric polynomial constant on an open subset. Analytic continuation on the flat torus makes it constant everywhere. The independence modulo constants makes $B$ positive definite. Its entries are continuous in time, and its smallest eigenvalue has a positive minimum for this fixed finite list. For a requested vector $b$ an explicit first-order normal control is $\sum_j f_j(B^{-1}b)_j$. In particular its spatial $C^2$ cost is bounded by $(\sum_j\|f_j\|_{C^2}^2)^{1/2}|b|/\lambda_{\min}(B)$. The true center-speed derivative adds an independent modulus row, with zero entries in the normal columns. Uniform scaling pays area exactly. The finite-dimensional implicit function theorem on the compact time interval realizes every sufficiently small target path as asserted. For nearby parameters the physical controls are defined on the same open material patches. They can be extended smoothly by zero, and all strict geometry is open under these additional $C^2$-small changes.

### Exact matching of a finite moving block

For each fixed $m$, take the real and imaginary parts of the longitudinal modes $4N,8N,\ldots,4mN$ and let $N$ tend to infinity. The spherical-patch construction realizes an actual full-stroke movie for which all these moments equal their own initial values at all times, for every sufficiently large *fixed* $N$. The other Fourier modes are free to change. Here the size of the mismatch can be compared with the nonlinear inverse radius, as follows.

In the patch notation the response matrix $B_N$ tends to the diagonal matrix $(\int\chi_1w/2)I$ uniformly in time. This follows by multiplying sines and cosines and using the Riemann--Lebesgue lemma for the nonconstant terms. All the integrable densities in these estimates form compact families over time. The unmodified density in the marked harmonic chart has two weak spatial derivatives in $L^1$, continuously in time. Indeed the R1640 metric has the stated $C^3$ regularity across its joins, the fixed graft is smooth in a smooth front rectangle, and the uniformly elliptic harmonic-coordinate equations give $C^{3,\alpha}$ charts for any fixed $0<\alpha<1$. The density follows from their Jacobian. Integrating twice in the longitudinal variable now gives an original block difference from its initial values of $o(N^{-2})$, uniformly in time.

Write $a$ for the $2m$ physical coefficients in the control family $f=\sum a_j f_j$. For $|a|\le\epsilon/N^2$ the base-normal height is $O(|a|)$, its gradient is $O(N|a|)$ and its second derivatives are $O(N^2|a|)$. The exact metric of this graph on the original spherical patches is
$
 (1-\kappa f)^2 g+df\otimes df .
$
It agrees with $g$ outside the supports. Before correcting the modulus, the change of $P$ is $O(N^2|a|^2)$ in $L^\infty$ since a conformal multiplier cancels from $P$. Its derivative in any unit coefficient direction is $O(N^2|a|)$. The first-order density term is the previously computed $-2\kappa f D$, with error $O(N^2|a|^2)$ and differentiated error $O(N^2|a|)$. The speed correction is $O(N^2|a|^2)$ with derivative $O(N^2|a|)$ by the harmonic energy identity and the uniform simple crossing. To see uniformity one may hold the controls fixed in material coordinates, supported in common interiors of the nearby spherical patches and taken in the base normal of each speed. All coefficient bounds just used hold there for nearby speeds as well, including the speed derivatives needed for the crossing. The resulting total estimates have the same orders. Uniform area rescaling does not affect normalized moments.

In the base harmonic chart fix the additive mean of the perturbed harmonic coordinates to equal the base mean. Write their periodic difference as $p$. For $c=N^2|a|^2$ and $c'=N^2|a|$ the coercive weak equations give $\|p\|_{H^1}=O(c)$ and $\|\partial_a p\|_{H^1}=O(c')$ in any unit coefficient direction. Uniform ellipticity gives these estimates by testing against the corresponding mean-zero unknown. To compare the moment Jacobian with $B_N$, its term from the derivative of $D$ has error $O(c'+Nc)$, including the shifted phase. For the term with $\partial_a p$ first replace the phase and density by the base ones. An integration by parts against the oscillating exponential bounds it by $O(c')$, since the base density is uniformly $W^{1,\infty}$. The change of phase in that term is bounded by $O(N^2cc')$ by $|e^{is}-1|\le|s|$ and Cauchy--Schwarz. The change of density there costs $O(N(|a|+c)c')$. Normalizing by total area has the same bounds. Constants in this paragraph may depend on fixed $m$, the chosen patches and the true base movie. They are independent of $N$. The Jacobian change on the coefficient ball is thus $O(\epsilon+\epsilon^3)$, uniformly for large $N$.

Choose $\epsilon$ so this bound is less than half the uniform lower singular value of $B_N$. A contraction using $B_N^{-1}$ then reaches every moment change of size at most a fixed positive multiple of $\epsilon/N^2$. The true initial block lies in this ball at every time by the $o(N^{-2})$ estimate. The solutions are continuous in time, vanish at the initial time, and have size $o(N^{-2})$. Their $C^2$ physical change tends uniformly to zero, so the strict whole-tube and displacement bounds persist. Different choices of $N$ here give different physically corrected movies. The fixed-input full-frequency matching required in the problem is stronger.

### An infinite frequency sublattice with an explicit joint inverse

For an integer $N$ let
$
 (T_N v)(z)=N^{-2}\sum_{0\le j_1,j_2<N} v((z+j)/N).
$
This is pushforward under $\xi\mapsto N\xi$ and its $k$th Fourier coefficient is the original $Nk$th coefficient. Fix the positive cutoff from the spherical-patch argument, chosen positive on a smaller open disk. For all sufficiently large fixed $N$, $W_N=T_N(\chi_1 w)$ has positive infimum. Indeed inside one open flat rectangle where $\chi_1 w$ has a positive lower bound there is a complete fundamental square for the lattice $N^{-1}\mathbb Z^2$ at every shift $z/N$. By compactness the rectangle size and lower bound can be chosen uniformly in time using finitely many time neighborhoods. One may take $N$ divisible by four. Functions invariant under the induced quarter on the folded torus then produce admissible physical controls.

For any smooth mean-zero $b$ on the folded torus define
$
 f_b(\xi)=-\frac{\chi_1(\xi)b(N\xi)}{2\kappa W_N(N\xi)} .
$
It has $\int\kappa f_b w=0$ and gives $T_N w'=b$ exactly, with zero first variation of the tagged flat modulus and the charts. For fixed $s$ for which the data have the indicated spatial derivatives, its $C^s$ cost is at most $C_sN^s\|b\|_{C^s}$. For example the $C^2$ cost is finite on this actual family. Derivatives of $W_N$ of order $j$ are bounded by $N^{-j}\|\chi_1 w\|_{C^j}$, and its reciprocal is bounded because the number of lattice representatives inside a fixed smaller rectangle is bounded below by a positive multiple of $N^2$ for large $N$.

This same inverse accommodates any fixed finite band of low modes at the same time. Choose $N$ greater than its maximal coordinate frequency and large enough that an open portion of the cutoff disk overlaps both its horizontal and vertical $1/N$ translates. For each low test put
$
 A_i(z)=T_N(\chi_1 w\varphi_i)(z)/W_N(z),\qquad
 \psi_i(\xi)=\varphi_i(\xi)-A_i(N\xi).
$
Then $T_N(\chi_1 w\psi_i)=0$. The matrix $\int\chi_1w\psi_i\psi_j$ is positive definite: vanishing of a quadratic form makes the corresponding low polynomial agree on the open disk with a function of $N\xi$. On the open overlaps this forces invariance under each $1/N$ coordinate shift. Analytic continuation of the polynomial makes it $N^{-1}\mathbb Z^2$-periodic everywhere. A low polynomial with that periodicity is constant. Subtract the known low response of $f_b$ from the requested low measurements and invert this finite matrix with additional controls $-\chi_1\psi_j/(2\kappa)$. Their folded response is zero, including the constant mode. The finite-dimensional part is uniformly invertible in time for this fixed choice. These are exact linear right inverses. Nonlinear recovery of the full density from the folded measures would also have to deal with the frequencies omitted by the sublattice.

The case of all lattice frequencies has a different quantitative limit. For a fixed proper union of spherical disks, choose two separated orbits of points in the open complement, also separated from the supports of the cutoffs. Around a representative $a$ use the real polynomial $P_{a,N}(\xi)=\prod_{j=1}^2\cos^{2N}(\pi(\xi_j-a_j))$ and average it over the quarter orbit. Each average is exponentially small on the control patches, has mass comparable to $N^{-1}$ and $L^2$ norm comparable to $N^{-1/2}$. The mass estimates follow from the Gaussian upper bound for the cosine power in a period and its positive lower bound on a ball of radius $c/\sqrt N$. They persist with the positive bounded density $w$. Subtract the second average with the unique coefficient that cancels the weighted mean. This coefficient remains bounded above and below, and the two separated peaks retain a polynomial-size global $L^2$ norm. This produces zero-mean polynomials of degree $O(N)$ with exponentially small norm on the patches. The inverse that uses only these patches cannot have a polynomial uniform loss on the full frequency ball. Its finite-dimensional surjectivity consequently leaves a real global tail problem.


## Finite physical comparisons

The [original inputs and returns](../notes/2026-12-10-r1668-physical-shape-and-harmonic-area-moment-comparisons.md) cover three relative-shape developments, three direct physical mothers in harmonic charts and three native-coordinate mothers fitted to area moments. All dependent outputs remain tied to their own initial positions and diameters. The independent fixed-initial developments have whole Gram errors between $.985$ and $1.305$. The three direct harmonic-chart mothers clear the sampled marked-pair requirement but their terminal Gram errors exceed $7.9$. In the native-coordinate area-moment fit, the middle word gives a terminal marked-pair ratio $.20836$, a terminal Gram operator error $.63963$ and a sampled terminal normal radius $.06808$ times its initial diameter. Its observed domain-wide terminal normalized density lies between $.65088$ and $1.47343$. A central finite difference checks that word's full analytic optimization Jacobian to relative error $1.93\times10^{-9}$. These physical runs evaluate changed mothers separate from the exact spherical-patch construction.

The continuum common metric, uniform one-part-per-million Gram bound, full-motion quantitative tube and same-input refinement remain open for the changed mothers.
