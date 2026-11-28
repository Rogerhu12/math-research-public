# R806. The spindle reaches the far waist mouth, where one fixed grip point already prevents closure

**Proved.** Use the initial R796 metric, its exact left spindle disk and collar, the prescribed moving left head frame, and the material phase law $\lambda(t)=1+(\Lambda-1)\sin^2t$ for $0\le t\le\pi/2$. For $1\le\Lambda\le1+\exp(-10^{12})$ the full periodic R800 solution continues exactly across the *entire* adjoining pre-bent waist of length $1.4$. This produces both fundamental forms and the position, frame and material two-jet at the **right** waist mouth. It uses the same left Cauchy datum throughout. At $\Lambda>1$ the original cap has its noncoplanar spindle witness. The larger R800 bound $2^{-51}$ holds on its original left domain. The present entire-waist argument establishes the smaller interval just given.

At $t=\pi/2$, for all sufficiently small positive $\Lambda-1$, this outgoing trace and just **one** prescribed R796 right grip point are separated by more than $.700$ in one world coordinate. Their true material meridian has length less than $.684$. Every differentiable completion joining them therefore has relative metric operator error greater than $.045$ somewhere on the right flare. This conclusion allows arbitrary changes in the right flare, the rounded end and both sides of its cap attachment. In particular matching the rigid right head is impossible for this trace. A different closed fit can alter the prescribed left data or cease to follow the exact continuation. Run 62's fitted fields have their own full metric, signed chord and closure costs.

## The incoming strip on the actual left waist mouth

We use the nonlinear estimate and reconstruction in [R800](R800-noncircular-spindle-through-complete-roll-sleeve-and-flare.md). In its local outward head frame the initial immersion is $(r\cos\theta,H,r\sin\theta)$, $g=r^2d\theta^2+Edy^2$, $B=rH_y/\sqrt E<0$, $w=D_b/B$ and $L,M,N$ are the entries of the new second form. On the real entrance circle $r_*\in(.323,.327)$. To carry a wider angular strip to the waist, we first bound the actual cap data at $|\operatorname{Im}\theta|\le4.09$. Put $\tau=\lambda-1$, $T=(r_*/10)^2\sin^2\theta$. Here $|\sin\theta|,|\cos\theta|<30$ and $|T|<.963$. For $|\tau|\le10^{-4}$ the holomorphic square root in
$$
 j=(1+\tau)\left(1-\frac{(2\tau+\tau^2)T}{1-T}\right)^{-1/2}
$$
uses the branch equal to one at the origin. The absolute binomial series gives $|j-1|,|1/j-1|<100|\tau|$ for $\tau\ne0$. R800's exact rim formulas give
$$
 L-B=B\frac{(j-1)\cos^2\theta+(1/j-1)(1-r_*^2/100)\sin^2\theta}{1-T},
 \qquad M=B\frac{(j-1/j)\sin\theta\cos\theta}{r_*(1-T)}.
$$
Use $|B|\le1$, $a_1=\sqrt{|w|+.01^2}\ge.01$ and shift Fourier contours by $4.09$. Summing at width $4.07$ costs less than $101$ per bounded component. Thus the vector Wiener norm of $(L-B,M/a_1)$ at the actual rim is at most $10^{13}|\tau|$.

The middle constant-speed part of the true roll spends less than $1.54$ of angular width. In R800's estimate its integral is bounded by
$$
 \sqrt{(1+.102\cdot.105).105/.323}\int_0^{\pi/2}(\sin x)^{-1/2}dx .
$$
Here $\sin x\ge x(1-x^2/6)$ and $(1-v)^{-1/2}\le1+.8v$ for $0\le v\le\pi^2/24$. The latter follows by convexity and the endpoint bound. The integral is at most $2\sqrt{\pi/2}+(.8/15)(\pi/2)^{5/2}<2.68$. The two true soft end pieces together spend less than $.061$, the sleeve has $w=0$, and the full narrowing flare spends less than $1.055$ by R800. Thus on the full incoming meridian of length $Y<1.02$ take
$$
 \sigma(y)=4.07-\int_0^y(\sqrt{w_+}+.02)\,dv .
$$
At its outgoing waist mouth $\sigma>4.07-1.54-.061-1.055-.0204>1.39$. R800's first, absolute nonlinear estimate applies at this width. Its proof bounds the diagonal Fourier derivative cost by $\sqrt{w_+}+.01$, the additional derivative coefficient by $10^9\mathcal N$ and the other terms by $10^{11}\mathcal N$ while $\mathcal N\le10^{-12}$. The remaining $.01$ derivative margin suffices. The entrance bound times $\exp(10^{11}Y)$ closes the bootstrap for $|\tau|\le\exp(-10^{12})$. This gives the actual full-end Fourier datum at width $1.39$, with norm below $\exp(-8\cdot10^{11})$. Uniqueness on a smaller strip identifies it with R800's solution. Both estimates concern the same left cap and material positions.

