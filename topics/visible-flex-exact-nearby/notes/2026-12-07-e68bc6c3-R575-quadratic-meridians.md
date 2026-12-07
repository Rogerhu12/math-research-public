# Cellwise quadratic lifts on the same material nodes

At the R571 double lock use the reference differential forms \(B_\pm=B_b\pm\Gamma\) of R575, with \(\Gamma\) assembled separately on every one of the 19601 cells. Each has positive zero-node block, and
\[
 S(B_-)\le S(B_{\rm actual})\le S(B_+)
\]
by minimizing over the full zero-endpoint meridians. This comparison only concerns the symmetric field block; the actual two bordered columns are enclosed separately as in R575. The node vector and its Riesz norm are unchanged. The source checker changes no physical field.

Write \(p=(u_R-u_L)/h\), \(u=(u_R+u_L)/2\), \(s=2(\tau-\tau_{\rm mid})/h\). In either compared differential form use the explicit trial \(Y=p(\tau-\tau_{\rm mid})+u+\phi T(p,u)\) with \(\phi=h(s^2-1)/4\), \(\phi'=s\). Denote by \(P,Q\) the reference weak flux and value actions (the integrand pairs the test derivative with \(P\), the test value with \(Q\), with an overall minus sign). For the two affine inputs these are \((D+tS,S)\) and \((S^*+tH,H)\). For a bubble unit they are \(P_b=sD+\phi S,\ Q_b=sS^*+\phi H\). Include the signed *constant on that entire element* diagonal changes \(\mp k_r\nu_j\) in \(D\) and \(\mp(9j^2 k_a+k_v)\nu_j\) in \(H\), with the original cosine norm \(\nu_j\). The signed moments
\[
 C=\langle sP+\phi Q\rangle,\qquad B=\langle sP_b+\phi Q_b\rangle
\]
select a frozen binary64 matrix \(T\) from their centers by solving \(B T=-C\). Its accuracy is immaterial. For this explicit trial the signed energy acquires \(C^*T+T^*C+T^*B T\). All three products and all entries used in the solve are enclosed independently. The upper comparison uses its trial energy. The lower comparison additionally pays the complete \(Z^*\) action from
\[
 P+P_bT-\int(Q+Q_bT)\,d\tau .
\]
Subtract the mean on each full mother, enclose its polynomial Gram and divide by the strictly positive lower zero-node coercivity. The conormal primitive has degree at most five in the child's time variable, so the original positive degree-eleven rule encloses its full center square. The same radius and group-accumulation costs as the reference run apply to the new integrands. This solves the variational inequality on the full fiber of each endpoint vector even if the residual has angular components in every retained mode. Both true complete polar maps still act only on the endpoints.

The two scalar bounding forms may use different bubble matrices; the unknown actual Dirichlet correction need not use either. The affine inputs for the reduced parameter columns, the original parameter error enclosures, both original gauge rows and the affine-to-meridian reconstruction are the original physical ones, independent of these scalar comparison trials. The [signed assembly](2026-12-07-e68bc6c3-R575-quadratic-meridians.py) compares the complete quadratic field forms before applying the [material row audit](2026-12-07-e68bc6c3-R575-weighted-arrow-audit.md).
