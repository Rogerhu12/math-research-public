# Balanced signed mean curvature on an actually bent two-annulus disk

Status: proved. This result gives two complete isometric endpoints with the same total oriented mean curvature, compatible definite signs, positive labelled displacement and different enclosed volumes. It also gives a test for a time-regular isometric path. The physical stroke is small and a path between the endpoints is open.

## Closed mean curvature at limited time regularity

Use a fixed continuous orientation, $L_{ij}=F_{ij}\cdot N$, $H=\tfrac12\operatorname{tr}_gL$, and $I(F)=\int H\,dA_g$. The outward normal is used on a closed embedded sphere. Almgren and Rivin proved invariance for smooth closed isometric bendings. The following direct estimate specifies the time regularity needed here. On a fixed compact closed surface, keep the maps in a sufficiently small strong spatial $C^2$ neighborhood of a given immersion. For two embeddings $F_\pm$ in that neighborhood with the same induced metric,
$$
 |I(F_+)-I(F_-)|\le C\|F_+-F_-\|_{C^1}^2\|F_+-F_-\|_{C^2}.
 \tag{1}
$$
Take $X=(F_++F_-)/2$, $Y=(F_+-F_-)/2$, $F_t=X+tY$, and $b=dY\cdot dY$. For $-1\le t\le1$ these are immersions in the chosen neighborhood, with $g_t=g_+-(1-t^2)b$ and $\partial_tg_t=2tb$. For the sign convention above the closed first variation is
$$
 \partial_t I(F_t)=\frac14\int\langle2H_tg_t-L_t,\partial_tg_t\rangle_{g_t}\,dA_{g_t}.
 \tag{2}
$$
Indeed for a normal speed $vN$ the area derivative is $-2vH\,dA$, the mean curvature derivative is $(\Delta v+v|L|^2)/2$, and both sides after integration are $-\int vK\,dA$. For tangential speed the left side vanishes by reparametrization, and the right side vanishes by the contracted Codazzi identity and integration by parts. This derivation first works for smooth surfaces. Approximate the two coefficient maps $X,Y$ in spatial $C^2$ by smooth maps on the compact material domain to pass the integrated identity between any two times to $C^2$. The approximants need not be isometric because (2) holds for every smooth variation. Uniform ellipticity along the straight segment gives convergence on both sides. Subtract the integrands at $t$ and $-t$ in (2). The metric, its area and its inverse coincide. The remaining stress difference is bounded by $C|t|\|Y\|_{C^2}$ since $L$ is a smooth function of the first jet and a linear function of the second. This proves (1). A finite cover of a compact path gives uniform constants for all sufficiently small increments. Summing over partitions shows $I$ constant whenever the sum of the cubes of the spatial $C^2$ increments tends to zero along a sequence of partitions of vanishing mesh, on every subinterval. This includes piecewise $C^1$ and $C_t^\alpha(C_x^2)$ with $\alpha>1/3$. Strong spatial $C^2$ continuity alone does not supply that estimate.

Reference: F. J. Almgren Jr and I. Rivin, *The mean curvature integral is invariant under bending*, Geometry & Topology Monographs 1 (1998), 1–21. https://arxiv.org/abs/math/9810183

## The physical disk and an exact scalar integral

Use the graph $X=(r e_r,f)$, $f=\sigma P(r)\cos(mq)$, and a radial infinitesimal height $a$, $y=a'$. Write $M=m^2$, $J=P'-MP/r$ and $D=P'-P/r$. Its equation and rotation field in the orthonormal polar frame of the plane are
$$
 Jy'+P''y=0,\qquad W=(0,-y,\omega),\qquad \omega=y\sigma P'\sin(mq)/m .
$$
The vector-valued differential $dY=W\times dX$ is closed by that scalar equation. In fact $dW\times dX$ vanishes after differentiating the polar frame, with the horizontal radial equation precisely $Jy'+P''y=0$ and $\partial_q\omega=y\sigma P'\cos(mq)$. The full disk is simply connected. Fix its vertical additive constant at the inner pole when computing displacement. For $m=2$, the rotation by $\pi$ fixes both $X$ and its vector field equivariantly, so the horizontal constant can be chosen to vanish throughout every connected region where $y=0$. More precisely, any horizontal constant on an invariant connected such region equals its rotation by $\pi$. The surfaces $T_\pm=X\pm Y$ have exactly the same full metric since $dY$ is a skew rotation of $dX$ at each point. Where $y=0$ they differ only by vertical translations.

