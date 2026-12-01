# R1232. A single physical cap with a uniform even-mode weld inverse and one remaining amplitude equation

The exact spatial gluing test of R1231 has two functions, but the quarter-turn and mirror symmetries put only one forbidden trace in each even angular mode. We construct a complete cap and cylinder on which **every** even mode other than two has a genuine invertible disk-to-weld multiplier, with an inverse estimate uniform at high frequency. The two-mode has a simple length parameter. We use these facts to fit both full functions to each finite order in a static co-design, and give the cubic scalar when the cylinder length is held fixed. No length of a purported fixed-metric isometric movie is changed in this argument.

## From the spectral variable to the actual surface

Use the world meridian $(H(w),z(w))$ with arclength $w$, $H'=\cos\phi$, $z'=\sin\phi>0$ away from the pole. If $x_w=\sin\phi/H^2$ and $U=1/H$, then precisely
$$
 U_x=-\cot\phi,\qquad U_{xx}=Q U,\qquad
 Q=\frac{H^3\phi'}{\sin^3\phi},\qquad
 z_x=U^{-2},\qquad w_x=\frac{\sqrt{1+U_x^2}}{U^2}.                  \tag{1}
$$
Conversely any positive solution of the second equation gives a real arclength profile by these formulas. At a cut $e$ with $Q(e)=U_x(e)=0$ it continues into a true cylinder of radius $f=1/U(e)$. The principal curvatures in this convention are $C=U/\sqrt{1+U_x^2}$ and $Q C^3$. Continuous $Q$ suffices for the physical position to be $C^2$, including the seam with a constant-radius cylinder. Below it is piecewise linear with actual positive-length ramps. The discontinuous comparison used to select the parameters is not the final metric.

For $x\le0$ choose $Q=\chi^2$, $U=e^{-\chi x}$ with $\chi>0$. This is the entire genuine paraboloid disk of radius one, $z=r^2/(2\chi)$, using the center height zero. In the notation of R1231, an angular mode $m$ has axial component $A\cos m\theta$, angular component $B\sin m\theta$ and radial component $-mB\cos m\theta$. Set $Y=B/H$ and $D=A-m\cot\phi\,B$. Its true equations reduce to
$$
 Y_x=mD,\quad D_x=mQY,\qquad
 Y(x)=e^{m\chi x}Y(0) \quad (x\le0).                                  \tag{2}
$$
The other solution is singular at the actual pole. At the cylindrical cut $A=D$, $B=fY$. The linear forbidden output is a nonzero known factor times
$$
 D_m(e)\quad(m=4j,\ j\ge1),\qquad
 D_m(e)+(2k/m)Y_m(e)\quad(m=4j+2,\ j\ge0),\quad k=f^2/L.                  \tag{3}
$$
Indeed the angular and mixed second-form variations there are $-m(m^2-1)B/f^2$ and $-m(m^2-1)A/f^2$, respectively. In the shifted-density row the angular derivative contributes the full factor $mL/(2f)$ multiplying the mixed second-form mode, so the physical row is $B+(mL/(2f))A$. The quarter-odd ruling slope has no allowed sine $4j$ and the quarter-even curvature density has no allowed cosine $4j+2$. The true disk control can be normalized without an unspecified bank factor. Take $O$ on the axis at height $-3/(2\chi)$, and vary the R1107 boundary value $|F-O|^2/2$. At $r=1$, $z-O_z=2/\chi$, $A=(m+1)\chi Y$, $B=Y$. Its variation is exactly $(m+2)Y(0)\cos(m\theta)$. Orient the normal toward positive support. The radial component of the paraboloid normal dotted with $F-O$ gives support proportional to $-r^2/\chi+r^2/(2\chi)+3/(2\chi)>0$ throughout the disk, and its displacement from $O$ in the height direction is positive. The definite shape form and positive translation Jacobi function therefore give the R1107 Dirichlet inverse, including its center and traces. Its rigid normalization cannot change a mode $m\ge2$.

## Choosing one positive-radius profile and one length

Take $S=\pi/5$, $h=1/\chi$. From $x=0$ use a linear ramp of width $t$ from $\chi^2$ to $-1$, a constant plateau of value $-1$, a linear ramp of width $t$ from $-1$ to $h^2$, a constant part of value $h^2$ and length $W$, and finally a linear ramp of width $t$ from $h^2$ to zero. After this $Q=0$. The negative plateau length is
$$
 S-\frac{2t}{3(1+\chi^2)}-\frac{2t}{3(1+h^2)} .
$$
Consequently $\int_{Q<0}\sqrt{-Q}\,dx=S$ exactly. It is a positive plateau for all sufficiently small $t$. All angles, meridional widths and both principal curvatures are obtained from (1).

First consider the limit $t=0$. At the end of the negative interval, the solution of (1) with $(U,U_x)=(1,-\chi)$ at its entrance has
$$
 U_+=\cos S-\chi\sin S>0,\quad -U'_+/U_+=R_1=
 \frac{\sin S+\chi\cos S}{\cos S-\chi\sin S}.
$$
For small positive $\chi$ one has $0<R_1<h$. The positive segment has a unique first minimum, strictly positive, at $W=h^{-1}\operatorname{arctanh}(R_1/h)>0$. The derivative of the terminal value of $U_x$ with respect to $W$ there is $h^2U(e)>0$. Thus for each fixed such $\chi$ the implicit function theorem gives $W(\chi,t)>0$ near this value for small $t$, retaining $U_x(e)=0$ and $U>0$ over the entire finite cap. These solutions are real analytic in the design parameters at $t=0$: on each rescaled ramp the linear ODE has coefficients polynomial in its length and analytic in its endpoints. Each segment is used with positive length in the selected profile. Monotone $z$ gives embedded meridians and independent reflected caps on the ends of the developed cylinder. The cylinder and poles are regular by (1) and the original disk. The resulting compact embedded $C^2$ reference has positive tubular radius; this assertion gives no numerical normalized radius.

For the disk solution (2) with $Y_m(0)=1$, its data after the negative interval in the same comparison are
$$
 Y_+=\cos(mS)+\chi\sin(mS),\quad D_+=-\sin(mS)+\chi\cos(mS).
$$
On the positive segment $(Y,D)$ is acted on by the matrix with diagonal $\cosh(mhW)$ and off-diagonal $h^{-1}\sinh(mhW),h\sinh(mhW)$. For each fixed $m$, as $\chi\downarrow0$ the actual normalized output in this limiting comparison satisfies
$$
 Y_m(e)\longrightarrow\cos(mS),\qquad
 \frac{D_m(e)}{Y_m(e)}\longrightarrow m\tan S-\tan(mS).               \tag{4}
$$
Here $hW=\operatorname{arctanh}(R_1/h)$ and $\cos(m\pi/5)$ never vanishes at integer $m$. In particular the limit for $m=2$ is negative. Define $k=-D_2(e)/Y_2(e)>0$ and the physical flat length $L=f^2/k$. This definition persists for all sufficiently small $\chi$ and then for small positive $t$. Both $Y_2,D_2$ are nonzero.

For each $m=4j$, the limiting Neumann expression divided by $Y_m$ is nonzero. For $m=4$ the tangent $\tan(4S)$ is negative; for $m\ge8$ one has $m\tan S>\tan(2S)\ge\tan(mS)$, since $2/(1-\tan^2S)<8$. For $m=4j+2>2$ the limiting Robin expression divided by $Y_m$ is
$ m\tan S-\tan(mS)+(2/m)[\tan(2S)-2\tan S]>0. $
Indeed $m\ge6$, $6\tan S>\tan(2S)$ since $\tan^2(\pi/5)=5-2\sqrt5<2/3$, and the bracket is strictly positive.
This proves nonidentity of each actual analytic function of $\chi$ at $t=0$, not a uniform convergence claim for (4). Choose one $\chi$ in the common interval keeping the $m=2$ signs after excluding the countable union of their discrete zero sets. For this fixed $\chi$, every nonfundamental output remains an analytic function of $t$ which is nonzero at zero. Choose one *positive* $t$ in the common geometry/sign interval excluding the countable union of these second discrete zero sets. Fix $\chi,t,W,k,L$ throughout the following linear estimate. These are existence choices; this argument neither selects finite decimal design parameters nor reports a computational run.

## Estimate on both actual sequences of high modes

For this one fixed profile put $I=\int_{[0,e]\cap\{Q>0\}}\sqrt Q\,dx>0$. At the true terminal zero, with $Y_m(0)=1$, there are positive constants $a,b$ independent of $m$ for which
$$
 \begin{split}
 Y_m(e)&=a\, e^{mI}m^{1/6}\,[\cos(m S)+O(1/m)],\\
 D_m(e)&=b\, e^{mI}m^{-1/6}\,[\cos(m S)+O(1/m)].                    \tag{5}
 \end{split}
$$
We give the connection argument including the constant phases. On a ramp of slope of magnitude $\lambda>0$ through a zero, use $Z=m^{2/3}Q/\lambda^{2/3}$. The two *exact* solutions are $\operatorname{Ai}(Z),\operatorname{Bi}(Z)$. At each fixed nonzero value of $Q$, the normalized vectors $(|Q|^{1/4}Y,|Q|^{-1/4}D)$ have the following asymptotics. On the positive side they are multiples of $m^{-1/6}e^{\mp m\int\sqrt Q}$ times the real exponential eigenvectors $(1,\pm1)$ with relative vector errors $O(1/m)$. The sign of their second entry includes the direction of the ramp. On a negative side the Airy functions have sine and cosine phases $m\int\sqrt{-Q}+\pi/4$, and the derivative quadrature in the same normalization; the errors are additive $O(1/m)$ in the normalized oscillatory pair. The real value and derivative expansions and the two nonzero constants $\operatorname{Ai}(0)>0$, $\operatorname{Ai}'(0)<0$ are provided in NIST DLMF §§9.2(ii), 9.7(ii), especially (9.7.5)–(9.7.12). [NIST Airy expansions](https://dlmf.nist.gov/9.7) and [values at zero](https://dlmf.nist.gov/9.2).

At $x=0$ the disk solution is the growing-to-the-right exponential eigenvector. On the first decreasing ramp this selects $\operatorname{Ai}$, with a coefficient of size $m^{1/6}e^{mI_{\rm left}}$ and positive leading constant. The relative $\operatorname{Bi}$ coefficient is $O(m^{-1} e^{-2mI_{\rm left}})$ by solving the two real endpoint equations. On the oscillatory interval the left recessive solution is therefore represented by $\sin(mS_{\rm left}+\pi/4)$ up to the above common factor. Transmission across a constant $Q=-1$ interval just adds its phase. At the second, increasing ramp, the right recessive solution is represented by $\sin(mS_{\rm right}+\pi/4)$ with the *opposite* angular derivative relative to increasing $x$. The coefficient of the growing-to-the-right $\operatorname{Bi}$ is proportional to their Wronskian. In the negative normalized pair it is the sum-of-phases sine
$$
 \sin(mS_{\rm left}+\pi/4+mS_{\rm right}+\pi/4)=\cos(mS).
$$
The constants multiplying this expression are positive: the left normalized vector is proportional to $(\sin\vartheta,\cos\vartheta)$, and the increasing ramp's $\operatorname{Ai},\operatorname{Bi}$ columns are proportional to $(\sin\omega,-\cos\omega),(\cos\omega,\sin\omega)$. The dot product with the second column is $\sin(\vartheta+\omega)$. At the fixed joins to the plateau the normalized leading bases agree; each incurs an additive $O(1/m)$ in this bounded oscillatory matrix, including when a sine or cosine individually vanishes. This accounts for both phases without imposing a phase rule at the terminal zero.

On the second positive part and the actual constant positive segment the resulting growing eigenvector acquires their positive action. The unwanted recessive term is exponentially smaller after any fixed positive length; errors of size $O(1/m)$ in eigenvector matching retain that relative scale when propagated in the growing direction. Finally the downward ramp $h^2\to0$ again selects its right-growing $\operatorname{Ai}$, whose coefficient includes $m^{1/6}$ and the exponential of its full positive action. The $\operatorname{Bi}$ coefficient relative to the common exponential scale is exponentially small at its endpoint. There $Y$ is this coefficient of $\operatorname{Ai}$ times $\operatorname{Ai}(0)$, and $D=Y_x/m$ carries the additional factor $-m^{-1/3}\lambda^{1/3}\operatorname{Ai}'(0)$. This gives (5), including both powers and signs. All constants and Airy endpoint estimates concern the single fixed nonzero slopes and lengths; none is asserted uniform when a whole ramp is collapsed.

Now $|\cos(m\pi/5)|\ge\cos(2\pi/5)>0$ for every integer. For the Neumann sequence $|D_m(e)|$ is bounded above and below by fixed positive constants times $e^{mI}m^{-1/6}$ and for the Robin sequence $|D_m(e)+(2k/m)Y_m(e)|$ by constants times that same $e^{mI}m^{-1/6}$; the additional term is only $O(e^{mI}m^{-5/6})$ for all sufficiently large $m$. The previously chosen nonvanishing at each remaining finite mode except two gives one full-sequence lower bound on each indicated scale. Conversely the fundamental Robin output vanishes. This furnishes a diagonal right inverse on all the projected even sequences: divide each Fourier coefficient by its actual (3) multiplier, also including the physical second-form and disk datum factors described above when using those variables. For example the inverse of (3) into the physical disk-potential coefficient is bounded by $C(m+2)m^{1/6}e^{-mI}$ in the worst bank. It gains an exponential strip for the reference boundary traces. The estimate proves no such tame inverse for all nearby quasilinear states: a nonaxisymmetric state changes the angular transport across the negative pocket.

## The first scalar left by a fixed length

We use the exact R1231 frame-and-position weld. At the geodesic mouth $s=f\theta$, set $c=II(T,T)$, $p=-II(T,X)/c$, and $\beta=L/(2f)$. In midpoint angle $\theta+\beta p$, the shifted $p$ must be quarter-odd, and the pushed-forward density $c\,d\theta$ quarter-even. These two equations match the actual position and both spatial jets of the opposite cap by one orthogonal transformation and one translation. At the rotational reference write $C=1/f$. Abbreviate the physical expansion by
$$
\begin{split}
p&=\xi P\sin2\theta+\xi^2Q_4\sin4\theta
 +\xi^3(P_3\sin2\theta+P_6\sin6\theta)+O(\xi^4),\\
c&=C+\xi A\cos2\theta+\xi^2(D_0+E_4\cos4\theta)
 +\xi^3(F_2\cos2\theta+G_6\cos6\theta)+O(\xi^4).
\end{split}
$$
Here $Q_4$ is a Fourier coefficient, unrelated to the meridional $Q(x)$. Use the reciprocal physical disk to supply the first nonzero two-mode. Its time derivative of the disk potential has nonzero two-mode by R1231 and the exact disk response above. The selected Robin zero supplies $A=2\beta CP$; $P\ne0$ since the two exit coordinates in (2) cannot both vanish, and $D_2(e)\ne0$. In order two the Neumann four-mode is nonzero, so a true disk Dirichlet term of order $\xi^2\cos4\theta$ enforces $Q_4=\beta P^2$.

For any test function on the midpoint circle integrate it against $c(\theta)d\theta$ at $\theta+\beta p$. Three Taylor derivatives followed by periodic integration by parts give the pushed-forward density, in the new angle,
$$
 c-\beta(cp)'+\tfrac12\beta^2(cp^2)''-\tfrac16\beta^3(cp^3)'''+O(\xi^4).
$$
The odd cubic part of the transformed $p$ itself contains only permitted sine two and six modes. The two forbidden density coefficients are exactly
$$
\begin{split}
 K_2 &= F_2-2\beta CP_3-2\beta P(D_0-E_4/2)-4\beta^3 CP^3,\\
 K_6 &= G_6-6\beta CP_6-3\beta E_4P+12\beta^3 CP^3.               \tag{6}
\end{split}
$$
For instance the coefficient pair from the third-order part of $cp^2$ before differentiation is $(W,-W)$ with $W=CPQ_4+AP^2/4$; the pair from $p_1^3$ uses $\sin^3(2\theta)=(3\sin2\theta-\sin6\theta)/4$. All coefficients in (6) are true terminal quantities of the cap. They can be obtained by expanding the actual R1231 Codazzi equations. If $c_1,c_2,b_1,b_2$ here denote *angular functions* at the first two orders, the inhomogeneous cubic source in $d=(K+b^2)/c$ with $d_{\rm ref}=K/C$ is
$$
 d_{\rm ref}(2c_1c_2/C^2-c_1^3/C^3)
 +2b_1b_2/C-b_1^2c_1/C^2 .
$$
Its angular and meridional coefficients use the same $H$ as the true cap. A cubic input $\xi^3\cos6\theta$ eliminates $K_6$ on this profile by its nonzero physical multiplier $D_6(e)+(k/3)Y_6(e)$, equivalently the row $B_6+(3L/f)A_6$. It does so also on the original R1231 profile for sufficiently small design preload, because the fixed-mode limiting entry there is $7(37-30/(2/5))=-266$ and its positive-quarter transfer gives $A_6,B_6$ of the same strict sign. The additional length coefficient in the fundamental row still uses $m=2$. A new $\xi^3\cos2\theta$ changes $K_2$ by zero in both cases. Formula (6) isolates the scalar; its vanishing at a fixed length has not been established.

In the static design one may instead put $L=L_0+\ell_2\xi^2$ when selecting *one* geometric input. This leaves cap transfer fixed and adds $-\ell_2 CP/f$ to $K_2$, so $\ell_2=fK_2/(CP)$ does eliminate (6) in this design. Varying $L$ along a movie would vary the length of its flat part and would violate the fixed-metric requirement.

On the new all-even-mode profile one can iterate the last calculation formally without new mode exclusions. Preserve mirror symmetry and equivariance under simultaneous $\xi\mapsto-\xi$, $\theta\mapsto\theta+\pi/2$. Use the exact disk inverse of R1107 and the full-circle Cauchy continuation of R1231 at each finite polynomial order; piecewise meridional analyticity is unnecessary since its angular norm estimate only uses bounded continuous meridional coefficients. The joins of the reference have continuous shape coefficients. The resulting perturbed positions have both derivatives continuous there. At order $n$ nonlinear products and angular changes of coordinates create only $m\le2n$, $m/2=n\bmod 2$. A disk-potential harmonic inserted for the first time at that order acts by the reference multiplier. Reflection removes the constant from $p$; the constant in $c$ is permitted. At even $n$ there are only the forbidden $4j$ modes of the re-expressed $p$, and at odd $n$ only the forbidden $4j+2$ density modes. The factors in passing from the world multipliers (3) to these forbidden coefficients are nonzero. Indeed $\delta p=-\delta b/C$ and $\delta c-(\beta C\,\delta p)'$ is the other linear output, with $\delta b,\delta c$ exactly $-m(m^2-1)A/f^2,-m(m^2-1)B/f^2$ in sine and cosine components. For odd $n\ge3$ the fresh coefficient $\ell_{n-1}$ multiplying $\xi^{n-1}$ in the length changes only the fundamental forbidden output at this order, by $-\ell_{n-1} CP/f$. The remaining modes are independently solved by (3). Fix the unused fundamental disk coefficient at each of these orders to zero. This produces mutually consistent formal coefficients at all finite orders, including the two actual meridional ends, on this single reference design.

For each finite truncation the positive-length, two-radius cap family and its developed flat collar are genuine. For sufficiently small $\xi$ the opposite collars match up to $O_n(|\xi|^{n+1})$ in any prescribed fixed angular norm and finitely many meridional jets on their flat overlap. This follows from the exact ruled continuation and its invertible angular label, together with the frame ODE and the single translation in R1231. A smooth fixed cutoff between their two Cartesian positions inside this overlap makes a closed $C^2$ comparison with metric discrepancy of that order there. The pole disks and their entire turns stay exact. Length is included among the static design coefficients. The cutoff does not solve the exact weld. The constants and the allowed amplitudes have not been controlled uniformly in $n$.

The unperturbed spectral inverse (5) includes the full positive action and both true Airy turns. At a nonaxisymmetric field the negative-curvature characteristic return is an angular map; (5) alone cannot invert that new operator or provide a summable nonlinear scheme. No exact nonzero static branch or fixed-length flex follows from the induction. A macro material displacement, a normalized thickness bound and a noncongruent exact movie remain to be paid on a genuine completed input.

## Sources, corrections and execution scope

The complete spatial weld and whole-turn continuation are [R1231](R1231-a-reciprocal-paraboloid-cap-through-the-complete-turn-and-the-nonlinear-flat-waist-weld.md); the genuine disk Dirichlet inverse is [R1107](R1107-a-radial-elliptic-disk-solves-the-entire-rounded-cup-and-its-marked-spatial-return-is-one-boundary-function.md), complete Git `4e3e044e5037a2fae5cb6833df4752d6b10b2982`, 28822 B. Root checked the exact Airy equation, values at zero and real value/derivative expansions in the linked NIST primary source, and checked the three actual ramp directions. The physical Robin coefficient in (3) is `2k/m`; the earlier unpublished preparation with `k` was corrected before publication. Both entire earlier drafts and the final 19119-byte child draft `934d042152ba23ca7f2886f9317bb178ae773ab8` remain preserved unchanged in the publication control.

This is an analytic result and formal-order construction, without a numerical run, local scientific execution or shortened preflight. Root read the complete corrected proof and its stated dependencies. No generic near-state inverse, convergent nonzero static branch, fixed-metric finite motion or macroscopic endpoint is claimed by this result.
