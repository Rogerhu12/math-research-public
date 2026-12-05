# R417. Open images for any finite list of nonconstant circular moments at the true parabolic root

Take the frozen negative body, its complete material mixed primitive $Q_*$, and the genuine positive disk of R407. Fix any finite list of distinct positive integers $j_1,\ldots,j_m$ and any punctured polar neighborhood $0<r<r_0$. There are $m$ smooth radial functions supported compactly in that neighborhood such that perturbing the **positive meridian metric** by their coefficients, with the entire mixed primitive unchanged, sends the true parabolic-root circular moments
$$
           \left(\langle C_p(0,\theta)\cos(2j_i\theta)\rangle\right)_{i=1}^m
                                                                    \tag{1}
$$
onto an open neighborhood of the original vector. The derivative on these $m$ functions is nonsingular. The disk, its classical root, and (1) are genuine. The radius depends on the actual base and the list. The assertion also applies at each base in the [certified positive meridian family](../notes/2026-12-05-a95a6ced-positive-moment-endpoint/proof.md) with that same $Q_*$.

We use the material angle and the inward-frame conventions of [R415](R415-true-rim-circular-moment-differentiability-under-interior-metric-control.md). Smooth test functions on the symmetry quadrant are extended by the two material reflections. Write $a=a(y)$ with inward arclength $y=0$ at the root, $S=II=(A,B,C)$, $K>0$ in the open disk, and $b=a_y/a$. The genuine pole is nonumbilic by [R410](R410-actual-nonumbilic-pole-and-fixed-complete-mixed-curvature-controls.md). The same proof applies at the other stated bases: the complete $Q_*$ and its strict ordering on the whole reflection wedge are unchanged, and their actual strictly positive disks have the regular spherical neighborhood used in R410's quadratic corner comparison. The true rim quarter variation is the same strictly admissible R394 value at all these bases since $a(0),a_y(0),B(0)=-B^{\rm out}(0)$ are fixed. We only use actual nonlinear metric variations in the radial class. More general *linear* interior metric tests will detect an annihilating stress.

## Linear response for arbitrary compact bulk sources

On any strict subdisk express the fixed-metric linearized Gauss–Codazzi equations as
$$
 C T_{11}-2B T_{12}+A T_{22}=f_0,\quad
 (a^2T_{12})_y-(aT_{11})_\theta=a^2 f_1,\quad
 (aT_{22})_y-(T_{12})_\theta-a_y T_{11}=a f_2.                 \tag{2}
$$
Here the source is smooth, reflection invariant in the tensor equations, and compactly supported in the positive interior. On annuli $f_1$ is odd, $f_0,f_2$ even. At the polar center we interpret (2) tensorially in the regular smooth chart.

First reduce the source to an annulus separated from the pole. On a fixed smaller regular polar disk solve the inhomogeneous smooth linear system with vanishing physical mixed variation at its outer circle. The bulk surjectivity on a strict disk follows from R399's elliptic, two-reflection, index-zero physical mixed problem and its trivial kernel, which use only strict positivity and the regular pole for the given tensor. Multiply the solution by a radial cutoff equal to one on a smaller neighborhood of the pole and vanishing inside the auxiliary disk's outer rim. Subtract its bulk image. This leaves a smooth source in a compact annulus and changes no outer boundary response. On each fixed compact set of sources this operation is bounded in each required finite smooth norm, with a finite increase in the input norm if needed.

For an annular source set $e=-\partial_\theta^{-1}(a^2f_1)$, using the periodic zero-mean angular primitive. It is well-defined by oddness and compactly supported in the same radial annulus. Equation (2)'s first Codazzi row is solved by
$$
 aT_{11}=v_y+e,\qquad a^2T_{12}=v_\theta .
$$
The Gauss row gives
$$
 aT_{22}=-F(v)+s,\qquad
 F(v)=(C/A)v_y-2(B/A)v_\theta/a,\qquad
 s=(af_0-Ce)/A .
$$
The second Codazzi row becomes the scalar equation
$$
       F(v)_y+v_{\theta\theta}/a^2+bv_y=s_y-be-af_2.            \tag{3}
