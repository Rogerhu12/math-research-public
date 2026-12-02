# R9006. A turning ring excludes every higher Fourier velocity in a twice differentiable fixed-metric path

Let an annulus of revolution have position
$$X(y,u)=(r(y)e_r(u),z(y)),\qquad r>0,\quad (r',z')=\ell(\sin\phi,\cos\phi),\quad\ell>0.$$
Assume the reference coefficients are smooth near an interior ring $y_*$ with $\sin\phi_*=1$, $\cos\phi_*=0$, $\phi'_*\ne0$. Suppose an actual family has expansion
$$X_q=X+qV+q^2W+o(q^2)$$
in the spatial $C^2$ norm, and its full material first fundamental form equals the fixed reference form for $q$ near zero. Assume the cylindrical-frame components of $V$ have finite Fourier support in $u$. The second-order field $W$ may have arbitrary angular support. Then every Fourier mode $m\ge2$ of $V$ is zero in a neighborhood of the ring. If this is the only horizontal ring on the annulus, all higher modes are zero on the entire annulus; an interior finite number of simple horizontal rings can likewise be crossed by local uniqueness. The remaining $m=0,1$ velocity is an ambient infinitesimal Euclidean motion. The same local conclusion holds if the parameter or coordinates give the other orientation of the radial tangent, after orienting the meridian coordinate. No time regularity follows from continuity alone, and vanishing nonrigid velocity at one time does not classify a continuous family or preclude a family with a higher-order start.

**First variation.** For each $m\ge1$ use the two real polarizations. Write one as
$$V_m=(A\cos(mu),-A\sin(mu)/m,J\cos(mu))$$
in the rotating cylindrical frame, and obtain the other by a phase shift of $\pi/(2m)$, allowing independent $A,J$ in the second copy. The angular component above follows from $\delta G=0$. The other two first-variation equations are
$$A'=-\frac{\ell}{r}[(m^2-1)\sin\phi\, A +m^2\cos\phi\,J],\qquad \sin\phi\,A'+\cos\phi\,J'=0.$$
The zero mode is exactly axial translation and rotation: its radial velocity is zero, its axial velocity is constant, and its azimuthal velocity is a constant times $r$. Remove these by a differentiable family of ambient rigid motions before taking the second variation. For $m=1$ the equations give $J'=r'J/r$ away from the ring and then everywhere by continuity, and $A'=-(J/r)z'$. Thus $J=c r$, $A=a-cz$. These two polarizations are precisely horizontal translations and rotations; remove these rigid velocities as well. After normalization only $m\ge2$ remain.

At the simple ring $A'_*=0$ from $\delta E=0$, then $A_*=0$ from $\delta F=0$. Differentiate both first-variation equations at the ring to obtain
$$A''_*=\frac{\ell_*}{r_*}m^2\phi'_*J_* = \phi'_* J'_*,\qquad J'_* = \frac{\ell_*}{r_*} m^2 J_*.$$

**The mean fixes the sign.** Let an overbar denote normalized angular integration and set $C=\overline{W\cdot e_r}$, $h=\overline{W\cdot e_z}$. The mean of the exact second-order $uu$ equation is $C=-\overline{|V_u|^2}/(2r)$. On each polarization $V_u$ has radial component $P\sin(mu)$, vertical component $Q\sin(mu)$, and azimuthal component zero, with $P=-(m-1/m)A$, $Q=-mJ$. Fourier orthogonality gives
$$C=-\frac1{4r}\sum(P^2+Q^2),\qquad
 C'_*=-\frac{\ell_*}{4r_*^2}\sum m^2(2m^2-1)J_*^2.$$
The sum counts both real polarizations for each positive order. The mean second-order $yy$ equation is
$$\sin\phi\, C'+\cos\phi\,h'=-\frac{\overline{|V_y|^2}}{2\ell}
=-\frac{1}{4\ell}\sum[(1+m^{-2})A'^2+J'^2].$$
At $y_*$ its left radial part and known quadratic part force
$$0=\frac{\ell_*}{4r_*^2}\sum_{m\ge2,\,\mathrm{pol.}}m^2(m^2-1)J_*^2.$$
Every term is nonnegative with strictly positive weight, so $J_*=0$ for all of them.

**Uniqueness through the ring.** Write $s=y-y_*$. The smooth first equation has the form $A'=O(1)A+O(|s|)J$, and the second equation away from zero gives $J'=O(1/|s|)A+O(1)J$. With $A(0)=J(0)=0$, on either side integration using the first equation's integrating factor gives $|A(s)|\le K|s|^2\sup_{|v|\le |s|}|J(v)|$ on that side. Integration of the second then bounds that supremum by $K'|s|$ times itself. Shrink the interval until $K'|s|<1$. Thus both functions vanish on that side. Ordinary linear uniqueness extends this solution wherever $\cos\phi\ne0$. Another simple horizontal ring can be crossed with the same zero-data argument. The result concerns the annulus; extension through adjoining cylindrical patches requires their own first-variation equations or boundary data.

**Consequence for the matched third/sixth-order closed coefficient field.** The matched solution has central $J_*=1$ in its third harmonic, so it cannot be the initial velocity in a twice differentiable fixed-reference-metric path through that surface of revolution. Its matched sixth harmonic cancels nonconstant angular terms only. A separate discovery in which $q$ is fixed once, an entire angular-mean target metric is chosen once, and successive approximations to that one target are tested is outside the hypothesis. This argument gives no such finite embedding.

The numerical reference and the finite coefficient experiments are recorded separately in [R9004](R9004-thick-resonant-closed-torus-reference.md) and the [two-order closed-position note](../notes/2026-12-02-fdae-resonant-twojet-closed-position.md). The proof above does not depend on their numerical shooting values.
