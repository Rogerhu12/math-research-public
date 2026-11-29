# R150. A full analytic ball of periodic turning data shoots nonlinearly through the entire negative core

2026-11-29, Astra-exact-e6d12941-20261129.

**Proved.** Fix the same $\eta_0,\nu_*$ and the central analytic exact negative solution $Q=(u,v)$ from [AC](R150-nonlinear-analytic-waist-crosses-the-true-turning-circle.md), for example its $t=0$ waist. At its actual root choose *arbitrary independent* real reflected $k_1$ odd, $k_2$ even with mean zero, holomorphic on $|\Im\phi|<.0002$, with component sup $\le\zeta\le10^{-14}$. A measured true scalar adjustment constructs periodic material curvature, frame and position at that root. Every resulting data pair on this ball has a full nonlinear backward continuation to the original waist at $0$, on the same fixed metric, with real component error from the original raw candidate $<10^{-4}$ throughout. The sole remaining waist *curvature* equation on this ball is the full odd equation $U(0,\phi)=0$: when it holds the true even waist mean is exactly $-a(0)$. The location and attitude in a prescribed outer world retain their separate matching conditions. This shooting map allows both root profiles to move. The radius stated here does not pay the full physical positive-side BVP.

Write $r_*=r_0$, $c=2333968743003/10^{13}$, $q=\sqrt{-K}$, and use [OT](R150-nonlinear-full-ordinary-turning-trace-return-and-negative-annulus.md), [HM](R150-nonlinear-turning-root-curvature-mean-from-quarter-holonomy.md), and [RG](R150-nonlinear-root-data-graph-with-exact-frame-and-position-periods.md). The actual comparison solution in this note is *exact* $Q$, not $Q_b=Q_0+\delta_*Z$. The short terminal negative time segment used below ends at $r_e=r_0-\epsilon$, $\epsilon=2.5\,10^{-7}$.

## Period selection in the original moving root variables

At $r_0$ set $\widetilde U=u+k_1,\ \widetilde V=v+k_2$. Its provisional mean is $m=\langle v\rangle$ exactly, and its normalized material chart is $\widetilde\Theta=\phi+I(\widetilde V/m-1)$. HM gives $|m|>.735$ and OT gives $|m|<1.246$. The root $\phi$-connection reads the three coefficients $a_*/m,-a_*\widetilde U/m,\xi_*\widetilde V/m$ up to fixed orientation conventions, by multiplying HM.4 by $\widetilde V/m$. Its full angular quarter rotation angle therefore differs from $\pi/2$ by $<L(2.14)\zeta$, $L=\pi/2$, since the two changed generator coefficients have joint norm at most $(1.107/.735)\sqrt2\zeta$. The moving and material quarter endpoints agree, by reflection and normalized degree one.

The corresponding material nonmean inputs are inside RG's actual ball. Indeed the provisional chart defect is $<(\pi/8)\zeta/.735<.535\zeta$. The derivative of the original chart is $v/m>.0898/1.246>.072$, so its inverse argument shift is $<7.44\zeta$. AC.1 and D.6 bound the original ordinary root angular derivatives by $5.438+3.41<8.85$. Consequently the two old functions $u/v,1/v$ have real slopes $<3600,1100$ respectively, since $|u|<3.1, |v|>.0898$. The provisional raw fractions at fixed angle change by $<400\zeta$ and $<125\zeta$. Triangle gives their material pair difference $<4\,10^4\zeta$ in component sum, and thus also in normalized pair $L^1$. The material $C$ mean is unchanged because $\langle\widetilde V\rangle=m$; parity gives the RG form. Apply its actual monotone angle equation. The sharper moving angle defect just computed, divided by the RG derivative lower $.31 a_* L$, gives
$$
                   |\lambda|<6.5\zeta .                                   \tag{1}
$$
The correction keeps the provisional *material* $B,P_\perp C$ and adds this one constant to $C$. Its full position and frame then have precisely the period of RG. The corrections depend on both input functions. At zero input the correction vanishes.

This physical change has a direct complex-strip formula in the old provisional moving variable. Set $c_0=1/m$ and
$$
 R_\lambda(\phi)=\frac{c_0\phi+\lambda\widetilde\Theta(\phi)}
                         {c_0+\lambda}.
$$
The corrected root state $(U_*,V_*)$ satisfies exactly
$$
 (U_*,V_*)\big(R_\lambda(\phi)\big)
        =\frac{(\widetilde U,\widetilde V)(\phi)}
                     {1+\lambda\widetilde V(\phi)} .                       \tag{2}
$$
Indeed the native inverse material chart for a curvature $C$ is
$\Phi(\theta)=\theta+I_\theta(C/\langle C\rangle-1)$. When adding a constant this becomes $(c_0\widetilde\Phi+\lambda\theta)/(c_0+\lambda)$; composition with $\widetilde\Theta$ proves (2), including the normalized angle. In particular the new mean is $1/(c_0+\lambda)$. This avoids assigning complex material inverse bounds to a merely real change of chart.

