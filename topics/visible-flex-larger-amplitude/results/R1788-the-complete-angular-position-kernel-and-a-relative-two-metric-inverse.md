# All zero-angular-strain position fields and a relative inverse for two physical metric entries

**Status: proved within the stated scope.** The angular metric constraint on any closed physical latitude has an explicit complete infinitesimal parametrization with a denominator bounded below independently of its inflection points. On a smooth compact annulus whose projected latitudes strictly turn and surround the axis, and whose angular normal curvature is nonzero, there is also a nonlinear local relative right inverse for the pointwise pair $(g_{qq},g_{xq})$. The entire inner boundary jet is kept and the outer jet changes by a single axial rigid rotation. These hypotheses hold on fixed narrow subannuli of the four original R1776 moving waist germs. Applying the result to an arbitrary finite residual on the two large free annuli, and imposing $g_{xx}$ there, require further work.

## The whole infinitesimal angular constraint

Put $Q=F_q=vT$ with $v>0$ on a regular closed latitude, and choose an orthonormal frame $N_1,N_2$ in $T^\perp$. On each of our cylinders one may project the vertical unit vector into $T^\perp$, normalize, and cross with $T$ because the horizontal velocity is nonzero. Let $k_i=T_q\cdot N_i$. Every position variation has the form $V=uT+aN_1+bN_2$ and
$$
 \frac{\delta g_{qq}}{2v}=u_q-k_1a-k_2b.
$$
Thus one may start with arbitrary periodic $\tilde a,\tilde b$, subtract
$$
 (k_1,k_2)\,
 \frac{\langle k_1\tilde a+k_2\tilde b\rangle}
      {\langle k_1^2+k_2^2\rangle}
$$
to obtain $(a,b)$, and set $u=u_0+\mathcal I_q(k_1a+k_2b)$, where $u_0$ is arbitrary and the primitive has zero angular mean. Every resulting field has zero angular strain. Conversely the expression for any such field already satisfies the single mean constraint, so the formula represents it. Fenchel's total-curvature bound on the closed regular space curve gives $\int_0^{2\pi}|T_q|\,dq\ge2\pi$. Cauchy–Schwarz therefore gives $\langle k_1^2+k_2^2\rangle=\langle |T_q|^2\rangle\ge1$. A vanishing angular curvature at an individual material point creates no singular division. The remaining first variations are the actual world derivatives $2F_x\cdot V_x$ and $F_x\cdot V_q+F_q\cdot V_x$.

## A relative finite two-component submersion

Fix a compact smooth material annulus $[l,r]\times\mathbb S^1$. For an immersed $F$ put $P=F_x$, $Q=F_q$, $T=Q/|Q|$, $K_c=Q_q-(Q_q\cdot T)T$, $N_c=K_c/|K_c|$, $\mathcal B=T\times N_c$. Assume
$$
 |Q|>0,\quad |K_c|>0,\quad A=P\cdot\mathcal B\ne0,\quad m=(e_z\times F)\cdot Q>0 .
$$
The last inequality holds for a positively oriented strict convex horizontal projection enclosing the origin. The third is equivalent to nonzero angular normal curvature. These conditions have strict margins on a compact annulus and define an open set in the smooth mapping space.

Consider $\mathcal M(F)=(|Q|^2/2,P\cdot Q)$. For a desired derivative $(\zeta,\xi)$ first take $V_0=-\zeta N_c/|K_c|$. Since $Q\cdot V_0=0$ its first row is $-Q_q\cdot V_0=\zeta$. With $D_f V=P\cdot V_q+Q\cdot V_x$, the second row of every field perpendicular to $Q$ can also be written $\partial_q(P\cdot V)-2P_q\cdot V$. The scalar $b=\xi-D_f V_0$ consequently needs no $x$-derivative of $\zeta$.

Next use $V_1=\varphi\mathcal B+\theta(x)e_z\times F$. Both terms preserve the angular metric to first order. Direct differentiation gives
$$
 D_f V_1=A\,\partial_q\varphi+D\varphi+\theta'(x)m,\qquad
 D=2P\cdot\mathcal B_q-A_q .
