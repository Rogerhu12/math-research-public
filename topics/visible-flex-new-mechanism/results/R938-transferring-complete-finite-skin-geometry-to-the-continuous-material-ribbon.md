# Passing a global skin estimate from finitely many sites to the true ribbon

The mixed-cell calculation concerns the entire implicit surface of its finite sites. This result gives a separate error bound for replacing those sites by the continuum of centers of the prescribed smooth ribbon. It applies with fixed additional interior weights and can transfer both thickness and topology under a strict numerical margin. The rank-four value .08355 from the initial finite skin does not meet the target before this deduction.

## Positive probabilistic interpolation

Fix \(r>0\), \(0<t<1\), an oriented smooth compact ribbon and its continuous center map \(c(s,u)\), with original squared radius \(r^2\) at every ribbon site. Let \(N\) be finitely many sites on that ribbon. Finitely many fixed extra centers of squared weight at most \(r^2\) may be present identically in both constructions. Use
\[
 J(x,\lambda)=|x-y|^2+t v-\int q^2\,d\lambda,\quad
 F(x)=(2r)^{-1}\min_\lambda J(x,\lambda),
\]
where \(y\) and \(v\) are the barycenter and Euclidean variance of the center distribution. Write \(F_C,F_N\) for the continuous and finite choices. Then \(F_C\le F_N\) everywhere. Suppose each continuous ribbon center \(c\) can be replaced by a probability distribution on original finite ribbon sites with conditional mean at distance at most \(e_1\) from \(c\), and conditional variance at most \(e_2^2\). A fixed extra center is replaced by itself, so all assigned squared weights are preserved.

At any point with \(F_C(x)\le0\), an optimal continuous distribution has \(|x-y|\le r\) and \(v\le r^2/t\). Replace it by the indicated random finite sites. The mean moves by at most \(e_1\). Conditional variance decomposition and Cauchy–Schwarz give \(v_N\le v+2\sqrt{v}e_1+e_1^2+e_2^2\). The resulting finite distribution is an admissible trial. Hence
\[
 0\le2r(F_N-F_C)(x)\le
 E=2r(1+\sqrt t)e_1+(1+t)e_1^2+t e_2^2 .
\]
For a fixed \(x\), \(J\) is a convex functional of the probability distribution, with its only quadratic term \((1-t)|y|^2\) and all other terms affine. The difference between its value at a finite minimizer and a continuous minimizer is at least \((1-t)|y_N-y_C|^2\): expand along the segment of distributions and use the first-order minimum inequality at the continuous endpoint. Since \(r\nabla F=x-y\), this proves
\[
 r|\nabla F_N(x)-\nabla F_C(x)|\le \sqrt{E/(1-t)}
 \qquad(F_C(x)\le0).
\]

Every continuous base center lies within \(e_1\) of the convex hull of the sampled base centers. Thus its whole-skin diameter lies between \({\rm diam}(N_{\rm base})+2r\) and \({\rm diam}(N_{\rm base})+2r+2e_1\) when added centers remain in the continuous original hull and their squared sizes are at most \(r^2\). This estimate uses positive interpolation of support points, not the maximum separation from a single sampled site.

## Thickness and topology on one finite slab

Let \(G_E=\inf\{r|\nabla F_N(x)|:0\le 2rF_N(x)\le E\}\). If \(G_E>\sqrt{E/(1-t)}\), then
\[
 {\rm reach}\{F_C=0\}\ge
 \min(1,(1-t)/t)\,[G_E-\sqrt{E/(1-t)}].
\]
Indeed the true level is in the displayed finite slab, so its gradient lower bound follows. The global Lipschitz-gradient estimate and the two-point tangent-ball argument apply to every pair of points. The entire finite and continuous levels also have the same topology under this margin. For \(F_h=(1-h)F_C+hF_N\), every zero satisfies \(F_C\le0\le F_N\) and belongs to the same slab. Its gradient has the identical uniform lower bound. All levels are contained in a common compact set. On a smaller uniform neighborhood of their union take the vector field \(-(\partial_h F_h)\nabla F_h/|\nabla F_h|^2\), with compact ambient cutoff equal to one near the zero sets. It is locally uniformly Lipschitz in the spatial variable because both input functions are \(C^{1,1}\). Its two-way time flow carries the zeros between the endpoints. This transfers their topology without assuming beforehand that the continuum level is an immersion or that a plotting mesh is correct.

