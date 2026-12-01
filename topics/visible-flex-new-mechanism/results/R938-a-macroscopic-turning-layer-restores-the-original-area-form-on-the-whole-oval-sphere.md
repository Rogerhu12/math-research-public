# R938. A macroscopic change of both turning regions restores the initial area form on the whole closed oval sphere

**Proved.** For the **same initial material immersion** as the [closed oval with two nonconvex caps](R938-two-nonconvex-caps-and-two-true-material-markings-of-the-thick-changing-oval.md), there is a new continuous $C^2$ path of embedded spheres with the original area element at every material point and time. It retains the whole original metric on the protected belt and on positive-width, positive-curvature collars at both seams from [the periodic Gauss–Codazzi continuation](R938-two-true-isometric-collars-on-the-changing-closed-oval-sphere.md). Both negative-curvature cap disks change shape, the material and image amplitude inequalities hold for the whole initial diameter, and the reach stays at least $9/40>D/10$. The remaining fixed-metric problem concerns the anisotropy on the rest of the caps.

## Move an actual portion of each cap

Use the preceding constants $r=h=1/4$, $R=23/100$, $\epsilon=1/500$, $b=1/20$, $c=2\pi(1-r)/L$, $\ell=\pi R/2+\epsilon$. Preserve the entire material belt. In both fillets choose a nonnegative smooth function $\psi$, supported in $(\epsilon/8,\epsilon/4)$, with integral one. For instance normalize the standard positive bump $\exp[-1/((v-\epsilon/8)(\epsilon/4-v))]$ there. Keep the original tangent angle $\beta(v)$, but give the curve a new speed $1+a\psi(v)$:
$$
 d_a(v)=d(v)+aU(v),\quad z_a(v)=z(v)+aV(v),\qquad
 (U,V)=\int_0^v\psi(l)(\sin\beta(l),\cos\beta(l))\,dl .
$$
In the preliminary fillets use horizontal position $\gamma_s-d_a n_s$ and height $\pm(h+z_a)$. Write $U_*=U(\ell)$. On the support of $\psi$, $R\beta'\le S(1/4)<0.11$ and $0\le\sin\beta<1/1000$, whence $0\le U\le U_*<1/1000$. Throughout use
$$
 -a_- \le a\le1/2,\qquad a_-=\min(1/1000,1/(2\|\psi\|_\infty)).
$$
The meridian speed is at least $1/2$ and is always at least $R\beta'$: outside the added layer use the original speed, and inside use the preceding $0.11$ bound. Therefore $d_a+R\cos\beta$ is nondecreasing, and $R\le d_{a,*}\le0.2325<r$. The horizontal rings stay regular. The upper profile as a function of height still has nonincreasing slope $-\tan\beta$. Subtraction of any inner normal offset $R'<R$ leaves positive meridian speed $1+a\psi-R'\beta'$ and horizontal radius at least $\rho_s-d_a-R\cos\beta>0$. Its upper face is still above the central slab since $z_a(\ell)=\int(1+a\psi)\cos\beta\ge R\int\beta'\cos\beta=R$. The identical support comparison with the inner parallel body plus a ball from the previous closed-sphere proof gives whole-boundary reach at least $R$ before introducing the cap graphs.

The planar cap face now fills $K_s\ominus d_{a,*}B$, with support $H_s-d_{a,*}$. On the original cap material disk keep $w_0=r-d_*$ fixed and in its support formula replace the bracket by
$$
 (1-s)(1-r)+sc\,e(\phi)-aU_* .
$$
With a nondecreasing radial cutoff, this yields positive radial support derivative and positive angular curvature density: the bracket and its sum with its angular second derivative are at least $\min(1-r,cb^2)-0.0005>0$. The outer collar agrees with the extended actual fillet through its second jet. The center agrees with the ordinary flat radius coordinate up through $w_0/4$. For regularity in the later material transport one may use a smooth cutoff identically zero and one on the same inner and outer intervals. To keep the original initial immersion exactly, first give the cap a new fixed radial coordinate $\tilde w$ determined by $\tilde w+(1-r)\chi_{\rm smooth}(\tilde w)=w+(1-r)\chi_{\rm old}(w)$. This is a fixed $C^2$ diffeomorphism, identical near both ends. Construct with the smooth cutoff and finally pull back by this fixed coordinate change. All areas below are geometric.

