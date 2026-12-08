# R1433. A full common-metric mixed patch with four cylindrical exits

**Scope.** One exact metric and one embedded spatial family on the entire material square, for every z∈[.01,100]. The retained hard strip agrees with [R1431](R1431-a-complete-mixed-curvature-flexible-graph.md). The closed complement, its own initial diameter and full normal tube remain required.

The following evolution changes the complete metric along with the material surface, once and for the entire deformation interval. Its shape parameter \(z\) ranges over \([.01,100]\). Let \(h=h(u)\), \(k=k(v)\) be real functions of either sign; the formulas allow either or both to vanish on an open set. For two positive unknowns \(r,s\), require
\[
 r_v=(hk\sqrt{s/r})_u,\qquad s_u=(hk\sqrt{r/s})_v.
 \tag{1}
\]
Take primitives \(dU=r\,du+hk\sqrt{s/r}\,dv,\ dV=hk\sqrt{r/s}\,du+s\,dv,\ dX=h^2du,\ dY=k^2dv\). With \(\mathcal B=2rz-z^2h^2-k^2r/s>0\), set
\[
 F_z=(U-zX,\ V-z^{-1}Y,\ Z_z),\qquad
 dZ_z=\sqrt{\mathcal B}\left(h\,du-z^{-1}k\sqrt{s/r}\,dv\right).
 \tag{2}
\]
All three rows are exact on a simply connected material chart. For \(hk\ne0\), change to \(X,Y\) and set \(p=r/h^2,\ q=(h/k)\sqrt{s/r}\). Equation (1) becomes \(p_Y=q_X,\ (pq^2)_X=(1/q)_Y\). The last one-form is locally up to its continuous overall sign \(\sqrt{2pz-z^2-q^{-2}}(dX-q\,dY/z)\). Differentiation and substitution of these two equations show it is closed: comparing coefficients of \(z\) gives \(p_Y=q_X\), and the constant term gives \(q_Y=-q^4p_X-2pq^3q_X\). On an open \(h=0\) region, (1) gives \(r_v=s_u=0\), and (2) separates into two single-variable rows. The open \(k=0\) case is the other coordinate version. At all remaining zero-set boundaries use continuity and \(\mathcal B>0\). These arguments give the actual three rows simultaneously, and their scalar products are \(r^2,0,s^2\), independent of \(z\). On \(h=0\), (2) is an ordinary cylinder extruded parallel to the first physical axis, with \(r(u)\,du\) its longitudinal arclength element. On \(h=k=0\) all states are planar, with the same coordinate differentials.

**A global rectangle of classical evolution.** The following explicit data give a single \(r,s\) on the *whole* square \([-3.5,3.5]^2\). The subrectangle \(|u|\le3\pi/4,\ |v|\le.1\) agrees on a neighborhood with the R1431 mixed family. For \(e=1/4\) define an increasing \(C^5\) rounded positive part: match \(t_+=\max(0,t)\) on \(|t|\ge e\). On \((-e,e)\) give it derivative \(I_{(t+e)/(2e)}(5,5)\), the normalized integral of \(630 y^4(1-y)^4\), and integrate from value zero at \(-e\). Symmetry gives the matching value \(e\) at \(e\). Define the odd \(4\pi\)-periodic function \(H(w)\) by using \(\sqrt2\sin w\) for \(0\le w\le\pi/2\), the rounded positive part of \(\sin w\) times \(\sqrt2\) up to \(3\pi/2\), then zero to \(2\pi\); reflect oddly. Put \(h=-H,\ k=H\). Then \(|h|,|h'|,|k|,|k'|\le\sqrt2\), \(|h''|,|k''|<9\): the scaled beta density is at most \(630/(256\cdot2e)<4.93\). Both functions vanish on open neighborhoods of the corresponding exits \(|u|=3.5,|v|=3.5\). On \(\tau=u+v=0\) give \(r=s=L-h'k'\), \(L=220\).

