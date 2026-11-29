# R933. Two positive material coordinates with prescribed area on the entire bridge

## 1. The two hard wings and the exact construction

Use the R925 annulus and R926 stationary grips of R930. Use the normalized original material radius x=(t−.04)/.78 on the entire free part, increasing from the extruded eccentric waist to the asymmetric bent sheet, and its original positive angle θ in radians. One full world Y(x,θ) has area density μ=|Y_x×Y_θ|>0. Its outer and inner hard data prescribe angular constants μ(i) and μ_x(i), i=0,1, because the complete two-jets there are those of the two marked hard R925 sides. The reflection produces the other physical half of the shell. First consider a positive C² density on the closed annulus. More generally the construction needs C² regularity of its partial primitives as specified below. The finite positive surrogate in §3 satisfies this regularity even on a merely piecewise smooth physical input.

Write the angular average as ⟨·⟩. Choose a positive radial m with integral A=∫₀¹⟨μ⟩dx, and with m(i)=μ(i), m′(i)=μ_x(i). The true angle-average ⟨μ(x,·)⟩ is one choice when it is C². Let C(θ)=∫₀¹μ(x,θ)dx−A, a periodic function of zero angular average. Put a=min_θ∫₀¹μ(x,θ)dx>0. For an integer k≥2 define
\[
 c_k(t)=[1-t^k-(1-t)^k]^3,\qquad
 L=\int_0^1(1-c_k)m,\qquad w=c_km/(A-L).
\]
The elementary bound 0≤1−c_k≤3[t^k+(1−t)^k] gives L≤6 max m/(k+1). Choose k with L<a. The normalized w has integral one and zero jets through order two at both endpoints. It is positive in the interior. The density n₀(t,θ)=m(t)+w(t)C(θ) has positive lower bound m(t)min(1,(a−L)/(A−L)). Let z(t,θ) be periodic with zero angular average at every t, with zero radial integral at every θ, and with zero jets through order two at both ends. Use any z for which n=n₀+z stays strictly positive. Space and material controls can change in the same trial. The two marginal identities persist exactly.

Define t=t(x,θ) by the unique strictly increasing scalar inverse
\[
 \int_0^t n(r,\theta)\,dr=\int_0^x\mu(r,\theta)\,dr .
\]
The endpoints have the same column totals. At fixed t define the second coordinate by
\[
 \alpha(t,\theta)=\theta+b(t)
 +\frac{1}{m(t)}\int_0^\theta[n(t,p)-m(t)]\,dp .
\]
Here b(0)=0, b(1)=2πl with any chosen integer l, and b′=b″=0 on the endpoints. The angular primitive is periodic with its indicated degree-one lift. At fixed θ, t_x=μ/n. At fixed t, α_θ=n/m. The chart is a global oriented diffeomorphism. Its inverse first recovers θ at fixed t, then recovers x at fixed θ. Writing Ω for the physical area form gives the exact identity
\[
 m(t)\,dt\wedge d\alpha=\Omega=\mu\,dx\wedge d\theta .
\]
On either endpoint the scalar inverse fixes t=x and t_x=1. Differentiating a second time gives t_xx=(μ_x−n_t t_x²)/n=0. The endpoint identity as a function of θ gives t_θ=t_θθ=0, and the constant endpoint ratio gives t_xθ=0. The second primitive and its first two radial derivatives agree with θ+b at both ends since the corresponding traces of n−m vanish; differentiating the period relation gives the mixed and angular traces as well. Thus modulo the specified integral lift the full two-jet at each real hard rim is the identity. These are statements about the actual Cartesian upper and lower wings after the six-jet chain rule. At each phase the entire remaining hard wings and both stationary fixed caps are attached as in R930.

The exact time action in this chart is addition of β to α; the spatial frame subsequently rotates by −β. Its infinitesimal material generator V satisfies −ι_V Ω=m(t)dt=dψ with ψ(t)=∫₀ᵗm. Both Hamiltonian equations hold for every shape for which this chart has been constructed. The construction changes the shape neither on the free annulus nor on either hard wing. The induced metric can still have angular variation and is tested separately.

## 2. Freedom, two scalar rows and one fixed target

This parametrization includes every sufficiently regular area-flattening angular action which admits a global triangular chart in this material radial direction and these two jets. Indeed fix such a chart. Its invariant positive density in (t,α) variables is m₁(t). If necessary change its radial label by the scalar positive cumulative correspondence from m₁ to m. Equal total areas and the common endpoint density and first derivative give the identity radial two-jet. Write its inverse radial graph as x(t,θ). Then n(t,θ)=μ(x(t,θ),θ)x_t(t,θ)=m(t)α_θ|t. Integrate first in t and then in θ to obtain both prescribed marginals. The angular anchor gives b. The remainder n−m−wC has both zero marginal integrals. When the two radial traces of α_θ exist, the prescribed hard two-jet of α at every boundary angle implies ∂θ(α_tt)=0 there, so the corresponding two radial traces of this remainder vanish. This argument characterizes the complete regular triangular class. There is no assumption that an arbitrary isometry gives transverse level graphs in the chosen raw coordinate.

Write G=|Z_α|²>0 and F=Z_t·Z_α for Z=Y∘(t,α)⁻¹. The entire first fundamental form has E=(m²+F²)/G. Exact angular constancy of G and F consequently suffices on the full annulus. During design one may set m=⟨μ⟩. When a candidate is selected, freeze one complete world, area representation, coordinate chart and angular rule. Freeze the two radial functions G_f(t)>0 and F_f(t), for example the actual complete spatial G,F at 27 fixed equal positive angular weights. Freeze the positive radial area m_f, and define M₂₂=G_f, M₁₂=F_f, M₁₁=(m_f²+F_f²)/G_f. This defines a single positive metric at every real t. The two-jet matching and angle-independent hard traces ensure that this frozen tensor and its first derivatives join the prescribed hard metric. Its angular weights, source shapes and coordinate coefficients stay fixed at every later refinement and at all times.

