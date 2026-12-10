# Signed Gaussian curvature under almost isometric registrations of thick Gauss-supported surfaces

## Positive curvature mass under arbitrary material registration

Let $h$ be a closed smooth surface metric with $|K_h|\le\kappa$, and work at radii smaller than its injectivity radius. Write $P(h)=\int K_{h,+}\,dA_h$, let $Z=\{K_h=0\}$, and let $M_h(u)$ be the positive curvature mass within intrinsic distance $u$ of $Z$. Define
$$
W_s(h)=\frac{12}{\pi s^4}\int [\pi s^2-A_h(B_h(p,s))]_+\,dA_h(p).
$$
Put $c=s\sqrt\kappa$, $a_s=1-c^2/30$ and $b_s=1+c^2\cosh(c)/30$. For $c<\pi$,
$$
 a_s[P(h)-M_h(2s)]\le W_s(h)\le b_sP(h).
$$
In polar coordinates the Jacobi factor satisfies $J''=-KJ$, $J(0)=0$, $J'(0)=1$. Integrating twice and then integrating the area element gives the exact identity
$$
\pi s^2-A_h(B_h(p,s))=\tfrac12\int_{B_h(p,s)}(s-d_h(p,x))^2K_h(x)\,dA_h(x).
$$
The area integral of the nonnegative kernel around any $x$ lies between $(\pi s^4/6)a_s$ and $(\pi s^4/6)b_s$. Indeed the radial Jacobi comparisons with $\sin(\sqrt\kappa t)/\sqrt\kappa$ and $\sinh(\sqrt\kappa t)/\sqrt\kappa$ give relative errors at most $\kappa t^2/6$ below and $\kappa t^2\cosh(c)/6$ above. The ratio of the $t^3(s-t)^2$ and $t(s-t)^2$ integrals is $s^2/5$. Tonelli gives the upper bound. Every positive-curvature point farther than $2s$ from $Z$ contributes only through balls having nonnegative curvature throughout, giving the lower bound.

Suppose two such metrics have area at most $A_*$ and their lengths compare within a factor $B\ge1$ under some material diffeomorphism. Take $Bs$ smaller than both injectivity radii and $s\sqrt\kappa<\pi$. Then
$$
|W_s(h_1)-W_s(h_2)|\le
\frac{12 A_*}{s^2}\frac{\sinh(Bc)}{Bc}(B^4-1)
  +\kappa A_*b_s(B^2-1).
$$
The radius-$s$ ball of either metric lies inside the radius-$Bs$ ball of the other after registration. The two area forms are within factors $B^{\pm2}$. Using the radial upper bound $J(t)\le t\sinh(Bc)/(Bc)$ for the annulus from $s$ to $Bs$ gives
$|A_2(B_2(s))-A_1(B_1(s))|\le\pi s^2[\sinh(Bc)/(Bc)](B^4-1)$. The positive-part function is 1-Lipschitz. The change in the outer measure contributes the second term because each positive ball deficit is at most $\pi s^4\kappa b_s/12$. The ratios at $c=0$ use their continuous values.

For two physical Gauss support changes $F'=F+\nabla\widetilde h(N)$ on regular branches, $N$ and its signed pullback area measure are unchanged on each surface separately. In particular $P(h')$ equals the original positive mass. Assume $\|D^2\widetilde h|_{N^\perp}\|\le L$ and the candidate has reach at least $r$. For each material tangent $v$, $r|dN(v)|\le|dF'(v)|$ and
$$
|dF(v)|\le |dF'(v)|+L|dN(v)|\le(1+L/r)|dF'(v)|.
$$
Thus the positive mass in the new $2s$ neighborhood of $Z$ is at most the *original* signed Gauss measure's positive mass in its intrinsic $2s(1+L/r)$ neighborhood. This last quantity tends to zero as $s\downarrow0$, since $K=0$ on $Z$. An area bound is available from $|dF'|\le(1+L/R)|dF|$ when the original reach is at least $R$. Together the two estimates yield an explicit necessary comparison for any registration. For a common relative tensor tolerance $\varepsilon$, use $B=\sqrt{(1+\varepsilon)/(1-\varepsilon)}$. In particular if the original positive masses differ, families of these bounded support changes with a common positive reach bound cannot approach zero tensor error by changing their material registrations. Fix $s$ first in the displayed bounds and then let $\varepsilon$ tend to zero. A sufficiently small fixed $s$ separates the two original masses. The argument also applies to globally smooth physical normal-preserving changes with the same derivative bound and positive raw orientation.


### The entire signed measure and its components

The same kernel also tests the material distribution. Let $\mu=K\,dA$ and $U_s(h,\phi)$ denote the preceding ball-deficit integral without taking a positive part and with the integrand multiplied by $\phi(p)$. For any Lipschitz $\phi$,