For the regular characteristic variables set \(R=r(1+\sqrt{1-h^2k^2/(rs)})\), \(S=s(1+\sqrt{1-h^2k^2/(rs)})\). Then \(r=R(1+e_0)/2,\ s=S(1+e_0)/2,\ e_0=h^2k^2/(RS)\). Substitution in (1) gives
\[
 R_v+bR_u=2h'k\sqrt{S/R},\quad S_u+dS_v=2hk'\sqrt{R/S},\qquad
 b={hk\sqrt S\over R^{3/2}},\quad d={hk\sqrt R\over S^{3/2}}.
 \tag{3}
\]
One can also verify on \(hk\ne0\) using \(\alpha=k^2/S,\ \beta=R/h^2\); the two equations are \(\alpha_Y+(q/\alpha)\alpha_X=\beta_Y+(q/\beta)\beta_X=0\). All coefficients in (3) extend regularly through the axes.

Here are finite-time bounds furnishing the classical solution over the claimed square. Use \(\xi=u-v\) periodic of length \(8\pi\), and \(w=\log(R/(2L)), y=\log(S/(2L))\). The two diagonal speeds on the right of \(w_\tau=v_1w_\xi+f_1,\ y_\tau=v_2y_\xi+f_2\) are \(v_1=(1-b)/(1+b)\) and \(v_2=-(1-d)/(1+d)\). The first forcing is \(f_1=h'k\,e^{(y-3w)/2}/[L(1+b)]\), with \(f_2=hk'e^{(w-3y)/2}/[L(1+d)]\). Under \(|w|,|y|\le.13\), \(e^{.26}<1.30,\ |b|,|d|<.006,\ |f_i|<.012\). At time zero the log values have modulus \(<.010\) since \(218\le r=s\le222\), giving \(.010+7.2\cdot.012<.13\) along the characteristics. These speeds are real, separated, and their absolute values are below \(1.013\).

For clarity the first derivative also stays bounded. Under the same zeroth-order bound, using a subscript \(\xi,0\) for explicit differentiation with \(w,y\) held fixed,
\[
 |v_{i,\xi,0}|<.0121,\quad \|\partial_{w,y}v_i\|_1<.0244,\quad
 |f_{i,\xi,0}|<.045,\quad \|\partial_{w,y}f_i\|_1<.0243.
\]
For example \(|(hk)_{\xi,0}|\le2,\ |(h'k)_{\xi,0}|,|(hk')_{\xi,0}|\le(9\sqrt2+2)/2\), and differentiating \(e^{(y-3w)/2}\) contributes at most twice its value in the indicated \(\ell^1\) norm. The initial maximum log derivative is \(<.061\): differentiate \(L-h'k'\) with \(|(h'k')_{\xi,0}|\le9\sqrt2\), then the factor \((1+\sqrt{1-(hk/r)^2})/2\), at \(r\ge218\). For \(M=\max(|w_\xi|,|y_\xi|)\), differentiated transport and characteristics give the comparison
\[
 M(t)\le .061+\int_0^{|t|}(.045+.037M+.0244M^2)\,ds.
\]
In the bootstrap \(M\le1\), the right hand side is at most \(.061+7.2(.045+.037+.0244)<.83\). The smooth diagonal first-order Cauchy theorem (or the characteristic successive approximation) and its continuation criterion therefore give a classical solution for both signs of \(\tau\) up to \(7.2\). To recall the criterion, bounded below and separated characteristic coordinate speeds allow the local characteristic maps to be solved by Picard iteration for Lipschitz fields; their Jacobians solve scalar first-order linear equations with coefficients bounded when \(M\) is bounded. Differentiating again gives linear estimates for each available higher derivative once the first derivative is bounded, so the positive uniform time bound extends the classical solution. In particular there is ample regularity for \(C^2\) spatial embeddings. On this slab \(r,s\ge L e^{-.13}>193,\ r/s<e^{.26}<1.30\). For every \(z\in[.01,100]\), concavity in the needed scalar (or convexity of \(zh^2+z^{-1}k^2r/s\)) gives \(\mathcal B/z=2r-zh^2-z^{-1}k^2r/s>125\); it suffices to test the two endpoints.

