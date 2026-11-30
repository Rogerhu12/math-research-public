# The on-shell rotational-field flux and the entire principal waist amplitude

Let a smooth actual embedded isometric upper cap of the type in R176 have a real hyperbolic waist of radius $r$ and waist Gaussian curvature $K<0$, with $N=\mathrm{II}(e_2,e_2)\ne0$, in the oriented meridian/longitude orthonormal frame $(e_1,e_2,n)$, $n=e_1\times e_2$. The first proposition is an exact identity, valid through smooth zero-curvature turns. The symbol conclusion uses the actual single-graph smooth principal cap propagation on a pair of its waist branches (as in the smooth simple-turn return construction); if stated on a general cap it applies on each localized single graph with no other incoming/outgoing branch from that microsupport. It determines the absolute leading amplitude in a stated boundary normalization. It does not specify a Maslov phase or the remainder or solve the closed matching equations.

## Exact flux including the turn

For a classical infinitesimal isometric displacement $Y$, let $\Omega$ be its rotation field, $dY=\Omega\times dF$. Pointwise existence and uniqueness follow by writing $dY$ in an orthonormal tangent basis: its tangential two by two part is skew by infinitesimal isometry, and its two normal components are free, giving the three components of $\Omega$. Conversely a compatible infinitesimal variation of the shape tensor of an actual simply connected cap gives such a field by differentiating the flat Euclidean frame equations (or integrating their linearization); addition of a rigid displacement changes $\Omega$ by an ambient constant. The local differential identity below is also valid for complexified fields by linearity.

Closedness of $dY$ gives $d\Omega(e_1)\times e_2-d\Omega(e_2)\times e_1=0$. Its two tangential components say that $d\Omega(e_i)$ are tangent, and its normal component says that the tangent map $d\Omega$ is trace-free. Write $\Omega=V+w n$, with $V$ tangent. If $S$ is the shape operator in the convention $dn=-S\,dF$, the two identities become
$$ \nabla w=-S V,\qquad \operatorname{div} V=(\operatorname{tr}S)w.$$
For another such field $\widetilde\Omega=\widetilde V+\widetilde w n$ this implies
$$ \operatorname{div}\big(w\widetilde V-\widetilde w V\big)=0: $$
the terms from the gradients cancel by symmetry of $S$, and the two terms involving $\operatorname{tr}S$ cancel separately. This identity divides by neither principal curvature. On a true regular disk the divergence theorem consequently gives
$$ \int_{\rm waist}r(w\widetilde V_1-\widetilde w V_1)\,d\theta=0, \qquad V_1=V\cdot e_1 . \tag{1}$$
The common choice of outward/inward $e_1$ only multiplies the flux by a sign. The apparent polar endpoint contributes zero by regularity, or by boundedness of the flux field and the shrinking physical circumference. The argument also covers adding any constant rigid rotation field before integration. Away from the turn the same two equations give the scalar selfadjoint expression $\operatorname{div}(S^{-1}\nabla w)+(\operatorname{tr}S)w=0$. Formula (1) obtains the global identity without using this singular expression at $K=0$.

## The two high waist components

Put $n_1=\delta N$ and $m_1=\delta M$, $M=\mathrm{II}(e_1,e_2)$. From $dY=\Omega\times dF$ and $\delta n=\Omega\times n$,
$$ \delta\mathrm{II}(e_i,e_j)=\langle d\Omega(e_i)\times e_j,n\rangle . $$
The ambient rotation terms involving the unperturbed second derivative cancel against the normal variation. In particular
$$ \Omega_\theta=r(n_1 e_1-m_1 e_2). $$
In a true periodic infinitesimal cap the ambient right hand side has zero period. One may normalize $\Omega$ on the waist to ambient mean zero before taking its angular primitive; this only subtracts an admissible rigid rotation. Microlocally, with longitude frequency $\eta\ne0$ and $I$ the order-minus-one inverse of $\partial_\theta$, one obtains
$$ V_1=\frac{r n_1}{i\eta}+\text{order }-2,\qquad
 V_2=-\frac{r m_1}{i\eta}+\text{order }-2 .$$
