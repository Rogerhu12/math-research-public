# Two resonant angular heights and the quadratic rigid pose of an inner flat port

Hu's Proposition 4.2 provides one radial eigenfunction at angular frequency $2$ and a scalar border. The nonlinear problem is posed with reflection and half-turn symmetry. Its solution has a centered horizontal inner port. Odd modes require an enlarged inverse problem. [Hu, §§2–4 and 9](https://hexagonmath.org/pdf/2611.00534v1).

## An explicit simultaneous central resonance

In the solvable central oscillator of §4.5, take $A=7/5$ and $a^2=18/5$. Then $a^2-A=11/5>0$. The positive increasing radius in Lemma 4.5 applies with the new constants by the same integral formula. The energies on the complete $X$ line are
$$
E_{m,j}=j(2m+1)+(18-7j^2)/5.
$$
At a zero, $j$ divides $18$. Checking its six positive divisors gives exactly $(j,m)=(2,0),(3,1),(18,12)$. Every other eigenvalue at positive integer frequency has absolute value at least $1/5$.

One can preserve the first two zero eigenvalues while moving the third on the untruncated central model. Keep its coefficient $P=e^{-2aX}$ fixed and change its potential $\rho=A-X^2$ by three smooth compactly supported functions. The derivative of the simple eigenvalue in sector $j$ is the integral of the perturbation against $-j^2|\phi_j|^2$. For the three zero eigenvalues these three functions are independent on every interval. Indeed their analytic continuations are nonzero polynomials times $e^{-2X^2},e^{-3X^2},e^{-18X^2}$, respectively. Choose three points giving an invertible evaluation matrix and use sufficiently narrow normalized bumps at these points. The inverse function theorem now prescribes the three eigenvalues $(0,0,\delta)$ for sufficiently small $\delta$. This finite statement supplies no uniform spectral gap at the remaining frequencies after perturbation. To obtain an actual donor one still needs the two accumulating tails, matching and parameter transversality there, estimates for all odd frequencies and a nonlinear inverse respecting both chosen amplitudes.

The unperturbed central travel angle is rational in units of $\pi$, since $T=\int_{-\sqrt A}^{\sqrt A}\sqrt{A-X^2}\,dX=7\pi/10$. The same finite construction can impose an irrational travel angle. Choose the first three bumps outside the closed turning interval and a fourth strictly inside it. The derivative of $T$ on the first three is zero. On the fourth it is $\int \delta\rho/(2\sqrt{\rho})\,dX$, which is nonzero for a positive bump. The resulting four-by-four derivative is invertible. One may prescribe $(E_{0,2},E_{1,3},E_{12,18},T)=(0,0,\delta,\pi(7/10+\eta\sqrt2))$ for small nonzero rational $\eta$ and small $\delta$. No turning endpoint moves under these supported perturbations. This supplies one central travel angle with a quadratic-irrational Diophantine bound. It does not supply the all-frequency matching inverse on the complete annulus.

For direct quadrature before perturbation choose $a=\sqrt{18/5}$ and $\alpha=8/5$. The radial coordinate and profiles in Hu's Lemmas 4.3 and 4.5 are
$
r(X)=e^{aX-X^2/2}\int_0^\infty t^{\alpha-1}e^{-t^2/2+\sqrt2Xt}\,dt,\quad w(r(X))=\lambda e^{-2aX}r_X,\quad u_X=\lambda e^{-2aX}r_X^2,
$
with $\lambda>0$, together with $f_2=e^{aX-X^2}$ and $f_3=Xe^{aX-3X^2/2}$ up to constant factors. The full central model has limiting radii zero and infinity. Only an actual bounded radial subinterval followed by the two matched tails supplies the finite flat ports.

## A quadratic port test that uses only the two first-order world fields

