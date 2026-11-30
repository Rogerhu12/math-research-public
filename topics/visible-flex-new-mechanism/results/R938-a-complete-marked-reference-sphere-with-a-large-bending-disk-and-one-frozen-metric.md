# A complete marked sphere with a large moving cap and a fixed metric taken from its initial image

The cap changes its bending angle continuously on a fixed material disk. The upper hard patch can stay still. In this construction the complete seed is embedded throughout time, its initial diameter is less than $2.8$, and its held displacement exceeds $.89$. The two hard patches have exactly their respective fixed metrics. The intervening shoulder has to recover the metric of the initial sphere at all subsequent times. The full reach condition on that evolving shoulder also remains open.

## The moving disk and the held marks

Use physical coordinates $(u,v)$ on a disk of radius $R=1.005$ at $Z=-1$. Put $a=-.1$, $\rho=.34$, $e=1/256$, $\Theta=\pi/2-1/1024$ and $\ell=\rho\Theta+e$. Starting at $u=a$, raise the rate $\alpha'$ from zero to $1/\rho$ on length $e$ using $S(t)=10t^3-15t^4+6t^5$, keep it at $1/\rho$ for $\rho\Theta-e$, then lower it to zero on length $e$ using $1-S$. Extend $\alpha$ by $0,\Theta$ at the ends. For $0\le t\le1$ take $\mu=1/512+(1-1/512)t$ and set
$$
 C_\mu(u)=a+\int_a^u\cos(\mu\alpha(w))\,dw,\qquad
 J_\mu(u)=\int_a^u\sin(\mu\alpha(w))\,dw,\qquad
 P_\mu=(C_\mu(u),v,-1-J_\mu(u)).
$$
This includes the open annulus $1<r<R$. The metric is $du^2+dv^2$ for all $\mu$. An open planar half-disk at $u<a$ stays pointwise fixed. Take the closed material set $H=\{r\le1,\ u\le-.12\}$. It contains $(-.2,\pm.85)$, so its diameter is at least $1.70$.

At $(-.54,0),(-.43,.09),(-.52,.17)$ indent the plane by
$$
 h_i(1-\xi^2)_+^4(1+\xi^{2+\gamma_i}),\qquad
 \xi=|p-p_i|/r_i,\quad h_i=2^{-40-i}\quad(i=1,2,3)
$$
within the corresponding radii $1/64,1/80,1/96$, with exponents $1/4,1/3,2/5$. These disjoint marks lie in the held open set. Their common amplitude, gradient and Hessian norm bounds are $2^{-30},10^{-7},1/50$. On the normalized unit interval the cut-off has first two derivatives bounded by $8,56$; the extra power has first two derivatives bounded by $3,4$. The tangential radial Hessian entry follows from $|(1-\xi^2)^4{}'|/\xi\le8$ and $(\xi^{2+\gamma_i})'/\xi\le3$.

At either source the unmarked cylinder satisfies both ball inequalities at radius $\rho$. In the generating plane $T(u)=(\cos(\mu\alpha),-\sin(\mu\alpha))$. The chord from $b$ to $u>b$, projected on $T(u)$, equals $\int_b^u\cos(\mu\alpha(u)-\mu\alpha(w))\,dw$. The cosine is nonnegative. Multiplying the integrand by $\rho\mu\alpha'(w)\le1$ gives the lower bound $\rho\sin(\mu\alpha(u)-\mu\alpha(b))$. Differentiation of the squared distance to either normal center at $b$ now gives a nonnegative derivative. Reverse the interval for the other order and add $(v_1-v_0)^2$ in 3D. On the unbent half-plane the Hessian bound gives the marked graph's two inequalities directly. Between a mark and any bent point the old horizontal separation is $>.30$. At radius $.28$ the old squared ball margin exceeds $(1-.28/.34)(.30)^2$. Moving the marked position by $2^{-30}$ and its normal by $2\cdot10^{-7}$ spends less than $10^{-6}$ on this margin (original disk diameter $\le2R$). Thus the entire disk satisfies both ordered signs at radius $.28$ for all phases.

## The closed reference in its actual material coordinates

The topdisk uses polar radius $r$ and original angle $p$, with $r\le R$. For $r\le E=.505$ use the physical Enneper patch
$$
 (r e^{ip}-r^3 e^{-3ip}/(3\lambda^2),\quad r^2\cos(2p)/\lambda).
