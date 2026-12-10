# R1645. A true isometric saddle collar across a moving curvature zero of the bent plate

**Proved.** One can attach the following single full metric on a positive-width open portion of the moving side of the [R1638 plate](R1638-a-thick-bent-plate-with-two-developable-faces-and-six-material-marks.md), including an actual change of sign of the longitudinal normal curvature on its boundary:
$$
 I=dv^2+r(v)^2du^2,\qquad r''=v^2 r,\qquad r(0)=1,\quad r'(0)=0 .
 \tag{1}
$$
The side is $v>0$, with $K=-v^2$. The adjoining flat-metric plate is $v\le0$, with $r=1$. The motion on this strip is genuinely isometric, including both spatial jets on the moving attachment. The same connected closed movie keeps the two hard faces, both end caps and this new collar isometric, with initial $D_0<9.96$, reach $>.998$ throughout, six-mark displacement $>2$ and genuine image discrepancy $>.41$. The rest of the two side strips does not yet have a common metric. A width uniform in time is proved here by existence, without an efficient numerical lower bound.

The local statement used in that application allows an arbitrary fixed $c>0$. In the orthonormal frame $E=X_v,T=X_u/r$ with normal $N$, write $(l,m,n)$ for the entries of the second form in this order. There is a real $C^2$ isometric immersion for (1) with boundary data
$$
 l=m=0,\qquad n=c u.
 \tag{2}
$$
Its width can be chosen positive on any compact $u$ interval. Translating $u$ gives all $n=c(u-u_*)$ on the very same metric. Thus the zero can move through a whole compact interval in a strong spatial-$C^2$ family. The normal sign can be chosen to give the desired frame at one point. The proof uses both branches of an inverse characteristic coordinate, including the singular curve from the glancing point.

## A characteristic system

Put $p=r'$, $k=v$ and $\tau=v^2/2$. On $v>0$ set
$$
 d=1/4,\qquad D(\tau)=d/\tau+p/(rk),\qquad j(\tau)=prk.
$$
Near zero $D-d/\tau=O(\tau)$ and $j=O(\tau^2)$, with first derivatives of the respective remainders $O(1)$ and $O(\tau)$. This follows by integrating (1), or by its series in powers of $v^4$.

Use $a<b$, $t=(b-a)/2$, $x=(a+b)/2$, initially on $0<t\le T_0$ for a small constant $T_0$. This $t$ is an auxiliary coordinate and is independent of the movie time. We construct $u(a,b),\tau(a,b)$ satisfying
$$
 \begin{split}
 A=u_a,\quad B=u_b,\quad P=-\tau_a,\quad Q=\tau_b,\\
 A_b=B_a=D(\tau)(PB-QA),\qquad Q_a=-P_b=j(\tau)AB .
 \end{split}\tag{3}
$$
At $t=0$ prescribe $u=f(x)=\sqrt{2x_+/c}$, $u_t=0$, $\tau=0$, $\tau_t=1$ away from the initial origin. We use $u=0,\tau=t$ for $b\le0$. In $b>0$ the crucial Jacobian is $J=AQ+BP$. In the solution, $J>0$ off $a=0$ there, even though $P$ need not be positive.

To see the connection with the geometry, invert $(a,b)\mapsto(u,\tau)$ on a regular patch. The following formulas will extend across its singular lines:
$$
 n=\frac{2PQ}{rJ},\qquad m=\frac{k(AQ-BP)}{J},\qquad
 l=-\frac{2r k^2AB}{J} .\tag{4}
$$
They give $ln-m^2=-k^2$. Direct substitution gives
$$
 rn\,du+m\,dv=P\,da+Q\,db,\qquad
 m\,du+(l/r)\,dv=kA\,da-kB\,db .
$$
Using (3) and $du\wedge dv=(J/k)\,da\wedge db$, the exterior derivatives have coefficients $-pl,2pm/r$ in $du\wedge dv$. Indeed the second coefficient before division by $J/k$ is $(2kD-1/k)(AQ-BP)$. Thus the exact two Codazzi equations are
$$
 (rn)_v=m_u+pl,\qquad m_v=l_u/r-2pm/r .
 \tag{5}
$$
Only mixed derivatives of the unknowns in (3) occur.

