# R940C. A bipolar Green function for the two spatial directions of a closed material sphere

Let $(M,g)$ be a smooth closed oriented material sphere. Fix a centre $c$ and a smooth scalar $R>0$ with $|dR|_g<1$. Put $h=g-dR\otimes dR$ and $k=h/R^2$. This construction prescribes the distances of all labelled points from $c$. The two angular variables of their position are unknown. The earlier [squared-distance theorem](R940C-squared-distance-on-the-whole-fixed-sphere-and-convex-thickness-constraints.md) expresses exact reconstruction by the unit curvature of $k$. Here a single real linear elliptic equation produces an embedded physical candidate for every such $R$, and the exact angular freedom reduces to three scalar parameters.

## A global sphere chart from two material poles

Choose distinct $p_0,p_\infty$. With the Laplacian $\Delta=\operatorname{div}\nabla$, solve
$$
(\Delta_k u)\,dA_k=2\pi(\delta_{p_0}-\delta_{p_\infty}).
$$
Fix one additive constant. In local isothermal parameters the two singular terms are $\log|z|$ and $-\log|z|$. Existence follows by subtracting these terms times smooth local cutoffs: the remaining smooth source has integral zero, so the closed-surface Poisson equation has a smooth solution modulo constants. In a pole chart the difference from the singular logarithm is harmonic. The weak equation acts on smooth test functions with right side $2\pi(\psi(p_\infty)-\psi(p_0))$ for the positive Dirichlet form. The full logarithm has infinite Dirichlet energy. A conforming energy solve applies to its regular remainder.

