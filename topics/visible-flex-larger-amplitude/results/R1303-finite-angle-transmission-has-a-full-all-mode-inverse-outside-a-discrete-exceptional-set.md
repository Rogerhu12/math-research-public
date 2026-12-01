# R1303. Finite-angle transmission has a full all-mode inverse outside a discrete exceptional set

2026-12-01 UTC. **Proved, with the scope stated below.** This note uses the complete physical donor and weighted endpoint spaces of R1021 and R1025. It does not truncate the angular frequencies, the physical tails, or their return equations.

Start with one actual small nonlinear solution of R1025. Keep its two genuine half-surfaces, its radial metric, its complete tails and its characteristic return charts fixed, but change the rigid registration angle between the two half-surfaces. In a fixed interval containing angles between $1/2$ and $3/4$ radians, the entire augmented transmission derivative is Fredholm of index zero. It is invertible except at finitely many angles on that closed interval. The inverse includes all angular modes, both infinite endpoint constructions, all original metric-design controls, all local return equations and their physical low-mode constraints.

This is an inverse at two genuine, but generally **unmatched**, half-surfaces. The finite-angle transmission residual has not been solved. In particular this note does not produce a macroscopically inclined static annulus, a completed same-metric movie, or a new diameter or reach certificate.

## 1. The fixed physical input and what varies

We use the actual finite interval $a<r<b$, the cut $c$, the two local height axes, the positive cut collar, the compact tests and the complete endpoint constructions of [R1025](R1025-two-height-axes-yield-a-nonlinear-static-annulus-with-a-genuinely-tilted-planar-disk.md). The spectral and physical construction is [R1021](R1021-a-finite-physical-annulus-with-two-oscillator-resonances-all-integer-high-modes-separated-and-an-independently-adjustable-tilt-of-the-disk.md). For unambiguous source identification, the complete originals used here are:

- R1021: 29,988 bytes, Git blob 67e399d64a36fc510da32eb0441ddb80e00d6405.
- R1025: 39,115 bytes, Git blob 05b9ee6e3b65c6f1bd3fa4c07a8de9fc36631ac6.

The amplitude called $q$ in R1025 is denoted by $\epsilon$ here. The angular material coordinate is $v\in\mathbb R/(2\pi\mathbb Z)$. This avoids using one letter for an amplitude and an angle.

The chosen global positive slope scaling in R1021 can be made smaller, before selecting the nonlinear solution, so that on a fixed closed cut collar $C$,
$$
                  0<p_*(r)<\frac1{10}.
\tag{1}
$$
The collar stays strictly positively curved. Its width need not have a lower bound independent of this fixed input. The two detuning supports, all negative-cell controls, all compact normalization tests and the two auxiliary-source supports are disjoint from a slightly smaller collar containing $c$. This is exactly the disjointness permitted in R1025.

Choose once a sufficiently small, nonzero $\epsilon_0$ on the actual R1025 branch. Write its complete recovered profile as $p_0$, and its two local heights as
$$
 Z_i=h_{p_0}+\epsilon_0 U_i,\qquad
 h_{p_0}(r)=\int_b^r p_0(w)\,dw,\qquad i=L,R.
\tag{2}
$$
Let its actual joining angle be $\theta_0=\epsilon_0 t_0$. It has the genuine full endpoint developments of R1025, including the floating left height constant, the tilted inner rigid disk, the fixed exterior plane, and all their jets. We choose $\epsilon_0$ small enough that $|\theta_0|<1/4$ and the quantitative cut condition below holds.

Freeze this entire input. For a real number $\theta$, replace only the registration parameter by
$$
                         t=\theta/\epsilon_0.
\tag{3}
$$
The two local heights, the profile $p_0$, the two local developments, the local characteristic charts, all tail data, and the normalizations remain fixed. Each half-surface is still an actual surface with the same intrinsic metric
$$
                         g_0=(1+p_0^2)\,dr^2+r^2\,dv^2.
\tag{4}
$$
Their proposed rigid registration generally does not join them.

