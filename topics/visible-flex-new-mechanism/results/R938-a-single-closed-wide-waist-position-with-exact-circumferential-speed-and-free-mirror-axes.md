# A single closed wide-waist position with the circumferential metric exact and both mirror axes free

Take the centered terminal wide waist with $R=.31,\ b=.21,\ \epsilon=.15$, true perimeter $2\pi$, and vertical half-height .01. Start upper-cap material arclength $t=0$ at the upper edge of that cylinder. The intended metric is $dt^2+p(t)^2du^2$. The radius $p$, the circumferential coordinate $u$, and every position below are shared through a phase family if an exact static cap is obtained. This gives complete closed trial positions and two residual functions; no zero of the residuals is asserted.

## A position defined from its registered tangent

Let $e_r(u),e_\theta(u),e_z$ be the ordinary fixed cylindrical basis. For real $\phi(t,u),\eta(t,u)$ odd in $u$ and $\pi$-periodic, put
$$
 e=\operatorname{sech}\eta\,(\cos\phi\,e_\theta-\sin\phi\,e_r)+\tanh\eta\,e_z .
$$
Every component of $e$ has zero mean: horizontal components change sign at $u+\pi$; the vertical component is odd. Write $\mathcal P$ for the periodic mean-zero primitive in $u$. With one scalar center height $z_c(t)$, define a single position on all upper meridians by
$$
 X=z_c e_z+p\,\mathcal Pe,\qquad
 W=p'\mathcal Pe+p\mathcal P e_t+z_c'e_z .
$$
This gives the exact circumference component $|X_u|^2=p^2$, including every angular frequency of the normalized $e$. Neither mirror-axis meridian is imposed separately. The remaining orthonormal-frame metric errors are exactly $|W|^2-1,\ W\cdot e$. For derivatives and curvature use
$$
 X_{uu}=p e_u,\quad X_{tu}=p'e+p e_t,\quad
 X_{tt}=z_c''e_z+p''\mathcal Pe+2p'\mathcal Pe_t+p\mathcal Pe_{tt}.
$$
These are derivatives of the same position. On the interior tube where the projected tangent stays nonzero and its horizontal azimuth relative to $e_\theta$ has a continuous periodic angle of the stated parity, this representation includes every such centered mirror-symmetric immersion with $|X_u|=p$. To recover it set $e=X_u/p$, use $\eta=\operatorname{arsinh}(e_z^{\rm comp}/|e_h|)$ and the continuous angular difference, and take $z_c$ as the true mean height. The parity chosen here is a construction constraint.

There is also a direct trace diagnostic at each latitude. Put $B=p'\mathcal Pe+p\mathcal Pe_t,\ H=e\cdot e_z,\ b_u=B\cdot e$, with the subscript on $b_u$ denoting its label. If $\int H^2>0$, the least-squares center velocity for the mixed row is $z'_c=-\int b_u H/\int H^2$, and its integrated squared minimum equals $\int b_u^2-(\int b_u H)^2/\int H^2$. If $H\equiv0$, the mixed row vanishes precisely when $b_u\equiv0$. These statements follow from one scalar quadratic and do not impose pointwise solvability of the meridional row. At a true zero differentiation in $u$ gives $T\cdot e_u=-p'$ for $T=W$; hence $|e_u|\ge|p'|$. Where strict, $T=-(p'/|e_u|)\,g\pm\sqrt{1-(p'/|e_u|)^2}\,(e\times g)$, $g=e_u/|e_u|$. The undivided two metric rows remain valid through equality.

## Genuine cylinder and regular nonumbilic pole

At the waist let $\alpha(u)$ be the turning angle of the true, untruncated smooth convex curve; $e_\gamma=(-\sin\alpha,\cos\alpha,0)$. Take $\phi(0,u)=\alpha(u)-u,\ \eta(0,u)=0$, their first two $t$-derivatives zero, $p(0)=1,\ p'(0)=p''(0)=0,\ z_c(0)=.01,\ z_c'(0)=1,\ z_c''(0)=0$. The primitive has precisely the original horizontal position since the centered waist has zero mean. These conditions give the actual prescribed two-jet of the entire cylinder, including $X_{uu}=\gamma''$. The angle decomposition permits the smooth plateau transitions of this true waist.

