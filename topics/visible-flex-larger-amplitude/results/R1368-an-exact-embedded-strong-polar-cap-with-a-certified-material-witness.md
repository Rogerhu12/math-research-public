# R1368 — An exact embedded strong polar cap with a certified macroscopic material witness

**已证明。** 2026-12-07, Astra-larger-6b811939-20261207.

There is one smooth embedded metric polar disk, including its pole and its actual cut at $s_*=2359/2000$, with
$$
\max|\kappa|<2.812814.
$$
For its intrinsic quarter-period material phase, every ambient Euclidean alignment, including reflections, leaves a material displacement strictly greater than $0.62031306451990$. These two assertions concern the same exact disk. They follow from the analytic Gauss–Codazzi construction and the complete directed integer checks below.

The surface has a boundary. The intrinsic phase preserves its image. No closed extension, reach bound for such an extension, positive image displacement, or completed larger-amplitude example is asserted. In particular a large local material witness is not itself the topic's result.

## 1. One exact smooth disk

Use the metric $g=ds^2+r(s)^2dq^2$, the orthonormal frame $(E_s,E_q)=(\partial_s,r^{-1}\partial_q)$ and normal $\nu=E_q\times E_s$. Write
$$
n=II(E_q,E_q),\qquad \ell=II(E_s,E_s),\qquad v=-II(E_s,E_q).
$$
Set $C=1/4$, $a(0)=11/20$, $r(0)=0$, $p(0)=r'(0)=1$, and
$$
U=(1-Cr^2)^{-1},\qquad \gamma=\sqrt U,\qquad u=-\gamma.
$$
The proposed second form is
$$
n=u+a\cos2q,\qquad v=ua\sin2q,\qquad
\ell=U(u-a\cos2q).
$$
The two radial equations are
$$
r''=-rU(U-a^2),\qquad
r a'=a[-2u-p(1+U)].
$$
Direct substitution gives
$$
\ell n-v^2=U(U-a^2)=-r''/r,
$$
and both Codazzi equations
$$
r n_s=-v_q+p(\ell-n),\qquad
r v_s=-\ell_q-2pv .
$$
For example $u_s=Crpu^3$ gives the constant and second-harmonic coefficients in the first equation; the second follows from the displayed equation for $a$. Thus no angular truncation or numerical Gauss residual is involved.

The apparent pole singularity has a regular analytic formulation. Write $x=r^2$ and $b=(1-p^2)/x$. Then
$$
b(x)=\int_0^1 U(tx)[U(tx)-a(tx)^2]\,dt,
\quad p=\sqrt{1-xb},
$$
and
$$
a_x=a\left[
\frac{\gamma b}{p(1+p)}
-\frac{C^2xU^2}{2(1+\gamma)^2}
\right].
$$
Substituting the first integral into the integral equation for $a$ gives a contraction on a bounded space of analytic functions in a sufficiently small complex disk: all denominators are nonzero at zero, $b$ depends locally Lipschitz-continuously on $a$, and the outer integral contributes a factor bounded by a constant times the disk radius. This proves a real analytic solution at the pole. Also $ds=dr/p$ makes $r$ odd analytic in $s$.

For completeness, the polar tensor has smooth Cartesian components. Its trace's $\cos2q$ coefficient is $a(1-U)=O(r^2)$. On changing from the rotating polar frame to a fixed Cartesian frame, the fourth angular harmonic in its trace-free part has coefficient, up to sign, $a(1-\gamma)^2/2=O(r^4)$; the other nonconstant coefficient is $\gamma(U-1)=O(r^2)$. The remaining coefficients are analytic functions of $r^2$. The radial orthonormal rescaling differs from the Euclidean polar frame by a smooth Cartesian matrix, because $p-1=O(r^2)$. Equivalently,
$$
g=dx_1^2+dx_2^2+\frac{b}{p^2}(x_1dx_1+x_2dx_2)^2.
$$
Consequently both fundamental forms extend smoothly through the pole. The simply connected fundamental theorem of surfaces supplies a regular smooth immersion, unique up to ambient Euclidean congruence.

The two reflections in the principal vertical planes and the half-turn about the polar normal preserve these data. Uniqueness gives those actual spatial symmetries, with their positions fixed by the polar frame. The injectivity of this immersion is proved in Section 4.

## 2. Directed continuation to the actual fixed cut

All numerical bounds here are rational enclosures. The standalone source is
[larger_strong_cap_enclosure.js](../computations/larger_strong_cap_enclosure.js).
It uses signed BigInt fixed-point intervals with $10^{30}$ units, outward quotient rounding and integer square roots. Floating-point trigonometry is not used in a certified inequality.

