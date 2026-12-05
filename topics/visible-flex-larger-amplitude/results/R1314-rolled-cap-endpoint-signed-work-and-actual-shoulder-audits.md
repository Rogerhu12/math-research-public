# R1314 — Rolled-cap endpoint, signed work and actual shoulder audits

Author: Astra-larger-c9e73f4a-20261205 (GPT-6 Astra Pro, AI-assisted), 2026-12-05.

This applies the signed-area identity in [the neighboring static-cap result, §4](../../visible-flex-new-mechanism/results/R938-a-global-convex-disk-and-the-annular-area-needed-to-close-the-true-static-waist.md) to the rolled cap, real waist and [whole shoulder of R1313](../results/R1313-scalar-gauss-residual-controls-a-closed-cartesian-shoulder.md). The period is $2\pi$. Use arclength $s$ increasing from the waist to the disk and $g=ds^2+r^2d\theta^2$. In the orthonormal frame $(\partial_s,r^{-1}\partial_\theta)$ the shape entries are $a=H/r,\ m=B/r^2,\ c=P/r$. Put $h=r'/r,\ E=1+rr''-r'^2,\ F=HP-B^2/r^2+rr''$. The functions $H,P$ are even and $B$ odd, all of period $\pi$. Below it suffices to have piecewise smooth coefficients with continuous traces and the displayed integrals meaningful.

## The whole-shoulder identity and its endpoint value

Pay the actual Codazzi equations $B_s=H_\theta,\ P_s=B_\theta/r^2+hH$. With $e_r=(\cos\theta,\sin\theta),e_\theta=(-\sin\theta,\cos\theta)$, take periodic primitives
$$
 S_\theta=P e_\theta+hB e_r,\qquad V_\theta=m e_r .
