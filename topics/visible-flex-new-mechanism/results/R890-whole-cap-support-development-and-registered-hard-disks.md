# R890. Full-cap development from a variable physical support, with a single signed curvature source and exact hard-disk registration

## 1. A shape variable on the entire closed shell

Keep the actual central oval, both cylinder ends, both marked disks, the material phase interval [0,π] and all geometric constants of R888. Its true horizontal normal is denoted by n=(cosθ,sinθ), with v=(-sinθ,cosθ). On the upper base cap above the cylinder use a real support H(t,θ), 0≤t≤T, and write its base position as ((Hn+Hθv),h+t). Reflect the upper cap to obtain the lower one. Keep the terminal fractional-power trim and the initial two physical jets. Changes of H in the interior move real supporting planes. They are allowed to include every angular parity. The original R888 world is one starting point. Its short oblique curve precludes making it exactly isometric by changing its marks alone.

At a fixed base angle the outward parallel at distance r has physical height Z=h+t−r H_t/(1+H_t²)^{1/2}. Where H_tt≤M and rM<1, Z_t≥1−rM>0. Its horizontal normal angle at fixed physical height is again θ. The physical support and its first two derivatives at that height satisfy
\[
 \widehat H=H+r(1+H_t^2)^{-1/2},\quad
 \widehat H_Z=H_t,\quad \widehat H_\theta|_Z=H_\theta,\quad
 \widehat H_{ZZ}=H_{tt}/Z_t,
\]
\[
 \widehat H+\widehat H_{\theta\theta}|_Z
 =H+H_{\theta\theta}+r(1+H_t^2)^{-1/2}
 +\frac{r H_{t\theta}^2}{(1+H_t^2)^{3/2} Z_t}.
\]
These follow by implicit differentiation of Z, including its angular derivative. In particular even on a parallel cap the base height need not be a material or physical horizontal latitude.

Use an increasing parameter u∈[0,1] with t=t(u). At the hard disk take T−t proportional to (1−u)^3 times a positive smooth function. The endpoint formulas of R888 give a regular horizontal coordinate, a positive last radial derivative of the horizontal radius in the variable 1−u and a height Z=Z_*−O((1−u)^3). For H read hereafter in (u,θ), put
\[
 a=t_u,\quad w=H_u,\quad L=(a^2+w^2)^{1/2},\quad
 \cos b=a/L,\quad p=\sin b=w/L,\quad \rho=H+H_{\theta\theta}.
\]
At the stop a=a_u=0, w<0, b=−π/2. The physical position Y=((H+r cos b)n+Hθv,h+t−rp) is regular on the closed chart. Set
\[
 e_1=(p n,\cos b),\quad e_2=(v,0),\quad
 \omega^1=L\,du-r\,db,\quad
 \omega^2=w_\theta\,du+(\rho+r\cos b)\,d\theta .
 \tag{1}
\]
Then dY=e₁ω¹+e₂ω², and de₁·e₂=p dθ. Write μ=(ω¹∧ω²)_{uθ}>0 and V=|Y_u|. On the regular cap its Gauss curvature satisfies K_Y μ=−p_u. This follows directly from d(p dθ) or by taking the signed normal Jacobian. In particular at every angle \(\int_0^1 K_Y\mu\,du=1\). This is a separate necessary integral for each true supporting direction. Formulas (1) avoid any division by the vanishing t_u at the last circle. The unsigned base graph's unbounded derivative H_t is never needed at the stop.

## 2. Complete development onto one target

Choose a material length ℓ>0 and one positive radial radius D(S) for 0≤S≤ℓ in the metric dS²+D²dΦ². Prescribe D(0)=D₀, D′(0)=D″(0)=0, D(ℓ)=.30, D′(ℓ)=−1, D″(ℓ)=0. For general trials use an explicitly chosen positive smooth extension on the entire interval reached by the following ODE. Retain its identity with every error table. In design both ℓ and interior coefficients of D may change. At selection freeze the full function and ℓ before refinement or taking a family. Put K_*=-D″/D. For each fixed θ develop the whole physical normal-angle meridian by three ordinary differential equations. Define the rotated forms
\[
 B=\cos\chi\,\omega^1+\sin\chi\,\omega^2,\qquad
 C=-\sin\chi\,\omega^1+\cos\chi\,\omega^2.
\]
Integrate from u=0 to the disk,
\[
 S_u=B_u,\qquad \Phi_u=C_u/D(S),\qquad \chi_u=D'(S)\Phi_u .
 \tag{2}
\]
Subscripts on a one-form designate its components. Initial data are S=χ=0 and Φ=φΓ(θ), the *actual* increasing arclength mark of the hard oval, with its unwrapped period 2π. Thus these are directional initial problems in a prescribed physical chart, including when K changes sign. They exist over the whole cap if V is integrable uniformly, D stays bounded away from zero and the extension is regular on |S|≤supθ∫V: indeed |S_u|≤V, |Φ_u|≤V/min D and |χ_u|≤V sup|D′/D| there. Ordinary variational equations give the needed angular and parameter derivatives on the complete interval with the regularity of the coefficients; use smooth, finite segments with shared derivatives, and the actual regular terminal graph. Periodicity follows by uniqueness for every θ, modulo the one winding of Φ. None of these assertions uses a curvature bound small enough for a local Cauchy continuation.

