# Relative strains on a macroscopic pair and the full low angular response on a single sphere

**Status: proved within the stated linear and finite-observation scopes.**

Take the rotational mother of [R1678](R1678-a-thick-high-mode-sphere-and-a-macroscopic-four-frequency-motion.md), with even regular first bendings of orders $2$ and $m\equiv2\pmod4$. Choose its arbitrarily small nonzero higher coefficient after fixing $m$. The stroke has the macroscopic material and thickness margins of that construction. For statements about every distribution on a smooth sphere use its smooth polar version, as specified below.

1. For the oppositely signed embeddings $F_\pm=X\pm Y$ every distributional symmetric tensor that annihilates both linearized first-form maps vanishes. The difference of the two first-form derivatives has dense image in the smooth tensor topology.
2. For each prescribed finite angular order $N$, take $m>2N+2$. At each single real $F=X+Y$ of this phase family, the derivative of the first form projected onto all material angular orders $|k|\le N$ has dense image in that full projected smooth tensor space. Both symmetry types are allowed together and the radial variable is unrestricted. Every finite set of independent continuous linear measurements on that space is simultaneously controllable. The finite-dimensional right inverses can be chosen smoothly through the phase torus. No lower bound independent of $N$, $m$ or the high amplitude is required by these conclusions.

## The smooth physical choice

In the notation of R1678 and [R1693](R1693-a-common-asymptotic-direction-on-isometric-spheres-and-its-location-on-the-two-mode-mother.md), $r'=-ur$, $u'=-Q-u^2$, $z'=Lr^2$, $Q=P'/2-P^2$, $h_2'=-2P h_2$, and $h_j''+j^2Qh_j=0$. The original meridian has $Q>0$ for $0<x<b$, $Q'(b)<0$, and $Q<0$ for $x>b$. Indeed the polynomial $U$ in the last meridian calculation of R1678 has exactly one sign change, a positive constant and negative leading coefficient. Its unique positive root is simple by Descartes' rule with multiplicities. Its change of variable is a regular increasing coordinate away from zero. The small perturbation selecting the second kernel is supported strictly inside the positive interval, so these properties persist. Also $P>0$ for $x>0$, and the untouched waist satisfies $P=p x^3+O(x^5)$ with $p>0$, $Q=c x^2+O(x^4)$ with $c=3p/2$.

