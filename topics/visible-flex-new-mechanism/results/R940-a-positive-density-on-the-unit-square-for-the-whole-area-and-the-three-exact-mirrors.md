# A positive density on the unit square for the whole area and the three exact mirrors

## A direct registration by conditional integrals

**Proved.** Suppose a compact path of spatial $C^{1,\alpha}$ metrics on the material sphere, continuous in that norm, has three coordinate reflections, common area, and common length for each of the twelve edges of the mirror graph $E$. Fix one member as reference. A positive scalar density on the unit square, with both marginals one and four prescribed boundary functions, gives a registration between the reference and each member. There are such densities varying continuously along the path. They give spatial $C^1$ diffeomorphisms, with the **full reference metric on all three mirrors and the reference area measure on the whole sphere**. Each path so constructed below can be approximated uniformly in spatial $C^1$ by paths continuous in spatial $C^2$, retaining those exact constraints.

The density constraints are convex. They permit interior changes by any function of zero marginal integrals and zero boundary values, subject to positivity and the regularity specified below. No general bound on shear is asserted. The point of the construction is to impose all the area and mirror requirements before measuring the shear, while leaving a scalar two-variable function to optimize.

### Two coordinates from different surfaces

Work on one octant. Let $r\in[0,1]$ be round distance from the pole divided by $\ell=\pi/2$ and $\phi\in[0,\ell]$ the angle between the meridians. Use $(R,\theta)$ in the other copy. Normalize each area to one on the octant. Denote its density against $dr\,d\phi$ in the reference by $f$ and against $dR\,d\theta$ in the other member by $g$. Dependence on time is suppressed.

Set
$$
 M(r)=\int_0^\ell f(r,z)\,dz,\quad
 B(\theta)=\int_0^1 g(u,\theta)\,du,\quad
 X(r)=\int_0^r M,\quad Y(\theta)=\int_0^\theta B.
$$
Both $X,Y$ cover $[0,1]$ in increasing order. Write $x=X(r)$ and $y=Y(\theta)$. For a strictly positive continuous density $P(x,y)$ with
$$
                \int_0^1 P(x,z)\,dz=\int_0^1P(z,y)\,dz=1,
$$
solve first for $\theta$ and then for $R$ by
$$
 \frac{\int_0^\phi f(r,z)\,dz}{M(r)}=\int_0^{Y(\theta)}P(X(r),z)\,dz,
 \qquad
 \frac{\int_0^R g(u,\theta)\,du}{B(\theta)}
               =\int_0^{X(r)}P(z,Y(\theta))\,dz .                       \tag{1}
$$
The equations are single-variable increasing inversions with full range. The map on the open square is bijective by reversing these inversions. For differentiable data,
$$
  \theta_\phi=\frac{f(r,\phi)}{M(r) P(x,y) B(\theta)},\qquad
  \left.\partial_r R\right|_\theta=
                   \frac{B(\theta) P(x,y) M(r)}{g(R,\theta)} .
$$
Their product is the desired Jacobian. Conversely any such area registration for which the mixed coordinates $(r,\theta)$ are regular and increase in the indicated directions induces the density $P$ of those two cumulative variables. Its marginals are uniform and conditional integration recovers (1).

### Boundary data from physical speeds

Write $e$ for the increasing map from reference waist angle to target waist angle, and $m_j$ for the maps on meridians $\theta_j=j\ell$, $j=0,1$. Each matches arclength from the corresponding initial endpoint. They are $C^{2,\alpha}$, with positive first derivatives and zero second derivatives at the ends by the mirror symmetries. Write $d_j=m_j'(0)$. Near the pole
$$
 f=r\,a(r,\phi),\qquad g=R\,b(R,\theta),\qquad
 a(0,\phi)=a_0,\quad b(0,\theta)=b_0 ,
$$
where the two positive regular factors are $C^{1,\alpha}$ on the closed rectangle and have vanishing first derivatives at the polar edge. This follows from the expression in smooth Cartesian polar charts and the reflections in both coordinates. Since the two meridians are orthogonal and the areas used in normalization agree, $a_0=b_0d_0d_1$. Define $\psi$ by mapping the unit direction at angle $\phi$ to the direction of $(d_0\cos\phi,d_1\sin\phi)$. Its inverse has derivative
$$
                (\psi^{-1})'(\theta)=
                \frac{d_0d_1}{d_1^2\cos^2\theta+d_0^2\sin^2\theta}.
