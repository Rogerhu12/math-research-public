# R940B11. An ambient motion carrying actual labelled positions while preserving their spatial two-jets

Let $F_t$ be a $C^2$ family of closed surfaces on a compact time interval. Choose distinct labels $p_1,\ldots,p_k$. Write $x_i(t)=F_t(p_i)$ and prescribe $C^2$ target paths $y_i(t)$ with $y_i(0)=x_i(0)$. Assume that the $x_i(t)$ are pairwise distinct at each time, and likewise for the $y_i(t)$. These assumptions concern the selected points. The following construction gives a $C^2$ family of ambient diffeomorphisms $A_t$ with $A_0=I$. In a neighborhood of each $x_i(t)$ the map $A_t$ is exactly the translation by $y_i(t)-x_i(t)$. Consequently the corrected surface has the prescribed marked positions and exactly the original first and second spatial derivatives at the selected labels. Embeddedness of the whole input at time $t$ implies embeddedness of its whole transformed slice. Reach needs further control.

## Three explicit fibre translations

For each source and target pair take the two unit directions of its joining chord throughout time. Their finite union has area zero on $S^2$. Indeed, each direction is a $C^1$ curve on the compact interval, since its defining chord never vanishes, and its image can be covered by order $1/h$ spherical disks of radius order $h$. Exclude also the finitely many great circles perpendicular to the initial source chords. Choose a unit vector $e$ outside this union. Write $P=I-ee^T$ and $s(x)=e\cdot x$. Every two projected source positions $Px_i(t)$ have positive separation, as do every two projected targets $Py_i(t)$. By compactness both separations have positive uniform minima. The initial heights $l_i=s(x_i(0))$ are distinct.

Choose smooth cutoff functions supported in disks of radius less than half the respective minimum separations, equal to one on concentric disks of half that radius. Write $b_i^x(w,t)$ for such a cutoff centered at $Px_i(t)$ and $b_i^y(w,t)$ for the one centered at $Py_i(t)$. Use the same construction on the line to obtain functions $d_i(s)$ equal to one near $l_i$ and supported in disjoint intervals about them. In coordinates $(w,s)=(Px,e\cdot x)$ take in order
$$
(w,s)\longmapsto\left(w,s+\sum_i b_i^x(w,t)[l_i-e\cdot x_i(t)]\right),
$$
$$
(w,s)\longmapsto\left(w+\sum_i d_i(s)P[y_i(t)-x_i(t)],s\right),
$$
$$
(w,s)\longmapsto\left(w,s+\sum_i b_i^y(w,t)[e\cdot y_i(t)-l_i]\right).
$$
Each added function is independent of the fibre coordinate to which it is added. Its negative gives the exact inverse, regardless of its magnitude. Each determinant is one. All displacement coefficients vanish at the initial time. At $x_i(t)$ the three successive images have coordinates $(Px_i,l_i),(Py_i,l_i),(Py_i,e\cdot y_i)$. The cutoffs equal one on open cores around these intermediate points, and all other cutoffs there vanish. The composed mapping is therefore a translation on an open neighborhood. If the source and target data are periodic with matching time derivatives, the family has the corresponding periodicity. No choice of angular branches along time is needed.

For numerical proposals, fixed positive widths and any fixed axis always define three global diffeomorphisms even if their supports overlap. Exact transport at a particular phase requires the indicated separations there. Thus one may choose the axis and widths from the actual endpoints and obtain an exact endpoint interpolation while leaving intermediate-phase interpolation to measurement. The three global ambient maps are still defined at every other phase. In contrast, all-time point and jet interpolation requires the all-time disjointness used above.

## Two concrete uses on the B material sphere

