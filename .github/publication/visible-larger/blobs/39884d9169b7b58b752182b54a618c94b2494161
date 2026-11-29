# R932. Five independent nonplanar turns with exact arclength and endpoint transport on the prescribed-exit torus

Fix one frozen Run112 physical word. Work on either actual central connector, at every material angle \(q\) and phase \(\alpha\). Its upper and lower matching interfaces and the two periodic core pieces are those of R910/R922/R924. Its five turns and six intervening straight dwells use the R905/R922 exact continuous arclength primitive. This paper adds an independent physical normal direction inside each turn. The scalar length and all three endpoint position equations are preserved nonlinearly. The complete two-dimensional metric and second form still depend on the resulting surface. Their residuals enter the physical solver and the independent whole-surface measurements.

## 1. The old physical field and a missing first variation

In an oriented local orthonormal frame a turn has orthonormal directions \(A,E\) with \(n=A\times E\). Its unit tangent is \(T=\cos\phi A+\sin\phi E\). All three directions can depend on \(q,\alpha\). Let \(s\in[0,a]\) be its *physical* old arclength and let \(X_s=T\), \(X(0)=0\). Changing the free positive speed within this turn changes its clock but leaves every tangent in its plane. If the adjacent directions can vary, the normal component of any first variation of the tangent in this representation belongs to the two-dimensional span of \(\cos\phi,\sin\phi\), because the clock derivative is in the plane. A normal test function supported strictly between the endpoints, with the adjacent directions fixed, cannot in general be supplied by these changes. This statement concerns the finite five-planar-turn representation. R886, R888, R890 and R892 continue to apply with their original hypotheses.

Take a scalar lift \(b(s,q,\alpha)\) with \(b=b_s=b_{ss}=0\) at both endpoints. Then \(Y=X+bn\) has precisely the same endpoint increment. The lifted length is \(a+\Delta_i\), where
\[
\Delta_i=\int_0^a (\sqrt{1+b_s^2}-1)\,ds.
\]
The first and last actual straight dwells have lengths \(m_+,m_->0\), and exactly opposite unit directions \(T_0,-T_0\), since their local labels are \((1,0,0)\) and \((-1,0,0)\) in the same real frame. For the five turns put \(d=\tfrac12\sum_i\Delta_i\). Replace just these two lengths by \(m_+-d,m_--d\). The length loss is \(2d\), the vector loss is zero. In particular this is a hard solution of the four material equations for each *complete* fibre, even at intermediate phases. Starts of individual pieces move. All intermediate spatial starts incur the translation \(-d T_0\) in addition to the in-turn lift at corresponding old points. The initial and terminal interfaces retain their actual positions.

## 2. Polynomial arclength coordinates for the actual spatial primitive

For each turn choose Bernstein degree \(N\ge5\) and
\[
 W(v)=\alpha\sum_{j=2}^{N-3} \tanh h_j(q,\alpha)
           [B_j^N(v)-B_{j+1}^N(v)],\qquad 0\le v\le1.
\]
Each control \(h_j\) uses the full physical angular and temporal basis of the same family. The five families of new coefficients are independent for the five turns on each side. Each summand has zero integral, both its value and derivative vanish at the endpoints, and the summands are linearly independent. Multiplication by a strictly positive scalar \(\beta(q,\alpha)\) produces \(P=\beta W\). This factor is differentiated in every occurrence. Define
\[
 I(v)=\int_0^v P^2,\quad J(v)=\int_0^vP,\quad
 c=\frac{a}{1-I(1)},\quad s=c(v-I(v)),\quad
 \ell=c(v+I(v)),\quad b=2cJ(v).
\]
Run115 uses a common ambient degree ten for the new turn profiles. The four optimization levels activate respectively three, four, five and six adjacent difference functions starting at index two. Each refinement retains every previously active function exactly in this basis and adds another independent interior direction for every turn. Unused coefficients are zero. Frozen evaluation always uses the selected word and degree.

These are polynomials in \(v\) after the actual phase and angle are specified. The turn position, measured from its new start, is \(X(s(v))+b(v)n\). Its derivative in \(v\) is \(c(1-P^2)T+2cP n\), with norm \(c(1+P^2)\). Thus \(\ell\) is its true spatial arclength, \(s(1)=a\), \(J(1)=0\) and \(\Delta_i=2cI(1)\). An integral in a second, unrelated field is unnecessary. Expanding the Bernstein product with binomial coefficients and integrating each coefficient cumulatively gives both primitives. Floating coefficient operations and safeguarded root evaluation have their ordinary finite arithmetic errors. The public computation separately returns these residuals.

## 3. Strict turn and dwell estimates for every material angle and phase