## Nonlinear propagation on the complete nonaxisymmetric metric of the waist

Write $r=.11$, $S=1.4$, $s\in[0,S]$. At zero phase the unit axial tangent and in-plane radial basis are $E_0=(\sin\psi,\cos\psi,0)$ and $T_0=(\cos\psi,-\sin\psi,0)$, where $\psi=.1(1-q(s/S))$ and $q$ is the actual R767 rounded clock. Take the outward radial normal. The R791/R793 metric and its reference second form in $(\theta,s)$ coordinates are
$$
 g=r^2d\theta^2+W^2ds^2,\qquad W=1-r\kappa\cos\theta,
 \qquad B=-r,\quad M_b=0,\quad D_b=\kappa W\cos\theta,
 \qquad \kappa=\psi'.
$$
Indeed $F^0=C+r(\cos\theta\,T_0+\sin\theta\,e_z)$ gives $F^0_s=W E_0$. The clock is monotone with $|\kappa|<.077$, $|\kappa'|<2$ and $\int_0^S|\kappa|ds=.1$. The derivative bounds follow from $q'\le1/(1-.06)$ and $|q''|\le(15/8)/(.06(1-.06))$. At the incoming junction $W=1$ and the reference meridional tangent and all two-jets coincide with the outgoing flare data. The material $s$ increases in the same direction as the preceding $y$.

Set $h=W_\theta/W$, $b=-WW_\theta/r^2$, $c=W_s/W$. Direct Codazzi subtraction, with $\ell=L-B$ and $w=D_b/B$, gives
$$
 \ell_s=M_\theta+hM,\qquad
 M_s=(N-D_b)_\theta+b\ell+cM-h(N-D_b),\qquad
 N-D_b=-w\ell+\frac{M^2+w\ell^2}{B+\ell}.
$$
For example the nonzero connection coefficients are $\Gamma^s_{s\theta}=h$, $\Gamma^\theta_{ss}=b$, $\Gamma^s_{ss}=c$. These are the original central Gauss–Codazzi equations in covariant variables. All signs and zeros of Gaussian curvature are retained.

The principal scalar coefficient has only two nonconstant Fourier harmonics,
$$
 w=-\frac{\kappa}{r}\cos\theta+\kappa^2\cos^2\theta .
$$
For scalar Fourier series write $\|f\|_\sigma=\sum_k e^{\sigma|k|}|f_k|$ and $\|f\|_{\sigma,1}=\sum_k |k|e^{\sigma|k|}|f_k|$. In the term $w\partial_\theta f$, each input frequency $|k|\ge2$ shifts without crossing to the other sign. After weighting and summing the two shifts, the coefficient cost per unit $|k|$ is at most
$$
 H=|\kappa|\cosh(\sigma)/r+\kappa^2\cosh^2(\sigma).
$$
The cosine costs $(e^\sigma+e^{-\sigma})/2$, and the squared cosine costs $(2+e^{2\sigma}+e^{-2\sigma})/4$. The zero input contributes nothing, and the two $|k|=1$ inputs can instead be bounded by $\|w\|_\sigma\|f\|_\sigma$. This distinction preserves enough angular width for the full $1.4$ length.

Choose $d=.004$, $a=(H+d^2)^{1/2}$ and use variables $(\ell,m)=(\ell,M/a)$. Let $\sigma(0)=1.39$ and $\sigma'=-(a+.005)$. This scalar clock uses only the reference geometry. The derivative part becomes $(a m_\theta,-(w/a)\ell_\theta)$. In the sum of the two scalar Wiener norms its high-frequency cost is at most $a$, since $H/a\le a$. The low-frequency remainder costs at most $\|w\|_\sigma/a$ times the undifferentiated norm.

The width stays above $.01$ throughout. While $\sigma\in[0,1.39]$,
$$
 \frac{a+.005}{\sqrt{\cosh\sigma}}
 \le 1.010\sqrt{|\kappa|/r}+.009.
$$
Indeed $\sqrt{1+r|\kappa|\cosh1.39}<1.010$. Cauchy–Schwarz gives an integrated right-hand side at most $1.010\sqrt{1.4(.1)/.11}+.009(1.4)<1.153$. But $\cosh x\le\exp(x^2/2)$ gives
$$
 \int_0^{1.39}\frac{dx}{\sqrt{\cosh x}}
 \ge 1.39-1.39^3/12>1.166 .
$$
The width integral below the final width must therefore exceed $.013$. Its integrand is at most one.

