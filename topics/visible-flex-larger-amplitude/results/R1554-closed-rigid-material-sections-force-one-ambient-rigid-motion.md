# Closed rigid material sections force one ambient rigid motion

**Status: proved.** Let $\gamma:S^1\to\mathbb R^3$ be a $C^2$ regular closed curve. A Euclidean Killing field means $W(x)=p+\omega\times x$. Say it is normal to the material curve when $W(\gamma(q))\cdot\gamma'(q)=0$ everywhere; the field may vanish at individual points. For a nonplanar $\gamma$ the vector space of such fields has dimension at most one. For a planar $\gamma$, every such field restricts to vectors along its plane normal.

To prove the dimension assertion suppose there are independent fields. If their angular vectors are linearly dependent, a nonzero constant translation is in their span. Normality to that translation confines $\gamma$ to one plane. This also covers two translations. Otherwise choose linear combinations of the fields, orthogonal spatial axes and the length of the combinations so their angular vectors are $e_x,e_y$. A horizontal displacement of the origin cancels both constant vertical entries. Translation in $z$ cancels the skew part of the remaining two-by-two horizontal constant matrix, and an oriented horizontal rotation, applied also to the pair of angular generators, diagonalizes its symmetric part. The two fields take the form
$$
(a,-z,y),\qquad (z,b,-x)
$$
with real $a,b$. At a point with $dz/dq=0$, the two normality equations on $(x',y')$ are homogeneous with determinant $ab+z^2$. Since $\gamma$ is regular this determinant must vanish at every maximum and minimum of $z$. If $z$ is nonconstant, necessarily $ab<0$, and its two extreme heights are $-d,d$ with $d=\sqrt{-ab}$.

Inside $-d<z<d$, the height is a local regular coordinate. The normality equations reduce to
$$
\frac{d}{dz}\binom{x}{y}=
\frac{z I+\begin{pmatrix}0&-b\\a&0\end{pmatrix}}{z^2-d^2}\binom{x}{y}.
$$
Diagonalizing the constant matrix gives scalar equations $v'=v/(z-d)$ and $v'=v/(z+d)$. Each component is a constant multiple of $z-d$ or $z+d$. The corresponding spatial arcs are line segments. If a parameter interval lies entirely at either exceptional height $z=\pm d$, the horizontal derivative there lies in the one-dimensional kernel of the fixed rank-one horizontal matrix, so this too is a straight arc. These open sets together are dense: outside the interiors of the two exceptional level sets, any neighborhood either contains an ordinary level or is itself contained in an exceptional level set. Thus $\gamma'\times\gamma''=0$ everywhere by $C^2$ continuity. The unit tangent of a regular curve with zero curvature is constant, which is impossible on a closed regular curve. The other case $z$ constant already gives a planar curve.

For a planar curve, its field's projection into its own plane is a planar Killing field $p_\parallel+\omega_\perp Jx$. A nonzero projected translation normal to the curve would confine it to a straight line. For a nonzero planar rotation about $a$, normality requires $\gamma'$ to be parallel to $\gamma-a$ off $a$. The curve lies in radial lines on these open arcs and has zero curvature there. Since regularity forbids the curve from being constant at $a$ on an interval, continuity again forces zero curvature throughout. This proves the planar assertion. Simplicity of the original closed curve was not required.

## Consequence for a continuous closed-section sweep

Let $I$ be an interval and $F_t:I\times S^1\to\mathbb R^3$ a time family of $C^2$ immersions, continuous in the strong spatial $C^2$ topology on compact subannuli. Suppose all $F_t$ induce the same complete three-component material metric. Assume for each $u\in I$ and every time the entire *same material* section $q\mapsto F_t(u,q)$ is congruent to $q\mapsto F_0(u,q)$ point by point in its labels. No circularity, planarity, uniform angular degree, constant cross-section profile or differentiability in time is assumed. Then for every time the entire annulus differs from $F_0$ by one ambient Euclidean rigid motion.

Locally in $u$ choose three fixed labels giving noncollinear initial points. A regular closed curve cannot be contained in a line, so the choice exists at every $u$ and persists on a neighborhood. The unique proper rigid map determined by the three *oriented frames* of these triples is $Q_t(u)x+b_t(u)$, $C^1$ in $u$ and continuous with that derivative in time. At a planar section this map realizes the given congruence of every labelled point, even if that congruence was initially presented using an improper spatial motion. At a nonplanar section choose a fourth label giving nonzero oriented tetrahedron volume. Its sign relative to the initial section is continuous and cannot change from the initial sign through congruent sections. The same proper map therefore realizes the full congruence there too. The local maps agree on overlaps by the uniqueness from three noncollinear points.

Define the angular skew operator $K_t=Q_t^{-1}\partial_uQ_t$ and $p_t=Q_t^{-1}\partial_u b_t$. In the reference frame the difference in the $u$ derivatives of the two embeddings is precisely $W_t(F_0)=p_t+K_t F_0$. The common mixed and longitudinal Gram rows give, pointwise in $q$,
$$
W_t(F_0)\cdot\partial_qF_0=0,\qquad
2\partial_uF_0\cdot W_t(F_0)+|W_t(F_0)|^2=0 .
$$
Fix $u$. For a nonplanar section the first equation confines $W_t$ to a space of dimension at most one. In the one-dimensional case evaluate the second equation at a point where the generating field is nonzero. Its scalar coefficient in $W_t$ then lies in a fixed set of at most two real numbers. Continuity in time and $W_0=0$ force it to vanish. A nonzero Killing field cannot vanish on an entire noncollinear section. In the planar case, at each fixed $q$ the value of $W_t$ lies along the fixed plane normal, and the same two-root argument pointwise yields $W_t(F_0)=0$ throughout that section. Subtracting its values at three noncollinear points shows that $K_t=p_t=0$. Therefore $\partial_u Q_t=\partial_u b_t=0$ along the whole connected interval. The claimed single ambient congruence follows.

This theorem permits a varying profile between adjacent material sections, but each section must be rigid through time. The [two-mode physical annulus](R1554-two-resonant-angular-modes-give-an-axial-first-stroke-and-a-strict-second-order-obstruction.md) has no such restriction on candidate nonlinear solutions. The earlier T-net theorem concerns preservation of a different parametrized class. [R1552](R1552-closed-varying-profile-t-nets-are-class-rigid.md)
