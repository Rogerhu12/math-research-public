# R2445. Exact radial slope and acceleration conditions for a finite isometric-core splice

Consider the R2441 splice $Y=F+a(r)(P-F)$ between a current immersion and a rigid copy of its reference on a regular coordinate disk in the material plane. Fix a target relative Gram error $0\le\varepsilon<1$ and an upper bound $k$ on both absolute principal curvatures. There is an exact one-dimensional differential inclusion for *all* radial profiles producing this geometric control. It uses the true fundamental forms, retains the signs of the curvature, and has no derivative of a parabolic null direction.

At a point $x=rv$ write $w$ for the unit vector perpendicular to $v$ in the material coordinate plane. All directional derivatives below are Cartesian derivatives contracted with $v,w$ at the point. Set $\Delta=P-F,\ D=\Delta/r,\ E=d\Delta,\ H_a=(1-a)d^2F+a\,d^2P$. Write $t=\log r,\ b=da/dt,\ c=d^2a/dt^2,\ V=[dF+aE]v,\ U=[dF+aE]w$. Then
$$
 dY(v)=V+bD,\quad dY(w)=U,\qquad
 \begin{aligned}
 Y_{vv}&=H_a(v,v)+[2bE(v)+(c-b)D]/r,\\
 Y_{vw}&=H_a(v,w)+bE(w)/r,\\
 Y_{ww}&=H_a(w,w)+bD/r .
 \end{aligned}
$$
These formulas follow from $da=b\,v^\flat/r$ and the radial Hessian $r^{-2}[(c-b)v^\flat v^\flat+bw^\flat w^\flat]$.

**Radial slopes.** Write $V_b=V+bD$, and use the three target metric entries $G_{vv},G_{vw},G_{ww}$ in the same frame. For each sign $s=+1,-1$ put
$$
 A_s=s[(1+s\varepsilon)G_{ww}-|U|^2],\quad
 B_s(b)=s[(1+s\varepsilon)G_{vw}-U\cdot V_b],\quad
 C_s(b)=s[(1+s\varepsilon)G_{vv}-|V_b|^2].
$$
The Gram condition holds precisely when for both signs $A_s,C_s\ge0$ and $A_s C_s-B_s^2\ge0$. Thus for fixed $r,a$, each angle contributes only scalar inequalities of degree at most two in $b$. When $A_s=0$ the exact conditions are $B_s=0,C_s\ge0$, including zero-width feasible intervals. The intersection over all angles is the allowed slope set $\mathcal B(r,a)$. The lower metric bound guarantees immersion. A lower-side quadratic can admit separated intervals, which are retained.

**Radial accelerations.** For an allowed slope let $N=(V_b\times U)/|V_b\times U|$, let $g$ be the actual metric just computed, and let $B_{ij}=N\cdot Y_{ij}$. Then $B_{vv}=\beta+\gamma c$, where $\beta=N\cdot[H_a(v,v)+(2bE(v)-bD)/r]$ and $\gamma=N\cdot D/r$. Both $B_{ww}$ and $B_{vw}$ are independent of $c$. The signed curvature gate is exactly the requirement that $k g+s B$ be positive semidefinite for both $s$. For each sign put $A_s^k=kg_{ww}+s B_{ww}$, $B_s^k=kg_{vw}+s B_{vw}$. If $A_s^k>0$, its single remaining inequality is
$$
 kg_{vv}+s\beta+s\gamma c\ \ge\ (B_s^k)^2/A_s^k .
$$
If $A_s^k=0$, require $B_s^k=0$ and the same inequality with zero right side. If $A_s^k<0$, the acceleration set is empty. These are closed half-lines, the entire line or the empty set. Their intersection over both signs and all angles is therefore one closed interval $\mathcal C(r,a,b)$, possibly empty, unbounded or a singleton. This statement includes $\gamma=0$.

In particular a $C^2$ radial transition with a positive exact inner disk and fixed outer disk exists at given radii $r_i,r_o$ precisely when on $[\log r_i,\log r_o]$ there is a twice continuously differentiable scalar $a$ satisfying $a'=b\in\mathcal B(e^t,a)$, $b'=c\in\mathcal C(e^t,a,b)$, with endpoint data $(a,b,c)=(1,0,0),(0,0,0)$. If a monotone convex blend is desired also impose $0\le a\le1,\ b\le0$. Open margins on compact radii persist under sufficiently close clamped $C^2$ approximation of the profile. Testing a finite set of angles gives necessary conditions. An independent angular-net test remains a numerical test until a uniform angular enclosure or analytic error remainder covers the full circle.