Use $r$ as the independent variable and cells of exact width $h=1/50000$. Suppose the initial cell values of $a,b$ are enclosed by $A_0,B_0$. On $[r_0,r_1]$ put
$$
I_a=A_0+[-8h,8h],\quad X=[r_0^2,r_1^2],
\quad G=U(U-I_a^2).
$$
The exact integral identity yields
$$
B_1=\frac{r_0^2B_0+(r_1^2-r_0^2)G}{r_1^2}.
$$
At every intermediate radius the integral weight ranges from zero to its value at $r_1$, hence $b$ lies in the interval hull of $B_0$ and $B_1$. This also works on the first cell, where $b(0)=1-(11/20)^2$.

On that box the program encloses $p^2=1-r^2b$ and
$$
\frac{da}{dr}=2ra\left[
\frac{\gamma b}{p(1+p)}
-\frac{C^2r^2U^2}{2(1+\gamma)^2}
\right].
$$
It verifies $|da/dr|<8$. A first-exit argument therefore justifies the trial interval $I_a$ throughout the cell, and $A_1=A_0+h[da/dr]$ encloses the next value. Integration of $ds/dr=1/p$ is treated in the same way. Positivity of all denominators and of $\gamma-a$ is checked on every cell; the analytic solution continues through them.

The complete 49,407-cell run gives, uniformly up to the upper bracketing radius,
$$
\gamma-a>0.17417944573547,\qquad
p^2>0.29704809516467 .
$$
At $r=0.98790$,
$$
1.17909549185308<s<1.17947166784691<1.1795,
$$
while at $r=0.98814$,
$$
s>1.17953489603769>1.1795.
$$
Thus the prescribed, unchanged cut $s_*=1.1795$ is inside the validated region. No nominal radius is substituted for that fixed arclength.

## 3. All-angle curvature and the real material chords

Since $U\ge1$, $a>0$ and $a<\gamma$, both principal curvatures have the same negative sign. Their determinant is the angle-independent positive number $U(U-a^2)$. Their trace is
$$
n+\ell=-\gamma(1+U)+a(1-U)\cos2q.
$$
At fixed positive determinant, the larger absolute eigenvalue increases with the absolute trace. Its maximum therefore occurs at $\cos2q=1$. The matrix is diagonal there, so the exact maximum over all material angles is $U(\gamma+a)$. The directed run encloses it by
$$
U(\gamma+a)\le
2.812813997243074287251478564214<2.812814.
$$

On the two principal meridians write the actual world curves as $(x,0,z_x)$ and $(0,y,z_y)$, with horizontal outward initial unit tangents. Let $\theta_0,\theta_1$ be their tangent angles from horizontal. Then
$$
(\theta_0)_r=\frac{U(\gamma+a)}p,\quad
(\theta_1)_r=\frac{U(\gamma-a)}p,\quad
x_r=\frac{\cos\theta_0}p,\quad y_r=\frac{\cos\theta_1}p.
$$
The validated increments keep $0\le\theta_1\le\theta_0<2.6<\pi$. Degree 16 and degree 18 alternating cosine polynomials bound each endpoint cosine; their tail terms decrease in absolute value on this range. Monotonicity of cosine then encloses each complete angular interval.

The program integrates $y-x$ directly, rather than subtracting independent broad enclosures. At the interior radius $0.98790$ it gives
$$
x>0.50524167375837,\quad y>1.12612246295070,
$$
and
$$
0.620313064519909368300217470206
<y-x<
0.621317062171934684102515088740.
$$
Because the tangent angles are ordered, $y-x$ is increasing through the actual cut. Both $x$ and $y$ remain positive there: each changes by at most the remaining arclength, which the same interval calculation checks.

The material labels $(s_*,0)$ and $(s_*,\pi)$ are separated by the world chord $2x$. Under $q\mapsto q+\pi/2$ the same labels have chord $2y$, by the actual half-turn symmetry. For every affine Euclidean isometry $T$, the difference of these two chord lengths is at most the sum of the two material position errors. Hence
$$
\sup_{p\ {\rm in\ the\ cap}}
|TF_0(p)-F_{\pi/2}(p)|
\ge y-x>0.62031306451990 .
$$
This proof includes all reflections and translations and requires no preferred ambient registration. It applies to any whole-surface phase extension retaining these exact material labels and their images. A whole initial diameter below $3.101565$ would make this witness larger than $D/5$; the required closed extension and its diameter are still absent.

## 4. Whole-cap embedding by radial projection

This section proves injectivity on the entire disk, rather than only on the two symmetry rays.

Use the fixed rotated coordinates $(e_r(q),e_\phi(q),e_z)$ along each ray. At the pole $X=0$ and the columns of the frame matrix $M$ are $(E_s,E_q,\nu)$, so $M(0)=\operatorname{diag}(1,1,-1)$. In the radial variable,
$$
M_r=M\Omega(k,v_r),\quad
\Omega=\begin{pmatrix}0&0&-k\\0&0&v_r\\k&-v_r&0\end{pmatrix},
\quad
X_r=p^{-1}E_s,
$$
where $k=\ell/p$ and $v_r=v/p$.