$$
The right side is smooth and compactly supported away from both ends. The normalization for the complete homogeneous mixed boundary condition is zero primitive at the outer root.

For existence solve (2) on the true disk restricted to each $\epsilon>0$ below the support, prescribing zero mixed variation there. Its strict elliptic linear inverse just used exists, and gives a scalar $v_\epsilon$ normalized to zero on $y=\epsilon$. The closed primitive in the construction exists on the disk, including the pole where $d v=T(\nabla h,\cdot)$ with $h_y=a$ and $e=0$. There is a bound for $\|v_\epsilon\|_\infty$ independent of small $\epsilon$ and linear in a fixed smooth norm of the compact source. Indeed if it failed take quotients of sup norm one and sources tending to zero in that norm. Outside a fixed compact annulus the quotients solve the homogeneous scalar equation, which has the ordinary maximum principle on the strict outer collar and across the regular pole by R399. Their absolute maxima are therefore attained on the fixed compact annulus. Interior elliptic estimates give a limit of sup norm one attaining this value at an interior point. R415 (3)–(5) apply verbatim with lower endpoint $\epsilon$, because $v_\epsilon=0$ there; the resulting trace norm is bounded by a constant times $\sqrt{y-\epsilon}$. The strong maximum principle and the resulting zero $L^2$ root trace exclude the limiting constant. This proves the bound. The same proof with bounded interior $C^k$ source norms gives the local derivative estimates needed below by ordinary interior regularity. In particular it proves continuity on each compact test-function space.

Take a limit on the positive interior, including in the regular polar chart. The result has finite R415 collar energy and zero $L^2$ trace. R415's homogeneous uniqueness identifies every subsequential limit. In the polar chart the reconstructed $T$ is regular: the scalar comparison equation has smooth uniformly positive principal part and locally Lipschitz drift there (its polar expression is $O(r)$ with bounded angular derivatives after division by $r$, by the smooth symmetric base). Bounded homogeneous solutions have bounded second derivatives on a smaller disk by local elliptic regularity. Their gradients vanish at the pole by half-turn symmetry. Hence $v_y/a,v_\theta/a^2$ and $T_{22}$ are bounded, using $a\asymp r$, $A$ bounded below. On the punctured disk the reconstructed tensor satisfies homogeneous linearized Gauss–Codazzi. The flux of its bounded entries over a circle is $O(r)$, so it satisfies that system distributionally through the center. Interior elliptic regularity of the reduced system gives a smooth tensor there. Add back the fixed inner particular solution. Uniqueness follows from R415 and (2), since an unforced solution in this class has a single primitive and its remaining circular row is determined by Gauss in the positive interior.

For every smooth even test $\phi$, define the output $\mathcal M_\phi$ of this linear problem by the weak root flux of $T_{22}$. In a collar free of sources it is given by R415 (13) with $w=v$ and $\delta C=T_{22}$. It is well-defined, continuous as a linear functional on each compact set of bulk sources, and agrees with the limit of the strict-crop fluxes. For the last assertion, integrate R415 (13) from $\epsilon$ where $v_\epsilon=0$, pass on an interior circle, and use the uniform sup bound for the integral. For a compactly supported radial metric profile, the genuine derivative of the nonlinear disk given by R415 solves these same inhomogeneous equations after differentiating Gauss–Codazzi in the varied orthonormal frame. Away from the metric support its primitive and normalization are precisely those just described. Interior uniqueness identifies $\mathcal M_\phi$ with the genuine derivative of (1).

## Interior metric tests and the true polar stress

Suppose a real linear combination $\phi$ of the listed cosines annihilates the actual derivatives for all smooth radial profiles of compact support in $0<r<r_0$. A reflection-invariant smooth metric perturbation $k$ supported in the positive interior determines a linear bulk source in (2) by differentiating the metric, the connection and the Gauss curvature in that frame. This is a finite-order linear differential expression in $k$, supported where $k$ is. Pair the solution of (2) with $\mathcal M_\phi$. The continuity just proved defines a tensor distribution $\sigma$ on the interior; average arbitrary tests under the reflections to extend the functional invariantly. It requires no nonlinear solvability for nonrotational metrics.

