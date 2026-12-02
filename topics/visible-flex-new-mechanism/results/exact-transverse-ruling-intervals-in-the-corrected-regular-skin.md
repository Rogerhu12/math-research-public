# Exact finite half-skin values on an entire true-ribbon ruling from the corrected regular complex

The first local certificate on the genuine Frenet cloud gave a graph on widths \(0.015,0.03\). Its width \(0.06\) graph test remained unresolved. The following alternative uses the **actual corrected-weight regular triangulation** saved by the entropy-graft computation. It evaluates all transverse labels of one rational ruling together and controls the remainder to the true Frenet line. It does not require replaying the original finite list of transverse columns.

For corrected dyadic sites \(c_i,Q_i=q_i^2\) set \(d_i=|c_i|^2/2-Q_i\). The unregularized half-skin function is
\[
 S(x)=\min_{\lambda\in\Delta}
 \left[|x|^2-2x\cdot y+|y|^2/2+\sum_i\lambda_i d_i\right],
                 \qquad y=\sum_i\lambda_i c_i .
\]
Its dual at a trial \(a\) is \(D_x(a)=-|a|^2/2+2x\cdot a-|x|^2-\max_i(a\cdot c_i-d_i)\). Its unique maximizing \(a\) satisfies \(a=2x-y\) at a minimizing barycenter; the physical gradient is \(2(a-x)\) and is \(2\)-Lipschitz. The entropy scale is kept separate throughout.

## Exactly one interval per proposed face

Fix a rational ruling \(x(u)=b+u v\) and an interval of transverse labels. In any nonempty face of the certified corrected regular triangulation choose its reference site \(c_0\) and form the matrix \(V\) with columns \(c_j-c_0\) for its remaining sites. For a vertex set \(y=c_0\); otherwise solve the rational Gram system
\[
   (V^TV)t=V^T(2x-c_0)-(d_j-d_0)_j,\qquad y=c_0+Vt,\qquad a=2x-y .
\]
In both cases \(a,y\) and the face barycentric weights \((1-\sum_jt_j,t)\) are affine functions of \(u\). Intersect the label interval with their nonnegativity constraints and
\[
               (c_i-c_0)\cdot a \le d_i-d_0 .
\]
Each constraint is affine in \(u\); the result is an exactly computable closed rational interval, an isolated point, the whole interval, or the empty set. On this resulting interval the face barycentrics give a primal feasible trial and all its positive weights attain the same maximal dual score. Since \(a=2x-y\), substituting gives equality of primal and dual values. The true \(S(x(u))\) is consequently a quadratic polynomial and \(\nabla S(x(u))=2(a(u)-x(u))\) is affine throughout that interval. This holds also on boundaries shared by several cells, where value and gradient agree. Face Hessians need not agree there.

One may test all sites in the inequalities. A smaller sufficient set is the sites adjacent to \(c_0\) in the **verified full** regular triangulation. Its continuous simplicial interpolation \(\ell\) of the vertex values \(d_i\) on the convex center hull is convex by regularity. At fixed \(a\), \(\ell(c)-d_0-a\cdot(c-c_0)\) is zero at \(c_0\) and nonnegative at the neighboring vertices. Its linearity on each incident tetrahedron gives nonnegativity on the entire closed star. The star contains a relative neighborhood of \(c_0\) in the convex hull, including when \(c_0\) is a boundary site. If the convex function had a negative value anywhere, the segment from \(c_0\) to that point would give a negative value in this neighborhood. The inequalities therefore hold throughout the hull. The argument also covers a conforming triangulation of cospherical regular cells with redundant added edges. Hidden sites, if any are separately allowed, require a certified lift above this lower envelope or explicit checks. An unverified floating neighbor table cannot be used for this reduction.

