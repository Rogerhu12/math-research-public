# R850. Exact angular Gram by balancing the transverse projection while holding the physical axial position fixed

Use the R743 material and R750 hard pieces, with a given complete two-sided world field $B=(X,Y)$, $Y\in\mathbb C$. The complex coordinate denotes the two actual transverse Cartesian coordinates. The source requires $g_{ss}=h^2>0$ at the true material arclength label $s\in\mathbb R/P\mathbb Z$. The proper rigid R750 phase rotation fixes the axial direction. All operations below occur before folding the true world field for observation on the two material halves. R821/R827 vary a three-dimensional tangent. R849 retains a quartic angular remainder even on its explicit coupled reference. Here the same scalar position $X$ is held pointwise throughout the transverse operation.

## 1. A quantitative center on the full material circumference

Suppose $|X_s|<h$ and $Y_s\ne0$. Put $w=(h^2-X_s^2)^{1/2}$, $t=Y_s/|Y_s|$, and let $\mu$ be the probability measure on the unit circle obtained from $w\,ds/\int w$ by $t$. The following argument applies also to positive quadrature masses counted with their full multiplicities. Assume no atom has mass at least $1/2$. Compactness then gives $\delta>0$, $\gamma>0$ such that every arc $|t-\xi|<\gamma$ has mass at most $1/2-\delta$. Indeed a countersequence of shrinking arcs and converging centers would put mass at least $1/2$ at the limiting point, by continuity from above on compact arcs.

For $|a|<1$ define
$$
 m_a(t)=\frac{t-a}{1-\bar a t},\qquad
 J(a)=\int\log\frac{|t-a|^2}{1-|a|^2}\,d\mu .
$$
In the disk metric $4|da|^2/(1-|a|^2)^2$, along the geodesic from $a$ with initial direction $\xi$ in the frame $b\mapsto(a+b)/(1+\bar a b)$, the first derivative at unit speed is $-\int\Re(\bar\xi m_a)\,d\mu$ and the second is $\int[1-\Re(\bar\xi m_a)^2]\,d\mu$. These identities follow at $a=0$ by twice differentiating at $b=\xi\tanh(l/2)$, then at every $a$ since each integrand changes only by an additive constant under the disk automorphism. The second derivative is strictly positive: otherwise the measure is supported on two points, contrary to the atom bound. To obtain a uniform inner disk, write $a=r\xi$ and use
$$
 1+\Re(\bar\xi m_{r\xi}(t))=\frac{(1-r)^2(1+\Re(\bar\xi t))}{(1-r)^2+r|t-\xi|^2}.
$$
The mass on the $\gamma$-arc contributes at most $2(1/2-\delta)$; the complement contributes at most $2(1-r)^2/(r\gamma^2)$. For $r\ge1/2$ with $2(1-r)^2/(r\gamma^2)<\delta$, the outward derivative is at least $\delta$. Thus $J$ is proper towards the whole ideal boundary and has exactly one minimum $a$, with $\int m_a\,d\mu=0$. Integrating the uniform outward derivative in hyperbolic arclength proves the properness assertion. This establishes the nondegenerate chart throughout the stated domain and gives a compact bound whenever the arc margins are uniform. The assumptions are sufficient. Measures on one or two directions, vanishing transverse speed and $|X_s|=h$ do not receive an implicit-coordinate certificate from this argument.

At the root the real differential of $\int m_a$ with respect to the complex parameter $v$ is
$$
 D_a(v)=\frac{-v+\left(\int m_a^2\,d\mu\right)\bar v}{1-|a|^2}.
$$
This follows by substituting $t=(a+m_a)/(1+\bar a m_a)$ in the quotient rule; all terms linear in $m_a$ vanish upon integration. The two positive singular values are $(1\pm|\int m_a^2|)/(1-|a|^2)$. In particular they are nonzero. With a continuous compact family satisfying the strict conditions they have a uniform lower bound by continuity and uniqueness. The full residual, both singular values and the actual chart radius can also be measured independently for a finite family. For any physical derivative or control $\partial$, set $G=\int w\,m_a(t)\,ds$. The exact root satisfies
$$
 a_\partial=-G_a^{-1}G_\partial,\qquad
 a_{\partial\partial}=-G_a^{-1}
 [G_{\partial\partial}+2G_{\partial a}a_\partial+G_{aa}[a_\partial,a_\partial]] .