A compactly supported ambient displacement along the true cap gives a smooth solution of the linear equations with zero near-rim variation. Uniqueness implies that its metric variation pairs to zero with $\sigma$. Testing independent tangential and normal displacements gives $\operatorname{div}\sigma=0$ and $\sigma:S=0$. The interior argument in [R397](R397-polar-radial-control-of-every-finite-mixed-row-list.md) now applies on the entire positive interior, including the actual smooth pole. Specifically, $\operatorname{cof}\sigma$ is distributionally a fixed-metric homogeneous linearized Codazzi–Gauss field, hence smooth and subject to the R371 similarity principle. The radial variations give zero circular average of $\sigma(e_\theta,e_\theta)$ on each $0<r<r_0$. The first nonzero polar Taylor term at a nonumbilic pole would have the nonzero radial average computed in R397, and a nonzero field cannot vanish to infinite order there. It follows that $\sigma=0$. In particular $\mathcal M_\phi$ annihilates the responses to **all** reflection-invariant compact interior metric perturbations. The remainder identifies what this implies for the actual rim without prescribing its radial Taylor jets.

## Independent annular Dirichlet data and the single quarter angle

Choose a sufficiently short true collar $[0,Y]$. Give its ordinary inner edge $y=Y$ any smooth even, $\pi$-periodic function $g$. On each $\epsilon\le y\le Y$ solve the homogeneous scalar equation (3) with $v_\epsilon(\epsilon)=0,\ v_\epsilon(Y)=g$. Its strictly elliptic Dirichlet problem is uniquely solvable by the ordinary maximum principle and elliptic existence. The sup bound is $\|g\|_\infty$. The cutoff argument (3) of R415 gives a uniform energy near the root, and interior estimates up to the fixed Dirichlet edge give compactness elsewhere. On passing to the limit write the solution as $v_g$. It has zero root trace. It is unique: apply the collar energy uniqueness of R415 to a difference with both traces zero (equivalently use its two-sided collar maximum comparison with inner value zero). Define $M_\phi(g)$ to be its weak root flux by (13). Then
$$
 M_\phi(g)=\lim_{\epsilon\downarrow0}
             \langle T_{22,\epsilon}(\epsilon,\theta)\phi(\theta)\rangle,
                                                                    \tag{4}
$$
where $T_\epsilon$ is obtained from $v_\epsilon$ by the homogeneous equations (2). This follows directly from the integrated identity as for the full disk, without requiring a uniform sup bound for the flux.

For the annular homogeneous tensor, integrate the compatible linearized Gauss–Weingarten equations on the lifted quadrant, at fixed metric. Denote by $T_0,T_1$ the original material unit angular tangents on its two axes; they are orthogonal and constant in ambient space along the respective radial meridians. Indeed $\nabla_{e_y}e_\theta=0$ for the unit angular frame and $B=0$ on each axis by reflection. The varied tangents have zero radial derivative there to first order as well since $T_{12}=0$ on those axes. Consequently
$$
              H(g)=\delta(T_0\cdot T_1)
$$
is one scalar independent of the latitude and of the initial rigid-motion gauge. It can be evaluated on any fixed interior circle, so $H_\epsilon(g)\to H(g)$ for the proper strict annular solutions. If $H(g)=0$, the two infinitesimal affine mirror planes retain their common perpendicular angle. A single infinitesimal rotation fixes both normals, and a translation fixes their two normal offsets. Reflecting both the position and frame variations in those fixed planes gives a periodic infinitesimal immersion on the annulus. In detail, along each axis its material meridian lies in the corresponding affine plane (its derivative is perpendicular to the constant $T_i$), while the angular tangent is its normal. These identities hold to first order. The compatible quarter solutions therefore match their reflected first variations; two perpendicular affine reflections compose to a half-turn whose square is the identity. This gives the required full periodicity with no extra translation constraint.