The map being differentiated is the complete augmented map of R1025. Its unknowns still include the two original physical detunings and the original radial travel controls, as well as the two heights, the joining-angle increment, the auxiliary sources and the return-chart increments. Thus this is the inverse for the original **static metric-design problem**. It is not asserted to be an inverse for a shape-only problem with all metric-design increments prohibited. Equation (4) is fixed along the registration family (3); if a new nonlinear static zero is eventually found using the allowed controls, its recovered metric must be frozen once before any canonical time phase is applied.

## 2. The true transmission rows

On the fixed cut, retain the physical coframe of R1025:
$$
\begin{aligned}
 e&=(r^2-Z_v^2)^{1/2},&
 A&=-Z_vZ_r/e,\\
 B&=\big((1+p_0^2)e^2-r^2Z_r^2\big)^{1/2}/e,&
 \omega_v&=(e_r-A_v)/B .
\end{aligned}
\tag{5}
$$
The positive square roots are used. The left height is understood in these formulas. Let
$$
 D=\partial_v,\qquad P f=f-\langle f\rangle,\qquad
 J=D^{-1}P,
\tag{6}
$$
where $J$ is the periodic primitive of mean zero. Put
$$
 \alpha=v+J(\omega_v-1),\quad
 T=(-\sin\alpha,\cos\alpha),\quad
 N=(\cos\alpha,\sin\alpha),\quad
 X=J(eT),\quad V=AT+BN .
\tag{7}
$$
For the actual local solution, the developed circle is closed and has turn $2\pi$, so these are its centered horizontal position and its true horizontal radial velocity. The horizontal origin is centered at the one cut and then held fixed. No derivative of a moving circle center is included in $V$.

The normalized two transmission rows are
$$
 \begin{aligned}
 \mathcal J_D(\theta)&=
   \frac{Z_R-\cos\theta\,Z_L-\sin\theta\,X_x}{\epsilon_0},\\
 \mathcal J_N(\theta)&=
   \frac{Z_{R,r}-\cos\theta\,Z_{L,r}-\sin\theta\,V_x}{\epsilon_0}.
 \end{aligned}
\tag{8}
$$
They are the actual two rows, rather than prescribed abstract Cauchy data.

All local volume residuals and all local return residuals vanish along (3). The auxiliary sources are zero. Only the two rows (8) may be nonzero. The corrected volume derivative used in R1025 differs from the actual derivative by terms proportional to the local volume or local return residuals. Its two gate rows are already the full actual derivatives. Consequently on this registration family the corrected full derivative is the actual derivative of the complete augmented map. Alternatively, every argument below can be read directly for that corrected full derivative; no estimate uses a fictitious zero of (8).

## 3. The principal factor for an arbitrary physical cut trace

Write a height increment on the cut as
$$
                           z=\delta Z,\qquad w=\delta Z_r .
\tag{9}
$$
For this calculation $p_0$ is held fixed. The effects of the original radial controls are dealt with separately in Section 6.

The normal to the physical coframe
$$
                  F_v=(eT,Z_v),\qquad F_r=(AT+BN,Z_r)
\tag{10}
$$
has positive vertical component $n_z$. Its horizontal-to-vertical ratio is
$$
 k:=\frac{n_h}{n_z}
       =-\frac{Z_v}{e}\,T-\frac{r^2Z_r}{e^2B}\,N .
\tag{11}
$$
This follows by taking its scalar products with the two vectors in (10). On the actual cut it is the true unit normal ratio.

There are operators $K_D,K_N$, with fixed smooth coefficients from the cut, such that
$$
                 \delta X=kz+K_D(z,w),\qquad
                 \delta V=kw+K_N(z,w).
\tag{12}
$$
For every fixed Sobolev order $s$ their mapping properties are
$$
\begin{aligned}
 K_D:\ H^{s+3/2}\oplus H^{s+1/2}&\longrightarrow H^{s+5/2},\\
 K_N:\ H^{s+3/2}\oplus H^{s+1/2}&\longrightarrow H^{s+3/2}.
\end{aligned}
\tag{13}
$$
Finite-rank smooth terms from circle means are included. These are improvements by one derivative over the corresponding Dirichlet and Neumann target spaces.

