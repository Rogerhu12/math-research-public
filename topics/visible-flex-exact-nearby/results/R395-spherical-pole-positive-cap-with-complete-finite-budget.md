# R395. A positive cap with a spherical pole and a complete finite geometric budget for the single mixed-row test

**Proved on the frozen finite waist.** Fix the seven-term R392 waist and its actual completely developed negative body through the true root. The cap below has exactly the required metric two-jet there, a smooth positive pole, and length $<1.686$. Its interior cofactor bound is $<53.69$. Consequently, **if its R393 genuine projected-cap responses satisfy the single whole-function convergence (6), the same example gives every requirement of the main problem** after the specified cylinder insertion and four stationary marks. Convergence (6) remains open. This cap changes the original positive oscillator, so mixed-row diagnostics for other cap metrics do not establish (6).

The seven coefficients in $\psi(r)=r+\sum_{j=1}^7 e_j\sin(2jr)$ are the decimal rationals
$$
 (.025787485927693726,-.01396476898176856,-.009436620122505223,
 -.004508596104744795,-.0004251855697270804,.002526516656604447,
 .0006175430231490779).
$$
The R388 normalized triangle with exponential convolution radius $.022$ is $f$, $m=\langle f\psi'\rangle$, and $\rho(\psi)=1+.15(f-m)/(1-m)$. Set $H=.32,\ c=2/3-.0000993993685275221$, taking $H$ here as the meridian scale. R392 and its frozen-input supplement supply the genuine full negative surface at these values. R394 supplies $V_*<\arccos(1/3)$ there. The positive-cap estimates below also hold for the unshifted $c=2/3$; the final four geometric comparisons here are for the specified seven-term waist.

## The radial metric from the actual root to a regular pole

Let $a_*,\sigma$ be the actual root radius and slope from that negative body. Measure $s$ from that root toward the new pole. Set $a(0)=a_*$, $a_s(0)=\sigma$, and evolve $a_{ss}=-K(s)a$. All numbers in the following formula are exact decimal rationals. Let $S(t)$ be zero for $t\le0$, $10t^3-15t^4+6t^5$ for $0<t<1$ and one for $t\ge1$. Let $S_\epsilon(t)=\int S(t-\epsilon u)\eta(u)\,du$ with $\epsilon=10^{-12}$ and $\eta$ the normalized nonnegative even smooth kernel proportional to $\exp[-1/(1-u^2)]$ for $|u|<1$ and zero elsewhere. Write
$$
 \begin{aligned}
 w&=.2225,\quad p=.325,\quad F=.025,\\
 P(s)&=6.7s+4s^2+90s^3,\\
 W(s)&=S_\epsilon((s-.015)/.16),\\
 E(s)&=1-S_\epsilon((s-p-2.5w)/(.8w)),\\
 K_A(s)&=(1-W)P+W\{F+A\,e^{-((s-p)/w)^2} E\}. \tag{1}
 \end{aligned}
$$
In particular this smooth $K_A$ has a simple zero with derivative $6.7$ at the root, is everywhere positive for $s>0$, and equals $F$ on $s\ge\tau=1.05930$. On $0\le s\le\tau$ the accompanied exact interval calculation gives $a>0$ for every amplitude $3.3665\le A\le3.3670$, and $a_s(\tau)<0$. The energy $\mathcal E(A)=a_s(\tau)^2+F a(\tau)^2$ obeys, at the two endpoints on the frozen true root,
$$
 .999839<\mathcal E(3.3665)<.999841,\qquad
 1.000231<\mathcal E(3.3670)<1.000234 .
