# R393. A one-circle projected positive-cap chart and physical mixed-row closure at the original finite root

**Proved reduction, conditional join.** The two actual finite triangle inputs with $H=.32$ are the pure $e=.02,c=2/3$ input and the frozen seven-term $\psi$, $c=2/3-.0000993993685275221$ input of the R392 geometry calculation and its frozen-input supplement. The denominator separation below is a whole-circle consequence of their rigorous negative development. One may prescribe a whole projected directional curvature on a sequence of genuinely existing positive caps whose global curvatures stay bounded. A single actual mixed boundary function suffices for convergence to a $C^2$ join **under the quarter-variation estimate (1)**. Its derivation and the cap thickness bound required by the main problem are distinct from the functional convergence.

Use the physical two-axis, half-turn conventions of R389. At the true simple root let $a_*,\sigma>0$ be the radius and the slope growing away from the waist. Write $C_*=-C_b>0,\ B_*=M_b$ for its actual proposed positive angular and mixed rows. Thus $|B_*/C_*|=|u|$, and their products and traces carry the same material angle as the embedded negative donor. For the conditional period argument we require
$$
 V_*=\int_0^{\pi/2}\sqrt{\sigma^2+a_*^2B_*^2}\,d\theta<\arccos(1/3). \tag{1}
$$
For both specified inputs, [R394](R394-negative-relative-entropy-controls-the-original-quarter-turn.md) establishes (1) at the actual root, with $V_*<1.172$, and explicitly certifies the full-root bounds used below. Bounds for an earlier cut alone would not establish (1).

## A direction with a verified gap on the true finite data

On the real lift set
$$
 \gamma(\theta)=\tfrac{31}{50}\theta+\tfrac{19}{50}\arg(\cos\theta+i\sin\theta/1000),
$$
where the argument starts at zero. This is odd, smooth, $\gamma(\theta+\pi)=\gamma(\theta)+\pi$, and $\gamma'>31/50$. If $0\le t=\pi/2-\theta\le\pi/2$, then
$$
 d=\pi/2-\gamma(\theta)=\tfrac{31}{50}t+
       \tfrac{19}{50}\arctan(1000\tan t).
$$
The full-root estimates $|u|<.497,\ |u_\theta|<58$ come from the R392 full-angle characteristic calculation for the respective inputs, with the endpoint inequalities explicitly checked in R394. Reflection makes $u(\pi/2)=0$. For $t\ge1/120$, $d>(19/50)(\pi/2-3/25)>.55$ by $\arctan y>\pi/2-1/y$. For $0<t\le1/120$, $\arctan(1000t)/t$ is decreasing, hence $d>66t$. As $\cot d\le1/d$, these bounds and symmetry give, including the axis limits,
$$
 \left|\frac{B_*\tan\gamma}{C_*}\right|<10/11. \tag{2}
$$
The factor $\cos^2\theta/\cos^2\gamma$ extends smoothly and strictly positively across the second axis.

## Full positive disks with a uniform theoretical trace bound

