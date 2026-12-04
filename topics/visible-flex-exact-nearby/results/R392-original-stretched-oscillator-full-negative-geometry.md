# R392. Complete negative geometry and a polar length budget on the same stretched oscillator

**Proved for one finite input.** Keep the original [R383 oscillator](R383-a-closed-triangular-reference-and-genuine-finite-circular-waists.md) with $q=2/3-x^3$ in the variable $x=t^{2/3}$. Stretch its axial coordinate to $H=.32$. Use $\lambda=.15$, the original normalized compact exponential bump of halfwidth $.022$, and precisely the [R385](R385-straight-cylinder-insertion-preserves-reach-and-reduces-the-finite-amplitude-target.md) normal-angle change $\psi(r)=r+.02\sin(2r)$. On this input the genuine full-angle negative immersion extends to the original simple root $x_*=(2/3)^{1/3}$, with its full position and frame period, and the reflected negative belt is embedded. Everywhere on it the absolute principal curvatures are below $6.866$, the horizontal normal curvature is negative, and $|K/k_h|<2.576$. At its upper root, with the waist centered at the origin, every horizontal radius belongs to $[1.038,1.248]$, at least one is greater than $1.153$, and $0<z<.479$.

The same full radial metric from this root to its pole has actual meridian length below $1.63950$. If a regular positive-side polar realization closes the full physical traces with both symmetries, its reflected double after insertion of a cylinder of height $.650$ has $D\le4.046$, whole-image held distance greater than $.211$, and pointwise stationary grip diameter greater than $.841$. The curvature and global tube of this putative completion are treated below. No positive nonlinear matching is asserted. Neither a modified oscillator parameter $c$ nor a seven-coefficient change of angular clock is an input here.

## The waist and the two terminal transport bounds

Write $f$ for the normalized smoothed R385 triangle, $A_2$ for its cosine-two coefficient and $e=.02$. The physical curvature radius is
$$
 \rho(\psi(r))=1+\lambda(f(r)-eA_2)/(1-eA_2),\qquad 1.129<A_2<1.14 .
$$
In particular its maximum is $1.15$. The sharper lower starting radius matters at the simple turn. The unsmoothed normalized triangle has its unique minimum $-2$ at $\pi/2$ modulo $\pi$. Convolution puts its minimum at the same angle by the monotonicity argument in [R390](R390-mid-cylinder-whole-image-triangle-support-and-grip-windows.md). At distance $y\le\delta=.022$ on either side of that minimum, integrate the sloping-side derivative in [R391](R391-original-oscillator-full-finite-negative-turn.md). Since $|\cos 3(\pi/2\pm y)|\le 3y$, the unsmoothed value exceeds or equals
$$
 -2+(3\sqrt3/f_p)6^{-2/3}y^{1/3},\qquad f_p=B(1)/2<71/80 .
$$
For $P(u)=\exp[-u^2/(1-u^2)]$ on $[0,1)$ and $P(1)=0$, its convolution gain at the minimum is therefore at least
$$
 (3\sqrt3/f_p)6^{-2/3}\delta^{1/3}
 \frac{\int_0^1u^{1/3}P(u)\,du}{\int_0^1P(u)\,du}.
$$
The signed one-sided box-mixture estimate of R391 controls the derivative of the smoothed triangle before relabelling. In the true normal angle $\phi=\psi(r)$ its upper bound for $2\|\rho_\phi\|_\infty$ has the additional factor $[(1-eA_2)(1-2e)]^{-1}$. The checker uses 256 rectangles for both bump integrals, including the $P(t^3)$ integral of that derivative estimate. It uses $(1-z/64)_+^{64}\le e^{-z}\le(1+z/64)^{-64}$ and integer square and cube roots. It proves
$$
 \min\rho>.7382978,\qquad 2\|\rho_\phi\|_\infty<6.42410 .
$$
For the actual PDE calculation we only input $.733\le\rho\le1.15$ and $2\|\rho_\phi\|_\infty\le6.47$.