A subsequent shape can change its total area. Retain M. Put ΔA=∫₀¹⟨μ⟩−∫₀¹m_f. Choose a normalized nonnegative w₀, with zero endpoint jets through order two, and put m_q=m_f+w₀ΔA. If ΔA<0 choose w₀=c_k m_f/∫c_km_f with the lost frozen mass smaller than the new positive total. The lower-bound argument of §1 proves m_q>0. Use this m_q in the two coordinates. The physical total area exceeds the frozen one by precisely 2πΔA. Thus in the exact-density construction there is one scalar area mismatch in addition to the two physical angular fields. It is never absorbed into the frozen M.

For explicit pointwise comparisons let u=G/G_f, v=(F−GF_f/G_f)/m_f, and s=log(√det g/m_f), at the actual common radial label. In the M-orthonormal basis with second vector ∂α/√G_f and first vector (√G_f/m_f)(∂t−F_f∂α/G_f), the true Gram is
\[
 \begin{pmatrix} (e^{2s}+v^2)/u&v\\ v&u\end{pmatrix}.
\]
Its relative eigenvalues are exp(s±d), where
\[
 d=2\,\operatorname{asinh}\sqrt{\sinh^2((\log u-s)/2)
              +v^2/(4u e^s)}.
\]
This follows by taking the trace after dividing the matrix by e^s and using its unit determinant. It gives signed, well-conditioned residual components log u−s, v and s, as well as the physical off-diagonal Gram and both actual Loewner eigenvalues. Over the entire annulus β simply translates α. A whole-angle enclosure of these rows therefore covers every phase, with the same tensor M and the same corrected physical shell. The positive/negative normal balls, fixed grip, entire ambient-registration question and held-frame displacement keep the R930/R919 whole-shell checks on that same source. An annealed parameter or an approximate scalar potential cannot change this metric identity.

## 3. A finite positive density and its exact cost on the physical world

For the two positive coordinates one can use an explicitly smooth positive density ν instead of μ. In this case use ν in the column totals and first inverse and form m_q using
\(
 \Delta A_\nu=\int\langle\nu\rangle-\int m_f.
\)
Every chart formula and all endpoint two-jets remain exact for that density if ν,ν_x are angularly constant there with the prescribed values. On the actual surface
\[
 -\iota_V\Omega=(\mu/\nu)m_q(t)\,dt,\qquad
 s=\log(m_q/m_f)+\log(\mu/\nu)\big|_{x(t,\theta),\theta}.
\]
The last term uses the true physical Cartesian tangents. It is a real signed defect on the full source, even if a fit agreed at all its sample points. The physical total-area difference is 2πΔA_ν+∫(μ−ν)dx dθ. It can be integrated and enclosed separately. The actual physical three Gram components are still read directly from the six Cartesian traces.

Here is one finite construction with closed spatial and material differentiation. Choose δ>0 below both hard endpoint densities and ν=δ+h², where h is a real finite Fourier sum in θ and a piecewise polynomial in x, sharing its value and first two derivatives at every knot. Specify positive constant endpoint h=√(μ(i)−δ) and h_x=μ_x(i)/(2h(i)); the other coefficient fields are free in the interior. The squared Fourier field has a finite convolution. Its radial and angular primitives, row average, column integrals, c_k weights, and zeroth moment are integrals of known polynomials and true harmonic primitives. An interior radial Bernstein or other polynomial primitive with value and first three derivatives zero on both ends, differentiated once and multiplied by any nonzero Fourier mode, gives a free z column with both integrals exactly zero. The numerical representation and any subsequent rounding of its coefficients must be identified. A positive lower bound on ν follows from its constant floor. For n require its positive lower bound on the complete parameter square; the z=0 lower bound of §1 is directly available. With other coefficients the full positivity test may succeed or return explicit unresolved cells.

The R925 hard traces entering that construction are concrete. At x=0 the unit-speed vertical meridian and the waist angle speed D₀=.825 give μ₀=.78D₀ and μ_x=0. For the upper end write w=39(1−x) and k=∛2. The signed physical return is an ambient bend of the ordinary radial meridian with horizontal radius ρ and height H. Before the bend,
\[
 \rho=.80+.02kw+(-.02k/6+.315/k)w^2+O(w^3),\qquad
 H=1.175+O(w^3).
\]
Indeed the true return uses f=1−2w³+w⁴, z=1−w(2−w)^{1/3}, base radius .82−.02 f³z, raw vertical derivative f′/100 and positive normal offset .105. At the endpoint and through the second jet the bent plane is an exact isometric embedding of this horizontal sheet. Consequently μ₁=−.80ρ_x=.80(.78k) and μ_x(1)=−ρ_x²−.80ρ_xx with ρ_xx=2·39²(−.02k/6+.315/k). This is independent of both unequal bend amplitudes. The R925 Cartesian mode window vanishes to order three at each end, so all these data hold for every retained spatial coefficient. At a frozen endpoint ν matches the true area and its first derivative; it cannot silently inject a different hard metric.

For a true positive C² physical μ the exact branch takes ν=μ. For a C¹,¹ physical density the same conclusion holds if its two partial primitives in §1 and their required angular/radial derivatives through order two are continuous; this follows directly by implicit differentiation with n>0. The surrogate branch requires no unjustified third spatial trace from the actual C² input. Its registered six-jet and three Gram tests are computed on that actual C² world and retain μ/ν as a physical row.