The exact equation $w_\theta=-r(MV_1+NV_2)$ then gives
$$ w=\frac{r^2(Nm_1-Mn_1)}{(i\eta)^2}+\text{order }-3 .$$
All orders here refer to operators on $(n_1,m_1)$; derivatives of the smooth frame and of smooth multipliers cost one order in these symbol calculations. The argument applies also at any transverse parallel with nonzero geodesic curvature, whose connection adds only bounded lower terms.

Take $\widetilde\Omega=\overline\Omega$ in (1) and divide by $2i$. On the positive longitude cone the principal quadratic density is
$$ -r^4\eta^{-3}\operatorname{Re}\big[(Nm_1-Mn_1)\overline{n_1}\big]. $$
The geometric meridional-principal system for $(N,M)$ has eigenlines $(1,\mu_\pm)$ with $\mu_\pm=(M\pm\sqrt{-K})/N$: indeed the linearized Gauss equation gives $\delta L=(2M\,m_1-L n_1)/N$, and the principal Codazzi equations are $(n_1)_s=r^{-1}(m_1)_\theta$, $(m_1)_s=r^{-1}(\delta L)_\theta$. Denote by $A_\pm$ the amplitudes in the $\delta N$ normalization, so $n_1=A_++A_-$, $m_1=\mu_+A_++\mu_-A_-$. The cross terms have identically zero real part, including for overlapping supports. Thus the principal flux is exactly
$$ -r^4\sqrt{-K}\,\eta^{-3}\big(|A_+|^2-|A_-|^2\big). \tag{2}$$
Its absolute weight is the same on both banks and depends only on the intrinsic waist data. Banks defined with other nonsingular combinations of $N,M$ must first be converted to these geometric eigenline amplitudes, or carry the corresponding change-of-basis weights.

## Consequence for a single physical return

Suppose a single returning graph acts on the positive cone from incoming $A_+$ to outgoing $A_-$, written at principal order as $a(\theta)u(\Phi(\theta))$, $\Phi'>0$, where $\Phi$ sends an outgoing base longitude back to its input longitude. This notation identifies input and output circle coordinates; the graph pullback has frequency $\eta_{\rm out}=\Phi'(\theta)\eta_{\rm in}$. This is the one-dimensional homogeneous symplectic graph and its ordinary scalar leading symbol. An amplitude may depend on the frequency sign, held positive here. Use exact linearized cap solutions with localized incoming packet $u=b(\theta)e^{i k\theta}$, $k\to+\infty$. For R176's small smooth cap one can prescribe the true incoming bank by the same strict multiplier estimate there: its boundary form stays strictly negative on the kernel of any sufficiently small $C^1$ perturbation of the reference incoming linear condition. The polar inverse and angular Galerkin shooting give the linearized homogeneous solution by the same finite-dimensional injectivity and compactness argument, with the linear coefficients frozen at this cap. More explicitly the projected linearized cap far Dirichlet chart has equal stable/incoming dimensions, the uniform small-coefficient estimate excludes a kernel and bounds prescribed incoming solutions, and passage to the limit gives the cap solution. In using the smooth single-graph propagation, one may equivalently localize an already available physical boundary solution operator. Elliptic remainders and a crossing-free microlocal cutoff away from that graph do not contribute to the leading packet limit.

Apply (1) to that solution, multiply by $k^3$ and use (2). Since $r,K$ are constant around the rotational waist and all lower semiclassical terms vanish in this limit, one obtains
$$ \int |b(\theta)|^2\,d\theta
 =\int |a(\theta)|^2\,(\Phi'(\theta))^{-3}|b(\Phi(\theta))|^2\,d\theta .$$
Changing variables and allowing arbitrary localized $b$ proves
$$ |a(\theta)|=(\Phi'(\theta))^2. \tag{3}$$
Between two different constant-curvature-on-the-parallel sections the right side is multiplied by the square root of the ratio of the input and output weights $r^4\sqrt{-K}$; with the same waist this ratio is one. Equivalently, conjugating angular-bank amplitudes by $|D_\theta|^{-3/2}$ gives modulus $(\Phi')^{1/2}$, the canonical unitary half-density transport. In particular at an exactly pinned full return with derivative one, the real multiplicative gain is one. Formula (3) gives that gain on all single real returning rays of the on-shell cap, without pairing the rays under reflection. Off-shell coefficients need not be the shape operator of an actual immersion and the rotation-field conservation cannot be assumed there. The formula does not assign a phase at a smooth turn and gives no inverse for a sum of distinct returning graphs.
