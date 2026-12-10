# R1615. A moving angular seed with two independent modes and one unchanged quarter-symmetric metric

**Proved.** For any chosen $m=6,10,14,\ldots$ one can tune an entire smooth meridian to support both the second and the $m$th angular mode with the same exact quarter-shift metric after adding both displacements. For $m=6$ this gives a spatial-$C^2$ movie of closed embeddings with actual material displacement above $.2D_0$, changing image, exact angular entry and an open belt of exact full metric. The narrow-transition proof loses the required normal tube. The [finite-width solves and same-input refinement](../notes/2026-12-10-r1615-one-shared-meridian-and-two-angular-seeds.md) aim at the tube and both outstanding pointwise metric conditions simultaneously. Compare the single-mode [R1600](R1600-a-thick-dihedral-sphere-with-a-macroscopic-material-relabelling.md) and the different torus and prescribed first velocity in [R1554](R1554-two-resonant-angular-modes-give-an-axial-first-stroke-and-a-strict-second-order-obstruction.md).

Write $e_r,e_q$ for the usual rotating horizontal pair. Start with the R1600 construction, but allow $P$ to be odd, equal to $B+O(e^{-2x})$ on the positive ray, and $Q=P'/2-P^2$. Use $G''+QG=0$, $G(0)=1,G'(0)=0$, $r=1/G$, $u=G'/G$, $z'=Lr^2$, $z(0)=0$ and $X=r e_r+z e_z$. For now suppose $G>0$, $G\sim c\exp(Bx)$ as $x\to+\infty$, $c>0$, and take the tail either constant or analytic in $\exp(-2x)$, with $0<B<2/3$. Put
$$
 h=\exp(-2\int_0^x P),\qquad h_2=h,\qquad h_6=h^3 f,\qquad
 f''-12 P f'+12P'f=0 .
$$
Use the bounded right solution for $f$ and require $f'(0)=0$. A nonzero solution then has $f(0)\ne0$; normalize it to one and extend evenly.

## Exact metric cancellation

