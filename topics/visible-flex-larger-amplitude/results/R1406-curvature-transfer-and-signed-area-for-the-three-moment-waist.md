# Signed area and curvature variation for the three-moment waist

Status: proved. December 8, 2026.

Use the half-turn waist of [R1405](R1405-three-fixed-waist-moments-and-protected-moving-sectors.md). Its radius in the intrinsic metric is $r_0=11/4$. Its positive curvature is $\kappa=1/\rho$. We use the complete waist at physical scale, including any admissible three-moment correction $e$, with $0.05\le d\le0.09$. The constants below apply to every such half-turn input. The geometric and movie hypotheses on a completed body are those of R1405. The area equation counts one of the returns required from the shoulder.

## A full-circle identity

Use $g=ds^2+r(s)^2dq^2$, with $s$ directed from the waist toward the cap, and let $l,m,n$ be the angular, mixed and meridional entries of the actual second form in the orthonormal frame. Thus a solver naming its angular entry $n$ inserts that entry for $l$ in these formulas. Take $C^1$ shape fields, a $C^3$ profile, $2\pi$ material angle and $\pi$-periodic shape components. A piecewise smooth continuation with the same traces can be integrated piece by piece. Write
$$
p=r',\qquad K=-r''/r,\qquad E=1+rr''-p^2 .
$$
At the waist $p=m=0$, $L(q)=r_0l(0,q)=r_0\kappa(q)>0$, and $\int L\,dq=2\pi$. The opposite choice of unit normal gives the same area and quadratic budgets. All angular integrals below are unnormalised on the full circle.

Let $e_r=(\cos q,\sin q)$, $e_\theta=\partial_qe_r$, and use the antiperiodic planar primitives
$$
 S_q=r(l e_\theta+p m e_r),\qquad V_q=m e_r,\qquad
 b=S\cdot e_\theta,\qquad \Omega=\tfrac12\oint S\times S_q+\pi p^2 .
$$
The two linear Codazzi equations are $rl_s=m_q+p(n-l)$ and $rm_s=n_q-2pm$. They give $S_s=m e_\theta+p n e_r+EV$. Differentiating the area and integrating the primitive term by parts gives the signed transport of [new-mechanism R938, §4](../../visible-flex-new-mechanism/results/R938-a-global-convex-disk-and-the-annular-area-needed-to-close-the-true-static-waist.md),
$$
 \Omega'=-E\int b\,m\,dq+rp\int(ln-m^2-K)\,dq.                  \tag{1}
$$
The final integral vanishes for an immersion. Its explicit presence allows a Codazzi-only calculation to report the Gauss defect separately. The waist area is $\Omega(0)=\frac12\int aL$, where $(1+\partial_q^2)a=L$ and $b(0)=a'$. For $L=1+\sum_{k=2,4,\ldots}(\alpha_k\cos kq+\beta_k\sin kq)$ this gives the known deficit
$$
 \Delta=\pi-\Omega(0)=\frac\pi2\sum_{k=2,4,\ldots}
               \frac{\alpha_k^2+\beta_k^2}{k^2-1}.                  \tag{2}
$$

**Initial sign.** For an actual immersion Gauss gives $n(0)=K_0r_0/L$, hence Codazzi gives $m_s(0)=K_0(1/L)'$. In particular
$$
 \Omega'(0)=0,\qquad \Omega''(0)=-K_0(1-r_0^2K_0) I,\qquad
 I=\int(a/L-1)\,dq .                                                \tag{3}
$$
Indeed $\int a'(1/L)'=\int a/L-2\pi$. The positive kernel $G(x)=|\sin x|/4$ has total mass one and $(1+\partial^2)G=(\delta_0+\delta_\pi)/2$ on the $2\pi$ circle. Thus $a=G*L$. Exchanging $q$ and $t$ gives the exact formula
$$
 I=\frac12\iint G(q-t)\frac{(L(t)-L(q))^2}{L(q)L(t)}\,dq\,dt .
$$
It is strictly positive for every nonconstant positive half-turn waist. Negative initial $K_0$ gives a positive initial area acceleration. Initial $0<K_0<1/r_0^2$ gives the opposite sign. Equation (3) alone gives no payment over a specified positive length.

