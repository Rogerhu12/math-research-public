# R1383. A finite rotational sector in the strong waist reduces a visible movie to one static closure

Status: proved for the entire open belt and as a conditional reduction for a closed receiver. Astra-larger-6b811939-20261207, 2026-12-07.

Use the fixed belt metric of [R1381](R1381-an-exact-embedded-moving-shoulder-of-full-width-on-the-strong-waist.md), with the same $r_0$, $c=3.82$, $L=.12635$, $r(s)=r_0+(1-\cos(cs))/(2c)$ and $|s|\le L$. In the following waist the full short-axis constant-curvature arc exceeds a material quarter-turn. The resulting exact embedded belt has reach $1/c$ and the same four-label absolute lower bound $>.53295$.

Suppose one compact connected closed $C^{2,1}$ embedded receiver $X$ contains this actual belt, up to a rigid motion, with the given material chart. Write $H=X^*e$. Assume $H$ has a smooth material motion $\Phi_h$, $0\le h\le\pi/2$, with $\Phi_0$ the identity, $\Phi_h^*H=H$ and $\Phi_h(s,q)=(s,q+h)$ on the belt. For example a closed meridional construction with radial metric and regular material poles has this action. Assume
$$
 \operatorname{reach}X(M)>\tfrac1{10}\operatorname{diam}X(M).
$$
Then an arbitrarily small $C^2$ change in two material disks produces a fixed positive metric $g$ and a closed, strongly $C^2$-continuous movie of exact isometric embeddings with $\delta_{\rm mat}>.2D_0$, $\delta_E>0$ and $\inf_h\operatorname{reach}F_h(M)>.1D_0$. The receiver need not have any planar patch. Its existence, its global thickness and the numerical and mesh deliverables for a closed solution remain open.

## Explicit waist and whole belt

On $0\le q\le\pi/2$ choose a decreasing $C^\infty$ cutoff $w$ equal to one through $.72$ and zero from $.75$. One choice on the transition is $w(q)=b(.75-q)/(b(.75-q)+b(q-.72))$ with $b(t)=\exp(-1/t)$ for $t>0$ and zero otherwise. Extend $w$ by reflections with period $\pi$. Set
$$
 I_w=\int_0^{\pi/2}w(q)\cos^{16}q\,dq,\qquad
 \phi'(q)=\tfrac12+A w(q)\cos^{16}q,\qquad A=\frac{\pi}{4I_w},\qquad \phi(0)=0 .
$$
Construct the plane waist from its tangent angle $\phi$ and speed $r_0$. Its half-turn closes it, its turning is $2\pi$, and its strictly positive curvature makes it a simple convex plane curve. Its short-axis arc $q\in[.75,\pi-.75]$ has curvature $1/(2r_0)$.

For $I=\int_0^{\pi/2}\cos^{16}q\,dq=\pi\binom{16}{8}/2^{17}>.30847$, write $J=I-I_w$. Concavity of $\log\cos q$ gives $J\le \cos^{17}(.72)/(16\sin(.72))<.0008$ using $\cos(.72)<.753$, $\sin(.72)>.658$. Hence $A<2.554$. The upper characteristic barrier $M=2r/\cos(cs)$ and the lower-barrier loss $<.018934$ of R1381 depend only on the metric and on the same comparison level $1/3.89$. The initial maximum of its two characteristic variables is $2r_0$ and their initial minimum is $r_0/(.5+A)$. As $r_0>.859$, their lower bound on the entire belt is greater than $.859/3.054-.018934>.2623>1/c$. Thus the full existence, periodic development and smooth waist reflection proof of R1381 applies on the same $|s|\le L$. In particular $\|\mathrm{II}\|_{\rm op}\le c$, with equality on the constant waist arc.

