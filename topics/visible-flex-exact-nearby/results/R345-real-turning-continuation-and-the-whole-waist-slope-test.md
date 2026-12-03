# R345. Real continuation of the genuine positive body across its turning circle and a whole-waist slope test

Fix the [R276](R276-the-unforced-positive-body-at-its-own-split-selected-far-parameters.md)/[R282](R282-prescribed-even-root-data-and-connected-fibers-of-finite-positive-readouts.md) selected interior metric and its regular exterior for each admitted solution. Write $a=r_*$ for the true turning radius, $c=.2333968743003$, $t=a-r$, $q=\sqrt{-K}$ and $Q_b$ for the selected continuous trial. For every compact parameter set of R282 the *same* genuine unforced solutions admit unique actual negative continuations on a common interval $[a-T,a]$ for some $T>0$. With their given exterior these form a compact graph in the original positive topology and $C_r C^1_\phi$ on the new closed interval. The scalar mean, both root functions, the regular end, and its transported physical quarter rotation and position period persist. This reverse continuation uses finite real regularity.

For each of the original R276 solutions at zero nonmean root shift let $k=(T^+-Q_b)(a)$. A sufficient additional condition for the same solution to continue through the **entire** negative core, with the actual periodic waist in the WAISTCOER regime, is
$$
                 \|\partial_\phi k_1\|_\infty\le 7.                       \tag{1}
$$
Its ordinary $k_1,k_2$ and $\partial_\phi k_2$ costs are already paid. The derivative in (1) belongs to the unforced positive endpoint. The present argument does not bound its value by (1).

## Local passage with finite differentiability

In reversed time the exact variables $R_\pm=u\pm qv$ have right-hand-side transport velocities $-V_\sigma$ and ordinary reactions $-T_\sigma$ in [the negative Cauchy theorem, (4)](R150-nonlinear-exact-full-negative-Codazzi-family-from-the-waist.md). In their original signs, $V_\sigma=-\beta I(R_+R_-)-\sigma\gamma\Pi(R_+-R_-)/2$ and $T_\sigma=-\beta(R_\sigma^2R_{-\sigma}+R_{-\sigma})$. The reversed singular reaction is $q_t(R_\sigma-R_{-\sigma})/(2q)$. Near the simple zero $q_t>0$, $q\asymp\sqrt t$. Start the strict equations at $t=\epsilon$ with the given raw data $(u_0,v_0)$ and compare to $L_\sigma(t)=u_0+\sigma q(t)v_0$. Its time derivative is exactly its own singular reaction. On any fixed bounded sup domain for $R_\sigma$, the remaining forcing of this comparison is bounded in terms of the coefficient bound and the root $C^1$ norms. For $E_j=\max_{\sigma,0\le i\le j}\|\partial_\phi^i(R_\sigma-L_\sigma)\|_\infty$ the characteristic maximum inequality consequently takes the form
$$
 D^+ E_j\le(q_t/q+C_j)E_j+C_j,\qquad E_j(\epsilon)=0.                 \tag{2}
$$
For $j=0$ this holds on $E_0\le1$. For $j=1,2$, use induction on the already bounded lower derivatives and uniform $C^{j+1}$ bounds for $u_0,v_0$. Keep the true speed on the highest derivative. A positive angular derivative on $V_\sigma$ costs one fewer derivative on its product, because $\partial_\phi I=P_\perp$ and the optical mean is spatially constant. The differentiated local cubic has highest derivative only linearly. The forcing containing the smooth reference differentiates $L_\sigma$ at most $j+1$ times. The singular coefficient at every order has the *same* joint maximum rate $q_t/q$. Integration of (2) uses $\int_\epsilon^t q(t)/q(s)\,ds\le C t$, uniformly as $\epsilon\downarrow0$. In particular $E_j=O(t)$, and the $j=0$ bootstrap closes on one common positive interval. The strict Cauchy construction has continuation there by its amplitude criterion.

R282 supplies the requisite uniform root $C^3$ bound. Its $L^2_rH^{6+1/6}$ and radial-derivative $L^2_rH^5$ give $\sup_r\|T^+\|_{H^5}<\infty$ by the interval $H^1_rH^5$ estimate. The one-dimensional angular embedding gives the asserted bound. Root $v_0$ is strictly negative uniformly in the R276/R282 narrow domain. On reconstructing ordinary $v$ on $t>0$, (2) gives $\|v-v_0\|_{C^2}=O(\sqrt t)$, while $\|u-u_0\|_{C^2}=O(t)$. Shorten $T$ to preserve $v<0$ and $m=\Pi v<0$. The original unweighted equations now give uniformly bounded radial $C^1_\phi$ derivatives, since there is at most one angular derivative on the right. Arzelà–Ascoli and angular interpolation give a subsequential $C_tC^1_\phi$ limit, extending each approximant constantly before $\epsilon$. The integral form gives the original unweighted equations through $t=0$. In particular the one-sided first radial derivative in the original $r$ coordinate there is $F_a(u_0,v_0)$, the same value as on the regular positive side (or use the matching one-sided intrinsic coefficients). No independent root slope is specified.