One choice is $y_i(t)=F_t(\Phi_t p_i)$, for a smooth material family such as the rotations of the global B sphere chart. If $F_t$ is embedded and $\Phi_t$ is a diffeomorphism, both sets are automatically distinct within each phase. The endpoint positions agree exactly with the prescribed material action there. Thus any certified single chord or the two weighted rigid-component witnesses at those labels are also valid for the resulting physical motion. This construction retains the original physical tangent matrices at the selected points, even when the material pullback alone has badly distorted their Gram matrices.

A second choice uses only two originally distant labels. Put $d=|x_1(0)-x_2(0)|$ and choose $0<c<1$. At the terminal phase put the two target points symmetrically about their original terminal midpoint with separation $cd$ along their terminal chord. A smooth positive scale times the two instantaneous displacements from their midpoint gives a collision-free path to these positions. For example, interpolate the scale from one to $cd/|x_1(1)-x_2(1)|$ by a quintic clock with flat first and second derivatives at both ends. In the terminal configuration every orthogonal map and translation leaves uniform labelled displacement at least $(1-c)d/2$, by the reverse triangle inequality. For $c=0.30$ this is $0.35d$ in true length units. To conclude the required $0.3D_0$ from this particular witness one still needs $D_0\le7d/6$.

Each transported core retains its two principal curvatures and its full three-component metric relative to the old fixed metric. Between cores, both derivatives of the actual finite spatial maps must be composed and the actual new Gram, principal values, two orders of both normal balls and material alignment re-evaluated. The initial body is unchanged. Preservation of the jets at selected points supplies neither a uniform reach bound nor a continuous new metric bound. The strict unlabelled congruence gap remains a separate requirement. [Original B material atlas and labelled chord](R940B11-large-material-rotations-of-the-complete-sphere-and-the-best-single-labelled-chord.md)

## Preserving an existing marked first variation in one of the proposed paths

Choose the same fixed cutoff profile and width at $Px_i(t)$ and $Py_i(t)$ for each index in the first and third stages. If $y_i=x_i$ for all $i$, the second stage is the identity and the third is the inverse of the first, even when $x_i$ has already moved. On compact input sets the resulting three-stage composition therefore differs from the identity by at most $C\max_i|y_i-x_i|$ in position, by smooth dependence on the target centers and displacement coefficients on that compact set. A uniform bound for the spatial two-jet follows as well for smooth cutoffs, or cutoffs whose second derivatives are Lipschitz. Strictly positive fixed widths are used here. If the new target displacements start at order $z^2$ in the original geometric parameter $z$, all the marked first position derivatives of the donor are retained. In the actual B first segment with $J$ segments, $z=S_5(Jt)/J$ and $S_5(t)^2=O(z^2)$, where $S_5(t)=10t^3-15t^4+6t^5$. The squared clock still achieves the complete target displacement at the end. Hence the recorded nonzero signed first variation of the four non-Lipschitz marker positions, when the donor has that result and its registered regularity assumptions hold, is preserved by this particular ambient change. The other unsquared transport proposals and any additional Cartesian correction have their own first variations.


## A whole-diameter upper bound from area and reach

Let $\Sigma$ be a connected closed embedded $C^2$ surface in $\mathbb R^3$, let $\Omega$ be its bounded interior, and let $A,D,r$ be its area, Euclidean diameter and reach. Then
$$
 A\ \ge\ 2\pi rD. \tag{4}
$$
For a round sphere there is equality. The argument uses the bounded component of the complement and applies without convexity.

Fix $0<s<r$ and write $K_s=\{x\in\overline{\Omega}:\operatorname{dist}(x,\Sigma)\ge s\}$. The set $K_s$ is path connected. In the closed inner collar of width $s$, write a point as $p-u n(p)$ with $n$ the outward normal and $0\le u\le s$. Send it to $p-s n(p)$, and fix every point at distance at least $s$. Unique nearest points in the normal tube give a continuous retraction of the path connected solid $\overline\Omega$ onto $K_s$. Every closed ball of radius $s$ with center in $K_s$ is contained in $\overline{\Omega}$. In particular $2s\le D$, since the diameters of $\Sigma$ and of its filled solid agree. A maximizing pair in the solid lies on its boundary, as either interior endpoint could move farther from the other.

