# A support change on two inverse sheets of the same Gauss map

Let $X$ be a regular oriented surface, $N$ its unit normal, $S=-dN$ its shape operator and $g$ a fixed positive target on its material domain. On a regular inverse sheet of $N$ use an orthonormal frame of $T_nS^2$ at the prescribed normal $n$. Write $R=S^{-1}$ in that frame and let $B$ be the expression of $g$ in the Gauss coordinates. A single spherical function $h$ defines
$$
Y=X+h(N)N+\nabla_{S^2}h(N),\qquad C=\nabla_{S^2}^2h+hI.
$$
The derivative of the added vector with respect to the Gauss point is $C$. Thus the pullback of the Euclidean metric of $Y$ to the normal plane is $(R-C)^2$. The same $C$ acts on every inverse sheet above $n$.

Suppose two sheets at $n$ are required to induce $\lambda g$ with the same $\lambda>0$. Write $D=R_1-R_2$ and $\mathcal L_D(U)=DU+UD$. Subtraction gives
$$
\mathcal L_D(C)=R_1^2-R_2^2-\lambda(B_1-B_2).
$$
If the two eigenvalues of $D$ and their sum are nonzero, $\mathcal L_D$ is invertible on symmetric matrices. Therefore $C=C_0+\lambda C_1$, with $C_0=\mathcal L_D^{-1}(R_1^2-R_2^2)$ and $C_1=-\mathcal L_D^{-1}(B_1-B_2)$. Put $V=R_1-C_0$. Taking the trace of the first sheet equation leaves
$$
\|C_1\|_F^2\lambda^2-
[2\langle V,C_1\rangle_F+\operatorname{tr}B_1]\lambda+
\|V\|_F^2=0.
$$
There are at most two positive candidates. If $C_1=0$, the equation is linear with strictly negative slope. Each retained root must satisfy the full first sheet equation; then the difference identity supplies the second. Additional sheets impose their own equations. Across different normals the proposed tensors still have to be realized by one spherical function. For instance, on the whole round sphere this requires the Codazzi equations: the tangent-vector-valued one-form $C\,dn$ is then closed in $\mathbb R^3$ (symmetry cancels its normal term), has a global primitive $Z$, and $h=Z\cdot n$ gives $Z=hn+\nabla h$. Translations change $h$ by a first harmonic.

For a closed torus the signed area change under this spherical displacement is exactly $-\int h(N)\operatorname{tr}S\,dA$. The integrated quadratic term equals the degree of the Gauss map times $\int_{S^2}\det C\,d\sigma$, and that degree is zero. Consequently one can seek physical controls satisfying a single linear integral condition per time, fit the measured two-sheet differences on the actual torus, and then test both original metric equations and the full geometry. Signed area agrees with area when the material immersion retains its orientation relative to $N$. [Area-neutral torus supports](../scripts/r940_repair_period_shooting_by_exactly_area_neutral_gauss_supports_while_testing_every_signed_contact_and_the_fixed_full_tensor.py).

## A physical fit on the common-area quarter torus

The input is the attained 36-direction torus after its true positive area normalization. Keep its initial section fixed and use two independent targets: the existing held tensor, and the initial physical section's own induced tensor. At each training section Newton iteration in the material coordinates finds distinct inverse sheets of selected actual normals, checking both normal residual and separation. Solve the two-sheet difference equations together with measured metric and contact rows using one spherical function. Its basis consists of second through fourth powers of linear functions on the sphere, with one smooth mask vanishing to first order at the normals of both sets of terminal motion marks and of the terminal diameter witness. This makes the terminal displacement vanish at those points, so the previously directed endpoint estimates apply to this particular construction.

For the row $l_j=-\int h_j(N)\operatorname{tr}S\,dA$, apply the matrix $(|l|^2I-ll^T)/(|l|^2+10^{-6})$ to the coefficient vector separately at each time. This produces one continuous family with identically zero signed-area change; the finite computation uses two quadratures of this integral. The program checks orientation, both target errors, both signed ball tests, focal curvature and the intrinsic periods and area affinity on the physical candidates. A subsequent continuous geometric proof would still be required for a retained outcome. [Physical control and repricing](../scripts/r940_change_the_true_equal_area_quarter_torus_by_an_area_neutral_support_fitted_on_pairs_of_inverse_gauss_sheets.py) and [two-sheet solver](../scripts/r940_recover_shared_spherical_supports_from_distinct_real_material_sheets_of_the_same_torus_normal.py).

## Opposite displacements on material sheets

Let $\Gamma$ be a finite union of smooth material curves on a closed oriented torus. Assign a sign $\sigma$ to each component of its complement. Choose a spherical function $h$ whose support misses $N(\Gamma)$. The physical map
$$
Y(p)=X(p)+\sigma(p)\big[h(N(p))N(p)+\nabla h(N(p))\big]
$$
agrees with $X$ near every cut. On each component its new tangents are $dX+\sigma C\,dN$. Assume the surface has the spatial regularity needed for this map, for instance $X\in C^3$ and $h\in C^3$. The signed area expansion contains the quadratic term $\int_M K\det(\sigma C(N))\,dA$. Since $\det(-C)=\det C$ in two dimensions, this equals the degree of the Gauss map times $\int_{S^2}\det C\,d\omega$ and vanishes. The integrated linear term is $-\int_M\sigma h(N)\operatorname{tr}S\,dA$: the tangential divergence integrates to zero on the components because the field is zero near their boundary. Thus one scalar linear condition per time fixes the area exactly, provided the new surface remains oriented relative to $N$. Multiple independent functions with different sign assignments may be superposed when their spherical supports are disjoint. With a common cut and sign assignment, the functions may overlap.

For two inverse sheets the subtraction above uses $D=\sigma_1R_1-\sigma_2R_2$. Its right side stays $R_1^2-R_2^2-\lambda(B_1-B_2)$, since the quadratic contributions agree. Opposite signs therefore allow different true tangent changes at the same oriented normal. No regularity of the Gauss map away from those two evaluation points is required for the area identity.