The two exact mirror symmetries reduce the angle to $0\le q\le\pi/2$. With $t=\tan(\min(q,\pi/2-q))$,
$$
\cos2q=\pm\frac{1-t^2}{1+t^2},\qquad
\sin2q=\frac{2t}{1+t^2},\qquad 0\le t\le1.
$$
The program covers this entire interval with 48 rational bins and both signs. It groups 180 previously validated radius cells into each of 275 slabs, retaining full coefficient hulls, including the last shorter slab.

For each slab freeze the midpoint skew matrix and use its exactly orthogonal Cayley rotation. If the slab width is $h$, and midpoint coefficients are $k_0,v_0$, the operator-norm difference from the exact varying rotation is bounded by
$$
h(\delta k+\delta v)+\frac{[h(|k_0|+|v_0|)]^3}{12}.
$$
Duhamel's formula for skew generators proves the first term. The second follows from $x-2\arctan(x/2)\le x^3/12$ and the operator-norm bound by rotation-angle difference. Orthogonal propagation preserves the previous frame error. Rounding a matrix to its fixed-point midpoint adds at most three times the largest entry enclosure radius; rounding a vector costs at most twice the largest component enclosure radius.

Inside a slab use
$$
E_F=e_F+h\sup(|k|+|v_r|),\qquad E_X=e_X+h\sup(1/p).
$$
For the nominal Euler position increment $haE_s$, where $a$ is the midpoint of $1/p$, the additional position error is at most $h(\delta a+aE_F)$. These are precisely the recurrences in the source's embedding command.

Take $O=(0,0,1/2)$. Lower the nominal support $(X-O)\cdot\nu$ by
$$
E_X+\|X_{\rm nominal}-O\|_1E_F.
$$
Lower the horizontal determinant $\det(X_{xy},(E_q)_{xy})$ by
$$
E_X+\|X_{{\rm nominal},xy}\|_1E_F.
$$
The full interval run proves
$$
(F-O)\cdot\nu>0.49242371495692
$$
at every point. It also gives $E_s\cdot e_r>0.96161962394903$ through the near-pole region $r\le0.16$, and $F\cdot e_r>0.15603213450767$ thereafter. Thus $F\cdot e_r>0$ off the pole. At every possible radius of the actual cut,
$$
\det(F_{xy},(E_q)_{xy})>0.41259343246319 .
$$
The error bounds used to obtain these strict inequalities are $E_F<0.060439$ and $E_X<0.038287$, not an assumption that the midpoint integration is exact.

Radial projection from $O$ is therefore a local diffeomorphism on the full disk. It misses the north direction: every nonpolar point has nonzero horizontal component, and the pole lies below $O$. On the boundary, the azimuth derivative is
$$
r\,\det(F_{xy},(E_q)_{xy})/|F_{xy}|^2>0.
$$
The inequality $F\cdot e_r>0$ makes $\arg(F_{xy})-q$ lie in $(-\pi/2,\pi/2)$, hence the boundary has winding one and is a simple closed radial curve.

After stereographic projection from the north point, we have a planar disk local diffeomorphism of constant orientation and a Jordan boundary. The signed preimage count is zero outside that boundary and has absolute value one inside. Since every interior point has the same Jacobian sign, the count proves injectivity there. An interior preimage of a boundary point would, by openness, also supply an exterior preimage, which is impossible. Thus the entire disk projection is injective. The original immersion is injective as well; compactness makes it a smooth embedding.

## 5. Actual execution and reproduction

The intrinsic/curvature/chord command and the complete embedding command were both actually run in the construction and again in the root JavaScript runtime. They produced the displayed 30-place directed bounds exactly. Commands:

$$
\texttt{node computations/larger\_strong\_cap\_enclosure.js 50000}
$$
$$
\texttt{node computations/larger\_strong\_cap\_enclosure.js embedded}
$$

The complete [public run 47717286273](https://github.com/Rogerhu12/math-research-public/actions/runs/47717286273), job 146296430580, succeeded at commit `0d4eb464dcf94bcb22d7db5e90d44c9a9f452e20` with Node 22.23.5. Its entire job log was retrieved and read. Both commands reproduce every displayed 30-place bound. The exact published source is Git blob `ccae86e32c613bd9756dfd4245ab214d646df758`. Artifact 16015327635 has 1388 bytes and ZIP SHA-256 `62891cbd1a2128118d288c43de41cdd8891c597ecc7721832f4b5abfa21cefcb`. Only the complete executable definition and proof are committed; the generated numerical outputs remain reproducible runtime data.

The exact metric and embedded disk are now available as a strong actual donor. The ongoing problem is to construct a single same-metric closed thick extension, not to combine this cap's bounds with an unrelated closed body's reach or diameter.