$$
Continuous dependence of the scalar ODE supplies an amplitude with $\mathcal E=1$. To fix one choice take the least such amplitude in this compact interval. On the constant-curvature tail the exact solution through its first zero at $L$ is $a(s)=\sin(\sqrt F(L-s))/\sqrt F$, since $a>0$, $a_s<0$ at $\tau$ and the energy equals one. The pole is a genuinely smooth spherical neighborhood. At the root $a,a_s,a_{ss}$ agree with the retained negative metric, and $-\sigma$ is the positive polar outward slope. On the whole fixed positive disk,
$$
 L<1.6856,\qquad \sup_{s>0,\ s<L}(4K-\Delta K/K)<53.69. \tag{2}
$$
For the unshifted $c$ the endpoint energies instead lie in $(.999850,.999853)$ and $(1.000242,1.000245)$, with the same strict length and cofactor bounds. Neither argument uses an artificial terminal small circle.

## An integer enclosure for the meridian

The accompanying standalone [R395-positive-cap-budget.mjs](R395-positive-cap-budget.mjs) uses integer interval endpoints on a $10^{30}$ scale, rounded outward at every operation. The script runs using Node with no external packages. From the regular oscillator $Z=\sum z_j x^{3j}$ and $x_*=c^{1/3}$ it uses
$$
 z_0=1,\quad z_{-1}=0,\quad
 z_j=\frac{(9/4)(z_{j-2}-cz_{j-1})}{(3j)(3j-1)},\qquad
 V=-2x_*^2\sum_{j\ge1}jz_jc^{j-1}.
$$
Thus $a_*=1/Z(x_*)$, $\sigma=V/\sqrt{H^2+V^2}$. From $j=1,2$ and the recurrence $|z_j|\le 2^{-j}$ for all $j$; after 80 terms both series tails are smaller than $10^{-30}$ for $c\le2/3$. Integer root bisection encloses every square and cube root. The signed physical derivative of the negative curvature at the root is $2cH^2 Z^6/(H^2+V^2)^{5/2}<6.68$, also checked by the same endpoints.

The grid step is $h=1/20000$. Each original cutoff and its first two derivatives are enclosed on the cell extended by $10^{-12}$ times the relevant cutoff width at both ends. This encloses their actual mollified values and derivatives by unit mass and positivity. The quintic is increasing, with derivatives $30t^2(1-t)^2$ and $60t(1-t)(1-2t)$ on $[0,1]$ and extended by the constant endpoint jets. For $0\le z\le12$, the degree-30 Taylor expansion for $e^{-z/32}$ has remainder $<10^{-30}$, and five interval squarings give the Gaussian. Evaluation at the two endpoints of the squared argument uses monotonicity. The linear decomposition of $K_A$ into its base and amplitude coefficient is retained for the three concurrent amplitude intervals: the two endpoints and their full hull.

For the material integration write $l=a_s$. On each cell the proposed envelopes $a_i+h[-2,2]$, $l_i+h[-8,8]$ enclose the flow: the checker verifies $|l|<2$, $|Ka|<8$ inside the testing ranges, so first exit gives both enclosures. The Taylor steps through quadratic order at the left endpoint have remainders bounded by the interval third and fourth derivatives of $a$, respectively, times $h^3/6$. These derivatives are
$$
 a'''=-K'a-Kl,\qquad a''''=-K''a-2K'l+K^2a .
$$
The full amplitude enclosure uses $\Delta K=K''+(l/a)K'$. If its cell lower bound is nonnegative then $4K$ already bounds $4K-\Delta K/K$; elsewhere division uses a strictly positive lower bound on $K$. On the spherical tail the bound is simply $4F$. Lastly $L=\tau+\arcsin(\sqrt F\,a(\tau))/\sqrt F$. For $z=Fa(\tau)^2<1$, $\arcsin(\sqrt z)/\sqrt z\le 1+z/6+3z^2/40+z^3/[7(1-z)]$ by its power series. This proves (2) without a floating root finder.

## The one present mathematical gap

