# Exclusion of pointwise amplitude contact at the true turning circle by a full angular kernel

Write $a=r_*,\ p=(u,v)=T-Q_b$ at any genuine zero on the [R244](../results/R244-positive-continuum-with-one-pointwise-amplitude-exit.md) closed domain. Its implicit parameter, core forcing and terminal physical conditions are fixed as there. The joint root bound is strictly below $5.562\,10^{-7}$. Thus $\|u(a)\|_\infty+\|v(a)\|_\infty<5.6\,10^{-7}$. In particular the sole amplitude exit cannot occur at the actual turning circle. The uniform margin and the equicontinuity from R244 also exclude contact on a common interval $[a,a+\epsilon]$ for some $\epsilon>0$. This last argument does not give a numerical right endpoint. The same strict root exclusion holds for all sufficiently small positive pinned parameters on the split construction by the compact limits in [R246](../results/R246-nonzero-pinned-bridge-parameters-in-the-new-positive-continuations.md).

## The signed half-disk kernel

Use the [actual oriented system](R254-full-pointwise-positive-interior-from-true-characteristic-Cauchy-kernels.md) in the ordinary moving angle, with $s=-\gamma m_T>0,\ \mu=\sqrt K,\ \sigma=s\mu,\ x=\int_a^r\sigma$, and the characteristic $y=\phi-\Phi(r)$ satisfying $\Phi'=-d(r,\Phi),\ \Phi(a)=\phi_0$. The cap symbol below has no connection with $Q_b$'s component names. In the new coordinates,
$$
 u_x+\mu v_y=(F_1+\Delta d\, u_y)/\sigma,\qquad
 v_x-u_y/\mu=(F_2+\Delta d\, v_y)/\sigma,
 \quad \Delta d=d(r,\Phi+y)-d(r,\Phi).
$$
This retains both independent means and all Fourier modes. Set $\alpha=1/3,\ z=(x^2+y^2)^{1/2},\ \rho=.045,\ \chi=(1-z^2/\rho^2)_+$ and
$$
 C_\alpha=\int_0^{2\pi}|\cos\theta|^{-\alpha}d\theta,\quad
 W_0={2\over C_\alpha}x^{-\alpha}z^{\alpha-2},\qquad
 L=W_0x,\quad M=-\mu W_0 y .
$$
Here $2/C_\alpha<.238$. Indeed $C_\alpha=12\int_0^1(2-h^3)^{-2/3}dh$. Expanding $(1-h^3/2)^{-2/3}$ through degree ten with positive omitted terms, and using $2^{-2/3}>.62996$, gives $C_\alpha>8.4130$.

Test the first equation against $\chi L$ and the second against $\chi M$ on the optical half-disk $x>0,z<\rho$. Integrating derivatives on $u,v$ gives the two flux vectors
$$
 A=(L,-M/\mu)=W_0(x,y),\qquad B=(M,\mu L)=\mu W_0(-y,x).
$$
The radial flux of $A$ through each half-circle is one. It is divergence-free off the origin by homogeneity. The tangential $B$ has zero radial flux, and
$\operatorname{div} B=-W_0 y(\mu_x-\alpha\mu/x)$. On the flat diameter $L\to0$ away from the puncture. The limiting $M$ is an odd function of $y$, since $\mu x^{-1/3}$ tends to a finite scalar at the true simple root. The actual $v(a,y)=\Pi v(a)$ is constant in angle from the prescribed **full** root-even row. Its entire diameter integral is zero on every symmetric punctured segment. One can first remove a half-disk of radius $h>0$, integrate down to $x=0$ away from it, then let $h\downarrow0$. Continuity and the normalized half-circle flux return precisely $u(a,\phi_0)$. All surviving terms are integrable as proved below.

The cutoff contributes only $2\sigma W_0 z^2 u/\rho^2$ inside the disk in $dr\,dy$, since $B$ is tangential. The $B$ divergence contributes $-W_0y\chi(\mu_r-\mu\sigma/(3x))v$ up to the common sign. The ordinary forcing has weight $\chi(L,M)$. In its scalar transport term integrate $\Delta d\,\partial_y(u,v)$ by parts. If $D_d\ge\|d_\phi\|_\infty$, then $|\Delta d|\le D_d|y|$. Thus the Euclidean weight on the state in this term is bounded by
$$
 D_d\big[(\chi |L|+|y(\chi L)_y|)^2+
            (\chi |M|+|y(\chi M)_y|)^2\big]^{1/2}.