The union from all faces covers the ruling. In fact at any minimum the positive sites maximize a common supporting affine functional. The barycenter lies in their lower regular cell and hence in some simplex of its conforming triangulation. On that simplex the same supporting plane realizes its lift, giving the stated Gram and inequality system. A proposed search may start from neighboring faces and adjacent rulings. It may claim full coverage only after merging the proved closed intervals and checking that their union includes every requested label. It may instead save the precise complement and use exact all-face enumeration only there. For each attained interval the extrema of a real quadratic use its endpoints and any interior stationary point, and the extrema of a linear functional of the gradient use its endpoints. A constant or identically zero constraint and zero-length pieces are handled directly. This procedure never assumes that a new line shares the face of an adjacent line.

## Transfer to the genuine \(s,u\) boxes

Use one or more addressed cloud arclength anchors \(s_i\). For example obtain rational \(\widehat\gamma_i,\widehat N_i\) from the central \(u=0\) cloud entry \(c+r n\) and \(n\), and \(\widehat B_i\) from the difference of the two reconstructed edge positions divided by \(2w_{\rm ribbon}\). Obtain \(\widehat T_i\) from the certified frame data, or from \(\widehat N_i\times\widehat B_i\) with its full error. Denote the Euclidean node enclosures by \(e_\gamma,e_N,e_B,e_T\); all rounding and center/normal errors must be included. The rational line \(x_i(u)=\widehat\gamma_i+u\widehat B_i\) is a computational reference. The physical labels represented remain \(P(s,u)=\gamma(s)+uB(s)\).

If \(|s-s_i|\le h,\ |u|\le w\) in the circular arclength metric and \(|\kappa|\le K_c\), write \(e=e_\gamma+w e_B\), \(d=\sqrt{1+w^2}\) and \(A=K_cd+w\). Unit torsion gives \(P_s=T-uN,\ |P_s|=d(u)\), \(|P_{ss}|\le A\). With \(g_i(u)=\nabla S(x_i(u))\) use
\[
 \begin{aligned}
 |P(s,u)-x_i(u)|&\le e+d h=:D,\\
 |S(P(s,u))-S(x_i(u))|
 &\le |g_i|e+
 h\{|g_i\cdot(\widehat T_i-u\widehat N_i)|+|g_i|(e_T+w e_N)\}
 +|g_i|Ah^2/2+D^2,\\
 \nabla S(P(s,u))\cdot N(s)
 &\ge g_i\cdot\widehat N_i
       -|g_i|(e_N+\sqrt{1+K_c^2}\,h)-2D .
 \end{aligned}
\]
For the second line take the first-order Taylor expansion of \(P\) at its true node and apply the \(2\)-Lipschitz-gradient Taylor bound for \(S\) about the rational point. For the last use the true unit normal, the same Lipschitz bound, and \( |N'|\le\sqrt{1+K_c^2}\). The gradient norm on each exact ruling interval is bounded by its endpoint maximum by convexity; its product with \(\widehat T_i-u\widehat N_i\) is quadratic. Thus the displayed estimates retain the true geometry without a new Frenet integration. A coarse arclength cover may be refined by loading more of the same already certified anchors.

For \(S_\tau\) with at most \(n\) actual sites and \(\delta\ge\tau\log n\), use \(S-\delta\le S_\tau\le S\), \(|\nabla S_\tau-\nabla S|\le2\sqrt{2\delta}\), and \(\operatorname{Lip}\nabla S_\tau\le2\). If the transferred upper on \(|S(P)|\) is \(E_i\) and the lower on \(\nabla S(P)\cdot N\) is \(m_i\), then on the corresponding full label box one can use \(E_i+\delta\) and \(m_i-2\sqrt{2\delta}-2z_{\max}\) for the graft value and vertical derivative. An exact covering with all latter bounds positive and
\[
  \max_i \frac{2(E_i+\delta)}
                  {m_i-2\sqrt{2\delta}-2z_{\max}}<z_{\max}
\]
gives a common open vertical-cutoff plateau strictly containing all required roots, provided the corresponding genuine normal tube is independently injective. This per-box test avoids pairing a worst value on one label with a worst vertical derivative on another. Report global extrema as well when later normal-ray estimates require them. The new calculation would address the actual widths and corrected weights supplied to it. No wider bracket, postgraft reach or global material slide follows in advance.