Here is a direct calculation of these statements. The cancellation in the numerator of $\omega_v$ gives the exact identity
$$
                  e_r-A_v=\frac r e+\frac{r^2Z_rZ_{vv}}{e^3}.
\tag{14}
$$
In particular this numerator contains no $Z_{rv}$. If
$$
                       a_2=\frac{r^2Z_r}{e^3B},
$$
then the differential of $\omega_v$ has the form
$$
             \delta\omega_v=a_2D^2z+a_1Dz+a_0z+b_0w
\tag{15}
$$
with smooth coefficients; $a_0$ can be zero, but its value is immaterial. Applying $J$ shows that
$$
                  \delta\alpha=a_2Dz+R_0z+R_{-1}w .
\tag{16}
$$
The subscripts indicate angular order, and all operators in (16) are finite sums of multiplication by fixed smooth functions, $J$, and circle means. For example, $J(a_2D^2z)=a_2Dz-J((Da_2)Dz)$ up to a smooth finite-rank mean term. The usual integration by parts once more puts the remainder at order zero.

Now $\delta e=-(Z_v/e)Dz$ and
$$
       \delta(eT)=\delta e\,T-eN\,\delta\alpha .
$$
Its order-one coefficient multiplying $Dz$ is exactly (11). Applying $J$ proves the first line of (12): commuting the coefficient through one primitive leaves order minus one on $z$, and the $w$ term contains two primitives.

For the second line, use
$$
       \delta V=T(\delta A+B\,\delta\alpha)
                   +N(\delta B-A\,\delta\alpha).
\tag{17}
$$
The coefficients of $Dz$ cancel. In the $T$ component they are $-r^2Z_r/e^3+Ba_2=0$. In the $N$ component they are $-r^2Z_r^2Z_v/(Be^4)-Aa_2=0$. The coefficients of $w$ are the two components of (11). The remaining terms have order zero on $z$ and order minus one on $w$. This proves (12)-(13) without an angular truncation.

As a useful check, on the exact radial cut $Z=h_{p_0}$ one has $e=r$, $A=0$, $B=1$, $\alpha=v$, and $k=-p_0N$. The $x$ components reduce to the exact formulas
$$
\begin{aligned}
 \delta X_x={}&-p_0\cos v\,z
      +p_0\langle\cos v\,z\rangle
      -p_0J(\sin v\,z)-p_0rJ(\cos v\,Jw),\\
 \delta V_x={}&-p_0\cos v\,w-p_0\sin v\,Jw.
\end{aligned}
\tag{18}
$$
Thus the principal signs in (12) are determined by the actual horizontal development.

For a height increment $\delta U_L$, divide (12) by the common factor $\epsilon_0$ from $\delta Z_L=\epsilon_0\delta U_L$. The principal part of the two height gate rows is
$$
 \delta U_R-\kappa_\theta\delta U_L,\qquad
 \delta U_{R,r}-\kappa_\theta\delta U_{L,r},
\tag{19}
$$
where
$$
 \kappa_\theta=\cos\theta+\sin\theta\,k_x
       =\frac{n\cdot e_\theta}{n_z},\qquad
                    e_\theta=(\sin\theta,0,\cos\theta).
\tag{20}
$$
This is a genuine projection factor. It is not a small-angle expansion.

## 4. A fixed finite-angle interval

By (1) and the strong local convergence of the actual R1025 solution to its radial reference, $\epsilon_0$ can be chosen so that throughout the closed cut collar
$$
                         |k_x|\le\frac15,\qquad n_z>0.
\tag{21}
$$
All choices are then fixed. Since $\cos1>1/2$ and $|\sin\theta|\le1$, for $|\theta|\le1$,
$$
                         \kappa_\theta>\frac3{10}.
\tag{22}
$$
The same strict bound, with a smaller positive constant, holds on a real open neighborhood of $[-1,1]$. These elementary inequalities do not select a finite-angle nonlinear solution. They ensure that the complete comparison gate can be used at finite angles.

Only the cut collar needs to remain a graph in the rotated height direction. The far left piece keeps its own height axis. Its endpoint estimates are not rewritten as a global graph in the right-hand axis. This is why no $1/p_0$ divergence is introduced at a tilted flat endpoint.

