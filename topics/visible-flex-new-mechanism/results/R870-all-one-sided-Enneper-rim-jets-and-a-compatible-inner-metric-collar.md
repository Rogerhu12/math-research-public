# R870. All one-sided curvature jets at an Enneper rim and a compatible smooth change of material

## 1. Rigidity of the Taylor data from one moving side

Use the actual Enneper disk with $T=3/4$, the same azimuth, normal, conformal coordinate $x$, positive $W=D^2$, $u=D_x/D$ and $K=-u'/W$ as R867. Suppose the spatial immersion joins the actual disk through order two. Assume that the immersion and the rotational metric are smooth on the closed shoulder from the moving side; derivatives taken on opposite sides of the seam need not agree above order two. We only need the resulting one-sided smoothness of $q,H,W,K$ and the two equations below. At $x=0$ the actual normal data are $H=0$ and $q_0(\phi)=2T^2e^{2i\phi}$. Set $V=q-WH$. The exact equations on the moving side are
$$
 V_x=-iV_\phi-2iW H_\phi-W_xH,\qquad
 -KW^2=|V|^2+2WH\Re V.                                                    \tag{1}
$$
These are the same equations used for the third-derivative test of R867. The following argument uses the entire angular trace, including its four marked points with $\Re q_0=0$.

For each $p\ge0$, the traces from the moving side satisfy
$$
 \partial_x^p H(0,\phi)=0,\qquad
 \partial_x^p V(0,\phi)=2^p q_0(\phi),\qquad
 \partial_x^p(-KW^2)(0)=4^p |q_0|^2.                                      \tag{2}
$$
For $p=0$ this follows from the hard boundary values and Gauss. Assume all the statements at orders below $p$. Differentiate the first equation of (1) $p-1$ times. Every term containing $H$ or $H_\phi$ vanishes at the boundary by the inductive hypothesis, because each lower trace of $H$ is the zero function of the entire angle. Thus $\partial_x^p V=-i\partial_\phi(2^{p-1}q_0)=2^p q_0$ there. In the second equation the $p$th derivative of $|V|^2$ is
$$
 \sum_{j=0}^p {p\choose j} 2^j q_0\,2^{p-j}\overline{q_0}=4^p|q_0|^2 .
$$
Only the term $2W(0)\Re q_0\,\partial_x^pH$ remains from the final product. The left side is independent of $\phi$. At a marked angle the remaining product vanishes, so that the common value must be $4^p|q_0|^2$. On all other angular lines $\Re q_0\ne0$, forcing $\partial_x^pH=0$. Continuity then gives that equality at the four marks as well. This proves the induction. For finite $p$ the same argument uses only the indicated ordinary and mixed one-sided derivatives through that order. R867 treats the lower-regularity first step without requiring a radial derivative of $H$.

In particular $E(x)=W(x)u'(x)-4T^4 e^{4x}$ is flat at the inner endpoint. Rotational symmetry enters when one marked value fixes an entire scalar radial trace; the result is not an assertion about nonrotational material metrics. Both the sign and the complex angular phase matter: here $-i\partial_\phi q_0=2q_0$.

## 2. What this forces for an analytic material

Suppose $W$ has a real analytic extension as a function of $x$ to a neighborhood of $0$ from the moving side and remains real analytic along a connected central interval $(0,x_c)$. Only the material is required to be analytic. By (2) the analytic function $E$ vanishes near $0$, hence throughout $(0,x_c)$. The system
$$
 W'=2uW,\qquad u'=4T^4e^{4x}/W,\qquad
 W(0)=T^2(1+T^2)^2,\quad u(0)=(1+3T^2)/(1+T^2)
$$
has a unique solution while $W>0$. Direct differentiation shows it is
$$
 \rho=T e^x,\qquad W=\rho^2(1+\rho^2)^2,\qquad
 u=\frac{1+3\rho^2}{1+\rho^2}.
$$
In particular the material radius $D$ increases strictly from $75/64$ along the entire connected analytic interval. If its limiting radius at the right end is smaller than $75/64$, the hypothesized one-sided smooth immersion is impossible.

For the R860 corrected initial material and each finite real design in its given central windows, $m(t)>0,D(t)>0$ are analytic up to the inner endpoint and along $0<t<t_0$. The positive change $dx/dt=m/D$ has an analytic inverse there. At the cut all windows vanish and the actual radius is $R_b-S/512<75/64$. Thus this particular entire class of materials fails the smooth one-sided test, including the members amended only by R867 equation (3). The conclusion applies whenever the material formulas and the immersion have the stated full one-sided regularity. A piecewise spatial representative with a non-smooth interior seam before the cut needs care: (2) uses only one-sided smoothness on a sufficiently short collar starting at the inner rim, whereas the propagation to the cut is an identity theorem for the *material alone*. Spatial regularity beyond that initial collar is unnecessary. For example this excludes a position smooth on its first finite radial cell up to the hard rim under the indicated connected analytic metric, even when the later position is only $C^2$.

