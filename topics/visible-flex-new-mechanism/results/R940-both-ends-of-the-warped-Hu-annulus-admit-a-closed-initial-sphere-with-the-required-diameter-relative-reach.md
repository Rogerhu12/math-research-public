# A closed initial Hu sphere including the two end disks

The actual order-seven clipped Hu annulus extends to a closed embedded $C^2$ sphere of reach at least $R=.270259$ and diameter less than **2.60848984**. Its reach is greater than $.10360745$ times its own diameter. On the original material annulus its metric and position agree exactly with the clipped initial world. This construction specifies the reference caps for the motion. The radius estimate here applies to the initial time.

## The straight cap

Let $\beta$ be the real convex plane meridian bounding $\Omega$, let $n$ be its outer unit normal and let $\kappa$ be its nonnegative curvature. The directed meridian calculation including the clipped transitions gives $\kappa\le3.688325121$. On its locally straight pieces put $\kappa=0$. Every curvature radius is at least $.27112577$.

Start with the straight tube over $\Omega$. At each end, going outwards, use arclength $q$ on the section that turns from the cylinder to the planar end face. Set $r_*=.2704$, $h=.0002$ and $L=\pi r_*/2+h$. Prescribe $\theta(0)=0$. Its derivative is $r_*^{-1}$ on $[h,L-h]$, increases linearly from zero to that value on $[0,h]$ and decreases linearly to zero on $[L-h,L]$. Thus $\theta(L)=\pi/2$. With $A(0)=B(0)=0$, let $A'=\sin\theta$ and $B'=\cos\theta$. At station $q$ use the plane curve $\beta-A(q)n$ at outward axial distance $B(q)$. Fill its last curve by the whole planar convex set $\Omega_{-A(L)}$. Since $\int_0^L(1-r_*\theta')\,dq=h$,
\[
 A(q)\le r_*(1-\cos\theta(q))+h,\qquad B(q)\le r_*\sin\theta(q)+h.
\]
Both $A(q)$ and $A(q)+R\cos\theta(q)$ are below $.270601$. All parallel curves used are therefore regular convex curves. Their two principal curvatures on the cap are $\theta'$ and $\kappa\cos\theta/(1-A\kappa)$, with compatible choices of outer-normal sign. Both lie in $[0,1/R]$. The vanishing of $\theta'$ at each join matches the second fundamental forms to the cylinder and the flat end face. These pieces form a convex closed body: its sections are the inner parallels of $\Omega$ at distance $A$, and $dA/dB=\tan\theta$ is nondecreasing. The tangent-ball theorem for a closed convex $C^2$ boundary with principal curvatures at most $1/R$ gives an interior rolling $R$-ball at every point. The exterior supporting half-spaces give the opposite balls as well.

The offset formula also defines a $C^2$ surface when the original meridian has only continuous curvature. In its arclength $w$ let $\alpha(w)$ be a lift of the tangent angle, with a fixed value at $w=0$. The parallel arclength is $u=w-A(\alpha(w)-\alpha(0))$. Its $w$ derivative is $1-A\kappa>0$. In $(u,A)$ coordinates the derivative of $\beta-A n$ in $u$ is the old unit tangent $T(w)$. Its derivative in $A$ at fixed $u$ is $-n(w)+(\alpha(w)-\alpha(0))T(w)$. These derivatives are $C^1$. Taking $u$ as a fraction of the current perimeter $P_\beta-2\pi A$ gives a periodic material circle agreeing with the old arclength fraction at the cylinder. At the planar end a regular face chart supplies the interior coordinates.

## Bending the straight closed body

Use the original unit-speed horizontal center curve $C$ on $|s|\le.4$, with positive curvature $k=3.216129\ldots$. On the next $.008$ at each end, measured with increasing $|s|$, reduce its curvature to zero by multiplying by $1-3u^2+2u^3$, where $u=(|s|-.4)/.008$. Extend each end along the resulting exact tangent line. The planar $C^2$ center has nonnegative curvature at most $k$ and its total turn is less than $\pi$. In the following formula $n_C$ is the horizontal normal towards the local center of curvature:
\[
 {\cal B}(s,x,z)=C(s)+x n_C(s)+z e_z.
\]
This map is one-to-one on the entire half-strip $x\le R$. Indeed each constant-$x$ curve, extended along its two tangent rays, is a graph over the middle tangent line since $(1-\kappa_C x)\cos\theta_C>0$. At fixed horizontal graph coordinate the derivative of the other graph coordinate with respect to $x$ is $1/\cos\theta_C>0$. All horizontal graph lines cover the full real axis, including on both straight extensions. The minimum bound on $1-\kappa_C x$ is greater than $.13081218$.

Put the constructed end caps past $|s|=.408$. On the cylinder the surface normal lies in the section plane. Consequently a normal displacement by $\lambda$ in the bent image equals applying $\mathcal B$ to the corresponding normal displacement in the straight model. On an end cap the map is rigid. Its displaced point stays inside this same straight region for $|\lambda|<R$, since $B(q)\ge R\sin\theta(q)$ follows by integrating $B'=\cos\theta$ and $R\theta'\le1$. This includes the final plane disk. The undisplaced section has $x\le0$ throughout and a normal displacement of size less than $R$ thus stays in $x\le R$. The entire two-sided normal tube of the bent surface is the image of the straight normal tube under the single injective map $\mathcal B$. The surface is a closed embedded sphere. Every nearest point at distance less than $R$ occurs on this normal parametrization, which gives its stated reach.

## Diameter of the same initial sphere

The outward enclosure of the actual meridian bounds the horizontal half-width of the bent surface by $.96442115$. It uses $1/k$ for the initial center excursion, $.008$ for the additional bend, the full meridian radial extent, and an end contribution at most $(r_*+h)\cos(.4k)$. The other horizontal width is less than $1.15745600$. The vertical width is at most $1.32063707$. Every original meridian parameter is within a quarter period of one of its two zero-height points, the original speed bounds the vertical derivative, and all cap sections lie inside that original convex section. The box diagonal gives the stated upper bound for this same sphere. In particular the reference radius pays the problem's initial diameter-relative threshold with strict slack.

The two protected moving annular patches retain their exact metrics on this initial sphere. How the complete moving end caps and the two complementary shoulders change the spectrum and reach must be priced on each actual motion.

[Initial annulus and the moving patches](R940-one-nonexpanding-initial-Hu-surface-admits-exact-common-metrics-on-both-moving-patches-with-a-noncylindrical-far-developable.md) · [Directed cap and diameter calculation](../scripts/r940_close_the_initial_Hu_annulus_by_rounding_its_true_convex_meridian_beyond_both_bends.js)