One can impose the cut condition using just actual first and second world derivatives. On a parameter interval $I$ of a cut, with midpoint $u_I$, put
$$
e_I=N(u_I),\qquad R_I^2=\tfrac12|I|\int_I|\partial_uN|^2\,du.
$$
Cauchy–Schwarz gives $|N(u)-e_I|\le R_I$ throughout $I$. Multiply the spherical basis by smooth factors which are zero on $|n-e_I|\le R_I+\delta$ and one on $|n-e_I|\ge R_I+2\delta$, with fixed $\delta>0$. Their finite product vanishes on an open neighborhood of $N(\Gamma)$ and varies continuously with time. Any certified upper bounds for the defining one-dimensional integrals suffice. Finite quadrature of the radii gives a numerical evaluation until those bounds have been enclosed. The physical initial diameter, material witnesses, orientation and reach still refer to the actual chosen map.

## Complete movie measured after one common support update

On the returned equal-area quarter torus the solver found 200 regular pairs of inverse Gauss sheets over its time controls. The accepted nonzero field is trial 4 in the saved bank. On 840 times its two relative spectral deviations for the fixed initial induced metric move from $(.4666511813,.8888815051)$ to $(.4663685858,.8888038156)$. For the earlier frozen target its pair moves from $(.3176709781,.3170894640)$ to $(.3200295891,.3221386112)$. Thus the initial-metric objective attained a small decrease and the older fixed metric had no accepted field. At the same selected field the finite focal and two nearest-center ratios are $.9993000113,.9822894145,.9913420450$ as upper rounded display values. The sampled first marked harmonic range grows from $.10112588$ to $.10118109$. These are numerical prices. The scalar area projection uses the integrated spherical basis, and its finite quadrature and the normal windows have separate verification obligations. The exact endpoint constraints in the definition use the unchanged initial shape and the protected terminal directions.

The selected coefficients and spherical sheets are recoverable from run 48909364613, artifact 16589985878, ZIP SHA-256 `0f05173a7973e846ffc45cd507d80bad2acf9128f7b5bfb52c31da40996ba971`. The following material-cut fit starts from trial 4.

## A free support with physical area normalization

Let $A$ be the pre-update area at the chosen time and $A_*$ the required area. Write $\ell(h)=-\int\sigma h(N)\operatorname{tr}S\,dA$, $c=\ell(h)/A$, $s_0=\sqrt{A_*/A}$. On the branch $1+c>0$ and with preserved tangent orientation, the required new position is exactly $s_0(X+\sigma W_h)/\sqrt{1+c}$. This frees the linear area direction while maintaining the area. If $A_*$ is the pre-update area at each time, the original initial shape is preserved by taking $h_0=0$. To protect terminal witness positions as well, impose $\ell(h_1)=0$ and $W_{h_1}=0$ at their normals. The terminal surface may change away from them. In the area-constant original family this sets a single $A_*$ for the entire normalized family.

Use row tangents $T$ and let $U=d(\sigma W_h)$ in the same coordinates. For a fixed tensor $g$ and tolerance $\epsilon$, a sufficient pair of finite inequalities is
$$
s_0^2(T+U)(T+U)^T\preceq(1+\epsilon)(1+c)g,\qquad
s_0^2(TT^T+TU^T+UT^T)\succeq(1-\epsilon)(1+c)g.
$$
The upper bound is exact and the lower bound uses $UU^T\succeq0$. The former is convex, the latter affine in the coefficients at fixed $\epsilon$.

The same scalar controls both signs of the focal and chord conditions. For a material direction $v$ put $z=T_v$, $u=U_v$, $a=-z\cdot dN_v$, $b=-u\cdot dN_v$, $\gamma=r/s_0$. For a two-foot chord put $z=X(q)-X(p)$, $u=(\sigma W_h)(q)-(\sigma W_h)(p)$, $a=N(p)\cdot z$, $b=N(p)\cdot u$, $\gamma=2r/s_0$. In both cases the exact condition is $\gamma |a+b|\sqrt{1+c}\le|z+u|^2$. For any fixed $\eta>0$ it follows from the convex quadratic inequality
$$
\frac{\gamma}{2}\left(\frac{(a+b)^2}{\eta}+\eta(1+c)\right)\le |z|^2+2z\cdot u.
$$
Young's inequality bounds its left-hand target and $|u|^2\ge0$ bounds its right-hand target. At a foot with $a\ne0$ the choice $\eta=|a|$ makes both sides of this sufficient test agree in value and differential with the corresponding exact sides at zero coefficients. When $a=0$ and $z\ne0$, choose a positive $\eta$ within the strict origin slack. These implications apply in the whole spatial domain when quantified over it. The implemented finite exchange checks its selected material tests, then recomputes the complete tensors and contacts on independent time and material grids. It still needs a continuous certificate for the resulting field.

## Independent support tensors on the two material regions

Take two separate spherical fields $h,k$ vanishing near $N(\Gamma)$ and put $Y=X+W_h+\sigma W_k$. At a normal with both material signs present the two tangent-support tensors are $C_h+C_k$ and $C_h-C_k$. Their values at one regular normal can be prescribed independently by prescribing the two spherical Hessians there. This does not prescribe them independently over arbitrary open regions: each is still a spherical Hessian plus its scalar multiple of the identity.

In a fixed finite basis with coefficient vector $x$, write $u_i=\partial_i(Y-X)$, $D(x)=A_Y/A$, on the positive orientation branch. Then
$$
 D(x)=1+a^T x+x^T Bx,\qquad
 x^T Bx=A^{-1}\int N\cdot(u_1\times u_2)\,dq^1dq^2.
$$
The pure $h$ and pure $k$ diagonal blocks of $B$ vanish by the torus degree calculation above. Their mixed term is $A^{-1}\int \sigma K\,\operatorname{cof}(C_h):C_k\,dA$ and can be nonzero. In particular one can use both material fields without requiring their pure signed areas to cancel each other. Set $B=B_+-B_-$ by spectral decomposition into two positive semidefinite matrices. Then
$$
 D_-(x)=1+a^Tx-x^TB_-x\le D(x)\le 1+a^Tx+x^TB_+x=D_+(x).