Use the R388/R391 arclength $s$, metric radius $a=1/Z$, $b=a_s/a$, $n=\sqrt{-K}$, and $e_0=na/\sqrt{1-a_s^2}$. Put $u=M/C,\ v=1/C$, $E=u-nv,\ L=-u-nv$. The stretch replaces $H$ wherever it occurs in the physical clock and $n,e_0$; it leaves the $Z,V$ recurrence unchanged. The local flat-waist construction in R379/R383 uses smooth positive $\rho$, the same simple negative-side zero, and the vertical meridians of the given closed waist. These hypotheses hold after the positive constant stretch. In particular $v(0)=-\rho$, smooth angular derivatives have the R391 initial asymptotics, and $E/e_0,L/e_0$ start at $\rho$. The pure clock changes neither the full closed waist nor its axial and half-turn symmetries.

On $x\le.823$ run the R391 rectangular barriers for $E/e_0,L/e_0$. Before $x=.42$ propagate $G/n$, afterwards $G$, where $G$ is the joint absolute supremum of $(E+L)E_\theta/n,(E+L)L_\theta/n$. Its initial normalized value is $2\|\rho_\phi\|_\infty$ in true normal angle. The inequalities and the testing rates in the checker are exactly those proved in R391 with the stretch and switch points displayed here. On the rest of the interval $n_s<0$, and the simultaneous bound $U$ for $|E|,|L|$ satisfies the R391 comparison $U_s\le bU(1+U^2)$ in the supremum sense.

To control the shape there we separately propagate an upper bound for $|u|$. In the transport $D_s=\partial_s-(u/a)\partial_\theta$ the exact equations are
$$
 D_su=-n^2v v_\theta/a-bu(1-EL),\qquad
 D_sv=-v u_\theta/a+bv(1+EL).
$$
Indeed $u^2-n^2v^2=-EL$. From the definitions of the two gradient variables,
$|v u_\theta|\le G/2$ and $n^2|v v_\theta|\le nG/2$. Consequently, if $w_-,w_+$ bound $|v|$ from below and above, and $u_+$ bounds $|u|$, their scalar comparisons use
$$
 (w_-)_s\ge-G/(2a)-b(U^2-1)_+w_- ,\qquad
 (w_+)_s\le G/(2a)+b(1+U^2)w_+ ,
$$
$$
 (u_+)_s\le nG/(2a)+b(U^2-1)_+u_+ .
$$
These inequalities refer to the derivative of the actual infimum or supremum; the checker evolves enclosing scalar bounds. At the switch take $|u|\le e_0(h-\ell)/2$ and $\ell a/\sqrt{1-a_s^2}\le |v|\le h a/\sqrt{1-a_s^2}$ from the same rectangle. On all remaining cells the certified lower bound is positive and the terminal $|v|$ is greater than $.18163$, with $G<20.867$. R391's moving-label estimate for $v/(a\Theta_\xi)$ and the symmetric higher-order R368 energies now apply without change: each strict negative interval continues, and $n_s/n<0$ has dissipative sign near the true root. The full unweighted angular traces and the periodic Gauss--Weingarten development therefore reach the original simple zero of the stretched metric. This assertion uses the full functions, including their spatial and frame period.

## Curvature and injection through the entire original root

On rectangle cells use the physical shape formulas of [R388](R388-full-finite-triangular-negative-development.md); in particular $A\ge n e_0\ell>0$ in the open negative interval there. On terminal cells use
$$
 |C|\le1/w_-,\quad |M|\le u_+/w_-,\quad
 |A|\le\max(u_+^2/w_-,n^2w_+) .
$$
The largest eigenvalue of the symmetric matrix of entrywise upper bounds for $|A|,|M|,|C|$ bounds the absolute principal curvatures, by the Rayleigh quotient applied to the componentwise absolute test vector. With $\delta_s=\int_0^s\sup|A|\,ds$ and $m_s=\int_0^s\sup|M|\,ds$, a horizontal direction is proportional to $T-\eta S_1$ where $|\eta|\le m_s/(1-\delta_s^2/2)$, by the R388 unit-frame equations. The horizontal curvature has the exact factorization
$$
 \frac{k_h}{C}=\frac{(1-\eta u)^2-\eta^2n^2v^2}{1+\eta^2}.