Choose a diameter pair $P_-,P_+$ and put $e=(P_+-P_-)/D$. Every point of the solid lies between their two support planes normal to $e$, by the diameter bound. Smoothness gives outward normals $-e$ and $e$ there. The interior ball centers $P_-+se$ and $P_+-se$ belong to $K_s$ and are joined by a path of ball centers. In the orthogonal projection onto $w^\perp$ their separation is
$$
 \ell=(D-2s)\sqrt{1-(w\cdot e)^2}.
$$
The projection of the open solid contains an open radius-$s$ disk at each projected path center. In coordinates along the chord joining the projected endpoints, every section between them contains an interval of length $2s$, by continuity of the center coordinate. The two open half-disks at the outside ends contribute a further $\pi s^2$ in disjoint strips. When $\ell=0$ use one disk. Thus the projected area is at least $\pi s^2+2s\ell$. More generally the same proof works with any two members of $K_s$.

Write $p_w$ for this projection. For almost every point in $p_w(\Omega)$, the line parallel to $w$ through it meets $\Sigma$ at least twice and transversely. The line enters some open interval of the bounded solid and must leave that interval. The critical values of $p_w|_\Sigma$ have planar area zero. The surface area formula therefore gives
$$
 \int_\Sigma |w\cdot n|\,dA\ \ge\ 2\,|p_w(\Omega)|.
$$
Average over uniformly distributed unit $w$. The spherical means of $|w\cdot n|$ and $\sqrt{1-(w\cdot e)^2}$ are $1/2$ and $\pi/4$, by integrating the uniform variable $w\cdot e$ on $[-1,1]$. It follows that $A\ge4\pi s^2+2\pi s(D-2s)=2\pi sD$. Let $s$ increase to $r$ to obtain (4). The complementary [whole-tube estimate](R938-a-terminal-diameter-forced-by-the-whole-area-and-the-two-ordered-normal-balls.md) gives a lower bound on the phase diameter under its hypotheses.

For the present displacement problem write $D_0$ for the initial diameter. Suppose the initial surface meets the true reach requirement $r_0\ge\alpha D_0$, and its full induced metric satisfies $h_0\preceq(1+\eta)g$ for the specified positive material metric. Applying (4) to the initial surface gives
$$
 D_0\le\sqrt{\frac{(1+\eta)\operatorname{area}_g}{2\pi\alpha}}.
 \tag{5}
$$
For the B branch with $g=F_0^*\langle\, , \,\rangle$, the initial area factor uses $\eta=0$. A pair of initial chord length $d$ carried to distance $cd$, $0\le c\le1$, forces $\delta_{\rm mat}\ge (1-c)d/2$ by the triangle inequality for every rigid alignment and either orthogonal component. If $\alpha=.1$, and an actual upper integral for $\operatorname{area}_g$ makes the right side of (5) at most $(1-c)d/.6$, the chord suffices for the required $.3D_0$. An independent true upper bound on $D_0$ can be used in place of (5). For example, if the sampled initial labels form a physical $\varepsilon$-net, then $D_0\le d_{\rm sample}+2\varepsilon$ by the triangle inequality. Each of these conclusions specifies the coverage, area or rolling information it uses. A sampled area, a sampled diameter, or finite checks of rolling alone do not supply those premises.


## A unit-speed spatial contraction of a terminal marked chord

There is a second global ambient construction for two labels. It keeps every line parallel to their terminal chord parametrized by arclength. Let $p_-,p_+$ be the actual terminal donor positions, $L=|p_+-p_-|>0$, $e=(p_+-p_-)/L$, and let $(e,v,w)$ be a fixed orthonormal frame. Use the spatial coordinate $s=(x-p_-)\cdot e$. Choose $0\le h\le1$ smooth, supported in $(0,1)$ and nonzero. Define $M_j(u)=\int_0^u h(q)^j\,dq$ and $I_j=M_j(1)$ for $j=1,2$, taking $h=0$ outside $(0,1)$. For $0\le a<1$ let $J=1+a^2I_2$ and determine $u$ from
$$
 s=L\frac{u+a^2M_2(u)}{J}.