For a trial record the three angular defects
\[
 E=S_\theta-B_\theta,\quad F=D\Phi_\theta-C_\theta,\quad
 G=\chi_\theta+p-D'\Phi_\theta .
\]
All vanish on the starting circle because D₀φΓ′=ρΓ and p=D′=0. The full error transfer is
\[
 \begin{split}
 E_u&=D'\Phi_u F+G C_u,\\
 F_u&=-D'\Phi_u E-G B_u,\\
 G_u&=g+K_*(B_u F-C_u E),\qquad
 g=p_u+K_*(S)\mu .
 \end{split}                                                    \tag{3}
\]
Indeed dB=(dχ+p dθ)∧C, dC=−(dχ+p dθ)∧B. Differentiate dS−B, D dΦ−C and dχ+p dθ−D′dΦ, whose du components are exactly zero. In particular all three equations arise from this same section support and the same material development. The determinant of the two rotated forms is μ at every point.

If |K_*|≤k² on the actually reached range, put \(l(v,u)=\int_v^u V(t,\theta)\,dt\). From skew cancellation in the first two equations, X=(E²+F²)^{1/2} satisfies \(X_u\le V|G|\) in the upper derivative sense and \((|G|)_u\le |g|+k² VX\). The positive Volterra comparison matrix has identical constant eigendirections at all times. Iterating its nonnegative kernel, or exponentiating in l, gives
\[
 X(u,\theta)\le\int_0^u {\sinh(k l(v,u))\over k}|g(v,\theta)|\,dv,\qquad
 |G(u,\theta)|\le\int_0^u\cosh(k l(v,u))|g(v,\theta)|\,dv .    \tag{4}
\]
At k=0 the first kernel is l. The true relative norm of dθ for the physical metric is V/μ. Consequently the two covectors dS,DdΦ differ from the rotated orthonormal coframe by an operator of norm at most \(X V/\mu\) in physical units. These estimates allow all signs of curvature, include both endpoints and retain the angular distribution of any measured error. The ideal equation g=0 propagates *all three* intrinsic equalities across every physical latitude. The hard circular end conditions remain genuine. In particular \(\int K_*(S)\mu\,du=1\) at every θ is necessary and is weaker than the local equation.

## 3. Exact endpoints on approximate caps and the whole-domain bound

For the top disk use the hard planar functions \(S_d=\ell+.30-|Y_{xy}|\), \(\Phi_d=\arg(Y_{xy})\) on its actual rim patch. The argument has the continuous lift with the chosen yaw and one full turn. Only the endpoint value and two u derivatives are needed. If the ideal g vanishes and the developed rim has S=ℓ and Φ=θ with positive material orientation, the developed map is a local isometry there. Its differential maps the outward radial direction to the inward planar radius, by orientation and the two equal induced boundary speeds. In the physical horizontal coordinates the metric at the disk agrees through first order with the Euclidean metric, since the physical height has zero gradient and Hessian. The target has D′=−1, and agrees through first order with the polar disk metric. The connection transformation law then identifies all second derivatives of the developed coordinates with those of the two disk functions. The cap joins pointwise to the marked disk. At the cylinder the initial conditions and the actual cylinder two-jet in (1) similarly reproduce the complete join.

For each imperfect trial enforce these hard conditions before measuring a material world. Let h_j(u), j=0,1,2 be the degree-five cardinal Hermite functions with zero two-jet at 0 and kth derivative at 1 equal to δ_jk for 0≤k≤2. Add
\[
 e(u,\theta)=\sum_{j=0}^2 h_j(u)\partial_u^j(S_d-S)(1,\theta),\qquad
 f(u,\theta)=\sum_{j=0}^2 h_j(u)\partial_u^j(\Phi_d-\Phi)(1,\theta).
\]
The lift of the angular difference is periodic including its possibly nonzero uniform yaw. Save all six signed endpoint functions. Set S_c=S+e, Φ_c=Φ+f. At the first rim use true cylindrical matching, at the last the corrected two-jets now agree by construction. Mixed and pure angular traces follow from differentiating the endpoint functions; this requires genuine corresponding angular regularity. Their norms and the correction itself are part of the test.