$$|U_s(h,\phi)-\int\phi\,d\mu|\le|\mu|(M)\{b_s s\,\mathrm{Lip}_h\phi+\|\phi\|_\infty(b_s-a_s)\}.$$

Indeed, after interchanging the integrals, $\phi(p)-\phi(x)$ contributes only within distance $s$. The normalized nonnegative kernel has total mass between $a_s$ and $b_s$ around each $x$. Under a $B$-bilipschitz registration $\eta$, the two values of $U_s$, tested with $\phi$ and $\phi\circ\eta^{-1}$, differ by at most $\|\phi\|_\infty$ times the ball comparison bound above. The derivation uses $|K|\le\kappa$ for both signs, so the outer measure term has the same bound for this signed observable.

Fix two compact smooth original material surfaces $X_i$ with positive reach $R_i$. For any sequence of regular Gauss-support changes with $\|C_{h_i}\|\le L_i$ and reach at least $r$, their new and raw material distances are uniformly bilipschitz, since $|dX_i'|\le(1+L_i/R_i)|dX_i|$ and $|dX_i|\le(1+L_i/r)|dX_i'|$. Suppose the new metrics admit registrations $\eta_k$ with length factors $B_k\to1$. In the fixed raw material spaces these registrations and their inverses have uniformly bounded Lipschitz constants. Subsequencing both gives a bilipschitz homeomorphism $\eta$ of the raw material spaces. For a fixed raw Lipschitz test $\phi$, the test and its transported version have uniformly bounded new Lipschitz constants on the two surfaces. The signed measure on each raw material surface remains exactly its original $\mu_i$, including its sign. The kernel comparison first at fixed $s$, then as $s\downarrow0$, gives

$$\int\phi\,d\mu_0=\int\phi\circ\eta^{-1}\,d\mu_1.$$

The injectivity radii in this argument admit the common lower bound $\pi r$ by the conjugate radius comparison and the Fenchel bound on closed geodesics of a reach-$r$ surface. Uniform convergence of the inverse registrations passes the tests to the limit. Thus $\eta_*\mu_0=\mu_1$ as signed measures, and uniqueness of the Jordan decomposition gives the same conclusion for both positive and negative parts separately. The homeomorphism identifies even the strict positive and negative domains. At a raw point with $K_0=0$, continuity gives $|\mu_0|(B_u)=o(u^2)$. The raw bilipschitz inclusions imply $|\mu_1|(B_u(\eta p))=o(u^2)$, and continuity of $K_1$ and the positive smooth raw area density force $K_1(\eta p)=0$. The inverse handles the converse. At a strictly positive point a whole small neighborhood has zero negative mass, so its image cannot contain a strictly negative point. Along with preservation of the zeros this proves strict sign preservation. The argument covers critical zeros and open flat sets. The resulting bijection of all positive and negative components preserves their mass, topology and incidence. Unequal component masses can therefore obstruct arbitrary refinement even when total positive curvature agrees. One sampled pixel decomposition does not certify the topology of any continuous component or a numerical one-ppm obstruction.

### Actual first and last Gauss maps

For the same physical initial surface used by the position-dependent conormal experiment, the positive masses at the two endpoints are approximately 21.03812705 and 18.18295578 on a periodic $241\times251$ mesh. The independently shifted $103\times107$ mesh gives 21.03813544 and 18.18274738. The signed total is within $3.0\times10^{-6}$ of zero at either endpoint on the finer mesh. The eleven-time screen records both choices of pixel neighbors and the material winding classes of their connected components. These numerical results motivate a directed mass integration, whose bounds must come from the complete continuous sections. Ordinary Gauss support preserves this signed measure. The proposed position-dependent conormal change can change it.

At the independent initial material curvature maximum near $(.90346172,.82462549)$ in raw coordinates, the actual one-eighth support has certified normalized curvature within $[.999646,.999654]$. For the entire initial torus, 900,934 Bernstein leaves satisfy both focal inequalities, with 4,837 unresolved addresses retained. This initial calculation applies also to the changed-normal experiment, which fixes its initial world. The signed mass and initial focal data are reproducible from run 48549634325, artifact 16407672644, SHA-256 `eff66aa91df145fff6462532a557e7005c53fdec17f7a84f84f954b89b374bd2`.

The [directed boundary and sign-error integral](R940-a-periodic-frame-boundary-integral-and-only-the-misclassified-sign-curvature-enclose-the-global-positive-Gauss-mass.md) separates the complete positive masses by more than 2.45130691639259. It now supplies the strict hypothesis of the arbitrary-registration obstruction above.