For the fixed positive disk (1), on each polar subdisk $r\le R_j$ with $R_j\uparrow L$ prescribe the R393 chart input $P_{\ge4}T_{\gamma,*,j}$ computed from the same genuine negative root:
$$
 C_*=-C_b>0,\qquad B_*=M_b,\qquad
 A_{*,j}=(K_j+B_*^2)/C_*,\qquad
 T_\gamma=A\sin^2\gamma-2B\sin\gamma\cos\gamma+C\cos^2\gamma .
$$
Here $K_j=K(L-R_j)$ and $\gamma$ is exactly the odd angular direction from R393. These are smooth fixed-function projected data for actual positive disks with full periods. All the single-circle hypotheses of R393 carry over: the positive-pole metric is smooth, its root is simple with the same radius, slope and second jet, its global cofactor supremum is finite by (2), and the gap and quarter-variation inequalities concern the unchanged negative donor. Write $B_j$ for the actual remaining physical mixed traces of that chart. The sole unproved condition for this sufficient construction is that there are such $R_j\uparrow L$ with
$$
                   \|B_j-B_*\|_\infty\longrightarrow0 . \tag{6}
$$
If (6) holds, R393 and R373 give a true $C^2$ match, with the cap defined on the whole disk through the pole. The uniform theoretical shape bound on the prelimit caps need not be less than $7.5$. On the **actual matched limit** the largest eigenvalue at the boundary is at most the R392 full shape bound $6.866$. There $K=0$, hence the nonnegative trace equals that largest eigenvalue. If the trace achieves its global maximum in the interior, the Codazzi cofactor maximum estimate of R367 gives its square at most (2). It follows that everywhere on this actual cap
$$
             \|\mathrm{II}\|_{\rm op}\le\max(6.866,\sqrt{53.69})<7.33 . \tag{7}
$$
This argument uses the true boundary rows furnished by (6).

## All geometric and marking requirements on the same conditional object

Take the R390/R392 insertion with $h=.650$, phase $\alpha=.880$, and negative-sector depth $x=.197$. The real frozen root has every horizontal radius in $[1.036,1.250]$, at least one radius at least $1.151$, and height at most $.479$. The matched positive disk has increasing inward-conormal height on the rim. Its interior height critical points are nondegenerate extrema by positivity and have index $+1$, so the disk index gives its unique maximum at the symmetry-fixed pole. Its height after insertion is at most $.804+\sqrt{1.690^2-1.151^2}$. A point on a positive meridian has sum of distances to its own rim point and the pole at most $L$. At radius $2.091$ the checker minimizes the two separate admissible distance bounds on 6400 intervals of horizontal radius, using the translated rim height $\le.804$ and that pole-height bound. It obtains a sum $>1.69024> L$ throughout the upper hemisphere. The root starts inside that sphere; hence its cap stays inside. The retained negative belt and inserted cylinder are also inside by the R392 bounds and reflection. Thus $D\le4.182$ directly.

The R392 frozen aperture exceeds $1.02610$ and its whole support difference from the pure $e=.02$ input is at most $.001402$. The true fixed-sector cost in the R390/R392 construction satisfies
$$
 \alpha+1.64x^{3/2}<1.023399,\qquad
 \operatorname{diam} H_{\rm grip}\ge.650+.957(.197)=.838529>.2(4.182).
$$
The midplane estimate for the complete images is at least the minimum of $.325$ and
$$
 .15\!\left[2.72\sin(.44)\cos(.5)+
 \tfrac23(.96)(1.129)\sin(.88)\sin 1-
 \frac{2(.871)/63+.0456/3}{.9772}\right]-4(.001402)>.21061>.05(4.182).
$$
The checker verifies the finite trigonometric comparisons with rational Taylor lower bounds. This uses the full support error and the whole opposing cap comparison of R390, rather than a single moved point.