Set $u=f_r$, $v=f_q/r$, $W^2=y^2+\omega^2$. On one annulus whose ends have $y=0$ the exact difference of its upward half-trace integrals is
$$
 \mathcal I_\sigma(y)=-\int\int r\,
 \frac{y'(-y+\omega v)^2+(y/r)(\omega u)^2}{1+W^2}\,dr\,dq .
 \tag{3}
$$
Here and below the angular integral is over a full period. To verify (3), let $G=1+u^2+v^2$, $w_n=(\omega+yv)/\sqrt G$ and $c^2=(1+W^2)/(G(1+w_n^2))$. In the material orthonormal plane frame $g=(1+W^2)g_X-(W\cdot dX)^2$, and $L_\pm=c\,\mathrm{Hess}\,f\pm c^{-1}\mathrm{Hess}\,a$. These are the cofactor-normal formulas of [R1558](R1558-two-thick-isometric-spheres-in-different-components.md). Thus $c\sqrt{\det g}=1+W^2$. The difference of the mean-curvature densities, divided by $r$, is $(y'g_{qq}+yg_{rr}/r)/(1+W^2)$. Expanding leaves (3) and an integral of $r y'(1+v^2)+y(1+u^2)$. Its angle-independent part is a multiple of $(ry)'$. The angular quadratic part after integration is $\pi\sigma^2[P(yP')'+y(P')^2]$ because of the scalar equation. This is $\pi\sigma^2(yPP')'$ and contributes zero. In particular $\mathcal I_0(y)=2\pi\int(y-\arctan y)\,dr$ by integration by parts. For a fixed real smooth shape $y=A\psi$, (3) divided by $A^3$ is smooth jointly through $(\sigma,A)=(0,0)$, with value $(2\pi/3)\int\psi^3dr$ there. This holds without subtracting two nearly equal total curvatures.

Consequently the single-rise, clamped, sign-compatible R1558 and R1560 examples with positive $a'$ have unequal $I$ at all sufficiently small positive amplitudes and graph scales. A time-regular path covered by (1) cannot connect them even where their two definite signs agree. If an intermediate separating cuff in a proposed movie keeps its position and first two spatial jets fixed up to a single Euclidean motion, each capped component can be closed separately by its original exterior. One then has a separate invariant there. This is a restriction on the movie's cuff motion, not just on its endpoint data.

## A smooth signed two-lobe input on one disk

Fix $0<c<1$, $\gamma>0$, $m=2$, $M=4$. On $c<r<1$ put
$$
 b(r)=\exp\{-\gamma/[(r-c)(1-r)]\},\qquad
 S(r)=\frac{\int_c^r b(s)\,ds}{\int_c^1 b(s)\,ds},\qquad
 h=2S-1,\quad P=r^M h .
$$
Then $J=r^M h'>0$. At the two boundaries $P$ has the complete jets of $-r^M,+r^M$, respectively. Fix an interior value for $\psi>0$ and integrate $\psi'/\psi=-P''/J$. At the left end $P''$ tends to a negative number, and at the right to a positive number. The positive solution tends to zero faster than every power at both ends, together with all its derivatives. For detail, in distance $d$ to either end, $b=\exp[-\gamma/((1-c)d)+O(1)]$, hence $|P''/J|$ is between positive constant multiples of $\exp[\gamma/((1-c)d)]$ there. Its derivatives of order $k$ are bounded by a constant times that same exponential and a power of $d^{-1}$. Integrating over the interval of length $d^2$ just inside the current point gives $-\log\psi\ge C d^2\exp[\gamma/((1-c)d)]-C'$. Every derivative of $\psi$ is $\psi$ times a polynomial in those log derivatives. This proves flatness and smooth zero extension.

The roots of $D$ cause no missing angle at a rising point. $D$ has the sign of $(M-1)h+rh'$. This expression is strictly increasing up to the midpoint because its derivative is $Mh'+rh''>0$ there. At the midpoint it is positive, and afterwards $h\ge0$ and $h'>0$. Thus there is exactly one root, and at it $P''=D'+D/r>0$. In particular on $\psi\psi'>0$, where $P''<0$, $D$ is nonzero.

Use that outer cell on $[c,1]$. On the adjoining inner cell $[c^2,c]$ put
$$
 P_i(r)=-c^M P(r/c),\qquad y_i(r)=-B\psi(r/c);
 \qquad y_o(r)=A\psi(r).
$$
On $[0,c^2]$ extend by $P=r^M$, $y=0$. At $r=c$ the two graph functions have the same jets as $-r^M$, while both $y$ are infinitely flat. There is no rigid open collar between the two active cells. The exact scalar equation is preserved by these changes of scale and sign. At the center $r^4\cos(2q)$ is an ordinary smooth Cartesian polynomial. Extend $P$ outside $r=1$ by the same $r^M$ germ and a compact cutoff on the fixed upper lip, exactly as for R1558, while $y=0$ throughout the backing. This gives a smooth active disk on a closed spatial $C^2$ sphere. For all small $(\sigma,A,B)$ the complete endpoints are close in $C^2$ to the original flat-disk closure, so its strict diameter and compact normal-tube margins give $D_0<2.65$ and both reaches greater than $.27$. The starting flat-disk closure has the R1558 lip with $\rho=.28$; its separated bottom and top flat disks make the same normal-map proof apply at zero stroke.

At $\sigma=0$ write $G(s)=\int_c^1(s\psi-\arctan(s\psi))\,dr$. It is positive, strictly increasing, strictly convex on $s>0$ and unbounded. Agreement of the complete oriented mean curvatures is exactly $G(A)=cG(B)$. There is a unique solution with $A<B<A/c$ by strict convexity and $G(0)=0$. The pole separation changes by twice the nonzero translation $(A-cB)\int_c^1\psi$. At small nonzero $\sigma$ and $A$ this agreement remains exact. Indeed write $B=A s$ and use (3) separately on the two cells. After division by $A^3$ the scalar equation is smooth, and at $(\sigma,A)=(0,0)$ it is
$$
 \tfrac{2\pi}{3}\left(\int_c^1\psi^3dr\right)(1-cs^3)=0 .
$$
The positive root $s=c^{-1/3}$ has nonzero derivative in this equation. The implicit function theorem gives one nearby smooth choice $s(\sigma,A)$. Since $1-c^{2/3}>0$, its true labelled pole-pair material lower bound is $(A-cB)\int\psi>0$ on a whole punctured parameter range.

The unmarked images also differ. With the rigid backing aligned at $\sigma=0$, subtract the common rim translation from each graph to obtain heights $\pm(a(r)-a(1))$. Consequently
$
 V(T_-)-V(T_+)=2\pi\int_0^1 r^2 y(r)\,dr
 =2\pi(A-c^3B)\int_c^1 r^2\psi(r)\,dr .
$
After division by $A$ this has strictly positive limit at the origin because $1-c^{8/3}>0$. The enclosed oriented volume of the smooth parameter family is smooth in $(\sigma,A)$, by the surface integral for signed volume, and the difference vanishes at $A=0$ for each $\sigma$. Dividing by $A$ therefore gives a joint continuous extension, so the volume difference persists for small nonzero graph scale and small positive $A$. The absolute enclosed volume is invariant under the entire Euclidean group.

For small fixed $\sigma\ne0$ then sufficiently small $A>0$, the two signed definite second forms agree in sign at every positive-curvature point of the same body. On each open cell, the R1558 pointwise formula reduces to bounding the positive part of $y'y/r$ against the nonpositive determinant of the original graph at every angle. On $\psi\psi'>0$ its cosine-squared term has coefficient $-P''J/r=J^2\psi'/(r\psi)>0$ in the negative determinant, and its sine-squared term has coefficient $m^2D^2/r^2>0$. Relative to $\psi\psi'/r$ the two ratios are $J^2/\psi^2$ and $m^2D^2/(r\psi\psi')$. The first tends to infinity at both ends by the super-exponential decay of $\psi$. The second tends to infinity at the left end and wherever $\psi'=0$ within the rising set closure; the only zero of $D$ lies strictly outside that closure. Both ratios therefore have positive lower bounds. Scaling the inner cell only changes those constants. On the rest of the disk $\det\mathrm{Hess}\,a\le0$ or $dY=0$. The bounded, uniformly nonvanishing metric factors in the exact cofactor formula preserve these inequalities when the actual two coefficients $A,B$ are sufficiently small relative to the fixed graph scale. Hence positive intrinsic curvature only occurs with definite signs agreeing between the two endpoints.

The intermediate material circle $r=c$ is generally nonplanar: its height is $-\sigma c^M\cos(2q)$ for the base graph. A prospective smooth movie with a rigid separating circle and enough jets to cap both sides would still fail the individual-cell mean-curvature tests. The complete equality proved here permits exchange across that circle. A genuine kernel of the linearized strain at the already displaced $T_+$, an actual isometric continuation of its fixed metric, and the macroscopic material target remain open.
