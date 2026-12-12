# The half-opened Hu cylinder fixes a causal sector of its negative-curvature ramp even for a C² immersion

**Result.** Take the actual balanced Hu initial metric and the near straight face with the homogeneous circular centerline specified at time $t=1/2$. Every spatially $C^2$ exact isometric continuation to the whole ramp has a principal curvature greater in magnitude than $1.1379/R$ somewhere on its interior, where $R=.270259$. Consequently these fixed data cannot be part of an exact closed motion with reach at least $R$. The assertion is independent of the pitch, yaw, translation, or shape chosen on the far side. The proof gives no numerical lower bound on a finite uniform first-form error.

## Continuous Codazzi data in a material coordinate with Lipschitz characteristics

Write $v$ for meridian distance from the near seam and $s$ for longitudinal arclength. The fixed metric is $dv^2+J(v)^2ds^2$. Set $\tau=\int_0^v J(u)^{-1}\,du$, $a=J'(v)$, and $c=\sqrt{-K(v)}$ on the negative ramp. In the orthonormal frame $(\partial_v,J^{-1}\partial_s)$ let the second form have entries $l,m,n$. Where $n>0$, Gauss gives $l=(m^2-c^2)/n$. Codazzi in divergence form reads
\[
 n_\tau-m_s=a(l-n),\qquad m_\tau-l_s=-2am.
\]
For a $C^2$ immersion the coefficients $l,m,n$ are continuous. These two identities hold weakly by commuting the position derivatives in distributions and differentiating the $C^1$ normal and tangent frame. They require no third derivative of position.

On a small simply connected rectangle with $n>0$, take $Z(s,\tau)=a(\tau)\int_{s_*}^s(l-n)(b,\tau)\,db$. There is a $C^1$ coordinate $y$ satisfying $y_s=n,\ y_\tau=m+Z$ because this continuous one-form is weakly closed. The inverse is $s=s(y,\tau)$. Use the same letters for pulled-back scalars and write $q=s_y=1/n,\ w=m/n$. Then $s_\tau=-w-Zq$. Differentiating this position identity weakly gives the first of
\[
 q_\tau+\partial_y(w+Zq)=0,\qquad
 w_\tau+\partial_y(c^2 q+Zw)=-2aw,\qquad
 Z_y=a(w^2-c^2q^2-1).
\]
For the second equation, the flux form $m\,ds+l\,d\tau$ becomes $w\,dy-(c^2q+Zw)d\tau$. The Jacobian $q$ converts the source $-2am$ into $-2aw$. A $C^1$ change of variables is valid in this weak first-order identity by approximation of the pulled-back test functions. The last identity follows from $Z_s=a(l-n)$.

For $r_\pm=w\pm cq$, the transport speeds in $y$ are $Z\pm c$. Their spatial derivatives are the continuous function $Z_y$. On every compact rectangle separated from $v=0$ the ODE flow is therefore unique, continuously differentiable in its initial spatial label, and invertible. The weak transport equations for the continuous $r_\pm$ yield along their characteristics
\[
 {d r_\pm\over d\tau}=-2aw-Z_y r_\pm\ \pm c_\tau q.
\]
One may verify this by pulling the conservative equation through the flow, whose label Jacobian solves $P_\tau=Z_y P$. Both sides of the resulting integral identity are continuous. In particular it holds on each characteristic. This argument uses the spatial regularity of $Z$ even when the original second form is only continuous.

## Uniqueness from a homogeneous cylindrical side

Suppose the reference solution $\bar n,\bar m,\bar l$ depends only on $v$, has $\bar n(0)>0$, and the two immersions have the same second-form trace on the seam. Assume near the seam $c=Cv^4(1+O(v))$ with a smooth positive factor, as occurs below. Restrict to a slightly smaller longitudinal interval. By continuity the two $n$ stay positive there. In the original $s$ coordinate the actual characteristic speeds per unit $\tau$ are $-w\pm cq$, hence they are bounded near the seam. Use intervals narrowing faster than this bound so every backward characteristic stays in the earlier interval.