On the actual positive cap definiteness implies $|K/k_h|\le\|\mathrm{II}\|_{\rm op}$ at the regular horizontal levels in the R364 convention. On the same genuine negative belt the R392 bounds are $\|\mathrm{II}\|_{\rm op}<6.866$, $|K/k_h|<2.575$, with increasing height and the correctly signed projected levels. The two reflected root heights are separated by more than $2(.13)$: already $s_x\ge3H/2$ as $Z\le1$, and the R392 meridian tilt $<.738$ gives $z_s\ge1-.738^2/2$ up to the root $x_*>.87$. By R364's convex horizontal level and both signed-normal-layer argument the complete reflected embedding has reach at least $.13$, since $.13(7.33)<1$. R385 preserves this full tube after cylinder insertion. The margin $.13>.03(4.182)=.12546$ allows the stationary marks.

Finally, every failure of local $C^4$ of this unmarked surface lies on a whole seam. Off the seams the negative development and the positive disk are smooth, including the positive pole. Across the root all points fail local $C^3$: the one-sided intrinsic curvature derivatives are $<6.68$ and $6.7$ in the same meridian direction. The two cylinder rims similarly have unequal one-sided curvature derivatives, as the original waist has a simple one-sided zero. On the open fixed cylinder subpatch, the four small R385 singular germs with distinct exponents may be placed at affinely independent stationary centers, away from the diameter witnesses. Their common material two-jets, the strict displacement, grip and reach margins, and the isolated germ labels give the single exact metric family, $\delta_E>0$ including reflections, and every required marked ratio as in R385. All assertions about that closed family are conditional on (6).


## A longer cylinder with its entire grip on the circular arc

For the same frozen seven-angle donor and positive metric one may instead take cylinder height \(h=.900\) and phase \(\alpha=.940\). The same bounds apply to the [finite-order alternative waist](../notes/2026-12-05-a95a6ced-finite-order-waist-control-input.md) with the support adjustment specified below. Each conclusion about a closed body assumes a complete positive match for the very waist under consideration.

Increasing the centered straight cylinder from \(.650\) to \(.900\) adds \(.125\) to each half. Move each new end body back by that distance, and project the height of every cylinder point to the old height interval, leaving its horizontal position unchanged. This maps the new initial image into the old one at pointwise cost at most \(.125\); hence \(D\le4.182+.250=4.432\). For the alternative waist the same old diameter follows from the \(6400\)-cell focal lower bound above: its root-radius interval widens by at most \(10^{-5}\), while its guaranteed extreme radius decreases by at most \(10^{-5}\). As \(1.151/\sqrt{1.690^2-1.151^2}<1\), the resulting pole-height upper bound increases by at most \(10^{-5}\). Each of the two distance terms is 1-Lipschitz in the corresponding perturbed gap. The sum loses at most \(.00002<.00024\).

The true normal-angle circle width exceeds \(1.02610>\alpha\). On a closed subarc of positive width common to all phases the circular motion cancels pointwise for the entire height of the straight cylinder. Taking that subarc together with both cylinder end levels gives a fixed set with nonempty interior and diameter at least \(.900>.8864=.2(4.432)\). No negative-side characteristic foot is used in this grip.

For the complete held distance use the same two opposing supports at offset \(.5\) and distance at least \(h/2\) from either cap. Write \(w=.001402\) for the frozen support discrepancy from the pure waist, or \(w=.001412\) when including the additional \(10^{-5}\) support change. The lower bound is the smaller of \(.450\) and
\[
 .15\left[2.72\sin(.47)\cos(.5)+
 \tfrac23(.96)(1.129)\sin(.94)\sin(1)-
 (2(.871)/63+.0456/3)/.9772\right]-4w .
\]
It exceeds \(.2236225\) on the frozen waist and \(.2235825\) on the finite-order alternative; the required value is \(.2216=.05(4.432)\). The [standalone rational check](R395-long-cylinder-scalars.py) uses the alternating sine and cosine polynomials through degrees seven and six.