In fact any even $m=2\bmod4$ with an even decaying solution $h_m''+m^2 Qh_m=0$ gives the field
$$
 a_m=r h_m,\qquad b_m=(u h_m-h_m'/m^2)/L,\qquad
 Y_m=a_m\cos(mq)e_r-(a_m/m)\sin(mq)e_q+b_m\cos(mq)e_z .
$$
For $m=2,6$ the two displayed equations above give exactly these equations. The $q$ derivative has radial component $-(m-1/m)a_m\sin(mq)$ and no angular component. The mixed variation vanishes by $r a_m'+(m^2-1)r'a_m+m^2z'b_m=0$. The meridian variation vanishes because $b_m'=u(h_m'-u h_m)/L$. Thus **every** real linear combination $Y$ has zero first variation of metric at $X$, and the actual map $X+Y$ has metric $g_X+dY^\mathsf T dY$ exactly. It is immersive at all finite $x$ with no smallness assumption. The even decaying solutions are proportional to $e^{-mBx}$ times an analytic factor on an analytic tail (the larger indicial exponent in $e^{-2x}$). Therefore $a_m=O(r^{m+1}), b_m=O(r^m)$ with differentiated expansions. For $m=2$ use the regular leading terms of R1600. This gives a $C^2$ immersion including both poles.

With only these frequencies the material quarter shift changes $Y$ to its negative up to the spatial quarter rotation. The coordinate reflection is still an actual mirror. If $Y=\sum e_mY_m$ has each $h_m(0)=1$ and $0<\sum e_m<1$, the two axis chords at the waist have lengths $2(1\pm\sum e_m)$. The material lower bound after the reflected reverse of a path to the adjacent mirror is $2\sum e_m$, even allowing improper alignments. The coefficients entering this test are the **actual sum**, not the absolute values of the separate amplitudes. The exact initial metric has the mixed products between different $Y_m$ and those products must be retained.

## The additional boundary condition is attainable, for any one of the higher frequencies

Fix $m=6,10,14,\ldots$ and $p=B/3$. On $x>0$ take a step to $p$ just to the right of a flat central interval ending at $x=l>0$, followed at $x=l+d$ by a step to $B$. At a jump $\Delta P$ the transfer on a solution $v$ of $v''+j^2Qv=0$ fixes $v$ and adds $-j^2\Delta P\,v/2$ to $v'$. Starting at $(1,0)$ for $j=m$ the data just before the second jump are
$$
 v=\cosh z-\tfrac m2\sinh z,\qquad
 v'/(mp)=\sinh z-\tfrac m2\cosh z,\qquad z=mpd .
$$
Decay on the last ray requires $v'/(mp)=(m-3)v$ before the jump. Thus
$$
 \tanh(mpd)=\frac{3}{m-1}.
$$
The zero is simple: the matching functional is a positive constant times $\cosh z(\tanh z-3/(m-1))$. For $m=6$ this gives $d=\log(2)/(2B)$. The function $G$ corresponds to $j=1$ and is positive through the steps. Its logarithmic derivative just before the second step exceeds $-p/2$ since it starts the plateau at $-p/2$ and obeys $u'=p^2-u^2$; just after, it exceeds $-3p/2>-B$. This ensures positivity and a strictly positive growing coefficient on the final constant ray.

Replace each jump by a fixed smooth monotone step compressed into an interval of width $\epsilon$, retaining the flat center and constant tail. In the rescaled layer coordinate $\tau$ the equations are $v_\tau=\epsilon v'$, $(v')_\tau=j^2(\epsilon P^2-P_\tau/2)v$. Their transfer matrices converge uniformly to the jump transfers by continuous dependence for linear ODEs on a fixed compact interval. The transfers are independent of $d$ apart from the ordinary plateau length. Take two $d$'s bracketing the simple zero. For every sufficiently small fixed positive $\epsilon$ the signs remain opposite and the intermediate value theorem gives a smoothed profile with the exact decaying mode. The strict conditions on $G$ persist, including inside the layers by the same rescaled estimates. Even reflection solves through the flat central interval. The mode $2$ has been exact for every step width from the beginning.

## The smooth tuning also admits the full material chord scale

Take $m=6,\ B=.5704,\ L=.45B,\ Bl=.02,\ e_2=.332$. First set $e_6=0$. We prove embeddedness and $D_0<3.30$ with room for sufficiently small fixed nonzero $e_6$ and sufficiently narrow fixed smoothing. This is not a curvature certificate for the sharp steps.

Work with $\lambda=L/B$, $U=u/B,\ \rho=P/B$, $k=hG^2$. In the step model put $T=\tanh(\log(2)/6)$. At the start of the last ray let $G=g$, $h=H$, $U=-a$, and $J=\int_0^{l+d}BG^{-2}\,dx$. Then
$$
 g=\frac{1-T/2}{\sqrt{1-T^2}},\quad
 H=2^{-1/3},\quad
 a=\frac13+\frac{1/2-T}{3(1-T/2)},\quad
 J=.02+\frac{3T}{1-T/2}.
$$
The following outward bounds use only rational arithmetic and cubing positive quantities, since $T=(2^{1/3}-1)/(2^{1/3}+1)$:
$$
 .948<g<.950,\quad .793<H<.795,\quad .468<a<.471,\quad
 J<.39,\quad M=g^2(1-a^2)>.698 .
$$

On the last ray $U$ increases from $-a$ to $1$, and integration of $U'=B(1-U^2)$ gives
$$
 r^2=(1-U^2)/M,\qquad z=\lambda[J+(U+a)/M],\qquad
 h=H\frac{1-a}{1+a}\frac{1-U}{1+U}.
$$
Thus $0\le b=h(U+1/2)/\lambda<.325$ since $(1-U)(U+1/2)/(1+U)$ is maximized at zero. Bounding the horizontal norm by $r(1+e_2 h)$ gives these strict upper pairs for horizontal norm and absolute height respectively:
$$
 \begin{array}{c|ccc}
 U&[-a,0]&[0,1/2]&[1/2,1]\\ \hline
 \text{horizontal}&1.515&1.315&1.072\\
 \text{vertical}&.589&.911&1.234
 \end{array}
$$
Before the last ray $r<1.056,\ h\le1,\ z<.176$, and $0\le U+\rho/2<.036$ including the jumps in the limiting rescaled coordinates. Indeed $U+\rho/2$ is unchanged through each jump and increases from zero on the first nonflat plateau. The squared norms are all below $1.65^2$. The same strict bound holds after smoothing by uniform convergence of $G,h,z,U+\rho/2$ through the layers and the compact ray formulas with their continuously varying initial values.

The vertical derivative on each material generator is positive if
$$
 \lambda^2>e_2 k|U(U+2\rho)|.
$$
In the first plateau $|U|\le1/6$, $\rho=1/3$, $k\le1$. In the second transition $k\le .795(.950)^2$ in the limit, $-\rho/2\le U<0$ and $\rho\le1$, hence $|U(U+2\rho)|\le3/4$. The first transition has $\rho\le1/3$. On the last ray $k=Hg^2(1-a)^2/(1+U)^2$ decreases; until $U=0$ the same $3/4$ bound applies, and afterwards $U(U+2)/(1+U)^2\le3/4$. These estimates leave strict margin for smoothing. The exact smooth profiles satisfy $U+\rho/2\ge0$ by the Riccati equation of R1600. Thus $b\ge0,\ a_2'\le0$. Write $Z=z+e_2 b\cos2q$ and $c=\cos2q$, $E=e_2h$. For the horizontal position $Y_H$ and cross product $N=F_q\times F_x$, direct expansion gives
$$
 Y_H\cdot N_H/r^2=(1+E c-\tfrac34 E^2\sin^22q)Z_x
          +2e_2^2 b hP\sin^22q>0.
$$
Here $h r'-a_2'=2r hP$. Thus every horizontal section at a height strictly between the poles is a polar graph. Indeed $Z_x>0$ gives a single generator point per $q$, and the azimuth derivative along this section is $(Y_H\cdot N_H)/(|Y_H|^2Z_x)>0$. The azimuth has degree one since the horizontal radial component stays positive. This proves embeddedness for the whole compact sphere.

## One actual movie, and why its sharp layers must be changed

These arguments are uniform for $0\le e_2\le .332$. Choose the smoothed resonance, then a sufficiently small fixed nonzero $e_6$ of either sign. By compactness and openness of $C^2$ embeddings, the entire path $X+\tau Y$, $1\ge\tau\ge0$, $Y=.332Y_2+e_6Y_6$, is embedded. Its initial diameter remains below $3.30$ and $.332+e_6>.330$. To keep angular speed exactly, at each $x$ multiply the horizontal position and the height oscillation about $z$ by the ratio of the initial to the current perimeter and match arclength from zero. We justify embeddedness after this normalization by a further change of center height.

Call the matched horizontal map $V$ and the matched vertical oscillation $\zeta$. Let $J_q=\det(V,V_q)$ and $J_x=\det(V,V_x)$ in the horizontal plane. Then $J_q/r^2$ is bounded below by a positive constant. Indeed at $e_6=0$, before the positive scaling and angular diffeomorphism, this ratio is $1+E c-3E^2\sin^22q/4$ with $E=\tau e_2h$. The scaling preserves the sign, and the inequality is open uniformly after compactification. At a pole the scale is $1+O(r^2)$ and the relabelling is $q+O(r^2)$ with scaled derivatives, from the speed formula and the expansions of the two modes. Thus $\zeta_x,\zeta_q=O(r^2)$, $J_x=O(r^4)$ there. Use a center $Z$ satisfying
$$
 Z'=Lr^2+M_*(1-\tau)\chi(x)r^2,\qquad Z(0)=0.
$$
Here $\chi$ is even, zero on a smaller central strip and one before leaving the flat interval. We require
$$
 Z'+\zeta_x>0,\qquad Z'+\zeta_x-(J_x/J_q)\zeta_q>0.
$$
On the flat strip $P=u=0$, the $h_m$ are constant and $\zeta=0$; hence both hold there. At $\tau=1$ both hold by the unscaled argument, still uniformly after division by $r^2$ since the limit is strictly positive. Indeed $z'/r^2=L$, the second-mode correction has strictly smaller limit by the strict slope margin and the higher mode has zero limiting contribution. Compactness gives both for $\tau$ near one. On the remaining set the divided adverse terms are bounded, so a sufficiently large finite $M_*$ gives both. The same section argument proves embeddedness.

After these changes the initial sphere is unchanged. The angular entry is exact and the whole metric is fixed on the central strip because the normalized ring is constant along its generators there. The pole expansions give continuous spatial $C^2$ regularity. At $\tau=0$ there is an actual rotational image with the required diagonal mirror since the angular speeds used for matching are even and quarter-periodic. By increasing $M_*$ one can make the pole chord strictly longer than the initial diameter, so there is certainly a noncongruent image. The reflected reverse path then gives the material bound above $.2D_0$.

This construction alone cannot be used at arbitrarily small layer width under the required tube constraint. Already at $e_6=0$, across the first jump at $q=0$, the horizontal radial derivative goes from zero to $Bp_*(1-3e_2)/2$ where $p_*=1/3$, while the vertical derivative remains bounded above and below by positive constants. The longitudinal tangent therefore turns by a fixed positive angle on an arc of length $O(\epsilon)$. It lies in the mirror plane and is a geodesic, so the absolute normal curvature becomes unbounded. For each fixed sufficiently narrow layer the excess persists for sufficiently small nonzero $e_6$ by continuity. This is the reason for the separate smooth finite-width deformations and full fixed-metric position trials.