## The reference solution and its weights

Write $d\mu(z)=C_d[z(1-z)]^{d-1}\,dz$ on $(0,1)$ with mass one. The reference is
$$
 u^0=\int f((1-z)a+zb)\,d\mu(z),\qquad \tau^0=t .
$$
It satisfies (3) with $D=d/t$, $j=0$. For smooth data this follows by integrating the derivative of $z(1-z)[z(1-z)]^{d-1}f'((1-z)a+zb)$, and approximation proves the identity in distributions here. Denote $A_0=u^0_a,B_0=u^0_b$. They are the integrals of $f'$ times $1-z,z$ respectively. They are positive continuous when $b>0$, $a\ne0$. On this set
$$
 A_0=I_a B_0,\qquad B_0=I_b A_0 ,
 \tag{6}
$$
where
$$
 I_a F=\frac{d}{2t^d}\int_a^b t'^{\,d-1} F(a,y)\,dy,\quad
 I_b F=\frac{d}{2t^d}\int_a^b t'^{\,d-1} F(y,b)\,dy
$$
with $t'$ always half the gap of the integration arguments. Here and below take the fields zero when $b\le0$ except for $\tau=t$, $P=Q=1/2$. Equation (6) follows by integrating the reference equations with factor $t^d$. At $a<0,b=0$ the field $A_0$ tends to zero. At $a=0,b>0$ the field $B_0$ is continuous and $A_0$ is locally integrable, as the following bounds show. Hence there are no extra line terms.

Write $\asymp$ for bounds above and below by fixed positive multiples depending only on $c$. With $H=(1+t/|a|)^{1/4}$ one has
$$
 \begin{array}{c|cc}
  & A_0 & B_0\\ \hline
 a>0 & (a+t)^{-1/2} H & (a+t)^{-1/2}\\
 a<0,\ b>0,\ z_0=b/(2t) & t^{-1/2} z_0^{3/4} H &
 t^{-1/2} z_0^{-1/4}
 \end{array}\tag{7}
$$
in this sense. For the positive row, if $a\ge t$ the integrand's argument is comparable to $a$. Otherwise split the first half of the integral at $z=a/(2t)$ and use $f'\propto(a+2tz)^{-1/2}$. The extra $z$ in $B_0$ removes the divergence. For the negative row put $1-z=z_0 y$ on the contributing part. After the displayed powers are removed the integral for $B_0$ is comparable to one by restricting below to $0<y<1/2$ and using the integrable weight $y^{d-1}(1-y)^{-1/2}$ above. For $A_0$ the remaining integral is proportional to
$$
 \int_0^1 y^d(1-y)^{-1/2}(1-z_0y)^{d-1}dy
 \asymp (1-z_0)^{-1/4}.
$$
For $z_0>1/2$ split at $1-y=1-z_0$, and the smaller $z_0$ case is bounded directly.

We record the estimates needed for the integral equations. In the positive domain
$$
 t A_0B_0\le C H,\qquad H B_0\le C(A_0+B_0),\qquad
 \min(A_0,B_0)\le Ct^{-1/2} .
 \tag{8}
