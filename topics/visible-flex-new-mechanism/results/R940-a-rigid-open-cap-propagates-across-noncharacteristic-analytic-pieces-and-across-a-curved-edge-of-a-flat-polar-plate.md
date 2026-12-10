# Propagation from a rigid open cap in a piecewise analytic immersion

Consider a continuous family of spatially $C^2$ isometric immersions of a single material surface. On a common open cap suppose that every immersion coincides with the first one after a Euclidean motion. Fix those motions continuously using a small common material frame. Suppose the neighboring open pieces have position functions extending real analytically across each incident analytic edge from their own side. There is no requirement that their analytic extensions through an edge agree.

**Noncharacteristic passage.** Suppose one open piece is already fixed. If along a subarc of its common edge with the next piece the initial normal curvature of the edge tangent is nonzero, the entire connected next analytic piece is fixed. In analytic edge coordinates $(s,v)$ with $v=0$ on the edge, use the normal chosen from the common ordered first derivatives. The position and both full spatial jets coincide there by $C^2$ regularity. Writing $b$ for the second fundamental form, the Gauss equation gives
$$
 b_{vv}=(K\det g+b_{sv}^2)/b_{ss}.
$$
The two Codazzi equations then give $\partial_v b_{ss}$ and $\partial_v b_{sv}$ in terms of the current entries, their tangential derivatives, and known coefficients of $g$. The nonzero $b_{ss}$ makes this an analytic normal-form Cauchy system. Its analytic uniqueness follows also by differentiating it repeatedly in $v$. The common first and second forms and the common edge frame give the same positions on an exterior neighborhood by the Gauss–Weingarten equations. The identity theorem for analytic functions propagates this equality across the connected piece. This argument uses only a one-sided analytic extension and the actual metric of that side.

**A curved edge of a flat plate.** A second passage is possible if the fixed piece is planar and the signed geodesic curvature of the edge is nonzero on a subarc. Align the fixed plane with height zero and take analytic Fermi coordinates $(s,v)$ on the adjoining side with $g=dv^2+J(s,v)^2 ds^2$, $v$ increasing into that side and $J(s,0)=1$. Write $c=J_v(s,0)$, so the sign of $c$ is the one used below. The normal height $z$ vanishes through second order on the edge. Its exact Darboux equation is
$$
 \det(\nabla^2_g z)/\det g=K(1-|dz|_g^2).
$$
If the initial height has lowest nonzero normal Taylor term $a(s)v^m$, work on a smaller subarc with $ac\ne0$. Here $m\ge3$ and the leading terms in the $vv,ss,vs$ components of the covariant Hessian are
$$
 m(m-1)av^{m-2},\qquad J J_v m a v^{m-1},\qquad O(v^{m-1}).
$$
Consequently the first curvature term is $c m^2(m-1)a^2v^{2m-3}$. Every second analytic height with the same $g$ has the same $m$ and the same leading coefficient up to one sign on the subarc. After choosing this sign, suppose its first difference is $b(s)v^n$, $n>m$. The coefficient of $v^{m+n-3}$ in the difference of the two Darboux equations is
$$
 c\,mn(m+n-2)ab .
$$
Indeed it comes from the two diagonal Hessian cross-products. The off-diagonal product starts one order later and $K$ times the change of $|dz|^2$ starts later still. The displayed coefficient cannot vanish where $b\ne0$. Thus every normal Taylor coefficient agrees. If the initial height instead vanishes identically on the adjoining analytic piece, then $K=0$ there, and the same first-coefficient argument prevents any finite-order nonzero analytic height. In either case equality of analytic germs gives $z_t=z_0$ or $z_t=-z_0$.

Near the edge, $g-dz^2$ is positive and is the metric induced by the horizontal coordinates. Two planar local isometries of this same metric differ by a plane rigid motion. The common curved edge supplies three noncollinear fixed points, so this motion is the identity. The resulting alternative on the entire connected piece is precisely reflection in the plate. Continuous time selects the initial alternative: at any material point where $z_0\ne0$, the height can only take the two values $\pm z_0$. Planar pieces coincide for both alternatives.

It suffices for one of these passages to apply on an open subarc of each edge along a chain of pieces. In particular a construction that holds an open polar patch rigid can only realize a continuously moving prescribed waist on the same exact metric if propagation fails before that waist. Typical exceptions to check explicitly include characteristic interfaces, straight edges of planar parts, and position functions flat to all orders at a seam without analytic continuation. The statement does not give a general rigidity theorem for $C^2$ immersions, a common partition for moving cells, or any quantitative estimate for nonzero metric error. It applies separately after the spatial formulas, registration, edges and exact common metric have been specified.