$$
The two bounds are tight to first order at zero. For the normalized field $s_0Y/\sqrt{D(x)}$, use $D_-$ on the right of the upper Gram constraint, $D_+$ on the right of the lower affine Gram constraint, and $D_+$ in the Young bound for each focal or chord test. Require $D_->0$. For $0\le\epsilon<1$ these are finite convex sufficient constraints at fixed tolerance. The source also compares the single-field restriction, where the quadratic term vanishes identically, and recomputes each selected candidate's metrics, geometric tests and physical-area quadrature. At the endpoints the two-field freedom can be shut off continuously, leaving the terminal signed linear area kernel and its protected witnesses. These are construction variables on the actual torus.

For a direct check of the cross term, use the circular torus of major and minor radii $2.3,.7$, $\sigma=\operatorname{sign}(\cos v)$ and the two supports $h=x(1-n_z^2)^3$, $k=y(1-n_z^2)^3$. The scalar support vanishes to sixth order in transverse distance at the polar cuts. Its spherical-gradient field vanishes to fifth order there, so the signed example gives a $C^2$ material map. Writing $z=\sin v$, $p=(1-z^2)^3$, $L=p-zp'$, $M=L+(1-z^2)p''$, the signed area divided by $4\pi^2$ is the angular average of
$$
 [2.3+.7\cos v+(x+\sigma y)L\cos v][.7+(x+\sigma y)M].
$$
At $x=.007,\ y=-.024$ its 8192-node value was $1.60528924015$. The pure quadratic coefficient vanished at roundoff and the off-diagonal coefficient was $-.10854123325$. This tests the algebra. The Bour coefficients and geometric prices come from their own saved world.

## Rolling balls for differently supported sheets

Suppose the old compact oriented embedded surface has reach at least $R>0$. On each of finitely many protected material regions use a spherical support $f_p$ constant as a function choice on that region, with agreement in a neighborhood of the cuts. Its new contact point is $Y(p)=X(p)+f_p(N_p)N_p+\nabla f_p(N_p)$. Suppose $0<r\le R$ and all these functions satisfy $R I\pm(\operatorname{Hess}f_p+f_pI)\succeq rI$ on the sphere. For an ordered pair of old feet set
$$
 a=X(p)-RN_p,\qquad b=X(q)+RN_q,\qquad w=(b-a)/|b-a|.
$$
The old opposite open balls are disjoint, so $|b-a|\ge2R$. A sufficient condition for the new embedded surface to have reach at least $r$ is the following scalar test for every ordered pair:
$$
 |b-a|-2R\ \ge\ f_p(w)-f_q(w).
$$
In the two-region construction $f_p=h+\sigma_pk$, the common $h$ disappears. Same-region pairs already pass. If $\sigma_p\ne\sigma_q$, pairs with $|b-a|\ge 2R+2\|k\|_\infty$ also pass. The remaining condition is linear in $k$ and uses its value at a direction determined by the old world.

Indeed put the body with support $R+f_p(u)$ at $a$ and the body with support $R-f_q(-u)$ at $b$. The curvature-radius hypotheses express both as Minkowski sums with the closed radius-$r$ ball. The support in direction $w$ of the first and in direction $-w$ of the second sum to $2R+f_p(w)-f_q(w)$. The test therefore separates their interiors by a plane perpendicular to $w$. At each $Y(p)$ the first body and its outer counterpart have contact at $N_p$ and $-N_p$ respectively. Their two inscribed radius-$r$ balls centered at $Y(p)\mp rN_p$ have disjoint interiors for all ordered pairs. The same argument applies throughout the straight coefficient homotopy $\theta f$, $0\le\theta\le1$. The tangent update along this homotopy is nonsingular because $\|C_f\|\le R-r<R$ and $\|S\|\le1/R$. Each local sheet stays outside its two open tangent balls: at any other foot its two convex bodies touch, so that foot cannot belong to the interior of an opposite body. This bounds both local principal curvatures by $1/r$.

For completeness, two normal segments $Y(p)+sN_p=Y(q)+tN_q$ with $|s|,|t|<r$ would put an opposite pair of centers at distance less than $2r$ if $s\ne t$. At $s=t$ equality forces $N_p=N_q$ and $Y(p)=Y(q)$. Before a first loss of embeddedness the open normal tube is consequently injective. At a first collision of distinct material points the two open tube maps are local diffeomorphisms by the curvature bound. Their overlapping neighborhoods persist for nearby earlier times by local invertibility with a parameter, contradicting tube injectivity there. Compactness and local immersion exclude a first collision approaching the material diagonal. This proves embedding throughout and then the radius-$r$ reach bound. The usual tubular endpoint may be attained.

A subsequent positive global scaling multiplies the resulting reach by that same scale. The finite driver measures the mixed separating-plane gap on the actual old center pairs inside the required search band. A numerical old gap and a finite set of directions do not certify the old full reach or the uniform spherical curvature-radius bounds.

## A periodic world correction that also changes the Gauss map

There is a direct alternative on the actual torus selected by the common-support program. In unit marked material coordinates let $A_i=R\,\partial_iF_0$ for a periodic spatial rotation field $R$. The Gram matrix of the two rows is the same fixed initial $g_0$ at every point. Define the vector-valued curl $c=\partial_xA_2-\partial_yA_1$ and the two spatial means $m_i=\int_{\mathbb T^2}A_i$. Write $P_x$ for convolution in $x$ with the zero-mean function $1/2-\{x\}$, define $P_y$ analogously, and denote the $x$-average by $\langle\cdot\rangle_x$. The single-valued world position
$$
 Y=P_x A_1+P_y\langle A_2\rangle_x
$$
has
$$
 Y_x=A_1-m_1+P_y\langle c\rangle_x,\qquad
 Y_y=A_2-m_2-P_xc.
$$
Indeed differentiation of $P_x$ gives the identity minus the $x$-average, and $\langle c\rangle_x=-\partial_y\langle A_1\rangle_x$. The kernel has $L^1$ norm $1/4$. Thus each row differs from $A_i$ by at most $|m_i|+\|c\|_\infty/4$. If the whitened row-error matrix has uniform operator norm at most $\eta$, both relative Gram deviations are at most $2\eta+\eta^2$. For $F_0\in C^2$ and $R\in C^2$, $c=R_x\partial_yF_0-R_y\partial_xF_0$ is $C^1$, so the displayed first derivatives of $Y$ give a $C^2$ physical map. At the identity rotation one recovers $F_0$ up to translation. Small curl and periods alone do not give the required displacement or tube.