**Exact finite-amplitude transport.** On the nonzero even Fourier modes set $D=1+\partial_q^2$ and $P_E=1-E D^{-1}$. The means of $m,b$ vanish: the angular integral of the second Codazzi equation propagates $r^2\bar m=0$, and $Db=r(l_q-pm)$. Writing $V=u e_r+v e_\theta$ gives $u'-v=m,\ u+v'=0$, so $v=-D^{-1}m$. Therefore
$$
 b_s=P_E m,\qquad (P_E)_k=1+\frac{E}{k^2-1}.
$$
If $E>-3$ on the band, this is a positive invertible self-adjoint multiplier. For an actual immersion, (1) now yields
$$
 \frac d{ds}\left(\Omega+
   \tfrac12\langle b,E P_E^{-1}b\rangle\right)
 =-\tfrac12r^2K'\,\|P_E^{-1}b\|_2^2 .                             \tag{4}
$$
The cross term in the derivative is $E\langle b,m\rangle$. Mode by mode $(E/P_k)'=E'/P_k^2$ and $E'=-r^2K'$. For fields satisfying just Codazzi, add the last term of (1) to the right of (4). Equation (4) uses no division by a second-form entry.

On a constant-$K$ part the exact area gained equals one half of $E$ times the decrease of $\langle b,P_E^{-1}b\rangle$. In particular at the start of the R1405 hard belt the available quadratic amount per mode divided by the corresponding positive initial deficit is $E_0 k^2/(k^2-1+E_0)\ge4E_0/(3+E_0)>1.48$, with $E_0=1+(8/25)^2(11/4)^2=1.7744$. To determine the delivered amount one must insert the actual outgoing $b$. It may be read from $Db=r(l_q-pm)$.

A genuine regular polar disk with a round metric of any radius has $E=0$ and $\Omega=\pi$: (1) makes the area constant, and at the pole $|p|\to1$ and $S_q=O(r)$ for bounded shape fields, so its oriented area tends to zero. More generally these pole limits and $E\to0$ hold at any smooth regular pole. Consequently a full shoulder with $E>-3$ up to a round receiver, or a half-body with $E>-3$ reaching a regular pole, must satisfy
$$
 \boxed{\displaystyle\int r^2 K'(s)\,\|P_E^{-1}b\|_2^2\,ds
   =\pi(E_0-1)\sum_{k=2,4,\ldots}
        \frac{\alpha_k^2+\beta_k^2}{k^2-1+E_0}.}                   \tag{5}
$$
Insert (2) and the amplitudes $k(\alpha_k,\beta_k)/(k^2-1)$ of $b(0)$ into (4). The round portion has zero contribution. This constraint distinguishes different placements of the change in curvature for a fixed waist. Reaching $E=-3$ requires using the undivided (1) or separate compatible limits. For an actual rim one may also compute the area without integrating primitives: if $d_j$ are the complex Fourier coefficients of $r e^{iq}(pm+i l)$, then $d_0=0$ by the half-turn and $\Omega=\pi p^2+\pi\sum_{j\ne0}|d_j|^2/j$, with signed $j$.

## Quantitative bounds for the actual controlled family

Put $\phi_*=3\pi/8$. In each reflected quadrant the curvature radius goes from 1 to 8 in $[\phi_*-d,\phi_*+d]$, with the symmetric monotone switch of R1405. The correction $e$ is supported in $(.15,.95)$, has norm at most $.02$, and has zero zeroth, sine and cosine moments. Here $q(\phi)=r_0^{-1}\int_0^\phi\rho$. Since $L\,dq=d\phi$,
$$
 \alpha_2=\frac4\pi\int_0^{\pi/2}\cos(2q(\phi))\,d\phi .