## Change the actual shapes of both nonconvex disks at constant individual area

Fix $q=1/256$, $\eta=q^2/10^4$ as in the actual initial graph. In both cap faces use a common vertical shear of height $H(s)(1-|x|^2/q_s^2)_+^4$, where $q_s=q(1-s/4)$. For $f(v)=(1-v^2)^4$ on $[0,1]$, the increase in total graph area over the plane is
$$
 B(A,Q)=2\pi A^2\int_0^1
 \frac{v f'(v)^2}{\sqrt{1+(A/Q)^2 f'(v)^2}+1}\,dv .
$$
Choose the unique $H(s)>0$ with $B(H(s),q_s)=B(\eta,q)$. This excess is smooth and strictly increasing in the positive height, by its original graph-area integrand. At $A=2\eta$, $Q\ge3q/4$, the displayed denominator is less than three; at $A=\eta,Q=q$ it is at least two. Hence $H(0)=\eta$, $H(s)<2\eta$, and the implicit solution is smooth. The disk as a whole has a flat rim with fixed plane, and the radius of its nonflat locus in that plane is $q_s$. It genuinely changes up to congruence. Its same open radial range $1/7<|x|^2/q_s^2<1$ has negative Gaussian curvature at every time.

The shear has derivative error bounded by $\bar a=(8/3)(8\eta/q)$ and derivative Lipschitz bound $\bar B=(32/9)(56\eta/q^2)$. Its global chord-normal transfer lower bound is $(1-\bar a)^2/[(1+\bar a)/R+\bar B]>9/40$ (use $\bar a<10^{-4}$ and $\bar B<0.02$). This includes cross contacts with the remaining face, both fillets and the opposite cap.

Insert the exact Cauchy collars on $v\le\tau$ and their smooth cutoff on $[\tau,2\tau]$, with $2\tau<\epsilon/8$. This physical correction is independent of $a$ since the added-speed layer starts later. Top and bottom insertions are reflections, and the cap graphs are supported away from the insertions. The change $\Delta_\tau(s)$ in the area of each cap from this substitution is the same on both sides, is smooth in $s$, vanishes at zero, and tends to zero uniformly as $\tau\downarrow0$ by the previous uniform $C^2$ estimate. The preliminary family over the compact $(s,a)$ rectangle has a common strict reach margin, uniformly bounded and continuous material two-jets, and uniform immersion and embedding bounds. Its small cutoff perturbations therefore still have reach at least $9/40$ by the local/far chord argument in the collar proof. We may impose this and all subsequent small positive upper bounds on $\tau$ simultaneously.

## Exactly match the total area of each cap and leave the belt alone

Before the Cauchy substitution, the area above each end of the belt is
$$
 A_s(a)= 2\pi\int_0^\ell (1-d_a(v))(1+a\psi(v))\,dv
   +|K_s|-2\pi d_{a,*}+\pi d_{a,*}^2+B(\eta,q).
$$
Indeed the ring length is $2\pi(1-d_a)$ and its meridian is perpendicular to it in the original oval normal marking. The planar inward offset has perimeter $2\pi(1-x)$ at depth $x\le d_{a,*}$, giving the planar term. The elementary parallel-body area of $K_s=(1-s+sr)B+scE$ gives
$$
 |K_s|=\pi\left[1-s^2((1-r)^2-bc^2)\right].
$$
For example its three terms are the areas of the disk and scaled ellipse and the mixed term $(1-s+sr)scL$. Hence $A_0(0)-A_s(0)=\pi s^2((1-r)^2-bc^2)$. This identifies the area physically missing before adding the long cap layer.

On the whole allowed interval
$$
 \frac{1}{2\pi}\partial_a A_s=
 \int_0^\ell[(1-d_a)\psi-U(1+a\psi)]\,dv-(1-d_{a,*})U_* > 3/4 .