The finite implementation starts on the accepted common Gauss-support field, trial 4. For the true initial tensor $g_0=LL^T$ it takes the closest orthonormal rows to $L^{-1}dF_t$ at each station. Smooth incremental rotations of those two rows act simultaneously in physical three-space. Their linearized change is $\omega\times A_i$. The solver reduces the curl and harmonic part of the incompatible rows by periodic projection, then applies actual finite rotations and measures the residual again. Two genuine Cartesian displacements are formed from the corrected rows minus the actual parent derivative: the coordinate primitive above and the orthogonal Fourier gradient projection. Both use saved finite Fourier coefficients with exact dyadic amplitudes. The terminal cardinal correction preserves each marked position; an absolute sum of the Fourier coefficients bounds the loss in unmarked distance. Re-evaluation of this actual new family uses both complete fixed metrics and both signs of the contact tests. In the inherited second derivatives the old normal component is computed from the existing $dN$, and the tangential connection is compared at two difference spacings. These sampled diagnostics are distinct from the uniform primitive bound. [Periodic rotation and integration](../scripts/r940_close_the_rotated_true_initial_torus_coframe_by_two_periods_and_a_periodic_cartesian_primitive.py) and [physical driver on the accepted torus](../scripts/r940_rotate_the_genuine_initial_coframe_and_integrate_new_physical_worlds_on_the_returned_common_gauss_torus.py).

## Opposite signs on two material regions of the attained common-support torus

On the common-support candidate 4, the separated material regions were chosen using coordinate 0 and cut offset $5/12$. The nonzero signed-support field was priced at 846 times. On the historical tensor its lower price decreased from $.3200295891$ to $.3200092830$ and its upper price stayed at $.3221386112$. On the fixed initial tensor the two prices stayed at $.4663685859,.8888038157$. The sampled focal and two ordered contact charges were $.9993000113,.9823099395,.9911609891$. The terminal intrinsic-flat affinity difference decreased from $.0139647898$ to $.0139610571$. Neither complete peak decreased. Common-support candidate 4 remains the selected physical input for the area-normalized mixed support field. The returned signed-field coefficients and report are in run 48913307566, artifact 16592802981, ZIP SHA-256 `f2bcc9598cc8abe80215761592c0422bba83381591c7d4998eacbc8c99385959`.

The exact-area scale law was then included inside the finite support programs and the resulting candidates were audited against a single common-support parent. On 854 metric and geometric times, 6,484 material sites and 10,916 geometric sites, neither metric selected a new world. The retained candidate's four sides were $.320029590,.322138612,.466368586,.888803816$ and its three sampled geometric charges were $.999300012,.982289415,.991342045$. At 127 intrinsic audit times the retained scale stayed one and the terminal affinity gap was $.013962108$. The saved program data and coefficients are in run 48921589290, artifact 16595283814, SHA-256 `0ee7bcabc8a272926a0b5f9b21716f54af5f78013c1d3275d7235113aea0350c`. The area normalization does not supply the missing full tensor match.

## Releasing terminal point values after integrating the coframes

Run 48916374898 evaluated 842 times, 6,484 materials and 3,705 geometric sites on the common-support torus. The nonzero Cartesian primitive at gain 1/32 reduced the own-initial upper price from 0.8888038157 to 0.8876915843. Its historical tensor sides rose to 0.3783114714 and 0.3769455498. Its focal and larger signed-chord charges were 1.564839903 and 1.333843975, so it did not enter the feasible sequence. The zero-gain focal charge on this registered site set was 1.000972882. These finite geometric prices concern the support torus, whose full tube remains open. The four genuinely integrated Fourier field banks were saved in artifact 16596450728, ZIP SHA-256 `f79f719b0db37e26a717458a4dd61ea876cc13cd9bd18a7d45f1dc1c61002356`.

The compact cardinal corrections previously kept every terminal witness position fixed. Their second derivatives grow as the inverse square of the support width. A new family omits them, allowing terminal physical motion under the pre-existing lower bound. If $\Delta$ bounds the terminal Fourier displacement and the initial shape is fixed, the absolute weighted motion and the unmarked set distance each lose at most $\Delta$. In the inherited proof a signed ratio $s$ gives absolute motion at least $s\sigma_0 C$ with $D_0\le\sigma_0 C$. The initial normalization and the directed area bound yield $\sigma_0 C\ge s_{\rm ref} C_{\rm raw}/(1+L_0)$. Consequently $s-\Delta(1+L_0)/(s_{\rm ref}C_{\rm raw})$ is a valid new signed ratio. The new controls include the stored fields, filtered fields, and ordinary Fourier fields fitted on the true two-sign curvature, chords and both metric sides. Their initial coefficients vanish exactly. [Whole physical field with mobile terminal landmarks](../scripts/r940_release_the_terminal_fourier_landmarks_and_price_new_smooth_physical_metric_and_curvature_fields_on_the_support_torus.py).

### Releasing the terminal Fourier values on the actual support torus

The terminal material landmarks were allowed to move in the new Cartesian Fourier field; their certified endpoint budget priced that displacement. Of 43 proposals with valid signed endpoint bounds, six were independently repriced at 842 times, 6,484 registered metric sites and 3,705 geometric sites. Proposal 17 is the third fitted field divided by four. Against the same frozen metric its two relative errors changed from $0.32002959,0.32213862$ to $0.31626531,0.31988282$. Against the fixed actual initial metric they changed from $0.46636859,0.88880382$ to $0.46457642,0.88799508$. The initial surface is unchanged, $D_0<2.59444791335$, and the new signed material witnesses exceed $0.301883727246D_0$ and $0.569479678795D_0$. The unmarked lower bound exceeds $0.172396672128$.

