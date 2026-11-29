# R896. Exact central area calibration and a global two-rim material map without a small-deformation assumption

Let each physical lip be a compact annulus with material coordinates \(x\in[0,1]\), \(\psi\in\mathbb R/(2\pi\mathbb Z)\). Fix the same boundary marks as R886. At time \(t\) the actual area density is \(b_t=|F_x\times F_\psi|\). Choose \(0\le\xi(x)\le1\) equal to one on open rim collars, vanishing off slightly larger end neighborhoods. Write \(w=1-\xi\). The support of \(\xi\) can lie entirely inside the region on which the previous Run98 marked registration is the identity. Both donor cores and the marked boundary supports then keep their existing treatment.

We give a genuine physical correction that makes \(\int w b_t\) constant in time, an explicit material diffeomorphism that pays the corresponding pointwise area on the whole central lip, and the actual error when smooth positive density proxies replace a \(C^{1,1}\) density. The remaining shear is a separate physical measurement.

## 1. A single frozen physical area target

Assume the original \(F_t\) is a strongly spatially \(C^2\)-continuous family of immersions. Choose a material point in the central lip where \(w>0\) and set \(e_t\) equal to the actual unit normal there, with the orientation from the material chart. It is one spatially constant Cartesian vector at each time. By uniform continuity and compactness there is one smaller open patch \(U\), with closure in the central lip, on which \(e_t\cdot n_t>1/2\) for the entire phase interval. Choose a nonconstant smooth \(\chi\) supported in \(U\). Several disjoint patches can be used, each with its own anchor, unit vector and profile. Use
\[
 F_{t,s}=F_t+s\sum_j\chi_j e_{j,t},\qquad s\ge0 .
\]
The four rim position two-jets, whole donor cores, and real matching strips are preserved. On a patch put \(U_t=F_x\times F_\psi\) and
\(V_t=\chi_\psi F_x\times e_t+\chi_x e_t\times F_\psi\), and set \(V_t=0\) outside the patches. The new cross product is exactly \(U_t+sV_t\): two cross terms parallel to the same vector have zero product. Also \(e_t\cdot V_t=0\). Hence \(e_t\cdot U_t\) stays strictly positive throughout each support and the correction remains an immersion for every \(s\). This statement is about local regularity; globally distant portions of a surface can meet under a sufficiently large correction.