For completeness write $P=\|\ell\|_\sigma+\|m\|_\sigma$ and let $P_1$ denote the corresponding derivative sum. While $P\le10^{-12}$,
$$
 D^+P\le(-.005+10^6P)P_1+10^8P .
$$
Here are bounds for all terms of this estimate. On the indicated widths $\|1-W\|_\sigma<.035$, $\|W^{-1}\|_\sigma<1.04$, and $\|w\|_\sigma,\|w_\theta\|_\sigma<4$. The connection coefficients $h,b,c$ have norms below $4$ by their formulas. Also $.004\le a<1.3$, and $|a'/a|<2\cdot10^6$ almost everywhere by differentiating $H$ using $|\kappa'|<2$ and $|\sigma'|<1.31$. The reciprocal of $B+\ell$ has norm below $10$. In $a^{-1}\partial_\theta[(a^2m^2+w\ell^2)/(B+\ell)]$, differentiating the numerator puts at most $2(a^2+4)P$ on the unknown derivatives, and differentiating the reciprocal puts at most $100(a^2+4)P^2$ before division by $a$. In the first bound the numerator derivative is multiplied by a reciprocal of norm at most $10$. The derivative on $w$ contributes at most $4P^2$ before multiplication by $1/[a(B+\ell)]$. This bounds the added unknown-derivative coefficient by $10^6P$. The fixed low harmonics, $w_\theta\ell/a$, $a'/a$ and all the displayed undifferentiated terms fit within $10^8P$. Product estimates use ordinary weighted convolution. Every bound is independent of the Galerkin cutoff.

Changing from the incoming $M/a_1$ to $M/a$ at the joint costs a finite factor below $10^4$, using $.004\le a$ and R800's $a_1<32$. Consequently growth by $\exp(1.4\cdot10^8)$ still leaves the norm far below $10^{-12}$. Project the full equations onto successively larger finite Fourier systems. The same estimates hold since projection has norm one and commutes with angular differentiation. On a narrower positive strip all angular derivatives are uniformly bounded, and the equations give equicontinuity in $s$. Compactness and the uniform Fourier tails pass the nonlinear integral equations, including their finite clock joins, to the limit. For the difference of two solutions, the coefficients times the difference of their angular derivatives have the same principal bound and strict margin on a narrower strip. Differencing a nonlinear coefficient times the second solution's derivative contributes an undifferentiated difference, bounded by the strip gap. Gronwall gives uniqueness there; any other locally uniformly angular-analytic continuation agrees by this argument in short overlapping $s$ intervals. The finite systems are holomorphic in the entrance parameter. Compactness and uniqueness give continuous dependence with all angular derivatives, and holomorphic dependence in the interior of the parameter disk.

Integrate Gauss–Weingarten from the actual R800 world position and frame. Gauss and both Codazzi equations give compatibility. At $s=0$ the entire position and frame are periodic. Uniqueness of their meridional evolution hence makes both periodic throughout, including $s=S$. The first fundamental form is $g$. Continuous second-form and connection traces at the two waist mouths give the one-sided ambient two-jets there and matching $C^2$ at the incoming mouth. At $\tau=0$ this is the reference waist under the same single rigid placement as the incoming head. After that placement is removed, the complete map converges in $C^2$ to the initial reference as $\tau\to0$, uniformly in the compact phase interval. In particular the map is an embedded disk-with-extended-collar for sufficiently small positive amplitude. R796's *initial* whole-shell two normal-ball inequalities of radius $.100$ hold on its restriction to this entire enlarged patch. Compact $C^2$ stability of the ordered normal-chord ratio, using the directional diagonal limit as in R800, gives both inequalities at radius $.098$ for every ordered pair in this enlarged patch on a possibly reduced positive amplitude interval. This includes cap-to-far-waist pairs. The right flare and the opposite disk still lie outside this statement.

## The actual right grip chord and the complete missing right match

Let $S=1.4$, $f=.55$, $s_-= -.85$ and $s_+=S+f=1.95$. Fix $t=\pi/2$. In the R796/R793 world frame the actual grip point $G$ at $\theta=\pi/2,b=0$ on the right rounded end has coordinates $(0,s_+,.43)$. It is in the fixed right grip on the positive-$z$ side. Let $P$ be the material point at the outgoing waist mouth $s=S,\theta=\pi/2$. Write first $P^*$ for its position when the entire reference patch follows the rigid left head placement at this phase and $\lambda=1$. Both radial contributions at $\theta=\pi/2$ point along $z$ and have zero world $y$-component.

Let $\psi_0(s)$ and $\psi_t(s)$ be the actual baseline and moving spine angles. The rigid left head angle has increased by $.55$ at this phase. Since the moving reference spine is anchored at $s_+$, integration of its true axial tangents gives
$$
 G_y-P_y^* =
 \int_{s_-}^{S}\bigl[\cos\psi_t(s)-\cos(\psi_0(s)+.55)\bigr]ds
 +\int_S^{s_+}\cos\psi_t(s)\,ds .