The exact original solution has \(h=-\sqrt2\sin u,\ k=\sqrt2\sin v,\ r=s=L+2\cos u\cos v\). In the backward domain of dependence of the retained rectangle each intermediate material coordinate has absolute value at most
\[
 \max(|u|,|v|)+.0065\,|\tau|<2.38.
\]
Indeed the two families have \(\xi\)-speeds bounded by \(1.013\), so in physical \(u,v\) each speed lies between \(-.0065\) and \(1.0065\) for decreasing or increasing time with the corresponding sign. On \(\tau=0\) the extremes between the two feet are \(-v\) and \(u\) up to this margin. Throughout that interval, both modified axes coincide with sine since \(\pi-\arcsin(1/4)>2.88\), and the initial data are the original ones. Uniqueness at finite propagation speed proves equality on an open neighborhood of the specified rectangle. The position constants in (2) can thus match at one material point for each \(z\), giving equality of the actual placements and all hard jets. The four exterior edges of the square have genuine open cylindrical collars, and the four corners genuine open planar neighborhoods. The entire signed region and those collars use one common metric for all parameters.

**Spatial injectivity on the entire square.** Repeat the same zeroth-order bootstrap with \(|w|,|y|\le.10\): now \(e^{.20}<1.222,\ |b|,|d|<.00556,\ |f_i|<.01118\). Thus \(|w|,|y|<.010+7.2(.01118)<.091\), yielding \(r,s>220e^{-.091}>200.8,\ r/s,s/r<1.20\). The diagonal entries of the horizontal derivative in (2) are \(r-zh^2,\ s-k^2/z>0\). Its determinant is \(rs[1-zh^2/r-k^2/(zs)]>rs(1-200.02/200.8)>150\), because \(z+1/z\le100.01\). Passing to the symmetric part subtracts only \((hk)^2(\sqrt{s/r}-\sqrt{r/s})^2/4<.04\) from this determinant. Hence the horizontal Jacobian has positive definite symmetric part throughout the square. Integrating along material line segments gives global injectivity throughout the full parameter interval. The corners may be rounded inside their open flat neighborhoods. The combined four-side piece has a true common metric and consists of embedded graphs; the required closed complement, its own diameter budget and full tubular inequalities remain separate.

**Cold computation.** `mixed_whole_cylinder_transition.js` uses these literal coefficients and the regular characteristic equations. For three fixed parameter values it integrates actual \(F_\tau\); their independently differentiated evolution and the exact initial derivative give the spatial Gram audit. Initial position is determined by integrating the prescribed one-form along \(\tau=0\); its additive constant has no effect on the audit. Every station in the region \(0\le\tau\le7.04,\ |u|,|v|\le3.5\) is tested; the other half follows by simultaneous material sign reflection. At \(256,512,1024,2048\) periodic stations the largest measured relative Gram errors for \(z=.01\) and \(100\) are respectively \(8.3348\,10^{-5},5.8221\,10^{-6},3.7496\,10^{-7},2.3681\,10^{-8}\). The medium state \(z=1\) gives \(1.8618\,10^{-6},1.2765\,10^{-7},8.2173\,10^{-9},5.1974\,10^{-10}\). The finest physical field curvature at the two extremes is about .006214, and all samples had \(\mathcal B/z>239.44\); sampled curvature is computed from the recovered orthonormal forms and their actual field derivatives, not from an independently interpolated Cartesian second jet. These measured values are distinct from the analytic whole-slab bounds and do not certify a common-metric closed sphere.

## Exact two-state moment balance on this same piece

Write Δ=S₁−S₀ in the common metric, using S=dN. On each side the common material unit outward conormal has spatial representative U=±e_x or ±e_y, constant in space and time. In its conormal/tangent frame the shape entries are ℓ=m=0 and n is the signed curvature of the planar side curve. Its endpoint tangents agree and its positive horizontal tangent component prevents a full turn, so ∫side n_i dℓ=0 and ∫side Δn dℓ=0.