$$
The checker verifies $(1-|\eta|u_+)^2-\eta^2 n^2w_+^2>0$ with $1-|\eta|u_+>0$ throughout. It uses this same lower bound with $|K/C|=n^2|v|$ to certify $|K/k_h|$, including the terminal region. The sign $C<0$ persists. Its whole-belt returns are
$$
 s_*<.48942,\quad \delta_{s_*}<.738,\quad m_{s_*}<.184,\quad
 \|II\|<6.8653,\quad |K/k_h|<2.5751 .
$$

At each material angle project the developed meridian onto its original horizontal outward normal $\nu$. Since $(S_1)_s=AN$ and $N$ turns by at most $\delta_s+m_s$, the projected acceleration on the rectangle cells is at least $ne_0\ell[1-(\delta_s+m_s)^2/2]$. On the terminal cells use the lower bound $-|A|$. Integrate twice to obtain at the actual root projected displacement $>.10227$. Also $|(S_1)_h|\le\delta_s$ gives total unsigned horizontal drift $<.1834$. Subtracting the square of the outward displacement from $s_*^2$ gives the upper bound $.479$ on the actual root height. The strictly positive height follows from $(S_1)_z\ge1-\delta_s^2/2$.

For the planar waist support $P_0=(1+\partial_\phi^2)^{-1}\rho$ about its half-turn center, R390 gives the pre-normalization change of each nonconstant cosine coefficient from relabelling at most $2eA_2$. The $n=2$ coefficient of the unnormalized new trace is at least $(1-2e)1.129$. In the original trace the sum of absolute coefficients outside $n=2$ is at most $.871$, starting at $n=8$. Since $\sum_{n=2,4,\ldots}1/(n^2-1)=1/2$ and the sum starting at four is $1/6$,
$$
 |P_0-1|\le\frac{\lambda}{1-1.14e}
    (1.14/3+.871/63+1.14e),\quad
 P_0(\pi/2)\ge1+\lambda[(1-2e)1.129/3-.871/63-2e(1.14)/6] .
$$
Every waist position has norm at most $\max P_0$, by choosing its unit radial direction. At the root a lower bound on its projection along $\nu$ is $P_0(\phi)+.10227$. These facts give the stated three bounds on root radii. At every latitude the R388 determinant $\det(P_h,T_h)$ is bounded below by $\min P_0-(\max P_0)m_s-.1834>.55$. At fixed polar angle the height Jacobian has lower bound
$$
 [\min P_0-(\max P_0)m_s-.1834](1-\delta_s^2/2)
    -(\max P_0+.1834)\delta_s m_s>.23 .
$$
Hence its polar-angle degree is one, its horizontal radius stays positive, and latitude increases strictly with height at fixed polar angle. This proves injection, including the full parabolic rim. Reflection across the waist separates the two open halves and gives the embedded $C^2$ belt.

## Positive meridian length and the enclosing sphere

On the prescribed positive side $Z>0$ by the R383 beta integral. Its arclength clock remains $s_x=3\sqrt{H^2+V^2}/(2Z^2)$ and $V_x=(3/2)x(2/3-x^3)Z$. Use the original recurrence to degree 64 for $Z$ and $V$ on $.8735\le x\le2$. With $|c_j|\le1/j!$ and $x^3\le8$, each omitted tail is bounded by $16\cdot8^{64}/64!<10^{-23}$, including the differentiated tail for $V=-2x^2\sum_{j\ge1}jc_j x^{3(j-1)}$. Integrate upper intervals on width $.00025$ cells starting slightly before the exact root. The checker gives $V(2)<0$, hence $V$ remains negative and decreases strictly thereafter. For $r=1/Z$, $|r_x|=3|V|/(2Z^2)$ and $r\to0$. The whole remaining arclength is bounded by $\sqrt{1+H^2/V(2)^2}/Z(2)$. This proves $L<1.639494$ on the same metric independently of its realization.

Assume now an actual regular positive polar disk with the two axial symmetries, agreeing in the complete physical location, frame and shape with this negative rim and with the definite sign of the bordering shape in the open cap. Its pole lies on the vertical axis by the half-turn and immersion regularity. More explicitly the differential of the material half-turn is minus the identity on its pole tangent, hence its image tangent plane is horizontal and the pole is critical for height. All interior height critical points away from the pole are definite. At this pole the metric has $K=0$, but the definite second form in the punctured cap extends semidefinitely there. A local graph over the horizontal plane has strictly definite Hessian off the pole, hence a strict extremum of index $+1$ also at the pole. The gradient of height points inward along the whole rim in its conormal component, by the established $z_s>0$. The index sum on the disk is one, giving a unique height maximum, at the pole. In particular all cap heights are at least the minimum positive height on the rim.

