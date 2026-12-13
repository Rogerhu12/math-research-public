# R3491. Limits of normal corrections and a convex whole-time test

Use $X=W_4$ of R3398, $g=g_B$, $g_i=X_i^*e$, $\lambda=10^{-9}$, $E_i=(g_i-g)/\lambda$, $K_i=2\,{\rm II}_i$, $L_i(U)=2\,{\rm sym}(dX_i^TdU)$. Measure tensors in $g$ unless stated. Prices are in ppb. In a common orthonormal frame write a form as $(z,x,y)$ with diagonal $z\pm x$ and off-diagonal $y$. Its norm is $|z|+\sqrt{x^2+y^2}$, dual $\max(|z|,\sqrt{x^2+y^2})$ under dot product. 

## Pointwise pressure

For displacements $\lambda b_i n_i$ along the unit normals, differentiation of $n_i\cdot dX_i=0$ gives linear error $E_i+aK_0-b_iK_i$, with one shared $a=b_0$. For fixed $a$, write $E_i+aK_0=(u,\xi), K_i=(v,\eta), d=|\eta|$. If $|v|\ge d$ take $b_i=u/v$ by the triangle inequality (zero for $K_i=0$). Otherwise resolve $\xi$ along and across $\eta$ as $x,y$, put $\alpha=v/d,r=u-\alpha x$ and take $b_i=(x-s)/d$ where
$$
 s=-{\rm sgn}(r\alpha)\min(|r/\alpha|,|\alpha y|/\sqrt{1-\alpha^2})
$$
(zero for $\alpha=0$). This minimizes $|r+\alpha s|+\sqrt{s^2+y^2}$ by the one-sided derivatives. Clip to any box. The minimum is convex in $a$ by projection. Thus on a compact common box feasibility is equivalent to pairwise feasibility by intersection of closed intervals.

Orient $w=[K_i,K_j]$, their cross product normalized in dual norm, so $w\cdot(E_i-E_j)>0$. Then $w\cdot(E_i-E_j)/m$ bounds the linear price below. Use $j=0,m=1$ for a normal initial correction, or $m=2$ for two positive times even with an arbitrary shared initial tensor, by subtraction. These R3294 shoulder witnesses use binary64 coordinates followed by $+2^{-40}$ on the radius.

$i,j$ | radius | angle | strict lower bound
---|---:|---:|---:
$.972,0$ | 1.515393694579939 | .11898989952763245 | .01412
$.972,.916$ | .8230910968424409 | 1.1918694137207269 | .01097
$1,.972$ | .2554611439480696 | 1.3548150907741394 | .01048

Use 640-bit balls and include the actual 54-pair updates. Differentiate the local Fourier expansions at the center (radial coefficients 1 and 2 divided by $h,h^2/2$, $h=2^{-32}$). Gram-Schmidt the initial tangent and transform both forms. Increase the squared Euclidean part inside the dual root by $10^{-80}$ for safety.

For general corrections $\lambda U_i$ put $P_i=L_i(U_i)+b_iK_i$. If the target $.01$ holds on the new reference $H$ and both $\|dU\|\le D\le2100$, then $\|H\|<1.00001$ from $H\preceq g_i'/(1-10^{-11})$ and old price below one. For row one take $H=g'_0$. Each quadratic error $\lambda dU^TdU$ lies between zero and $\lambda D^2g$, so their difference costs only $\lambda D^2$. Thus for tabulated $q$,
$$
 \|P_i-P_j\|+\lambda D^2>m(q-.0100001).
$$
At $D=301$ this forces differences above $.00402,.00184,.00086$. Pure normals have $P=0$. Rows one and three have $w_z>.99999$ and $w_z^2-w_x^2-w_y^2>.02348,.01919$ respectively. Thus $w$ is positive on positive forms. Row three alone forces $D_{.972}>984$ for exact normal graphs with **no** size bound at 1, since only the subtracted quadratic at $.972$ can reduce the pressure. Use $.01048482$ in that row and bound $H$ via $.972$.

At the first point the two asymptotic directions of $.972$ have old prices above $.01251698,.01413191$. Test the triples $(1,(-vx\pm y e,-vy\mp x e)/h)$ for $K_i=(v,x,y)$, $h=x^2+y^2$, $e=\sqrt{h-v^2}$. Every differentiable normal graph increases these squared speeds weakly, so even an arbitrary reference within $.00413$ ppb of $g$ fails $.01$ by $(.01413191-.00413)/(1+.00413\lambda)$. Thus R3430's six-step range requires more than a pure normal correction at this time.

## Sufficient whole-time test

Fix $U_0$ with $\|L_0(U_0)\|<.0034$, $\|\nabla_g L_0(U_0)\|<24000$. At each time separately seek spatial $C^2$ fields $U,V$ (ambient and material), using $U_0,0$ at zero. Set $S=\mathcal L_Vg$. Require
$$
 |V|\le1,\quad\|\nabla V\|\le100,\quad\|\nabla S\|_\infty\le10^5,\quad
 |U|<500,\quad\|dU\|<301,\quad
 \|E_t+L_t(U)-L_0(U_0)-S\|<.009611 .\tag{1}