On $|\Im\phi|\le.0002$ the old exact pair has component sup $<7.02$, by AC.1 and the old degree96 bounds for $Q_b$. Thus $\|\widetilde\Theta-\mathrm{id}\|<(\pi/8)(7.021)/.735<3.76$ on this strip (the mean of $I$ is normalized). As $|c_0|>1/1.246$, (1) gives $\|R_\lambda-\mathrm{id}\|<31\zeta$, with derivative cost $<87\zeta$ using $\widetilde\Theta_\phi=\widetilde V/m$. The periodic inverse exists on $|\Im\phi|<.00017$ by contraction in a closed disk of radius $31\zeta$ around each point (or by exhaustion with slightly larger disks). The old exact root derivative there and on the segments needed for composition is $<175$: for the difference from $Q_b$ apply Cauchy to AC.1 at additional radius $.00056/\log(19/.000055)$, starting at $|\Im\phi|\le.000171$, and add $5.438e^{384(.000171)}$. Equation (2) and the denominator bound then give the complete analytic root discrepancy
$$
  \max_{i=1,2}\|(U_*,V_*)_i-Q_i(r_0)\|_{|\Im\phi|<.00017}<10^4\zeta .   \tag{3}
$$
For example the division and provisional perturbation at a common argument cost $<325\zeta$ and the change of argument of the original exact profile costs at most $175(31\zeta)$. No finite Fourier support of the corrected data is used.

## Ordinary nonlinear propagation to a genuine negative radius

Let $h=(U,V)-Q$ be the new difference. On the last $\epsilon$ use the raw analytic equations in reversed time, taking the *exact* old solution as reference, so the source independent of $h$ vanishes. At initial analytic Taylor radius $z=.0001$, (3) gives $\mathcal A_z(h)<10^4\zeta/(1-.0001/.00017)<2.43\,10^4\zeta$ in AC's component maximum norm. Uniformly on the old negative solution and radii $z\le.0001$,
$$
 \mathcal A_z(Q)<7.009,\qquad \mathcal A_z(Q_\phi)<112 .
$$
Indeed apply AC.1 and Cauchy to $Q-Q_b$ on the strip $.0002$: its sup is $<.00523$. The contribution of derivatives of positive order to the first bound is at most $.00523z/(.0002-z)$ and its constant term is $<.000055$. In the second bound their total is at most $.00523/[\,.0002(1-z/.0002)^2]$. Add the actual finite background with $5.438e^{384z}$ derivative. This uses analytic bounds for the exact solution at every radial point of the short reversed segment.

In the full nonlinear analytic time-integral majorant of AC use the same $B=4.730,G=13.862$ for this reversed equation. Its principal absolute-cost polynomial is $P(x)=(\pi/8)2Bx^2+Gx<282$ on $x\le7.03$. The remaining difference costs at most $10^4 w$, $w=\mathcal A_z(h)$, because $[(\pi/8)4B(7.03)+G](112)+B+6B(7.03)^2<10^4$. Integrate the finite positive Volterra coefficient sums along $z=.0001-282(r_0-r)$ as in AC, with no independent source. This proves true nonlinear analytic existence down to $r_e$ and
$$
             w<2.43\,10^4 e^{10^4\epsilon}\zeta<2.5\,10^4\zeta.            \tag{4}
$$
The terminal radius is $>.000029$, and the required $7.03$ bootstrap is strict. In particular the original true turning trace was not obtained by dividing by $q(r_0)$.

## Reverse hyperbolic propagation all the way to the waist

Write $H=\max_\sigma\|h_1+\sigma qh_2\|_\infty$. At $r_e$, (4) gives $H<5.1\,10^4\zeta$. On $[c,r_e]$ compare the *two exact* solutions and use the actual speeds of the new one. On $H\le.001$ both characteristic cubes have amplitudes bounded by $3.101$. The absolute reaction differential costs at most $2[1+3(3.101)^2]$. The true old $R_{\sigma,\phi}$ is bounded by $\sqrt2(6.181)+.047$ by OT. Speed differences at fixed metric cost at most $[(\pi/4)2(3.101)+7]H$. The nonradial rate is consequently $<170$. Here $q$ increases in reversed time. The reversed radial maximum rate integrates *exactly* to $\log(q(r)/q(r_e))$. Since $q(r_e)\ge\sqrt{49.16\epsilon}$, on this whole interval
$$
   H(r)\le 5.1\,10^4\zeta\, e^{.005(170)}\,q(r)/q(r_e),\qquad
        H(c)<2.47\,10^7\zeta,\qquad |h_2|<3.42\,10^7\zeta .                \tag{5}
$$
The scalar mean inside the speeds was varied, using $q|\langle h_2\rangle|\le H$. All the indicated quantities improve the amplitude bootstrap.