For uniqueness, two such solutions from the same root have raw difference $O(s)$ at $t=s$ by the unweighted equations. Across $[s,t]$ their scaled component difference is multiplied by at most $e^{C(t-s)}q(t)/q(s)$, since the velocity difference in diagonal variables is bounded by their sup difference and the reference has bounded angular derivative. This gives zero in the limit $s\downarrow0$. Uniform compactness and uniqueness prove continuous dependence along compact convergent root families and the asserted compact graph. The ordinary material-angle derivative $v/m>0$ makes the angular chart regular. At $R$ the R241 two genuine $t=1$ endpoint identities give $1/m=(C_{\rm ref})_0+c_0$ and $u=v(B\circ\Theta)$, on the same full $Z=P_{\perp,\theta}C$ as R240's selected height. The physical mean of $C$ is $1/m$ by $d\theta=(v/m)d\phi$, so the whole physical $B,C$ agree with their actual regular graph, as does $A=(K+B^2)/C$. The [off-shell holonomy result, the regular-endpoint paragraph between (7) and (8)](R150-nonlinear-global-off-shell-holonomy-and-removal-of-one-mean-obstruction.md) proves $H_R^{\rm mat}(U_c)=0$ identically on this graph: its periodic immersion and connected deformation through the rotational reference give quarter angle $\pi/2$. [M.10–21, M.26–28 and its Section 6](R133-supplement-actual-positive-cap-and-periodic-long-tail-matching.md) give the actual periodic long immersion using its holonomy root and closed plane coframe. Thus choose its Euclidean frame and position at one marking at $R$. The full equal angular curvature/coframe there, followed by the radial uniqueness in the augmented flat Euclidean frame of [OT](R150-nonlinear-full-ordinary-turning-trace-return-and-negative-annulus.md), transports precisely that quarter action and its fourfold position period throughout the body and its negative extension. The first-order connection is continuous at the true root and yields a $C^2$ material immersion. This fixes the reconstruction relative to its own long graph; the independent world pose, other far attachments and final closed-surface matching of R240 are separate. The R150 free periodic-root result instead assumed a $10^{-14}$ complex-strip ball centred on one particular true negative solution and first corrected its root mean. No such correction is applied to the already periodic R282 root.

## Whole negative interval on the physical $C^1$ test

Let $f_b=(Q_b)_r-F(Q_b)$. The negative Cauchy theorem (2) and OT (5) give
$$
 \|\sup_\phi |f_b|\|_{L^2_r}<F=4.85\,10^{-8},\qquad
 \|\sup_\phi |\partial_\phi f_b|\|_{L^2_r}<F_1=1.87\,10^{-5}.
$$
Set $g(t)=\int_0^t f_b(a-s)\,ds$. Subtract $l_\sigma=k_1+g_1+\sigma q(k_2+g_2)$ from $(R-R_b)_\sigma$ and denote the joint sup of what remains by $D$. The time derivative of the $g$ terms cancels the full signed trial residual, and the $q_t$ derivative of the lift cancels its singular reaction. In particular $\|g(t)\|_\infty\le\sqrt t F$ and $\|g_\phi(t)\|_\infty\le\sqrt t F_1$. This payment avoids integrating $f_b/q$ against a borderline $L^2_r$ weight. Write $A=\|k_1\|_\infty,B=\|k_2\|_\infty$ and $A_1,B_1$ for the corresponding ordinary derivative norms.

On the shell $c\le r\le a$ the actual inequalities are $q^2\ge49.16 t$, $q\le q(c)<.724$, $t\le.005$ [HM](R150-nonlinear-turning-root-curvature-mean-from-quarter-holonomy.md). Bootstrap $H=\max_\sigma\|(R-R_b)_\sigma\|_\infty\le.019$. OT gives $\|R_b\|_\infty<3.1$ per sign and $\|(R_b)_{\sigma,\phi}\|_\infty\le\sqrt2(6.181)$. The speed of the new state is $< (\pi/4)(3.12)^2+7(3.12)<30$, and the combined local reaction difference and speed difference on the trial angular derivative cost at most
$$
 [2(1+3(3.12)^2)+\sqrt2(6.181)((\pi/4)2(3.12)+7)]H<170H .