Let the represented old positive Bernstein free-density coefficients on this turn be \(p_j>0\). For a positive list of length \(b\) set \(r_b=2\max(1,\lceil\log_2 b\rceil)\) and \(p_*=(\sum_jp_j^{-r_b})^{-1/r_b}\). Then \(\min_j p_j/\sqrt2\le p_*\le\min_j p_j\), because \(b^{1/r_b}\le\sqrt2\). For the R905 rational direction \(z=k t^2(3-2t)\), \(0<k=\tan(\phi_{\rm end}/2)\), one has \(\phi'=12 k t(1-t)/(1+z^2)\le3k\). With the actual positive free multiplier \(\sigma\), the old material speed is \(R\phi'+\sigma(1+z^2)p(t)\), \(R=.17\). Its curvature in old physical arclength therefore satisfies
\[
 \kappa\le (R+e)^{-1},\qquad
 e=\sigma p_* /(3k)>0,\qquad
 Q=\frac{\sqrt{e(2R+e)}}{R(R+e)}.
\]
In particular \(\kappa^2+Q^2\le R^{-2}\). This involves the complete positive turn field, including both stop clocks. For the real Bernstein coefficients \(w_j\) of \(W\), use the two positive even-power norms
\[
 U=\|(\epsilon,w_0,\ldots,w_N)\|_{r_{N+2}},\qquad
 V=\|(\epsilon,N(w_1-w_0),\ldots,N(w_N-w_{N-1}))\|_{r_{N+1}}.
\]
Here \(\epsilon>0\) is held fixed under degree elevation, including in the derivative norm. Convexity gives \(|W|\le U,\ |W'|\le V\). Each norm is at most \(\sqrt2\) times the maximum absolute entry of the respective list. Put \(m_*=(m_+^{-1}+m_-^{-1})^{-1}\), \(L=\) actual whole central length. Use the smooth scalar
\[
 \beta=\big[1+16U^2+U^2(3L+m_*)/m_*+16V^2/(aQ)^2\big]^{-1/2}.
\]
It is strictly positive throughout the actual R922 domain. The inequalities \(|P|<1/4,\ I_i(1)<m_* /(3L+m_*),\ |P'|<a Q/4\) follow, including at \(W=0\). Summing the true costs gives
\[
 d=\sum_i a_i\frac{I_i(1)}{1-I_i(1)}
 < \frac{m_*}{3L}\sum_i a_i\le m_*/3.
\]
Each actual endpoint dwell consequently retains more than two thirds of its own original length. The four R922 anchor masses have two other unchanged dwells, so the same four-direction scatter argument gives a positive lower covariance bound with at least two thirds of the previous *dwell bound*. Full covariance itself changes and is measured again. These inequalities apply to every represented \(q,\alpha\), without substituting the smallest sampled dwell for the function \(m_*(q,\alpha)\).

Write \(u=(1-P^2)/(1+P^2),\, w=2P/(1+P^2)\). The new physical tangent is \(uT+wn\). At unit lifted arclength its derivative is
\[
 u^2 X_{ss}+\frac{2P'}{c(1+P^2)^2}(-wT+un).
\]
The two summands are orthogonal. Since \(c\ge a\), its squared norm is at most \(\kappa^2+Q^2/4<R^{-2}\). This is a transverse space-curve estimate. The angular curvatures, mixed second form, ordered normal chords and global normal radius require the complete two-dimensional field and its real global geometry. The Run112 central sector and diameter estimates for planar rays do not transfer unchanged to nonplanar lifted interiors.


### Degree changes and fixed-field evaluation

A Bernstein degree elevation forms convex combinations of adjacent coefficients. The differentiated control list of the elevated polynomial is the degree elevation of the old differentiated list, since both are the unique Bernstein coefficients, at that degree, of the same derivative. Thus the largest absolute controls of \(W,W'\) cannot grow under elevation, and the least positive coefficient of the same \(p\) cannot fall. The three bounds above give a lower bound on the resulting \(\beta\) that does not approach zero with the number of entries when the physical polynomials and all other geometric data are held fixed. In detail use \(U\le\sqrt2\max(\epsilon,\|w\|_\infty)\), \(V\le\sqrt2\max(\epsilon,\|N\Delta w\|_\infty)\) from the original lists, and \(e\ge\sigma\min p_j/(3\sqrt2 k)\). The function \(Q=\sqrt{R^{-2}-(R+e)^{-2}}\) increases with \(e\), so insertion into the denominator of \(\beta\) gives the asserted uniform positive lower bound.

The smooth norm is a coefficient-based majorant. Its value under a different encoding need not be identical. A fixed physical word stores its defining coefficients and degrees and uses the resulting same \(\beta,c,P\) whenever a finer sampling, quadrature or polynomial evaluation is requested. Rebuilding \(\beta\) from another parametrization is a different physical map and must use its own measured initial metric. The Run115 shape space adds independent normal fields on the five distinct interiors and original angular/temporal refinement degrees. Smooth scaling does not create another shape direction. In machine arithmetic, scaling each norm by a nonzero real reference prevents overflow. These homogeneous expressions are independent of the chosen reference, including in their actual first and second derivatives.

## 4. Moving joins and actual Cartesian derivatives

The true material coordinate within each successive turn or dwell is its total label \(l\) minus the *new* prefix length \(L_i(q,\alpha)\). The prefix always includes both the first shortened dwell and all earlier lifted lengths. In a turn solve \(H(v,q,\alpha)=c(v+I(v))=l-L_i\); \(H_v=c(1+P^2)>0\). For example, holding \(l,\alpha\) fixed,
\[
 v_q=(-L_{i,q}-H_q)/H_v,\quad
 v_{qq}=(-L_{i,qq}-H_{qq}-2H_{vq}v_q-H_{vv}v_q^2)/H_v .
\]
The derivatives for phase and parameter directions follow from the same equation. Read the old position at \(s=c(v-I(v))\) by its own positive arclength inverse. All positions and their \(q\)-derivatives use this single composition. The six Cartesian entries in physical coordinates are \(F,F_l,F_q,F_{ll},F_{lq},F_{qq}\); in particular \(F_{ll}\) is the full two-term formula in §3. The frame and \(n(q,\alpha)\) are differentiated along with the same word and the prefixes. Unit transverse speed holds for every point of every lifted turn.

At a moving interface the two branches have the same spatial trace as functions of \((q,\alpha)\), the same \(F_l\) trace and the same \(F_{ll}=0\). Indeed \(P=P'=0\) at both ends and the old stop clocks have zero curvature there. The neighboring dwell is straight. Differentiating the common trace along the moving interface \(l=L_i\) gives equal \(F_q+F_l L_{i,q}\), hence equal \(F_q\). Differentiating the common first transverse derivative gives equal \(F_{lq}+F_{ll}L_{i,q}\). Finally the second derivative of the common position trace is \(F_{qq}+2F_{lq}L_{i,q}+F_{ll}L_{i,q}^2+F_l L_{i,qq}\). Therefore all six entries agree; the identical argument applies to \(\alpha\) and mixed parameter derivatives of the surface wherever needed for a \(C^2\) family. The prescribed outside collars are untouched and receive precisely the original terminal positions, tangents, zero central transverse second derivative and complete marked angular traces. If one of the old optional interior dwells has zero length, its length is nonnegative and \(C^2\); the two adjacent turns still meet with a common position and first two transverse derivatives. Equivalently pass to the limit through the same smooth prefix expressions, with no division by that interior dwell.

At \(\alpha=0\), \(P\) and all its material angular derivatives vanish identically, \(d=0\), and the entire field at zero phase agrees pointwise with the original field of **the same old coefficients**. Refining or refitting old coefficients may still change the physical reference. Every returned phase uses its own frozen word and its true \(F_0\). At zero new coefficients (all phases), turning on a compact lift gives \(d'=0\), \(\delta F=b_1 n\), with zero endpoint trace and a genuine interior normal displacement. In a turn
\[
 \delta g_{lq}=(b_1)_l\, n\cdot F_q+b_1F_l\cdot n_q,\qquad
 \delta g_{qq}=2(b_1)_q\,n\cdot F_q+2b_1F_q\cdot n_q .
\]
If these coefficients vanish at an individual point the corresponding linear response there can vanish. This result supplies independent subarc directions. It does not prove a submersion or a small finite residual in the whole torus.

## 5. Physical and numerical scope

The public implementation retains the original material, moving-longitude and warped-longitude families, original 18 stages and each original three-level frozen evaluation, 69-phase whole-surface test and seven closed meshes. It augments the original physical word and optimizes all coefficients, with independent zero-phase anchoring built into the new lift. Both sides use the full unprojected Cartesian position for the angular/mixed Gram, principal curvatures, signed flow, full-width transport and inverse normal chord. Differentiating \(\beta,a,m_\pm,c,P\), both inverses and both appropriate prefixes is part of the physical derivative. An angular derivative of a parameter-word direction \(h(q)\) includes \(h,h_q,h_{qq}\); the transpose reverses all three contributions. The public finite-difference and adjoint comparisons use the same stored word. Independently returned interpolation, matrix conditioning, Gram components, location, actual accepted optimization steps and angular normal-curvature terms decide how much of the earlier central residual remains.

The exact four-moment construction, arclength and transverse curvature reserve are supplied on the full strict domain. A final full metric, same-input arbitrarily accurate continuation, entire normal tube and macroscopic shape separation are not claimed by the transverse calculation. The ledger may record failure at an individual physical stage or entire closed-surface test.