Keep this displacement up to a fixed strictly positive latitude inside the collar, then multiply it by a smooth radial cutoff going to zero before $Y$ and extend it by zero over the inner disk. The induced metric variation vanishes on the whole outer collar where the displacement is infinitesimally isometric, and where the displacement is zero. It is a smooth compact interior metric variation; only its behavior on the ordinary cutoff annulus matters. The tensor variation on the root side is the original annular one. On the whole interior it solves (2) for that induced metric variation. Its unforced collar primitive is bounded, has finite energy and has zero root trace. In identifying this global solution with the compact-source response, one may add a constant to its primitive to fix that trace; the tensor entries are unchanged. R415 uniqueness and (2) therefore identify its output with $M_\phi(g)$. Since the stress vanishes, $M_\phi(g)=0$ on $\ker H$. Hence for a fixed real scalar $\lambda$ we have $M_\phi=\lambda H$ on the space of all such $g$ (including the case $H=0$, when take $\lambda=0$).

On each strict annulus $v_\epsilon=0$ at the outer cut, so $T_{12,\epsilon}=0$ on that circle. Differentiate its angular frame ODE there. A circular increment $t(\theta)=T_{22,\epsilon}(\epsilon,\theta)$ rotates the frame about the inward material unit vector $E_y(\theta)$ at rate $\pm a_\epsilon t$. Pinning the initial frame gives
$$
 H_\epsilon(g)=\int_0^{\pi/2}
      \big[\pm a_\epsilon (T_1\times T_0)\cdot E_y(\theta)\big]\,
                       T_{22,\epsilon}(\epsilon,\theta)\,d\theta .
                                                                    \tag{5}
$$
The sign depends only on the normal convention. Absorb the fixed quadrant-to-normalized-circle factor into a weight $W_\epsilon$, so (5) is $\langle W_\epsilon T_{22,\epsilon}\rangle$. Extend the weight by the two reflections. These extensions have uniformly bounded Lipschitz norms: along the quarter $(E_y)_\theta=a_y e_\theta+a B N$, and the original material frame converges at the root. Their uniform limit $W_0$ has one strict sign on the whole quadrant by the actual R394 quarter bound and the [R389 quarter comparison](R389-physical-mixed-row-comparison-and-quarter-period-on-a-positive-overlap.md). Combining (4) and (5),
$$
 \lim_{\epsilon\downarrow0}
 \langle [\phi-\lambda W_\epsilon] T_{22,\epsilon}(\epsilon)\rangle=0
                   \qquad\hbox{for every smooth symmetric }g.     \tag{6}
$$
The product in (6) is evaluated on each strict annulus. We have not multiplied a general limiting flux distribution by a Lipschitz weight.

## The adjoint transports a nonzero boundary test into the positive interior

Here all annuli are restrictions of the *same true base disk*. Use its fixed-period mass coordinate $\beta$, its Jacobian $J$, and the functions
$$
 h=J/(aA),\qquad k=K/(aAJ),\qquad r_c=B/(aA)
$$
of R415 on $0<y<Y$. The angular Jacobian $\theta_\beta=J/(aC)$ is uniformly bounded above and below. The symmetric quadratic energy is $E(z)=\int(h z_y^2+k z_\beta^2)\,dy\,d\beta$. We have $h\ge c>0,\ k\le C_1$, and
$$
                 |r_c|/\sqrt h\le C_2,\qquad
                    \partial_y\beta|_\theta=B/J.
                                                                    \tag{7}
$$
Indeed $B^2\le AC$ and $C,J,a$ have the stated bounds. For functions expressed in the mass coordinate the primal bilinear form is
$$
 \mathcal B(z,s)=\int [h z_y s_y-r_c z_\beta s_y+
                    r_c z_y s_\beta+k z_\beta s_\beta]\,dy\,d\beta
                    -\int b\,(\partial_y z|_\theta)\,s\,dy\,d\theta .
                                                                    \tag{8}
$$
Angular integrations may equivalently all use the same unnormalized material integrals. On the strict annulus, for a function $u$ vanishing on both edges, integrate the drift at fixed $\theta$ to get
$$
         \mathcal B(u,u)=E(u)+\tfrac12\int b' u^2\,dy\,d\theta
                          \ge(1-C_3Y^2)E(u).                     \tag{9}