The finite slab minimum itself is a mixed-cell calculation. Use the signed-power notation of the [weighted lifting theorem](R938-continuously-lifting-admissible-weighted-skin-centers.md). In each cell independently \(V\in[L_T,U_T]\), \(Z\in[A_T,B_T]\), with
\[
 2rF_N=t^2Z+t(1-t)V,\qquad r^2|\nabla F_N|^2=t^2(Z-V).
\]
Find the minimum of the latter quantity on the rectangle intersected with \(0\le t^2Z+t(1-t)V\le E\). Equivalently put \(Z_0=\max(A_T,-(1-t)U_T/t)\), omit the cell if \(Z_0>B_T\) or \(t^2Z_0+t(1-t)L_T>E\), and take \(V_0=\min(U_T,(E-t^2Z_0)/(t(1-t)))\). The minimizing values are \(Z_0,V_0\), since the largest allowed \(V\) decreases with \(Z\). Taking the minimum of \(t^2(Z_0-V_0)\) over all participating cells gives \(G_E^2\). This accounts for finite sites whose zero patch missed the exact level but whose mixed cell meets the error slab.

## Constants for the BM ribbon

On each sampled \(u\)-row, interpolate linearly in arclength \(s\) using adjacent periodic samples at spacing at most \(h_s\). Then combine the two bounding \(u\)-rows linearly at spacing at most \(h_u\). Each row can have a different longitudinal phase. The bilinear probability weights give
\[
 e_s={h_s^2\over8}\|c_{ss}\|_\infty,\quad
 e_1=e_s+{h_u^2\over8}\|c_{uu}\|_\infty,\quad
 e_2^2={h_s^2\over4}\|c_s\|_\infty^2+
 {1\over4}\big(h_u\|c_u\|_\infty+2 e_s\big)^2 .
\]
The first two inequalities are the one-variable linear-interpolation error bound with vector-valued second derivative. The conditional \(s\) variance of a two-point probability is at most a quarter of the squared endpoint distance. The two interpolated row means differ by at most the separation of the true fixed-\(s\) centers plus their two row interpolation errors. Applying total variance gives the last formula. Local derivative bounds per parameter rectangle can replace global suprema before taking a maximum.

For the true constant-torsion curve let \(a=\sqrt{1+u^2}\), and \(C=\gamma+uB-r(N+uT)/a\), with \(T'=\kappa N,\ N'=-\kappa T+B,\ B'=-N\). Write \(A=1+r\kappa/a\). The derivatives used above are
\[
 C_s=A(T-uN)-(r/a)B,\qquad C_u=B-r(T-uN)/a^3,
\]
\[
 C_{ss}=(r\kappa'/a)(T-uN)+
       A\{\kappa N+u\kappa T-u B\}+(r/a)N,\qquad
 C_{uu}=rN/a^3+3ru(T-uN)/a^5 .
\]
These formulas reduce a global radius-tail test to certified curvature and curvature-derivative bounds of the actual closed core together with finite-cell quantities. Floating Frenet integration, rounding to finite centers and arithmetic of the mixed cells require their own enclosures in a rigorous application. If the true material ribbon must lie on the closed level, the whole-continuum forbidden-ball inequalities also need independent checking; a finite-site interpolation test alone does not impose unsampled jets. The claim here is the transfer estimate, not a passing numerical instance or a common metric.