On the twice-punctured sphere define $d\nu=*du$ with the orientation making $u+i\nu$ locally holomorphic. The form is closed. Its period on a positively oriented small circle about $p_0$ is $2\pi$, by the logarithmic term. All periods are integral multiples of $2\pi$, since the twice-punctured sphere has one homology generator. Thus $z=\exp(u+i\nu)$ is globally single-valued and holomorphic there. The local expansions give exactly one simple zero at $p_0$ and one simple pole at $p_\infty$. A nonconstant meromorphic function on a compact connected surface has constant total degree, counting local multiplicities in each fiber. Here the fiber at infinity has degree one. Every fiber therefore contains one point with multiplicity one. This proves invertibility and absence of branch points, including at both poles. For the classical genus-zero degree-one argument, see [L. Schwartz, Lectures on Complex Analytic Manifolds, lecture 25](https://mathweb.tifr.res.in/Documents/Publications/Lectures/tifr04.pdf#page=149).

With the outward orientation one may take the inverse stereographic map
$$
P=(\operatorname{sech}u\cos\nu,\ \operatorname{sech}u\sin\nu,\ -\tanh u).
$$
This is a smooth diffeomorphism $M\to S^2$. The apparently singular expressions at the poles are evaluated in the smooth $z$ and $1/z$ charts. Orthogonality and equal lengths of $du$ and $*du$ give
$$
P^*g_{S^2}=\lambda k,\qquad \lambda=\operatorname{sech}^2(u)\,|du|_k^2>0 .
$$
The expression extends smoothly and positively across the poles by the proven degree-one property.

## The physical metric and its three remaining scalar parameters

Set $X=c+RP$. It is embedded, since each ray from $c$ contains exactly one point of its image. Its physical first form is
$$
g_X=dR\otimes dR+R^2\lambda k
=\lambda g+(1-\lambda)dR\otimes dR .
$$
In an orthonormal $g$ frame the two relative eigenvalues are $\lambda$ and $\lambda+(1-\lambda)|dR|_g^2$. In particular $\|g^{-1/2}(g_X-g)g^{-1/2}\|_{\rm op}=|\lambda-1|$ everywhere. This includes the mixed entry in every original chart.

For $b\in\mathbb R^3$, set $a=\sqrt{1+|b|^2}$, $A=I+bb^T/(1+a)$ and define $P_b=(AP+b)/(a+b\cdot P)$. Its spherical metric factor is $(a+b\cdot P)^{-2}$. Indeed the Lorentz map applied to the null vector $(1,P)$ gives $(a+b\cdot P)(1,P_b)$; differentiating and taking the Lorentz norm uses $P_b\cdot dP_b=0$. Any orientation-preserving conformal automorphism of the sphere is a Möbius map; each is a spherical rotation followed or preceded by such a boost. One direct verification uses stereographic coordinates and a determinant-one complex $2$ by $2$ representative. Its polar decomposition separates a unitary rotation and a positive Hermitian determinant-one matrix. Diagonalizing the latter by a unitary matrix reduces it to a positive stereographic dilation, whose sphere formula is the boost along the polar axis. Orientation reversal introduces one fixed orthogonal reflection. Consequently the metric factor of any such postcomposition has precisely the displayed form for some $b$.

The exact equation with this prescribed $R$ has a solution if and only if
$$
\sqrt{\lambda}=a+b\cdot P\quad\text{on all of } M,\qquad a^2-|b|^2=1,\quad a>0.
$$
In fact any exact angular map must pull the round metric back to $k$, hence is a local isometry and, on the compact sphere, a global diffeomorphism by the covering argument. Relative to $P$ it is a conformal automorphism. Conversely the displayed identity makes $c+R P_b$ an exact isometric embedding. For each selected $b$ the actual relative metric error is $\left|\lambda/(a+b\cdot P)^2-1\right|$. A finite-error comparison in this conformal family does not exhaust nonconformal near-isometries with the same $R$.

## Derivative for physical radius selection

In material coordinates the coefficient of the Green Dirichlet form is $A_k=\sqrt{\det h}\,h^{-1}$, since the two-dimensional form is independent of the scalar factor $R^{-2}$. For a smooth perturbation $\dot R$ supported away from the two poles, $\dot h=-(d\dot R\otimes dR+dR\otimes d\dot R)$. The exact linearized solution in the same additive gauge satisfies
$$
\int d\psi^T A_k\,d\dot u=-\int d\psi^T\dot A_k\,du,\qquad
\dot A_k=\sqrt{\det h}\,[\tfrac12\operatorname{tr}(h^{-1}\dot h)h^{-1}-h^{-1}\dot h h^{-1}].
$$
The log singularities are unchanged under this support assumption. The same elliptic operator can serve all radial columns. Write $z_h=h^{-1}du$, $V=du(z_h)$ away from the poles. Then
$$
\dot{\log\lambda}=2\dot R/R-2\tanh(u)\dot u
 +\big(2z_h\cdot d\dot u-z_h^T\dot h z_h\big)/V .
$$
The corresponding angular field satisfies $d\dot\nu=\dot *\,du+*\,d\dot u$, with one angular gauge. When pole data change, their local singular charts must be varied as well. These formulas concern a smooth selected family. Uniform ellipticity and fixed local coefficients at the poles give smooth dependence for a smooth radius path, by solving for its regular part and fixing both gauges. The resulting true two-jets may be computed in regular Cartesian pole charts.

A discretization has additional obligations. A numerical conjugate obtained by projection may have nonzero residual and a finite map may have a Jacobian error; the actual Cartesian six-jet and all three fixed-metric entries of its fitted position must then be read. Continuous reach, all-time material displacement and noncongruent image change are separate geometric conclusions. This theorem selects physical directions on the same closed material sphere without prescribing a fixed open cap.

## Orientation and congruence checks for the reconstructed bodies

An approximate pair of Green fields need not be exactly conjugate. On a round material chart $(\theta,p)$, suppose its angular functions have the form $u=\log\tan(\theta/2)+f$ and $\nu=p+v$, where $f,v$ are smooth single-valued functions on the material sphere. In particular solid spherical harmonics give functions smooth through the two poles. Set $D_f=\cosh f-\cos\theta\,\sinh f>0$. The unboosted spherical position has horizontal complex coordinate $\sin\theta\,e^{i(p+v)}/D_f$ and vertical coordinate $(\cos\theta\cosh f-\sinh f)/D_f$. These formulas extend smoothly and can be differentiated in Cartesian pole charts. The signed round-area Jacobian of its composition with the specified Möbius transformation is
$$
 J_b=\frac{(1+\sin\theta\,f_\theta)(1+v_p)-\sin\theta\,f_p v_\theta}
 {D_f^2(a+b\cdot P)^2}.
$$
Indeed the unit target area pulls back to $\operatorname{sech}^2u\,du\wedge d\nu$, and $\operatorname{sech}u=\sin\theta/D_f$. Division by $\sin\theta$ gives the expression above. At a pole use its smooth area-form ratio. The homotopy multiplying $f,v,b$ by a parameter from zero to one preserves degree one. A uniform positive lower bound on $J_b$ therefore gives a global diffeomorphism. For a positive radius the resulting full position $X=c+RP_b$ is an embedded sphere regardless of its metric residual.

For such a radial body its volume and first two uncentered moments about $c$ are
$$
 V=\tfrac13\int R^3 J_b\,d\omega,\qquad
 m=\tfrac14\int R^4 P_b J_b\,d\omega,\qquad
 S=\tfrac15\int R^5P_bP_b^T J_b\,d\omega .
$$
These follow by integrating along the complete physical rays. A difference in volume or in the ordered spectrum of $S/V-mm^T/V^2$ between two times proves noncongruence under the full Euclidean group. For compact surfaces the infimum of their Hausdorff distances after rigid registration is attained: the orthogonal part is compact and translations escaping to infinity cannot minimize. Hence such a strict difference implies positive image displacement. For a blend with an earlier physical immersion use the actual position and its two actual tangents in the divergence theorem instead of assuming it is radial. For any consistently oriented embedded sphere these integrals about $c$ can be calculated by replacing $R^3J_b\,d\omega$ throughout by $(X-c)\cdot N\,dA$, then using $X-c$ and $(X-c)(X-c)^T$ for the first and second extra factors. To see this, the divergence of $(x-c)$ times a homogeneous polynomial of degree $j$ in $x-c$ is $(3+j)$ times that polynomial. A signed volume or a spectrum difference from one finite quadrature is a measurement; a strict noncongruence proof requires control of its integration error.