$$
Require Lipschitz $S$ with weak derivative and the curvature test below.

Freeze each choice near its time by strictness and spatial $C^2$ continuity. The constraints on $V$ use only fixed $g$. Apply a finite time partition of unity with only the designated choice near each prescribed time (including zero), possible for any finite list. Convexity gives continuity into spatial $C^2$. At each time let $\Psi$ be the time-one flow of $\lambda V$. Use $(X_t+\lambda U)\circ\Psi^{-1}$ and compare before relabelling against $\Psi^*g'_0$.

Each partial pullback distorts quadratic forms by at most $c=\exp(200\lambda)$ from the flow equation. Since $\|S\|\le200$, Lie derivatives along $V$ of $S,L_0(U_0)$ cost at most $140000,24001$. Integrate the pullback of $g$ twice (second derivative weight $1-s$), that of $L_0$ once. For Lipschitz data use change of variables along flows to integrate almost everywhere, then continuity. Including the single positive quadratic allowance and new denominator gives price
$$
 \le c\big(.009611+c\lambda(70000+24001+301^2)\big)/(1-.0034\lambda)<.009796.
$$
For $U_0=0$ scaling both fields by $s\in[0,1]$ gives price $\le(1-s)M(X)+s(.009796)$ on fixed $g$ by linearity, quadratic scaling of both remainder allowances, $M(X)<.546$ and $c^s\le1+2.1\cdot10^{-7}s$.

Since $\|dn_t\|<3.1$, one may instead take $U=b\nu_t$, $|b|<.25,\|db\|<300$, with spatial $C^2$ approximants to $n_t$ accurate to $10^{-7},10^{-4}$ in value and derivative. Then $\|dU\|<301$ and replacing $L_t(U)$ by $-bK_t$ costs below $2.00001(300\cdot10^{-7}+.25\cdot10^{-4})<.000111$. Thus budget $.0095$ suffices. With fixed $b,V$ this scalar test varies by at most $\|\Delta E\|+.25\|\Delta K\|$.

## Geometry

Use $R=.3307,r=.330694,\epsilon=3.02\cdot10^{-7}$. On old $g_t$-unit vectors $v$ put $B=\nabla^2_{g_t}U(v,v)$ and require
$$
 |{\rm II}_t(v,v)+\lambda n\cdot B|+\lambda\epsilon|\Pi_T B|
 <(1+\lambda L_t(U)(v,v))/r .
$$
Here $n,T$ are the old normal and tangent plane. $\|B\|<11000$ suffices. The new normal projects onto $T$ with length at most $\epsilon$ by orthogonality, giving absolute curvature below $1/r$. For old chords of length $d\ge.28$, twice the new absolute normal projection divided by new squared length is at most
$$
 (1/R+2\epsilon/.28+2\cdot10^{-6}/.28^2)/(1-10^{-6}/.28)^2<1/r.
$$
Project shorter chords onto the old image. Tangent balls give Lipschitz constant $(1-d/(2R))^{-1}<1.74$. Thus the new chord length is at least $(1-1.74\epsilon)d$, giving embedding. A shortest new unit-speed geodesic between its ends has length $\ell<.49<\pi r/2$. Tangents at $s,t$ make angle at most $|s-t|/r$. Integration against the initial normal bounds normal displacement by $r(1-\cos(\ell/r))$ and double integration gives squared displacement at least $2r^2(1-\cos(\ell/r))$. Hence reach is at least $r$. Flow preserves images and costs at most $1.001\lambda$ extra in material displacement. Thus $D'_0<3.306939$ and $\delta_{\rm mat}>.662888$, $\delta_{\rm E}>.064588$ by R3294. Full-time feasibility remains open.

Even just at $0,.972,1$ insert paths using $sU,sV$, $0\le s\le1$, as in R3430 retaining the seven old ranges. Geometry holds by convexity. On the final metric the initial connection costs below $.0035$ by positivity. At the late times the linear cost is bounded by $\max(1/66+.0034,.009611)$ by R3294 and convexity. Including both remainders gives below $.019$. Thus R3430 transfers all six strict drops with reach at least $r$.

[Search](https://github.com/Rogerhu12/math-research-public/actions/runs/49136080208) only proposed points. [Directed check](https://github.com/Rogerhu12/math-research-public/actions/runs/49137505846) used the R3294 $.916$ array. [Signs](https://github.com/Rogerhu12/math-research-public/actions/runs/49139315204) and search had a different $.916$ digest. Use signs only on rows one and three. SHA-256 in order of the prescribed $.916$ array and the two reports

    84cdb20703e0ed4a081a2904a1cbe4d18997e7d7e5318df4db2e2259a3a38781
    c9df9fe619cb4b9a52af5fac8a6d6b807c194a1c7ce78cbf4ec48f4ce4836e07
    f4656a672fe3686726f773dc2fd75d49f291653914817dddf209a71a8ba0cbb0