$$
Use these four boundary densities:
$$
\begin{aligned}
 L_0(Y(\theta))&=\frac{(\psi^{-1})'(\theta)}{\ell B(\theta)},\\
 L_1(Y(\theta))&=\frac{f(1,e^{-1}(\theta))(e^{-1})'(\theta)}{M(1) B(\theta)},\\
 N_j(X(r))&=\frac{g(m_j(r),\theta_j)m_j'(r)}{B(\theta_j)M(r)} .
\end{aligned}                                                            \tag{2}
$$
Prescribe $P(i,y)=L_i(y)$ and $P(x,j)=N_j(x)$. Each has integral one by change of variables. At $x=0$ the limit in the third line is $b_0d_j^2/(B(\theta_j)\ell a_0)$, agreeing with $L_0(j)$. At the waist corners use $f(1,\theta_j)=g(1,\theta_j)m'_j(1)e'(\theta_j)$, again by the orthogonal mirror directions. Thus $c_{ij}=L_i(j)=N_j(i)$ are well defined.

Substitution into (1) gives the actual edge maps. In particular it matches the tangential metric, and the transverse entry will be determined by the area identity and orthogonality once the reflected maps are known to be regular.

## Positive extension with both marginals

For $i=0,1$, choose smooth functions $b_i$ on $[0,1]$ with integral zero and $b_i(j)=\mathbf{1}_{i=j}$. Use a smooth endpoint cutoff in $[0,1]$ supported within $\delta$ of $i$, constant one near $i$, and subtract a fixed smooth interior probability bump times the cutoff integral. Thus $b_i$ equals the cutoff plus $O(\delta)$ and is constant near each endpoint. Define
$$
 P(x,y)=1+\sum_i b_i(x)(L_i(y)-1)+\sum_j b_j(y)(N_j(x)-1)
                 -\sum_{i,j} b_i(x)b_j(y)(c_{ij}-1).                     \tag{3}
$$
The two marginal identities and all four traces follow immediately. Positivity is uniform for small $\delta$. Away from the strips $P=1+O(\delta)$. In exactly one strip it is a convex combination of one and the corresponding positive edge value up to $O(\delta)$. Where two strips meet with cutoff values $u,v$, the value is
$$
               1+(u+v-uv)(c_{ij}-1)+o(1).
$$
The weight is in $[0,1]$. All estimates are uniform by compactness and the joint continuity of (2), including its polar limit. Use one choice of endpoint functions for the whole family.
 

### An identity starting state

There is a useful version of (3) that gives the identity whenever the target equals the reference. Put $B_*(\phi)=\int_0^1 f(r,\phi)\,dr$, $Y_*(\phi)=\int_0^\phi B_*$, and define a fixed baseline
$$
                     P_*(X(r),Y_*(\phi))=\frac{f(r,\phi)}{M(r)B_*(\phi)} .
$$
It has the two required marginals. Replace the leading one in (3) by $P_*(x,y)$ and every subtracted one in parentheses by the corresponding boundary or corner value of $P_*$. The correction still has zero marginals. The positivity proof now uses the positive baseline in place of one. In any strip the baseline differs uniformly by $o(1)$ from its trace, and in a double strip from its corner. This is the version used for the path starting at the reference. In particular there is no arbitrary initial rearrangement left to undo.

## The reflected maps and the pole

For either version $\widehat P(r,\theta)=P(X(r),Y(\theta))$ is $C^1$ on the closed rectangle. At the pole use $m_j(r)/r=\int_0^1 m'_j(tr)\,dt$ in (2) and the factors $a,b$ to remove the vanishing radius. The first radial derivative of $\widehat P$ vanishes at both radial ends. At $r=0$ this uses $m_j''(0)=0$ and the first-derivative conditions on the factors. At $r=1$ it uses $m_j''(1)=0$ and reflection at the waist. Angular derivatives vanish at both angular ends by the analogous symmetries. The same assertions apply to the baseline, using $Y_*^{-1}\circ Y$ in its argument. In particular the composed density need only be differentiable in $r$, with no bounded derivative with respect to $x$ required at zero. These regularity and endpoint derivative conditions also suffice for arbitrary strictly positive densities with the prescribed traces and marginals in the subsequent argument.

At either meridian formula (1) has $\theta$ fixed there, and the angular derivative of $R$ vanishes by differentiating the second equation. At the waist $R=1$ and the radial derivative of $\theta$ vanishes by the first equation. Away from the pole, the two inversions have strictly positive derivatives and thus extend by reflection as $C^1$ maps with invertible derivative.

At the pole, divide the first equation by its removable radial factor before inversion. It gives $\theta(0,\phi)=\psi(\phi)$ and yields a $C^1$ angular function of $r,\phi$. Put $z=R/r$. The second equation becomes
$$
 z^2\int_0^1 t b(rzt,\theta)\,dt
   =B(\theta)\int_0^1 t\frac{M(rt)}{rt}\widehat P(rt,\theta)\,dt .
$$
Both sides are $C^1$ including $r=0$, and the left derivative with respect to $z$ at zero radius is $z b_0>0$. Therefore $z$ extends in $C^1$, with
$$
 z(0,\phi)^2=\frac{a_0}{b_0}(\psi^{-1})'(\psi(\phi))
                   =d_0^2\cos^2\phi+d_1^2\sin^2\phi.
$$
In Cartesian polar coordinates the map is $r z(\cos\theta,\sin\theta)$. Its leading term is the linear map $\operatorname{diag}(d_0,d_1)$ applied to $(r\cos\phi,r\sin\phi)$. The radial and $1/r$-scaled angular derivatives converge uniformly to the derivatives of that linear term because $z,\theta$ extend in $C^1$. This proves spatial $C^1$ regularity with invertible derivative at the pole. The opposite pole follows by reflection. All these statements depend continuously on time. The tangential equalities and the transported area now prove equality of the whole tensor on $E$.

## Approximating in the right regularity class

To retain the exact constraints while upgrading to spatial $C^2$, use the [area and mirror prescription](./R940-an-exact-area-form-and-the-sharp-transverse-mirror-comparison-by-material-Hamiltonian-flows.md). It gives a path $S_t$ of spatial $C^2$ registrations to the same reference area and the same reference tensor on $E$. Compose its round-area maps with the inverse of the reference member's map, so $S_t$ is the identity at that member. Denote the path from the baseline version of (3) by $T_t$. The relative path $S_t^{-1}\circ T_t$ is continuous in spatial $C^1$, preserves the reference area, fixes the three mirrors pointwise with identity derivative, and is equivariant. Conjugate by the fixed reference map to put this path on the sphere with constant multiple of round area.

The [spherical midpoint approximation](./R940-exact-spherical-midpoint-corrections-are-dense-with-the-whole-mirror-jet-fixed.md) extends to this $C^1$ input path. For clarity, the small-increment midpoint construction gives a $C^1$ divergence-free field, hence a $C^2$ Hamiltonian with vanishing entire two-jet along $E$. Uniform continuity of its second derivatives on the compact family gives $o(\delta^{2-k})$ for derivatives of order $k\le2$ in the mirror strips. Thus the same cutoff still converges in $C^2$. Polynomial approximation, the strict midpoint conditions and finite composition give convergence in $C^1$ by smooth area-preserving equivariant maps with the mirror first jet fixed. If the reference is at an interior time, apply the argument in both directions and join at the identity.

Conjugate back and compose with $S_t$. These are spatial $C^2$ approximants to $T_t$ retaining the two exact requirements. For another path given by (3) or by any allowed density with other starting data, join its starting density at the reference to $P_*$ by straight interpolation there. The positive marginals and all traces are preserved along that additional segment. Apply the same proof and restrict to the desired time range. This argument avoids assuming that a raw cumulative formula for a $C^{1,\alpha}$ area density itself gives two derivatives in the direction transverse to integration.

### A direct tensor test in the mixed coordinates

Take $(r,\theta)$ as independent variables away from the pole and solve the first equation in (1) for $\phi$ and the second for $R$. Pull the reference metric back by $(r,\theta)\mapsto(r,\phi)$ to a form $A$ and the target by $(r,\theta)\mapsto(R,\theta)$ to $C$. These have identical determinant because their area densities are both proportional to $M(r)P(X(r),Y(\theta))B(\theta)$. Thus a relative spectral bound of $\epsilon$ in this registration is equivalent to
$$
                  -\det(C-A)\le\frac{\epsilon^2}{1+\epsilon}\det A.
$$
The formula follows from the two reciprocal eigenvalues as in the midpoint test. It has no division by a small strain or subtraction of large near-equal traces. Each form can be evaluated by one-dimensional cumulative inversions and their first derivatives. A strict uniform bound passes to the spatial $C^2$ approximants. Finding an interior density giving that bound is a separate optimization problem.