$$
No unknown angular derivative occurs in these estimates. The boundary on the puncture from this integration tends to zero: $|\Delta d|\le D_d|y|$, and on its half-circle the weights times $|y|$ are bounded by an integrable multiple of $ |\cos\theta|^{-1/3}$, times a bounded $\mu$; for the conversion $dr=dx/\sigma$, $\sigma^{-1}=O(x^{-1/3})$ there, leaving $O(h^{2/3})$ and an integrable angular singularity. All regular radial seams are joined continuously.

## True coefficients and the cancellation at the turning root

On all used cells the actual states $T,Q_b$ have $|u_{\rm state}|\le U=.65,\ |v_{\rm state}|\le V=1.85,\ |m_{\rm state}|\le M_0=1.14,\ \|v_{\rm state}-m_{\rm state}\|_\infty\le P_0=.70$. The two signed original Parts001 and 002, their true trigonometric normalization $\alpha_{\rm data}=6890507429876859/9007199254740992$, the [full repaired base and selected direction bounds](../results/R133-supplement-exact-selected-parameter-core-differences-and-finite193-transfer.md), and $X=5.6\,10^{-7},Z=6.667889\,10^{-9}$ give these bounds. The verifier includes the genuine even mean offset from $1/C_{\rm ref}$ and checks its size after the scalar and fixed selected corrections is $<.005$. Thus it can bound $s=-\gamma m_T$ separately on every actual native cell. The same native rows include both ends of the intrinsic parameter boxes.

Writing $B_0=|\beta|$, the exact centered square gives
$D_d=B_0[U^2+K(2M_0P_0+P_0^2)]$. Indeed $\|u^2-\Pi u^2\|_\infty\le U^2$, the true $v=m+v_\perp$ has centered linear term $2m v_\perp$ and the centered nonnegative square costs at most $P_0^2$. Put $A=(U^2+V^2)^{1/2},\ A_K=(U^2+K^2V^2)^{1/2}$. For each slice the full $F$ has ordinary known contribution at most $g_0+\gamma D_1 Z$, from the unaltered moving PRIMITIVE row and the full independent mean-speed column, since $K\le1$. Its unknown remainder has joint angular $L^2$ norm at most
$$
 B_0[1+U^2+KV^2+2AA_K+\tfrac14(2A_K)D_1]\,\|p\|_2 .
$$
This follows from $|(T+Q_b)\cdot_Kp|\le 2A_K |p|$ and the periodic primitive with normalized $L^2$ norm $1/4$. Its pointwise form uses $X$ for the state and $.393>\pi/8$ in the last term, including the normalized primitive's mean subtraction. The old $g_0,D_1$ cover the complete reference. All angular translations by the real $\Phi(r)$ preserve these norms.

For $t=r-a>0$, direct integration of $3s(r)K'(\tau)\sqrt K(\tau)$ gives the exact identity
$$
 3K'(r)x-2s(r)K(r)^{3/2}
 =3\int_a^r [K'(r)s(\tau)-s(r)K'(\tau)]\sqrt{K(\tau)}\,d\tau .
$$
Consequently
$$
 |\mu_r-\mu\sigma/(3x)|
 \le {t\over 2\mu}\big(\sup|K''|+\sup|s'|\sup|K'|/\inf s\big).
$$
In the first native turning cell $59\le K'\le61,\ |K''|<18000,\ 1<s<2,\ |s'|<50$. For the last bound $|\gamma'|<1,\gamma<2$; the actual angular mean equation gives $|m_T'|\le|\beta|(1+\|S_T\|_\infty)|m_T|+g_0$, by integrating the transport and canceling its centered square against the local reaction. The entire true-root bracket and the segment through $r_-+.00002$ used with this bound lie in that cell. Elsewhere the verifier encloses both terms of the same signed expression directly. Its optical intervals use the accumulated true bounds on $s\sqrt K$, and the radial $K$ intervals also intersect the integrated $K'$ propagated from $K(a)=0$.