Place the cylinder of height $h=.650$ symmetrically about zero by R385. A root height is at most $z_0=.479+h/2$ and the upper pole height is at most $z_P=z_0+\sqrt{1.640^2-1.153^2}$ by the meridian from the root of radius $>1.153$. Every point on the cap has sum of its distances to its own root and to the pole at most $L<1.640$. For a point on the upper hemisphere of radius $d=4.046/2$ at horizontal radius $y$ and height $z=\sqrt{d^2-y^2}$, this sum is at least
$$
 \sqrt{\max(0,1.038-y,y-1.248)^2+(z-z_0)_+^2}
   +\sqrt{y^2+(z-z_P)_+^2}.
$$
The exact integer square-root test on 3200 closed $y$-intervals bounds this from below by $1.64038259$. All roots and the intervening belt/cylinder lie strictly inside the sphere (use $\max P_0+.1834$ and the belt height at most $.48942+h/2$). A cap could not cross the sphere along any meridian. Reflection gives $D\le4.046$ for the closed unmarked family.

## Full-body held, grip, and scope of the tube

Take $\alpha=.86$ and the R390 observation offset $\beta=.5$. The same whole-image bound with $\min(h/2,\cdot)$ applies, since each cap stays on its own side. In units of $\lambda$ the two signed middle-plane supports give the lower bound
$$
 2(1.36)\sin(.43)\cos(.5)
 +\tfrac23(1-2e)1.129\sin(.86)\sin(1)
 -[2(.871)/63+2e(1.14)/3]/(1-1.14e).
$$
Using respectively the lower bounds $.416,.877,.757,.841$ from the elementary alternating Taylor series gives whole-image held $>.211$. The retained true circular width is $2\psi(\pi/6-.022)>1.036$ (use $\pi>3.1415$ and the sine Taylor bound). On $0\le x\le.20$, $V\le x^2/2$, $Z\le1$ and $\sqrt{H^2+(1-p^2)V^2}>.997H$ for $p=1.15$. R390's exact circular characteristics yield $d_p(x)<.820x^{3/2}$ and axial height $z_p(x)>.4785 x$. Since $.86+1.64(.20)^{3/2}<1.036$, a fixed open subarc survives on both sides for all phase times, including their connecting cylinder. Choose the closed narrower grip reaching both $x=.20$ levels; its diameter exceeds $.650+2(.4785)(.20)>.841$.

The genuine negative piece has already paid both local requirements of [R364](R364-finite-belt-improved-grip-and-held-with-a-complete-closed-tube-window.md) with room. For a positive cap satisfying the just-stated matching and regularity, a whole-cap bound $\|II\|<8$ would also give $|K/k_h|<8$ at its regular positive levels by definiteness. The signed normal-layer proof of R364 then yields actual global embedding and reach at least $.122$ for the closed double, not only absence of focal points. Here $.122\cdot8<1$ and the two heights are separated by more than $2(.122)$ already on the negative pieces: $s_x\ge3H/2$ up to $x=.8$, $z_s\ge1-.738^2/2$. The two positive critical poles allow the same limiting horizontal sections as in R364. R385 transfers the ordered normal tube through the straight insertion. If the regularity-germ hypothesis of R385 holds, its four arbitrarily small fixed markers give positive quotient distance over all Euclidean isometries and preserve the strict numerical margins ($.122>.03(4.046)$). The genuine positive cap, its full physical matching, and its own shape/regularity estimates have not been obtained here.

The [standalone integer checker](R392-original-stretched-oscillator-geometry.js) uses BigInt closed intervals of scale $10^{90}$, the R391 enlarged testing rectangles on $10^{-4}$ cells, and an outward integer grid of scale $10^8$ for the focal sum. The final partially occupied negative cell is enlarged for upper estimates; positive contributions on it are omitted from lower position estimates. All pass/fail comparisons are on integers. Displayed floating numbers only print those enclosures. Run with Node using the checker filename as its argument.
