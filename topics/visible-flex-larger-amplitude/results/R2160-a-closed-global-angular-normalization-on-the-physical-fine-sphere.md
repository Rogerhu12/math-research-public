# R2160. A closed global angular normalization on the physical fine sphere, through both poles

**Proved on the fixed R2151 data.** There is a spatial-$C^2$ movie $Y_t$ on the same whole material sphere, continuous in this norm, with $Y_0=F_0$ and exact equality $|(Y_t)_q|^2=g_{*qq}$ on every complete parallel. Both poles have the full initial tangent Gram tensor. At every time and material label, $|Y_t-F_t|<.00018$. Its terminal displacement witnesses satisfy $\delta_{\rm mat}>.6634745>.2D_0$ and $\delta_E>.0651745$. This example is a physical integration of complete angular derivatives. Its two remaining Gram entries, global immersion, embedding and reach need their own verification.

Let $F$ be the specific physical movie of [R2151](R2151-geometry-transfer-to-the-fixed-fine-sphere-from-position-and-normal-cones.md). Its fixed initial diameter is $D_0<3.30795$. The relative spectral error of its Gram tensor against $g_*=F_0^*e$ is below $\epsilon=.38\,10^{-6}$ on the entire spacetime. Each physical position on each parallel is a trigonometric polynomial of longitude of degree at most $m=57$. Use physical coordinates with the two vertical mirror planes of this movie and regular Cartesian material polar coordinates $u=r\cos q,\ v=r\sin q$. [R2150](R2150-uniform-gram-control-on-the-fine-physical-sphere.md)

**Fixing both polar first jets.** At a pole the two first derivatives are $a_t e_1,b_t e_2$ by the two mirrors. The values $a_t,b_t$ are nonzero throughout the movie by regularity, so each has constant sign. The opposite material half has the same horizontal derivatives, up to the fixed chart reflection, by the equatorial mirror. Apply to the whole surface the linear map
$$
 A_t=\operatorname{diag}(a_0/a_t,b_0/b_t,1),\qquad P_t=A_tF_t .
$$
It is continuous in time, $A_0=I$, and its horizontal factors lie between $(1+\epsilon)^{-1/2}$ and $(1-\epsilon)^{-1/2}$ by the physical metric estimate at the poles.

**An exact closed angular derivative.** On a nonpolar parallel let $v_*=\sqrt{g_{*qq}}$, $T=P_q/|P_q|$, $Q=v_*T$. Its horizontal components have zero mean by the rotation $q\mapsto q+\pi$. Its vertical component has zero mean by the mirror $q\mapsto -q$, which reverses a longitude derivative. Denote by $\mathcal I Z$ the unique periodic zero-mean primitive of a zero-mean vector $Z$ in longitude. Put
$$
 Y=P+\mathcal I(Q-P_q).
$$
This is a Cartesian map with $Y_q=Q$. It has the original finite reflection symmetries by uniqueness of the zero-mean primitive. It equals $F_0$ at the initial time. Across each native radial join use a common meridian coordinate. The two meridian derivatives of position agree there as functions of longitude; their longitude derivatives therefore agree as well. Two meridian derivatives of $Q$ and mixed or angular derivatives of the primitive match across each join. The reflection at the waist obeys the same identity.

For completeness, in the innermost polar cell all spatial words have finite radial Taylor expansions with smooth angular coefficients. Horizontal position has no quadratic Taylor term because it is odd under $(u,v)\mapsto(-u,-v)$; vertical position has no linear term. The first horizontal term of $P$ is precisely the one of $F_0$. Consequently $|P_q|^2=r^2 L(q)^2+O(r^4)$ and $v_*^2=r^2 L(q)^2+O(r^4)$ with $L(q)>0$ uniformly. The quotients after removing $r^2$ are smooth in the radial variable and longitude down to $r=0$. Thus $v_*/|P_q|-1=r^2 H(r,q)$ with $H$ and its first two radial and angular derivatives bounded. The correction $\mathcal I(Q-P_q)$ is $r^3$ times a function with these bounded derivatives. In regular material coordinates it extends with zero first and second jets: its derivatives of orders zero, one and two are respectively $O(r^3),O(r^2),O(r)$. These bounds are uniform in time by compactness and the same positive $L$. This proves the claimed spatial-$C^2$ movie and both polar metric identities.

**Physical distance transferred from the original sphere.** Set $b=(1-\epsilon)^{-1/2}-1$ and $\rho=\sqrt{(1+\epsilon)/(1-\epsilon)}-1$. For each circle let $L_0$ be its initial length and $L_F$ its length at the current time. The horizontal displacement between opposite longitudes is exactly $2|F_{xy}|$. The half circle joining them has length $L_F/2$, hence $|P-F|\le bL_F/4\le b\sqrt{1+\epsilon}L_0/4$. Also $|\,|P_q|-v_*\,|\le \rho v_*$ by the bounds for $A_t$ and $F_t^*e$. Any periodic zero-mean primitive has supremum norm at most half the total variation of its values: its distance from any other value is at most half the length of the closed trace; average the resulting bound. Therefore $|Y-P|\le\rho L_0/2$.

Finally $L_0\le 4m D_0$. For every unit vector $e$ the scalar $e\cdot F_0$ on the circle has range at most $D_0$ and at most $2m$ critical points unless constant, by the trigonometric polynomial degree. Its total variation is at most $2mD_0$. Averaging over unit $e$ gives $L_0/2$ on the left, since the spherical average of $|e\cdot w|$ equals $|w|/2$. Combining the estimates gives
$$
 \|Y-F\|_\infty\le mD_0\bigl(b\sqrt{1+\epsilon}+2\rho\bigr)<.00018 .
$$
Here $b<1.901\,10^{-7}$ and $\rho<3.801\,10^{-7}$. Both displacements are 1-Lipschitz in this terminal same-material norm with the initial map unchanged, by the triangle inequality for each rigid registration before taking the infimum. This gives the numbers in the claim from R2151.

**Two usable physical controls at each angular velocity.** More generally let $Z(x,q)\perp T(x,q)$ have the symmetry of the longitude derivative, be supported away from the poles and satisfy $|Z|<v_*$. The formula
$$
 Q_Z=\sqrt{v_*^2-|Z|^2}\,T+Z
$$
has the same vanishing three angular means and exactly the required length. Its integral therefore produces complete closed physical parallels. At $Z=0$ the added infinitesimal angular derivative is precisely $Z$, so the two components in $T^\perp$ are free; any allowed meridian-dependent center may be added separately. This supplies the actual angular derivatives for a two-entry Gram solve. At the unperturbed poles use the normalization already proved. [Whole-parallel projection](R2156-an-explicit-right-inverse-for-the-angular-metric-on-complete-physical-parallels.md)