## 5. The complete graph domain, including both tails

Let $\mathcal P_{\theta_0}$ be the complete, normalized augmented derivative at the actual small solution. Keep all domains and all normalization rows of R1025. In particular:

- both physical flat endpoint gradings and their entire sequences of cells are present;
- the left additive height constant is allowed and the right exterior height is fixed;
- both compact seeded-mode tests are imposed;
- both real detuning controls are present;
- every original radial travel control and its circle return equation is present;
- the return charts have the original reflection and mean normalizations;
- the two auxiliary sources and the actual joining-angle column are present.

The original main inversion, followed by the mean equation for the travel controls and the zero-mean inverse of the return charts, is bijective after these normalizations. This is the full block construction in R1025, not only its scalar mode equation. Fix one sufficiently high base angular order, for example $s_0\ge6$. Use the base weighted Hilbert target of that construction, with the two cut target spaces
$$
                          H^{s_0+3/2}\oplus H^{s_0+1/2}
\tag{23}
$$
and the entire original return target. Give chart increments the graph grading of their original difference operator, including its established angular loss. Denote this full target by $\mathcal Y$.

For precision one may define the full domain $\mathcal D$ as the graph completion of the smooth normalized tangent domain in the norm
$$
                        \|u\|_{\mathcal D}
                           =\|\mathcal P_{\theta_0}u\|_{\mathcal Y}.
\tag{24}
$$
The already proved unique full inverse identifies this completion with $\mathcal Y$. This definition does not assert an unweighted endpoint inverse. It keeps the actual endpoint and return conditions through the original closed graph.

On a cut collar define the local anisotropic norm
$
          \|w\|_{E^s(C_1)}
             =\sum_{j=0}^{s}\|D^j w\|_{H^2(C_1)}
$
for integer $s\ge0$. The local elliptic estimates and the trace lifting of R1025 give, on any smaller closed cut collar $C_1$,
$
 \|\delta U_L\|_{E^{s_0}(C_1)}
       +\|\delta U_R\|_{E^{s_0}(C_1)}
                         \le C\|u\|_{\mathcal D}.
\tag{25}
$
This is the actual angular-plus-two-spatial-derivatives estimate. It does not presume arbitrary high radial derivatives of a merely angularly graded source. The travel controls do not spoil (25): their volume column is smoothing in their stated weighted sequence space; the mean equation bounds that sequence by the full source; then the main cut estimate applies. The chart increments are recovered afterwards. The same facts hold at each higher fixed grading and coefficient weight, with the original fixed losses.

Consequently a first-order differential expression supported in a fixed compact subcollar is compact from $\mathcal D$ to the corresponding base volume target. The two remainders in (13) are compact to (23). These are ordinary compact Sobolev embeddings on a finite collar and a compact circle. No compact embedding is being asserted on an infinite tail.

## 6. All columns affected by the finite rotation

For the height columns, (12)-(20) give the full gate change. The joining-angle unknown in R1025 is $t$, so $\delta\theta=\epsilon_0\delta t$. Its columns in the normalized rows (8) are
$$
                 \sin\theta\,Z_L-\cos\theta\,X_x,\qquad
                 \sin\theta\,Z_{L,r}-\cos\theta\,V_x .
\tag{26}
$$
These form a finite-rank smooth column, analytic in $\theta$.

A pure radial-control increment has $\delta p=0$ on the fixed cut collar, because its support is disjoint. Its contribution to $h_{p_0}$ there is the constant
$$
                          H(\delta p)=\int_b^c\delta p(r)\,dr .
\tag{27}
$$
A constant height change does not alter $e,A,B,\alpha,X$ or $V$. Thus its extra finite-angle gate contribution is exactly
$$
                  \left(\frac{1-\cos\theta}{\epsilon_0}
                         H(\delta p),\ 0\right).
\tag{28}
$$
For the countable travel controls (27) is one bounded functional on the original weighted sequence space. The required convergence, including arbitrary fixed orders of its coefficients, is the same summable estimate for this functional proved in R1025. Accordingly (28) is rank one even though all travel controls are retained. Its factor $1/\epsilon_0$ is finite because $\epsilon_0$ was fixed once. It is not silently treated as a uniform bound as $\epsilon_0\downarrow0$.