$$
Thus, with $P=A+qB+(1+q)\sqrt t F$, $P_1=A_1+qB_1+(1+q)\sqrt t F_1$,
$$
 H(t)\le P(t)+q(t)\int_0^t e^{170(t-s)}
                 [170P(s)+30P_1(s)]\frac{ds}{q(s)} .                    \tag{3}
$$
For justification at $t=0$, the scaled remainder is $O(s)+o(\sqrt{s})$ at $s>0$: both unweighted solutions/trials differ from their root by $O(s)$ where their unweighted equations have bounded derivative (for the trial, bounded $F(Q_b)$ and a separately integrated $f_b$ suffice), and $g(s)=o(\sqrt{s})$ by absolute continuity of the $L^2$ integral. In fact subtracting the entire $g$ leaves $O(s)$ directly from the two unweighted vector fields. Multiplication by $q(t)/q(s)$ kills this starting remainder. Formula (3) retains the full mean-speed term.

Use $\int_0^t e^{170(t-s)}q(t)/q(s)\,ds\le 2(.724)\sqrt{.005} e^{.85}/\sqrt{49.16}<.03417$, and integrate the terms carrying $q(s)$ exactly. For the $\sqrt s$ part use $q(t)\int_0^t e^{170(t-s)}\sqrt{s}/q(s)\,ds\le .724(.005)e^{.85}/\sqrt{49.16}$. These yield throughout the shell
$$
 H\le 6.81A+1.695B+1.026A_1+.172B_1+1.3\,10^{-6}.                     \tag{4}
$$
The same integral before division by $q(t)$ gives the unweighted even difference bounded by
$$
 B+\sqrt{.005}F+
 {2\sqrt{.005}e^{.85}\over\sqrt{49.16}}(170A+30A_1)
 +{e^{.85}-1\over170}(170B+30B_1)
 +{1.724(.005)e^{.85}\over\sqrt{49.16}}(170F+30F_1).
$$
For zero nonmean shift, R276 gives $A<7.141\,10^{-6}$, $B\le3.424\,10^{-9}$ and $B_1=0$. With the stronger preliminary condition $A_1\le.00065$, the right sides in (4) and the unweighted even estimate are $<.000718$ and $<.0011$ respectively. Thus the shell bootstrap is strict and $v<0$ as $Q_{b,2}<-.0899$.

On $0\le r\le c$ compare directly with the original trial. [FR, reverse comparison](R150-nonlinear-free-periodic-root-shooting-to-the-entire-waist.md) gives $\int(-q_r/q)_+<1.18$ and the nonnegative common scalar rate from the signed reverse diagonal integrates to at most $\log(1.164)$. In the strict nonlinear difference estimate of the negative Cauchy theorem, the trial coefficients are $D_b<.423$, $N_z<.509$, $N_\gamma<3.844$; OT gives $|q\ell|<.800$. On $H\le.019$ the nonlinear coefficient is
$$
 |\beta|[(\pi/8)\sqrt2 L_b+(2+\sqrt2)R_b+H]<19
$$
since $L_b<3.704,R_b<1.912, |\beta|<2$. Therefore the complete reverse amplification on any strict subinterval is at most
$$
 1.164\exp\{1.18+c[.423/2+.800+(\pi/2)\sqrt2(.509)+\sqrt2(3.844)+19(.019)]\}<25 .
$$
The supersolution with the entire ordinary trial residual now gives $H<25[.000718+1.44\sqrt c F]<.019$. Thus the strict amplitude bootstrap closes and the hyperbolic continuation reaches the waist. The unweighted even error is at most $.019/.5338<.036$, so the original normalized angular chart remains regular there as well.

At the waist $\|u\|_\infty<.0191$ using the true trial odd bound there, and $m_b$ is within $3\,10^{-9}$ of $-a(0)$, with $a(0)>1.06868$. Thus $.96<\lambda=-a(0)/m<1.04$. The quarter angle is that of the very same positive exterior. The rotation distance from the unperturbed quarter generator is at most $\lambda(\pi/2)\|u\|_\infty<.032$. Its unperturbed angle $\lambda\pi/2$ and this distance place the perturbed angle strictly between zero and $\pi$. The reflected relation $KMK=M^{-1}$ therefore forces the rotation axis perpendicular to the initial $Y_0$ as in WAISTCOER, so $f=Y_0\cdot Y(L)=0$. Equation (3) of [WAISTCOER](R150-nonlinear-genuine-waist-mean-and-all-frequency-odd-trace-coercivity.md) gives $|\cos(\lambda\pi/2)|\le\lambda^2(\pi/2)^2(.0191)^2/2<.0005$, improving to $.99<\lambda<1.01$. Its all-frequency coercivity and exact equivalence between $m=-a(0)$ and the full planar waist therefore apply. Neither exact equality nor the separate selected folded phase or common world grip follows from (1).

