# R399. An all-mode physical mixed-curvature chart on the R395 positive disks with explicit finite-amplitude bounds

Use the fixed positive metric of [R395](R395-spherical-pole-positive-cap-with-complete-finite-budget.md) on its frozen seven-angle root. Let $y$ be inward arclength measured from the limiting root toward its regular pole, and let $a=a(y)$. A true strictly positive disk obtained by cutting at $y=\epsilon>0$ has boundary radius $a_\epsilon$. Write $A,C$ for the radial and circular entries of its positive second form, and $B^{\rm out}$ for the mixed entry for the **outward** radial direction. The material angle $\theta$ has period $2\pi$.

For every smooth even, $\pi$-periodic function $Q$ satisfying
$$
 \|Q'\|_\infty\le .25,\qquad
 \|Q''\|_\infty\le1,\qquad
 {\rm osc}\,Q\le.24,                                             \tag{1}
$$
every sufficiently small positive cut admits a unique smooth positive Codazzi tensor with the two reflections and half-turn such that, on its complete physical boundary,
$$
                        B^{\rm out}(\epsilon,\theta)=-Q'(\theta)/a_\epsilon^2.
                                                                    \tag{2}
$$
The additive constant of $Q$ is immaterial. The cutoff threshold can be chosen uniformly for the entire box. On every one of these genuine disks the operator norm of the second form is below $7.33$, and on the rim
$$
 .215+1.35\epsilon+8.3\epsilon^2 \ \le\ a_\epsilon C
                  \ \le\ 4-2\epsilon.                             \tag{3}
$$
The disk immersion through its pole follows from the fundamental theorem on a simply connected disk. A convergent sequence of such disks gives a $C^{1,1}$ isometric disk through the limiting root, smooth and uniquely determined up to congruence in its positive interior, with the prescribed physical mixed trace there in the sense specified below. No $C^2$ regularity of a newly determined spatial rim is assumed in this assertion.

There is an explicit nonconstant example with 48 harmonics in (1). Its coefficients are fixed signed decimals taken as exact rational data of a trigonometric polynomial; its positive *nonlinear* disks solve (2) for all angles. The polynomial comes from a truncated diagnostic of the frozen negative donor. Identifying it with the entire mixed trace of that negative solution would require an independent argument.

## Primitive comparison on an actual strictly positive disk

Put $b=a_y/a$, $B=-B^{\rm out}$, and choose $h_y=a$. Then $\nabla h=a\partial_y$ extends smoothly across the polar center and $\nabla^2h=a_y g$. The one-form $II(\nabla h,\cdot)$ is closed by Codazzi. Its primitive $q$, unique up to a constant, satisfies
$$
 q_y=aA,\quad q_\theta=a^2B,\quad
 (aC)_y=q_{\theta\theta}/a^2+bq_y,\quad
 aC=(a^2K+q_\theta^2/a^2)/q_y.                                  \tag{4}
$$
Indeed $B_y=A_\theta/a-2bB$ and $C_y=B_\theta/a+b(A-C)$ in this inward frame. The rotational disk has $C=d_0=\sqrt{1-a_y^2}/a$ and $q_{{\rm rot},y}=a^2K/\sqrt{1-a_y^2}$.

For two smooth positive disk solutions let $w=q_1-q_2$, and in just this paragraph write $S=(II_1+II_2)/2$ with entries $A,B,C$. Since their determinants agree, ${\rm cof}\,S:(II_1-II_2)=0$. Therefore
$$
             a\,\delta C=-(C/A)w_y+2(B/A)w_\theta/a.
$$
Use (4) to differentiate this identity. In the orthonormal frame $e_1=\partial_y,\ e_2=a^{-1}\partial_\theta$ it gives
$$
 {\rm cof}\,S:\nabla^2w+A\,\partial_y(C/A)\,e_1w
                           -2A\,\partial_y(B/A)\,e_2w=0.           \tag{5}