$$
On the straight left sleeve the bracket vanishes. Everywhere on the left flare it is nonnegative. On the half of that flare nearest $s=0$, the quintic step $S_5(-s/f)\le1/2$, hence $\psi_t\le.1+.275(1+1/2)=.5125$ and $\psi_0+.55=.65$. The full central interval has $0\le\psi_0\le.1$ and $\psi_t=\psi_0+.275$. The function $\cos(x+.275)-\cos(x+.55)$ increases on $[0,.1]$. On the full right flare $0\le\psi_t\le.275$. Therefore
$$
 G_y-P_y^*\ \ge\ .275(\cos .5125-\cos .65)
       +1.4(\cos .275-\cos .55)+.55\cos .275>.701 .
$$
For example $\cos .5125>.868$, $\cos .65<.797$, $\cos .275>.962$ and $\cos .55<.853$ follow from the alternating cosine series. The strict margin and the proved uniform position convergence give $G_y-P_y>.700$ for all sufficiently small positive $\Lambda-1$. This involves the unrounded physical positions.

The material path $\theta=\pi/2$, $S\le s\le s_+$ on the *right* flare joins these very labels. Its initial spine is straight and its radius is $.11+.32S_5((s-S)/f)$, with $S_5(x)=10x^3-15x^4+6x^5$. Thus
$$
 L_g= f\int_0^1\sqrt{1+(.32/f)^2 S_5'(x)^2}\,dx
 \le f+\frac{.32^2}{2f}\int_0^1 900 x^4(1-x)^4\,dx
 =.55+\frac{.32^2}{2(.55)}\frac{10}{7}<.684 .
$$
If the largest relative metric operator error on this path is $e$, its ambient image has length at most $\sqrt{1+e}\,L_g$. Its endpoint separation is at least $G_y-P_y$. Hence $e>(.700/.684)^2-1>.045$. This excludes a $10^{-6}$ completion even if the rest of the right surface is arbitrarily flexible, provided this outgoing position and the prescribed grip point are retained. The obstruction also persists under independent world perturbations of those endpoints whose total norm is smaller than the strict chord margin over $\sqrt{1+10^{-6}}L_g$.

The complete remaining boundary conditions can be stated without a singular division at the flat cap. For a right completion $X$, use a meridional coordinate increasing from $s=S$ through its flare, right roll and $.006$ collar toward the center of its disk. At the waist it must match $(F,F_\theta,F_s,F_{\theta\theta},F_{\theta s},F_{ss})$ at every angle. Its metric and second form must give the same oriented frame and normal components there. On each annular right piece all three Gram equations are $|X_\theta|^2=r^2$, $X_\theta\cdot X_y=0$, $|X_y|^2=E$. The two-jets on each internal port agree in this common material orientation. The Gauss equation in nonsolved form $LN-M^2=K\det g$ remains meaningful at $L=0$ and at the flat right collar.

At radius $r_b=.43-d_b-.006$ let $D(x,z)$ denote the right cap in its material Cartesian disk, where $d_b$ is the original R791 roll loss. Set $e=(\cos\theta,\sin\theta)$ and $T=(-\sin\theta,\cos\theta)$. Evaluate $D$, its derivative $D'$ and its Hessian $D''$ at $r_b e$. The six required collar traces from the disk side, in the same order, are
$$
 \big(D,\ r_bD'T,\ -D'e,\
 r_b^2D''[T,T]-r_bD'e,\
 -D'T-r_bD''[e,T],\ D''[e,e]\big).
$$
Here the inward material radius has unit speed on the true terminal collar. These conditions include the actual positions and frame on the entire seam. The disk itself must satisfy $(D')^TD'=I$ on its entire Cartesian domain, with the center regular. A cap held rigid has its prescribed affine $D$ and $D''=0$; the same formulas permit nonrigid isometric disks. These exact right-side requirements and the fixed grip contain the shorter necessary meridian inequality proved above, which already fails for the propagated left trace. Completion of the README for a general closed flex with other free physical fields remains open.

The source for the hard data is R796's `r796_spindle_cap_complete_lever.py` (Git `4e99c05604c5e4ea24d87ee1732f00318abb0ab0`). The original complete spine and material clocks are `r793_prebent_transfer_and_shared_heads.py` (Git `af5a2b411210df92112ee3e01e3e8874722876fc`), `r791_prebent_lever_waist_two_jets.py` (Git `c2bd713970b9fd4aee9c37f6ce39b3a67019d10a`) and `r767_negative_track_profile.py` (Git `b907e29524214c2ff6e952691225905b8de034b0`). No finite return or floating-point resolution of the small amplitude is used here.