One may retain any fixed exact high resonance while replacing the far pole tail by the smooth constant tail of [R1680](R1680-two-shared-meridian-controls-for-independent-phases.md). Make that cutoff arbitrarily far out and vary $P$ by one more bump in a compact interval inside $\{Q>0\}$. The first derivative of the simple high eigenvalue is a nonzero factor times
$$
\int h_m^2(\zeta'/2-2P\zeta)\,dx
=-\int h_m(h_m'+2P h_m)\zeta\,dx .
$$
The last density cannot vanish on a positive-$Q$ interval: there $h_m$ would locally coincide up to scale with $h_2$, contrary to the distinct differential equations. Choose the bump with nonzero derivative. The potential of the tail cutoff tends to the original in the uniform norm, and the isolated simple eigenvalue and its bump derivative depend continuously on this bounded perturbation. The one-dimensional implicit function theorem restores that eigenvalue exactly by a bump tending to zero. The second-order kernel remains exact by the Riccati formula for every such $P$.

For fixed $m$, the normalized regular high fields converge on every compact radial interval. On the far negative tail their magnitude and their first two derivatives are bounded by a fixed multiple of $\exp[-m(B-\delta)x]$ for each fixed small $\delta>0$, uniformly once the cutoff is sufficiently distant. This follows by comparison with the positive decaying exponential barriers for $h_m''=-m^2Q h_m$ after its last zero, and the differential equation then bounds the derivatives. The radius is bounded below by a constant times $\exp[-(B+\delta)x]$ there by the equation for $G=1/r$. Conversion of two polar derivatives costs at most a constant times $r^{-2}$ for the displayed high field. Taking $\delta$ with $m(B-\delta)>2(B+\delta)$ gives uniform smallness in spatial $C^2$ on the remaining tail. For $X$ and $Y_2$ use the $C^2$ pole comparison in R1680. Thus the same prescribed fixed nonzero high coefficient and the whole compact family can be made arbitrarily $C^2$-close to the original full-stroke R1678 family. All its strict reach and diameter margins persist after a sufficiently distant cutoff and sufficiently small restoring bump. For a fixed input with a positive image discrepancy the latter persists by uniform convergence. The new constant-tail charts are smooth. The stable elliptic polar neighborhoods follow from the original positive polar caps and the strict polar second-form eigenvalues.

## The complete common distributional stress

For equal induced metrics, a symmetric distribution annihilating both first-form derivatives can be written as a contravariant distributional tensor $T$ relative to the common area. The adjoint equations are
$$
\operatorname{div}_gT=0,\qquad \mathrm{II}_+:T=\mathrm{II}_-:T=0. \tag{1}
$$
The equations follow by testing tangential and normal physical variations separately. On $0<x<\infty$ write $(U,V,H)=(T^{xx},T^{xq},T^{qq})$ and $w=W_z$ for the vertical rotation component of the bending $Y$. If the coefficients of $Y$ are $e_n$ and its phases are $\psi_n$, then
$$
w=\sum_{n=2,m}e_n(n-1/n)h_n(x)\sin(nq+\psi_n).
$$
The mother's shape form is a positive multiple of $-Q\,dx^2+dq^2$. The rotation gradient in the basis $X_x,X_q$ is
$$
dW=\frac1{z'}\begin{pmatrix}w_x&w_q\\-Qw_q&-w_x\end{pmatrix}.
$$
Its first row follows by taking vertical components. The remaining row follows from zero trace and self-adjointness against the mother's shape form, established in R1693. Consequently the second form $c(v)=n_X\cdot(d_vW\times dX(v))$ is a positive multiple of $Qw_q\alpha^2+2w_x\alpha\beta+w_q\beta^2$ for $v=(\alpha,\beta)$. The exact finite identities for $\mathrm{II}_\pm$ in R1693 give the global algebraic conditions
$$
H=QU,\qquad w_x V+Qw_q U=0. \tag{2}
$$

At $x=b$ the meridional acceleration $X_{xx}$ is parallel to $X_x$ and $W_x$ is parallel to $X_x$ by the displayed rotation gradient. Hence $(F_\pm)_{xx}$ is the same scalar multiple of $(F_\pm)_x$; in particular $\Gamma^q_{xx}(g)=0$ all round that circle. On an open angular arc with $w_xw_q\ne0$, (2) allows one to substitute $V=-Q(w_q/w_x)U$ into the first divergence equation. This is a smooth scalar transport equation with coefficient one on $\partial_x U$ across $b$. Its distributional solutions have a trace on $x=b$: in flow coordinates multiplication by the smooth integrating factor makes the solution independent of $x$. The same representation allows evaluation of its tangential derivatives and, by the transport equation, of $\partial_x U$ in distributions along the arc. The $q$ component of divergence at $b$ then reduces to
$$
-Q'(b)\frac{w_q}{w_x}\,U|_{b}=0.
$$
All the remaining terms have a factor $Q$, $V$, $H$ or $\Gamma^q_{xx}(b,q)$. Thus there is an open two-sided patch on which $T$ vanishes. The dominant nonzero low coefficient ensures that such arcs exist for all phases.

On the open cap $Q<0$ the mother's shape is definite. A divergence-free tensor annihilating this definite form satisfies an elliptic first-order system. Indeed its covariant cofactor is $g$-Codazzi and trace-free for the definite form after choosing its positive sign. The complex coordinate argument of R1693 gives elliptic regularity and unique continuation. The vanishing open patch therefore fills the open cap, including a regular pole chart.

On $0<x<b$ the pair $(w_x,w_q)$ never vanishes simultaneously if the higher coefficient is sufficiently small. Divide these two components by the nonzero low coefficients of $\sin(2q+\psi_2)$ and $\cos(2q+\psi_2)$, respectively. Their two errors are bounded by a constant times $|e_m|$ uniformly on this entire interval: $h_m/h_2$ is bounded and $h_m'/h_2'$ is bounded, including at zero because all even solutions have $h_n'=-n^2 c x^3/3+O(x^5)$ and $h_2'=-2p x^3+O(x^5)$. These bounds hold for the already fixed $m$. Thus throughout the open band the distribution has the form
$$
T=t A,\qquad A=\begin{pmatrix} w_x&-Qw_q\\-Qw_q&Qw_x\end{pmatrix}. \tag{3}
$$
This is a smooth nonzero generator of the algebraic kernel. The two divergence equations transport $t$ along the two columns of $A$, with smooth zeroth-order terms.

In a thin open strip just inside $b$ the singular loci of $A$ consist of disjoint simple angular roots of $w_x\pm\sqrt Q\,w_q$. To see this, $w_x(b,q)$ is a small $C^1$ perturbation of a nonconstant second-mode sinusoid with four simple roots; $w_q$ is bounded away from zero at all four. For $x<b$ close to $b$, both branches inherit these roots and cannot share one. At a root on the branch with signed $k=\pm\sqrt Q$, the derivative of $w_x+k w_q$ in the direction $\partial_x+k\partial_q$ contains $k'w_q$ plus bounded terms. The first term dominates because $Q'(b)\ne0$. The image of $A$ at that root is spanned by $(1,k)$. Thus a nonvanishing column of $A$ crosses each singular curve transversely.

Take the above connected thin strip intersecting the vanishing patch. On an invertible part of $A$ the distributional column transport continues zero throughout the connected part, since the two columns span the tangent space. At a point of a singular curve the nonvanishing transverse column transports zero across it. More explicitly, a flow box through a crossing connects the adjacent two open sides; the distributional homogeneous transport solution in the box is the pullback from a transversal times a smooth nonzero factor. No distribution supported on the crossing can remain. Each latitude in this strip has finitely many crossings, and moving round it through the open sectors and flow boxes gives a full circle with an open zero neighborhood.

Finally weight the two column transport equations by $w_x,-Qw_q$. The resulting vector field has $x$ component $w_x^2+Q^2w_q^2>0$. On every compact interior strip divide by this component and continue the zero data on the full circle by the smooth flow in $x$. This reaches every $0<x<b$. Apply the same argument on the reflected hemisphere. A residual distribution is now supported on the equator or on the two outer parabolic circles. In local coordinates around a circle such a distribution has finite normal order and is a sum of tangential distributions times derivatives of the normal delta. If its maximum order is $d$, the order $d+1$ parts of the two divergence equations give $U_d=V_d=0$. The relation $H=QU$ gives $H_d=0$ as well. Descending the order eliminates every term. This proves (1) has only the zero distribution.

## One physical body and arbitrary mixed low angular orders

Fix a smooth rotational reference density on the material sphere. We may equivalently work with the contravariant test tensor *density* itself, so the integration-by-parts annihilator for a single embedding reads in the cylinder coordinates
$$
D_T F=\partial_x(U F_x+ V F_q)+\partial_q(V F_x+H F_q)=0. \tag{4}
$$
The angular cutoff is the projection under rotations of the material longitude. On the open cylinder each of $U,V,H$ then has only the angular orders $|k|\le N$, with arbitrary distributional dependence on $x$. The time-dependent intrinsic area of $F$ is not inserted into this angular cutoff.

For the high field set $h=h_m$, $a=r h$, $b_0=(u h-h'/m^2)/L$; here $b_0$ is a function, distinct from the outer turning latitude $b$. In the complex horizontal coordinate $F_1+i F_2$, the two nonzero high coefficients are constant multiples of $a(x)e^{i(m+1)q}$ and $a(x)e^{i(1-m)q}$. The other horizontal frequencies are $1,-1,3$. The high vertical coefficients are constant multiples of $b_0(x)e^{\pm i m q}$ and the remaining vertical frequencies are $0,2,-2$. A derivative does not widen any of these bands beyond the addition of $[-N,N]$ from $T$. The hypothesis $m>2N+2$ therefore separates each indicated high coefficient in its corresponding Cartesian equation. The higher physical coefficient is nonzero. For real $T$, taking a complex conjugate gives
$$
D_T(a e^{i(m+1)q})=D_T(a e^{i(m-1)q})
=D_T(b_0e^{imq})=0. \tag{5}
$$
For complex tests apply the same conclusion to each real component. This separation uses the actual physical coordinate functions.

Write $P_T=\partial_xU+\partial_qV$ and $S_T=\partial_xV+\partial_qH$. For a real $v(x)$, the real and imaginary parts of $e^{-inq}D_T(v e^{inq})=0$ give
$$
v''U+v'P_T-n^2vH=0,\qquad 2v'V+v S_T=0. \tag{6}
$$
Subtracting the two horizontal real equations yields $aH=0$. The imaginary equations for $a$ and $b_0$ give $2V(a'b_0-ab_0')=0$. Two useful identities on the real meridian are
$$
b_0'=\frac{u}{Lr}a',\qquad
a'b_0-ab_0'=-\frac{a'h'}{Lm^2},\qquad
a''b_0'-a'b_0''=\frac{Q}{Lr}(a')^2. \tag{7}
$$
They follow from the three meridian equations for $u,r,h$. There is an open interval near, but away from, the equator on which $a,h',a',Q$ are all nonzero. Indeed $h'= -m^2 c x^3/3+O(x^5)$, $u=-c x^3/3+O(x^5)$, and $a'=r(h'-u h)$. On this interval (6) and (7) give $H=V=0$, followed by $U=P_T=0$ using the two real equations and the last identity of (7).

On the entire connected open cylinder, multiplying the horizontal imaginary equation by $a$ now gives
$$
\partial_x(a^2 V)=-a^2\partial_q H=0 .
$$
Its distributional constant in $x$ vanishes on the interval already identified, so $a^2V=0$ globally. Every zero of $a$ on a finite meridian interval is simple, by uniqueness for the nonzero solution $h$ of the mode equation; $b_0=-h'/(Lm^2)\ne0$ there. The distribution $aH=0$ at such a latitude allows only a tangential distribution times the normal delta, while $a^2 V=0$ permits only the delta and its first normal derivative. The vertical imaginary equation gives $\partial_x(b_0^2 V)=-b_0^2\partial_q H$. Its two highest normal-derivative coefficients force first the delta derivative and then the delta of $V$ to vanish. Thus $V=0$ on the whole cylinder. This argument is local at a simple node and includes the possibility of no nodes in a chosen interval.

The horizontal real equation is now $\partial_x(a'U)=0$. The same open interval forces $a'U=0$ everywhere. The first identity of (7) gives $b_0'U=0$, so the vertical real equation gives $b_0H=0$. The nonvanishing of $b_0$ at every zero of $a$ proves $H=0$. Finally (4) for the *full* physical immersion reduces to $\partial_x(UF_x)=0$; its constant is zero from the same open interval. On the cylinder $F_x$ is a nonzero smooth vector, so $U=0$. At a possible remaining pole-supported distribution, (4) is equivalently the intrinsic divergence equation and contraction against the actual second form of $F$. The polar neighborhoods are strictly elliptic, hence such a distribution is smooth by the elliptic argument already given. It vanishes on the punctured neighborhood and consequently at the pole. This proves the complete bandlimited distributional injectivity.

## Finite nonlinear measurements and the remaining metric equation

The continuous dual of the smooth tensor space on a compact surface consists of tensor distributions. The closed angular projection is self-dual on tensor-density pairings under the circle action. Hahn--Banach applied to the injectivity statements above gives density for the relative strain on the sphere and for the single-body angular projection. Upon testing against any finite set of linearly independent continuous functionals the image is all of the finite-dimensional target. These optimal-rank assertions include the mixed low Fourier observations, their radial derivative observations, and tests depending on all the chosen latitudes at once. They do not assert that the complete Fréchet image is closed. For the single-body result one fixes the observations on the projected space and $N$, and then chooses the sufficiently high resonant $m$ as above.

The finite-dimensional nonlinear statement is also uniform in the original phase parameters for each such fixed choice. Select finitely many smooth spatial variations spanning the measured derivative at a phase. The rank persists in a neighborhood. A finite cover of the compact phase torus yields one finite combined list of variations, with measured derivative matrix $M_\phi$ of full row rank for every phase. Its right inverse $M_\phi^T(M_\phi M_\phi^T)^{-1}$ is smooth and bounded. Apply this inverse to choose smoothly varying variations with identity measured linear response. Since the ambient metric pullback is quadratic in the physical position differential, the exact finite response has the form
$$
y\longmapsto y+B_\phi(y,y)
$$
after subtracting the original measurement. The norm of the bilinear term is bounded for the fixed finite data. A uniform sufficiently small smooth target increment is attained exactly by contraction on twice the target ball, and the solutions depend smoothly on the phase and increment. The same construction applies to a finite relative test on the two independently perturbed realizations. At any fixed successful numerical implementation the Gram metric must still be evaluated on the actual perturbed positions in the same material coordinates.

The original macro motion has a fourth angular strain at intermediate frames, even when the high coefficient tends to zero. The sideband proof uses a genuinely nonzero high coefficient and gives no uniform lower singular-value bound as that coefficient tends to zero. No conclusion here carries an unbounded number of observations through the finite macroscopic fourth-mode error. A common metric of a continuous full stroke, a controlled infinite-dimensional inverse in its actual function spaces and the reach of the resulting changed shapes remain to be proved.
