# R1218. A Gaussian area condition at the genuine round planar collar, an endpoint correction for the metric, and an exact one-sided positive-curvature continuation

The actual circle of interest has radius $r_c=.45$ on the ellipse sphere of R1216 and R1217. The disk inside this circle is planar on an open collar on the protected side; the small markers lie much farther inside. A static rotational metric is being designed on the other side. There is a constraint on the metric itself, valid even when the physically unknown annulus has entirely unrestricted three-dimensional $C^2$ charts. A nonzero *linear* onset of Gaussian curvature at this circle prohibits an exact $C^2$ extension. The earlier common radial cubic envelope for all three metric columns permits precisely this obstruction. A change to one endpoint factor removes it. There is a genuine $C^2$ solution of the full local metric equations for an open set of the corrected one-sided curvature coefficients.

## 1. The normal image of a whole collar

Use intrinsic coordinates $(q,s)$ with $0\le s\le s_0$ on the unknown side. Here $q$ has period $2\pi$, $s$ is transverse arclength, and the metric is $ds^2+f(s)^2dq^2$, $f(0)=r_c>0$. This gauge exists for every positive rotational metric used here, by integration of its angular cross term and its positive transverse Schur speed. Take a continuous unit normal supported by the orientation on the material annulus. The true protected plane circle has constant normal $N$ and zero full second fundamental form there, by the $C^2$ join to the planar side. Therefore along the actual immersion
$$
\sup_{q,\ 0\le u\le s}\operatorname{dist}_{S^2}(\nu(q,u),N)
\le s\,\omega(s),\qquad
\omega(s)=\sup_{q,\ 0\le u\le s}\|\mathrm{II}^{\sharp}(q,u)\|\ \longrightarrow 0 .
\tag{1}
$$
This only uses that $|\partial_s F|=1$ and the Weingarten equation for a $C^2$ immersion. No derivative of $\mathrm{II}$ is assumed.

Suppose that $K$ has constant strict sign in the punctured collar. The Gauss equation gives the signed Jacobian of its $C^1$ normal map as $K$ against the material area form. This remains valid for a $C^2$ immersion isometric to the specified smooth one-sided metric. For example, in a regular orthonormal moving frame the connection form is determined by the given metric; its distributional exterior derivative is the continuous determinant of the second fundamental form times the area form. This follows from the first-order frame equations by smooth approximation of the frame, or by commuting derivatives of the $C^1$ frame in distributions. Both sides are continuous in the open collar and coincide there pointwise.

Consequently $\nu$ is a local $C^1$ diffeomorphism for $s>0$. The interior preimages of $N$ form a discrete, at most countable set. Choose a fixed $\bar s>0$ in the sign region so the boundary $\nu(q,\bar s)$ does not meet $N$; any sufficiently small interval of possible cuts contains such a value. Shrink $\bar s$ if necessary to keep the image in a single oriented sphere chart by (1), and choose an open spherical disk $V$ about $N$ disjoint from the image of the fixed outer boundary. Collapse the circle $s=0$ to a point. The parameter domain $0\le s\le\bar s$ becomes a topological disk and the normal map is continuous on this disk. Its degree for points in $V$ is one fixed finite integer. Equivalently one can use the winding number of the image of its boundary in the sphere chart. For any $y\in V\setminus\{N\}$ all preimages are in the punctured interior and are regular. There are finitely many since they form a compact discrete set. Every local degree has the same sign, so their count equals the absolute degree $d$, uniformly in $y$. This is where the full circle, the fixed outer cut, and the single sign of $K$ matter.

For all sufficiently small $s$, the image of the entire subannulus $[0,s]\times S^1$ is in $V$. Its unsigned parametrized area satisfies
$$
\int_0^s\int_0^{2\pi}|K(q,u)|f(u)\,dq\,du
\le d\,2\pi[1-\cos(s\,\omega(s))]
=o(s^2).
\tag{2}
$$
One can apply ordinary change of variables in countably many interior inverse-function charts with overlaps counted by the multiplicity; the edge and the points mapping to $N$ add no area. A small Gauss image alone would not give (2) without the multiplicity argument.

In particular $K(s)=k_1s+O(s^2)$ with $k_1\ne0$ is impossible, since the left side of (2) is then $\pi r_c |k_1|s^2+O(s^3)$. This argument treats both signs. It neither assumes that the unknown parallels are planar nor uses analyticity of the physical immersion. It does not supply a positive one-part-per-million error threshold. A merely $C^{1,1}$ limiting immersion need not have continuous shape operator tending to zero at the join; replacing $\omega(s)=o(1)$ by an $O(1)$ bound loses the contradiction.

## 2. The coefficient of the actual proposed metric