The measured focal ratio with the working upper diameter decreased from $1.00097289$ to $1.00086476$. Its two signed chord ratios were $0.96938162$ and $0.99122238$. None of the six independently priced proposals passed that working focal check. These values identify where to correct the physical field. Establishing an intrinsic obstruction would additionally require a sufficient lower diameter and a directed physical two-jet at the offending material foot. The attained coefficients, endpoint bounds and separate physical prices are in run 48928164097, artifact 16601372233, SHA-256 `07e35738c15c1c3eb9903a4e357ccd14ef8b26f13b02ae76316988453fe00c9c`.

### The localized normal second jets on the actual seventeenth field

Thirty-two or fewer short-time normal quadratic patches were fitted on the returned terminally released world and independently priced at 838 times, 6,484 metric sites and 5,148 geometric sites including rings around the patches. On that common grid the parent has normalized focal ratio 1.00122763 and the two ordinary-normal ratios 0.96938161 and 0.99613976. The retained sixth patch combination gives 0.99658132, 0.96940514 and 0.99359412, respectively. Its rigorous initial diameter upper bound is 2.594510868932, the two signed endpoint witnesses exceed 0.30186419992 and 0.56945363502 times the initial diameter, and its unmarked endpoint separation exceeds 0.17236519433. The endpoint displacement allowance is below 0.00003147780 at the initial end and zero at the terminal end.

Against the held spatial tensor, the measured lower and upper errors were 0.31639028 and 0.31988281, unchanged to the printed precision. Against the actual initial tensor they were 0.46457641 and 0.88799508. This resolves the measured focal excess of the previous family. The geometric prices use the reconstructed registered six-jet on the finite bank. A continuous tube certificate for the new physical family is still required. Native 48939725793, artifact 16606683481, SHA-256 `fb8da8a2dbda1d8d1065a0aa5f8e23efa917624ff679d8bebeccc1961b89b3c8`.

## A separate closed quintic movie with an all-time tube

We sampled the actual registered surface of the preceding six-jet repair, solved the periodic cardinal interpolation equations on a 97 by 101 grid and rounded the Cartesian controls to multiples of $2^{-28}$. The 436 time nets use dyadic knot locations and a monotone smoothstep between consecutive nets. This defines an independent $C^4$ spatial movie whose endpoint measures and radius can be tested directly. Directed bounds for its initial diameter give $2.58637933847\le D_0\le2.58686377$. Its two certified signed terminal displacements exceed $.30895386124D_0$ and $.57651460555D_0$. The terminal diameter chord gives unmarked separation greater than .18598228816.

