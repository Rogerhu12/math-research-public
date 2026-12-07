# The reflected first interaction on two different physical rays

Use the same field, clock, two turning circles and locked parameters as [R535](../results/R535-the-analytic-physical-directional-phase-and-its-complete-hankel-tail.md). Normalize angular integrations to have mass one. Write $\Lambda_\pm=3(x\mp s)$ for the two increasing material labels and $U=\mathscr V-(5/36)(\pi/S)^2\csc^2(\pi s/S)$. For positive Fourier orders $m,n$, define
$$
 K_{mn}=\int_0^S\left\langle U(s,x)e^{i[m\Lambda_++n\Lambda_-]}\right\rangle_x\,ds .
$$
The bound also applies with the directions interchanged, either common sign, or terminal real phase translations. It is uniform in all retained rows and columns. Each entry here is integrated before taking the operator norm.

| $m,n\ge J$ | Norm on each of $\ell^2,\dot H^{1/2},\dot H^{-1/2}$ |
|---:|---:|
| $117000$ | $.002326$ |
| $131072$ | $2.022\,10^{-6}$ |
| $196608$ | $1.145\,10^{-20}$ |
| $262144$ | $6.627\,10^{-35}$ |

These entries have temporal frequency $3(m-n)$ and angular frequency $3(m+n)$. The equal-foot term with both sums is covered by R535. Temporal sums with angular differences and higher interactions enter other parts of the return. [Optical comparison](2026-12-07-e68bc6c3-R515-complete-optical-cosecant-reference.md) · [Arithmetic](2026-12-07-e68bc6c3-amplitude-distinct-foot-reflected-phase.py) · [Receipt](2026-12-07-e68bc6c3-amplitude-distinct-foot-reflected-phase-receipt.json)

## A single upper contour for both feet

Set $p=3\theta$, with $y$ its Möbius coordinate, and let $Y(\tau,y)$ be the normalized actual northern material foot. In R516 the finite comparison $Y_0$ has $\Re Y_{0,y}>.39464$, $|Y_{0,y}|<2.531$ on $|\Im y|\le.008$; the integrated drift costs $E=4.005\,10^{-11}$. The terminal-data construction of R535 gives $|Y^{-1}-Y_0^{-1}|\le E/.39464$ on $|\Im x_N|<.0026$ at every time. For $|\Im y|<.00081$ this implies $|Y-Y_0|<3E/.39464$. Indeed, use the circle of this latter radius around $Y_0(y)$ in the $x_N$ plane. Along the segment between the test point's finite inverse and $y$, the finite forward Lipschitz bound $2.531$ gives the lower modulus needed in Rouché's theorem. Both inverse images lie in the larger strip by R535. The real feet extend by the resulting unique holomorphic solution. On $|\Im y|\le.000769$ Cauchy's estimate now gives $|Y_y|<2.532$ and $\Re Y_y>.394$. Reflection gives the same statement for the second foot.

For the northern analytic label $H_N=A\circ H_0$, the R516 price $1.137465$ is one plus the complete absolute Fourier sum for $H_0'-1$ on width $.002$; the complex distance of $A'$ from 1 is below $.028688$. Thus $\Re H_N'>.8299034$ and $|H_N'|<1.171$ on width $.00199$. These constants are used on the actual arguments of both labels. On $y=y_{\rm real}+.000765$ their imaginary parts are each greater than $b=.0002505$, since $(.39464\cdot.000765-3E/.39464)\,.8299034>b$. Their absolute physical $\theta$ derivatives are below $23$, using $|dy/dp|\le2.55$. The inverse contour satisfies $|dp/dy|\le2.55$. These are estimates for the true nonlinear clocks at the same lock. [Finite northern price](2026-12-07-e68bc6c3-amplitude-actual-material-label-strips.mjs) · [Nonlinear correction](2026-12-07-e68bc6c3-amplitude-genuine-locked-label-prices-receipt.json)

## The physical finite part

Write $T=e^{i(m\Lambda_++n\Lambda_-)}$, $l=m+n$, $\omega=n-m$. The reference term integrates to zero at every fixed real optical time since $l>0$. Hence $K_{mn}$ is the limit of the integral of $\mathscr V T$ cut at optical distances $\epsilon$ from both ends. In real material time set
$$
 z=\sqrt{-k},\quad r=Q/z,\quad c_0=-M/C,\quad D_0=\partial_\tau+c_0\partial_\theta,\quad
 P=\tfrac12\log[z/(wW)],\quad J=\left|\partial(s,x)/\partial(\tau,\theta)\right|.