The two pre-insertion root heights are separated by at least \(2(.87)(1.5)(.32)(1-.738^2/2)>.6\). With \(r=.135\) one has \(2r<.6\), \(r(7.33)=.98955<1\), and \(r>.13296=.03(4.432)\). The complete signed-level argument above therefore gives this radius before insertion, and R385 transfers it through the longer cylinder. The stationary-mark construction applies on the frozen matched body under the same germ conditions as above. For a changed finite-regularity waist its own germ conditions must also be verified if those marks are used.

The standalone long-cylinder Python source was run once natively after executor recovery on 2026-12-05 at 00:01 UTC and exited zero. Its SHA-256 is `16ee904f73f362c2447717a41f7cc9d1dcdd8c4da4d50ac5af442aea7770edb2`, and its complete stdout SHA-256 is `36b041332bf21c16b4d3c8bde89b97f8de55d2a8e201ccdc270775b1302131f4`. No prior successful ODE or focal certificate was rerun. The finite-order waist note now also proves its strict negative interior is $C^4$, so its same conditional four-mark construction is justified.

## The same geometry for a changed positive metric

**Proved sufficient bounds.** Retain the exact frozen negative body and its entire root curve, and suppose a different positive polar metric has the same root metric two-jet and admits a complete $C^2$ match by a genuine positive disk of the preceding construction. Assume that this disk has inward meridian length $L<1.690$, a regular positive pole, the same two material reflections, and
$$
                 \|\mathrm{II}\|_{\mathrm{op}}<7.34.
$$
Then the unchanged long cylinder $h=.900$ and phase $.940$ still give
$$
 D\le4.432,\qquad \delta_{\mathrm{hold}}>.2236225,
 \qquad \operatorname{diam}H_{\mathrm{grip}}\ge.900,
 \qquad \operatorname{reach}\ge.135.
$$
These statements concern the resulting genuine matched object, not the existence of a match for the changed metric.

Here the fixed negative root supplies the same inward height direction, horizontal winding and strict quarter bound as above. Positivity and the disk index again identify the unique height maximum with the pole. After the shorter cylinder insertion its height is at most $.804+\sqrt{1.690^2-1.151^2}$: use the guaranteed root point at horizontal radius at least $1.151$ and the meridian of length less than $1.690$ from that point to the pole. For every other cap point, its distances to its own root point and to the pole have sum at most $L$. The already proved 6400-cell focal comparison used exactly the upper length $1.690$, the stated pole-height bound, and the fixed root-radius interval $[1.036,1.250]$. Its lower bound $1.69024$ on the sphere of radius $2.091$ therefore still rules out a first crossing. No coefficient of the former positive curvature profile enters this comparison. It gives the same diameter $4.182$ before lengthening the cylinder, hence $4.432$ afterwards.

The complete held-image support comparison and the circular grip use only the unchanged negative waist, circle width, support discrepancy and cylinder height. Their earlier lower bounds consequently remain literal. For the signed normal layers, the positive disk satisfies $|K/k_h|\le\|\mathrm{II}\|_{\mathrm{op}}<7.34$ by definiteness. The negative estimates and the root-height separation $>.6$ are unchanged, while
$$
 .135(7.34)=.9909<1,\qquad 2(.135)<.6,
 \qquad .135>.03(4.432)=.13296.
$$
The same R364 signed-level proof and R385 cylinder insertion thus give the claimed full tube at every phase. The strict grip and held inequalities are $.900>.2(4.432)=.8864$ and $.2236225>.05(4.432)=.2216$.

If the changed positive metric is smooth away from its root and its inward curvature derivative there stays strictly above the negative derivative, which is $<6.68$, the same entire-root failure of local $C^3$ distinguishes it from the four stationary isolated marking germs. The original arbitrarily small marking argument therefore retains all three strict ratios and gives $\delta_E>0$ including reflections. In particular a family with root derivative $6.7+8.3t$, $0\le t\le1$, satisfies this seam hypothesis. Its length, shape and complete match must still be proved for the very parameter selected; this paragraph does not transfer any circular-curvature response from one metric to another.