$$
This is uniformly elliptic on each fixed strictly positive disk. At its regular pole $w$ is smooth since $dw=\delta II(\nabla h,\cdot)$. The principal tensor is smooth and positive in a regular frame. The radial derivatives of $S$'s components in the displayed frame are bounded, since the frame is parallel on each radial geodesic. In the present symmetry $\nabla S$ vanishes at the pole by the material half-turn, whose differential is $-I$ there and whose pullback preserves $S$. The drift in (5) is therefore $O(\operatorname{dist}(\cdot,\mathrm{pole}))$, so it extends continuously by zero. The ordinary strong maximum principle proves
$$
 \min_{\rm rim}w\le w\le\max_{\rm rim}w
$$
with strict interior inequalities unless $w$ is constant. Constant $w$ gives $\delta A=\delta B=\delta C=0$ by (4) and positive $A$. The identical argument works for a true linearized Codazzi difference about one positive solution, using that solution for $S$.

## Two explicit comparisons for the whole box

It is enough to treat the fixed collar up to $Y=.24$. For a positive radial function $P(y)$ let
$$
 \tau(y)=\int_\epsilon^y{dt\over a(t)^2P(t)},\qquad
 I(y)=\int_\epsilon^y{a(t)^2K(t)\over P(t)}\,dt.
$$
Set $\theta=\xi-2\tau Q'(\xi)$. Where $1-2\tau\max Q''>0$ this is a genuine diffeomorphism of the entire circle. Define
$$
 H_P(y,\theta)=I(y)+Q(\xi)-\tau(y)Q'(\xi)^2 .
$$
Then $(H_P)_\theta=Q'(\xi)$, its angular second derivative is $Q''(\xi)/(1-2\tau Q''(\xi))$, and
$$
 (H_P)_y={a^2K+(H_P)_\theta^2/a^2\over P}>0.
$$
These identities follow by differentiating the defining clock. Its characteristic part $Q(\xi)-\tau Q'(\xi)^2$ has exactly the same maximum and minimum values as $Q$: the extrema occur at labels where $Q'=0$. The unintegrated scalar equation in (4) is $F[q]=0$, where
$$
 F[q]=\partial_y\big[(a^2K+q_\theta^2/a^2)/q_y\big]
            -q_{\theta\theta}/a^2-bq_y .