## Releasing the transported odd root after a short physical interval

For the full (1) repeat the same comparison, keeping the constant even lift and $g$ unchanged. Set $\tau=.000011$. The entire short negative interval $[a-\tau,a]$ lies in the R262 original native row $[2147184947341121/9007199254740992,4295308144604611/18014398509481984]$ and hence $\gamma<1.12$ there. R262 bounded the reference $|m_b|$ by $1.14$ at the root; add the genuine R276 mean discrepancy to get $|m(0)|<1.141$ in the reversed $t$ coordinate. The local continuation supplies the actual solution near $t=0$. On $H\le.019$ its exact ordinary mean obeys $m_t=\beta(\Pi S-1)m$, with $|S|\le (3.12)^2$ and $|\beta|<2$, so $|m|<1.15$ up to $\tau$. Its true common speed $-d$ in the right-hand-side convention has $\|d_\phi\|_\infty\le 4(3.12)^2$ by the primitive identity. On $[0,\tau)$ replace the earlier $k_1$ lift by the solution of $l_t=-d l_\phi$, $l(0)=k_1$, and set $l=0$ thereafter. The real circle flow gives $\|l\|_\infty=A$ and $\|l_\phi\|_\infty\le e^{4(3.12)^2\tau}A_1$. This is an a priori comparison on the actual local solution; the common speed is evaluated at that solution. Its optical mismatch in the two equations is at most $1.30 q A_1$, since $1.12(1.15)e^{4(3.12)^2\tau}<1.30$. In particular this derivative term cancels the denominator $q(s)$ in (3). The jump of the comparison function at $\tau$ costs $A$ as an ordinary scaled impulse, with no physical jump in the solution.

The same Dini estimate and (3) now bound all odd-root contributions uniformly, including $t<\tau$, by
$$
 A+.724e^{.85}\left[
 {A\over \sqrt{49.16\tau}}+
 {340 A\sqrt\tau\over\sqrt{49.16}}+1.30\tau A_1\right].                \tag{5}
$$
Here the three terms are the released impulse propagated if $t\ge\tau$, the original $170\|l\|_\infty$ reaction/relative-speed expense integrated only until $\tau$, and the optical slope expense, respectively. Below the release radius the first impulse term can simply be omitted. The transported $l$ occurs identically in both characteristic components, so it contributes no direct ordinary even lift. For that ordinary even output, divide the three propagated terms by $q(t)$ before taking the bound, giving the bracket times $e^{.85}$ instead of $.724e^{.85}$. The unchanged even and source bounds in (4) and in its unweighted companion still apply. With $A<7.141\,10^{-6}, B\le3.424\,10^{-9}$, $B_1=0$, and $A_1\le7$, the total scaled $H$ is $<.000701$ and the ordinary even error on the shell is $<.0010$. The same strict reverse comparison and waist argument then prove all the assertions above. The known $R282$ higher Sobolev compactness alone supplies a finite slope, without an explicit comparison to seven.

## Exact scalar audit

The [scalar checker](../notes/astra-529dca28-real-continuation-scalars.py) uses exact fractions, integer square roots with directed rational endpoints, $\pi<22/7$, and a positive Taylor expansion with its geometric tail for each exponential. Its eleven strict comparisons verify the full shell rate, both released-root costs, true short-interval mean/flow constants, strict reverse amplification and waist cosine bound above. It reads no original scientific field and repeats no original certificate calculation. The complete 241-byte canonical output has SHA-256 `821d842b67ae82132e673ecb8f7aec981ca3adb1ed40cc4b0e2e6b75a0fa83f2`. Run it with Python 3; all eleven entries are true.

The unconditional new existence assertion is continuation through a common positive negative-side length for each admitted compact family. Reaching the waist uses the explicit additional bound (1), which has not been derived for an R276 endpoint. Even after that bound is supplied, the exact planar equality $m=-a(0)$ and the final global embedding, common marked metric and quantitative visible geometry remain separate tasks.