$$
The divergence transformation for the Lorentzian quadratic form gives the following density, using the material $d$ of R535:
$$
 B=J\mathscr V=-\partial_\tau(r D_0P)
 -\partial_\theta(c_0rD_0P-r^{-1}P_\theta)-2d .
$$
Here $2d=r(D_0P)^2-r^{-1}P_\theta^2-w^3WV_f/z$.

For inward distance $t$ at a root, $s_e=t^{3/2}A(t,p)$ and $x=x_e(p)+O(t)$ are analytic functions of $t$ after extracting the displayed power. Exchanging the two foot equations under $\sqrt t\mapsto-\sqrt t$ gives the parity. Write $H_e(p)=3x_e(p)$ and $A_0=(2/3)\sqrt{\kappa_e}H_e'/Q_e$. Up to a real phase at each end, the coefficient of $t^{-1}$ in $BT$ is
$$
 c_{-1}(p)=\pm(5/24)H_e'(p)\,3i\omega\, e^{ilH_e(p)} .
$$
Indeed $t^{5/2}B$ is analytic in integer powers of $t$, with leading coefficient $5Q_e/(16\sqrt{\kappa_e})$ as also follows from the formula below. Only the term $\pm3i\omega A_0t^{3/2}$ in $T$ contributes. The angular mean of $c_{-1}$ vanishes identically, including on the shifted contour, by periodic integration of a derivative. The replacement of the lower optical cutoff by a material finite part adds $(2/3)\langle c_{-1}\log A_0\rangle$ at each end. In fact the inverse cutoff has $t=(\epsilon/A_0)^{2/3}(1+O(\epsilon^{2/3}))$ with an expansion in integer powers of $\epsilon^{2/3}$. The primitive terms $t^{-3/2}$ and $t^{-1/2}$ acquire no constant; the logarithm gives the displayed correction. The outer divergent coefficients cancel because the original optical cutoff limit exists.

On the deformed contour $|\log A_0|<20$. To check the branch, write $H_e'=H_N'(Y)Y_y y_p$ up to real endpoint translations. The first two factors are in the right half-plane. The explicit Möbius derivative has argument of magnitude less than $\pi$. For $Q=-wC/\sqrt W$ the two right-half-plane factors $-C,W$ add at most $3\pi/4$ in the logarithm. Their branches continue from positive real values. The modulus of $A_0$ lies between $.04$ and $200$ by the root bounds below, $|y_p|>.39$ and the preceding clock estimates. Thus the contribution of this cutoff conversion at each end is below $200l e^{-bl}$, including the deformed angular measure.

## Complete radial estimate

On distances at least $10^{-6}$ from the two ends, R535 prices $|d|<1.088\,10^{18}$ on a larger Möbius strip. Integrate the two divergences of $B$ once by parts. The added bulk is $rD_0P D_0T-r^{-1}P_\theta T_\theta$, with two boundary terms $rD_0P T$. Since the two characteristic speeds are $c_0\pm1/r$, $|rD_0T|\le23l e^{-bl}$ and $|T_\theta|\le23l e^{-bl}$. Use $|Q|<1000$, $|1/Q|<12$, $|(\log W)_\theta|<20000$, $2D_0P=k_\tau/(2k)+g$, $|g|<100$, $-k>.00000227$ and $|k_\tau|<20.538$. The arithmetic derives the first four bounds from the R535 field prices. The angular contour has $|dp/dy|<2.55$ and the time interval length is below $1.561$. The middle part together with both cutoff conversions costs less than $(1.1\,10^{19}+4\,10^8 l)e^{-bl}$. The internal fixed material element faces cancel because $rD_0P$ is continuous.

The physical integrals through $10^{-6}$ at each end also have an angularly holomorphic estimate. Set $\mu=-k/t$, $a=\sqrt\mu/Q$, $\epsilon_e=dt/d\tau$, $\beta=P_\theta$, $D_0P=\epsilon_e/(4t)+d_1$ and $A=a^{-1}(\epsilon_e/4+t d_1)$ in this paragraph. Then
$$
 t^{5/2}B=\epsilon_e(3A/2-tA_t)-t(c_0 A)_\theta
 +t^3(a\beta)_\theta-A(\epsilon_e/4+t d_1)+t^3 a\beta^2+t^2w^3W V_f/\sqrt\mu .