Subtract the reference equations from the true equations along the true characteristics. The reference $r_\pm$ are independent of the spatial coordinate. Moreover $Z_y=a(w^2-c^2q^2-1)=a(r_+r_--1)$, so the regular terms in the difference are bounded by $C_1 M$, where $M$ is the supremum of the two absolute differences on the current interval. The remaining term is exactly $\pm c_\tau(q-\bar q)$. By continuity and coincidence at the seam, $q-\bar q$ tends uniformly to zero on this compact neighborhood. The two differences $r_\pm-\bar r_\pm$ also have zero trace. Integrating from positive $\epsilon$ and taking $\epsilon\downarrow0$ gives
\[
 M(\tau)\le C_1\int_0^\tau M(\sigma)\,d\sigma+
 \sup_{0\le\sigma\le\tau}|q-\bar q|\int_0^\tau |c_\sigma|\,d\sigma .
\]
Here $c$ is increasing initially. Gronwall gives $M(\tau)=o(c(\tau))$. Now bound the *same* singular difference term by $|c_\tau|M/c$, using $2c(q-\bar q)=\delta r_+-\delta r_-$. A second application on $[\epsilon,\tau]$ gives
\[
 M(\tau)\le M(\epsilon)e^{C_1(\tau-\epsilon)}c(\tau)/c(\epsilon).
\]
The right side tends to zero. Thus the solutions agree on a positive-width interior sector. This makes the [finite-order birth transport estimate](./R940-two-coincident-polar-caps-cannot-separate-across-an-ordinary-finite-order-negative-curvature-birth.md) applicable to this homogeneous reference with only $C^2$ position regularity across and on the negative side.

In the ordinary negative region $c>0$, the latter estimate has bounded coefficients on compact substrips. To continue along an interior wedge, narrow its sides at the reference characteristic speed plus a fixed positive allowance. Wherever the solutions already agree on a closed transverse interval, continuity makes the actual speeds on the next short strip smaller than this wedge speed. Its true backward characteristics remain in the previously covered interval, and the bounded-coefficient estimate continues equality. A first stopping-time argument gives the full wedge while its width and the reference $n$ are positive. The initial local proof can start on a slightly larger interval to absorb its initial coarse speed allowance.

## The actual sector