$$
Along fixed $a$ the ratio $A_0(a,y)/A_0(a,b)$ is bounded by $C(t/t')^{1/2}$. This follows from (7) and the monotonicity of $H$ and, for $a<0$, $z_0$ in $t$. Along fixed $b$ the same ratio bound holds for $B_0(y,b)/B_0(a,b)$, by the two orders $b^{-1/2}$ at $2t\le b$ and $b^{-1/4}t^{-1/4}$ at $2t>b$. Thus for $q=1,2,3$,
$$
 I_a[(t')^q(A_0+B_0)]\le C t^q A_0,\qquad
 I_b[(t')^q(A_0+B_0)]\le C t^q B_0,\tag{9}
$$
using (6) for the crossed terms. The two crossed terms with $q=1$ have sharper bounds
$$
 I_a[t'B_0]\le t A_0,\qquad I_b[t'A_0]\le \rho\,t B_0,\quad \rho<1 .
 \tag{10}
$$
Indeed the fraction of the mass of $I_b A_0$ from $t'\le t/2$ is $2^{-d} B_0(b-t,b)/B_0(a,b)$ by (6). It has a uniform positive lower bound by the two orders for $B_0$ above.

## A convergent solution at positive width

In this section constants $C$ may increase and are uniform as $T_0$ decreases. Take the closed unit ball of corrections to $(A_0,B_0)$ for the norm
$$
 \max\left(\sup\frac{|\delta A|}{t A_0},\quad
 R\sup\frac{|\delta B|}{t B_0}\right),\qquad 1<R<1/\rho .
$$
Use continuous functions separately on $a<0<b$ and $0<a<b$. Integral traces will supply the required limits at the cuts. For each input solve for $\tau$ by
$$
 \tau=t-\int_a^b\int_x^b j(\tau(x,y))A(x,y)B(x,y)\,dy\,dx .
 \tag{11}
$$
In particular $P=1/2-\int_a^b jAB(a,y)\,dy$, $Q=1/2-\int_a^b jAB(y,b)\,dy$ with the coefficient evaluated at the respective arguments. In (11) the inner integral means the full product at $(x,y)$. The map contracts on $|\tau-t|\le t/2$ in the sup norm with weight $t$. Indeed the integrand is bounded by $Ct'H$ by (8), and the same bound times the weighted distance holds for its difference with fixed $A,B$. Integrating over a triangle of span $2t$ gives $Ct^3$, since the integral of $(1+t/|x|)^{1/4}$ over any interval of length $2t$ is $O(t)$. Thus the Lipschitz constant is $O(T_0^2)$. The solution verifies
$$
 |\tau-t|\le Ct^3,\quad |P-1/2|\le Ct^2 H,\quad |Q-1/2|\le Ct^2 .
 \tag{12}
$$
For two inputs at distance $M$ in the norm above, differences of these three quantities are bounded by $CM$ times $t^4,t^3H,t^3$ respectively. This uses the extra $t'$ of the input differences in (11) and absorption of its own contraction term in the norm with weight $t^4$. Equivalently iterate (11) for both inputs starting from $t$, so that bound is preserved at every iterate with an enlarged common constant.

Now use the same correction in both differentiated equations:
$$
 Z=(D(\tau)P-d/(2t)) B-(D(\tau)Q-d/(2t)) A .
$$
Map $(A,B)$ to
$$
 \left(I_a[B+(2t'/d) Z],\ I_b[A-(2t'/d) Z]\right).
 \tag{13}
$$
Here $t'$ in brackets is the integration point's own time. Equations (8),(12) give $|Z|\le Ct(A_0+B_0)$, and its two-input difference is bounded by $CMt^2(A_0+B_0)$. Thus by (9) the extra terms have norm at most $CT_0$ and Lipschitz constant $CT_0^2$. The crossed linear action on corrections has norm at most $\max(1/R,R\rho)<1$ by (10). Equations (6) and (13) now yield a contraction taking the ball into itself for sufficiently small fixed $T_0>0$. All the integrals are continuous within each open region by (7) and local domination, and the weighted spaces are complete.

At the fixed point (13) differentiates to (3). In particular $A$ tends to zero at $b=0$ for fixed $a<0$, while at $a=0,b>0$, $B,Q$ have a common continuous trace from either side. For the last assertion use their integrals with variable lower limit and the locally integrable $|a|^{-1/4}$ bound at fixed positive $b$. In (3) no line measure occurs in $A_b$ or $B_a$ at either cut. The same equations hold in distributions on $a<b$ by one-dimensional integration and Fubini, with the specified zero extensions at $b\le0$. Hence $A\,da+B\,db$ integrates to $u$, for instance $u=f(a)+\int_a^b B(a,y)\,dy$. This formula has the stated diagonal trace and is continuous also at $a=0$ by the bounds for $B$. To check the $a$ derivative one can first work away from $a=0$, using the diagonal value $A+B=f'$ there. The trace then gives the weak derivative across the cut. On $b>0$ we have
$$
 Q>0,\qquad J=(A_0+B_0)(1/2+O(t))>0
$$
off $a=0$, since the factor $H$ in the error of $P$ multiplies $B$, as in (8).

## Inversion and the two glancing traces

For any sufficiently small fixed positive $\tau$ we solve for $b$ as a function of $a$ using $Q>0$. This works uniformly since $\tau/t=1+O(t^2)$. At $a=-2\tau$ we have $b=0,u=0$. As $a$ increases, $u$ increases strictly with derivative $J/Q$ off the cut, and tends to infinity since the diagonal value $f(a)$ does. This inverts the map continuously on the positive half. On every compact set away from $a=0$ and $b=0$ it is a $C^1$ change of coordinates. At $b\downarrow0$ with $a<0$ fixed, (7) gives $A\to0$, $B\to\infty$ and (11) gives $P,Q\to1/2$. Formula (4) therefore limits to $n=l=0,m=-k$ at $u=0$.

For $a\to0$ with $b>0$ fixed a ratio needs care. Write $R_1=P/A$, $R_2=Q/B$. Then
$$
 n=\frac{2R_1R_2}{r(R_1+R_2)},\qquad
 m=\frac{k(R_2-R_1)}{R_1+R_2},\qquad
 l=-\frac{2r k^2}{R_1+R_2}.
$$
The second ratio has a positive continuous trace comparable to $\sqrt b$. For the first, differentiating (3) gives
$$
 (R_1)_b=-j B+D Q R_1-D B R_1^2 .
$$
On compact positive $b$ intervals these equations and (7),(12) give equicontinuity and boundedness as $a\to0$ on either side. Any subsequential trace satisfies this same equation with the limiting coefficients and is $O(b^{5/2})$ at zero. Indeed $1/A\to0$ while $H/A\le C\sqrt b$ in the limit, by (7). Two such traces have difference solving a linear equation whose coefficient is $d/b+O(b)$ since $\tau=b/2+O(b^3)$, $Q=1/2+O(b^2)$ and $B\asymp b^{-1/2}$. A nonzero solution is of order $b^d$ at zero, so the trace is unique. Also $R_1+R_2>0$ at the cut by shrinking $T_0$ if needed. This proves actual two-sided continuity of (4).

As $\tau\downarrow0$ the traces away from the origin give $n=1/f'(a)=cu$, $m=l=0$ at positive $u$. At the corner, (7),(8),(12) bound $|n|\le C\sqrt{t+|a|}$, $|m|\le Ck$, $|l|\le C k^2/\sqrt t$. These go to zero there. In fact $\tau\asymp t$ and $k^2=2\tau$. The inverse coordinates tend to the corresponding initial points, since integrating the bound on $B$ gives $|u-f(a)|\le C\sqrt t$ and $a\ge-2\tau$. Reflect across $u=0$ with $n,l$ odd and $m$ even. This gives (2) on the entire edge.

## Realization

The exterior derivatives giving (5) are valid weakly on each regular chart by the continuous mixed derivatives in (3). Across $a=0$ its image in $(u,\tau)$ is a $C^1$ arc at every positive time, since $B,Q$ have continuous traces and $Q>0$. The other cut is $u=0$. A continuous form satisfying the weak exterior equation on both sides of such a cut still satisfies it across the cut, by cancellation of the two boundary traces, or by testing with cutoffs in a shrinking strip. The same applies at $v=0$ after continuing to $v<0$ with $r=1$, $l=m=0,n=cu$. Thus the continuous shape satisfies Gauss and both Codazzi equations in the sense needed for an actual spatial immersion.

For detail, the skew frame connection built from (1),(4) is continuous with zero distributional curvature. On compact interior rectangles mollify this connection. Its smooth curvature tends uniformly to zero because the commutator of the original coefficients is continuous and the weak exterior derivative equals its negative. Parallel transport along coordinate segments gives an orthonormal frame. The failure of the second frame equation after satisfying the first is bounded by the side length times the supremum of the smooth curvature, by differentiating the transport equation in the other coordinate. Passing to the uniform limit gives a $C^1$ frame satisfying both equations. The position form $rT\,du+E\,dv$ is closed by those equations and integrates to a $C^2$ immersion. Overlapping rectangles agree after initial frame and position are fixed, giving a single development on any required rectangle. Translation of the material coordinate $u$ in this actual immersion gives the asserted moving-zero family without changing (1).

## Mounting the moving zero on the complete large-amplitude sphere

Use the broad plate and the last, nonstraight clock in R1638. In this paragraph $h$ denotes the half thickness and $s$ the physical longitudinal parameter of that plate. On its upper face the material coordinate is $u=s-h\alpha(s)$ and the actual tangent angle is $\varphi(u)=\alpha(s)$. The longitudinal curvature with respect to the normal $N=(-\sin\alpha,0,\cos\alpha)$ is $\varphi_u=\alpha_s/(1-h\alpha_s)$. At $u_0=3.8$ its initial and terminal signs are strictly opposite by the same linear-portion calculation as in R1638.

For each movie time modify $\varphi$ near $u_0$ as follows. On $|u-u_0|\le\delta$ use exactly
$$
 \varphi(u_0)+\varphi_u(u_0)(u-u_0)+\tfrac c2(u-u_0)^2,\qquad c=.1 .
$$
Blend into the original by a smooth cutoff of $(u-u_0)/\delta$ supported in $(-2,2)$. Extend the change oddly around the longitudinal midpoint. Its uniform $C^1$ size is $O(\delta)$ by Taylor's formula, including the first cutoff derivative. Invert $s=u+h\varphi(u)$ again to obtain the new angle. These maps remain increasing for sufficiently small $\delta$ since initially $ds/du=1/(1-h\alpha_s)$ is bounded below by a positive constant. The angle change is uniformly $C^1$ small and is supported away from the straight ends and centre. The entire broad movie before the saddle perturbation is then uniformly spatially $C^2$ close. Indeed its position differential in the common rounded coordinates is $U(du+\alpha\,dz)+e_y\,dy+N\,dz$ as in R1638. Its first derivatives require only $\alpha,\alpha_s$ and the regular inverse coordinate change. The same saddle perturbation of R1638 can next be made uniformly $C^2$ small by taking its width small after fixing the angle. It does not change either face jet.

At $y=W$ on the upper face put $v=y-W$, where the original rounded section is a graph in this chart near the edge. The modified face for $|u-u_0|\le\delta$ now has exactly $n=c(u-u_*)$ where $u_*=u_0-\varphi_u(u_0)/c$ uses the original derivative. This moving parameter stays in a compact interval, and for sufficiently small $\delta$ it travels across the entire chosen interval. Use (1)–(2) translated by $u_*$ and place each immersion by matching the position and the orthonormal frame at $(u_0,0)$. The whole seam agrees, since both curves have the prescribed curvature and the same constant transverse tangent $e_y$ along them. All second jets agree by (2) and $p(0)=0$. The placements vary continuously, so the entire attached compact collar varies in the spatial $C^2$ topology.

Use this new development exactly on $|u-u_0|\le\delta/2$, $0\le v\le w/2$. Multiply its difference from the current movie by a smooth product cutoff, one on this smaller strip and supported in $|u-u_0|<\delta$, $v<w$ on the side. Keep the faces unchanged. Uniform equality of the two-jets on $v=0$ makes the position difference $o(w^2)$, first derivative difference $o(w)$ and second derivative difference $o(1)$ there on $0\le v\le w$. These estimates follow by integrating from the seam, using uniform continuity over the compact parameters. The resulting change tends to zero in spatial $C^2$ uniformly in time as $w$ decreases at fixed $\delta$. Choose one positive $w$ below the uniform existence width. The same attachment can be made simultaneously on the other side of this upper plate by reflecting in $y=0$. Both exact collars then carry the identical prescribed metric in their respective outward $v$ coordinates. No glancing point or time is deleted from either.

The strict margins claimed above now follow by the compact normal-tube argument in R1638 applied through radius $.9985$, and by uniform closeness of the marked positions, initial diameter and mid-time width. In detail the unperturbed nonstraight clock has reach at least one, $D_0<9.95$, displacement at least $\min(2h,H)>2$ on its six marks and mid-time unlabelled discrepancy $>.424$. After the three small choices in order, all inequalities in the statement hold simultaneously. The original end caps undergo only rigid motions and the two full faces still have the Euclidean metric. This is a closed motion with a common metric on these sets and on both new signed patches. The intervening material returns, including the portions blending the two maps, still require the complete three Gram equations, their all-time tube and eventual fixed-input refinement.