Use Cartesian material on an annulus $r_-<r<r_+$. Write the reference embedding as $(x,u(r))$ with $w=u'>0$ on the active interval and a flat extension at each end. Suppose a two-parameter isometric construction is twice differentiable in its parameters at this reference. It may vary the radial target metric. Both angular frequencies below are measured in a fixed material chart. Fix the outer rigid pose. Take real reflection-even first variations with vertical components $f_j(r)\cos j\theta$, $j=2,3$. Compact endpoint data eliminate exterior rigid motions. Their complete first-order world fields are
$$
Y_j=A_j\cos j\theta\,e_r-(A_j/j)\sin j\theta\,e_\theta+ f_j\cos j\theta\,e_z,\qquad
A_j=\frac{rw f_j'-j^2w f_j}{j^2-1}.
$$
The linear metric equation yields the displayed formula and $A_j'=-wf_j'$. Their consistency is exactly $(wf_j')'=j^2w'f_j/r$. Define $E=-\operatorname{sym}((DY_2)^TDY_3)$, with $\operatorname{sym}M=(M+M^T)/2$ and the material derivatives in the Euclidean orthonormal polar frame. Denote its frequency-one components by $E_{rr}^{(1)}=P\cos\theta$, $E_{r\theta}^{(1)}=Q\sin\theta$ and $E_{\theta\theta}^{(1)}=T\cos\theta$. This tensor is computed from the first variations alone. The mixed derivative of a radial target has zero frequency-one component.

Let the corresponding mixed variation of world position be $a\cos\theta\,e_r+b\sin\theta\,e_\theta+h\cos\theta\,e_z$ in this sector, with no factorial in the mixed derivative. Differentiating the three metric components gives
$$
 a'+wh'=P,\qquad a+b=rT,\qquad b'=2Q+T+wh/r.
$$
In particular $(h/r)'=(P+2Q-rT')/(rw)$. With $P,Q,T$ vanishing at the ends and outer pose fixed, the inner plate has a linear height $\tau r\cos\theta$ and horizontal displacement $c\,e_x$ in this mixed derivative. Its two coefficients are
$$
\tau=-\int_{r_-}^{r_+}\!\frac{P+2Q-rT'}{rw}\,dr,\qquad
c=\int_{r_-}^{r_+}\!\left[2Q+T-\frac{u(r)-u(r_-)}{rw}(P+2Q-rT')\right]dr .
$$
Integrate $(h/r)'$ from the fixed exterior and then integrate $b'$, using $b(r_-)=-c$. Absolute integrability of the quotients suffices. Otherwise use limits on truncated intervals from the original differential identities when justified by the actual end data. A horizontal inner port requires $\tau=0$. Allowing the inner planar face to tilt makes its relative axis another physical pose variable. Proving existence of a true asymmetric nonlinear donor, a nonzero coefficient for its actual matched profiles and sufficient finite amplitude and reach are three further requirements.

## A quantitative bound on an eccentric horizontal port

For a genuine donor with both plates horizontal let $P_0$ denote the normalized planar development, equal to $x$ outside radius $r_+$ and to $R_\gamma x+c_0$ inside radius $r_-$. The circular mean of $P_0-x$ is $c_0$ on the inside and zero on the outside. Cauchy–Schwarz with radial weight $r$ and the trace of the pullback metric give
$$
\frac{2\pi|c_0|^2}{\log(r_+/r_-)}\le\int |D(P_0-x)|_F^2
=\int (|Du|^2-|Dz|^2).
$$
At angular phase $\phi$ the compensated displacement of this horizontal plate is $(R_{-\phi}-I)c_0$, since $R_\gamma$ commutes with a planar rotation. This concerns the material displacement of this plate. The entire installed closed body still needs both signed material comparisons, unmarked image motion and its own uniform tube.

## Exact cancellation of the horizontal products

Write $a=A_2$ and $b=A_3$ for the two radial coefficients of the first-order horizontal fields. Their equations give $a''=(w'/w)(a'+3a/r)$ and $b''=(w'/w)(b'+8b/r)$. For the contribution from the horizontal dot products alone, angular projection of the two polar derivatives gives
$$
P_h=-7a'b'/12,\quad 2Q_h=(4a'b/3-3ab'/4)/r,\quad T_h=-2ab/r^2.
$$
For $S=(-4a'b/3+3ab'/4)/(rw)+2ab/(r^2w)$, differentiation using the two preceding equations yields
$$
(P_h+2Q_h-rT_h')/(rw)=S',\qquad 2Q_h+T_h=-wS .
$$
Thus this entire contribution to $(\tau,c)$ on a truncated interval $[a_0,b_0]$ is $(S(a_0)-S(b_0),-[u(b_0)-u(a_0)]S(b_0))$. On true flat ends $S$ tends to zero if $f_j,f'_j$ are bounded: both $A_j$ and $A'_j$ are $w$ times bounded factors. The only surviving terms come from the vertical products:
$$
 P_v=-f'_2 f'_3/2,\qquad 2Q_v=(3f'_2f_3-2f_2 f'_3)/(2r),\qquad T_v=-3f_2 f_3/r^2 .
$$
Consequently replacing $w$ by $\lambda w$ at the radial **linearized reference** gives $\tau(\lambda)=\tau(1)/\lambda$ and $c(\lambda)=c(1)$ for these normalized height variations. These identities give coefficients of a possible two-parameter branch. They do not grant an interval of nonlinear amplitudes.

## A lever limit independent of the size of the attached rigid cap

For a genuine inclined inner plate with unit normal $n$ at angle $\alpha\le\pi/2$ to the outer axis $e$, let $b_0$ be its center and $c_0$ the horizontal component of $b_0$ relative to the axis. Under the compensated angular phase $\phi$ the relative rigid rotation is $R_e(-\phi)R_n(\phi)$. Its quaternion has scalar part $1-2\sin^2(\phi/2)\sin^2(\alpha/2)\ge0$. Its angle $\delta$ therefore satisfies $\sin(\delta/4)=|\sin(\phi/2)|\sin(\alpha/2)$. The center translates by a distance $2|c_0\sin(\phi/2)|$. Choose as a comparison rigid motion the half-angle rotation about $b_0$ followed by half the center translation. Every inner and outer rigid material point lies within initial diameter $D$ of $b_0$, since this center is in the convex hull of its joining circle. If $\eta_\phi$ bounds the actual compensated material displacement on the active annulus, then
$$
 \frac{\delta_{\mathrm{mat}}(\phi)}D\le
 \frac{\eta_\phi}D+
 |\sin(\phi/2)|\left[\frac{|c_0|}D+2\sin(\alpha/2)\right].
$$
This upper bound uses one actual ambient rigid comparison. It applies with an arbitrarily large rigid cap. In the limit of negligible relative eccentricity and active-annulus displacement, a relative tilt of at least $2\arcsin(0.15)$ is necessary for the required material ratio.

## A central model with a spectral gap at every other integer frequency

There is also a central profile with the two desired kernels, an irrational travel angle and a uniform spectral gap on their complement in **all** positive integer sectors. This concerns the whole-line central operator. The finite-radius flat tails and the nonlinear inversion remain separate.

Set $B=a^2=18/5$ and take $N=25k^2$ for a sufficiently large positive integer $k$. Let $A_N=\sqrt{49/25+1/N}=\sqrt{49k^2+1}/(5k)$. The square lies strictly between successive integer squares after multiplication by $25k^2$, so $A_N$ is irrational. The unperturbed operator is
$$
H_{j,N}=-\partial_X^2+B+j^2(X^2-A_N).
$$
Place the three independent bumps used above in one compact interval in $X>2$, strictly outside the two turning points. The three-by-three derivative at $A=7/5$ is invertible there by the same analytic independence. With $A_N-7/5=O(1/N)$, the smooth implicit function theorem gives a potential perturbation $v_N$ with every fixed smooth norm $O(1/N)$, supported on these bumps, such that the three specified eigenvalues of $H_{j,N}-j^2v_N$ are $0,0,1/N$. The turning interval is unchanged and its travel angle is $\pi A_N/2$. A quadratic irrational has the required Diophantine lower bound. The radius solves $r''=2ar'-(A_N-X^2+v_N)r$. Before the supported perturbation it is the positive increasing radius of Lemma 4.5, since $B-A_N>0$. On $X>2$ the coefficient $X^2-A_N-v_N$ is positive. Its solution preserves $r,r'>0$ thereafter.

Here is the all-frequency check. For $j\le N^{1/4}$, the min-max change from the rational central model, including both $A_N-7/5$ and $v_N$, is at most $Cj^2/N$. For sufficiently large $N$ every previously nonzero energy remains separated from zero. The three previously zero energies were set individually.

For $j>N^{1/4}$, the unperturbed energy $e=j(2m+1)+B-j^2A_N$ cannot vanish. For $|e|\le1$, the nonzero rational number $(j(2m+1)+B)^2-j^4A_N^2$ has denominator dividing $25N$. Dividing by the positive sum of its two square roots gives $|e|\ge c/(Nj^2)$, with an absolute $c>0$ here. To control the entire path $H_{j,N}-t j^2v_N$, take a smooth bounded nonnegative function $d$ which is zero up to a point strictly to the right of the right turning point, positive on the bump interval, and constant after it. Choose its increasing part in the fixed forbidden region and $|d'|$ small enough that $X^2-A_N-tv_N-(d')^2$ has a fixed positive lower bound there. For a normalized eigenfunction with $|e(t)|\le1$, the exact integration-by-parts identity is
$$
0=\int |(e^{jd}\psi)'|^2+
\int [B+j^2(X^2-A_N-tv_N)-e(t)-j^2(d')^2]e^{2jd}|\psi|^2 .
$$
The negative contribution is bounded by $Cj^2$ where $d=0$. On the bump interval this proves $\int |\psi|^2\le C e^{-c_1j}$. The eigenvalue derivative along the path has absolute value at most $Cj^2e^{-c_1j}/N$. This is smaller than half $c/(Nj^2)$ for all $j>N^{1/4}$ once $N$ is large. A branch starting outside $[-1,1]$ also cannot reach zero because it must travel from an endpoint of that interval with the same derivative bound.

Finally, for each fixed chosen $N$ the unperturbed large-$j$ gap is uniform. The number $A_N^2 j^2-(2m+1)^2$ belongs to $(25N)^{-1}\mathbb Z$. If a sequence of energies tended to zero with $j\to\infty$, it would converge instead to $2A_N B$, by writing $2m+1=jA_N+(e-B)/j$. The limiting number is irrational, at positive distance from this fixed lattice. The exponentially small large-$j$ perturbation preserves the uniform gap. The finitely many remaining sectors have discrete simple spectra, including the selected $1/N$ at frequency eighteen. Removing the two specified zero eigenfunctions therefore leaves a bounded inverse in the direct sum of the positive integer angular sectors of the central line model.

## Matching two actual smooth flat tails at once

There exists a smooth radial profile on a finite annulus which carries both nonzero linear height modes, each extending flatly across both ends. The conclusion here concerns the linearized height equation. This construction can require a large ratio of outer to inner radius.

Use the central line just constructed and its two zero eigenfunctions. Outside the compact perturbations the scalar oscillator equation has the decaying Gaussian solution times a power with an asymptotic expansion. In particular $\psi'_j/\psi_j=-jX+O(1/X)$ at either end. This follows, for example, from the decaying parabolic-cylinder solution. The positive increasing radius has $r_X/r=|X|+O(1)$ by the oscillator radius asymptotics. Thus the radial logarithmic slopes of $f_j=P^{-1/2}\psi_j$ tend to $+j$ at the left and $-j$ at the right. Also $\kappa=(\log w)_{\log r}= -\rho(r/r_X)^2\to1$. The radius beyond a right-supported perturbation retains its growing solution at positive infinity, since $r,r'>0$ there.

Write $y=\log r$, $k_j=f_{j,y}/f_j$ on a nonvanishing segment. Its exact equation is
$$
k'_j=j^2\kappa-k_j^2-(\kappa-1)k_j.
$$
For $\kappa=1$ the constant solution is $k_j=\sigma j$, $\sigma\in\{-1,1\}$. In a unit interval the derivative of its outgoing slope with respect to a control increment $v(y)$ is
$$
(j^2-\sigma j)\int e^{-2\sigma j(y_{\rm out}-y)}v(y)\,dy .
$$
Reverse integration has the same nondegeneracy. For $j=2,3$ two narrow smooth bumps at different points give an invertible two-by-two matrix. Therefore, from any sufficiently close pair of incoming slopes, an arbitrarily small smooth control supported away from both ends sends the outgoing slopes **exactly** to $(2\sigma,3\sigma)$, with $\kappa>0$ and $\kappa=1$ on end collars. At either sufficiently distant cut of the central model first interpolate the actual $\kappa$ to $1$ with a smooth cutoff in a unit $y$ interval. Its uniform closeness to $1$ and ordinary differential equation dependence keep both slopes close enough to apply this two-control correction. This step preserves both modes of the retained central interval.

At each other end take one of Hu's smooth accumulating tails, sufficiently deep for **both fixed frequencies**. Lemmas 5.3 and 5.6 give the endpoint-flat natural solution at each frequency: their deep estimates use the fixed positive $\Lambda=j^2(j^2-1)$ and the mass and resistance inequalities. All that is needed here is existence and flatness for these two frequencies. Across any remaining finite smooth segments extend both solutions by the ordinary differential equation. Continue into a common auxiliary cone. There the two solutions are $A_jr^j+B_jr^{-j}$. On the right tail the coefficient $B_j$ must be nonzero to approach $-j$ towards smaller radius. On the left tail one needs $A_j\ne0$ to approach $+j$ towards larger radius. If a desired coefficient vanishes, that solution on the cone is exactly the opposite power. A small smooth bump of one sign in $\kappa$ changes its outgoing slope to first order by the displayed nonzero derivative. Use one sufficiently small bump to remove every vanishing coefficient and preserve the others by continuity. A zero at a finite interface causes no problem since the pair of position and flux is regular there; slope coordinates are used only on later nonvanishing cone segments. Extend the cone sufficiently far to make both slopes as close to the desired powers as required, and apply the two-control correction on this side too.

The central and tail connectors now end with $w$ proportional to $r$ and both solutions equal to nonzero multiples of the respective matching powers on open intervals. A change of radius scale, a positive amplitude scale for $w$, and independent normalizations of the two homogeneous solutions glue all three functions across both open interfaces. This is the assembly in Hu §6.2 with simultaneous controls. Only positive-buffer intervals were used, so no new negative-component travel angles were introduced.

The two radial profile borders can also be chosen on one of these common pure-power segments. Integrating by parts at a compactly supported variation $\omega$ of $w$ gives
$$
\int f_j L'_j[\omega]f_j\,dr=
\int\omega\left[-(f'_j)^2+j^2(f_j^2/r)'\right]dr.
$$
For $f_j=c_jr^{\sigma j}$ the two weights are $2j^2(\sigma j-1)c_j^2r^{2\sigma j-2}$. Their powers are distinct and both constants are nonzero. Two supported bumps give two independent scalar border entries. This does not assert a tame inverse in all odd sectors of the assembled annulus, a nonzero mixed pose on these actual tails, a nonlinear branch, or a favorable closed-body thickness ratio.

For a different geometric option restricted to $|X|\le T<\sqrt A$, the radius need not use the whole-line branch. Its logarithmic derivative $q=r_X/r$ solves $q'=2aq+X^2-A-q^2$. Backward integration preserves $[a-\sqrt{a^2-A+T^2},a-\sqrt{a^2-A}]$: at the lower and upper endpoints the forward derivatives are respectively $X^2-T^2$ and $X^2$. Both bounds are positive. For $A=7/5$, $a^2=18/5$ and $T=1$, one obtains $r(1)/r(-1)<2.30$. The preceding large-cut matching result does not establish two matched tails on this smaller radius window.

## The radial inverse on the assembled annulus in every angular sector from two upwards

The previous construction may be made with Hu's single-frequency excluded-line choices imposed for **all integers** $j\ge2$. On the reflection-even space there is then a radial-reference inverse with exactly two frequency borders and the cell-to-cell weighted estimates of Hu §6.9 in these sectors. Here are the replacements in the assembly proof.

1. On the central line use the perturbed two-kernel operator above. Write $\upsilon=r_X/r$ and let $W_X=(1+X^2)^{1/2}$. The oscillator asymptotics give $\upsilon\le C W_X$, also on the finite modified interval by positivity of $r$. For the central Schrödinger operator $H_j$, temporarily add the orthogonal kernel projector at $j=2,3$. Denote this invertible self-adjoint operator by $\widehat H_j$. Its uniform gap was proved above. Choosing $c_0$ large gives $P_j=\widehat H_j+c_0j^2 I\ge c_1j^2 W_X^2$ as quadratic forms, as the remaining potential perturbation is bounded times $j^2$. Consequently $\|W_XP_j^{-1/2}\|\le C/j$. The spectral theorem gives $\|P_j^{1/2}\widehat H_j^{-1}P_j^{1/2}\|\le1+c_0j^2\|\widehat H_j^{-1}\|$. Multiplying gives the required **doubly weighted** estimate $\|\upsilon\widehat H_j^{-1}\upsilon\|\le C$, then subtract each Gaussian-decaying eigenprojection to obtain the reduced inverse. To use compact borders for cutting, choose independently in each resonant sector a compact smooth test with nonzero inner product with its kernel. The symmetric block $(H_j,g_j;g_j^*,0)$ is invertible by the elementary kernel projection formula. Its dual-weight bounds follow from the reduced estimate and the finite weighted norms of the chosen test and zero eigenfunction. There is only one scalar in each affected Fourier block.
2. At a cut outside the fixed central perturbation the potential is exactly $B+j^2(X^2-A_N)$. For $|X_0|$ large, an inward segment of length $|X_0|/4$ and the whole exterior have the positive barrier of Lemma 6.2 with $m\asymp j|X_0|$; both end layers have $V=O(m^2)$. Any compact border is away from these cuts. The small error condition follows by taking $\Sigma\asymp j X_0^2$ small relative to $m|X_0|/4$ and then $|X_0|$ large. This also permits the two-power connector construction above. Any preliminary modifications on the finite cone side are made beyond the cut buffers and have $\inf (rw'/w)>0$, so the gap form in (6.8) is uniformly coercive in $j$. The finite connectors can be long. The lower bound on their logarithmic slope and the positive boundary form, rather than a bound on their length, enter the Poisson estimate following (6.8).
3. Hu's Morse-cell spectral gap (Lemma 4.7) is already stated for every integer $j\ge2$. The natural-line and outer right-inverse estimates of §5.4 use $j^2(j^2-1)>0$ and the same lower-band threshold; these hold unchanged for odd $j\ge3$. Define each selection band by the same endpoints as (5.28), taking all integers. Its cardinality is still at most $j_n$, exactly the upper bound used in Lemma 5.9, which sums $C\,\#\mathrm{Band}_n\,\delta_n$ and then uses compactness for the infinitely many amplitude ratios. Thus all sectors can be excluded from the bad comparison angles at once. Preserve the actual first join and its incoming positive head before introducing the compact cone connectors to the central model, exactly as in §6.2.
4. The Dirichlet inverses, Poisson maps and the two-by-two outer matching system (6.26) are calculated separately at each $j$. The only changes to Lemmas 6.2–6.9 are the doubly weighted central estimate, one temporary scalar border at either of two frequencies, and the band count just checked. Each affected *individual* inner block has the same rank-one border with zero boundary scalar test as in the source. The bounds are uniform after allowing the larger of two finite constants. The inner matching $D_h+T_hS^{-1}T_h^*$, outer exclusion, block weights and graph-domain closure are unchanged. In particular, on the orthogonal complements of the two actual flat height modes the unbordered equations are invertible; at either exceptional frequency another zero would contradict the corresponding temporary bordered inverse. The cross-cell weighted bound is the one in §6.9, with any $\gamma$ in a fixed compact subinterval of $(0,1)$ and the stated coefficient allowances.
5. Replace the temporary radial tests by the two compact radial profile variations constructed on the pure-power connector. Pairing the two equations with their actual kernel heights gives the invertible two-by-two border matrix computed above. Solve it first, apply the reduced inverses to the orthogonal remainders and add the unique kernel multiples prescribed by the two scalar rows. The radial tests and their pairings are smooth, with output tests supported in a single finite positive connector. Kernel multiples decay on the tails by Lemma 5.6. Thus this finite-dimensional change retains the weighted inverse and its block bounds, as in (6.38). For a mixed ray the two kernel amplitudes must both be nonzero; they only rescale the two rows of the parameter matrix.

The zero and first harmonics have different boundary data. Use the scalar mean condition in Hu §6.8 and the free inner tilt, compact curvature border and explicit inverse in [the first-harmonic result](R940-the-three-curvature-moments-of-a-plane-projection-remove-the-flat-port-borders-and-the-radial-tilt-has-an-explicit-inverse.md). In this way every *radial* Fourier block has an inverse with its prescribed gauges. Uniform control at nearby **nonradial** iterates, especially the compact buffer coupling to the new tilt and the two-profile-border parameter choice, is an additional nonlinear assertion. The long-cut annulus in this result also has no established macroscopic performance. [Hu, §§4.5–6.9](https://hexagonmath.org/pdf/2611.00534v1).

## A nonzero mixed tilt on an actual finite annulus with two flat ends

For some of the full, smoothly assembled annuli above, the mixed rigid-pose coefficients of their two fixed radial kernels satisfy $\tau\ne0$ and $c\ne0$. These are the mixed Taylor coefficients forced on any normalized nonlinear construction with those first variations. They are computed here on the actual finite annulus. They do not assert the existence or size of a finite-amplitude bend.

Start with $\lambda=1$ and the central normalization of root run `48289742128`, job `148253753123`, artifact `16275193379`, commit `1e2c405f`. That directed full-line integration encloses $\tau$ in $[0.10654745669360881,0.10654745669361185]$ and $c$ in $[0.23368534106579242,0.23368534106579247]$. It includes both infinite tails of the oscillator. They are different from the accumulating flat tails of a finite-radius annulus.

First perform the three supported, small potential changes in the central line that give the two exact kernels and an all-sector spectral gap. As $N\to\infty$ the normalization of the radius can be chosen continuously from the stated one. Normalize the two simple decaying modes continuously, with the same sign and magnitude as the original $f_2,f_3$ at the limit (use a nonzero value or derivative at a fixed point). On compact intervals the radii and modes with all fixed derivative orders converge by ordinary differential equation dependence. Outside the fixed support the equations have exact quadratic potentials. Their decaying Gaussian solutions and derivatives have bounds by a fixed polynomial times $e^{-jX^2/2}$. These bounds are uniform for parameters in a sufficiently small compact neighborhood: equivalently use their parabolic-cylinder asymptotics, whose powers vary in a bounded interval. The radius is $e^{aX}$ times the decaying Gaussian solution of the unit-frequency equation on the left, times a power of $|X|$ between fixed bounds; on the right its growing Gaussian coefficient is bounded away from zero by continuity of the nonzero unperturbed coefficient. Its first derivative is comparable to $|X|r$ in both tails. Take $w=e^{-2aX}r_X$. Thus the full-line integrals of the vertical terms of $\tau,c$ converge continuously: in every fixed scaled annulus around $X=\pm T$ the factors estimated below decay by a Gaussian; extra powers of $T$ from derivatives remain integrable. Equivalently, substitution $dr=r_XdX$ in the vertical formulas bounds their tails by the same Gaussian times a fixed polynomial. The central inner height is normalized at $X=-\infty$. For all sufficiently large fixed $N$ both coefficients have the original positive signs. Fix such an $N$.

Now fix the two flat tail templates in the preceding matching construction, including their finite positive connector up to an exact pure-power interval. They can be normalized to radius and slope one at their eventual attachment point and to unit modal values there. Their mixed vertical integral constants are finite. Indeed smoothness on the finite part suffices, and in an accumulating cell each of the two decaying modes and its required derivatives is $O(H_n^\gamma E_n^{C})$ for fixed $\gamma>0$, while inverse slope and fixed geometric factors cost only $E_n^C$. This also gives absolute convergence with a bounded primitive of $w$.

Cut the central model at $X=\pm T$ with $T$ large. Let $R=r(\pm T)$, $W=w(R)$ and $A_j=f_j(R)$. From either cut to the common power interval the additional control and interpolation occupy bounded intervals in $\log(r/R)$. The normalized central slope $w/W$ stays above and below fixed positive constants there. The joining controls have uniformly bounded derivatives through the orders needed in $P,Q,T'$, because their data converge to the constant-slope solutions and the two-control derivative is invertible. The outer flat template then scales in radius by a factor comparable to $R$, in slope by a factor comparable to $W$ and in its two modes by factors bounded by $C|A_j|$. The matching modulation does not place any oriented sign assumption on these factors.

For radius $r=R\xi$, slope $w=W\widehat w$, and modes $f_j=A_j\widehat f_j$, the three vertical tensor coefficients $P_v,Q_v,T_v$ scale by $A_2A_3/R^2$. Thus on the full replacement at either end,
$$
|\tau_{\rm end}|\le C\frac{|A_2 A_3|}{R^2 W},\qquad
\left|\int (2Q_v+T_v)\,dr\right|\le C\frac{|A_2 A_3|}{R}.
$$
The integral with the local primitive of $w$ multiplying the tilt integrand has the second bound as well, since the local height ranges over $O(RW)$. All these bounds can be taken for integrals of absolute values. The horizontal terms of the global $\tau,c$ cancel by the exact primitive above because the *physical* endpoints are flat.

At the left cut $R=e^{-aT-T^2/2}$, $W=e^{aT-T^2/2}$ and $|A_2A_3|\le e^{-2aT-5T^2/2}$ up to powers of $1+T$ (two-sided power bounds for $R,W$). The end tilt therefore goes to zero at least as a polynomial times $e^{-aT-T^2}$, and the local translation integral also tends to zero. The height of the replacement at this end and the omitted central-line initial height are each bounded by a polynomial times $e^{-T^2}$. Changing that height origin changes the remaining translation by at most the origin difference times the absolute tilt integral, which stays bounded. At the right cut, $R=e^{aT+T^2/2},\ W=e^{-aT+T^2/2},\ |A_2A_3|\le e^{2aT-5T^2/2}$ up to powers. The central height reached there is bounded by $RW$ times a polynomial, directly from $u_X=e^{-2aX}r_X^2$. Hence even this full accumulated height times the right end tilt tends to zero. The two actual finite-annulus coefficients converge to the two already nonzero central-line coefficients. Taking a sufficiently large finite cut gives the assertion.

This argument uses long positive connectors and possibly a large ratio of actual end radii. The short central window with $r(T)/r(-T)<2.30$ has different matching and entirely different integral data. The present limit gives no diameter or reach allowance for a large motion in that short window.