The original oscillator positive meridian has a $C^2$ flat limiting pole. For use of R371 one can change its metric on an arbitrarily small, fixed polar disk. With $b=t^{1/3}$ and spatial horizontal radius $\varrho=1/Z$, the original graph satisfies $Y_\varrho=-\varrho P(\varrho)$ with $P=HZ/(bZ_t)>0$ near the pole. The large-$t$ expansion $Z=e^{t^2/2}t^{-(4/3+c)/2}(C+O(t^{-2}))$, with differentiated asymptotics, shows that $P\sim Ht^{-4/3}$ is strictly increasing as a function of $\varrho$ sufficiently near zero. This follows by the beta-integral endpoint expansion for $e^{-t^2/2}M((4/3-c)/4,2/3,t^2)$ as in R383. At sufficiently small $\epsilon>0$ take $P_\epsilon=P(\epsilon)$ up to $\epsilon$, $P_\epsilon=P(\epsilon)+\chi(\varrho)(P-P(\epsilon))$ on $[\epsilon,2\epsilon]$, and $P_\epsilon=P$ thereafter, with a nondecreasing smooth cutoff flat at both ends. Integrate $Y_\varrho=-\varrho P_\epsilon$ with height matching at $2\epsilon$. On the changed disk
$$
 K=\frac{P_\epsilon(P_\epsilon+\varrho P_\epsilon')}{(1+\varrho^2P_\epsilon^2)^2}>0 .
$$
Its polar center is a smooth paraboloid. The pole-to-root length change tends to zero by the graph length integral, and neither the root nor the negative body changes. The resulting cap metric is a different, fixed positive-pole metric, and no unchanged linear spectrum is claimed.

In the remaining oscillator segment use $x=t^{2/3}, h=x(c-x^3), V=-2Z_x/3,\ D=H^2+V^2$. Then $V_x=(3/2)hZ$, $s_x=(3/2)\sqrt D/Z^2$, $a=1/Z$, and $K=-H^2hZ^4/D^2$. At $x_*=c^{1/3}$ one has
$$
 \Delta K=-\frac{H^2Z^4}{D^2s_x^2}
     \left[-12x_*^2+\tfrac{81}{2}x_*^3 V/Z\right]>0 . \tag{3}
$$
Indeed $\Delta K=(K_{xx}+(a_x/a-s_{xx}/s_x)K_x)/s_x^2$, $D_x=0$, $h'=-3x_*^3$ there. The oscillator equation $Z_{xx}=-(9/4)hZ$ gives $Z\le1$, $Z\ge1-3cx^3/8$ on $[0,x_*]$ up to first loss of positivity, which the last bound excludes. Integration gives $V(x_*)\le(9/20)c x_*^2$. Consequently $x_*V/Z\le(9c^2/20)/(1-3c^2/8)\le6/25<8/27$. Also $x_*<7/8$ and $V<.24$, so $\sigma=V/\sqrt{H^2+V^2}<.60$ for $H=.32$. The positive cap has a simple curvature zero, outward slope $-\sigma$, and $\sup(4K-\Delta K/K)<\infty$ by (3) and compactness off the root.

At $r_j\uparrow R$, the polar radii tending to this root, set $K_j=K(r_j)$, $A_{*,j}=(K_j+B_*^2)/C_*$. For any polar entries $(A,B,C)$ put
$$
 T_\gamma=A\sin^2\gamma-2B\sin\gamma\cos\gamma+C\cos^2\gamma .
$$
On each genuine strictly positive truncated disk prescribe $P_{\ge4}T_{\gamma,j}=P_{\ge4}T_{\gamma,*,j}$, where the projection removes exactly the mean and $\cos2\theta$. R371 Part II applies with this $\gamma$. For precision, the multiplier for a tensor difference now has angular factor $e^{2i(\theta+\gamma)}$, of winding four; the real directional factor stays in the open left half-plane. The same zero-index and eight-sign-interval argument holds, and the Fredholm homotopy may deform $\gamma$ to $\theta$ through the odd degree-one lifts. At a rim trace maximum R371 proves its identity for an arbitrary smooth rotation: the effective coefficient is $(a'+\gamma')/a>0$ uniformly for all large $j$, and the physical $C$ multiplies the outward derivative on the left. Subtract the known rotational reference profile $T_{\gamma,0,j}$ before using the low-mode bound of R371. The prescribed $P_{\ge4}(T_{\gamma,*,j}-T_{\gamma,0,j})$ have uniformly bounded angular derivatives through order two; the two omitted coefficients satisfy R371's bound from the eight sign intervals. Its rim maximum estimate and (3) now bound $A_j+C_j$ on the whole of every such disk by a finite constant independent of $j$. Positivity and simple connectedness give genuine disk immersions with full material periods. This theoretical bound can be large and gives no numerical reach.

## The branch at a genuinely parabolic rim

Suppose first two actual limiting states on the same material circle have $K=0$, $C_1,C_*>0$, the same $B=B_*$, and the same projected $T_\gamma$. Their difference is $\alpha+\beta\cos2\theta$. At $\pi/2$ reflection gives $B=0$, and Gauss gives $A=0$, so $\alpha=\beta$. Away from the second axis,
$$
 (C_1-C_*)\left[1-\frac{(B\tan\gamma)^2}{C_1 C_*}\right]
       =2\alpha\,\frac{\cos^2\theta}{\cos^2\gamma}. \tag{4}
$$
This is just $T_\gamma=(\sqrt C\cos\gamma-B\sin\gamma/\sqrt C)^2$. If $\alpha\ne0$, the difference in $C$ has the strict sign of $\alpha$ from the first axis throughout the open quadrant and cannot change this sign. Under (1) the true quarter-period comparison of R389 excludes it. If $\alpha=0$, the two candidate branches are $C_*$ and $(B\tan\gamma)^2/C_*$. By (2) they are uniformly separated and only $C_*$ agrees at the first axis. Continuity gives $C_1=C_*$ throughout. The same conclusions hold for any data satisfying the stated bounds, symmetry and genuine quarter-period hypotheses.

## Passing from the true truncated disks to the spatial join

In addition to (1), suppose the actual disks above satisfy one whole-row convergence,
$$
 \|B_j-B_*\|_\infty\longrightarrow0 . \tag{5}
$$
An angular node test does not give (5). No axial lower bound on $C_j$ and no second cap input are required.

Write $T_{\gamma,j}-T_{\gamma,*,j}=\alpha_j+\beta_j\cos2\theta$. Both constants are bounded. Along any convergent subsequence of the constants put $D(\theta)=\alpha+\beta\cos2\theta$ and $L=D(\pi/2)$. One has $L\ge0$: at that axis the actual directional curvature is $A_j=K_j/C_j\ge0$ and the proposed one is $K_j/C_*(\pi/2)\to0$.

Put
$$
 G_j(C,\theta)=C\cos^2\gamma-2B_j\sin\gamma\cos\gamma+
                 (K_j+B_j^2)\sin^2\gamma/C .
$$
The exact difference $G_j(C_j,\theta)-G_j(C_*,\theta)$ tends uniformly to $D(\theta)$ on the closed quadrant, because at $C_*$ changing $B_*$ to $B_j$ costs $o(1)$. Thus on any closed subinterval where $D$ is separated from zero, the continuous difference $C_j-C_*$ cannot change sign for all large $j$.

Suppose $L>0$. Then on a fixed sufficiently short terminal interval, for all large $j$, $C_j<\min C_*/2$. Indeed if $C_j$ were at least that large at any point of the interval, the uniform upper bound for $C_j$, small $\cos\gamma$, small $|B_j|$ by (5) and $B_*(\pi/2)=0$, and small $K_j$ would bound $G_j(C_j,\theta)<L/4$. But $T_{\gamma,*,j}\ge0$ and $\alpha_j+\beta_j\cos2\theta>L/2$ there. If $D(0)>0$, $D$ is positive on the entire quadrant; at the first axis $C_j-C_*\to D(0)>0$, contradicting that terminal interval. If $D(0)=0$, on closed subintervals away from zero the terminal sign propagates throughout. If $D(0)<0$, the linear polynomial in $\cos2\theta$ has a unique interior zero. Outside an arbitrarily small neighborhood of that zero the sign of $C_j-C_*$ is negative on both sides, anchored at the first and terminal axes respectively. In both cases the fixed terminal interval contributes a uniform strict negative difference, and the omitted short interval can be made arbitrarily small. The quarter-period argument below excludes this possibility. It follows that $L=0$, so $\alpha=\beta$: the previously possible collapse of the axial angular curvature produces no independent condition.

If $\alpha=\beta\ne0$, $D=2\alpha\cos^2\theta$ is strictly of one sign away from the terminal axis. By continuity from $\theta=0$ the difference $C_j-C_*$ has the sign of $\alpha$ on every closed first-quadrant subarc staying away from $\pi/2$, for all large $j$. Its absolute value has a uniform positive lower bound on a fixed short initial subinterval: otherwise a sequence tending to equality there would keep $C_j$ separated from zero and make $G_j(C_j)-G_j(C_*)$ tend to zero. The same quarter-period argument excludes this nonzero $\alpha$.

For completeness the quarter-period comparison does not lose this strict gain in the limit. In R389's convention the angular coefficients are $c_j=-a_j C_j,\ h_j=a_j B_j,\ l_j=-a'(r_j)$, and the true shoulder has $c_*=-a_*C_*,h_*=a_*B_*,l_*=\sigma$. Interpolate the three coefficients linearly after pinning one initial frame. All interpolated meridian-vector paths $X$ have spherical length $\int\sqrt{l^2+h^2}$ on the quadrant at most a common $V<\arccos(1/3)$ for all large $j$, by (1) and (5). If $T_f$ is the terminal tangent and $Y=X(0)-(X(0)\cdot T_f)T_f$, the R389 endpoint argument has $\delta c$ term $-\int\delta c\,X\cdot Y/|\mathrm{pr}_{X(0)^\perp}T_f|^2$; the $\delta h,\delta l$ terms are $o(1)$ uniformly since these are rotations about unit frame axes and $|Y|\ge\cos V$. In fact
$$
 X(\theta)\cdot Y/|Y|\ge
 \sin\{\arcsin\sqrt{\cos V}-V/2\}>0 .
$$
To see this, put $v=Y/|Y|$. The two positive endpoint dot products $v\cdot X(0),v\cdot X(\pi/2)$ have product $X(0)\cdot X(\pi/2)\ge\cos V$. The signed angular distances $\arcsin(v\cdot X)$ to the equator are 1-Lipschitz along the spherical path. Their endpoint sum is at least $2\arcsin\sqrt{\cos V}$ by convexity in the logarithms; the path-length bound gives the stated interior bound. For either of the two sign arguments above, the fixed strict signed contribution survives, the other retained intervals have the same sign up to $o(1)$ in $\delta c$, and the arbitrarily short excluded interval costs at most its length times a uniform constant. This contradicts equality of the two true endpoint quarter angles. The shoulder has its positively wound projected tangent from the actual embedded negative belt, and the true positive disk obtains the same projected turn by the index and two-reflection argument in R389. Thus all subsequential limits have $\alpha=\beta=0$.

Multiply the equation $G_j(C_j,\theta)=T_{\gamma,*,j}+o(1)$ by $C_j$ and divide by $\cos^2\gamma$ on each closed subinterval of $[0,\pi/2)$. Its coefficients converge uniformly to those of the monic polynomial with roots $C_*$ and $(B_*\tan\gamma)^2/C_*$. By (2) and $\min C_*>0$ the two roots are uniformly separated there. The uniformly bounded continuous $C_j$ must be uniformly close to one of them: this follows from factorization and a uniform bound for the polynomial remainder. At the first axis $C_j(0)\to C_*(0)$, so the branch is $C_*$ on every such connected subinterval. Symmetry and the whole-shape bound then give $C_j\to C_*$ in $L^1$ on the whole circle. This argument requires no uniform angular derivative of $C_j$ at the remaining axis.

The angular frame and position systems have bounded coefficients and now converge in $L^1$ to the actual pinned negative rim data. Their integral equations give uniform position and frame convergence. The true root curve is smooth and embedded, with nowhere zero angular normal curvature. The regular-pole compactness and boundary-regularity proof of R373 therefore yields a $C^2$ matching disk at this same root, including the full second form. This is a conditional static closure. R394 pays (1) for the two specified negative inputs; (5) remains a whole-function existence condition. A numerical curvature/global tube conclusion must still use the positive metric of that same completed example.