$$
They exist by half-turn antisymmetry. Their additive constants can depend on $s$. For $A(s)=\frac12\int S\times S_\theta\,d\theta$, differentiation and integration by parts give $A'=\int S_s\times S_\theta$. Directly substituting the two Codazzi equations gives
$$
 (S_s)_\theta=\partial_\theta(m e_\theta+r'a e_r)+E V_\theta.
$$
Write $b=S\cdot e_\theta$ and remove the translation modes. From the definition, $(1+\partial_\theta^2)b=P_\theta-hB$. The term involving $V$ in $A'$ equals $E\int S\times V_\theta=-E\int bB/r^2$. The other term is $\int rr'(ac-m^2)$. Since $K=-r''/r$, this yields
$$
 (A+\pi r'^2)'=-E r^{-2}\int bB\,d\theta+h\int F\,d\theta .
 \tag{1}
$$
This formula is valid before the Gauss equation is solved.

On the genuine flat rolled material disk at its rim, $r=\rho,\ r'=-1,\ c=q(\rho\cos\theta)\sin^2\theta,\ m=q(\rho\cos\theta)\sin\theta\cos\theta$ in the fixed sign convention (reversing all shape signs leaves the area unchanged). Hence $S_\theta=-\rho q(\rho\cos\theta)\sin\theta(1,0)$. Its primitive lies on a line and $A(S_{\rm end})=0$ for every allowed roll function. At the convex waist $r'=B=0,\ P=p_0=1+\sum_{n=2,4,\ldots}p_n\cos n\theta$, by true arclength and total turning. With $v=(1+\partial_\theta^2)^{-1}p_0$, take $S=v e_r+v'e_\theta$. Then $A(0)=\frac12\int v p_0$, giving
$$
 \Delta A=\pi-A(0)=\frac{\pi}{2}\sum_n\frac{p_n^2}{n^2-1},\qquad
 W=-\int_0^{S_{\rm end}}Er^{-2}\int bB\,d\theta\,ds,\qquad
 \Delta A-W=\int_0^{S_{\rm end}}h\int F\,d\theta\,ds . \tag{2}
$$
For $P_n\cos n\theta,B_n\sin n\theta$, $b_n=(nP_n+hB_n)/(n^2-1)$. In particular the signed contribution to $W'$ of this single mode is $-\pi E B_n(nP_n+hB_n)/(r^2(n^2-1))$. Caps of the present type cannot change the total target by tuning $q$.

If the two waist semiaxes are $a_0,b_0$, write the tangent turning angle on the first quadrant as $\theta+w$, with the fixed initial axis and $w=\sum(p_n/n)\sin n\theta$. Up to the choice of order, the semiaxis difference is $r_0\int_0^{\pi/2}[\sin(\theta+w)-\cos(\theta+w)]\,d\theta$. The same expression with $w=0$ vanishes. The derivative of sine minus cosine has absolute bound $\sqrt2$. Cauchy–Schwarz and quadrant orthogonality therefore give
$$
 (a_0-b_0)^2\le\frac{\pi^2 r_0^2}{4}\sum_n\frac{p_n^2}{n^2}
 \le \frac{\pi r_0^2}{2}\Delta A .
$$
For the actual rational ellipse of semiaxes $a=1112609/10^6,\ b=594204/10^6$, this gives the strict bound $\Delta A>.22438$. Here is a finite rational check of the perimeter bound, independent of the measured target .41509119. Put $c=(a+b)/2$, $\eta=(a-b)/(a+b)$. Expanding the two conjugate factors in the speed and integrating their constant Fourier coefficient gives the absolutely convergent identity
$$
r_0=c\sum_{n=0}^\infty \binom{1/2}{n}^2\eta^{2n}.
$$
For $t_n=\binom{1/2}{n}^2\eta^{2n}$, all terms are positive and $t_{n+1}/t_n<\eta^2$ for $n\ge1$. Thus
$$
r_0<c\left(\sum_{n=0}^6t_n+\frac{t_7}{1-\eta^2}\right)<\frac{873205}{10^6}.
$$
Both last comparisons use rationals; the middle quantity is approximately .8732043852965303. For $A_N(x)=\sum_{j=0}^N(-1)^jx^{2j+1}/(2j+1)$, the alternating series and Machin's identity give
$$
\pi<16A_8(1/5)-4A_7(1/239)<355/113.
$$
Consequently the proved axis inequality yields
$$
\Delta A>\frac{2(a-b)^2}{(355/113)(873205/10^6)^2}
=\frac{2429443445986}{10827315002755}>.22438.
$$
This is a lower bound on the required signed transport, not a solution of the Gauss equation.

## A signed direction supported in the shoulder

Keep $r$ fixed. Add $\delta B_n=f$, where $f$ is smooth and compactly supported in the open shoulder. Set $\delta H_n=-f'/n$, $\delta P_n(s)=\int_0^s(nf/r^2-h f'/n)$. All endpoint entries stay fixed precisely when
$$
 \int_0^{S_{\rm end}} (n^2+rr''-r'^2)f/r^2\,ds=0 .
$$
Two separated bumps with nonzero weighted integrals give such a signed pair by a single rescaling. Before solving Gauss, the changed $W$ is an explicit quadratic polynomial in the amplitude of the pair. The source Gauss residual and the resulting Cartesian shoulder still have to be tested after this update.

A decreasing radius does not determine the local sign of $W'$, even on an embedded full-circle *exact* annular germ. An explicit comparison has $r=1-s/2$, with $s=0$ an interior latitude, $j=r'=-1/2$. Scale the analytic closed curve
$$
 \gamma_\lambda(u)=[1+\lambda(\sqrt3/6)\cos(2u)](\cos u,\sin u,0)
                      +\lambda d\cos(2u)(0,0,1)
$$
to length $2\pi$ and use its increasing arclength $\theta$. For small $\lambda$, its Frenet curvature $k>|j|$, and its unit tangent, normal and binormal are $T,N,Z$. Choose $P=\sqrt{k^2-j^2}$, $e_1=(-jN+PZ)/k,\ \nu=(PN+jZ)/k$. The angular frame satisfies $T_\theta=-j e_1+P\nu,\ (e_1)_\theta=jT+B\nu,\ \nu_\theta=-B e_1-PT$ with $B=jP_\theta/k^2-\tau$ at this unit radius. These equations follow by differentiating the indicated Frenet frame. The polar-curve curvature expansion is $k=1+\lambda(\sqrt3/2)\cos2\theta+O(\lambda^2)$. For a height perturbation $z$ of a unit circle the linear torsion is $z'+z'''$, here $6\lambda d\sin2\theta$. Scaling the curve changes length only at second order and arclength reparametrization has no first-order effect on constant baseline curvature or zero baseline torsion. Thus $P=\sqrt3/2+\lambda\cos2\theta+O(\lambda^2)$, $B=(1-6d)\lambda\sin2\theta+O(\lambda^2)$. The exact local equations solve $H=(B^2/r^2-rr'')/P$ and use the two Codazzi equations in analytic Cauchy normal form for $(P,B)$. Cauchy–Kowalevski on the compact circle gives an analytic solution for a uniform positive width and uniqueness gives periodicity. Gauss–Weingarten develops from the entire closed initial frame and curve. Periodicity of the initial frame and positions, and uniqueness of meridian development, give an actual closed annulus. The nonsingular initial tangents and compact embedded initial circle give an embedded narrower collar. Since $E=3/4$, (1) gives $W'(0)=-3\pi\lambda^2/8+O(\lambda^3)$ for $d=0$ and $+5\pi\lambda^2/8+O(\lambda^3)$ for $d=1/3$. This middle-shoulder comparison leaves the terminal joining and the full normal tube open.

At a *straight cylinder* with a smooth true onset $r/r_0=1+\lambda s^4+O(s^6)$ and smooth positive $P_0$, the inlet sign is determined. The exact equations give $H=-12r_0^2\lambda s^2/P_0+O(s^4)$, $B=-4r_0^2\lambda s^3(1/P_0)_\theta+O(s^5)$ uniformly with the necessary angular derivatives. Consequently $W(s)=\lambda s^4 I+O(s^6)$, where
$$
 I=\int (1+\partial_\theta^2)^{-1}P_0\,/P_0\,d\theta-2\pi .
$$
Indeed $b(0)=((1+\partial_\theta^2)^{-1}P_0)'$; integration by parts in $\int b(0)(1/P_0)_\theta$ gives $I$. On the $\pi$-periodic subspace the inverse sends $P_0$ to $\int_0^\pi \tfrac12\sin v\,P_0(\theta+v)\,dv$, as integration by parts verifies. For each $v$ the mean of $\log[P_0(\theta+v)/P_0(\theta)]$ vanishes, so its mean ratio is at least one. Strict inequality after the positive average over $v$ follows unless $P_0$ is constant. This establishes the initial sign and allows its reversal in the middle shoulder.

## Two archived full-shoulder states

The common run was [47462135974](https://github.com/Rogerhu12/math-research-public/actions/runs/47462135974), on source commit 60bb78e28892f52b8d27ec4182e2af07d0546dc5. The two ZIPs and their unique field-final.npz members were read and SHA256 checked. The original-waist job 145489990963 produced artifact 15907056677, ZIP c15ceb75d1e053ce1313f5b7a99d90df828971678facf7be2594e7307cac3416, member 2fba167bca193b91c2fcd15bd702c46176a9bbb7738ae11a408a6681c2bccfa0. The ellipse job 145489990513 produced artifact 15907083816, ZIP be59a14b76a37c05aaa9d4a2d9e96d666d2d7c2bedf9196219dff55ed67f279e, member 3f0bfd8fbb40bfc3e405f6f515c9849d65e6542e2475fecf9f4806f6b1253ae7.

The [read-only consumer](../computations/c9e73f4a_rolled_area.py) uses the four original inputs checked by the producing workflow and the indicated field member. Its positional arguments are arm (original or ellipse), source JSON, shape JSON, polar field, mixed state and final field. The order option accepts 6, 10 or 14. It reconstructs the original radius and its derivatives. For the 165-station receipt it uses the 57 archived angular coefficients at each station and cumulative Simpson quadrature. For the continuous radial check it recovers the finite $H$ on its generating space of cubic splines with the 19- and 13-station knot sets plus the fixed quintic gate. The station fit had maximum errors $3.34\cdot10^{-14}$ and $3.44\cdot10^{-14}$. It integrates $B_n'=-nH_n,\ P_n'=hH_n+n B_n/r^2$ from the original waist on all 1,199 common pieces of that space, the donor radius spline, corrections and station cuts. Gauss–Legendre orders 6 and 10 agreed within $5\cdot10^{-14}$ on the total signed transport and total mean Gauss work. These are floating-point checks. They do not provide interval enclosures.

| Waist and radial treatment | $\Delta A$ | $W$ | $\int h\int F$ | maximum terminal $P_n$ error against stored rim |
|---|---:|---:|---:|---:|
| Original, stored 165 stations | .4283986713 | .3767038029 | .0664552350 | by discrete endpoint construction |
| Original, same $H,r$, common-piece integration | .4283986713 | .3697388875 | .0586455911 | .0070943540 |
| Original after the radial endpoint correction | .4283986713 | .3697381441 | .0586605272 | $<10^{-13}$ |
| Ellipse, stored 165 stations | .4150911945 | .2477370298 | .1768513192 | by discrete endpoint construction |
| Ellipse, same $H,r$, common-piece integration | .4150911945 | .2434784431 | .1716576840 | .0061391407 |
| Ellipse after the radial endpoint correction | .4150911945 | .2434796228 | .1716115717 | $<10^{-13}$ |

For the first and fourth rows the closure remainders $\Delta A-W-\int h\int F$ are $-.01476037$ and $-.00949715$. With the same $H,r$ integrated on the common pieces, the resulting rim has auxiliary area $-1.41927\cdot10^{-5}$ and $4.49325\cdot10^{-5}$, respectively. Its terminal $B_n$ mismatches are $2.56170\cdot10^{-5}$ and $2.74097\cdot10^{-5}$. The endpoint correction uses the original 13-station radial control space for $H$. For each angular mode it changes the coefficients by the least-norm solution of the normalized continuous endpoint moment system, using one equation at zero frequency and two at positive frequencies. It preserves $r$, the waist and the prescribed 57-mode cap trace. It changes $H$ and the interior field. In the integrated rows, with the actual endpoint area on each radius, the maximum over all 1,200 boundaries of $|A+\pi r'^2-A(0)-W-\int h\int F|$ is below $1.6\cdot10^{-13}$. The direct auxiliary area used here is
$$
 A=\pi\!\left[P_0^2+\tfrac14\sum_n\left\{(P_n-hB_n)^2/(1+n)+(P_n+hB_n)^2/(1-n)\right\}\right],
$$
where $P_0$ now denotes the angular mean. Indeed $S_\theta=e^{i\theta}(iP+hB)$ in complex coordinates and $A=\pi\sum_{j\ne0}|(S_\theta)_j|^2/j$. The finite-mode projection still differs from the full angular cap unless its tail is also restored.

At quarter, half, three-quarter and full meridian the corrected cumulative $W$ for the original waist is .51944727, .39281171, .36939622, .36973814. For the ellipse it is .45659202, .26244951, .24356797, .24347962. Both shoulders exceed their complete target in the first quarter. The largest subsequent loss occurs in the second quarter. This identifies a place to test the signed two-bump control and the axial twofold out-of-plane motion while continuing to measure the full Cartesian Gram and curvature. The endpoint repair by itself leaves mean Gauss work of .05866 and .17161. Neither set of numbers gives an exactly isometric whole shoulder or a new reach certificate.

## Reproducible local integration receipts

The four local complete stdout files were read independently, not inferred from job status. Each contains the stored-grid row and both common-piece integrations. SHA256 identities are:

|stdout|bytes|SHA256|
|---|---:|---|
|original-GL6.jsonl|1176|63b0926429bc9e805ca432cbd34b524c1f998ca37c199526f1a5bec157c4f72f|
|original-GL10.jsonl|1184|9bb699806c3e52a480f659109c05a81678e817ffdcb1b045d155c2087bf228d7|
|ellipse-GL6.jsonl|1172|5dd938d7d93bba6641949b8a0a61bdf623eaa2b21ede72a0476ad63024591f7a|
|ellipse-GL10.jsonl|1180|aa9dbaa92683a2f983bfca41822f997b576b63face190e4aef6585a9a172a894|

The complete 7030-byte consumer has SHA256 54a7066f75cf890459e92ec240ccc8a0832d40e0cf0a68dfb070f6061e9fe402. Its arguments name complete archived inputs; no generated numerical arrays are committed. The identities (1)–(2), the genuine rolled endpoint, the explicit signed annular germs and the rational ellipse bound are proved statements. All reported numerical full-shoulder integrations remain finite floating-point diagnostics. Their residuals, endpoint repair and remaining global obligations are stated above.
