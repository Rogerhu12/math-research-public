# Two harmonic material coordinates and their area distribution test the entire fixed metric on a registered annulus

Let $I$ be the actual first form of a fixed physical annulus, in coordinates $(s,u)\in[s_0,s_1]\times\mathbb R/(2\pi\mathbb Z)$. The target on the same annular strip is a fixed positive metric $g=A(s)ds^2+p(s)^2d\theta^2$. Set $x(s)=\int_{s_0}^s\sqrt{A}/p$, $x_1=x(s_1)$, and $C=2\pi x_1$, so $g=p(s(x))^2(dx^2+d\theta^2)$. We are free to change both interior coordinate functions. Fix their values on the two rims to $(0,u),(x_1,u)$ modulo $2\pi$. The proof allows arbitrary fixed degree-one boundary angle diffeomorphisms with the same modification of the Dirichlet data. Assume uniformly positive $C^{1,\alpha}$ metric coefficients, $0<\alpha<1$, and $C^{2,\alpha}$ boundary data in smooth annular coordinates. This suffices for $C^{2,\alpha}$ Dirichlet solutions.

Lift the angle with increment $2\pi$ under $u\mapsto u+2\pi$. Its relative winding is an integer $m$, giving lifted boundary values $u,u+2\pi m$. At fixed $m$ solve two scalar harmonic Dirichlet problems for the physical $I$, with these angle values and with radial values $0,x_1$. Write $H_m=(h,\psi_m\bmod2\pi)$ for the pair and
$$
 E_m=\tfrac12\int (|dh|_I^2+|d\psi_m|_I^2)\,dA_I.
$$
The differential of the lifted angle is periodic. Subtracting $u$ gives an ordinary real single-valued Dirichlet unknown. Each problem has a unique solution. In particular $h$ is independent of $m$ and $\psi_m=\psi_0+2\pi m h/x_1$; $E_m$ is a strictly convex, coercive quadratic in $m$. For unrestricted relative winding one must test every integer compatible with the bound below. For a reflection-preserving relabeling that fixes $u=0$ along the whole meridian, the continuous lift anchored there gives $m=0$.

**Finite-tolerance test.** Suppose an orientation-preserving diffeomorphism $\Phi$ of this class satisfies $(1-\epsilon)\Phi^*g\le I\le(1+\epsilon)\Phi^*g,\ 0\le\epsilon<1$. Regard $\Phi=(l,\vartheta)$ in the flat coordinates $(x,\theta)$. Write $a_\epsilon=(1-\epsilon^2)^{-1/2}$. Then
$$
 C\le E_m\le C a_\epsilon,\qquad
 \int (|d(l-h)|_I^2+|d(\vartheta-\psi_m)|_I^2)dA_I
       \le 2(Ca_\epsilon-E_m).
\tag{1}
$$
For any bounded Lipschitz test $f$ on the flat target cylinder one further has
$$
 \left|\int f(H_m)\,dA_I-\int f\,dA_g\right|
 \le \epsilon\int |f|\,dA_g+
 {\rm Lip}(f)\sqrt{\mathrm{Area}_I}\,C_P\sqrt{2(Ca_\epsilon-E_m)}.
\tag{2}
$$
Here $C_P$ is a Dirichlet Poincaré constant on the physical annulus. For example a valid squared upper bound is
$$
 C_P^2\le { (s_1-s_0)^2\over\pi^2}\,
 { \sup\sqrt{\det I}\over
   \inf\lambda_{\min}(\sqrt{\det I}\,I^{-1})}.
$$
This follows from the one-dimensional Dirichlet Poincaré inequality on each $u$-ray. The integrals on the left of (2) include the *actual physical area*. They test absolute scale over the entire interior.