Let $x=w_c-w\ge0$ point out of the protected circle and into the active annulus, where $w_c=H+l+.05$. In the last planar material interval of R1216 set $d=.05$, $e_0=R_0-a_*-.5$ and
$$b_0(x)=r_c+x+e_0 S(x/d),\qquad b_0'(x)=\sqrt{E_{\rm base}(w_c-x)},\qquad b_0(x)=\sqrt{G_{\rm base}(w_c-x)}.$$
Both the equality of these actual base coefficients and $b_0'(0)=1$ are important. For the three Cholesky metric columns $(\alpha,\beta,\gamma)$ in R1217 the exact invariant circumradius and arclength are
$$f(s(x))=b_0(x)e^{\alpha(x)},\qquad s(x)=\int_0^x b_0'(v)e^{\gamma(v)}\,dv.$$
The angular shear is removed by $\tilde q=q+\int (g_{qw}/g_{qq})dw$ with the primitive zero at $w_c$. This preserves the whole marked circle at the seam. It introduces no change to $f,s$ and has a single-valued deck on the entire material cylinder.

For the original equal cubic envelopes put $L_a=w_c-.05$. The angular envelope is $64(1-x/L_a)^3(x/L_a)^3$. The last endpoint basis value of a clamped cubic B-spline is one and every other endpoint value is zero. Thus if the last angular log-metric coefficient is $c_{\rm end}$, then
$$\alpha(x)=A_3x^3+O(x^4),\quad A_3=64 c_{\rm end}/L_a^3,\qquad\gamma(x)=O(x^3).$$
The quantities have one-sided analytic germs on the last spline interval. Since $s=b_0-r_c+O(x^4)=x+O(x^3)$, conversion to true arclength gives
$$f(s)=r_c+s+r_c A_3 s^3+O(s^4),\qquad K=-f''/f=-6A_3s+O(s^2).\tag{3}$$
The $\gamma$ and shear columns cannot cancel the first-order curvature in (3). If $c_{\rm end}\ne0$, freezing this metric rules out **any exact $C^2$ fitted field** with the genuine planar collar, irrespective of how large a Cartesian approximation space is subsequently used. A favorable finite sampled result would not alter this implication.

One can keep the three physical metric functions and change only the last angular radial basis column by multiplying it by $x/L_a$ on its support. The other angular B-splines already vanish at this endpoint to at least one additional order. This gives $\alpha=O(x^4)$ for *all* choices of the redefined coefficients, without constraining $\gamma$, the shear or the meridional budget of R1216. The angular forward evaluation and its transpose must use this same altered angular matrix. The three-by-three metric blocks now have basis products $M_i M_j$ for the corresponding pair of columns. Reusing $M^2$ for every entry would not give the physical normal block of the changed parametrization. This adjustment belongs to the initial metric design, prior to the unique freeze.

More explicitly, write $\alpha(x)=A_4x^4+O(x^5)$, $\gamma(x)=C_3x^3+O(x^4)$. Then
$$
s=b_0-r_c+(C_3/4)x^4+O(x^5),\qquad
f=r_c+s+Q_4s^4+O(s^5),\qquad Q_4=r_c A_4-C_3/4.
\tag{4}
$$
The quadratic leading curvature $K=-(12Q_4/r_c)s^2+O(s^3)$ is consistent with (2). Equation (2) alone is not sufficient for isometric immersion.

## 3. A genuine positive branch at the repaired endpoint