$$
The vertical Poincaré inequality uses (7), $h\ge c$, and bounded $\theta_\beta$. Choose $Y$ such that the last coefficient is at least $1/2$; this choice is independent of $\epsilon$.

Solve the adjoint Dirichlet problem on the strict annulus, with outer value $\xi_\epsilon=\phi-\lambda W_\epsilon$ and inner value zero. In (8) this is $\mathcal B(u,s_\epsilon)=0$ for every zero-boundary test $u$. The restricted form is bounded on the ordinary $H^1_0$ for each $\epsilon>0$ and coercive by (9), giving existence and uniqueness for this Lipschitz Dirichlet datum. To pass to the root we need an energy bound uniform in $\epsilon$.

For small $\epsilon$ extend the outer data as
$$
 \ell_\epsilon(y,\beta)=\eta(y)\,
             \xi_\epsilon(\theta(\epsilon,\beta)),
$$
where $\eta=1$ on the first third of the collar and $\eta=0$ near $Y$. It has uniformly bounded size and first derivatives in $\beta$ and material coordinates by (7). Its mass radial derivative is supported on an ordinary strict band. Thus $E(\ell_\epsilon)$ is bounded uniformly. More importantly,
$$
                |\mathcal B(u,\ell_\epsilon)|\le C_4\sqrt{E(u)}
                                                                    \tag{10}
$$
for zero-boundary $u$. On the outer third $\ell_y|_\beta=0$, and the two remaining principal terms are bounded by (7), $k\le C_1$, and Cauchy–Schwarz. On the remaining compact strict band the ordinary coefficient bounds suffice; the same argument with $\ell_y=0$ applies up to the start of this band. For the last term in (8), integrate by parts at fixed $\theta$ to put $\partial_y$ on $b\ell_\epsilon$. Its material derivative is uniformly bounded by (7). Bound $\|u\|_2$ by the vertical Poincaré inequality. This establishes (10), without bounding the full skew matrix by the symmetric energy pointwise. Taking $u=s_\epsilon-\ell_\epsilon$ in the adjoint equation and using (9),(10) gives a uniform bound on $E(s_\epsilon)$.

On every strict inner band this estimate gives $H^1$ bounds, followed by elliptic interior estimates and estimates at the ordinary homogeneous Dirichlet edge $Y$. A subsequence converges smoothly there in material coordinates. Its limit $s$ has a genuine $L^2$ trace at zero equal to $\phi-\lambda W_0$: integrate the mass radial derivative from $\epsilon$ to $y$ using $h\ge c$ to pay $C_5\sqrt{y-\epsilon}$ in $L^2(d\beta)$. The boundary values $\xi_\epsilon(\theta(\epsilon,\beta))$ converge uniformly to $(\phi-\lambda W_0)(\theta(0,\beta))$.

Apply Green's identity to $v_\epsilon,s_\epsilon$ in the *strict* annulus. In material coordinates write the principal matrix of (8) as
$$
  M=\begin{pmatrix} C/A&-2B/(aA)\\0&a^{-2}\end{pmatrix},