$$
Mixed derivatives follow by polarization. All integrals are at the original material label. The elementary derivatives include $w_\partial=(hh_\partial-X_sX_{s,\partial})/w$ and $t_\partial=(Y_{s,\partial}-t\Re(\bar tY_{s,\partial}))/|Y_s|$. For fixed $a$, $d_t m=(1-|a|^2)dt/(1-\bar a t)^2$, and $d_a m=[-v+m_at\,\bar v]/(1-\bar a t)$. The normalization by $\int w$ need not be differentiated at a zero when the unnormalized $G$ is used.

## 2. One actual position, both collars and all three Gram components

Let $H(B_s,h,a)=w m_a(t)-Y_s$. On each genuine full ring $\int H\,ds=0$. Take
$$
 U(u,s)=\int_0^s H(u,v)\,dv,\qquad
 {\cal F}_\tau=(X,Y+\tau C(u)U).
$$
The mark is fixed transversely at every $u$. The axial position and all its derivatives remain exactly those of the input. The scalar $C$ is smooth, identically zero on open hard bands and identically one on the chosen active core. At $\tau=C=1$ one has $|({\cal F}_1)_s|^2=X_s^2+w^2=h^2$. On every transition write $D=\tau C U$ and retain literally
$$
 E_{\rm new}=E_{\rm old}+2\Re(\bar Y_uD_u)+|D_u|^2,\quad
 F_{\rm new}=F_{\rm old}+\Re(\bar Y_uD_s+\bar Y_sD_u+\bar D_uD_s),\quad
 G_{\rm new}=G_{\rm old}+2\Re(\bar Y_sD_s)+|D_s|^2 .
$$
Here $F$ in the middle is the mixed Gram entry. Both parameter endpoints, all angular labels, both hard open bands and their six jets concern this same position. On the core the other two equations are still present. Four observations on the two finite surfaces, curvature, both ordered normal-ball signs, grip, supports, the union diameter and the all-phase conditions keep the full original tests.

For $C^2$ parent and sufficiently smooth positive $h$ the continuous formula is $C^2$, even though $B_{uus}$ need not be available pointwise. To differentiate $G$ twice in $u$, separate the term $L\,\partial_s B_{uu}$ where $L$ is the real derivative of $w m_a$ in $B_s$. For the closed integral it equals $-\int L_s B_{uu}$, and on $[0,s]$ one retains both endpoints $[L B_{uu}]_0^s$. The remaining terms use $B_{us},B_{ss}$ and smooth $h$ through order two. The same rule applies to $H$ and $U$. Smooth periodic approximation in $C^2$ with fixed margins justifies the formulas and the implicit limit on a compact cover. Then $U_s=H,U_{ss}=H_s,U_{us}=H_u$, and $U_{uu}$ is the primitive with both endpoint terms. The six jets use these expressions and both derivatives of $C$ in the radial product rule. Positive quadrature on isolated material points does not justify this integration by parts for a generic $C^2$ field. The actual finite implementation instead differentiates its own literal position spline.

## 3. A nonplanar finite-amplitude field on the actual terminal turn

Take the genuine R743/R750 reference $Z$ on the turn $(.602+.174(.0005),.776-.174(.0005))$. Its full transverse tangent is $hT$ with $h=1+kQ$, and $T(s+P/2)=-T(s)$, $k(s+P/2)=k(s)$. These identities follow from the original registered upper/lower main lines and the identical two oppositely placed U turns. Insert a paired axial displacement on the true two shoulders
$$
 d(u,s)=.0003\lambda f(u)\{\chi(s)-\chi(s-P/2)\},\qquad X=Z_x+d ,