For the proof, every smooth pair $D=(l,\vartheta)$ with the given period and boundary traces has $\int dl\wedge d\vartheta=C$ by Stokes, including $H_m$. The arithmetic-geometric mean on two covectors bounds the Dirichlet energy below by this signed integral even when the local Jacobian changes sign. For a diffeomorphism $\Phi$ as above, let $d\ge1$ be the ratio of the two singular values with respect to $I$ and the flat target. The target conformal factor cancels from the ratio, so $d\le\sqrt{(1+\epsilon)/(1-\epsilon)}$. Energy density divided by the positive Jacobian is $(d+d^{-1})/2\le a_\epsilon$. Integrate, and use the Dirichlet principle for $H_m$. Its energy is orthogonal to every zero-trace periodic variation, so the squared difference of differentials equals twice the energy difference. This gives (1). The two lifted component differences vanish at both boundaries. Their flat-target distance is no larger than the Euclidean norm of the lifted difference; Poincaré and Cauchy–Schwarz bound the error when $f(\Phi)$ is replaced by $f(H_m)$. Finally $dA_I/dA_{\Phi^*g}\in[1-\epsilon,1+\epsilon]$; integration in the target proves (2).

**Exact converse.** A fixed-label isometry of this boundary and winding class exists exactly when $E_m=C$ and $(H_m)_*dA_I=dA_g$. Indeed equality of energy and signed area forces the positive Cauchy–Riemann relation $d\psi_m=*_{I}dh$ everywhere. In oriented isothermal source coordinates $e^{h+i\psi_m}$ is holomorphic, and the strict maximum principle for $h$ puts every interior point inside the target annulus. The map is proper there since both source boundary components have their prescribed constant $h$. Its degree is one: the outer boundary winds once around every interior target value in the exponential plane, and the inner boundary winds zero times around it. Each preimage has positive holomorphic multiplicity, so every interior point has exactly one simple preimage. At the boundary, the given nonvanishing tangential derivative and the Cauchy–Riemann relation also give full rank. Hence $H_m$ is a conformal diffeomorphism of the closed annuli. If its transported area equals $dA_g$ against every Lipschitz test, its conformal factor relative to $g$ is one by continuity. Conversely an isometry satisfies both equalities by (1)–(2) at $\epsilon=0$. In the cylinder-capped application both collars have to be compared and registered on the final physical position. If $I=g$ throughout each collar in the original coordinates and the boundary registration is the identity, this isometry is the identity there: in the shared flat-cylinder complex coordinate $x+iu$, the difference of the lifted coordinate maps is holomorphic on the interior and continuous up to the boundary line, where it vanishes (subtract the constant angular lift $2\pi m$ as needed). Schwarz reflection across that line followed by the identity theorem gives equality throughout the connected collar. No assertion here supplies those equalities in a collar where the actual physical position has a different metric.

**Lower and upper bounds in a numerical test.** A finite Ritz solution supplies an upper bound for the true Dirichlet minimum when its energy is integrated rigorously. A lower bound follows by writing $D_I=\sqrt{\det I}\,I^{-1}$ in the original coordinates. For each channel with any fixed extension $f_0$ of its required traces and period, every periodic divergence-free two-component flux $v$ gives
$$
 E_{\min}(f_0)\ge\int\left(df_0\cdot v-\tfrac12 v^\top D_I^{-1}v\right)ds\,du .
$$
Complete the square and integrate the gradient of the zero-trace periodic difference by parts. Constants and rotated gradients of periodic stream functions furnish exact divergence-free tests; no boundary-flux condition is required. Add the two bounds. A primal-dual gap bounds the squared $I$-gradient error of the trial by twice that gap and hence bounds the error for each Lipschitz observation in (2) by Poincaré. A sampled energy, or finitely many area moments alone, does not settle the exact converse. The earlier squared-radius and original sphere Green constructions use other metrics or boundary registrations. Here $I$ always comes from the completed physical position and $g$ stays frozen throughout; both exact conditions directly test that entire position after every admissible interior material relabeling. [Physical nonrigid spheres and their two compatible cylinder disks](../notes/the-twenty-first-sphere-replaces-both-polar-disks-and-fits-the-full-cartesian-latitude-fields.md)
