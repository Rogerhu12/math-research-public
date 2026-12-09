# Smooth joins with separate curvature and inverse-slope width budgets

The sharp throat in the [actual early ridge](R940-a-broad-positive-physical-ridge-releases-the-old-tangent-chord-throat-but-its-height-mode-has-a-large-normal-acceleration.md) is a physical second-derivative problem. An explicit positive join can instead spend radial width on both the normal slope and its reciprocal.

Let \(0<L<H<1\), \(K,J>0\), and \(a=K/J\). The normal slope is \(\nu=w/\sqrt{1+w^2}\), so the meridian curvature of the graph \(h'=-w\) has absolute value \(|\nu'|\). Set
\[
 \Phi_a(\nu)=\nu-a/\nu,\qquad
 \Delta=H-L+a(1/L-1/H).
\]

## A smooth clock without a factor of two in its speed

Use the C-infinity step S from the [physical profile source](../scripts/r940_build_and_enclose_a_new_high_excess_outward_lid_with_a_short_high_q_two_mode_core.py), extended by 0 and 1 outside (0,1). It satisfies \(S(t)+S(1-t)=1\). For \(0<\epsilon<1/2\), define
\[
 B_\epsilon(t)=S(t/\epsilon)S((1-t)/\epsilon),\qquad
 T_\epsilon(t)=\frac1{1-\epsilon}\int_0^tB_\epsilon(x)\,dx.
\]
The two endpoint integrals are each \(\epsilon/2\), and the constant middle has length \(1-2\epsilon\). Thus the denominator is exactly the total integral. Extending \(T_\epsilon\) by its endpoint constants gives a smooth function with flat endpoint germs and
\[
 T_\epsilon(0)=0,\quad T_\epsilon(1)=1,\quad
 0\leq T_\epsilon'\leq(1-\epsilon)^{-1}.
\]
If \(P(t)=\int_0^tS(x)\,dx\), its three actual pieces are
\[
 T_\epsilon(t)=
 \begin{cases}
 \epsilon P(t/\epsilon)/(1-\epsilon),&0\leq t\leq\epsilon,\\
 (t-\epsilon/2)/(1-\epsilon),&\epsilon\leq t\leq1-\epsilon,\\
 1-\epsilon P((1-t)/\epsilon)/(1-\epsilon),&1-\epsilon\leq t\leq1.
 \end{cases}
\]

## The whole positive join

Choose
\[
 \ell=\frac{\Delta}{K(1-\epsilon)}
      =\frac{(H-L)/K+(1/L-1/H)/J}{1-\epsilon}.
\]
On \(r_0\leq r\leq r_0+\ell\), with \(t=(r-r_0)/\ell\), prescribe
\[
 \Phi_a(\nu(r))=(1-T_\epsilon(t))\Phi_a(L)
                         +T_\epsilon(t)\Phi_a(H).
\]
The strictly increasing function \(\Phi_a\) has a unique positive inverse. This profile has the exact constant endpoint germs. Differentiation on the entire interval gives
\[
 |\nu'|\leq\frac{K\nu^2}{\nu^2+a}<K,\qquad
 |(1/\nu)'|\leq\frac K{\nu^2+a}<J.
\]
The reverse orientation has the same bounds. For a prescribed length satisfying \(K\ell(1-\epsilon)>H-L\), equivalently choose
\[
 a=\frac{K\ell(1-\epsilon)-(H-L)}{1/L-1/H},\qquad J=K/a.
\]
The inverse is stably evaluated from \(b=\Phi_a(\nu)\) as
\[
 \nu=(b+\sqrt{b^2+4a})/2\quad(b\geq0),\qquad
 \nu=2a/(\sqrt{b^2+4a}-b)\quad(b<0).
\]

Every differentiable path between L and H satisfying both derivative bounds, even a nonmonotone one, has the necessary length
\[
 \ell\geq\int_L^H\frac{d\nu}{\min(K,J\nu^2)}.
\]
Indeed composition with a primitive of this integrand has absolute derivative at most one. If \(\sqrt{K/J}\) lies inside the interval, the lower bound is
\[
 1/(JL)+H/K-2/\sqrt{KJ}.
\]
It is \((1/L-1/H)/J\) if the crossing is above H, and \((H-L)/K\) if below L. In the interior case the difference between the two unrounded construction costs and the necessary bound is
\(2/\sqrt{KJ}-L/K-1/(JH)\); endpoint smoothing costs the displayed factor \(1/(1-\epsilon)\). Large contrast is therefore accompanied by an explicit length budget.

## The physical height acceleration

For an angular mode j, put \(m=j^2\) and \(g=w(f_r-mf/r)\). The bending equation gives \(f_{rr}=-w'g/w^2\). Since \(ds=dr/\sqrt{1-\nu^2}\),
\[
 f_{ss}=-\nu'\left[
 \frac{m\nu f}{r}+\sqrt{1-\nu^2}(1+\nu^{-2})g\right].
\]
The new complete join consequently satisfies
\[
 \sup|f_{ss}|
 \leq \frac{KmH}{r_0}\sup|f|
          +J(1+H^2)\sup|g|.
\]
This controls the coefficient of the physical flux by the allocated inverse-slope budget. The two field suprema still need to be enclosed for the new transfer, including its changed normalization on an unchanged suffix.

This is a construction of new smooth positive inputs, with whole-interval derivative bounds. It does not certify a particular new finite head, a nonlinear isometric family, the whole-time normal tube, a macroscopic witness, or the frozen refinement requirement.