$$
In particular
$$
 F[H_P]=P'-{Q''(\xi)\over a^2(1-2\tau Q''(\xi))}
             - {b\over P}\big(a^2K+Q'(\xi)^2/a^2\big).             \tag{6}
$$
For $K>0,\ q_y>0$ the principal matrix of $-F$ is positive definite: its diagonal entries are $(a^2K+q_\theta^2/a^2)/q_y^2$ and $1/a^2$, with off-diagonal entry $-q_\theta/(a^2q_y)$. Its determinant is $K/q_y^2>0$.

Use the following two polynomials, with $y$ measured from the actual limiting root, also for the comparisons starting at $\epsilon$:
$$
 P_{\rm upper}=.215+1.35y+8.3y^2,\qquad P_{\rm lower}=4-2y .
$$
The labels refer to the potentials $H_P$. On the actual R395 metric, for clocks and integrals starting at zero, the [integer checker](R399-physical-mixed-disk-check.mjs) gives on $[0,Y]$
$$
\begin{split}
 &a>1,\quad a_y>0,\qquad \tau_{\rm upper}<.385,\quad \tau_{\rm lower}<.044,\\
 &P_{\rm upper}'-
    {1\over a^2(1-2\tau_{\rm upper})}
    -{b\over P_{\rm upper}}\big(a^2K+.25^2/a^2\big)>.1208,\\
 &I_{\rm upper}(Y)-[q_{\rm rot}(Y)-q_{\rm rot}(0)]>.2555,\qquad
 [q_{\rm rot}(Y)-q_{\rm rot}(0)]-I_{\rm lower}(Y)>.4089.
\end{split}                                                       \tag{7}
$$
For the clocks starting at $\epsilon$ the two clock upper bounds only improve, and the strictly positive differential margin persists. Since $Q''/(1-2\tau Q'')$ is increasing in $Q''$, (6) and (1) give $F[H_{\rm upper}]>0$. For $P_{\rm lower}'=-2$, $b>0,\ a>1$ and $Q''\ge-1$ give $F[H_{\rm lower}]<0$. The two integral excesses at $Y$ depend continuously on the lower endpoint and still exceed $.24$ for all sufficiently small $\epsilon$. This choice depends only on the fixed radial functions and the margins in (7).

Suppose a genuine disk has boundary primitive $Q$, with its additive constant chosen accordingly. Normalize $q_{\rm rot}(\epsilon)=0$. By (5) applied to this disk and the rotational disk, throughout the disk $q_{\rm rot}+\min Q\le q\le q_{\rm rot}+\max Q$. The last line of (7) and ${\rm osc}\,Q\le.24$ then put $H_{\rm lower}<q<H_{\rm upper}$ on the inner end $y=Y$. The three functions agree pointwise at $y=\epsilon$. The strict signs in (6) and ellipticity imply $H_{\rm lower}\le q\le H_{\rm upper}$ throughout the collar, by the ordinary interior maximum test. At the cut take their inward derivatives; the three angular derivatives there are the same. Formula (4) gives exactly (3) on the entire circle.

## Existence for every mode simultaneously

On each fixed small cut, continue the physical boundary data $tQ,\ 0\le t\le1$, starting at the rotational disk. For openness use the strictly elliptic Codazzi system in the conformal coordinate regular at its pole as in [R371](R371-global-full-curvature-charts-on-positive-rotational-disks.md). In its conventions the physical shear boundary condition is the imaginary part of $e^{2i\theta}\delta q_{\rm Hopf}$ up to a nonzero real radial scale and sign. It is a nonzero real-linear boundary covector at every angle; such a real-line boundary condition complements the scalar first-order elliptic system. Its Fredholm homotopy to $\overline\partial$ is the one in R371, keeping the same boundary covector and the two reflection symmetries. At the endpoint the residual real sine series in modes $2,4,\ldots$ is exactly supplied by the imaginary part of $z^2H(z)$, where $H$ is holomorphic, even, and real under conjugate reflection. Boundary harmonic conjugation gives the same-order inverse in the fixed nonintegral Hölder spaces. For a spatial inhomogeneous row first subtract a symmetric particular solution as in R371. This proves index zero. The actual linearized kernel is zero by (5): vanishing mixed row means constant boundary primitive. Hence the linearization is invertible and the implicit theorem gives openness.

For closedness, (1) and (7) apply uniformly along this path. As $\epsilon\to0$, for example $1.14<a_\epsilon<1.16$ and $K(\epsilon)<.001$ on sufficiently small cuts. Thus on the rim $C\ge.215/1.16$, $C\le4/1.14$, $|B|\le.25/1.14^2$ and $A=(K+B^2)/C$, giving $A+C<3.8$. At an interior maximum of the positive trace, the cofactor estimate used in R395 bounds its square by the positive metric's $\sup(4K-\Delta K/K)<53.69$. Consequently the trace stays below $7.33$ on the entire disk. On each fixed cut both its determinant lower bound and this upper bound are strict. With these ellipticity bounds the compactness and elliptic regularity argument of R371 applies directly: in a boundary collar take real and imaginary parts after the physical Hopf rotation, so the whole prescribed smooth imaginary part is a boundary coordinate. Subtract its smooth extension and reflect the homogeneous real-line boundary condition. The local $W^{1,p},p>2$, estimate for the elliptic first-order system and then the Hölder Schauder estimates give compactness at that cut and bootstrap to smoothness. Its constants may depend on the cut and higher angular derivatives of this fixed $Q$; the trace bound does not. Thus continuation closes. Nonlinear uniqueness also follows from (5).

For fixed $Q$, $B^{\rm out}$ in (2) converges uniformly to $-Q'/a_*^2$. Uniform second-form bounds, fixed regular pole charts and metric compactness give a subsequential $C^{1,1}$ limiting disk with converging positions and frames in $C^1$ for the positions after normalizing ambient rigid motions; local strict positivity and elliptic compactness give smoothness in the open disk. The normalized primitive is uniformly Lipschitz since its two derivatives are $aA,a^2B$; its limiting boundary primitive is exactly $Q$. The rim frame equation for the meridional unit vector, whose coefficients use the mixed row and the known radial slope, gives the stated physical mixed trace even though the angular second forms can a priori have only weak-star boundary limits. Two subsequential interior solutions coincide up to congruence: normalize their boundary primitives to $Q$, apply (5) on every smaller common positive disk, and exhaust the disk. Uniform continuity at the root makes the sup norm of their primitive difference there tend to zero. Equations (4) give identical interior tensors. This neither prescribes the whole spatial rim curve nor upgrades it to a $C^2$ root in the absence of further boundary information.

## One exact finite-amplitude input in the box

Take the 48 signed decimals $b_{2j}$ in the checker as rationals, put $a_*=a(0)$, and set
$$
 Q(\theta)=a_*^2\sum_{j=1}^{48}{b_{2j}\over 2j}\cos(2j\theta).
$$
The checker proves ${\rm osc}\,Q<.216,\ \|Q'\|_\infty<.235,\ \|Q''\|_\infty<.988$. Thus the complete physical trigonometric polynomial $B^{\rm out}=\sum b_{2j}\sin(2j\theta)$ may even be prescribed unchanged at every sufficiently small strict cut, by using $(a_\epsilon/a_*)^2Q$ in place of $Q$. Its strict margins survive this scaling. The compactness and uniqueness statements apply also to these converging boundary primitives.

The checker reuses only the pinned outward-arithmetic prelude and actual smoothed metric profile of R395. It encloses the whole admitted Gaussian amplitude interval, then integrates the two clocks and three gains on 4800 closed cells of length $1/20000$. It validates each metric state with the same third-order Taylor enclosure as R395. For the finite input it bounds all three derivatives required for Lipschitz padding by the finite coefficient sums; on 4096 equal angular cells of the first quadrant, complex multiplication evaluates each harmonic from an enclosed sine/cosine pair at the midpoint. Taylor remainders and the alternating Machin arctangent series enclose all constants. Symmetry covers the full circle.

For the actual frozen negative solution, the finite approximation to $B_*$ is not an enclosure of that entire function. If its true primitive satisfies (1), the existence theorem applies to its own full $B_*$. Its resulting positive angular row $C$ must still be matched to the same donor; equality of the mixed row alone does not determine that equality across a change of sign of $K$. The numerical [physical mixed-potential diagnostic](../notes/2026-12-05-a95a6ced-physical-mixed-potential.md) remains separate from this proof.

The native Node check exited successfully. The checker SHA256 is `cd29ea19f53692793f579ce818d22e736e178e759b40ec599d1f8fe2d59388b2`, and its complete stdout SHA256 is `df865876b907cfc31d32c5e0fd8c5f5e9f04af3f1f71c0df0472cbf2849a6e54`.

## A second complete boundary-data box

On the same fixed positive metric the conclusion (2), uniqueness, the uniform shape bound $7.33$, and the limiting $C^{1,1}$ conclusion also hold throughout
$$
 \|Q'\|_\infty\le .25,\qquad \|Q''\|_\infty\le1.15,\qquad
                    {\rm osc}\,Q\le .230.                         \tag{8}
$$
Here the rim satisfies $P(\epsilon)\le a_\epsilon C\le4-2\epsilon$ for the increasing function $P$ below. The normalized shape estimates and the strict-cut threshold are uniform throughout this second box.

Set $m=1.15$, $M=.25$, $Y=.21$, and solve from the true root with $P(0)=.20$ and $T(0)=0$,
$$
 T'=\frac1{a^2P},\qquad
 P'=\frac m{a^2(1-2mT)}
        +\frac bP\left(a^2K+\frac{M^2}{a^2}\right)+.02 .          \tag{9}
$$
The [second interval checker](R399-second-physical-mixed-box.mjs) proves existence of this solution on $[0,Y]$, $a>1$, $0<a_y<1$, $P'>0$, $T(Y)<.377$ and $\tau_{\rm lower}(Y)<.039$. For integrals starting at zero it proves
$$
 I_P(Y)-I_{\rm rot}(Y)>.23178,\qquad
 I_{\rm rot}(Y)-I_{\rm lower}(Y)>.31209.                          \tag{10}
$$
Indeed, on each successive cell of length $\Delta=1/20000$ use the previous endpoint intervals for $P,T$ with upper ends enlarged by $30\Delta$ and $5\Delta$, respectively. The integer checker tests that the rational denominator stays positive and the entire right sides in (9) belong to $(0,30)$ and $(0,5)$ for $P',T'$. Local ODE existence and a first-exit argument validate the whole-cell enclosure. Integrating the resulting interval derivatives encloses the next endpoints. The radial metric cells and the outward interval integration of the gains use the actual profile as above. The numerical conclusions hold simultaneously over the R395 amplitude interval.

For a barrier starting at $y=\epsilon$, the upper clock in (6) is $T(y)-T(\epsilon)\le T(y)$. Since $x/(1-2\tau x)$ increases with $x$ wherever the denominator is positive and increases with $\tau$ for fixed $x$, (6) and (9) give $F[H_P]\ge.02$ throughout the collar. The lower barrier still has $P_{\rm lower}=4-2y$: if $Q''<0$, its contribution $Q''/[a^2(1-2\tau Q'')]$ is at least $-m/a^2\ge-m$, and if $Q''\ge0$ its contribution is nonnegative. Thus $F[H_{\rm lower}]<0$. Both differences in (10) stay strictly greater than $.230$ when the lower endpoint moves a sufficiently small distance inward. The same comparisons with $q_{\rm rot}$ and then with $H_P,H_{\rm lower}$ give the asserted rim interval. The new constant $C\ge.20/1.16$, together with the preceding bounds $C\le4/1.14$, $K<.001$ and $|B|\le.25/1.14^2$, still gives $A+C<3.8$ on the cut. The cofactor estimate and the strict-cut continuation proof therefore apply without change, including to $tQ$ for every $0\le t\le1$.

The second checker exited successfully in native Node. Its SHA256 is `7476dff96ff6b8210f05687a9ca5022c954d3d697ff7f4f050d18351018d2c99`, and its complete stdout SHA256 is `b53a278db5bed6e515df6871653adeb4a954223061df1ff4de5c6260f8b5e123`. Extending the allowed box makes room for a larger true second derivative; membership of the full negative donor remains a separate estimate.

## The limiting circular row and its continuous dependence on the entire primitive

In (8) one can replace the symmetric second-derivative condition by $-2\le Q''\le1.15$. The upper comparison only uses $Q''\le1.15$. For the lower comparison, when $Q''<0$ the term $Q''/[a^2(1-2\tau Q'')]$ is at least $-2/a^2>-2$, because $a>1$ on that collar. Since $b>0$ there, (6) still gives the required strict lower-barrier sign. All other bounds and the full-data homotopy remain unchanged.

For each admissible $Q$, the circular row at the limiting root is a **single** $L^\infty$ weak trace $C[Q]$, independent of the positive cuts and approximating disks. The following quantitative estimates apply to the whole function on a common sufficiently small strict cut, and then to the limiting root. Let $\Delta={\rm osc}(Q_1-Q_2)$ and $g=C[Q_1]-C[Q_2]$ (on a strict cut use its actual two rim rows). Write $\langle f\rangle$ for the angular mean, $\mathcal P f=f-\langle f\rangle$, and $J=(-\partial_\theta^2)^{-1}\mathcal P$ with zero mean in the $\pi$-periodic angle. Then
$$
 |\langle g\rangle|\le .78\Delta+112\sqrt{\Delta},\qquad
 \|Jg\|_\infty\le .25\Delta+56\sqrt{\Delta}.                       \tag{11}
$$
The bounds concern the actual nonlinear disk map and use no angular truncation.

First establish the trace. On each disk start by normalizing its primitive to $Q$ on its own cut. A radial segment of length $d$ changes the primitive by at most $H\sup(a)d$, with $H=7.33$. On the intersection of two disks the maximum principle (5) bounds their entire primitive difference by its maximum absolute value at the common outer rim. Thus for $\epsilon_j\to0$ and $Q_j\to Q$ uniformly (after choice of constants), their primitives converge uniformly on common disks. This includes arbitrary subsequences. At any fixed strict interior circle the usual interior compactness from the disk proof, positivity and (4) identify the limit of the second forms from the limiting primitive; any two subsequences have the same interior second form. On a fixed collar of the limiting root and for any smooth test $\phi$, (4) gives
$$
 \left|\partial_y\langle aC,\phi\rangle\right|
 \le a^{-2}\|q\|_\infty\langle|\phi''|\rangle
                 +|b|aH\langle|\phi|\rangle .
$$
Here $\langle f,\phi\rangle$ denotes normalized angular integration. The right side is bounded uniformly on that collar. Comparing first to a fixed interior circle $y=\delta$ and then taking $\delta\downarrow0$ proves convergence of each pairing to the same root value. The uniform $L^\infty$ shape bound and density of smooth tests in $L^1$ give the complete weak-* trace and its continuity for uniform convergence of admissible primitives. The mixed row itself has the prescribed limiting trace. In particular a $C^{1,1}$ primitive in either box can be obtained by symmetric angular convolution. It retains the box, and its first derivative converges uniformly under this approximation. This statement does not assert pointwise convergence of $C$ at the root.

For (11), choose both genuine primitives to vanish at the common pole. Since their difference $w$ is zero there, (5) gives $\|w\|_\infty\le\Delta$. With $r=L-y$ measured from the pole, positivity and the bound for $q_y$ also give $|w|\le2H\int_y^L a\le H r^2$. Indeed $a$, as a function of $r$, is concave by $a_{rr}=-Ka$, starts at $0$ with derivative one, and lies above the chord to the limiting root; hence
$$
 \mu r\le a\le r,\qquad \mu=.676,
$$
using $a_*>1.14$ and $L<1.686$. Moreover $|a_y|\le1$ by the two endpoint slopes and concavity. The R395 profile has $0\le K<3.4$: the support of its initial-polynomial weight is contained in $y\le .175+10^{-12}$ including the mollifier extension, and $6.7y+4y^2+90y^3<1.78$ throughout that range, and the Gaussian branch is at most $.025+3.367$. Thus $W=a_y^2+a^2K<10.665$.

Integrate the difference in (4) from $\epsilon$ to the pole. Both $a\,\delta C$ and $bw$ tend to zero at the pole by the uniform shape bound and $w=O(r^2)$. Integration by parts uses $b_y=-K-b^2=-W/a^2$. At the rim this gives the complete identities
$$
 \begin{split}
 a_\epsilon\langle g\rangle
   &=b_\epsilon\langle w(\epsilon)\rangle
           -\int_\epsilon^L W\langle w\rangle\,dy/a^2,\\
 a_\epsilon Jg
   &=b_\epsilon Jw(\epsilon)
           +\int_\epsilon^L(\mathcal P w-WJw)\,dy/a^2.             \tag{12}
 \end{split}
$$
They also hold on the limiting disk, by dominated convergence or by taking the distributional radial trace just proved. The $\pi$-periodic convolution kernel of $J$, with normalized angular integration, is $G(t)=\tfrac12(t-\pi/2)^2-\pi^2/24$ on $[0,\pi]$. It has the required Fourier coefficients and $\langle|G|\rangle=\pi^2/(18\sqrt3)<.317$. Consequently $\|Jw\|_\infty\le.317\|w\|_\infty$ and $\|\mathcal P w\|_\infty\le2\|w\|_\infty$. Finally
$$
 \int_\epsilon^L\|w(y,\cdot)\|_\infty\,dy/a^2
 \le\mu^{-2}\int_0^\infty \min\{H,\Delta/r^2\}\,dr
 =2\mu^{-2}\sqrt{H\Delta}.
$$
Using $a_\epsilon>1.14$, $|b_\epsilon|\le1/1.14$ proves (11), including the stated rounded constants. The pole normalization is necessary in the mean identity. Formula (12) permits validation of the mean and the entire smoothed circular row by radial integration of the physical potential. The remaining seam equality requires this circular row to agree with the one delivered by the true negative solution.