$$
It is analytic in $t$ and bounded by 28 on $|t|\le10^{-6}$, $|\Im p|\le.0021$. For the explicit estimate use the R531 analytic continuation on $|t|<.0004$, $|\Im p|<.008$, with $|W|\le4.457$, $|W|\ge.599$, $.48<|Q|<2.5$, $2.1<|\mu|<21$, $|c_0|<2.08$, $|w|<1.6$, $|w^2V_f|<118$. On $|t|<.0002,|\Im p|<.006$ take Cauchy bounds in $t$ and $p$ in
$$
 d_1=\epsilon_e\mu_t/(4\mu)-u_g/2-(D_0W)/(2W),\qquad \beta=-W_\theta/(2W).
$$
Use Cauchy once more for the derivatives of $A,c_0A,a\beta$ in the displayed density. The resulting directed upper bound is $27.367$. We use the loose constant 100 below. [Actual two-sided germ](../results/R531-a-quantitative-two-sided-physical-turning-point-expansion-and-its-angular-first-variation.md)

For $l\ge200000$ put $\delta=(300l)^{-1}$. Through $\delta\le t\le10^{-6}$ integrate $100t^{-5/2}$ directly after the angular contour shift. On $|\sqrt t|\le2\sqrt\delta$, every complex root foot traced from a fixed contour point to $t=0$ moves its physical $p$ by at most $7|t|$. This follows by integrating the analytic characteristic in $\sqrt t$ with speed $3(c_0\pm\sqrt t\,a)$ and the preceding bounds, including the bootstrap on $|\Im p|<.0021$. Its root-label increment has modulus at most $7.6(7)|t|$, since the intermediate Möbius arguments stay within $.000769$ and $|H_e'(p)|<7.6$ there. Hence $|T|\le3 e^{-bl}$ throughout this virtual disc. For the angular mean of $t^{5/2}BT$ the coefficient linear in $\sqrt t$ is zero, and the cubic coefficient vanishes by the derivative calculation above. If its supremum on the disc is $B_*$, its material finite part through $\delta$ is bounded by
$$
 B_*\delta^{-3/2}(2/3+1/2+1/4).
$$
The three terms integrate the constant, quadratic, and all orders from four onward using Cauchy on radius $2\sqrt\delta$. Including both angular measures and both roots therefore gives a bound of $2\,10^7 l^{3/2}e^{-bl}$ for the complete small end integrals.

We have proved $|K_{mn}|\le(1.1\,10^{19}+4\,10^8 l+2\,10^7l^{3/2})e^{-bl}$. For the two half-order norms each conjugated entry costs at most another $\sqrt{l/J}$, both for the row and column sums. With $L=2J$ the complete summand is bounded by its envelope at $L$ times $\exp[-(b-5/(2L))(l-L)]$. Schur's test gives the table. The directed computation bounds $e^{-bL}$ by $(1+bL/65536)^{-65536}$ and $1/(1-e^{-d})$ by $1+1/d$.

## Separated angular orders with either sign

On the very same deformed contour the larger imaginary part is bounded by $B=.002273$. Thus for a high order $m$ and $0\le n\le m$, even with the smaller exponent oppositely signed, the preceding entrywise estimate holds with $l=m+n$ in its polynomial and $\exp(-bm+Bn)$ in its exponential. The optical reference again vanishes whenever the angular frequency is nonzero. The endpoint cubic mean then vanishes by the derivative of $e^{i(m-n)H_e}$. This conclusion uses the complete shared material contour; an inverse Fourier multiplier by $m-n$ is unnecessary.

For $m\ge L$, $0\le n\le N<L$, both half-order conjugations cost at most $\sqrt{m+1}$ with the inhomogeneous weights $(1+j)^{\pm1/2}$. The row sums of the majorant cost at most its extremal envelope at $(L,N)$ multiplied by $1+1/B$, and column sums cost at most $1+1/(b-5/(2L))$ times the same envelope. This follows by monotonicity in the low order and the logarithmic derivative bound $5/(2L)$ for its polynomial in the high order. In either direction of the block the norm is therefore below $6.901\,10^{-25}$ for $N=65536,L=1048576$, and below $5.456\,10^{-74}$ for $N=131072,L=2097152$. These estimates cover the stated plane-wave interaction through all the displayed small orders, including zero. Reference waves of small angular order and repeated visits to that space require their own propagation bounds.
