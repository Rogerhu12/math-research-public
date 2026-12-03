# Finite positive signed area on the actual negative-curvature near-stadium shoulder

Take the fixed smooth two-curvature waist of [the thick closed comparison](R938-a-thick-closed-comparison-with-two-exact-negative-shoulders-and-waist-curvature-at-least-point-three.md) and the actual nonlinear immersion with \(p=1+.07t^4,\ 0\le t\le .5\) of [the macroscopic negative shoulder](R938-macroscopic-negative-shoulder-with-an-injective-normal-tube-and-positive-round-disk-area-transport.md). Write \(\mathcal B=\mathcal A+\pi p'^2\) for the auxiliary signed-area quantity in [the exact round-disk closure identity](R938-a-global-convex-disk-and-the-annular-area-needed-to-close-the-true-static-waist.md). On this fixed development
\[
 \mathcal B(.43)-\mathcal B(0)>.0119,\qquad
 \mathcal B(.5)-\mathcal B(0)>.0195 .
\]
The first endpoint is inside the proved full two-sided normal strip. The proof bounds the actual mixed second form throughout each time interval; the inlet Taylor remainder does not enter.

## Constant sectors and monotonicity of the actual solution

Keep \(r,s,F,G,D_s,D_{-r}\) and \(\tau=\sqrt3\,\operatorname{arsinh}(\sqrt{.07}\,t^2)\) from the preceding proof. We use physical angular arclength \(u\) modulo \(2\pi\). From constant inlet value \(k\) the exact spatially constant solution is \(r=s=R_k=(k^2-p'^2)^{-1/2}\). The portion known to stay constant inside an original constant interval loses at most \(\int_0^\tau R_k(\sigma)\,d\sigma\) from each end. This sharper dependence on the reference solution follows directly from the diagonal equations. Put \(x=r-R_k,\ y=s-R_k\). Transfer the two spatial derivatives to their respective constant-solution characteristic speeds, \(+R_k\) and \(-R_k\). The resulting source terms are the ordinary differences of \(F,G\) plus \(-y r_u,\ x s_u\), respectively. The two contributions from the singular coefficient are exactly \(-A(x-y)/2,\ A(x-y)/2\); their signs do not increase the joint maximum of \(|x|,|y|\). All other terms are bounded by \(C(|x|+|y|)\) because the already constructed solution has bounded first angular derivatives, including in the inlet neighborhood. Integrating on the inward-moving reference characteristic interval and applying scalar Gronwall gives equality with the constant state there. One may start at a positive \(\tau=d\) with the shrinking interval's small sup-norm error and let \(d\downarrow0\) using the continuous initial traces. At an endpoint of the shrinking interval both characteristic directions are outflow or tangent. This argument works on either side of a constant sector, even where the characteristic speeds elsewhere on the actual solution are greater.

The high and low plateaus have \(k=k_H=25/8\) and \(k=b=.30\). The jump center on the quarter obeys \(.388<u_0<.390\), and the smoothing half-width is .04. For \(t\le .5\), \(\tau<.11457,\ R_H<.321,\ R_b<3.357\). Thus the two endpoints \(u=0,\pi/2\) of the first quadrant are each inside a nonempty open constant sector throughout. The high sector contains \(|u\bmod\pi|\le .30\), where this notation means \({\rm dist}(u,\pi\mathbb Z)\le.30\). The low sector includes the portion of the quarter with \(u\ge .430+3.357(.11457)<.815\), and its reflections; in particular all labels with \({\rm dist}(u,\pi\mathbb Z)\ge.815\) are low. On the shorter interval \(t\le.43\), \(\tau<.08475,\ R_b<3.344\). The high sector contains \({\rm dist}(u,\pi\mathbb Z)\le.32\), since \(.388-.04-.321(.08475)>.32\). Every label with \({\rm dist}(u,\pi\mathbb Z)\ge.715\) lies in the low sector since \(.430+3.344(.08475)<.715\).

On the whole first quadrant \(r_u,s_u\ge0\). To see this, recall the linear system for \(P=(r+s)r_u,\ Q=(r+s)s_u\). Its off-diagonal coefficients \(F_s=A/2+B r^2,\ G_r=A/2+B s^2\) are positive. Both components vanish at the two angular endpoints by the actual constant sectors just proved. At time zero they are nonnegative because \(\kappa\) is nonincreasing on the first quarter, and both \(r,s\) start at \(1/\kappa\). Comparison gives nonnegative components. More explicitly, at a negative signed minimum the off-diagonal contribution is bounded below by that component times the off-diagonal coefficient. Each total row sum is bounded above through the inlet: the two appearances of \(A/2\) cancel in \(F_r+F_s\) and \(G_r+G_s\), while \((F+G)/(r+s)=Brs\). The supremum of the negative parts obeys a Gronwall bound independent of a positive starting time tending to zero. This proof does not assume any derivative has one sign around the full circle.

Write \(L=pl=2/(r+s)\) and \(n=-2pq^2rs/(r+s)\), \(q=\sqrt{p''/p}\). Both \(L\) and \(n\) are nonincreasing functions of the first-quarter angle: \(rs/(r+s)\) is increasing in either positive argument. The true inlet and equations have the two reflections and period \(\pi\) (on each reflection \(r,s\) interchange). Thus \(L\), \(n\), and \(W(u,t)=\int_0^t p(v)n(u,v)\,dv\) are even, half-periodic, and nonincreasing in the distance to \(\pi\mathbb Z\). In particular \((L(u)-L(v))(W(u)-W(v))\ge0\) for every pair. Codazzi gives \(W_u=p^2m\) from the true zero mixed trace at the waist.

## Lower bound on the exact work and upper bound on its shear correction

Write the auxiliary primitive \(S=a e_r+d e_\theta\), so \(S_u=L e_\theta+pp'me_r\). Its two scalar equations imply
\((1+\partial_u^2)a=L+pp'm_u,\ d_u=L-a\). Use the half-periodic inverse
\[
 (Hf)(u)=\tfrac12\int_0^\pi\sin v\, f(u+v)\,dv .
\]
It is self-adjoint and commutes with differentiation. The true Gauss equation cancels its defect term in the signed work identity. Put \(E=1+pp''-p'^2\); periodic integration by parts then yields
\[
 \mathcal B'=-E\int dm=\frac{E}{p^2}
 \left(\int (L-HL)W+p^3p'\int mHm\right).
\]
Here \(\int dm\) denotes \(\int_0^{2\pi}d(u,t)m(u,t)\,du\). The signs follow also from \(\int(Hm_u)W=-p^2\int (Hm)m\). Since \(m\) is odd and half-periodic, all its nonzero frequencies satisfy \(|k|\ge2\). Hence \(-\int mHm\le\frac13\int m^2\le(2\pi/3)q^2\). For \(0<t\le.43\), \(p^3(2\pi/3)q^2<.33\). Up to \(t=.5\) the bound is \(<.45\), using \(q^2=p''/p\), \(p\le1.004375,\ p''\le.21\).

By symmetry of the kernel,
\[
 \int(L-HL)W=\tfrac14\int_0^\pi\sin v\int_0^{2\pi}
  [L(u)-L(u+v)][W(u)-W(u+v)]\,du\,dv .
\]
Its integrand is everywhere nonnegative by the proved ordering. For any still-constant high and low pair, \(L_H-L_b=\sqrt{k_H^2-p'^2}-\sqrt{b^2-p'^2}\ge k_H-b\). As these locations remained in their respective constant sectors throughout the preceding segment,
\[
 W_H-W_b
 =\int_0^t pp''\left[(b^2-p'^2)^{-1/2}-(k_H^2-p'^2)^{-1/2}\right]\,dv
 \ge (1/b-1/k_H)p'(t).
\]
The integration variable \(v\) in this display is meridian arclength. The inequality uses \(p\ge1,p''\ge0\), and monotonicity of the reciprocal-square-root difference with \(p'^2\).

For \(t\le .43\), each shift \(v\in[\pi/3,2\pi/3]\) carries the entire high core of radius .32 into the low region because \(\pi/3-.32>.715\); the negative shift does as well. The two disjoint high-to-low and low-to-high sets each have total angular measure \(4(.32)\). The sine integral on this shift interval is one. Thus
\[
 \int(L-HL)W\ge 2(.32)(k_H-b)(1/b-1/k_H)p'>5.44p'.
\]
For \(t\le.5\), use high radius .30 and \(1.12\le v\le\pi-1.12\). The translated labels are low since \(1.12-.30>.815\). The sine integral exceeds .87, using the alternating cosine series at 1.12. This gives
\[
 \int(L-HL)W\ge 2(.30)(.87)(k_H-b)(1/b-1/k_H)p'>4.44p'.
\]
On the first interval \(E/p^2>.994\), and on the longer one \(E/p^2>.99\) by \(p'\le.035,\ p''\ge0\) and the explicit \(p\). Consequently \(\mathcal B'>5.05p'\) through .43 and \(\mathcal B'>3.94p'\) from .43 through .5. Integration against \(p'=4(.07)t^3\) gives
\[
 \mathcal B(.43)-\mathcal B(0)>5.05(.07)(.43)^4>.0119,
 \quad
 \mathcal B(.5)-\mathcal B(0)>
 .07[5.05(.43)^4+3.94((.5)^4-(.43)^4)]>.0195 .
\]
This finite signed contribution is a lower bound for the genuine full-period shoulder. At the chosen waist the initial round-disk deficit exceeds .80 already from the frequency-two curvature contribution: the coefficient is \(2(k_H-b)\sin(2u_0)\widehat\eta_\epsilon(2)/\pi>1.24\), using \(\widehat\eta_\epsilon(2)\ge\cos(.08)\), and \(\pi(1.24)^2/6>.80\). The estimates do not account for the complete deficit or solve the remote annulus and polar matching.