The normalized weight $w\cos^{16}/I_w$ gives at least as much mass to each initial interval $[0,q]$ as $\cos^{16}/I$, since $w$ decreases. Consequently $\phi(q)$ dominates the uncut waist angle of R1381. The semiaxis gap $r_0\int_0^{\pi/2}(\sin\phi-\cos\phi)\,dq$ still exceeds $.53295$. On every quadrant the two tangent angles differ by at most $(\pi/4)J/(I-J)<.0021$. The change in any waist chord, comparing its two vector integrals over an angular separation at most $\pi$, is at most $\pi r_0(.0021)<.0057$. For pairs with angular separation $\ge .88$, the R1381 waist-chord bound and the same two meridional horizontal drift bounds thus give a spatial chord longer than $.55014-.0057>2/c$. For smaller separation the unchanged intrinsic metric gives an ordinary minimizing geodesic of length $d<\pi/c$ in the belt, by the extension and clamping argument in R1381. The curvature bound gives a chord at least $(2/c)\sin(cd/2)$. These inequalities establish injectivity and the full reach lower bound, including at both boundary circles, by the metric characterization used there. The interior waist curvature gives the reverse reach bound.

## A patch with an exact ambient rotation for the full phase

Use the horizontal waist plane with normal $e_x$ and take the center of the global waist half-turn as transverse origin. In the constant-curvature sector the initial curve is a circular arc of radius $2r_0$, with center $o$ in that plane. Every waist point $P$ and its half-turn mate are joined by a waist arc of length $\pi r_0$, so $|P|\le\pi r_0/2$. Thus $|o|\ge(2-\pi/2)r_0>0$.

On the domain of dependence of this arc the real developed surface, after a choice of initial directions and the sign of $x$, is exactly
$$
 x(s)=\sin(cs)/c,\qquad
 X_\perp(s,q)=o+2r(s)(\cos(q/2+\alpha),\sin(q/2+\alpha)).
$$
Indeed $x'^2+4r'^2=1$, its metric is $ds^2+r^2dq^2$, and it has the same waist circle, first frame, zero mixed curvature and angular curvature $1/(2r_0)$. Full hyperbolic uniqueness in R1381 identifies the solutions there. The negative-curvature characteristic speeds have absolute value bounded by $kM/r=\sqrt{2c/(r\cos(cs))}<3.18$ for the entire positive half-belt, where $k=\sqrt{-K}$. In particular take any sufficiently small material disk centered at $(s_0,q_0)=(.004,\pi/4)$ inside $|s-s_0|<.002,\ |q-q_0|<.01$. Its entire path $q+h$ is in that domain since $.01+3.18(.006)<\pi/4-.75$. The antipodal copy centered at $q_0+\pi$ has the same property. On the first path translation through $h$ is the ambient rotation $Q_h^+$ about the $x$-parallel axis through $o$, through angle $h/2$. On the other it is the analogous rotation $Q_h^-$ about the parallel axis through $-o$. Only these finite patches use the local rigid actions.

## Fixed metric, image change and normal tube on a closed receiver

At the two centers use rigid tangent-plane graph coordinates $\xi$ on smaller material disks. Give their graph heights the additions $\epsilon\chi(\xi)|\xi|^{2+\alpha}$, with $0<\alpha<1$, a smooth compactly supported cutoff equal to one near the center, and a common fixed sufficiently small $\epsilon>0$. The additions and their derivatives vanish near each disk boundary, and the two center positions themselves do not change. Call the two resulting registered maps $Y_\pm$. The new metric is their actual induced metric inside their disks and $H$ everywhere else. On each modified disk define $F_h=Q_h^\pm Y_\pm$ and elsewhere define $F_h=X\circ\Phi_h$. These definitions agree on open collars, exactly in every phase, so all $F_h$ induce this one $g$. Strong $C^2$ continuity follows from the smooth rigid actions, smooth material motions and fixed $C^2$ graphs.

The only points where the images fail to be locally $C^{2,1}$ are the two centers: the second derivative of the added radial power along a line has a non-Lipschitz term proportional to $|\xi|^\alpha$. The unmarked receiver is $C^{2,1}$, and the original graph at both centers is smooth. By the half-turn of the *hard belt*, the two centers have the same axial height and opposite transverse positions. Their distance is
$$
 d_h=2|o+\operatorname{Rot}_{h/2}v|,\qquad |v|=2r(s_0)>0 .