The auxiliary-source columns and all other finite scalar rows contribute only finite-rank smooth changes at the gate. The volume equations, their local return corrections, and the return rows themselves are independent of the registration angle. Their domains do not change.

## 7. Compact reduction at finite angle

Set
$$
                         b_\theta(v)=
                              \kappa_\theta(v)/\kappa_{\theta_0}(v).
\tag{29}
$$
Extend this to a positive smooth function of $(r,v)$ on the left cut collar, equal to $b_\theta(v)$ near $c$ and equal to one outside a slightly larger cut neighborhood. For example use $1+\chi(r)(b_\theta(v)-1)$ with $0\le\chi\le1$. Its support is disjoint from the normalization tests, all negative cells and all radial-control supports.

Let $T_\theta$ multiply only the left height increment by this function. Leave every other unknown unchanged. It is an isomorphism of the full graph domain: it is the identity on all true ends and all return cells, and its commutator with the volume operator is supported in a strictly elliptic collar. The local estimates (25) give boundedness in both directions. Compact tests and endpoint constants are preserved. The original reflection makes $k_x$ even in $v$, so the multiplier also preserves the even height domain; it does not change any of the odd normalized return-chart domains.

Let $M_\theta$ multiply the left volume output by the same collar function and leave every other output unchanged. It is an isomorphism of $\mathcal Y$. Consider
$$
                 \mathcal A_\theta
                    =M_\theta\mathcal P_\theta T_\theta^{-1}.
\tag{30}
$$
Its principal two gate rows are exactly those of $\mathcal P_{\theta_0}$. The additional gate terms have the compact gains (13), together with (26) and (28).

On the cut collar, commuting the scalar multiplier through the fixed second-order volume operator creates only a first-order term and a zero-order term. Multiplying the volume output cancels its scalar principal factor. Outside that collar both sides of the comparison have exactly the same original operators. The same statement applies to the fixed canonical transformations used in R1025 because their changes of coordinate on this collar are fixed smooth transformations with smooth inverse.

It follows that
$$
                \mathcal A_\theta-\mathcal P_{\theta_0}:
                         \mathcal D\longrightarrow\mathcal Y
                         \quad\hbox{is compact}.
\tag{31}
$$
This uses (25) for the interior commutators and (13) for the traces. The countable control column in (28) is explicitly rank one. No remainder has been left on an uncontrolled turning interval or on a tail.

All coefficients in (30) are analytic functions of $\sin\theta$, $\cos\theta$ and positive denominators (20), (29). By (22) they extend holomorphically to a connected complex neighborhood of the real interval $[-1,1]$, perhaps narrowed around the interval. Hence
$$
 \mathcal A_\theta\mathcal P_{\theta_0}^{-1}
                        =I+\mathcal K_\theta
\tag{32}
$$
is an analytic family of identity plus compact operators on the one fixed space $\mathcal Y$, and $\mathcal K_{\theta_0}=0$.

## 8. The full inverse and its exact limitations

Equation (32) is Fredholm of index zero. Its noninvertible parameters form a discrete set in that complex neighborhood. Here is the finite-dimensional reduction behind this assertion. Near any parameter, a finite-rank correction makes the Fredholm operator invertible. Factoring out that invertible analytic operator reduces the remaining invertibility question to the determinant of a finite matrix. Such a determinant either vanishes identically on that neighborhood or has isolated zeros. Starting from $\theta_0$, where (32) is the identity, and continuing through overlapping neighborhoods rules out the identically-zero alternative. The inverse is meromorphic with finite-rank principal parts. This argument concerns the compact operator on the **entire** source space; the finite matrix is a Fredholm reduction, not a scientific angular cutoff.

Let $\Sigma$ denote the resulting real exceptional set. It is finite on $[-1,1]$. For every
$$
                         \theta\in[-1,1]\setminus\Sigma
\tag{33}
$$
the complete augmented derivative has a two-sided bounded inverse
$$
 \mathcal P_\theta^{-1}
       =T_\theta^{-1}\mathcal P_{\theta_0}^{-1}
                       (I+\mathcal K_\theta)^{-1}M_\theta .