R731 concerns continuation of an analytic geometric identity across an open patch. Here there is no assumption of a common analytic spatial realization across the seam. The moving immersion may have only a two-jet in common with the fixed disk and can be nonanalytic on the moving side. It is the nonlinear boundary compatibility that gives the full analytic *metric* germ. These assertions provide no lower bound for a finite Gram tolerance, do not exclude general $C^2$ immersions, and leave the recorded finite numerical results unchanged.

## 3. A different positive material with an actual isometric inner collar

There is an explicit way to retain the original meridian clock, the outer material, the two hard spatial two-jets and the total prescribed meridian length. Let $m(t),D_b(t)$ be a selected old smooth, positive central material with its two true inner traces; let $\ell(t)=\int_0^t m(s)\,ds$. Solve the strictly increasing scalar equation
$$
 \rho+\rho^3/3=T+T^3/3+\ell(t),\qquad D_E(t)=\rho(t)(1+\rho(t)^2).
$$
It has exactly one positive real solution; differentiation gives $\rho_t=m/(1+\rho^2)$ and $\rho_{tt}=(m_t-2\rho\rho_t^2)/(1+\rho^2)$. In material $(t,\phi)$, the Enneper position
$$
 F_E=(\rho e^{i\phi}-\rho^3e^{-3i\phi}/3,\ \rho^2\cos2\phi)
$$
has first form $m^2dt^2+D_E^2d\phi^2$. Its position and two derivatives on the inner rim are precisely the old fixed ones, since the given $m(0),m_t(0)$ fix $\rho_t(0),\rho_{tt}(0)$. There is no small-divisor or angular truncation in this collar formula.

Choose $0<2\epsilon<t_0$, and any fixed smooth scalar cutoff $\theta_\epsilon$ identically zero on $[0,\epsilon]$ and identically one on $[2\epsilon,t_0]$. For example, between the endpoints set $s=(t-\epsilon)/\epsilon$, $a(s)=\exp(-1/s)$ for $s>0$ and $a(s)=0$ otherwise, and use $a(s)/(a(s)+a(1-s))$. Define
$$
 D_{\mathrm{new}}=(1-\theta_\epsilon)D_E+\theta_\epsilon D_b,\qquad
 g_{\mathrm{new}}=m^2dt^2+D_{\mathrm{new}}^2d\phi^2.                          \tag{3}
$$
Positivity is global. The entire metric beyond the transition, the original total meridian length, and the complete outer deep material are preserved. Both clocks give the same inner derivative and second derivative of circumference in meridian arclength, so $D_b-D_E=O(t^3)$, $(D_b-D_E)'=O(t^2)$ and $(D_b-D_E)''=O(t)$ for the analytic old model. Differentiating the cutoff gives $C^0,C^1,C^2$ changes in radius bounded by $C\epsilon^3,C\epsilon^2,C\epsilon$ for small $\epsilon$, with $C$ depending on the actual selected material and the fixed cutoff. The product $(D_b+D_{\rm new})(D_b-D_{\rm new})$ gives the corresponding angular metric changes. This assigns a new target identity. Neither these order estimates nor a previously purchased numerical peak constitutes a compatibility check for an unchanged target.

For an existing $C^2$ spatial seed $F_b$ with the hard traces, set $F_{\rm new}=(1-\theta_\epsilon)F_E+\theta_\epsilon F_b$. It realizes (3) exactly on the entire inner collar; in the transition it is a trial with all three Gram residuals present. The hard join gives $F_b-F_E=o(t^2)$, $(F_b-F_E)_t=o(t)$ and $(F_b-F_E)_{tt}=o(1)$ uniformly on a sufficiently short collar. For angular and mixed terms use $(F_b-F_E)_\phi=o(t)$, $(F_b-F_E)_{t\phi}=o(1)$ and $(F_b-F_E)_{\phi\phi}=o(1)$. These follow from the hard two-jets by integration and compact angular continuity. Consequently the constructed seed converges to the original one in $C^2$ as $\epsilon\downarrow0$. In particular an immersed old seed remains immersed for sufficiently small $\epsilon$. This supplies no automatic global reach, support distance, curvature allowance or closure through the transition.

A second choice which leaves no open Enneper collar is $D_{\rm flat}=D_E+\theta_0(t)(D_b-D_E)$ with a positive $\theta_0$ on $t>0$ that is flat at $0$ and equals one before the cut. It satisfies every condition (2) on the material germ. Unlike (3), this variation has no supplied exact inner realization for $t>0$. Formula (3) gives a simpler exact collar port. For the search on its complement one can retain smooth angular controls with no analytic strip. For example, take $0<h<\pi/4$, the principal angular difference $d\in(-\pi,\pi]$ relative to a freely chosen center, and $\psi_h(d)=\exp[-1/(1-(d/h)^2)]$ for $|d|<h$, zero otherwise. Its periodic extension is smooth, nonanalytic and has infinite Fourier support. Translates and the corresponding reflected pairs give signed spatial normal or Cartesian controls. Entire angular functions alone could impose an extra analytic-strip hypothesis; the independently derived R869 condition on the true curvature field remains relevant. These trial controls assert no such regularity or solvability for the final mean curvature. Any numerical evaluation must retain the tail error, the transition joins, the whole outer cap, and all physical and metric tests. The compatibility proven here neither constructs a solution on that complement nor certifies such a search.