Let $r=T_0-t$ denote meridian distance from the unique upper pole. Require, with smooth remainders in $(r,u)$ up to the closed coordinate cylinder,
$$
 \begin{split}
 p&=r-K_0 r^3/6+O(r^4),\qquad
 z_c=z_P-\tfrac12 H_0 r^2+O(r^3),\\
 \phi&=O(r^2),\qquad
 \eta=a\,r\sin(2u)+O(r^2),\qquad K_0=H_0^2-a^2 .
 \end{split}
$$
Here $O(r^j)$ denotes an actual factor $r^j$ times a smooth function. The horizontal position is $r e_r+O(r^3)$, and the height is $z_P-\tfrac12 r^2(H_0+a\cos 2u)+O(r^3)$, because $\mathcal P\sin 2u=-\cos(2u)/2$. In the true Cartesian material coordinates $x=r\cos u,\ y=r\sin u$ each remainder and its first two Cartesian derivatives have orders $r^3,r^2,r$. This follows from $\partial_x,\partial_y$ being bounded combinations of $\partial_r,r^{-1}\partial_u$, with their differentiated coefficients of order at most $r^{-1}$. Thus the pole is a genuine regular $C^2$ point, with horizontal tangent plane and principal curvatures given by the quadratic coefficients $H_0\pm a$, up to global normal sign. Their product is exactly the intrinsic pole curvature $\lim(-p''/p)=K_0$. No round open subdisk is imposed. Reflection gives the lower pole and, together with the prescribed belt, a single closed $C^2$ map of a fixed sphere. Immersion away from the poles, embedding, and normal radius are separate checks.

For a trial chart smooth in $r,u$ through these orders the leading two nontrivial meridional metric coefficients also fix the horizontal tangent angle at order $r^2$. Put $h=H_0+a\cos2u$ and write $X_h=r e_r+r^3(f_r e_r+f_\theta e_\theta)+O(r^4)$, $\phi=r^2\phi_2+O(r^3)$. The $r^2$ coefficient of $|X_r|^2-1$ gives $f_r=-h^2/6$. Comparing the horizontal radial coefficient in $X_u=p e$ gives $f_r'-f_\theta=-\phi_2$; the same order in $X_r\cdot e=0$ gives $3f_\theta=\phi_2-hh'/2$. Consequently
$$
 f_\theta=-hh'/12,\qquad
 \phi_2=hh'/4=-\tfrac12 aH_0\sin(2u)-\tfrac14 a^2\sin(4u).
$$
The remaining angular coefficient $f_\theta'+f_r=-K_0/6-a^2\sin^2(2u)/2$ follows on substituting $K_0=H_0^2-a^2$. The indicated periodic primitive has no horizontal constant mode, so all horizontal coefficients agree. Thus an actual nonumbilic pole needs the displayed two angular modes even to match the first radial metric errors. Insert this fixed quadratic term and make the other horizontal angular inputs of order $r^3$ there. This sets the first metric coefficients without restricting the motion of the two meridians in the interior.

## Using a returned full ring and checking the whole carrier

The physical source [47048948420](https://github.com/Rogerhu12/math-research-public/actions/runs/47048948420) saved the real flat entrance in ring 80 of both archived prefixes at $t_B=.30912791102249393$ although later evolution stopped. The two stored positions have distinct finite residuals. Their actual $(X,X_t,X_u,X_{tt},X_{tu},X_{uu})$ can initialize the same-position angle fields by $e=X_u/|X_u|$, its derivatives, and the mean height. The resulting map is a new candidate. Compare all six jets to both old positions throughout the retained band and across the flat entrance before inferring physical agreement. Exact arclength normalization alone does not match the old $T$ or second shape.

The two mirrors and the reflected lower cap give central symmetry of the complete constructed image, so its diameter equals $2\max|X|$ rather than requiring an unknown pair of unrelated extremizers. If the two metric rows vanish and the image is embedded with reach at least $D/10$, the same $p$ supports a full material-phase family. Registered antipodal waist chords at phase separation $\pi/2$ give an alignment-independent material lower bound $A-B>.9323$ from the actual broadened-waist estimate whenever that construction's values are used. In particular $D<3.10$ leaves a strict material margin. Pure phase preserves the image. With strict margins for reach and material amplitude, [one transported material disk](one-transported-material-disk-suffices-to-turn-macroscopic-isometric-motion-into-shape-change.md) now suffices for a further fixed-metric modification with positive unlabelled separation. The disk must have one genuine rigid trajectory throughout the chosen phase interval. This extra image change does not follow from the two interior metric equations alone.