The Codazzi identities from [R1427](R1427-finite-area-curvature-change-and-endpoint-moment-identities.md) give div(cofΔ)=0 and cofΔ:S₀=−detΔ, cofΔ:S₁=detΔ. The boundary flux for each Cartesian component F_i is Δn U, whose integral is zero on every side. Therefore ∫Σ N_i detΔ dA=0 separately for i=0,1. For f_i=|F_i−o_i|²/2 the flux is Δn(F_i−o_i)·U. The second factor is constant on its planar side, so this also integrates to zero, for arbitrary independent centers o_i.

The remaining trace integral vanishes along the actual bending. For its time derivative let d(dot F)=Ω×dF and dot N=Ω×N. In a positive orthonormal frame, differentiating S=dN cancels the common rigid rotation and gives
$$
\operatorname{tr}(\dot S)\,dA
 =(\Omega_1\cdot F_2-\Omega_2\cdot F_1)\,dA
 =d(\Omega\cdot dF).
$$
Since U is fixed in time on each side, Ω×U=0 there; Ω is parallel to U and Ω·dF vanishes along that side. Stokes and time integration give ∫Σ trΔ dA=0. The two scalar flux identities then yield
$$
\int_\Sigma \sigma_0\det\Delta\,dA
 =\int_\Sigma \sigma_1\det\Delta\,dA=0 .
$$
Thus all R1427 centered scalar, normal-vector and trace conditions hold exactly for every two times on this one connected mixed patch. They are necessary conditions and do not fill its boundary. Gauss–Bonnet gives ∫ΣK dA=0: the four cylindrical sides are geodesics and the exterior corner angles are π/2.

## Independent root completion

The root independently checked the regular diagonalization, all displayed characteristic bounds, the first-derivative continuation bootstrap, finite propagation, the full horizontal injectivity argument and the boundary-flux proof. It also executed the entire original256/512/1024/2048 cold budget, with156/312/624/1248 time steps and all3 states, without reducing or stopping any level. The last level inspected708401 material/time stations; its extreme-state Gram maximum was2.368037632649589e−8, middle-state maximum5.197393626588109e−10, and retained-core metric difference3.392247815980909e−9. Total execution took82779ms. The code's Cfield is a finite recovered-frame diagnostic; it is not a continuous spatial tube bound or a substitute for the actual closed complement.


## A closed continuation must leave the global horizontal pencil

Suppose a connected closed C² material surface admits one exact common metric and a strong-C² continuous family
$$
F_z=(U-zX,\ V-z^{-1}Y,\ H_z),\qquad 0<z\in J,
$$
where J is a nondegenerate interval and U,V,X,Y are globally defined C² functions independent of z. This entire family is necessarily a family of translations.

Indeed in any local g-orthonormal frame put a=dU−z dX and b=dV−z^(-1)dY. The omitted vertical row gives I−a⊗a−b⊗b=dH_z⊗dH_z, so
$$
0=1-|a|^2-|b|^2+|a\wedge b|^2.
$$
This Laurent polynomial vanishes on an interval. Its z² and z^(-2) coefficients give
$$
|dX\wedge dV|^2=|dX|^2,\qquad
|dU\wedge dY|^2=|dY|^2.
$$
If X were nonconstant, the C² Sard theorem supplies a nonempty regular compact level. A connected component is a closed curve; for either unit tangent T along it the first identity implies |dV(T)|=1. This continuous derivative has a fixed sign, contradicting the zero integral of dV around a closed curve. Thus X is constant; the second identity proves Y constant in the same way.

Remove the resulting two horizontal translations. Now dH_z⊗dH_z is independent of z. At a point where dH is nonzero, continuity on J prevents switching its two possible signs; where it is zero every state's differential is zero. Hence dH_z=dH_z0 everywhere. Connectedness makes H_z−H_z0 a spatial constant, proving the claim.

The same conclusion holds if a global time-dependent rigid registration first puts the family into this form: the original motion is then rigid. The argument does not assume a global orthonormal frame, graph, curvature sign or reach. It does not exclude a closed extension using a different spatial form outside the current patch. Such an extension must genuinely change the outer mechanism.