$$
with the flux $M\nabla v$ paired against the test gradient. The adjoint normal flux is $n\cdot M^T\nabla s-b n_y s$. On the inner edge $s=0$, so the last term drops; on the outer edge $v=0$, and the primal flux there is $-F(v)=a_\epsilon T_{22,\epsilon}$. Consequently the pairing of $g$ with the inner adjoint conormal of $s_\epsilon$ equals the outer pairing in (6) times $a_\epsilon$ with the common angular normalization. This follows for Lipschitz outer data by weak approximation on the strict annulus. The limit of that pairing is zero for every smooth symmetric $g$. Since the adjoint coefficients preserve the two material reflections and the data do too, its inner conormal is symmetric. It therefore vanishes identically, and the ordinary Dirichlet value already vanishes there. Smooth strict elliptic unique continuation gives $s=0$ throughout $0<y<Y$: extend it by zero across an inner latitude using the zero value and conormal, then use the ordinary elliptic unique continuation theorem on overlapping strictly positive bands. All coefficients on these bands are smooth in material coordinates, and the principal part is uniformly elliptic on any compact subband; these satisfy the hypotheses of N. Aronszajn, [*A unique continuation theorem for solutions of elliptic partial differential equations or inequalities of second order*, pp. 235–237](https://sites.math.washington.edu/~blwilson/Nodal/Aronszajn.pdf). This argument neither uses continuation across $K=0$ nor requires a global boundary inverse.

The actual trace of $s$ forces $\phi=\lambda W_0$ on the entire quadrant. The finite linear combination of nonconstant even cosines has zero quadrant integral, whereas $W_0$ is strictly of one sign. Thus $\phi=0$. Linear independence of the cosine functions removes all the presumed coefficients. The radial derivative image in $\mathbb R^m$ has no nonzero annihilator and is the whole space. Select $m$ actual radial profiles whose images form a basis. [R415](R415-true-rim-circular-moment-differentiability-under-interior-metric-control.md) gives a $C^1$ map on their coefficients at this true root, and the ordinary finite-dimensional inverse function theorem proves (1). This supplies local finite freedom with the complete physical mixed row fixed. The range size, its dependence on the number of tests, and exact simultaneous agreement of the full circular row with the negative donor are separate from this finite theorem.

## Descent of the complete circular discrepancy while preserving matched moments

The argument of (6)–(10) applies to any symmetric $C^2$ test $\phi$ annihilating all radial derivatives. The conclusion is $\phi=\lambda W_0$. In particular every nonzero such test of zero angular mean detects some actual compact polar radial direction.

Let $d_n=\langle (C-C_*)\cos(2n\theta)\rangle$, where $C_*$ is the circular target of the same frozen negative donor in the matching orientation. At a genuine cap in the neighborhood in question consider the **complete** error, with any finite list $J$ of already matched nonconstant rows omitted,
$$
               \mathcal E_J=\frac12\sum_{n\notin J,\ n\ge1}
                                      (1+n^2)^{-4}d_n^2.
$$
Assume $d_j=0$ for $j\in J$. On any fixed finite-dimensional profile family, (12)–(13) of R415 give the common moment increment bound $|\delta d_n|\le C(1+n^2)|p-p'|$. At the ordinary interior circle in (13) this uses the uniform local interior derivative estimate on the normalized primitive differences; the remaining integral only needs their uniform sup bound. All $|d_n|$ are uniformly bounded by the shape estimates. Series differentiation is therefore uniform on that family. The first variation of $\mathcal E_J$ is precisely the circular response paired with the fixed test at that base
$$
        \phi=\sum_{n\notin J,\ n\ge1}(1+n^2)^{-4}d_n\cos(2n\theta).
$$
This is a zero-mean $C^2$ function by absolute convergence after two derivatives. The same is true of $\phi$ minus any linear combination of the listed head cosines. If every radial direction in the kernel of the $J$ rows annihilated the variation of $\mathcal E_J$, finite-dimensional linear algebra would make its variation a linear combination of their variations. The annihilator characterization would identify the corresponding difference of tests with $\lambda W_0$. Its zero mean forces $\lambda=0$, and orthogonality of the disjoint Fourier supports gives $\phi=0$, hence $\mathcal E_J=0$.

Thus whenever $\mathcal E_J>0$ some compact polar radial variation, with all head derivatives zero, strictly decreases the *full* tail error after choice of sign. By (1), add finitely many radial directions giving an invertible head derivative. On their joint finite-dimensional family the implicit function theorem corrects the head rows exactly along this descent, without changing its first derivative. For empty $J$ there is no correction to make. If all nonconstant moments agree, continuity makes $C-C_*$ constant. Both true rim frames have the prescribed mixed data, the same material radius and slope in matching orientations, and the required quarter period. The strict one-sided R389 comparison under R394's variation bound excludes a nonzero constant. Consequently any interior local minimum in this radial class, on the indicated finite constraint surface, is an exact complete circular match. This descent statement gives neither a uniform step size nor compactness of a minimizing sequence across changing metrics.
