# Smoothing a one-sided Abel clock without changing its first-derivative scan gap

This lemma removes an unnecessary demand for high derivatives of an Abel clock at its parabolic endpoint. It applies after the actual return is known to be smooth on the punctured interval in question. It does not prove that property for a particular return, its second-derivative sign, or a complete transmission operator.

## Statement

Let \(b\) be an endpoint and let \(T\) be an increasing smooth local diffeomorphism on a one-sided interval \((a,b)\), with
\[
             x<T(x)<b,\qquad T^n(x)\longrightarrow b .
\]
Here \(T\) maps the interval into itself; it need not be onto that truncated interval. Suppose a strictly increasing \(C^1\) function \(\tau\), with \(\tau'>0\), satisfies
\[
                          \tau(Tx)=\tau(x)+1 .
\]
For every \(0<\varepsilon<1\), after shortening the interval at its left end if needed, there is a \(C^\infty\) function \(\widetilde\tau\) on the punctured interval such that
\[
 \widetilde\tau(Tx)=\widetilde\tau(x)+1,\qquad
 1-\varepsilon<{\widetilde\tau'(x)\over\tau'(x)}<1+\varepsilon .
                                                               \tag{1}
\]
The additive constant can be chosen so that
\[
                |\widetilde\tau(x)-\tau(x)|\le\varepsilon
                                                               \tag{2}
\]
on the resulting interval. No derivative of \(T\) or \(\tau\) at \(b\), beyond the stated one-sided \(C^1\) clock, enters the construction.

For the [parabolic clock already constructed in this topic](2026-12-05-a95a6ced-parabolic-abel-scan-derivatives.md), take \(T=G^{-1}\). Its convention is \(\tau\circ G=\tau-1\). The present assertion preserves that identity wherever both sides are defined.

## Construction on one compact quotient circle

Choose \(x_0\) strictly inside the interval and identify the ends of
\([x_0,T(x_0)]\) using \(T\). A small neighborhood of the left end maps smoothly to a neighborhood of the right end. These maps define a smooth compact circle \(M\). This only uses a neighborhood of the one fundamental segment. It assumes neither a global integer action on the truncated interval nor an assertion that the whole return has no other fixed points elsewhere.

The one-form \(d\tau\) descends to a continuous positive one-form \(\omega\) on \(M\): differentiating the actual Abel identity gives the required equality under the endpoint transition. Its integral over \(M\) is exactly one. On the compact circle choose a fixed smooth positive one-form as a reference. The continuous positive coefficient of \(\omega\) can be approximated uniformly by a smooth one using a finite smooth partition of unity and convolution in its coordinate charts. Choose the approximation \(\omega_1\) so that
\[
                 (1-\delta)\omega<\omega_1<(1+\delta)\omega ,
                 \qquad 0<\delta<{\varepsilon\over 2+\varepsilon}.
\]
Its period lies between \(1-\delta\) and \(1+\delta\). Set
\(\widetilde\omega=\omega_1/\int_M\omega_1\). It is smooth, positive, has period one, and
\[
 {1-\delta\over1+\delta}
       <{\widetilde\omega\over\omega}
       <{1+\delta\over1-\delta}.
\]
Both endpoints of this interval lie strictly inside
\((1-\varepsilon,1+\varepsilon)\).

Integrating \(\widetilde\omega\) defines a smooth circle coordinate. Lift it to the fundamental segment, choosing its value at \(x_0\) to be \(\tau(x_0)\), and extend to each
\([T^n(x_0),T^{n+1}(x_0)]\) by adding \(n\). The quotient construction makes every derivative agree at the successive interior endpoints. Thus the extended function is smooth at every point of \((x_0,b)\). It satisfies the Abel identity there, and the ratio of its derivative to \(\tau'\) is invariant under \(T\); the ratio bound on the fundamental segment therefore proves (1) on every segment.

Equivalently
\[
        \widetilde\tau(x)=h(\tau(x)),\qquad h(t+1)=h(t)+1,
        \qquad |h'(t)-1|<\varepsilon ,
\]
where \(h\) need only be \(C^1\) as a function of the original clock. Its normalization fixes \(h(t_0)=t_0\). Integration over one period gives (2), and periodicity extends the estimate. The smoothness asserted for \(\widetilde\tau\) is in the original spatial coordinate, not an assumed higher regularity of \(h\).

## Consequences for the three scans on a fixed conversion window

Let \(x_j(s)\), for finitely many \(j\), be actual smooth scans whose images on a fixed closed interval of \(s\) lie in the punctured region above. Suppose their old clock scans
\(\xi_j=\tau\circ x_j\) are monotone. The new scans
\(\widetilde\xi_j=\widetilde\tau\circ x_j\) are smooth and
\[
        (1-\varepsilon)|\xi_j'|
          <|\widetilde\xi_j'|
          <(1+\varepsilon)|\xi_j'| .
\]
If an old slow-to-fast derivative ratio is bounded by \(r<1\), its new bound is
\[
                       r\,{1+\varepsilon\over1-\varepsilon}<1
\]
as soon as \(\varepsilon<(1-r)/(1+r)\). If a scan covers a clock interval of length \(L>1\), it still covers more than one full period when
\(\varepsilon<1-1/L\). One may choose the same positive \(\varepsilon\) to preserve a finite list of strict gaps and strict coverage inequalities.

For the intended conversion window \(D\in[\lambda,2\lambda]\) with a fixed \(\lambda>0\), all derivatives of the new scans on a compactly supported smaller window are finite. A monotone scan has bounded finite range there, so periodization uses only finitely many inverse branches. Smooth compactly supported weights therefore give smooth branch weights. Each fixed Sobolev order is available on this window, with constants allowed to depend on \(\lambda\), the order and the chosen smoothing. This observation does not assert any uniform higher derivative bound as \(\lambda\) decreases to zero.

Accordingly, once the true punctured smoothness and the already specified strict first-order scan inequalities are proved for an actual negative body, a finite-order singularity at the limiting endpoint does not by itself prohibit smooth phase coordinates on its compact conversion window. The actual full two-sided boundary relation, its amplitudes, compact remainder, finite-dimensional obstruction and nonlinear coverage still have to be proved for that same body.
