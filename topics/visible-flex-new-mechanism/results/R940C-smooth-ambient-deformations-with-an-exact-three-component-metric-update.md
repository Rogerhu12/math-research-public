# R940C. Smooth ambient deformations with an exact three-component metric update

## A finite deformation of the whole closed body

Choose a centre $c\in\mathbb R^3$, a length $\ell>0$ and a vector $b\in\mathbb R^3$. For every $x=X-c$ set
$$
R=(\ell^2+|x|^2)^{1/2},\quad a=(1+|b|^2)^{1/2},\quad A=I+\frac{bb^T}{1+a},\quad
x'=Ax+bR,\qquad R'=aR+b\cdot x .
$$
Then $R'>0$, because $a>|b|$ and $R>|x|$. Also $A^2=I+bb^T$ and $Ab=ab$. Substitution gives $R'^2-|x'|^2=\ell^2$, and applying the same formulas with $-b$ to $(R',x')$ returns $(R,x)$. In particular $T(X)=c+x'$ is an everywhere smooth diffeomorphism, even when a material point crosses $c$. Its restriction preserves embeddedness of each actual initial image. Each of its two-jet formulas uses derivatives of the same position. With $u=x/R$ and $M=A+bu^T$ one has
$$
Z_i=MX_i,\qquad Z_{ij}=MX_{ij}+\frac{b}{R}\left[X_i\cdot X_j-(u\cdot X_i)(u\cdot X_j)\right].
$$
Thus $T\circ X$ is $C^2$ on a closed $C^2$ surface, including regular charts at polar coordinates. Smooth dependence on the time parameters preserves this continuity in the $C^2$ norm. Composition with the inverse preserves spatial rank and orientation because $\det M=a+b\cdot u>0$.

## The exact metric update and its material dependence

The space-time linear map $(R,x)\mapsto(R',x')$ preserves the Lorentz bilinear form. Applied to every pair of material tangents, this gives
$$
h_{T\circ X}-h_X=dR'\otimes dR'-dR\otimes dR,\qquad
dR'=a\,dR+b\cdot dX .
$$
In particular the mixed metric entry is just as determined as the two diagonal entries. A finite composition has the sum of these two-square updates evaluated at each successive intermediate position and its true tangents. Different centres or lengths change the scalar fields. For a fixed centre and a fixed length all compositions act through the same four-dimensional Lorentz group. A composition with different centres or lengths need not do so.

For a first variation at $b=0$ in direction $v$, $\delta X=Rv$, $\delta X_i=(u\cdot X_i)v$ and
$$
\delta X_{ij}=\left[u\cdot X_{ij}+
\frac{X_i\cdot X_j-(u\cdot X_i)(u\cdot X_j)}{R}\right]v .
$$
If $v=v(t)$ is an arbitrary smooth time control, these formulas hold at every material time. A control with $v(0)=0$ preserves a prescribed initial configuration. A control which changes the initial configuration must differentiate the two registered positions and the initial diameter on the appropriate branches. For fixed active weights, rotation $Q$ and translation, differentiate the true difference $Z_t-QZ_0$ using both endpoint fields. Pure global translations automatically drop out of the optimum. Both components of $O(3)$ enter the material comparison. Higher-order or finite controls use the actual composite $T$, and the whole labelled three-component metric is measured again against the original fixed target.

## A continuous sufficient reach estimate when an original reach is known

For a closed $C^2$ embedded surface of known reach at least $\tau>0$, every unit normal satisfies
$$
|n_p\cdot(q-p)|\le |q-p|^2/(2\tau).
$$
This is the two-sided normal-ball characterization used in the R937 whole-reach proof. Let $T$ be a global diffeomorphism with $\operatorname{Lip}T\le M_0$, $\operatorname{Lip}T^{-1}\le 1/m_0$ and $\operatorname{Lip}(DT)\le L_0$. At $T(p)$ choose a unit normal $N$. The covector $DT(p)^TN$ annihilates the old tangent plane and has norm at most $M_0$. Integrating the first-order remainder along the straight chord in ambient space gives
$$
|N\cdot(T(q)-T(p))|
 \le \tfrac12(M_0/\tau+L_0)|q-p|^2
 \le \frac{M_0/\tau+L_0}{2m_0^2}|T(q)-T(p)|^2 .
$$
Both normal balls are therefore empty up to radius $m_0^2/(M_0/\tau+L_0)$. This estimate applies to every closed image of a family when the original lower bound and the three constants are uniform. For the deformation above, one can use $M_0=a+|b|$, $m_0=1/(a+|b|)$ by the explicit inverse, and $L_0=|b|/\ell$ from the Hessian of $R$. The diameter occurring in the task is the new whole phase-zero diameter. The sufficient estimate requires a true original reach bound and a suitable bound on that new diameter. A finite sample or a failed original reach estimate supplies neither condition.

The spatial solves on the twenty-one-update C body can instead use the exact two-jet, signed curvature and two-sided ball formulas directly. A weighted finite material displacement lower bound remains valid as a length on its labels. A sampled initial diameter alone is insufficient to convert this into a certified lower bound on the required dimensionless amplitude.
