# R157. Exact finite-amplitude pinning of the four arithmetic characteristic rays

**Proved.** On the arithmetic flat-pole model, for every sufficiently small reflecting real shape field, on-shell or prescribed as a trial, a single scalar radial metric coefficient fixes a four-cycle of its actual principal characteristics. The fourth-return derivative equals one at every point of that cycle. An odd longitude change puts all four points exactly at the original arithmetic waist longitudes. The result is finite in the field size and requires no smallness of the product of field size and angular frequency. A cap solution, the returning wave amplitude, and an inverse on general angular data are separate issues.

Use the [arithmetic sphere](R150-supplement-closed-flat-pole-sphere-arithmetic-modes-and-open-grip.md) with $\alpha=1+1/(2d)$, period $T=2\pi/d$, $q=1-\alpha^2\operatorname{sech}^2x$ and $x_*=\operatorname{arcosh}\alpha$. Choose smooth even $v$ supported in a compact subset of $|x|<x_*$ and satisfying $\int_0^{x_*}v/\sqrt{-q}\,dx\ne0$. Put $q_c=q+cv$ for small $c\in\mathbb R$. Its positive turning point is still exactly $x_*$. This scalar variation comes from an actual rotational metric: keep $h$ unchanged, solve $y_{g,c}''=(q_c+h''/h)y_{g,c}$ with initial data $(1,0)$ at zero and use $w_g=y_{g,c}/h$, $d\tau=dx/h^2$, $w_{g,\tau\tau}=h^4 q_c w_g$ to reconstruct radius and height. Exterior equations are unchanged and the growing coefficient stays positive. The actual closed $C^2$ two-pole reconstruction is given in [R153](R153-cubic-resonance-design-with-open-grip-and-geometric-controls.md).

On the upper belt prescribe real periodic $U,W$, with $U$ longitude-odd and $W$ longitude-even, close to $(0,1)$ in $C_x^0 C_\theta^2([0,x_*]\times\mathbb R/T\mathbb Z)$, $W>0$. In the actual Gauss--Codazzi variables these mean
$$
 \rho=a^2+B,\qquad U=Q/(h^2\rho),\qquad W=a^2/\rho .
$$
They are also valid independent shape coordinates in a metric design, with $\rho=a^2/W$, $Q=h^2\rho U$. The principal polynomial of the linearization, up to a nonzero factor, is
$$
                  p=(\xi-U\eta)^2+q_c W^2\eta^2 ,
$$
where $(\xi,\eta)$ are dual to $(x,\theta)$. Indeed $\rho_\tau-Q_\theta=\gamma(P\rho+E)$ and $Q_\tau-E_\theta=0$ with $E=(Q^2+Pa^4)/\rho$ and $P=h^4q_c$. Differentiating these fluxes and putting $d\tau=dx/h^2$ gives the displayed symbol, including its moving mixed coefficient. On the upper oscillatory belt the two projected ray ODEs are
$$
             d\theta/dx=-U(x,\theta)\ \pm\sqrt{-q_c(x)}\,W(x,\theta).
$$
Denote their waist-to-turn maps by $A_\pm$, with real lifts determined by these initial-value ODEs. They are increasing circle diffeomorphisms by angular uniqueness and the positive exponential solution to the angle-variation equation. For radially smooth coefficients the Hamiltonian ray returns on the other sheet: at $x=x_*$, $\xi=U\eta$, $\dot x=\dot\theta=\dot\eta=0$, while $\dot\xi=-q_c'(x_*)W^2\eta^2\ne0$ for $\eta\ne0$. Thus $\ddot x=2\dot\xi<0$ and this is a genuine turning maximum with a unique common longitude. The ODE-based two-leg return is also defined with the claimed continuous radial regularity, without using derivatives of the fields there.

The upper return is $G=A_-^{-1}A_+$. With $R\theta=-\theta$ the ODEs give $A_-=RA_+R$ as actual real lifts, hence $RGR=G^{-1}$. At $U=0,W=1$, $G$ translates by $2\int_0^{x_*}\sqrt{-q_c}\,dx$. At $c=0$ the integral is $\pi(\alpha-1)/2=\pi/(4d)=T/8$ (the substitution $u=\sinh x$ followed by a sine substitution gives the well action), so $G$ is translation by $T/4$.

The scalar map $(U,W,c)\mapsto G^4(0)-T$ is $C^1$ on a neighborhood in the indicated product Banach space. Differentiate the ODE integral equations and use Gronwall. Initial-angle derivatives and their continuous dependence follow from the same equations, and the square-root dependence on $c$ is smooth because the varying part is compactly supported strictly inside the turn. Finite composition and inversion at the evaluated scalar arguments consequently have continuous first derivatives. At the reference, the scalar partial derivative in $c$ is
$$
                 -4\int_0^{x_*}\frac{v}{\sqrt{-q}}\,dx\ne0.
$$
The Banach implicit-function theorem gives a unique small $c=c(U,W)$, $C^1$ in the fields, imposing the exact real-lift equality $G^4(0)=T$. This is a neighborhood identity in the shape variables; it does not suppose that the independent remaining surface equations have been solved.

Write $g=G(0)$, close to $T/4$. By reversibility, $-G^2(0)=G^{-2}(0)=G^2(0)-T$, and $-G(0)=G^3(0)-T$. Its four-cycle is precisely $(0,g,T/2,T-g)$ modulo $T$. Differentiating $RG^4R=G^{-4}$ at zero gives $(G^4)'(0)=1/(G^4)'(0)$, hence $(G^4)'(0)=1$ by monotonicity. Conjugation by $G$ gives the same derivative at the other three points. The explicit lift
$$
 \chi(\theta)=\theta+\frac{T/4-g}{\sin(2\pi g/T)}\sin(2\pi\theta/T)
$$
is odd and close to the identity in any fixed $C^k$ norm, with positive derivative for small data. It fixes $0,T/2$ and sends $g,T-g$ to $T/4,3T/4$. Thus $\chi G\chi^{-1}$ permutes the original four arithmetic singularity sites exactly. The covariable also returns with its initial value. Indeed along the null energy surface the homogeneous Hamilton flow preserves the restriction of the canonical one-form (the Lie derivative of that form is, up to orientation convention, $d(\xi p_\xi+\eta p_\eta-p)=dp$). On the return section this is $\eta\,d\theta$, and the return has covariable $\eta/G'$. Alternatively the same formula follows from the two scalar ray-variation equations at continuous radial regularity.

For a smooth pinned fourth return $F$ the purely kinematic consequence for scalar conormal traces is explicit. At each singularity $F(t)=t(1+O(t))$ in its centered longitude $t$. Composing the terms $t^{p-1}\log|t|$ and $t_+^{p-1}$ with this fixed-point map leaves their leading coefficients intact and changes them by $O(|t|^p(1+|\log|t||))$, with the corresponding differentiated expansions, by Taylor's formula. This last assertion concerns pullback by the actual ray map. The true cap/waist boundary operator has its own amplitude and lower-order terms; uniform tame inversion and an exact closed isometric family are not implied.