$$
For each $x$ take $I(q)=\exp(\int_0^q D/A)$ and
$$
 w(x)=\frac{\int_0^{2\pi} I b/A\,dq}
              {\int_0^{2\pi} I m/A\,dq},\qquad
 \varphi(q)=I(q)^{-1}\int_0^q I(b-wm)/A\,dy,\qquad
 \theta(x)=\int_l^x w(z)\,dz .
$$
In the inner integral $I,b,m,A$ are evaluated at $y$. The denominator has strict sign because $I,m$ are positive and $A$ has constant nonzero sign. The two endpoint values of $\varphi$ are zero. Its derivative equation and periodic coefficients then identify all angular derivatives at the endpoints. This gives the periodic smooth solution and both requested linearized metric components.

To pass to a finite statement, fix such a smooth reference $F_*$. Let $X$ be the space of smooth fields on the compact annulus flat to all orders along both boundary circles. Choose a fixed smooth $\chi$ equal to zero near $l$ and one near $r$. In the domain $X^3\times\mathbb R$ use actual surfaces
$$
 F=R_{\alpha\chi(x)}(F_*+Z)
$$
with $R$ an axial rotation. The output $\mathcal M(F)-\mathcal M(F_*)$ lies in $X^2$: every boundary jet is the reference jet up to a constant rigid motion. For sources in $X^2$, the fields $V_0,\varphi,w$ in the preceding inverse are flat on both boundary circles. $\theta$ is flat at $l$ and $\theta-\theta(r)$ is flat at $r$. Thus choose $\delta\alpha=\theta(r)$ and
$$
 \delta Z=R_{-\alpha\chi}\big(V_0+V_1-\chi\,\delta\alpha\, e_z\times F\big)\in X^3 .
$$
This is a right inverse in precisely the chosen relative spaces. The differential coefficients use at most three derivatives of $F$, with only smooth pointwise operations, differentiation, and integration over fixed finite intervals. Reciprocals and the exponential occur on open neighborhoods where the fixed sign bounds and fixed low-order norms are uniform. The usual product and composition estimates for smooth functions on a compact manifold then make the right inverse a smooth tame family, linear in the target sources. Restrictions to the flat subspaces preserve the same bounds. For example its $C^n$ size is bounded locally by a constant times the sources' $C^{n+1}$ size plus a fixed low norm of the sources times $1+\|F\|_{C^{n+3}}$, after fixing the low regularity neighborhood. Higher derivatives in the base variables use the same finite operations and tame multilinear estimates.

Hamilton's flat-boundary space is tame by II.1.3.8. His surjective Nash–Moser theorem III.1.1.3 now gives a local smooth tame right inverse for the nonlinear map into $X^2$. Hence every sufficiently small smooth pair of changes flat at the boundary is realized on this full annulus, with the inner jets fixed and outer jets rigidly rotated. Any adjacent smooth patches can be left unchanged at the inner end and rotated as a whole at the outer end. This relative finite conclusion is local in the target smooth topology.

The source is Richard S. Hamilton, *The inverse function theorem of Nash and Moser*, Bulletin of the American Mathematical Society 7 (1982), 65–222, II.1.3.8 and III.1.1.3. [Original article](https://doi.org/10.1090/S0273-0979-1982-15004-2).

## Application and current finite scale

On the real R1776 waist $\mathcal B$ is the true oriented curve binormal and $F_x=L\mathcal B$. Its convex projection surrounds the origin, its tangent turns uniformly and $|Q|$ is bounded below. A fixed narrower compact subannulus of the smooth spatial germ thus has the strict open hypotheses above. The complete positional parametrization in the first section also applies to the regular closed latitudes of the R1780 embedded path. Its second statement about a right inverse has the additional nonzero-$A$ condition.

The companion four computations use a finite angular and radial expansion of the complete positional tangent space on the previously fitted physical families. Their sampled tangent constraint, interpolation accuracy and full-world discrepancies are recorded separately. An angular finite-dimensional basis, and a local right inverse for two equations, give no inverse for all three Gram components.