Write \(\|df\|_h=|(\omega^1,\omega^2)^{-T}(f_u,f_\theta)^T|\) using the two-by-two coframe with rows ω¹,ω². A computable full-cap upper bound on the distortion of the corrected coframe is
\[
 b={XV\over\mu}+\|de\|_h+D(S_c)\|df\|_h+
       |D(S_c)-D(S)|\,\|d\Phi\|_h .                             \tag{5}
\]
The lengths are taken in the actual physical first form, and D is evaluated at the indicated scalar arguments. A strict uniform b<1 implies an orientation-preserving nonsingular Jacobian by continuity from the initial circle. The compact material map with both boundary values is then a proper local diffeomorphism of closed annuli: S_c has no interior extremum, its range lies in [0,ℓ], and the inward directions match along both rims. Its degree is one at the first boundary. It therefore has a single-valued inverse, a complete one-to-one material chart and no missing latitudes. The same conclusion follows from a directly verified positive Jacobian and the same true degree/boundary data, even if (5) is pessimistic. Singular values of the coframe relative to the physical metric lie in [1−b,1+b]. Inverting yields the actual normalized full three-Gram error at every fixed material label bounded by (1−b)^{-2}−1. A solution to (2)–(3) with zero signed source and zero endpoint corrections yields an exact isometry for the full closed shell as soon as the physical tests below hold. A finite ODE table with finite parameter differentiation supplies numerical measurements only until its own residuals, interpolation and full-domain errors are controlled. These conditions do not assert that such a zero has been found.

## 4. Full-space constraints and couplings

These sufficient inequalities select an explicitly testable region of genuine physical support changes. They apply to the original R888 shape with strict margin. They can also be replaced by direct all-pair testing of an individual changed cap.

* Preserve both endpoint shapes, the uniform cylinder, the reflected bottom cap and the complete stationary markings. Require \(H+H_{\theta\theta}>0\) and \(H_{tt}\le5.35\) at every real base height, using analytically regularized inequalities on the trim. The actual one-sided global support argument of R888 (including its planar disks) gives exterior base reach at least 1/5.35. The outer parallel has interior rolling radius .105 and exterior radius at least \(1/5.35-.105>.081\).
* For an upper physical lateral point whose true Z is at least 1.1175 require \(H+r\cos b>.183\). Its distance to every possible rotate of every marked patch of radius .020 is greater than .163. All lower Z have vertical margin greater than .162 from these same marks. The marked planar graph, both horizontal fillings, lower reflection and opposite-end pairs retain their two signs and both orders. Thus the complete continuously phased shell has reach at least .081. Its membership here follows from scalar support, height and curvature bounds on the full changed surface, without substituting a circular sample of a rotating fixed mark.
* Require every horizontal section support maximum and height together to bound its base norm by 1.242. Equivalently \((\max_\theta H)^2+(h+t)^2<1.242^2\) for this solid (the maximum support is the largest distance from the origin). The resulting physical diameter is at most 2.694. The .60 held diameter and the whole .081 normal tube meet their required fractions. Preserve \(H(t,\pi)+r\le.469\) on the whole cap. For every upper-cap physical point \(Z\ge h\) since \(H_t\le5.35t\) if positive. With witness (.885,0,0), the phase-π caps then have distance bounded below by \(\sqrt{(.885-.469)^2+.735^2}>.84\). The cylinder still gives .84, the two fixed fillings and the markings are farther away. Thus the actual unaligned endpoint Hausdorff motion is at least .84. Preserve the four distinct marked singularities and use smooth perturbations elsewhere as in R888. This verifies noncongruence and pointwise fixing of an open hard grip. The rigidly registered motion remains small for this family.

Write F(S,Φ)=Y(u,θ) using the corrected inverse and the actual world support. On the active cylinder and both caps the family is \(F_\alpha(S,\Phi)=R_z(\alpha)F(S,\Phi-\alpha)\) for every α∈[0,π]. The material points on the two marked disks remain fixed individually with the exact same gluing jets. If (3) and the endpoint tests are solved for one frozen D and ℓ, the pullbacks for every phase agree with that single metric. A changed complete support constitutes a new world input; a new finite Cauchy or Fourier representation and new angular probes have their own scientific charge. All natural R888 results remain associated with their original representation.

The intended global residual is the signed scalar g on the entire two-dimensional material strip together with all endpoint functions, true corrected Gram, full reach/diameter tests and the signed path/height readouts. The design variables of the support, the single function D and ℓ affect the complete development and its terminal corrections. In particular an oblique path through the old cap places a genuine constraint on real shape variables. Development of physical normal-angle lines, an exact scalar integrability defect, two-jet disk corrections and the full-radius inequality (4) concern this variable-world problem. They do not presuppose that the physically different R888 starting world already solves it.