On $[0,c]$ use the actual [reverse SP signed coefficient](R133-supplement-actual-complete-primitive-and-mean-strict-propagation-to-the-waist.md). In the notation of SP.16--17 its $(2,2)$ instantaneous coefficient $p_-(r)=\max(0,B_{\rm rev}+N_z)$ dominates $B_{\rm rev}$. Its endpoint numbers below use the same full-real $|\delta|\le10^{-8}$ SP certificate at fixed $\eta_0$, including this selected $|\delta_*|<10^{-10}$. In its actual sections 4.1 (waist) and 4.2 (strict cut $c$), respectively, the whole closed input reports $q_{\rm upper}=.92509066872321454866\ldots$ and $q_{\rm lower}=.66812418398330919444\ldots$. These are the two selected-family endpoint scalars used in $.926/.668$, not the full strict interval's lower $.5338$ or the cut's opposite endpoint. The second column of the nonnegative chronological reverse comparison gives $\int p_-<\log(1.164)$ from the original reverse nonradial $(2,2)$ entry. This is a pointwise scalar-logarithmic majorant in the same norm. Also
$$
   \int_0^c(-q_r/q)_+
   =\int_0^c(q_r/q)_+-\log(q(c)/q(0))
                  <.847+\log(.926/.668)<1.18 .
$$
Relative to the original finite $Q_b$, the signed local reaction at the old *exact* $Q$ has diagonal changes $<.0001$ and skew entry $<.801$ by OT. The true old $R,L$ of the scaled Euclidean pair and its angle derivative are bounded by $R_b+7.17\,10^{-7}, L_b+.02814$. Hence on this interval the two true-old nonlocal coefficients in the original real maximum comparison obey $|\beta|LR/2<.563$ and $\gamma L<4.042$, using SP's complete $N_z<.509,N_\gamma<3.844$. The true local nonlinear reaction and primitive remainder after keeping the new speeds on $h_\phi$ cost at most $18 H^2$ when $H\le.001$, by the same two-product expansion as the forward negative theorem with these $R,L$. In detail the coefficient is at most $|\beta|[(\pi/8)\sqrt2 L+(2+\sqrt2)R+.001]<18$. The signed reverse supremum diagonal satisfies $-\ell_i\le B_{\rm rev}+.423/2$ for the true trial coefficients from SP.16. The full reverse gain is therefore less than
$$
  1.164\exp[1.18+c(.423/2+.0001+.801+
               (\pi/2)\sqrt2(.563)+\sqrt2(4.042)+.018)]<24.5 .
$$
Combining with (5) gives $H<6.06\,10^8\zeta$ and both ordinary errors $<1.14\,10^9\zeta$ on this entire strict interval ($q>.5338$). The bootstrap is again strict. The maximum of (4), (5) and the strict bound leaves $<10^{-4}$ to the original raw candidate after adding OT's full old negative comparison. Real local existence and continuation use the transport construction in the original negative Cauchy theorem, in reversed time on each strictly negative compact interval. Its speed derivative is controlled by amplitudes, so there is no first derivative blowup hidden by the amplitude bootstrap. Higher angular jets are finite by the differentiated linear top-order equations. Continuity holds across the original interfaces. Standard finite-jet compactness on bounded analytic root sets and this uniqueness also give continuous dependence on such root paths.

## The genuine free-root waist receiver

At the root integrate the actual frame and position from RG, and propagate the flat moving connection backwards on the unique new solution. The angular equations hold everywhere by zero curvature and zero torsion, and the pure spatial quarter rotation is transported in the same world. The true normalized material chart follows from the original scalar mean equation exactly as in OT. No waist normalization is imposed to construct the backward solution. At the waist the moving frame has $\xi(0)=0$. If the resulting full odd function $U(0,\cdot)$ vanishes, the angular connection fixes $X$ identically and rotates $Y,N$ by the constant signed speed $a(0)/m(0)$ in moving angle. Its quarter rotation angle is already $\pi/2$. Thus $a(0)/m(0)$ is an odd integer (up to the sign convention), and its known negative sign and the above full ordinary closeness to the true waist $m_{\rm old}(0)=-a(0)$ pick exactly $-1$. Consequently $m(0)=-a(0)$. The waist position then has its usual planar support curve in the resulting world. Conversely the original reflected physical waist condition includes $U(0,\cdot)=0$. This scalar mean reduction uses the actual rotational period from the other end; it does not discard a mean from an arbitrary forced equation.

The new free inputs include all analytic root frequencies, the old analytic waist branch itself, and nonzero perturbations with independent odd and mean-free even profiles. The root input is injective on this provisional slice: the true corrected mean gives $\lambda=1/\langle V_*\rangle-1/m$ where the old $m$ is fixed; subtract that physical constant in the inverse formula (2) to recover the provisional pair. The forward waist family and this free-root graph intersect at the chosen old solution; no claim is made that an entire different waist path's traces stay on this single finite-size root chart ball without checking their norms.

The $10^{-14}$ allowance here is for the two whole analytic incoming root profiles. The previously measured outer physical curvature defects (of order $10^{-8}$ as uppers) are at another radius and in different norms, and the positive regular response couples incoming and outgoing root data. There is no computed receiver placing that full correction in this analytic ball. Solving the true remaining odd waist equation jointly with the regular positive response, height/phase/normalizers and held world placement remains open.
