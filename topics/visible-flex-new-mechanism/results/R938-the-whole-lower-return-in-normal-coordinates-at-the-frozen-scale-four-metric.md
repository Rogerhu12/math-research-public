# A normal extension of the whole lower return at the scale-four reference

This construction keeps the full initial surface of [the scale-four bending sphere](R938-a-complete-marked-reference-sphere-with-a-large-bending-disk-and-one-frozen-metric.md), including its initially nonzero bend. It gives both radius-$.28$ ball inequalities from **every lower hard point to every point of the returning quarter-turn**, and both orders between the upper hard disk and this entire return at the explicit upper motion $b_z=-t/4$. Both normal balls from the corrected returning quarter-turn avoid the whole lower disk. Returning-segment self-pairs and the remaining wall retain separate conditions.

## One field with the original complete initial metric

Write $R=1.005$, $a=-.1$, $\rho=.34$, $q=.30$, $e=1/256$, $\tau=.28$. For the lower disk let $\theta_\mu=\mu\alpha$ and use the planar generator $F_\mu(u,v)=(C_\mu(u),v,-1-J_\mu(u))$ and upward unit normal $m_\mu(u)=(\sin\theta_\mu,0,\cos\theta_\mu)$. The variables $u,v$ are unbent planar coordinates. For $h\ge0$ set
$$
 \Psi_\mu(u,v,h)=F_\mu(u,v)+h\,m_\mu(u).
$$
In the orthonormal coordinates given by the generator tangent, the $v$-axis and $m_\mu$, the columns of $D\Psi_\mu$ have lengths $1+h\theta'_\mu$, 1 and 1. For $u_1,u_2$, the oriented generator chord $d=F_\mu(u_2,v_2)-F_\mu(u_1,v_1)$ satisfies $d\cdot m_\mu(u_2)\ge0$ and $d\cdot m_\mu(u_1)\le0$. This follows by integration of its tangents, since the turning angle increases and stays in $[0,\pi/2)$. Expanding the square therefore gives, for $h,k\ge0$,
$$
 |\Psi_\mu(u_2,v_2,h)-\Psi_\mu(u_1,v_1,k)|^2
 \ge |d|^2+(h-k)^2 .
\tag{1}
$$
The extra normal-normal term is $2hk(1-m_1\cdot m_2)\ge0$. The normal extension is injective and regular throughout the half-space in these coordinates.

On the original lower rounded turn, $(u,v)=(R+c(y))(\cos p,\sin p)$ and $h=j(y)$, where $c,j$ integrate the cosine and sine of its angle and $0\le y\le q\pi/2+e$. The lower disk has $h=0$. Let $\Phi_{\mu_0}$ be the original spatial triangular map at $\mu_0=1/512$, evaluated on the unbent position $(u,v,-1+h)$. Use the corrected physical position
$$
 W_\mu=\Psi_\mu+\Phi_{\mu_0}-\Psi_{\mu_0}.
\tag{2}
$$
On the hard disk add the three original stationary marks. Equation (2) equals the original entire return at time zero, and the original moving disk at $h=0$. The quarter-turn has $h=h'=h''=0$ on its disk boundary. Hence the correction welds there with all six material traces. On the outer shoulder one can multiply $W_\mu-\Phi_\mu$ by a smooth material cutoff equal to one on the lower return and near its other seam, then zero on a whole neighborhood of the upper cap. This produces one global Cartesian field and preserves the entire initial tensor. Additional free corrections away from the lower return preserve the estimates below. A correction placed on the return itself needs its own position and normal budgets.

## All lower-disk sources and both signs

Along the returning quarter, $0\le h\le c<.302$. For the strict endpoint bound, its cosine integral is $q$ plus the cosine integral against the excess measure $dy-q\,d\alpha$. This measure has mass $e/2$ on each ramp. On the last ramp $\cos\alpha\le e/(2q)$, by symmetry of the integrated turn. Thus $c\le q+(e/2)(1+e/(2q))<.302$. Symmetry also gives $j\le c$ on the quarter. As the turning rate is at most $1/q$, its planar rolling circle at the origin gives $c^2+h^2\ge2qh$. Directly, on differentiation of $c^2+h^2-2qh$ the half derivative is the chord projected on the current tangent minus $q\sin\alpha$, and the increasing-angle integral of that tangent projection is at least $q\sin\alpha$.

For any unmarked source $(u_1,v_1)$ in the radius-$R$ disk, the planar material distance to $(u,v)$ is at least $c$. Along the straight material segment on the rolled sheet the physical velocity has unit length and turning rate at most $1/\rho$. The first $c$ units have squared chord at least $4\rho^2\sin^2(c/(2\rho))$, by integrating the two-tangent cosine comparison. Increasing the segment to its full length only increases the chord, since any two of its velocity vectors have nonnegative dot product. Put $d=F_\mu(u,v)-F_\mu(u_1,v_1)$. Then
$$
 |d|^2\ge c^2(1-c^2/(12\rho^2)).