$$
where $\chi$ is precisely the two R846 bumps on the constant positive $k_*$ shoulder, and $f=[4v(1-v)]^3$ on $v=(u-.630)/(.742-.630)\in[0,1]$, extended by zero. It is $C^2$ with vanishing radial two-jet at both endpoints. At all amplitudes $0\le\lambda\le1$, on the four disjoint bump neighborhoods $h\ge1$ and $|d_s|\le .0003\,(8/\sqrt7)(6/7)^3/.009<.064$. Off the four neighborhoods $d_s=0$ and $h>0$ on the true source. Thus both real speed margins persist. The measure $w$ is half-periodic, and $t=T$ reverses on the other half, so the actual uncensored full-circle mean is zero at $a=0$. The directions include open arcs from the U components. Antipodal symmetry and that remaining positive mass exclude an atom of mass $1/2$. Each positive-phase ring with $f>0$ is nonplanar after closure: off the four bumps it contains a varying U arc in the plane of constant $X$, with noncollinear points since $t=T$ there, while $X$ takes a distinct value in an open bump. The closed ring and both radial shoulders remain on the same physical labels.

For a genuine arbitrary parent a separate controlled compact installation uses $B^\mu=B+\mu I(u)(Z-B)$, with $I=1$ on $[.622,.752]$ and zero for $u\le .605$ or $u\ge .770$. The paired axial displacement is a second independent amplitude. The transverse normalization is the third. Its compact cutoff $C=1$ on $[.630,.742]$ and zero off $[.624,.750]$. For $\mu=1$ the whole normalization region lies in the true reference installation; in both $C$ transitions the wave vanishes identically, so its reference correction is zero and the angular Gram is still exact. The outer parts of the installation transition involve the real parent and all three Gram terms. This is a construction on the actual target with the same original material and both prescribed open bands. The full case $\mu=0$ uses the genuine parent projection pointwise. For $\mu\ne0$ the reference installation explicitly changes the axial coordinate; the subsequent normalization still leaves the installed axial coordinate fixed pointwise. The three new controls all zero give the original field and every original column literally. A systematic fit must retain those columns through the installation and normalization as well.

## 4. Finite source and existing paid observations

A complete genuine R827 parent archive is available with the 3269-vector at phase one. Its pending inherited validation block and all recorded charges remain independently attributed to the original allocation. Every prior R829/R832/R835/R841/R842/R846/R849 coordinate is retained by zero extension when those optional donor archives have not run. The new controls can be evaluated at the true R827 field directly using these original objects. No completed R849 numerical state is required.

For implementation use nonnegative trapezoid weights on distinct ordered material subintervals of the complete periodic grid, including both marked ends. At each true material ring a finite iteration starts at $a=0$. With $m=\sum wt_a/\sum w$ where $t_a=m_a(t)$, take $a\leftarrow(a+m/4)/(1+\bar a m/4)$. Each step is a genuine disk automorphism applied to a point of modulus at most $1/4$. In exact arithmetic geodesic speed along this update is $d=2\operatorname{arctanh}(|m|/4)$ and the potential decrease is at least $|m|d-d^2/2$, since the directional Hessian is at most one. On a strictly admissible compact level set the iteration tends to the unique root. The numerical realization first uses this descent. It can then take damped disk Newton steps from the measured second moment with a recorded energy-decreasing line search. In the moving disk the real linear direction solves $v-\langle m_a^2\rangle\bar v=m$; the actual accepted disk update, its damping and both moment derivatives are retained. The stored finite computation reports its residual, determinant and actual step sequence; each actual parameter column differentiates every step of this finite sequence. A finite mean correction in the quadrature primitive makes its endpoint exactly periodic. It is reported separately from the exact continuum identity. Both radial and angular primitive tables define one actual periodic $C^2$ position per representation, whose derivatives are read from that same polynomial. Direct four-grid physics measures every remaining Gram entry including the angular row. The source estimate, data interpolation, finite quadrature and root iteration are distinct sources of measured discrepancy. An inadmissible normalized candidate leaves the zero-amplitude parent available.