The weighted physical area
\[
 A_t(s)=\int w|U_t+sV_t|
\]
is continuous and convex in \(s\). Its growth is at least \(s\int w|V_t|-A_t(0)\). The coefficient of \(s\) is positive: where \(D\chi\ne0\), \(\chi_\psi F_x-\chi_x F_\psi\) is a nonzero tangent vector and cannot be parallel to \(e_t\). Continuity in time gives a uniformly positive minimum of this integral. Choose one number \(A_*>\max_{0\le t\le1}A_t(0)\) separately on each lip, and freeze it for the entire construction. Each equation \(A_t(s_t)=A_*\) has a unique positive root. Convexity rules out more than one crossing of a level strictly above \(A_t(0)\): at the first crossing the positive secant slope from zero is a lower bound for the derivative. In fact
\[
 0<s_t\le \frac{A_*+A_t(0)}{\int w|V_t|},\qquad
 A'_t(s_t)\ge\frac{A_*-A_t(0)}{s_t}>0 .
 \tag{1}
\]
The roots vary continuously, by compactness of the common root interval and uniqueness, and smoothly with input parameters whenever the corresponding data are differentiable. In a parameter variation the derivative is \((\delta A_*-\delta_{\rm input}A_t(s_t))/A'_t(s_t)\), including the dependence of the actual anchor normals if those are used.

The initial physical surface in this construction is **the corrected \(F_{0,s_0}\)**. Its true Gram, diameter, grip ratios and reach must be computed at that surface and held fixed as reference. A target defined by a time supremum is a single scalar functional of the fixed physical input, not a new metric fitted at each time. One can instead prescribe a target using an independently verified upper bound, or with a verified temporal modulus add the between-sample error to a measured maximum. A finite observed range alone does not certify the strict gap at every time.

## 2. Normalization by three explicit maps

For now suppose the two densities \(p,q>0\) are smooth on the closed periodic annulus, have equal integral \(B\), and agree on open neighborhoods of both rims. We construct a \(C^2\) diffeomorphism \(\Phi\) with \(\Phi^*(p\,dx\,d\psi)=q\,dx\,d\psi\), equal to the identity near both ends. For a density \(v=p,q\), use the lift
\[
 m_v(\psi)=\int_0^1v(x,\psi)\,dx,\quad
 Y_v(x,\psi)=\frac{\int_0^x v(s,\psi)ds}{m_v(\psi)},\quad
 \Theta_v(\psi)=\frac{2\pi}{B}\int_0^\psi m_v(u)\,du .
\]
The map \(C_v=(Y_v,\Theta_v)\) has positive Jacobian \(2\pi v/B\), maps each rim to itself, and adds \(2\pi\) to the angular lift upon one turn. Both inverse scalar operations are monotone. Let \(f=\Theta_p\circ\Theta_q^{-1}\), let \(R\ge\max(1,\sup f')\), and use the lift fixed by \(f(0)=0\). Near the upper rim \(C_p C_q^{-1}\) acts by
\((y,\theta)\mapsto (y/f'(\theta),f(\theta))\); near the lower rim its radial coordinate is \(1+(y-1)/f'(\theta)\). This follows because the numerators of the two cumulative radial integrals agree at the upper rim and their complementary integrals agree at the lower rim.

Choose a smooth function \(0\le\sigma(Y)\le1\), equal to one near both ends, with mean \(\bar\sigma\le1/(2R)\), and put
\[
 a(Y)=\frac{\sigma(Y)-\bar\sigma}{1-\bar\sigma},\qquad
 A(Y)=\int_0^Y a(s)\,ds .
\]
Then \(A=Y\) at the upper end and \(A=Y-1\) at the lower end. The generating function \(S(\theta,Y)=\theta Y+(f(\theta)-\theta)A(Y)\) defines a map \(H:(y,\theta)\mapsto(Y,\Theta)\) by
\[
 y=Y+(f'(\theta)-1)A(Y),\qquad
 \Theta=\theta+(f(\theta)-\theta)a(Y).
 \tag{2}
\]
For each \(\theta\), the right radial map sends 0 to 0 and 1 to 1. Its derivative is \(1+(f'-1)a\). When \(f'\le1\), it is at least \(f'\); when \(f'\ge1\), it is at least \(1-(R-1)/(2R-1)\ge1/2\). The same derivative equals the derivative in \(\theta\) of the second expression at fixed \(Y\). Both inverted coordinates are therefore globally monotone, with one genuine angular period; this proves bijectivity including the rims. Taking differentials in (2) gives \(dY\wedge d\Theta=dy\wedge d\theta\), so \(H\) preserves unit area. Its two end formulas are exactly the preceding two collar lifts. Thus
\[
 \Phi=C_p^{-1}H C_q
 \tag{3}
\]
fixes whole open subcollars pointwise, together with all their spatial derivatives, and has the stated pullback. It works at arbitrarily large positive density contrast with the indicated collar choice. Uniform positive lower bounds for \(p,q\), their common positive total, and compactness supply one global choice of \(R\) and sufficiently narrow end cutoffs for a family. If the data vary continuously with the requisite spatial derivatives, (2), (3) and ordinary differentiation of their positive scalar inverses give strong spatial \(C^2\) continuity. Smooth data suffice. More generally the displayed primitives and \(f\) must have the derivatives needed for (2) through order two; \(C^3\) smooth data suffice, and smoother common proxies below make the condition explicit. For the general sharp regularity per-phase volume-form result with fixed support see Teixeira, 2017, Theorem 1 and Lemma 1. [Primary article](https://arxiv.org/pdf/1705.01416)

## 3. Transfer to the actual connector and the cost of a proxy

For any corrected physical input relabel \(b_t=|(F_{t,s_t})_x\times(F_{t,s_t})_\psi|\), including the true \(b_0\) from \(s_0\). Define
\[
 c_t=\frac{\int w b_t}{\int w b_0},\qquad q_t=\xi b_t+w c_t b_0 .
 \tag{4}
\]
Equation (4) agrees with \(b_t\) on both rim collars and has its same total area. Apply (3) with \(p=b_t,q=q_t\). The area ratio against the actual initial field is exactly \(\xi(b_t/b_0)+w c_t\). Under §1, \(c_t=1\). In the central region \(\xi=0\) this pays the pointwise determinant of the actual Gram at all phases; the transition is the displayed explicit convex combination. At time zero the maps cancel, \(f=\mathrm{id}\), \(H=\mathrm{id}\), hence \(\Phi_0=\mathrm{id}\). If a preceding degree-one registration is identical on the support of \(\xi\), the integral \(\int w b_t=\int b_t-\int \xi b_t\) is invariant under that registration by change of variables and its fixed open collar. This permits (3) after the whole-lip Run98 map without altering the physical target in §1.

For an actual \(C^2\) field the density need not be smooth enough to differentiate (3) twice. Use one positive smooth spatial proxy law for every time and assume its true uniform relative error satisfies \(1-\eta\le\tilde b_t/b_t\le1+\eta\), \(0\le\eta<1\), also at zero. Compute \(\tilde c_t,\tilde q_t\) by (4) with the same proxies, then apply (3) to them. With \(k=(1+\eta)/(1-\eta)\), \(\tilde c_t/c_t\in[k^{-1},k]\). The **actual** physical area ratio after this smooth map obeys
\[
 k^{-2}\big[\xi b_t/b_0+w c_t\big]
 \le \frac{\Phi_t^*b_t}{b_0}\le
 k^2\big[\xi b_t/b_0+w c_t\big],
 \tag{5}
\]
where the pullback includes the material Jacobian. Indeed \(\Phi^*b_t/\Phi^*\tilde b_t=(b_t/\tilde b_t)\circ\Phi\) and \(\Phi^*\tilde b_t=\tilde q_t\). Bound the two positive summands of \(\tilde q_t/b_0\) using the preceding ratio bounds. The result is uniform over both full rims and the transition. Compact strong \(C^2\) dependence of regular base immersions gives common uniform continuity and a positive lower bound for their areas, so suitably accurate smooth approximations exist. To claim a numerical tolerance for one specified proxy still requires its actual whole-domain error; finite node accuracy is not that bound.

For example a nonnegative partition-of-unity tensor spline with each coefficient the true density at a nearby control site has absolute error bounded by the density's uniform modulus of continuity at the basis support diameter. A linear change of its coefficients costs at most the greatest absolute coefficient change. Dividing the sum by a verified minimum physical density gives an explicit \(\eta\) for (5), including data and arithmetic enclosures when appropriate. Highly curved shapes can demand a much finer proxy than a pointwise look at the area suggests.

## 4. The genuine remaining Gram error

Let \(\lambda_-\le\lambda_+\) denote the eigenvalues of the corrected Gram relative to the actual initial Gram, let \(r=\sqrt{\lambda_-\lambda_+}\) and \(h=\tfrac12\log(\lambda_+/\lambda_-)\). Then \(\lambda_\pm=r e^{\pm h}\), and the full operator error is \(\max(|r e^h-1|,|r e^{-h}-1|)\). An exact area normalization \(r=1\) leaves the exact residual \(e^h-1\). Thus an area-preserving correction on the standardized cylinder can minimize \(h\) without destroying its surrogate-normalized determinant. For example an additional Hamiltonian map compactly supported in the middle, inserted into (3) between the standardized factors, preserves the same endpoint maps and area. All anisotropy measurements after any such map must use the resulting real Cartesian first derivatives.

The physical calibration in §1 can change the initial diameter and may lower the reach or the full-image distance. Its support avoids the true grip but the diameter ratio uses the new complete initial image. R892's physical transfer estimates or direct global curvature and normal-pair estimates must include the actual calibrated amplitude. Run104 therefore retains the original two physical domains and their true independent spatial, time, and full closed-surface evaluations, including failures where the chosen area root or an evaluation is unavailable. The existence statements here assume a globally defined baseline and do not certify that all real physical phase inputs satisfy the README.