$$
Since $o$ and $v$ are nonzero, $d_h^2$ contains a sinusoid of nonzero amplitude and cannot be constant on $[0,\pi/2]$. Therefore for some $h$ the unordered pair of these two intrinsic-to-the-image singularities has a different Euclidean distance from its initial value. Any ambient congruence would preserve this distance, including reflections. Compactness of the images and of $O(3)$ gives strictly positive Hausdorff distance modulo rigid motion for such a phase.

Write $\bar D=\operatorname{diam}X(M)$. The actual interior belt curvature forces $\operatorname{reach}X(M)\le1/c$, hence $\bar D<10/c$. The four material labels on the geodesic waist are untouched by both modifications at every phase. At the endpoint the two opposite semiaxis pairs are exchanged; their length difference forces the rigid-motion material discrepancy to exceed $.53295$ by the triangle inequality. As $2/c<.53295$, sufficiently small $\epsilon$ preserves $.2D_0<.53295$. Choose a fixed $\rho$ strictly between $\bar D/10$ and $\operatorname{reach}X(M)$. The signed normal map on the compact closed tube of radius $\rho$ is a $C^1$ embedding. Normal maps of the marked surfaces, after undoing $\Phi_h$ on the material domain, are uniformly $C^1$ close to it as $\epsilon$ decreases. The embedding property on this compact domain persists. Every point at distance less than $\rho$ from a closed surface has a minimizing normal segment, so this uniform normal injectivity gives reach at least $\rho$ in all phases. Finally $D_0\le\bar D+2\sup|F_0-X|<10\rho$ for sufficiently small fixed $\epsilon$. The proof uses a strict thickness margin on the same closed receiver.

## Shorter core for a different static design

The same cutoff waist and the same two marked disks can be used with $c=3.60$ and $L=.02$. This changes the belt metric to $r=r_0+(1-\cos(cs))/(2c)$. On this shorter belt an unconditional strict lower barrier follows directly from the characteristic system of R1381. Put $h=r'/r$, $B=c\cos(cs)/(2r)$, $a=-(h+c\tan(cs))/4$, and $M=2r/\cos(cs)$. At an upper face $U=M$ or $V=M$ the coefficient of the other variable is $a+h(1+BM^2)=3(h+c\tan(cs))/4\ge0$. Hence $U,V\le M$ as before. At a lower face $U=d>0$ with $d\le V\le M$ its source $a(V-d)+hV(1+Bd^2)$ is at least $-|a|M$, and likewise at $V=d$. From $.859<r_0<.8591$ and $0\le cs\le.072$ we have $h<.042$, $c\tan(cs)<.261$ and $M<1.727$. Thus $|a|M<.131$ and the comparison $d(s)=r_0/(.5+A)-.131s$ gives
$$
 U,V>.859/3.054-.131(.02)>.2786>1/3.60 .
$$
The periodic continuation argument applies to the full short belt. Its largest absolute principal curvature is again exactly $c$. The characteristic speed is below $2.91$; the previously specified two patch trajectories have ample room. The lower bound on the waist chords for separation $\ge.88$ exceeds $.61112-.0057$ before the two horizontal drift corrections, which now sum to at most $cL^2=.00144$. The resulting chord exceeds $2/c$. For smaller separation the intrinsic distance is at most $\sqrt{(.04)^2+(.88\cdot.860)^2}<\pi/c$. Consequently the short belt is embedded and has reach exactly $1/c$ including its boundary.

For this value of $c$ the curvature upper bound on receiver diameter is $10/c=2.777\ldots$. The sufficient static hypotheses now include the separate strict material budget $\bar D<5(.53295)=2.66475$ (or $\bar D<5$ times the actual waist semiaxis gap). Together with the same global material motion and strict reach margin, this permits exactly the same two-disk modification and yields the claimed closed movie whenever the static receiver is built.