$$
For the sharp unperturbed step the integral gives
$\alpha_2^\sharp=77\sin(3\pi/11)/(16\pi)$. The smoothing correction to $q$ vanishes outside the switch. On each half of the switch the absolute slope of this correction is at most $7/(2r_0)$, since the switch is monotone, symmetric and half height at the midpoint. Its total $L^1$ cost is at most $7d^2/(2r_0)$. The additional $q$ correction from $e$ vanishes at both ends of its support, has slope bounded by $.02/r_0$, and costs at most $.02(.80)^2/(4r_0)$. Using the Lipschitz constant 2 for $\cos(2q)$ gives
$$
 A_*=\frac{77}{16\pi}\sin\frac{3\pi}{11}-
 \frac8\pi\left(\frac{7d^2}{2r_0}+\frac{.02(.8)^2}{4r_0}\right)
 \ \le\ \alpha_2 .
$$
Over the whole stated width range this proves $A_*>1.1284$;
evaluating the unrounded bound gives $\Delta\ge\pi A_*^2/6>.6667$ and the right side of (5) $>.648$.

In the two long-axis arcs of half-angle $u=(\phi_*-d)/r_0$ the radius is at most 1.02. The two short-axis arcs of half-angle $v=8(\pi/2-\phi_*-d)/r_0$ have radius 8. These material endpoint angles follow from zero mass of $e$ and the symmetric switch. For $d>0$, $u+v<\pi/2$. The $G$-integral between any one long and one short arc is $\sin u\sin v$. The four such pairs and both orders in the symmetrised square give
$$
 I\ge4\sin u\sin v\,[8/1.02+1.02/8-2]>7 .
$$
Thus the actual $K_0=-(8/25)^2$ gives $\Omega''(0)>1.27$. All inequalities follow with $3.14159<\pi<3.14160$ and the alternating sine polynomial through degree seven at the lower arguments, as in the accompanying rational checker.

The signed work in (1) is the area balance in R938. The phase action in [exact-nearby R461](../../visible-flex-exact-nearby/results/R461-a-full-circle-phase-condition-for-positive-return-to-either-reflecting-waist.md) uses different angular primitives and different boundary data. The next section treats curvature transfer for the four independently controlled quadrants while retaining the first angular harmonic. The initial planar-primitive formulas (2)–(3) retain the half-turn hypothesis. Matching (5) and the signed area is a necessary global test. The full single-pose second-form return, the Cartesian closed body and its normal thickness remain separate requirements.

## All angular modes and the first-harmonic endpoint

The curvature-variation identity also has a form that uses no planar primitive. It applies to the four independently controlled quadrants of R1405. Use the same oriented $s,q,r,p,E,l,m,n$ and write $(f)_k$ for orthogonal projection onto the complete span of $\cos kq,\sin kq$, with unnormalised $L^2$ norm. A geodesic mirror waist with $m(0,q)=0$ propagates $\int m\,dq=0$ by Codazzi even if there is no material half-turn. Put
$$
 W=r(l_q-pm),\qquad d_k=k^2-1+E.
$$
In particular $W_0=0$. A direct differentiation with both Codazzi equations gives
$$
 W_s=(m_q+pn)_q-(p^2+rr'')m-p(n_q-2pm)
       =m_{qq}+(1-E)m,\qquad (W_k)_s=-d_k m_k.                 \tag{6}
$$
This linear, undivided equation remains true through every zero of $d_k$.

Where all relevant $d_k$ are bounded away from zero, define
$$
 {\cal B}=\pi p^2+\tfrac12r^2\|l\|_2^2-
              \tfrac12\sum_{k\ge1}\frac{\|W_k\|_2^2}{d_k}.
$$
The derivative of its first two terms is
$rp\int(ln-m^2-K)-\int Wm$. Equation (6) cancels this pairing on differentiating the sum. Since $d_k'=-r^2K'$, one obtains
$$
 {\cal B}'=rp\int(ln-m^2-K)\,dq
           -\tfrac12r^2K'\sum_{k\ge1}\frac{\|W_k\|_2^2}{d_k^2}.  \tag{7}
$$
Smooth fields justify termwise differentiation. Equivalently integrate finite Fourier sums, then use Parseval and the bounded multipliers on a compact nonsingular interval. In the half-turn case $W_k/d_k=-(P_E^{-1}b)_k$ and $\mathcal B$ is the left hand primitive in (4). Indeed $S=a e_r+b e_\theta$ gives $a=rl-b_q$ and $\Omega=\pi p^2+r^2\|l\|^2/2+\langle b,Db\rangle/2$.