$$
The leading candidate uses $\lambda=1$ and contains the full previously specified half-radius patch. For any separately declared fixed $\lambda\ge1$ the displayed patch is the scaled Enneper immersion $\lambda E_{\rm Enneper}(r/\lambda,p)$ and defines a different initial metric. The existence statements here apply individually to each fixed input. Changing $\lambda$ between tests gives no refinement of a fixed-metric solution.

On $E<r<R$ replace $r^3/3,r^2$ by the following degree-eight Bernstein polynomials $a,h$ in $(r-E)/w$, $w=R-E$. Their first three controls are the value, value plus $w f'/8$, and value plus $2wf'/8+w^2 f''/56$ for the respective inner functions at $E$. Their last six controls are respectively
$$
 (.076,.055,.025,0,0,0),\qquad (.375,.355,.34,.34,.34,.34).
$$
This preserves both hard two-jets and gives $a=a'=a''=h'=h''=0,\ h=.34$ at $R$. The top horizontal map is $r e^{ip}-a(r)e^{-3ip}/\lambda^2$. The eight control differences give $\max|a'|<.53$, and $3|a|/r<.55$ (use $a=r^3/3$ in the core). These are the two singular values of the horizontal perturbation in the polar orthonormal basis, in absolute value and before the factor $\lambda^{-2}$. Its Lipschitz norm is therefore below $.55$ on the disk. The horizontal image is one-to-one, bounded by the exact circle of radius $R$, and fills its interior by degree. All top heights have magnitude below $.40$. At the edge the height is $H(p)=.34\cos(2p)/\lambda$.

Round the side using two symmetric quarter turns of rate at most $1/q$, $q=.30$. Use the same rise, constant and fall as above with angle $\pi/2$ and length $l=q\pi/2+e$. Write $c(y),j(y)$ for the integrals of cosine and sine of that turn on $[0,l]$, both starting at zero. Symmetry gives $b=c(l)=j(l)$ and $q\le b\le q+e$. Attach first $(R+c(y),H(p)-j(y))$ in radius and height. Join its last circle by a vertical cylinder to height $-1+b$. The cylinder has material coordinate $y\in[0,1]$, radius $R+b$ and height
$$
 H(p)(1-V(y))-b-(1-2b)y .
$$
Here $V(0)=0$, $V(1)=1$; its derivative rises from zero to $1/(1-e_1)$ by $S$ on the first $e_1=1/32$, is constant through the middle, then falls symmetrically. The magnitude of the $H V'$ term is at most $.34/(1-e_1)<1-2b$, so height decreases strictly at every angle. In material length $(1-2b)y$ its two end radial jets are $-1,0$. Follow with $(R+c(l-y),-1+j(l-y))$, $y\in[0,l]$, meeting the flat disk with radial velocity $-1$ and zero radial acceleration. These expressions give all mixed derivatives from the same positions; the prescribed top, side and bottom are disjoint off their common edges. They form one embedded $C^2$ sphere.

To bend the whole reference apply two triangular spatial maps, before adding the three stationary marks. Let $\chi$ decrease by the quintic smoothstep from 1 at $z=-1$ to 0 at $z=-.28$, constant outside. Set
$$
 z'=z-\chi(z)J_\mu(x),\qquad
 x'=x+\chi(z')(C_\mu(x)-x),\qquad y'=y .
