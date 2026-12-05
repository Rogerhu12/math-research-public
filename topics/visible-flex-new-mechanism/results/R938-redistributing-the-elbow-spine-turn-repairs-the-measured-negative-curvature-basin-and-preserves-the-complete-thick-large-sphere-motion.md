# Redistributing the spine turn repairs the negative-curvature basin of the compact elbow

There is a new continuous physical motion of $C^2$ embedded spheres of constant area, with $D_0<7.302$, reach at least $.7315$ throughout, and at the same final frame $\delta_{\rm mat}>2.96$ and $\delta_E>.836$. In the formerly obstructing inner negative-curvature strip, the new compact endpoint has the same most negative Gaussian curvature as the expanded endpoint. These statements concern the changing surfaces. A common intrinsic metric still has to be constructed.

Use $a=1.005$, $R=2.04$, $\theta=2.14$, $L=R\theta/(1-.0002)$ and the same $\beta,f,b,d$ and explicit $E(t)$ as in [the previous whole-sphere proof and its endpoint obstruction](R938-a-compact-initial-elbow-sphere-with-time-varying-radius-and-arclength-keeps-its-entire-two-sided-tube-and-both-end-displacements.md). Write $k=\partial_s\beta$, $s=Lx$. Radius is $r=a-Df$. Choose the new physical centerline velocity $\lambda(\sin\beta,\cos\beta)$ in its bend plane, with
$$
\delta(D)=\frac{D(R-2a+D)}{R(a-D)},\qquad
E'=E-\delta R\theta,\qquad
\lambda=1+E'b/L+\delta Rk .
$$
The total additional centerline length per arm is precisely $E$, since $\int k\,ds=\theta$ and $\int b\,dx=1$. The initial straight segment, terminal tangent, both rigid caps and the material circular radius profile join to second order because $k,b$ and their first derivatives vanish at the axial endpoints. The azimuthal sweep of the two arms is unchanged.

## The actual joint radius and centerline

Let $D$ solve the original total-area equation using this $\lambda$ inside $h=\lambda-rk\cos v$. The choice is legitimate for every $E\in[0,.482]$. On $D\in[0,.185]$ with $E'\ge0$ the speed obeys $\lambda\ge1$ and $h\ge m=1-a/R>.50735$. The upper bound $-5.20108$ for the partial derivative of excess at fixed $\lambda$ in the preceding proof still holds. Varying $\lambda$ at fixed $E$ adds at most $2aR\theta\delta'(D)<2.59$ in absolute value: the two nonnegative integrals against $k/\theta$ and $b/L$ each average the same function $r h/\sqrt{h^2+D^2 f_s^2}\in[0,a]$. Here $\delta'=[a(R-2a)+2aD-D^2]/[R(a-D)^2]<.294$. The normalized area excess therefore decreases strictly.

Write $F=\int f\,ds$, $J=\int f_s^2\,ds$ as in the linked proof. At $D=0$ the excess is $2aE$. On the edge $D=.185$, if reached first, the old upper bound $2aE-.185(2F+d)+.185^2aJ/m<-.02476$ applies, using nonnegativity of the entire axial addition. If the edge $E'=0$ is reached first at $D>0$, divide the analogous upper bound by $D$ and substitute $E=\delta R\theta$. It is at most
$$
2a\theta(R-2a+D)/(a-D)-(2F+d)+DaJ/m<0.
$$
Thus there is one root in the domain, including $E=D=0$. Smooth implicit dependence gives a full time family. At the compact endpoint $E=.48129$, $E'>0$ at $D=.14$ and the lower bound $2aE-.14(2F+d+2E)>.06186$ still holds because the nonnegative arclength addition has total $E$. The actual root lies in $(.14,.185)$.

## Transfer of the complete signed tube