$$
For the lower point's inward center, (1) with $k=\tau$ yields the following squared excess over $\tau^2$:
$$
 |d|^2+h^2-2\tau h
 \ \ge\ h\left[.04-\frac{h(.60-h)^2}{12\rho^2}\right]>.0169h
 \qquad(h>0).
$$
Indeed $x-x^2/(12\rho^2)$ is increasing over the range of $x=c^2$, where $c^2\ge h(.60-h)$, and $h(.60-h)^2\le.032$. For the lower point's outward center at $h=0$, the original disk's two-sided radius-$\rho$ bound gives excess at least $(1-\tau/\rho)|d|^2$. Raising $h$ cannot diminish that bound since $d\cdot m_\mu(u)\ge0$ and $m_\mu(u)\cdot m_\mu(u_1)\ge0$. It is larger than $.048h$ for $h>0$ by the same chord estimate and $h\le.302$.

It remains to pay the nonzero difference in (2) from the pure normal extension. In the original triangular map write $z'=-1+h-\chi(-1+h)J_{\mu_0}(u)$. Here $J_{\mu_0}<.0044$, $|u-C_{\mu_0}|<.000009$, and $\sin\theta_{\mu_0}<.00307$. The smoothstep cutoff gives $0\le1-\chi(-1+h),1-\chi(z')\le27h^3$. The horizontal difference is $(1-\chi(z'))(u-C_{\mu_0})-h\sin\theta_{\mu_0}$, and the vertical difference is $h(1-\cos\theta_{\mu_0})+(1-\chi(-1+h))J_{\mu_0}$. Their Euclidean norm is at most $.00311h+.120h^3<.0141h$. If a corrected point entered an open ball, the uncorrected squared excess would be at most $2\tau(.0141h)+(.0141h)^2<.0080h$, contradicting the smaller of the two bounds. At $h=0$ use the disk's own inequalities. For a marked source its planar radius is below $.56$, so the chord comparison can use $.44$ in place of $c$. The inward-center squared excess is then greater than $.08$ and the outward excess greater than $.028$ before correction, by the same formulas. The displacement $.0141(.302)$ and the mark's change of less than $10^{-6}$ in center position preserve both signs.

## Upper-disk contacts with the return

For the vertical upper motion $(0,0,-t/4)$ the upper point $A$ has height at least $-.314$ and horizontal radius below $.508$. The same bounds hold after any of the intrinsic angular registrations of the upper Enneper disk accompanied by the counter-yaw. For $u\ge0$ on the return, $u-C_\mu(u)\le J_\mu(u)$ by $1-\cos\theta\le\sin\theta$. Projection on the horizontal unit vector $(u,v)/(R+c)$ gives the pure normal extension horizontal radius at least $R+c-J_\mu$. Its depth below $A$ is at least $.686+J_\mu-h$. The sum of its horizontal and vertical separations from $A$ is consequently at least $1.183+c-h\ge1.183$. For $u\le a$ the horizontal radius is at least $R$ and for $a<u<0$ the $|v|$ component alone exceeds $\sqrt{R^2-.1^2}>1$. The horizontal gap then exceeds $.492$ and its depth below $A$ exceeds $.383$. Even the weaker of these estimates gives distance greater than $.62$ before the correction in (2), which costs less than $.0043$. The final distance exceeds $2\tau$, proving both orders and both normal signs regardless of the source normal.

These analytic estimates use the original mathematical turning profiles throughout the phase interval. A numerical position with stored finite primitives and any added spatial coefficients must recompute its actual normal and its full cross-pairs. In particular the injectivity assertion for the pure map (1) does not by itself certify injectivity of the corrected whole sphere.


## The returning source's inward ball against the entire lower disk

Write $m=m_\mu(u)$ and let $V=\cos\alpha,\ W=\sin\alpha$ denote the returning planar quarter's unit tangent components. For the pure normal extension set $d=1+h\theta_\mu'(u)\ge1$. In the orthonormal basis of the lower generator tangent, the $v$-axis and $m$, the returning normal on the inward side is
$$
 n_*=\frac{(-W\cos p/d,-W\sin p,V)}{\sqrt{V^2+W^2(\cos^2p/d^2+\sin^2p)}}.
$$
In particular $m\cdot n_*\ge V$ and its component perpendicular to $m$ has length at most $W$. Every lower disk point belongs to the closed half-space below the tangent plane at $F_\mu(u,v)$. This follows from the same chord projection as in (1); a downward mark only lowers its projection along $m$. Since $h=\int\sin\alpha\,dy\ge q(1-V)$,
$$
 h+\tau m\cdot n_*-\tau\ge h(1-\tau/q)=h/15 .
\tag{3}
$$

Let $E=\Phi_{\mu_0}-\Psi_{\mu_0}$ be the fixed correction. The two displayed expressions in the preceding section give, at fixed $h$ or $u$ respectively,
$$
 |E_u|<.014h,\qquad |E_h|<.00311+.36h^2 .
$$
In detail $|\chi'(-1+h)|,|\chi'(z')|\le81h^2$, $|\chi'|\le2.61$, $J_0'<.0031$, $|1-C_0'|<.000006$ and $\theta_0'\le1/(512\rho)$. In the $u$ derivative the two-component absolute sum is below $.00578h+.000003h^2+.084h^3$. In the $h$ derivative use $|z'_h|\le1+2.61(.0044)<1.012$. The corresponding sum is below $.00308+.359h^2$, giving the assertions for $h\le.302$.

In the two material unit directions $(\partial_y,(R+c)^{-1}\partial_p)$ the unbent return has orthonormal tangent rows. The pure normal extension stretches no vector less than one. The derivative of $E$ in those directions has operator norm at most $r=.014h+(.00311+.36h^2)W$, because the $u$ gradient has norm at most one and the $h$ gradient has norm $W$. Here $r<.041$. Any pure unit tangent is within $r$ of the corrected tangent plane, by applying the correction to its pure preimage of norm at most one. Thus the angle of the oriented normals has sine at most $r$, with the sign fixed by continuation from zero correction. In particular the loss in $m\cdot n$ is bounded by $Wr+.501r^2$. Now $W^2\le 2h/q$, and also $W^2\le1$. Consequently
$$
 Wr/h\le .014+2(.00311)/q+.36(.302)<.144,\qquad
 r^2/h\le 2(.014)^2(.302)+4(.00311+.36(.302)^2)^2/q<.018 .
$$
Including the position correction from (2), the loss in (3) is less than $(.0141+.28(.144+.501(.018)))h<.058h$. The corrected inward center is therefore at height at least $\tau$ above the supporting lower tangent plane, measured in direction $m$. All lower points, including the held marks, stay outside that open ball. At $h=0$ use the lower disk's own inequality. This establishes the third of the four ordered signs between the hard lower disk and the corrected whole quarter. The remaining sign is treated below.

## The returning source's outward ball against the entire lower disk

Let $F$ be the rolled lower disk at the current phase without its three downward marks, $B=R+c$, and $(u,v)=B(\cos p,\sin p)$. Write $T=(\cos\theta_\mu(u),0,-\sin\theta_\mu(u))$ and $e=(0,1,0)$. For any lower target $q_0$, put $d_0=F(u,v)-q_0$. In this paragraph $q_0$ is unmarked. Projection onto $(T,e)$ sends $(x,y)$ to $(U(x),y)$ up to translation, with
$$
 U'(x)=\cos(\theta_\mu(x)-\beta)>0,\qquad
 U''(x)=-\sin(\theta_\mu(x)-\beta)\theta_\mu'(x),\qquad \beta=\theta_\mu(u).
$$
For every $R\le b\le B$, the projected radius-$b$ circle is simple and strictly convex. Indeed its signed curvature numerator, divided by $b^2$, is $U'(x)-x(1-x^2/b^2)U''(x)$. If $x>0$, the potentially adverse case is $\beta>\theta_\mu(x)$. For $x\ge0$ the initial increasing ramp of $\theta_\mu'$ is past, so $\theta_\mu(x)>x\theta_\mu'(x)$ and $\tan(\beta-\theta_\mu(x))\le\cot\theta_\mu(x)<1/\theta_\mu(x)$. If $x<0$, the potentially adverse case with nonzero derivative requires $-.1<x<0$ and $\beta<\theta_\mu(x)$. Here $|x|\theta_\mu'(x)\tan\theta_\mu(x)\le(.1/.34)\tan(.1/.34)<.1$. This proves the claimed sign, including on the constant pieces.

Use the planar support direction $a_p=\cos p\,T+\sin p\,e$. At $b=B$ the unique support point is $(u,v)$ since $U'(u)=1$. At any $b$ let $\psi$ denote the angle of its support point. Differentiation of that maximum with respect to $b$ gives
$$
 \cos p\, U'(b\cos\psi)\cos\psi+\sin p\sin\psi
   =\sqrt{\cos^2p\,U'(b\cos\psi)^2+\sin^2p}.
$$
The equality follows because the radius vector at this constrained maximum is parallel to the outward gradient of the support functional in the material plane. If $\cos p>.44$ or $\cos p<-.10$, all $b\cos p$ are on the same final or initial straight piece as $u$: $R(.44)>-.1+.34\Theta+1/256$, $R(-.10)<-.1$. Hence $\psi=p$ and the derivative is exactly one. In the remaining angles $|\sin p|\ge\sqrt{1-.44^2}>.897$. Integrating from $R$ to $B$ gives the bound for *every* lower target
$$
                         a_p\cdot d_0\ge .897c .                           \tag{4}
$$

Write $L=\sqrt{V^2+W^2(\cos^2p/d^2+\sin^2p)}$ for the normalizing denominator of $n_*$, so $1/d\le L\le1$. First take $W\ge.58$. Project the vector from the lower target to the pure outward center $F+h m-\tau n_*$ onto $a_p$. By (4) its length is at least
$$
 .897c + \tau W(\cos^2p/d+\sin^2p)/L
 \ge W(.897q+.908\tau)>.303.
$$
Indeed $c\ge qW$ by integrating the turning-speed bound. Off the angular window just considered $d=1$, and on the window $d\le1+.302/.34$ with $\cos^2p\le.44^2$. The corrected outward center moves by at most $|E|+\tau|n'-n_*|<.0141(.302)+.28(1.001)(.041)<.016$. Here $n'$ is the normal of (2), and the factor $1.001$ converts its sine-angle bound to Euclidean chord length at sine less than $.041$. The actual outward ball therefore misses all lower targets; the additive mark displacement below $2^{-30}$ fits the same strict margin.

For $W<.58$, $\alpha<.62$ and $V>.81$. From the nonnegative measure $dy-q\,d\alpha$ of total mass $e$,
$$
 h\le q(1-V)+eW<.060,\qquad L\ge1/(1+.060/.34)>.84.
$$
The returning angular rate has been nondecreasing up to this point, the final ramp being near $\pi/2$. Convexity of $\alpha$ on $[0,y]$ gives $h\le y\alpha(y)/2$, while $c\ge yV$. Consequently $Wc/h\ge 2(\sin\alpha/\alpha)\cos\alpha>1.51$ for $h>0$. Put $b_*=(\cos p/d)T\cdot d_0+\sin p\,e\cdot d_0$. Equations (4) and $d-1\le h/\rho$ give $b_*\ge.897c-.44h|d_0|/\rho$; the denominator correction vanishes outside the angular window. The lower generator's supporting plane and its radius-$\rho$ two-sided ball give $0\le m\cdot d_0\le |d_0|^2/(2\rho)$. For $D=d_0+h m$ these inequalities and $V/L\le1$ imply
$$
 |D|^2-2\tau n_*\cdot D\ \ge
 A|d_0|^2+h^2-2\tau h+2\tau W(.897)c
 - 2\tau W\frac{.44h}{\rho L}|d_0|, \qquad A=1-\tau/\rho>.176 .
$$
After replacing $(D,n_*)$ by $(D+E,n')$, the downward error in this **squared** margin is at most $2(|d_0|+h)B_0+2\tau|E|$, with $B_0=|E|+\tau|n'-n_*|\le .0075h+.00125W$ on $h<.060$. Completing the square in $|d_0|$ costs at most $[\tau W(.44h)/(\rho L)+B_0]^2/A$. Per unit $h$, this cost is below
$$
 \frac{[(.432(.060)+.00125)\sqrt{2/q}+.0075\sqrt{.060}]^2}{.176}<.031,
$$
using $W^2\le2h/q$. The two remaining losses per unit $h$ are $2B_0<.0024$ and $2\tau|E|/h<.0021$. The initial positive coefficient $2\tau(.897(1.51)-1)>.198$ thus leaves a corrected squared margin greater than $.15h$.

A marked target moves by less than $2^{-30}$. For $h\ge10^{-7}$ the squared margin lost is less than $2(3)2^{-30}+2^{-60}<.15(10^{-7})$: the chord to the center is below $3$ by the developed lower material length $2R+c$, plus $h$, $\tau$ and $|E|$. For smaller $h$ a mark has material radius below $.56$. Its distance along the developed sheet from $(u,v)$ exceeds $.44$. The radius-$\rho$ chord comparison used above gives outward squared margin at $h=0$ against a source at $F(u,v)$ of at least $(1-\tau/\rho)[2\rho\sin(.44/(2\rho))]^2>.028$. In this formula $u,v$ stay fixed while comparing the normals $m$ and $n'$; this comparison uses the rolled sheet extended beyond radius $R$. Since $W^2\le2h/q$, the difference $|n'-m|\le2W+1.001r<.0021$. Including $h+|E|$ and the mark displacement loses less than $.005$ in squared margin. Thus the fourth ordered sign holds down to the glued rim. Together the four signs control the ideal hard lower disk against the whole corrected lower turn for every phase. The return's self-pairs and contacts with the rest of the free shoulder, and the complete metric and diameter requirements, still require their own estimates.