The full focal and nonlocal two-point tests closed on all 435 consecutive time intervals with zero remaining boxes in either test. Hence the reach is at least .258686377 throughout the entire movie. On the separate first- and second-jet audit the normalized focal maximum was .99315196 and the two finite normal-chord maxima were .97087666 and .98865163. The finite lower and upper deviations from the held spatial tensor were .31304441 and .35041165. Against its own true initial metric they were .47399149 and .88801246. The smooth predecessor and this cardinal reconstruction have different material maps into space and different initial diameters. A single common metric at refinement tolerance is still required for the reconstructed movie. [Exact integer nets and continuous verification](https://github.com/Rogerhu12/math-research-public/actions/runs/48951797259/artifacts/16608483279), SHA-256 `c75d3f28135f43fcd478dcdb51ff431db07835d9b5ceff8f788ccf3a0818ec13`.

## A fixed product metric covers the whole reconstructed torus with relative error one half

Let $G_0,G_{435}$ be the exact endpoint metrics of the 435-slab reconstructed physical torus. Fix $$g=\frac{1153413}{1048576}\frac{G_0+G_{435}}2.$$ This is one positive, time-independent tensor. The independent grid of 871 phases and 9,827 material sites gave a relative spectral interval [.59728130203,1.43878742939]. Two rational material points give directed Gaussian curvatures below $-8.26338$ and above $7.76909$, using the Gauss equation in the Euclidean product of the two endpoint immersions. The complete comparison then enclosed both quadratic-form inequalities on every periodic quintic cell and every smoothstep between successive exact control nets. The verifier used 76,230,429 visits and 38,208,286 positive leaves with zero residual boxes. Thus $$\tfrac12g\preceq G_t\preceq\tfrac32g$$ on the same physical surface with its previously proved whole tube and two motion bounds. [Directed whole-continuum tensor certificate](https://github.com/Rogerhu12/math-research-public/actions/runs/48956758989/artifacts/16609662783), SHA-256 `cc4b1e8a08d8cd862b2a0b841a022b9022faf0a9a109fb41e679ff5b09211753`.

At full amplitude the periodic physical stress field gave a distinct sampled peak .360063039 against precisely this $g$, with both directed signs passing. The first contact call received the two spectral-extremum slab addresses. That call did not evaluate all 435 slabs. The complete tensor certificate above is for the reconstructed parent. [Physical proposal prices and frozen reference](https://github.com/Rogerhu12/math-research-public/actions/runs/48956031723/artifacts/16608359433), SHA-256 `2ee72bb855324e511714bb9d9aa17bfcaf747291c870e10482cef14b6ba49d34`.

Independent source review checked the selection of the two original reference sections, the mixed entry in the polarized Gram difference, and both matrix windows under the same invertible material basis change. It also checked that the pinned cardinal power hull contains every true frame and affine blend, that the full material-time boxes cover all 435 slabs, and that every visit limit contributes a residual box. The review confirmed the scope of the certificate without repeating its leaf evaluations.

## Intrinsic curvature of the fixed comparison metric

For the same two fixed endpoint tensors and the same dyadic multiplier, the intrinsic curvature satisfies \(r^2|K|<0.999975965\) everywhere, where \(r\) is the certified rolling radius of this movie. The signed curvature integral over an explicit union of 4,221 cardinal cells is in \([17.91736205,17.96185636]\). Hence \(\int K_+\,dA>17.91736205>4\pi\). The cells were suggested by their midpoint signs. The directed integral uses all 490 oriented boundary edges and requires no sign assumption inside a selected cell. On the entire torus the six-dimensional Gauss formula enclosed the curvature on 11,850 leaves, with zero unresolved cells. These inequalities verify two necessary conditions for realizing this intrinsic metric as a closed thick surface in three-dimensional space. The common-metric estimate for the actual moving surface remains \(g/2\preceq G_t\preceq3g/2\).

The physical inputs and the two-endpoint metric are those of the preceding certificate. Native calculation 48957734627 used [the fixed-metric driver](../scripts/r940_check_the_signed_total_curvature_and_pointwise_gauss_curvature_cap_of_the_actual_quintic_product_reference.py) and the weighted six-dimensional interval kernel. The saved signed flux and cell totals are in artifact 16610590840, SHA-256 `e0c1ba5795f2fd2db31a9cd315fccb84a901ecc14fb372a4cf737134baa78024`.

Independent review of the Gaussian-curvature certificate checked the weighted Cauchy–Binet formula, the inverse effect of the constant multiplier on curvature and the sign of the global connection. On the test metric \(du^2+a(u)^2dv^2\) the same one-form gives \(-a'(u)dv\), hence \(K\,dA=-a''(u)du\wedge dv\). The review also checked forward and backward signs on all four cell edges, cancellation at the periodic seams, and the pure and mixed second differences of the cardinal controls. It covered the derivation and verifier source. The native run supplied the enclosure counts.

## An exact physical deformation that preserves the paired Gram sum up to one common factor

At material time nodes \(i\) and \(435-i\), stack the two actual three-dimensional positions as a vector in \(\mathbb R^6\). Choose integer triples \(a,b\) of Euclidean norm three and integers \(n,d\). Rotate the plane spanned by \((a/3,0)\) and \((0,b/3)\) through the angle \(2\arctan(d/n)\), keeping its orthogonal complement fixed. Its matrix has numerator \(L\) and denominator \(M=9(n^2+d^2)\). The identity \(L^TL=M^2I_6\) holds over the integers. Project \(L/2^{22}\) onto the two sets of three coordinates to get the two new physical states. The squared first fundamental forms satisfy exactly

\[
  G'_i+G'_{435-i}=(M/2^{22})^2(G_i+G_{435-i}).
\]

This yields a physical deformation with dyadic Cartesian control nets and a known endpoint sum. It preserves the original pair sum up to the stated factor separately at each knot. The fixed comparison tensor remains the original scaled pair of endpoint metrics. The projection gives no equality between different time pairs and prescribes no metric on the interpolating slabs. The raw projected controls determine those slabs, the new initial diameter, the rolling radius and the terminal displacement witnesses. [The paired-world calculation](../scripts/r940_mix_the_two_real_euclidean_components_of_each_opposite_time_pair_by_an_exact_scaled_orthogonal_transformation_and_check_the_whole_movie.py) implements these tests.

## The radial scale at each time can change while the whole rolling tube and marked amplitudes remain certified

For this 435-slab movie let \(u\) be the actual smoothstep blend parameter between two neighboring physical control nets. Let \(d(u)>0\) be a continuous piecewise affine function on that parameter. The new physical surface is \(Y_t=X_t/\sqrt{d(u)}\). Choose \(d(0)=d(1)=d_*\) at the two movie endpoints, and bound every intermediate control by \(d_*\). Then the inherited all-time rolling radius is at least \(r/\sqrt{d_*}\) and the new initial diameter is at most \(D/\sqrt{d_*}\). Both signed displacement ratios retain their genuine old lower bounds, and the unmarked absolute lower bound is multiplied by \(1/\sqrt{d_*}\). The same original reference metric \(g\) is held fixed throughout this change of the physical surfaces.

The full physical tensor lies in the symmetric relative window of width \(\epsilon\) exactly when \((1-\epsilon)d(u)g\preceq G_t\preceq(1+\epsilon)d(u)g\). If one true material direction has a donor quotient \(U\) and another has \(L\le U\), then every single constant spatial scale has error at least \((U-L)/(U+L)\) against this fixed metric. Thus directed witnesses on the original torus can distinguish an improvement accessible to a continuous physical scale law from a uniform change of units. [The physical scale and full tensor computation](../scripts/r940_solve_the_true_positive_scale_at_every_quarter_of_each_material_time_slab_on_the_complete_product_metric_torus.py) uses four pieces per slab and binary-rational reciprocal squared scales.

The first projection search tested 180 plane rotations in the pilot calculation. Its best proposed pilot error was 0.34444192, compared with 0.36537961 on the pilot predecessor. None of the 16 independently tested projected physical worlds qualified for the full contact calculation. The retained geometry and frozen metric certificate are consequently still those of the original 435-slab world. The actual trials, identified by the two axes and exact integer rotation parameters, are in artifact 16611681237 of calculation 48960606576, SHA-256 `73b1b43d7e57c5234ffa6febfd4cc8821355d122c213a2cd4ee9f0ce4e06393c`. [The new independent-extremum exchange](../scripts/r940_mix_the_actual_opposite_time_worlds_after_exchanging_both_spectral_extrema_on_the_large_independent_material_grid.py) uses the true fine-grid sites and time brackets from the preceding trials and excludes every already tested physical matrix.

### An anisotropic change of the actual world throughout the movie

Let \(X_t\) have rolling radius at least \(r\) at all times and initial diameter at most \(D\). Choose a positive reciprocal squared scale \(d(t)\) and a positive definite spatial tensor \(Q(t)\), both continuous. Write \(d(0)=d(1)=d_0\) and \(Q(0)=Q(1)=\beta I\). Set \(Y_t=Q(t)^{1/2}X_t/\sqrt{d(t)}\). On a parameter interval let \(\delta=\max d/d_0\). At its endpoints impose
\[
\delta\lambda_{\max}(Q)\ \le\ 2\lambda_{\min}(Q)-\beta .
\]
Affine interpolation of \(Q\) preserves this inequality by convexity of the maximum eigenvalue and concavity of the minimum. Since \(\beta(2\lambda_{\min}-\beta)\le\lambda_{\min}^2\), the affine image rolling-radius bound gives
\[
\operatorname{reach}(Y_t)\ \ge\
\frac{\lambda_{\min}(Q)}{\sqrt{d(t)\lambda_{\max}(Q)}}r
\ \ge\ \sqrt{\beta/d_0}\,r .
\]
Both complete endpoint worlds undergo the same positive similarity. Thus the new initial diameter is at most \(\sqrt{\beta/d_0}\,D\), the two signed ratios retain their lower bounds, and the absolute unmarked separation scales by \(\sqrt{\beta/d_0}\).

For the fixed comparison metric from the two original embedded sections, let \(T_t\) denote the original material coframe with two rows and three world columns. The complete nonlinear tensor test for this physical change is the pair of affine inequalities \((1-\epsilon)d(t)g\preceq T_tQ(t)T_t^\top\preceq(1+\epsilon)d(t)g\). The program includes the marked harmonic response when choosing the six physical tensor entries, verifies all six shape derivatives by centered differences, and uses integer principal minors for the rolling-radius condition. Its continuous material verifier encloses the extra term \(T_t(Q-I)T_t^\top\) in both the direct and the correlated tensor expressions. [Physical spatial matrices](../scripts/r940_fit_a_time_dependent_full_spatial_metric_to_the_rescaled_product_torus_with_its_exact_global_rolling_radius_cone.py) and [continuous tensor verification](../scripts/r940_enclose_the_true_spatial_matrix_and_reciprocal_scale_together_on_every_registered_quintic_material_cell.py).

### A changed Cartesian movie has a complete rolling radius and reduced error against the same metric

The third stress field at half strength gives a new sequence of 436 physical control grids. Its actual initial diameter is at most \(2.58686377\). All 435 interpolating time slabs passed the full focal and two-foot tests, with zero remaining boxes of either kind. Thus its full rolling radius is at least \(0.258686377\). The two marked rigid-motion ratios exceed \(0.30893776195\) and \(0.57705222317\); the unmarked absolute separation exceeds \(0.18924530004\).

Keep the static metric \(1153413(G_0+G_{435})/2097152\) built from the original two embedded sections. At 871 times and 9,827 material sites the original full relative spectrum spanned \([0.5972813020358586,1.4387874293839291]\). On the same grid the changed physical spectrum spanned \([0.6294491613117698,1.3385676810169371]\), bringing the peak error from \(0.4387874293839291\) to \(0.37055083868823024\). These are finite evaluations. The separate first stress half-step reached the lower sampled peak \(0.36847621080169235\), with only 431 of its 435 slabs certified. The full rolling result belongs to the third field at half strength.

The chosen integer control grids and complete contact result are in artifact 16611738839 of calculation 48960433292, SHA-256 `c06b7314b42c22a00e591ba912f977360e0727e74bcbe048c5c807cb4df1bc20`. [Full moving and reference control comparison](../scripts/r940_enclose_the_entire_changed_product_metric_world_below_a_directed_global_peak_witness_on_its_real_predecessor.py) evaluates rational witnesses in the original world and checks both tensor inequalities on every continuous material-time cell of the chosen physical world.

An independent reviewer checked the contact implementation, the selected integer arrays and all 870 focal and 870 two-foot output rows across the two half-step candidates. On the first field the focal counts remaining on slabs \(11,12,430,431\) were \(354,1168,2701,2740\). The third field had zero remaining boxes on each of its 435 own slabs for both tests. This review also identified the frozen metric with the original two control grids and checked the new signed bounds from the actual endpoint controls.

The [free-terminal construction on this third half-step](../scripts/r940_free_the_terminal_spatial_ellipsoid_on_the_fully_certified_third_stress_half_step_of_the_quintic_product_torus.py) lets the final spatial matrix move independently of the old similarity. The initial matrix equals \(\beta I\); the rolling inequality above gives a uniform radius of at least \(\sqrt\beta\,0.258686377\) on the new movie. At the final time the actual positive square root may be represented, up to a proper rigid rotation, by a Cholesky factor. The code applies that factor to the directed terminal marked points and terminal diameter witnesses, and applies \(\sqrt\beta\) to the true initial witnesses. Its two separate quaternion upper eigenvalue computations give directed lower bounds on both signed distances. The endpoint bound uses the new initial diameter \(\sqrt\beta D\). The original two reference sections stay fixed in all metric comparisons.

A separate full-strength local Cartesian repair from the 64-control bank also closed all 435 of its new physical contact slabs. Its initial diameter is at most \(2.58686377\), its rolling radius is at least \(0.258686377\), both signed displacement ratios exceed \(0.30895433431\) and \(0.57649041153\), and its unmarked absolute separation exceeds \(0.18598228816\). The independent full spectrum on the original static tensor spanned \([0.6153315919638601,1.3812079939501238]\), with relative peak \(0.3846684080361399\). The upper and lower spectral extrema both occurred at physical knot 393, at different material points. This is a second genuine endpoint and interior world. Its integer net and its 435-slab cover are in artifact 16612370855 of calculation 48960700682, SHA-256 `e2cb43edfd964c7f1e95a01a826eff8f7dd28ef72d27a2dcb2664391077eb301`.

### A path that can use both distinct complete rolling movies

On the stress half-step the smallest sampled tensor quotient occurred at the initial knot. On the local Cartesian full step it occurred at knot 393. A new physical control path chooses a scalar at each of the 436 real knots and combines the two actual integer world grids before interpolating in time. Each candidate uses one complete material field at each knot, so all material coordinates have the same temporal law. The initial grid is taken exactly from one proven world. The original two reference sections remain fixed throughout.

For two whitened tangent frames \(T_0,T_1\) at a material site let \(m_i=\lambda_{\min}(T_iT_i^\top)\), \(M_i=\lambda_{\max}(T_iT_i^\top)\), and \(a=\|T_1-T_0\|_\mathrm{op}^2\). Along their actual straight coframe interpolation the upper quotient is at most \(\max(M_0,M_1)\), and the lower quotient is at least
\[
\min_{0\le u\le1}\{(1-u)m_0+um_1-u(1-u)a\}.
\]
The minimum has a closed scalar formula. The candidate search uses these full-time bounds on its chosen material sites and then prices both tensor extremes on the independent mesh. An inherited contact interval requires integer equality of both consecutive control grids with the same donor after exact denominator conversion, equality of the clock, and a sufficient certified radius. Each changed interval has its own continuous focal and two-foot computation. Both signed endpoint witnesses are evaluated for the actual pairing. [Physical path and contact verification](../scripts/r940_choose_an_integrable_closed_world_path_through_two_distinct_fully_rolling_metric_repairs_and_certify_every_changed_interval.py).

The continuous physical scale law returned integer reciprocal squared scales from 3,735,539 to 4,305,198 on denominator \(2^{22}\). Its initial diameter is below \(2.553329988\), its complete rolling radius exceeds \(0.2553329987\), its marked ratios exceed \(0.30895386124\) and \(0.57651460555\), and its unmarked absolute displacement exceeds \(0.18357138052\). At 3,481 times and 9,827 material sites its relative spectrum spanned \([0.598256568732738,1.4017269055255372]\). Two exact rational tangent witnesses on the original body give a lower bound exceeding \(0.41492059487\) for every constant spatial similarity's complete relative error on the same static metric. The unchanged body's true error exceeds \(0.44304324286\). For the time-varying body and tolerance \(211/512\) the continuous calculation proved 131,551,302 leaves and left 121 unresolved addresses. The 121 addresses and their original material ledger are preserved in calculation 48961298881, artifact 16612535507, SHA-256 `c82c01177c79ad15540f11d7fa48fd6461a6729d6365e2199e5154651b8c8823`. [The restricted comparison](../scripts/r940_revisit_only_the_121_remaining_material_time_cells_of_the_continuously_scaled_torus_at_the_same_frozen_metric.py) reads the old literal addresses, keeps their successful siblings and compares actual point intervals if a box persists.

A further projected world has its own full tube. It uses the actual integer plane matrix in axes 9 and 9 with half-angle integers \(679,-1\), giving common six-dimensional length factor \(0.9892888069152832\). Its two signed ratios exceed \(0.30975840205\) and \(0.57750850982\). All 435 physical slabs passed its two contact tests. Against the original unchanged metric, 871 independent times and 9,827 sites gave \([0.5873136094573118,1.4094209033817]\), with peak \(0.4126863905426882\), compared with \(0.4387874293839291\) on the original body. The original lower side improved on the third stress half-step; on this separate projected world the lower side worsened while the upper side fell. Its integer control denominator includes the additional \(2^{22}\) from the projected world; the original reference grids keep their own denominator. The physical arrays and complete contact ledger are in calculation 48962035130, artifact 16612181861, SHA-256 `0644546fcc1c7a5dc2b52df4dbe4076fa795649998901163f2f52755d9cf65a7`.

### Varying one smooth metric together with the entire physical knot path

Let \(g_f=e^f g\), where \(g\) is the original two-section metric and \(f\) is one real periodic quintic spline independent of time. For a fixed candidate world, write \(L(q),U(q)\) for lower and upper bounds on every relative tangent quotient over time at \(q\). A chosen \(\epsilon<1\) admits this scalar factor at all tested sites if
\[
 \log U-\log(1+\epsilon)\le f\le\log L-\log(1-\epsilon).
\]
These are affine inequalities in all coefficients of the same scalar field. A continuous pointwise curvature criterion also has a linear sufficient form. Since \(K_f=e^{-f}(K_g-\Delta_g f/2)\), it suffices to impose
\[
 \big|r^2K_g-\tfrac{r^2}{2}\Delta_g f\big|\le\kappa(1+f),\qquad 1+f>0 .
\]
The inequality \(1+f\le e^f\) then gives \(r^2|K_f|\le\kappa\). On any fixed oriented pixel domain \(E\), its signed curvature mass is \(\int_E(K_g-\Delta_g f/2)\,dA_g\). Any strict lower bound above \(4\pi\) for this linear functional supplies the required lower bound on positive curvature mass. Adding a constant to \(f\) reduces absolute curvature by its inverse exponential without changing this mass. The marked Dirichlet tensor also stays fixed by two-dimensional conformal invariance.

The [joint physical and spatial conformal search](../scripts/r940_choose_a_new_full_physical_torus_path_and_a_single_curvature_controlled_conformal_material_metric_from_the_two_certified_worlds.py) first fits the common material coefficients on candidate physical paths, then prices new temporal paths while the fitted metric is frozen. It evaluates each returned metric on both original worlds and the changed path on the same independent grid. A target change and an improvement between physical worlds on that same target are recorded separately. The curvature and signed mass tests at the fitting stage are finite. The initial physical diameter, both signed displacements and the full rolling condition are priced on the actual chosen world.

### Strict decrease of the complete registered metric error on the changed 435-slab world

For the original world \(X\), the third physical stress half-step \(Y\), and the same frozen tensor \(g=1153413(G_0+G_{435})/2097152\) built from the original two endpoint surfaces, put \(e(Z)=\sup_{t,p,v\ne0}|G_{Z_t}(v,v)/g(v,v)-1|\). The directed rational point computation gives \(e(X)>0.44304324\). The new physical world satisfies, for every material point and every time,
\[
 \tfrac9{16}\,g\preceq G_{Y_t}\preceq\tfrac{23}{16}\,g .
\]
Consequently \(e(Y)\le7/16=0.4375<e(X)\). This uses the very same \(Y\) with complete rolling radius at least \(0.258686377\), both signed motion bounds above \(0.30893776195D_0\) and \(0.57705222317D_0\), and absolute unmarked separation above \(0.18924530004\).

Numerical optimization selected the original witness's material site and tangent. Rounding that material site to a dyadic point and the tangent to an integer vector gave an exact rational quotient using the literal cardinal controls. The continuous test covered all 97 by 101 material cells and every interpolation between the 436 new control grids. It completed 150,313,009 visits and 75,249,576 positive leaves with zero remaining boxes. The directed rational witnesses and complete cell ledger are in artifact 16612189311 of calculation 48963399765, SHA-256 `570e554eec3a19307e06f116e93159c8e7c204858a0421a9bf8620fa0e7791fa`. [Exact witnesses and complete physical tensor comparison](../scripts/r940_enclose_the_entire_changed_product_metric_world_below_a_directed_global_peak_witness_on_its_real_predecessor.py).