\tag{34}
$$
In particular at least one angle in $[1/2,3/4]$ has this actual all-mode inverse. The assertion is not that either rational endpoint, or a preselected numerical angle, has been verified to avoid $\Sigma$.

On every compact subset of $[-1,1]\setminus\Sigma$, the base inverse norms are uniformly finite. No numerical bound for that norm or for the distance to $\Sigma$ is supplied here. The lower bound (22) controls the projection chart; by itself it is not a lower bound for the least singular value of (32).

Smooth sources give smooth solutions with the original endpoint gradings. To see this without changing the tail problem, first use (30)-(31) to recover angular regularity on the cut. The interior error has one differential order rather than two; by (25) it gains one angular order into the volume source. The two trace errors gain one order by (13). The reference inverse therefore bootstraps the cut by one angular order at a time. Once any prescribed finite cut order is known, apply the reference inverse once more to the original source plus the now regular compact cut errors. This last step recovers the desired tail coefficient weight with the original fixed weight loss. Thus weight loss is not accumulated once for each angular bootstrap. Radial regularity is obtained from the same local equations used in R1025.

The fixed-loss graded estimates also follow by its commutator and interpolation argument: the only added terms are compactly supported first-order operators, circle primitives, smooth multiplication and finite-rank columns. On compact subsets of good angles, their coefficients and the base inverse norm are uniformly bounded. The original graded inverse estimates persist with at most a fixed enlargement of the finite-cut loss. This assertion is about the fixed physical state and its finite registration parameter; it does not replace the original endpoint weights by unweighted smooth norms.

A sufficiently small neighborhood of any one good registered state also has the usual local corrected inverse. The nearby volume and return estimates are exactly those of R1025, and the new gate has the strict lower bound (22). In the fixed graph, smallness of the change times the finite base inverse (34) gives a Neumann inverse; the same graded commutator argument recovers its higher orders. The neighborhood size can depend on the actual norm of (34). This is a local inverse statement around that finite-angle, generally nonzero-residual state. It is not an assertion that its residual lies in the image neighborhood of a zero.

## 9. The nonzero forcing has not disappeared

The two original half-surfaces agree when registered by $\theta_0$. Subtracting their true matching equations from (8) gives the exact remaining rows
$$
\begin{aligned}
 \mathcal J_D(\theta)
  &=
  \frac{(\cos\theta_0-\cos\theta)Z_L
           +(\sin\theta_0-\sin\theta)X_x}{\epsilon_0},\\
 \mathcal J_N(\theta)
  &=
  \frac{(\cos\theta_0-\cos\theta)Z_{L,r}
           +(\sin\theta_0-\sin\theta)V_x}{\epsilon_0}.
\end{aligned}
\tag{35}
$$
At the original small state, $X_x$ is close to $c\cos v$ and $V_x$ is close to $\cos v$. Thus a fixed angle in $[1/2,3/4]$ presents a real, generally large normalized first-harmonic forcing in (35). The two local pieces have not been joined merely because their derivative is invertible.

In particular:

- An inverse of the augmented static problem still permits its original radial metric-design controls. It is not an inverse with all those controls suppressed.
- A solution of a linear correction equation for (35) need not stay in the original physical neighborhood or preserve a finite prescribed joining angle.
- Neither a compact Fredholm reduction nor a bounded inverse away from its poles provides a nonlinear a priori bound for the iterates.
- No continuation past an exceptional parameter is paid here.
- No claim of a whole embedded annulus, a signed normal tube for its union, or a macroscopic material quotient follows from the separate half-surfaces.
- If an actual large-angle static zero is obtained later, its full radial profile and all material charts must be frozen once. Only then is the canonical phase of R1025 a same-metric family.

The positive result is specific: finite registration angles do not force an all-frequency failure at the physical elliptic gate. After a concrete positive normal-projection condition, the entire existing endpoint and return problem survives as an analytic Fredholm family, with a genuine full inverse outside a discrete set. The outstanding problem is the actual finite-angle nonlinear joining with controlled geometry and a single finally frozen metric.