At half time let $\kappa_0=k/2$, $k=.997/.31$. The near surface is a circular cylinder with material arclength $s\in[-.4,.4]$. Choose the normal making $n(0)=\kappa_0$. On the seam $J(0)=1,\ J'(0)=0,\ m(0)=l(0)=0$. The longitudinally invariant solution of the same Gauss–Codazzi equations is
\[
 n={\sqrt{\kappa_0^2-(J')^2}\over J},\qquad m=0,\qquad
 l=-{J''\over\sqrt{\kappa_0^2-(J')^2}} .
\]
It has the given trace and is smooth from the positive $v$ side while $|J'|<\kappa_0$. For example, $(Jn)^2+(J')^2=\kappa_0^2$ directly differentiates to the first Codazzi equation. Its material characteristic speed per unit $v$ has magnitude
\[
 C(v)={\sqrt{J''/J}\over\sqrt{\kappa_0^2-(J')^2}}.
\]

For the [balanced curvature birth](../scripts/r940_balance_each_Hu_groove_curvature_birth_inside_its_own_ramp_and_keep_two_complete_width_sectors_exact.js) the first ramp has length $L=3\pi/25$. Put $b=.28$ and $B(x)=\sum_{j=8}^{15}\binom{15}{j}x^j(1-x)^{15-j}$. Up to the station $v_*=.53L$, the initial meridian turns through $\theta(v)=\int_0^v B(u/L)\,du/b$. In particular $J\ge1$, $J'=k\sin\theta$, $J''=(k/b)B(v/L)\cos\theta$, and $c=v^4$ times a smooth positive function on the right of zero. The following enclosure uses monotonicity of $B$ (its derivative is a positive constant times $x^7(1-x)^7$). Eight upper rectangles for $\theta$, with $\pi<355/113$, give $\theta(v_*)<.11618$. The same bounds give
\[
 R|l(v_*)|\ge 2R B(.53)(1-\theta(v_*)^2/2)/b>1.1379,
\qquad
 \int_0^{v_*} C(v)\,dv
 \le {v_*\sqrt{k B(.53)/b}\over k\sqrt{1/4-\theta(v_*)^2}}
 < .33355 .
\]
The nonzero denominator holds throughout the interval. Starting the continuation wedge inside $|s|\le .39$ leaves room for a strictly positive speed allowance and an interior terminal point. All displayed inequalities are checked with rational arithmetic after squaring positive quantities. [Exact sector and focal bounds](../scripts/r940_bound_the_actual_causal_width_and_forced_principal_curvature_born_from_the_half_opened_Hu_cylinder.js)

A two-sided reach of at least $R$ requires $R|\kappa_i|\le1$ at each point. It therefore fails at the indicated half-time station for every exact completion preserving these near-face data. One possible new input is a unit-speed planar directrix with curvature depending on $s$ during opening. Its extrusion is still exactly flat and keeps the near metric, while the intermediate homogeneous Cauchy data used here change.

## An arbitrary continuous longitudinal curvature in a whole band

The same fixed ramp excludes every spatially \(C^2\) exact continuation at any time when the entire near cylinder has \(k/4\le\kappa(s)\le3k/4\) for \(-.4\le s\le.4\). The near directrix may have arbitrary curvature variation within this band. On this face \(n(s,0)=\kappa(s)\), \(m(s,0)=l(s,0)=0\). Reverse the common normal if needed. The conclusion is \(R\max_i|\kappa_i|>1.07527\) on the ramp. This statement applies to the true two-mode intermediate opening with \(\kappa/k=(1-t)+t(1-t)[\gamma_1\cos(\pi s/.4)+\gamma_2\cos(2\pi s/.4)]\) and \(|\gamma_1|+|\gamma_2|\le1\) at \(t=1/2\).

On the positive-\(n\) part put \(P=q+w/c,\ Q=q-w/c\). Pull the previous characteristics back to material \(s\). Their speeds per unit \(\tau\) are \(cQ\) and \(-cP\) respectively. Along the corresponding paths,
\[
 D_+P=aQ(1+c^2P^2)+{c_\tau\over 2c}(Q-P),\qquad
 D_-Q=aP(1+c^2Q^2)+{c_\tau\over 2c}(P-Q).
\]
Both functions have the continuous initial trace \(1/\kappa(s)\). To check the division by \(c\), the unscaled characteristic sources are \(-a r_\mp(1+r_\pm^2)\pm c_\tau q\). The speeds are bounded on the initial neighborhood, \(q\) is continuous, and \(c\) increases from zero. Integration and Gronwall first give \(\sup|r_\pm|=O(c)\). Along either path reaching \((s,\tau)\), the integral of \(c_\tau q\) is \(c(\tau)q(s,0)+o(c(\tau))\) uniformly on compact subintervals. The integral of the other term is \(o(c(\tau))\). Thus the claimed trace also holds when position is only \(C^2\).

The coefficient \(a\) is nonnegative. The coefficient \(c_\tau\) remains nonnegative through \(v_1=.63L\). Indeed \(c^2=kB(v/L)\cos\theta/(bJ)\). For \(0<x\le1/2\), the logarithmic derivative of each positive binomial tail term is at least \(8/x-7/(1-x)\ge2\). For \(1/2\le x\le.63\), \(B'(x)=8\binom{15}8[x(1-x)]^7>3/2\) and \(B\le1\). Throughout this range \(\theta<.192424,\ \tan\theta<1/5,\ J\ge1,\ J'\le k\theta\). Hence \((\log B(v/L))_v\ge(3/2)/L\) exceeds \(\tan(\theta)\theta'+J'/J\).

For a homogeneous trace \(h\), both comparison functions equal \(q_h=J/\sqrt{h^2-(J')^2}\). On the causal interval the coupled equations preserve
\[
                  q_{3k/4}\ \le\ P,Q\ \le\ q_{k/4}.
\]
Here is a direct comparison argument. Start at a small positive \(\epsilon\). At a point with the greatest positive excess of either component over the upper solution, the mixing term is nonpositive. The remaining smooth term has upper excess at most a bounded constant times the greatest positive excess, because on bounded positive sets it increases with the other component. Apply the characteristic integral maximum estimate or add a strict barrier of size \(\eta e^{C\tau}\) to both upper components. Subtract the same type of barrier for the lower solution. The initial excess tends to zero as \(\epsilon\downarrow0\). The singular mixing coefficient requires no exponential loss. Start on a slightly narrowed width at the seam, then use the characteristic-speed upper bound \(c q_{k/4}\) plus a strict allowance for the sides in material \(s\). Continuity extends comparison while the wedge has positive width. The lower and upper component bounds keep \(n=2/(P+Q)>0\) and preserve the regular mass coordinate on this wedge.

In meridian distance the largest required side speed is at most \(\sqrt{J''/J}/\sqrt{(k/4)^2-(J')^2}\). Sixty-four equal subintervals with right-end upper sums for \(B,\theta\), \(J\ge1\), \(J'\le k\theta\), and upward square roots give total travel \(<.392558<.4\). There is room for the initial narrowing and the strict side allowance. At \(v_1\) the harmonic mean of \(P,Q\) bounds the actual normal curvature from below:
\[
 R|l|=Rc^2\,{2PQ\over P+Q}
 \ \ge R\,{J''\over\sqrt{(3k/4)^2-(J')^2}}
 \ \ge {4R\over3b}B(.63)(1-\theta(.63L)^2/2)>1.07527.
\]
The preceding program now checks these three thresholds with integer arithmetic. This obstruction uses the fixed intrinsic ramp and the full near-face trace. A change of initial metric or an intermediate trace lying outside the band requires a new comparison. It gives no uniform finite-error lower bound without an additional stability estimate.

## Two actual longitudinally variable openings

The first true opening used \((\gamma_1,\gamma_2)=(0,-1/4)\) above. Twenty additional updates of its Cartesian ramp fields started from the saved 55-update surface. The positive meridian registration has a global longitudinally uniform derivative lower bound \(0.944295993948\) in its meridian variable. On 13 time stations and 31,785 registered locations the three-component relative spectral error was \(0.28502013\). On the same physical world the sampled focal and ordinary two-foot ratios were \(1.14332324\) and \(1.12609027\). The curvature-band result proves that this near trace cannot yield an exact solution for the specified ramp and reach. [Physical fields and registration](../computations/20261212-hu-nonuniform-near-curvature-world.json)

A different front has curvature \(k(1-t)/(1-t+t e^{6s})\), with tangent angle \(k[s-\log(1+t(e^{6s}-1))/6]\). The planar directrix is obtained by integrating this unit tangent, and its vertical extrusion has exactly the original flat metric. Its half-time curvature ranges from less than \(0.084k\) to greater than \(0.916k\). The two ramps now have independent middle-time world controls; 15 fitted updates gave registered spectral error \(0.29731480\), focal ratio \(1.16859808\) and ordinary two-foot ratio \(1.15863198\) on the independent net. Both ordinary-foot scans evaluated 77,682,540 ordered pairs. These finite fields fail the sampled geometric targets. [World update and exact two-jet composition](../scripts/r940_open_the_actual_Hu_near_cylinder_with_a_nonconstant_longitudinal_curvature_and_refit_the_full_ramps.js) · [Saved intermediate coefficients](../computations/20261212-hu-moving-near-curvature-front-and-independent-ramp-updates.json)

For the latter opening a separate calculation solves the Gauss–Codazzi Cauchy system in the domain cut out by its two *actual* incoming characteristics. Their material speeds per unit \(v\) are \((c-m)/(Jn)\) on the left and \((-c-m)/(Jn)\) on the right. On the rescaled moving interval, the transport terms use that same mesh speed. Along each mesh line the solver integrates \(F\), the unit meridian and longitudinal tangents, and the unit normal. Independent longitudinal differences of the resulting positions check the complete first form. At \(v=.63L,\ t=1/2\) the two boundaries on the 320-interval grid were \(-.300530042806\) and \(.088732122376\). Refinement from 80 to 160 to 320 spatial intervals gave focal peaks \(2.74656500,2.74656422,2.74656416\), respectively; the 320-grid first-form discrepancy was below \(2.44\,10^{-9}\). More than \(0.02\) in material arclength inside both moving boundaries, the sampled peak still exceeded \(2.49866\). The limiting ordinary differential frame stayed orthonormal to the reported numerical precision. This is a converging finite construction of a local patch and evidence of a focal obstruction for this front. A directed enclosure of the Cauchy solver would be needed to obtain the same exclusion proved for the curvature band. [Actual moving-boundary and Cartesian solver](../scripts/r940_solve_both_moving_Cauchy_characteristics_and_the_actual_Cartesian_frame_on_a_Hu_negative_ramp.js)

## A homogeneous flat near face may also tilt its axis

Let the initial and final longitudinal normal curvatures on the near face be \(k\) and zero. At intermediate times allow arbitrary continuous spatially homogeneous second-form traces on the near seam, including an arbitrary mixed curvature and any rigid pose. The flat face may in particular be a cylinder whose spatial axis and material ruling direction both vary. There is no spatially \(C^2\), \(C^2\)-continuous-in-time exact opening of this type with the original ramp and two-sided reach \(R\).

Choose a continuous normal agreeing with the positive initial longitudinal curvature. At some time the homogeneous longitudinal entry equals \(h=k/2\). Write \(m_0\) for the mixed entry on the near face. Since this face has zero Gauss curvature, its other entry is \(m_0^2/h\). Its nonzero principal curvature is \(h+m_0^2/h\). The assumed tube therefore gives \(m_0^2\le M^2=h(1/R-h)\), for either sign of \(m_0\).

There is a homogeneous reference with these same data, given by
\[
 m={m_0\over J^2},\qquad n={\sqrt{h^2+m_0^2(1-J^{-2})-(J')^2}\over J},
 \qquad l={m^2-c^2\over n}.
\]
Indeed the Codazzi equations reduce to \((J^2m)'=0\) and \(((Jn)^2)'=2JJ'(m^2-c^2)\). Here \(J^2\) denotes the square, and the differentiations are with respect to meridian arclength. The weak–strong comparison in the first part applies unchanged: both \(r_\pm\) now start at \(m_0/h\), their differences still start at zero, and \(q-\bar q\) has zero trace. No division by \(m_0\) is used.

On the first \(.67L\) of the ramp one has \(J\ge1\) and \(h^2>(J')^2\). Per unit \(v\), the two characteristic speeds are \((c-m)/(Jn)\) and \((-c-m)/(Jn)\). Move the left boundary only inward by the positive part of the larger speed, and the right boundary only inward by the negative part of the smaller speed. The total width lost is at most
\[
 \int_0^{.67L}{2\sqrt{J''/J}+M\over\sqrt{h^2-(J')^2}}\,dv < .719521 < .8.
\]
Thus the common solution reaches an interior longitudinal interval. The initial interval may be chosen strictly inside the face and the sides may have positive speed allowances. At the terminal station the uniform lower bound is
\[
 R|l|\ge
 {R\bigl[(k/b)B(.67)\cos\theta/J-M^2\bigr]\over
       \sqrt{h^2+M^2(1-J^{-2})}}>1.04063 .
\]
For both estimates use 64 right-end rectangles for the upper turning angle and \(J\le1+\int k\theta\,dv\). Use the positive lower bound \(1-\theta^2/2\) for the cosine and integers rounded upward for every square root in an upper estimate. The source linked above checks the decimal inequalities against their exact rational counterparts. The contradiction concerns exact equal first forms with the specified ramp. The longitudinally varying front in the preceding computation has different trace data.

## Changing the initial shoulder and releasing both seams

Let \(P(v)\) be the actual initial meridian and put \(h=A W\sin^2(\pi d/W)\) on the positive-width shoulder, where \(d\) is its distance from the near seam. Replace \(P\) by \((1-\eta)P+\frac{\eta}{2}(P(v-h)+P(v+h))\), using \(W=.4b,\ A=.065,\ \eta=.65\). At either cutoff \(h=h'=0\), and the opposite \(h''\) terms cancel. Thus the two spatial jets match. The new physical initial meridian gives one fixed tensor \((1-kP_x)^2ds^2+|P'|^2dv^2\). Its complete initial comparison was within \(1.34\times10^{-15}\) of zero in double arithmetic. The meridian is a convex combination of true initial meridian positions. Tube and curvature estimates still depend on its new jets.

Sixteen changes of both transitional spatial fields gave an independently measured full relative spectrum of .287027994, focal ratio 1.170762523 and largest ordered normal-chord ratio 1.158563283. Then a single Cartesian Bernstein field supported across the near face and both seams released the middle-time face itself. Its time factors are \(t\) and \(4t(1-t)\); only the terminal term has a quintic cutoff on the entire hard near face. A material half-width \(.032+.985b\) and three zero Bernstein columns on each transverse boundary fix both spatial jets there. The estimated first derivatives of all three objectives agreed with centered differences to relative discrepancies below \(2.1\times10^{-10}\) on the checks recorded in the coefficient file. Eight finite steps were accepted. The same 13 times, 163 meridians, 15 longitudinal stations and 77,682,540 ordered distinct-position pairs then gave full relative spectrum .299144301, focal ratio 1.164737740 and ordered-chord ratio 1.155794261. The largest focal and ordinary values occurred at time .5, and the largest metric error at the terminal section. These are finite measurements on the physical elbow with genuine spatial jets. Neither measurement closes the enclosing Hu caps.

[Changed initial field and 16 fitted steps](../computations/20261212-hu-hull-preserving-initial-meridian-and-its-two-physical-ramp-fields.json) · [Two-seam implementation](../scripts/r940_release_the_middle_Hu_waist_and_both_seams_as_one_registered_Cartesian_field.js) · [Eight-step physical coefficients and independent discrepancy addresses](../computations/20261212-hu-waist-and-both-seams-actual-eight-steps.json)

Seven further steps retained the actual independent metric address and both ends of the ordinary normal chord in the next derivative calculation, together with nearby material points. At the same three physical resolutions, the registered spectral maximum fell from .299144301 to .284753101, the focal ratio from 1.164737740 to 1.160446756, and the ordered normal-chord ratio from 1.155794261 to 1.146453494. The latter two extrema moved to the terminal time. [Physical coefficients and the retained material addresses](../computations/20261212-hu-two-seam-world-after-the-independent-contact-exchange.json)

A subsequent trial moved the far shell by independent physical rotations and translations at nine times. For a transverse cutoff \(h(v)\) flat to second order at its two endpoints, its position is \(X+h((R-I)X+d)\); the calculation includes \(h'\) and \(h''\) when differentiating it. The near face stays fixed under this additional control and the far face undergoes a true rigid motion. Interpolation of the rotation vectors and translations specifies the motion between nodes. On a matched 17-time comparison (101,584,860 ordered pairs per movie), the spectrum dropped from .284753101 to .282545383, while the focal and ordinary ratios rose from 1.160446756 and 1.146453494 to 1.160878506 and 1.146919797. [Relative pose implementation](../scripts/r940_move_the_far_Hu_shell_by_true_six_parameter_relative_poses_and_reprice_the_complete_shoulder.js) · [Physical poses, reference and changed results](../computations/20261212-hu-nine-physical-rigid-poses-and-direct-seventeen-time-tube-pricing.json)

## A directed curvature obstruction for the actual exponential opening front

Return to the original balanced Hu metric and the actual moving near-face curvature \(\kappa(s,t)=k(1-t)/(1-t+te^{6s})\). Until the Cartesian field across the middle face is added, this near face is a planar extrusion with \(m_0=0\). Consider the phase determined by \(\kappa(L,t)=h\) for \(L=.24\), \(h=23k/40\), namely \(t=(k-h)/(k-h+h e^{6L})\). Consider an interior material interval \([-L,L]\), a terminal station \(v=.74L_0\), and an earlier station \(u=.40L_0\), where \(L_0=.12\pi\) is the actual curvature ramp length. The maximum initial curvature on this interval is \(H=\kappa(-L,t)\).

Write \(q_b(x)=J(x)/\sqrt{b^2-J'(x)^2}\), \(c=\sqrt{J''/J}\), and
\[
 \ell(x)=\int_0^x \frac{c(z)}{\sqrt{h^2-J'(z)^2}}\,dz .
\]
Throughout the inward characteristic domain both quantities \(P,Q\) of the preceding comparison lie between \(q_H\) and \(q_h\). The sign needed is \(a+c_\tau/(2c)\ge0\), or \((J^3J'')'\ge0\). For this actual birth, \(J''=k\kappa_0\cos\theta\), \(\theta'=\kappa_0=B_8(x/L_0)/.28\). The function \(\kappa_0\) increases, and \((J^3J'')'\) has the sign of \(J\kappa_0'\cos\theta+\kappa_0\sin\theta(3k\cos\theta-J\kappa_0)\). Up to the terminal station \(\theta\le (.25+.24)L_0/.28<.67\), using \(B_8\le1/2\) on the first half and \(B_8\le1\) afterwards. With \(J\le1+kv\) and \(\cos\theta\ge1-.67^2/2\), the last parenthesis is positive. Positivity and comparison from the eighth-order birth thus apply on this prefix.

Trace the **negative-speed** characteristic of \(Q\) from material coordinate zero at \(v\) back to \(u\). Its coordinate \(s_u\) lies in \([0,\ell(v)-\ell(u)]\). Its earlier domain of dependence has initial feet no farther left than \(-\ell(u)\), and no farther right than \(\ell(v)\). In particular \(\ell(u)<.037\) gives a sharper upper bound \(H_u=\kappa(-.037,t)<H\) for this earlier domain. Using the larger bound \(q_h\) for both true speeds justifies comparison on that same domain. Hence \(Q(s_u,u)\ge q_{H_u}(u)\). On the remainder of this characteristic the difference from \(q_H\) satisfies
\[
 D_-(Q-q_H)\ge -\frac{c_\tau}{2c}(Q-q_H).
\]
Indeed the term in \(P-q_H\) has its nonnegative off-diagonal coefficient, and the remaining nonlinear difference is \(a q_H c^2(Q^2-q_H^2)\ge0\). Its integral gives
\[
 \begin{split}
 P(0,v)&\ge q_H(v),\\
 Q(0,v)&\ge q_H(v)+\sqrt{c(u)/c(v)}\,[q_{H_u}(u)-q_H(u)] .
 \end{split}
\]
This improves one of the two factors in the harmonic mean \(|l|=2c^2/(1/P+1/Q)\).

The [outward-rounded calculation](../scripts/r940_enclose_the_two_different_characteristic_bounds_at_a_true_phase_of_the_sweeping_Hu_near_cylinder.js) uses \(B_8=\sum_{j=8}^{15}\binom{15}j x^j(1-x)^{15-j}\). Its angle primitive is the degree-16 Bernstein polynomial with coefficient \((j-8)_+/16\), times \(L_0/.28\). On 1480 subintervals it encloses the integral for \(J\) and both side distances. It evaluates the one-sided curvature bounds from the same phase using the denominator \(h+(k-h)e^{-6(L+\ell_*)}\), with \(\ell_*=L\) or \(.037\). The two upper travels are \(.229911592<L\) and \(.034892336<.037\). The terminal bounds are \(P>.3633337696\), \(Q>.3849313995\), giving
\[
                       R|l(0,v)|>1.01630961.
\]
The strict excess rules out an exact isometry with the specified thickness for the original metric and this specific moving near face. It supplies a directed conclusion at a different phase from the earlier numerical integration at time one half. Changing the initial meridian or physically releasing the middle-time near face changes the data in this statement.

## The changed initial shoulder with its original exponential face

For the recorded convex average of initial meridians with parameters \((.4,.065,.65)\), let \(P(v)\) be its true plane profile at transverse coordinate \(v\) from the near seam. Its induced metric is \(J^2ds^2+d\rho^2\), with \(d\rho=|P_v|\,dv\) and \(J=1-kP_x\). Keep the exponential face above and its zero initial mixed curvature. With \(L=.335\) set the phase by \(\kappa(L,t)=.76k\). The two material stations are \(v=.12\pi\) and \(u=.42v\). The actual time is \(t=.24/(.24+.76e^{6L})\).

Set \(T=P_v,A=P_{vv},B=P_{vvv}\), \(D=T\cdot T\) and \(K=\det(T,A)\). Direct differentiation gives \(J_{\rho\rho}=k T_z K/D^2\). The sign of \((J^3J_{\rho\rho})_v\) is the sign of
\[
 (-3kT_xT_z+JA_z)KD+JT_z\det(T,B)D-4JT_zK(T\cdot A).
\]
The [directed profile calculation](../scripts/r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js) evaluates the actual meridian \(.35P_0(v)+.325[P_0(v+d)+P_0(v-d)]\), with \(d=.065W\sin^2(\pi v/W),\ W=.16\pi\). It uses the exact polynomial curvature profile up to its endpoint and its constant continuation. At the seam it factors \(v^9,v^8,v^7\) from the three successive horizontal derivatives. The divided sign polynomial has a strictly positive lower endpoint throughout that first interval. Every subsequent closed cell also passes its sign test, so the cooperative comparison applies across the entire prefix. The speed is positive since each \((v\pm d)'\) is positive and the original vertical tangent component stays positive. All quoted travels include the factor \(d\rho/dv\).

With 3,200 cells the full and earlier travels are below .328655646 and .035558064. The two separate comparisons therefore use the initial curvatures at \(-.335\) and \(-.039\). They give \(P>.4822890709\), \(Q>.4894836636\) and \(R|\mathrm{II}_{\rho\rho}|>1.0087397606\). This excludes an exact thick continuation with that uncoupled exponential mid-time face even after the change of initial metric. The physical fields that already change the face at middle times admit a different boundary condition.


The same calculation imposes a quantitative cost on changing that near face while retaining \(m_0=0\). At the same time and on the same interval let the entire positive initial normal curvature differ by at most .017 from the displayed logistic profile. In the common speed bound use \(h-.017\), and in the two successive lower characteristic bounds use \(H+.017\) and \(H_u+.017\). These constants enclose every such curvature function, including nonmonotone functions. With the calculation's second argument set to 170, the two travels stay below .331917694 and .035807212, so the same nested intervals apply. The resulting \(R|\mathrm{II}_{\rho\rho}|>1.00008623\) shows that the necessary change of the near-face curvature exceeds .017 somewhere on this interval if the mixed second form remains zero. Arbitrary changes of the mixed second form remain open.

## Independent pricing of compact position controls

Fourteen fitting steps used 192 compact quadratic spatial functions at the measured metric and curvature locations on the nine-pose movie. Each has separate middle and terminal coefficients in all three world coordinates. The largest discrepancy in nine finite-difference derivative checks was below \(4.82\times10^{-9}\). On the 17-time independent sample with 101,584,860 ordered foot pairs, the registered relative spectral error was .2853755061, the focal ratio 1.1900481559, and the ordered-contact ratio 1.1647343724. At \(t=.875,s=-.4,v=.8435632074\) the curvature exceeded the peak used in the fit. All three quantities rose relative to the nine-pose parent. The nine-pose movie supplies the parent for the next field selection. [Compact controls](../scripts/r940_fit_the_actual_Hu_contact_locations_with_compact_quadratic_spatial_fields_in_both_ramps.js) · [The actual coefficients and independent contacts](../computations/20261212-hu-actual-two-shoulder-quadratic-jet-controls.json)

## Physical frame corrections checked on 33 times

At each of 17 fixed times, the nine-pose position field was allowed six separate gains on the already computed quadratic position changes and twelve compact normal quadratic jets. The supports stop before both shoulder seams. Forty steps lowered all three required upper thresholds together on the selection mesh, counting focal and ordinary contacts separately. The coefficient interpolation in time defines one continuous position movie. On an independent grid of 33 times, 19 longitudinal positions and 191 transverse positions, the largest relative metric error of the nine-pose and corrected movies was the same, .2940954831132, at the terminal point \(s=.3555555556,v=1.6078140944\). On that same grid the focal maximum fell from 1.1594570631 to 1.1475903607, and the ordinary maximum fell from 1.1472696105 to 1.1417674503. Each ordinary comparison covered 434,478,396 ordered pairs. Both contact maxima still exceed one. [Physical controls](../scripts/r940_price_both_feet_on_the_full_selection_mesh_before_accepting_each_true_Hu_shoulder_correction.js) · [All 17 physical frames and both measurements](../computations/20261212-hu-seventeen-contact-priced-moving-ramp-frames.json)

## A second material coordinate on the corrected frames

On each shoulder set \(s'=s+w_t(s,v)\), with the transverse coordinate fixed. The two displacement polynomials are independent tensor Bernstein fields, of degrees 6 and 18. The first and last longitudinal coefficient rows vanish, fixing both longitudinal endpoints. The first and last three transverse coefficient columns vanish, giving the identity two-jet at the two transverse boundaries. Integer arithmetic on the represented binary64 coefficients gives \(1+\partial_s w>3/5\) on every spatial cell and every time. Convex interpolation between the eight stored time arrays preserves the lower bound. The map therefore preserves each physical image and every geometric normal contact. Checking a different grid of 37 times, 215 meridians and 23 longitudinal sites gives a complete three-entry metric peak of .28380820170, compared with .29505629873 on the same corrected physical parent. Both peaks occur at \(t=1,s=.3636363636,v=1.5996430256\). These are finite-grid values. [Material map and exact positivity test](../scripts/r940_release_longitudinal_registration_on_both_actual_corrected_Hu_shoulders.js) · [All coefficients and both independent measurements](../computations/20261212-hu-positive-longitudinal-registration-on-the-seventeen-physical-shoulder-frames.json)
