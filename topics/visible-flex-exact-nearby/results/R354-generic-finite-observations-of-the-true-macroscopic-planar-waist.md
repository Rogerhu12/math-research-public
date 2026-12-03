# R354. Generic finite observations of the true macroscopic planar-waist Cauchy response

**Proved.** Near the actual macroscopic planar waist, arbitrarily small radial metric and analytic even shape preparations can make any preassigned finite independent set of nonmean moving-angle Cauchy observations a submersion of genuine nonlinear solutions. The whole Fourier series and the exact waist mean are retained. This is not a bounded right inverse for both traces, does not freeze the dynamical folded rotation, and does not put a specified external mismatch inside the local image.

## Inputs and scope

- [PC](R150-nonlinear-planar-waist-exact-rotation-complete-collar-and-physical-body-port.md) supplies the genuine macroscopic planar waist, its analytic even shape class, and its periodic spatial reconstruction.
- [R349](R349-actual-radial-metric-descent-at-every-nonplanar-periodic-waist.md), equation (4), supplies the exact material ratio equations. The angular-clock change and every rescaling used here are written explicitly below; no truncated system is used.
- [R353](R353-complete-outer-cap-chart-at-every-actual-strict-positive-cut.md) supplies a separate actual outer-cap Cauchy chart. The present theorem is confined to an arbitrarily short waist collar and does not identify the cokernel at a positive seam with a prescribed list of observations.

All endpoint observations in this theorem use the true moving angular coordinate of the solution. A conversion to fixed material Cauchy traces after the entire negative interval is an additional operation, not part of the finite observation statement proved here. A finite list is fixed before the generic preparation; the theorem does not assert surjectivity onto a possibly moving family of annihilators.


Normalize lengths by the waist radius, so $a(0)=1$, and use meridian arclength $s$. Fix the germ of any of the macroscopic genuine planar waists supplied by R150 PC, with $a'(0)=0$, $a''(0)>0$. On an arbitrarily short waist neighborhood one can make arbitrarily small smooth radial metric and analytic even waist-shape changes so the derivative of the endpoint nonmean physical moving-angle Cauchy pair onto any prescribed finite list of independent Sobolev-continuous linear observations is onto. The variations that give the onto differential are finitely many even nonmean initial shape directions and smooth radial metric directions compactly supported strictly inside the neighborhood. The odd waist trace remains exactly zero and the waist mean remains exactly $-1$. The even shape can be kept arbitrarily close in the weighted R150 analytic waist norm. The observed outputs include general all-frequency test functions; they need not be projections onto the first few modes.

The states in this assertion are true nonlinear planar-waist pieces and arbitrarily near the original waist germ, where the macroscopic noncircular profile was already present. The assertion is local to the waist collar. The generic preparation does not preserve the originally prescribed folded rotation, nor does it assert that the further propagation of these observations is the full cokernel at the strict positive gluing cut. Submersion only supplies a neighborhood of the attained values, with no prescribed numerical radius.

## A regular scaling at small meridional curvature