Suppose $Q_4<0$ for the fixed metric in (4). This choice is available, for example by increasing the endpoint cubic coefficient of $\gamma$ with $A_4=0$. At some genuine positive $s_1$ one has $0<f'(s)<1$ on $0<s\le s_1$, with $f'(0)=1$. On this whole collar the following surface is an exact realization of all three original metric entries:
$$F(q,x)=\bigl(f(s)\cos\tilde q,\ f(s)\sin\tilde q,\ Z+\int_0^s\sqrt{1-f'(v)^2}\,dv\bigr).\tag{5}$$
Either global sign on the height integral works. The derivative of the height is $\sqrt{-8Q_4}\,s^{3/2}(1+O(s))$, and its second derivative is $O(s^{1/2})$. The radius agrees to second order with $r_c+s$. The gauge is also exactly the Cartesian polar gauge to both orders at $x=0$, because the shear there vanishes to third order and $s'(0)=1,s''(0)=0$. Thus (5) joins as a genuine $C^2$ embedding to the actual open plane disk. Each circle is simple and nested in horizontal projection on this interval. Pullback from $(\tilde q,s)$ restores the designed off-diagonal coefficient instead of merely matching the diagonals. Curvature tending continuously to zero at the join is satisfied without an assumption of $C^3$ there. This supplies a positive one-sided realization of the repaired leading order; it gives no fixed numerical width, large nonaxisymmetric continuation, or match to the distant ellipse waist. If $Q_4>0$, (5) itself fails since $f'>1$ near the seam. This observation only concerns the rotational immersion (5).

## 4. A separate limitation of finite piecewise-analytic physical words

The following statement imposes extra regularity on the *physical field*, in contrast to (2). Assume that on either side of each of finitely many material parallels the position and the rotational metric have one-sided real-analytic extensions in both material coordinates, and that the position joins globally in $C^2$. Keep $f>0$ throughout the annulus between the circle and the waist. The analytic geometric formulas and finite Fourier and cubic spline pieces here have this property in local angular lifts away from the disk markers. If all three Gram equations hold exactly, the fitted annulus issuing from the planar circular collar is itself equivariant under physical axial rotations. This excludes an exact realization in any such finite-piece field meeting the protected nonround waist. It does not exclude the nonanalytic $C^2$ limit of a refinement.

Here is the local continuation at a horizontal circle. Use the diagonal intrinsic gauge and orient the transverse coordinate into the next piece. Write $f(0)=a>0$ and $f'(0)=\pm1$, the latter equality being true at a horizontal tangent circle of a preceding meridionally unit-speed surface of revolution. Let $z$ be the vertical height on the next analytic piece. It starts constant with $z_s=0$ on the circle. Its one-sided expansion is $z=Z+\sum_{j\ge2}a_j(q)s^j$. For an isometric field the ambient vertical height satisfies the Darboux equation
$$
\det(\operatorname{Hess}_g z)_{\rm orth}=K(1-|\nabla_g z|^2).
$$
In the orthonormal frame along $s$ and $q$ the Hessian entries are $z_{ss}$, $f^{-1}z_{sq}-f'f^{-2}z_q$, and $f^{-2}z_{qq}+(f'/f)z_s$. If $p$ is the first order with $a_p$ not identically zero, the term of order $s^{2p-3}$ in the determinant is
$$\frac{f'(0)}a\,p^2(p-1)a_p(q)^2.$$
The right side is a function of $s$ to this order, as the gradient factor tends to 1 and $K$ itself begins at that order. Thus $a_p$ is a nonzero constant on the entire circle, including its sign. If $n>p$ were the first higher order with a nonconstant $a_n$, the first nonconstant coefficient in the determinant has order $p+n-3$ and equals the nonconstant part of
$$\frac{f'(0)}a\,a_p\,p n(p+n-2)\,a_n(q).$$
Angular derivatives in the diagonal Hessian are one order later, and the off-diagonal square is later as well. The gradient factor multiplying $K=O(s^{2p-3})$ has no nonconstant term this early. The coefficient is nonzero, a contradiction. Therefore $z$ is radial by one-sided analyticity. If every Taylor coefficient vanishes then the full piece starts planar and the same conclusion follows.

Near this horizontal circle the horizontal projection has full rank. Its pullback plane metric is $(1-z_s^2)ds^2+f(s)^2dq^2$, independent of $q$. Comparing the projected maps shifted in $q$ and physically rotated through the same angle now compares two planar local isometries. Locally their composition is a plane rigid motion; this follows directly by differentiating the orthonormal differential frame and commuting partials, and overlapping connected charts give a single motion. The two maps already agree on the parametrized boundary arc of a circle. Three noncollinear boundary points force that motion to be the identity. The vertical component also agrees, so the physical field is axially equivariant on an open part of the new piece.

For completeness consider a subsequent analytic-piece boundary at which the angular coefficient $a_1=\mathrm{II}_{qq}$ is nonzero. The already rotational data give the same $a_1$ and $b_1=\mathrm{II}_{qs}$ all around the boundary for the shifted and physically rotated fields with matching orientations. On the next analytic side use $c_1=\mathrm{II}_{ss}=(b_1^2+K f^2)/a_1$. The two Codazzi equations give $\partial_s a_1=\partial_q b_1+$ lower-order connection terms and $\partial_s b_1=\partial_q c_1+$ lower-order connection terms. Differentiating successively at the boundary therefore determines every one-sided transverse coefficient from the same angular data and the same target. Analytic uniqueness and the frame/position equations give actual equivariance on an open portion of that piece. If $a_1=0$ on the preceding rotational circle, then $F_{qq}$ is its inward horizontal radius vector of nonzero length and a zero dot product with its normal makes the normal vertical. Its tangent plane is horizontal; the preceding horizontal-circle argument applies, including when the meridional curvature there is nonzero. Axial equivariance, once obtained on an open subset, extends over a whole connected real-analytic piece by the identity theorem. This propagates over finitely many joins.

In this argument the angular gauge is fixed to be the physical one on the original round disk and transported by the scalar cross-term clock. It only adds a level-dependent common angle and cannot turn a nonround waist ellipse into a circular orbit. The exact finite-piece conclusion accordingly differs from the all-$C^2$ statement proved in §1. Applying the one-sided series induction to an unknown $C^2$ field would be unjustified. Formula (5) already exhibits a legal nonanalytic $s^{5/2}$ opening for a real-analytic metric on its active side. The existence of a complete, nonaxisymmetric exact continuation reaching the protected ellipse and satisfying the global geometric inequalities remains open.