Write $T_0=r_++10^{-7}$, with the original uncertain root bracket $[r_-,r_+]$. On $[a,T_0]$, the preceding estimates give
$\sigma x^{-1/3}<12,\ \mu x^{-1/3}<6,\ |\mu_r-\mu\sigma/(3x)|<1400\sqrt t$.
All kernels there are integrated in $L^1(dy)$ and paid by $X$. In detail,
$\int|L|dy<1.2,\ \int|M|dy<3.1$, splitting the $L$ integral at $y=x$ and using $z\ge|y|$ in $M$. The divergence kernel cost per $dr$ is $<1300X$, since $\int W_0|y|dy\le6(.238)\rho^{1/3}x^{-1/3}$ and $x^{-1/3}\sqrt t<.6$. The cutoff costs $8(.238)12X/\rho$ per $dr$, an enlargement valid for $\rho<1$. The drift weights integrate to at most $6(1.2+3.1)D_d$, with $D_d<5$ in this segment. The remaining source costs $(1.2+3.1)(40X+2\,10^{-7})$. All these nonnegative fees may use the larger width $T_0-r_-$.

## Finite directed verification of the continuum estimate

On each remaining $dr$-cell, the even-in-$y$ positive weights above are bounded on an integer fixed-point mesh through the entire disk, including both signs and every $|y|\le\sqrt{\rho^2-x^2}$. A weight with angular square integral $S$ bounds its pairing by $\sqrt{(\pi/2)S}\|p(r)\|_2$, since the slice occupies less than one angular period. The verifier uses $1.571>\pi/2$. The absolute integral gives the ordinary pointwise alternative on innermost optical slices. The free cutoff term always uses the charged $L^2$ estimate. For each complete division into such slices the total bound is
$$
 E_b(e)\left(\sum_j |J_j|q_j^2/w_{c,j}\right)^{1/2}
 +\sum_j |J_j|q_j[H_j(Z+3.84\,10^{-10})+2.32\,10^{-9}]
 +\text{the full pointwise and known-source integrals},
$$
where $e=p-tU_{\rm R184}$. These are precisely the disjoint actual weighted Gram rows and collar from the [unweighted root estimate](R259-full-frequency-unweighted-trace-at-the-true-positive-turning-root.md). Their completed-square energy is used once. At the root alone the actual even state costs $3.04\,10^{-9}+3.84\,10^{-10}$, from the separate R244 root charge for $e$ and the fixed trial's ordinary mean.

The [integer verifier](../notes/astra-fa7bea82-positive-grushin-root-gates.py) uses the same four input paths as the preceding root calculation. It checks the two additional raw cubic SHA identities, all original native coefficient and charged enclosures, and the whole PRIMITIVE source. Each radial box is tested with its full optical width. In angle, outward rational fixed-point operations, integer square roots and integer cube roots enclose every noninteger power. The verifier compares the final answer with $5.6\,10^{-7}$ in rational arithmetic.

The full successful output is

    radial cells 1960 optical split denominator 40 charged 1.7702476705818962e-07 scalar and trial 6.773395324788408e-08 pointwise integrals 3.079214235142032e-07 root odd 5.526801438202769e-07 root component sum 5.561041438202768e-07

## Original turning-cell and verifier identities

The root and every $r\le r_-+.00002$ used with the cancellation estimate lie in the single original native cell

$$[2147184947341121/9007199254740992,\;4295308144604611/18014398509481984].$$

Its whole $K''$ enclosure lies between $-17656$ and $-17304$, and $\gamma'\in(.27439,.28507)$, $\beta\in(.21054,.21056)$, $\gamma\in(1.11957,1.11971)$. The containing original row part $3066{:}3322$ has SHA256 `ada966331fcabf90da9f17597cdd0c4e0a56cfaf6233787e69c2587b104a8a21`. Both original PRIMITIVE pieces there have $g_0<1.2\,10^{-8}$. These original whole-cell facts justify the cancellation estimate on its complete stated segment, including the root uncertainty. They were read from the original records without rerunning a scientific target.

Verifier SHA256: `e85941997660a039053362e61d3faf489deed5d0c904ecad59716c92326e7b27`. Its shared R254 reader has SHA256 `3d401f3cb0d4ab0c482e241e21ea82769812c1d68f62a8d275afd765a2a56474`. The final rational quantity, even after adding one binary64 display ulp, is strictly below $5.562\,10^{-7}$; its own exact assertion proves the continuation threshold $5.6\,10^{-7}$. No quantitative right endpoint of the common excluded root neighborhood is inferred.
