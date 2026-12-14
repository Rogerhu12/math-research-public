# R4087. A continuous entrance from an independently corrugated initial surface

Suppose the stationary carrier $Y_0$ meets R4043 with stretch above $.219$. Allow both material and normal corrections on the initial surface. To enter a family with a different characteristic phase there is no need to interpolate phases. Instead use a **fixed** initial phase on a short insertion and meet a slow position at the exit. This is conditional on the entrance check below and agreement with the ensuing motion at that slow position.

## The four powers

Use the R3995 proxy with no Cartesian term. At the entrance take $V=V_1+V_2$, $h=h_s+h_1$, where the subscripts on $V$ specify harmonics of a single phase $\theta=n\varphi$ and $h_1$ has harmonic one. At the exit use slow corrections $V_b,h_s+h_b$. For $a$ descending from one to zero put
$$
 h=h_s+(1-a^2)h_b+a h_1,\qquad
 V=(1-a^2)V_b+a V_1+a^2 V_2 .
$$
Thus $U=U_s+(1-a^2)D+aZ_1+a^2 Z_2$ with $U_s$ from $h_s$, $D$ from $V_b,h_b$ and $Z_j$ from harmonic $j$, taking physical derivatives before treating $\theta$ as independent. Let $E=U^tU$ and $M_j$ be the coefficient of $a^j$ in $E$. Then
$$
 E(a)-E(1)=(1-a^2)(E(0)-E(1))+a(1-a)M_1
               +(a^3-a^2)M_3+(a^4-a^2)M_4 .
$$
This follows by matching the five coefficients of $a$. In particular $M_2$ need not be paid separately, even when it contains a large normal-gradient square. The three other matrices are the symmetric cross term of $U_s+D,Z_1$, the symmetric cross term of $Z_1,Z_2-D$, and $(Z_2-D)^t(Z_2-D)$, respectively, taking each cross term in both orders.

The Bernstein controls of the four scalar weights in the displayed order are
$$
 (1,0,0,0),\quad(1,1/4,0,0),\quad
 (5/6,1/3,-1/6,-1/6),\quad
 (1/2,1/4,-1/4,-1/2),\quad(0,0,0,0).
$$
Use all five controls on each quarter by two exact bisections. With a frame normalizing $U_s^tU_s$, bound the spectral norm of each resulting matrix by its zeroth norm plus the sum over harmonics one through four of the hypotenuse of the sine and cosine norms. Divide by one minus the same bound for $E(1)-U_s^tU_s$, assuming positive denominator. This suffices by convexity at **every** $a$ and phase, and applies to the realized argument as a special case. The price is relative to $E(1)$ throughout.

## A realization including the initial shift

Use R4043's chart hypotheses with stretch above $.219$ along the path. Take spatially $C^2$ corrections, continuous in this topology, with the R4047 support and symmetry convention. Allow bounds
$$
 (|V|,|DV|,|D^2V|)\le(4\cdot10^{-10},3\cdot10^{-8},.0005),
 \qquad (|h|,|dh|,|D^2h|)\le(6\cdot10^{-9},.000065,4.5).
$$
Set $F=Y\circ(I-V)+hN$, $P=Y+\overline{F-Y}$ as in R4055. Use the same disk of radius $r=5\cdot10^{-13}$ throughout, including all later arcs with this initial metric. Assume the proxy price is at most $10^{-6}$ relative, and at $k\le3.02388$ test
$$
 kE\pm (\mathrm{II}_Y+D^2h)\ge .00242 I .
$$
One may use $.000020 I$ instead wherever $|dh|\le2\cdot10^{-7}$. The true metric price against $g_{P_{\rm initial}}$ is within $.00028$ ppb above the proxy bound. The absolute principal curvatures are below $k$. Global positions, joins and the whole motion price remain separate requirements.

Indeed by R3995 the differential shift error at each end is at most $5000|V|^2+8|V|\,|DV|<9\cdot10^{-16}$. By R4055 the weak Hessian of $F$ is below 13 using $|D^2N|<47000$ and $|D^2(Y\circ(I-V)-Y)|<.001506$. Hence the price charge from averaging and shift is below the stated threshold by
$$
 \frac{10^9(2+10^{-6})}{.04}
 \Big[6.1(9\cdot10^{-16})+(13^2+6.1\cdot5000)r^2\Big].
$$
This compares proxy Grams at the **same** sample in both disks before averaging, then uses covariance and the R4055 restoration on both sides. The differential comparison with each sampled $dY$ costs at most $16r+8|V|+3|DV|+\sup|dh|+10\sup|h|+5000r^2$, giving normal error $\eta=.00030$. Where the smaller test is used each disk seeing the point satisfies $\sup|dh|\le 2\cdot10^{-7}+9r$, giving $\eta=.0000017$. Writing $v,w,z$ for the bounds on $V,DV,D^2V$, the projected shift Hessian costs at most $10^4v+8(2w+w^2)+8vz<.0000045$ before replacing the normal since $N\cdot dY=0$. The corresponding two bounds
$$
 8\eta+.0000045+.001506\eta+4.5\eta^2/2+
 20\eta(.000065)+(100+47000\eta)6\cdot10^{-9}
 +10^4r+10^{-12}
$$
fit the reserves. The last two terms cover restoring $Y$ and the Gram comparison in the signed test. This gives spatial $C^2$ continuity in time and exact agreement at joins with identical data.

## A specific entrance for whole-surface tests

Keep the R3524 initial carrier across the entrance. Use [16728761753](https://github.com/Rogerhu12/math-research-public/actions/runs/49233787730/artifacts/16728761753) for `common,phi0,abc0,n0,x,q` and [16729301728](https://github.com/Rogerhu12/math-research-public/actions/runs/49239855282/artifacts/16729301728) for `bridge,knots`. Take binary64 entries as exact constants. Allow $10^{-12}$ more on the radial support to accommodate the rounded last knot, well inside the R4055 cutoff. Use the R4047 slow splines with the saved nonuniform radial knots and the same ghost rules. The common column gives $h_s$, the three blocks of the bridge give $V_b^x,V_b^q,h_b$, all in units of $10^{-9}$.

For the fast terms use the tensor quintic interpolants of the phase and five amplitude columns on the saved grids with simple interior knots at samples 3 through $n-4$ for a grid of $n$ samples starting at index zero and endpoints repeated six times. Here $n_0=23000$ and $\theta=n_0\varphi_0$. Multiply the amplitude columns by the R4047 gate, writing them as $A,B^x,B^q,C^x,C^q$. Use
$$
 h_1=(A/n_0)\cos\theta,\quad
 V_1=(B/n_0^2)\sin\theta,\quad
 V_2=(C/n_0)\sin(2\theta).
$$
The gate gives zero collars on the relevant mirror lines, so the fast fields extend by zero past the angular grid on the quarter chart. Keep this initial surface fixed when testing later positions. A change of it requires a fresh comparison throughout.

The [floating check](https://github.com/Rogerhu12/math-research-public/actions/runs/49239855282) on the second product grid gives a maximum below $.001685$ ppb among the sixteen controls after identifying shared ends and omitting the final zero. The largest is at $a=0$. The separate wave with no compensating exit has an envelope above $.01072$ ppb on that grid. These are diagnostics. Arithmetic, the space between samples, the signed curvature and all subsequent joins and prices are still to be enclosed for this choice.

SHA-256 of the two unzipped states in order

    0b57f0db387444e801e4af6d395c98b280d49f2609dafbcbfeeb6f78282a0b84
    54490705582e7fdf2791fe8707e617044610e9a2e2ac4fb86138c23b0e2c9c08