Write $A(x)$ for the original dimensionless radius profile near zero. Keep $A(0)=1$, $A'(0)=0$, and $A''>0$ on a short interval. Use the one-parameter family $a_e(s)=A(es)$ with $x=es$, $u=eW$, retaining the full original even variable $v$, $m=\Pi v$, and put
$$
 T=W^2-\frac{A''}A v^2,\qquad p=\frac{A'}A .
$$
In the moving angle of R150 the exact coefficients in meridian arclength are $\beta=a'/a$, $\gamma=1/a$, $K=-a''/a$. For example this follows from the physical R349.(4) by $q=v/a$, $U=u$, $\theta_\phi=v/m$, including the material clock. The rescaled exact equations are
$$
 \begin{split}
 W_x&=-e^2 p I(T)W_\phi-\frac{m A''}{A^2}v_\phi-p(1+e^2T)W,\\
 v_x&=-e^2 p I(T)v_\phi-\frac mA W_\phi+p(1-e^2T)v .
 \end{split}                                                              \tag{1}
$$
For direct verification in moving coordinates the unscaled ratio $j=v/m$ obeys $j_s= -u_\phi/a-\beta\partial_\phi(j I S)$. Indeed $\Pi v_s=\beta(1-\Pi S)m$ after one integration by parts. Thus the actual phase derivative is $\theta_s=-u/a-\beta j I S$, with zero ordinary angular constant by reflection. Substitution in the material derivatives gives the same system (1); the sign of the primitive here is negative.

Prescribe $W(0)=0$, $v(0)=v_0$ with its exact mean $m_0=-1$. For every fixed analytic $v_0$ there is an arbitrarily small $\ell>0$ on which (1) and its solutions are holomorphic in $e$ on $|e|<2$ with values on a common positive angular strip. This includes a neighborhood of any finite family of data parameters, and of finitely many radial replacements $A+\sum t_i\zeta_i$ with $\zeta_i\in C^\infty_c(0,\ell)$. For the uniform construction first use a common lower strip of $v_0$. In the spaces of absolutely summable Fourier coefficients with weight $\exp(\sigma |n|)$, multiplication, $\Pi$ and $I$ are bounded, while a derivative between strips costs at most $1/[e_{\rm nat}(\sigma-\sigma')]$. On a fixed ball every difference of RHSs therefore costs $C/(\sigma-\sigma')$ times the difference of the fields, uniformly for $|e|\le2$ and small radial parameter balls where $A$ stays separated from zero. The analytic-scale Cauchy–Kowalevski theorem, or its shrinking-strip Volterra proof, gives the claimed short solution and parameter holomorphy. Only $A,A',A''$ are used for this interval; after choosing $\ell$ the finite parameters in the $\zeta_i$ may be restricted so their combined $C^2$ change is as small as needed. Real positive $e$ yields true Gauss–Codazzi fields on $0\le s\le\ell/e$ with $v<0$. Flat frame reconstruction starts from the actual planar closed strictly convex waist with radius of curvature $-v_0$: since $v_0$ is even, quarter-periodic, strictly negative and has mean $-1$, its tangent-angle curve closes and has the prescribed full angular period. Thus the continued true fields carry actual periodic frames and positions by radial uniqueness. The physical metric and shape in the theorem are close to the original for $e$ arbitrarily close to one.

## The exact limiting response including its transverse determinant

At $e=0$, (1) gives $m=m_0A$. With $V=v/A$ and $Y=AW$ the whole system becomes
$$
  Y_x=-m_0 A A'' V_\phi,\qquad V_x=-m_0 Y_\phi/A^2 .
$$
For a single cosine mode $n=4,8,\ldots$ with unit initial coefficient, the corresponding $V,Y$ coefficients in the cosine/sine slots are
$$
 y_n,\quad z_n=-A^2 y_n'/(m_0 n),\qquad
 (A^2 y_n')'+\kappa A A'' y_n=0,\quad y_n(0)=1,\ y_n'(0)=0,
 \quad\kappa=m_0^2n^2 .
$$
The two-component fundamental matrices and their inverses in $(y_n,z_n)$ have norms bounded independently of $n$: the off-diagonal principal entries of their real mode equations have opposite signs and positive fixed ratio $A^3 A''$. The positive quadratic energy symmetrizing this pair has derivative bounded by its own value times a fixed coefficient, forward and backward on this one compact interval of strict $A''>0$. Hence the unit-data endpoint vector is bounded above and away from zero.

An independent even waist variation at mode $n$ gives exactly this endpoint vector. For a radial pulse $\zeta$ compactly supported strictly in $(0,\ell)$, the oriented determinant of this vector with the endpoint variation is
$$
 \frac{\widehat v_{0,n}}{m_0n}\int_0^\ell \zeta(x)E_n(x)\,dx,\qquad
 E_n=\kappa(Ay_n^2)''+\kappa A''y_n^2-2A(y_n')^2 .                     \tag{2}
$$
Here $\widehat v_{0,n}$ denotes the real cosine coefficient. Indeed vary $P=A^2,H=A A''$ in the second-order equation. Integration of the exact Wronskian derivative gives the determinant above from $\kappa\int\dot H y_n^2-\int\dot P(y_n')^2$, divided by $m_0n$. Since $\dot H=A\zeta''+A''\zeta$ and $\dot P=2A\zeta$, (2) follows by two integrations by parts. No endpoint terms survive, and the complete limiting waist-to-endpoint mean is $m_0A(\ell)$.

The even derivative $E_n^{(2j)}(0)$, $j\ge0$, is a polynomial in $\kappa$ of degree exactly $j+2$ and is divisible by $\kappa(\kappa-1)$. At $\kappa=0$, $y=1$ gives zero. At $\kappa=1$ the exact solution is $y=1/A$ for every such $A$; substitution in (2) gives zero identically. To check the degree, the mode ODE shows by induction that $y^{(r)}(0)$ has degree at most $\lfloor r/2\rfloor$, with leading coefficient $(-A''(0))^k$ at $r=2k$. This follows after solving for $y''$; derivatives landing on coefficients or on a first derivative miss the maximal degree in an even order. In $(y^2)^{(2j+2)}(0)$ the maximal degree comes exactly from pairs of even derivative orders, giving coefficient $2^{2j+1}(-A''(0))^{j+1}$. Thus this is the nonzero top coefficient in $E_n^{(2j)}(0)$ at degree $j+2$ after its extra factor $\kappa$. Terms with differentiated $A$, the second term in (2) or the squared slope have degree at most $j+1$. This calculation does not require an even radial metric or analyticity in the radial variable.

Suppose every $\widehat v_{0,n}\ne0$. The linearized limiting endpoints of all trigonometric even shape directions and all smooth compact radial pulses are dense in the nonmean Sobolev pair $H^s_{\rm ev,0}\oplus H^s_{\rm odd}$ for every fixed finite $s\ge0$. To prove this, take a continuous annihilator. At each mode its real covector is $\chi_n(-z_n(\ell),y_n(\ell))$ because of the independent even shape direction; $\chi_n$ grows at most polynomially by the two-sided unit energy bound. Thus (2) implies $\sum a_n E_n(x)=0$ on the entire open interval, $a_n=\chi_n\widehat v_{0,n}/(m_0n)$. These coefficients decrease exponentially. For any fixed finite derivative order, the mode ODE and the energy bound give uniform polynomial growth in $n$ for that derivative on the closed interval. Consequently the sum and every fixed derivative converge uniformly there, and its one-sided derivatives at zero vanish. The polynomial sequence just proved is triangular with nonzero diagonal after division by $\kappa(\kappa-1)$. It follows that
$$
 \sum_n a_n\kappa(\kappa-1)\kappa^j=0\qquad(j=0,1,\ldots).
$$
The analytic function $\sum_n a_n\kappa(\kappa-1)\cosh(nz)$ on a positive complex strip $|\Re z|<\rho$ has every Taylor coefficient at zero equal to zero. Restriction to the imaginary axis and Fourier uniqueness now give $a_n\kappa(\kappa-1)=0$ at every index. Here $n$ is a positive multiple of four, so $\kappa=n^2$ never equals zero or one. Since the seed coefficients are nonzero, the annihilator is zero. This is angular density of the pair in this regular scaling limit, not an assertion of a bounded inverse there.

## Finite physical observations at genuine positive curvature scale

For any fixed finite independent list of continuous real observations of the nonmean pair, first write each as the sum of its even and odd functionals and take bases of the two finite component spans separately. The resulting separate list is independent. Density supplies finitely many actual trigonometric shape and compact radial directions giving a nonsingular square response for that list at $e=0$ in $(V,Y)$. With these same finite directions, the response determinant is holomorphic in $e$ on the connected small-slab parameter domain of (1). It is nonzero at $e=0$; its real zeros are isolated. Thus there are $e>0$ arbitrarily close to $1$, with the full square nonsingular. The physical endpoint $(v,u)$ differs from $(V,Y)$ by the nonzero factors $A(\ell),e/A(\ell)$ on the individual components, unchanged for the compact radial pulses. Therefore these same physical controls reach all the original prescribed finite independent linear readouts differentially. The finite-dimensional inverse function theorem gives a neighborhood of their attained values on true nonlinear planar-waist pieces.

The small preparation of $v_0$ is always possible without changing its ordinary mean. Choose a fixed real analytic even zero-mean function with all cosine coefficients nonzero and finite $\sum_j |p_j|e^{2j}$, for instance coefficients $e^{-3j}$. Outside a countable set of scalars $t$, the new waist $v_0+t p$ has no vanishing positive cosine coefficient and may be arbitrarily close in that norm. Its sign and macroscopic first harmonic persist. Endpoint matching of the metric germ to the old profile another short distance away can be arranged when $e$ is close to one by changing $es$ back to $s$ using a fixed smooth cutoff; this changes the metric arbitrarily little in each fixed $C^k$ norm and introduces no change on the observation interval. Local reach and full folded rotation or a complete positive join are not forced by this metric continuation. The computation supplies actual finite-rank controllability for the stated observation problem; it does not yet exhibit the precise finite cokernel of a Sobolev left sewing graph, the reproduction of a particular finite discrepancy, or a complete glued macroscopic solution.