Use the previous directed enclosures at parameters $(E',D)$, which lie in their full certified boxes. In a single bend the accumulated extra centerline displacement relative to those parameters is $\delta R(1-\cos\beta,\sin\beta)$. The vertical displacement is nonnegative, including on the descending side. The minimum curvature radius has increased, both end cones retain the required vertical clearance, and the whole spine still has reach at least $R_*=2.01$ by the same normal-section separation argument.

At every point where $r_s\ne0$, one has $k=1/R$, $k_s=0$. Write $h_0=1+E'b/L-rk\cos v$, and $h=h_0+\delta$. Let $Q,M,K_\theta$ be the meridian, mixed and circular entries of the shape tensor in the orthonormal basis of the linked proof. There
$$
 Q(h)=\frac{r_s(\lambda_s-2r_sk\cos v)-h^2 k\cos v-h r_{ss}}{(h^2+r_s^2)^{3/2}},
\quad M(h)=\frac{r_s k\sin v}{h^2+r_s^2},\quad
 K_\theta(h)=\frac{h}{r\sqrt{h^2+r_s^2}} .
$$
The derivative $\lambda_s$ agrees with its old value. Put $j=[(h_0^2+r_s^2)/(h^2+r_s^2)]^{3/2}$. Then $M(h)=j^{2/3}M(h_0)$ and
$$
 |Q(h)-jQ(h_0)|\le(1-j)\frac{2}{3\sqrt{h_0^2+r_s^2}}
 \left(k+\frac{|r_{ss}|}{h+h_0}\right)<.75(1-j)
$$
for $\delta>0$, by the mean-value inequality for $z^{3/2}$. Use $|r_s|<.090$, $|r_{ss}|<.072$, $r\ge.82$, $h_0>.50735$, $|M(h_0)|<.18$. Concavity gives $j^{2/3}-j\le(1-j)/3$. The first absolute row sum stays below the old $1.258941$ since the other term is bounded by $.75+.18/3$. The increase of the circular entry is at most $\delta r_s^2/(r h_0^3)<.002$, and the mixed entry decreases in magnitude. Where $r_s$ vanishes throughout a constant-radius part, $r_{ss}=0$, $M=0$, $K_\theta=1/r$ and $|Q|=k|\cos v|/h$ decreases with the added speed. The endpoint formulas follow by continuity. Thus both principal curvatures have magnitude below $1.260941$ throughout, including the original caps.

For negative offsets $u\in[-.72,0]$, increasing $h$ decreases $|e|=|r_s/h|$, $Z=\sqrt{1+e^2}$ and $|q|=|e/Z|$. The square $d_0^2=r^2+2ru/Z+u^2$ decreases. Therefore $\ell=|uq|/(1-d_0/R_*)$ and both loss terms in the earlier support bound decrease; $r/Z+u$ increases. The same old lower support $>.09999999$ holds. For $0\le u\le .72$ one has $|q|<.178$, $d_0\le1.725$, $\ell<.91$, and directly $r/Z+u-|q|\ell-\ell^2/(2R_*)>.42$. Consequently the complete transverse nearest-spine-ray bound holds with the same margin on $[-.72,.72]$. The earlier Lipschitz extension by $.0115$ to each side still works, since $d_0\le1.725$ throughout the entire interval. The caps keep their original signed endpoint support. The radial projection and one-sheeted covering argument now give $\operatorname{reach}\ge .7315$ on this new whole family. No previous normal box has to be rerun.

## Diameter, both endpoint motions and the former curvature witness

Compare the compact pose at $E=.48129$ with the previous compact pose at the same $E$. The difference in their two area roots is less than $.03349$, using the old enclosure $(.17339,.17349)$. The new centerline displacement relative to that old pose is
$$
 \delta R\big((1-\cos\beta,\sin\beta)-\theta V(x)\big),\qquad
 V(x)=\int_0^x b(y)(\sin\beta(y),\cos\beta(y))\,dy .
$$
Here $\delta R<.04851$. Before the support of $b$, the vector norm in parentheses is less than $1.1$. On and after that support, its horizontal component has absolute value at most $1.57$. Indeed $\beta\ge\pi/2-\theta(.41)/(2(1-.0002))>1.13$ there, $1-\cos\beta\in(.57,1.54)$ and $0\le\theta V_x\le2.14$. The cumulative vertical component $V_z$ is nonnegative, reaches its maximum at the middle of the support, and is zero after it. On its first half $|\cos\beta|<.43$ and the mass is one half; hence $0\le\theta V_z<.47$. The vertical difference has absolute value at most one. The displacement norm is therefore $<.04851\sqrt{1.57^2+1}<.0904$. The same translation holds on the terminal straight segment and the attached cap. Taking the two initial diameter endpoints gives $D_0<7.052653+2(.0904+.03349)<7.302$. In the initial pose the upper tip gains height $\delta R\sin\theta$, the lower its opposite; its polar chord is below $2.950651+2(.04851)<3.048$. In the expanded pose $E=D=0$ and the old polar chord exceeds $8.974$. The half-difference of marked pole lengths gives $\delta_{\rm mat}>2.96$. The half-difference of unmarked diameters gives $\delta_E>(8.974-7.302)/2=.836$ strictly at the same endpoint.

Finally, on the previous inner-curvature rectangle $.0002<x<.08$, the physical bend radius is $R(1+\delta)=r_c+a(R-a)/r_c$ with $r_c=a-D$. Consequently its most negative Gaussian curvature is now precisely $-1/[a(R-a)]$. The earlier obstruction using $K<-.983$ on the compact $.09$ disk no longer applies. Control of one distinguished curvature disk does not imply equality of the complete metrics. The area, normal fiber and amplitude proofs above apply to $B=0$, namely the original middle length $d$. A further fitted family with changed middle height needs its own spatial bounds.