$$
The first term involving $\psi$ is at least $1-0.2325$, the integral of $U(1+a\psi)$ is at most $(\ell+1/2)/1000$, and the final subtraction is at most $1/1000$. The derivative is at most one after division by $2\pi$ when $a\ge0$. Choose $\tau$ such that $|\Delta_\tau|<\pi\min(a_-/2,1/1000)$ throughout. Then the equation
$$
 A_s(a)+\Delta_\tau(s)=A_0(0)
$$
has a unique solution strictly between $-a_-$ and $1/2$, smooth in $s$ with $a(0)=0$. At the lower end the available decrease exceeds $2\pi(3/4)a_-$; the greatest possible increase needed is less than $\pi[(1-r)^2+1/1000]$, smaller than the increase available at $1/2$. At $s=1$ the actual value exceeds $6/25$, since $c<1.18$ and the required increase exceeds $0.48\pi$ while $\partial_a A_s\le2\pi$ for positive $a$. In particular this change adds a macroscopic amount of spatial meridian length on each cap. A relabeling of the old endpoint could not have supplied the missing area.

## Fix the material area element on the full closed sphere

The belt and the two Cauchy collars already have the initial metric. On the material disk of radius $q_1=1/240<w_0/4$ on each cap, the new graph has the same area as the original graph. Match their area inside every centered circle by an increasing radial change of variable. The radial mass has the form $r^2$ times a strictly positive smooth function of $r^2$ near zero, so the map extends smoothly at the center. Near $q_1$ it is exactly the identity: the bump is supported in radius at most $q$ and its total excess is unchanged. Regularity at the moving support radius is sufficient for $C^2$ because the first radial slope vanishes to order three. These maps preserve the two cap patches as sets, whose differing graph supports still preclude congruence.

It remains to match the positive area densities on the connected material annulus between a radius-$q_1$ circle and a circle strictly inside the exact Cauchy collar, on each side separately. Their integrals are equal by the cap area equation and the equal or unchanged areas removed. The densities agree near both annulus boundaries. Choose oriented periodic coordinates $(u,l)$ with fixed $l$ endpoints; use the smooth cap coordinates above and a signed meridian parameter across seams. Write the current density in these coordinates as $m_s(u,l)>0$ and put $b=\partial_s m_s$, $\bar b(l)=(2\pi)^{-1}\int b(u,l)\,du$. The two fluxes
$$
 P(u,l)=-\int_0^u[b(\alpha,l)-\bar b(l)]\,d\alpha,\qquad
 Q(l)=-\int_{l_-}^l\bar b(h)\,dh
$$
are periodic and vanish near both ends (for $Q$ use the zero total derivative). Flow the material vector field $(P,Q)/m_s$ from the identity. Since $\partial_uP+\partial_lQ=-\partial_s m_s$, the pullback of $m_s\,du\,dl$ by this time-dependent flow equals its initial value. The field is compactly supported in the annulus and $C^2$ in space. The ramp has enough derivatives at its junctions, the support cutoff was smoothed in fixed coordinates, and the Cauchy joins have matching derivatives through at least order three by their $O(v^5)$ seam expansions. Consequently these flows give a $C^2$ material path; they are identities on the kept collars and match the separate core maps there. This is the relative area transport written explicitly on the two annuli.

Reparametrization leaves images and reach unchanged and fixes the entire belt including the two distinguished chord witnesses. The initial immersion and its true $D<9/4$ are unchanged. This proves the whole closed-surface area-form, amplitude and thickness conclusions. At every point let $\Lambda\ge1$ be the larger eigenvalue of $g^{-1/2}G_sg^{-1/2}$. Its other eigenvalue is now exactly $1/\Lambda$. The remaining operator error is $\Lambda-1$, and the remaining trace excess is $(\Lambda-1)^2/\Lambda$. Thus a uniform operator tolerance $\varepsilon$ is equivalent to a uniform trace excess at most $\varepsilon^2/(1+\varepsilon)$ on this family. Neither bound has been achieved on the deep caps.