For a general angular shape, suppose $E>0$ until the beginning $s_*$ of a true constant-curvature round-metric cap with regular pole, and suppose $E$ decreases to zero near $s_*$. Both choices allow general $K'$ farther upstream. On that cap $d_1=0$ and (6) gives a constant $W_1$. It vanishes there: $W_1=r[(l_q)_1-pm_1]$ tends to zero at the pole since angular projection onto $k=1$ has bounded derivative on that two-dimensional space, $|p|\to1$, and the second form is bounded. Consequently the complete first-harmonic condition is
$$
 \int_0^{s_*}E\,m_1\,ds=W_1(0)=(\partial_qL)_1.
$$
Also $\|W_1(s)\|\le (s_*-s) E(s)\sup\|m_1\|$ near this endpoint, so $\|W_1\|^2/E\to0$ and $W_1/E\to0$. Drop the identically zero $k=1$ term on the cap; (7) there still holds since $W_1m_1=0$. At the pole $r^2\|l\|^2\to0$, and $\sum_{k\ge2}\|W_k\|^2/d_k\to0$ by $d_k=k^2-1$, the bound $\sum\|(\partial_q l)_k\|^2/(k^2-1)\le(4/3)\|l\|^2$, and bounded $m$. Hence $\mathcal B=\pi$ there. The identical argument works for $E>0$ decreasing to zero at a regular pole itself. Without monotonicity, the matching of the divided first-harmonic term at a zero of $E$ requires a separate limit; (6) remains available.

At the waist $W_k=(\partial_qL)_k$ and $\bar L=1$. For a genuine immersion, integrating (7) now yields
$$
 \int_0^{s_*} r^2K'\sum_{k\ge1}\frac{\|W_k\|_2^2}{(k^2-1+E)^2}\,ds
  =(E_0-1)\sum_{k\ge1}\frac{\|L_k\|_2^2}{k^2-1+E_0}.            \tag{8}
$$
For a regular polar endpoint without a round tail use it for $s_*$. Formula (8) includes the actual first angular harmonic. The same $\alpha_2$ lower bound follows by summing the $|\cos 2q|$ variation estimate on all four quadrants against the common sharp-step reference. Each control has zero mass in its own quadrant and obeys the same $L^1$ estimate there. Thus the right side of (8) is $>.648$ for these inputs as well. This extension addresses signed curvature transfer; the initial planar-primitive formula (2) and square (3) still use the stated half-turn hypothesis.

For monotone $K$, $-dE/E_0$ is a probability measure on the interval of change. Even for a fully nonlinear immersion, the average of $B=\sum\|W_k/d_k\|^2$ in that measure divided by $B(0)$ is a weighted average of
$$
 \frac{(E_0-1)(k^2-1+E_0)}{E_0 k^2}.
$$
For the half-turn input this lies between $.436$ and $.522$. The first harmonic of a general input has its own larger ratio. This calculation uses the actual full-circle shape at every latitude where $K$ changes.

## Rational checker and execution scope

The accompanying source [`d2_sg_signed_area_budget.py`](../computations/reverse_6b811939/d2_sg_signed_area_budget.py) uses only Python standard-library fractions and factorials. Its UTF-8 SHA-256 is `fa512500a8ad3771f19eb7b15245b6a6adc485842a36b00ddc34dfacedcd7324`. Run `python3 computations/reverse_6b811939/d2_sg_signed_area_budget.py` from this topic directory. The proof above is an exact rational inequality, with Machin bounds on pi and alternating lower bounds for sine.

While the native execution host returned 502 before process creation, the same rational operations were actually evaluated with reduced BigInt fractions in V8. Their five floors in units of 1e-9 were respectively 1128487763, 666794430, 7098031313, 1289702068 and 648917904. This is a record of that rational evaluation, not a claim that the Python command or a new complete closed-surface construction ran. On recovery at 02:37 UTC the exact published Python checker actually exited 0. Its five stdout lines were identical to the values above: 177 UTF-8 bytes, SHA-256 `eb22808d9a222443e6c1ea6ea81473636c74347e00f78554190c0a938b2cc19e`. This native run is the full rational check, not a closed-surface construction.