$$
The first map at fixed $(x,y)$ is strictly increasing in $z$, since $J_\mu\ge0$. The second at fixed $(y,z')$ is strictly increasing in $x$, with derivative at least $\cos\Theta>0$. Both are global diffeomorphisms with the requisite two derivatives. On the lower disk their composition is exactly the stated bending. The true hard Enneper patch has $z>-.256>-.28$ and is untouched. The marked patches occupy the flat left half and protrude below the bottom; the rest of the unmarked closed surface is disjoint from those tiny graphs. Indeed for their $x<a$, the increasing horizontal map fixes $x$, and the vertical map is the identity there; the only original surface near those points is the flat lower disk. Thus the full seed is embedded and depends continuously on time in $C^2$.

Freeze the actual complete metric induced at $\mu=1/512$, including its angular dependence and all three marks. Use the identical material labels at every other phase. The free shoulder needs its three Gram components compared with this same tensor, including its mixed component. A re-registration by rotation is absent here.

## Diameter and a macroscopic point against the entire initial image

The unbent reference lies in the radius $.309$ neighborhood of the solid cylinder $r\le R,\ -.70\le z\le .10$. The flat top and bottom satisfy this from the height bounds and the circle boundary. On a quarter turn one has $c=q\sin\alpha+e_c$, $j=q(1-\cos\alpha)+e_j$ with $0\le e_c,e_j\le e$, by integrating against the nonnegative excess density $1-q\alpha'$. If its adjoining height is $H$, the point on the upper arc differs by at most $\sqrt2 e$ from the radius-$q$ arc centered at $(R,H-q)$. This center has height between $-.64$ and $.04$. The reversed lower arc has center $(R,-1+q)$ with the same error. The joined vertical cylinder has radial excess $b\le q+e$ and its ends lie within the same neighborhood. The initial bend changes height by at most $(R+b+.1)\Theta/512<.0044$, horizontal position by at most $(R+b+.1)(1-\cos(\Theta/512))<.00001$, and the marks change position by $<2^{-30}$. The initial image is contained in the radius $.314$ parallel body. Consequently
$$
 D_0 \le 2(.314)+\sqrt{(2R)^2+.80^2}<2.80 .
$$
All its heights are at least $-1-.0045$.

The true final marked material point $(u,v)=(1,0)$ has height $-1-J_1(1)$. The curved part contributes at least $\rho(1-\cos\Theta)$ and the terminal straight part contributes $(1-a-\ell)\sin\Theta$. Thus $J_1(1)>.90$ and this point is farther than $.895$ from **every point of the complete initial sphere**. This gives $\delta_{\rm hold}>.3D_0$ for the seed. The same conclusion holds for any subsequent shoulder changes preserving the complete initial sphere and the final disk. For the known hard pieces, the Enneper chords exceed $.914$ times their parameter displacement: expanding the cubic about the midpoint $m$ gives a vector of length $(1+|m|^2)|\Delta|$ plus error at most $|\Delta|^3/12$ for $\lambda=1$ (the leading factor is $1+|m|^2/\lambda^2$ in general). The normal projection of the chord is at most $1.13|\Delta|^2$ by the directional second derivative bound. These give both orders at radius $.28$. The two hard pieces have vertical separation $>.744$ at every phase. Both opposite-center conditions also hold at this radius. In the outward orientation, the top normal's vertical component is $(1-(r/\lambda)^2)/(1+(r/\lambda)^2)$, while the bottom normal points downward. The lowest top inward center lies above $-.424$ for $\lambda=1$: minimize $-r^2-.28(1-r^2)/(1+r^2)$ at $r=.505$. For $\lambda\ge2$ the coarser bound $-.505^2/2-.28>-.408$ suffices. For the discrete inputs $\lambda=1,2,4,8$ the two preceding direct bounds suffice. The lower outward center is at or below $-1$, so this vertical gap exceeds $.56$. In the reverse order the lower inward center is at or below $-.72$, and the top outward center is above $-.256+.28(.59)$. Marks only decrease the lower point heights.

Finally the three held centers are individually detected by their distinct exact curvature exponents. The smooth graph Hessian there is a nonzero scalar matrix from the quadratic term; its trace variation from the added power gives $K-K(p_i)=c_i\xi^{\gamma_i}+o(\xi^{\gamma_i})$ with $c_i\ne0$. Away from these three centers the fixed reference metric has locally Lipschitz curvature. The same identification applies to any exact immersion of it by Gauss. The seed at each time separately also has locally Lipschitz curvature off these centers. Their horizontal tangent planes, noncollinear projections and three different heights force any rigid map preserving them to be the identity, including if reflections are admitted. The positive held distance therefore gives $\delta_{\rm E}>0$ for the seed (and for an exact completion with those same end images and positive held distance), by compactness of bounded rigid motions.

The timing parameter in the construction and the finite normalized error of a position primitive are independent issues. The implementation integrates a finite quintic Hermite approximation to the turning speeds and differentiates its **same** primitive. Its actual two-jets and hard-disk metric errors are measured. No finite search certifies the evolving shoulder's full fixed-metric equality or global reach.