$$
This change maps $\mathbb R$ increasingly onto itself. Define an axial position $Z$, a transverse radius $b$ and an angle $\phi$ by
$$
 Z=L\frac{u-a^2M_2(u)+a^2I_2}{J},\qquad
 b=\frac{LaI_1}{\pi J},\qquad
 \phi=2\pi M_1(u)/I_1.
$$
Put $\Gamma(s)=Z e+b[\sin\phi\,v+(1-\cos\phi)w]$. The full spatial map is
$$
 \Psi_a(x)=x-s e+\Gamma(s).
 \tag{6}
$$
The two marked positions $p_\pm$ are translated on open neighborhoods. The terminal chord has length $L(1-a^2I_2)/(1+a^2I_2)$ and the midpoint is fixed. The transverse displacement closes because $\phi(1)-\phi(0)=2\pi$. Either sense of this transverse turn can be chosen by replacing $w$ by $-w$. In particular, prescribe a length $\rho L$, where $(1-I_2)/(1+I_2)<\rho\le1$, and take $a^2=(1-\rho)/[(1+\rho)I_2]$. Any given $\rho>0$ can be reached with a sufficiently broad nearly unit profile.

Differentiation in the actual spatial variable $s$ gives
$$
 \Gamma'= k e + l(\cos\phi\,v+\sin\phi\,w),\qquad
 k=\frac{1-a^2 h^2}{1+a^2 h^2},\quad
 l=\frac{2a h}{1+a^2 h^2},\quad
 k^2+l^2=1.
$$
Thus all axis-parallel lines remain unit speed. Their images are translates of this same curve. As $k\ge(1-a^2)/(1+a^2)>0$, the true output axial coordinate $Z$ has an increasing smooth inverse on the full real line. After recovering $s$ from $Z$, subtract the known transverse shift. This proves that (6) is a diffeomorphism of all of $\mathbb R^3$. For a physical tangent vector $U$, writing $U_s=U\cdot e$, $U_\perp=U-U_s e$ and $m=\cos\phi\,v+\sin\phi\,w$ yields the exact identity
$$
 |D\Psi_a U|^2-|U|^2=2l U_s(m\cdot U_\perp).
 \tag{7}
$$
The three squared singular values of $D\Psi_a$ are $1-l,1,1+l$. Consequently the longitudinal and transverse subspaces each retain their own metric, while their mixed products can change substantially at a finite contraction. The construction permits testing these mixed products throughout the actual surface.

For an existing $C^2$ spatial surface $Y$ put $d(s)=\Gamma(s)-se$, $s_i=e\cdot Y_i$, $s_{ij}=e\cdot Y_{ij}$. The five derivatives accompanying its position are
$$
 (\Psi_a Y)_i=Y_i+d' s_i,\qquad
 (\Psi_a Y)_{ij}=Y_{ij}+d' s_{ij}+d''s_i s_j.
$$
All are derivatives of the position in (6). The proposal uses $a(t)=a_1 S_5(t)$ or $a_1 S_5(t)^2$ with the terminal frame fixed in world space. Hence the initial transformation is the identity. Both formulas are smooth in $a$ at zero, and the second preserves the initial first variation in the B geometric clock used above. For a prescribed contraction $cd$ of the *initial* material chord $d$, choose $\rho=cd/L$ from the actual terminal donor chord. At all intermediate phases apply (6) to the true donor shell at that phase. The two labels need coincide with the two chosen end neighborhoods only at the terminal phase. This construction gives a physical input for the distributed Cartesian correction. The original and corrected whole metric, curvature and ordered normal balls still require their actual bounds.
