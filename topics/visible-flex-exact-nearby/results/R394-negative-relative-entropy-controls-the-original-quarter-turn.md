# R394. Relative entropy bounds the complete quarter-turn integral on two actual original roots

On the two regular full negative developments in [R392](R392-original-stretched-oscillator-full-negative-geometry.md) and the [frozen seven-angle calculation](../notes/2026-12-05-a95a6ced-frozen-seven-angle-full-geometry.md), put $\ell=a_s$, $h=aM$ on their actual outer simple roots. The following bounds concern the actual continuous functions in material angle:
$$
 V_*=\int_0^{\pi/2}\sqrt{\ell^2+h(\theta)^2}\,d\theta
 <1.171240\quad\hbox{(pure $e=.02$)},\qquad
 V_*<1.171064\quad\hbox{(frozen seven-angle input)}.
$$
Both are below $\arccos(1/3)$. These estimates apply even though the individual suprema of $|u|$ and $|v|^{-1}$ alone give much larger bounds for $|M|$. They refer to the exact original root in each indicated metric. The second input includes its own $c=2/3-.0000993993685275221$.

## A balance law for the full nonlinear functions

On the negative part put $n=\sqrt{-K}$, $b=a_s/a$, $d_0=\sqrt{1-a_s^2}/a$ and $Q=n/d_0$. The sign convention is $C<0$. Write $y=-C/d_0>0$, $p=-M/d_0$ and $\langle\cdot\rangle$ for the normalized full material-angle mean. The Codazzi equations in R388 are $C_s=M_\theta/a+b(A-C)$ and $M_s=A_\theta/a-2bM$, with $A=(M^2-n^2)/C$. Since $d_0'/d_0=-b(1+Q^2)$, substitution gives
$$
 y_s-p_\theta/a=b[p^2/y+Q^2(y-y^{-1})],\qquad
 p_s-\partial_\theta[(p^2-Q^2)/y]/a=b(Q^2-1)p .
$$
These are equations of the genuine complete traces through every strict negative interval. Define the nonnegative moments
$$
 T=\tfrac12\langle p^2/y\rangle,\quad
 P=\tfrac12 Q^2\langle(y-1)^2/y\rangle,\quad
 E=T+P,\qquad m=\langle y\rangle-1 .
$$
At fixed $s$ the spatial flux of the local density of $E$ is
$[(p^3-Q^2p)/y^2+Q^2p]/(2a)$. This follows by differentiating it in $y,p$ and using the two angular rows above. Its derivative has zero mean by actual spatial periodicity. For the regular source, the first row multiplies one half of $Q^2(1-y^{-2})-(p/y)^2$ by $b y[Q^2(1-y^{-2})+(p/y)^2]$. The difference of squares cancels both mixed quartic terms. Including the second row and the radial derivative of $Q$ gives the exact identities
$$
 E'=\tfrac b2\langle Q^4y(1-y^{-2})^2-p^4/y^3\rangle
     +2b(Q^2-1)T+2(Q'/Q)P,\qquad
 m'=2bQ^2m+2b(T-P).
$$
For the last equality use $y-y^{-1}=2(y-1)-(y-1)^2/y$. The signs $b\ge0$ and $y>0$ hold on the entire negative side. With any simultaneous upper bound $J$ for $1/y$,
$$
 E'\le 2b(Q^2-1)T+
 [2Q'/Q+bQ^2(1+J)^2]P,\qquad |m|'\le 2bQ^2|m|+2bE .
$$
Here $y(1-y^{-2})^2=(y-1)^2(1+y^{-1})^2/y$. Keeping the two moment multipliers separate is important; a uniform maximum of the pointwise curvature would discard the initial small variance.

At the waist $d_0=1$, $y=1/\rho$ and $d\theta=\rho\,d\phi$ in true normal angle. Therefore $m(0)=0$ and
$$
 \lim_{s\downarrow0}E/Q^2=
 \tfrac12\langle(\rho-1)^2\rangle_\phi<.0104 .
$$
Indeed $p=O(s)$ and $Q$ is comparable to $\sqrt{s}$ by the R379/R383 initial asymptotics. To check the numerical bound, let $A_n$ be the smoothed triangular cosine coefficients before relabelling. Their absolute sum is at most two, $1.129<A_2<1.14$, and each $n\ge8$ coefficient has magnitude at most the unsmoothed $n=8$ coefficient $1/(6 f_p)<1/(6\cdot.883)$ by the decreasing R383 sequence. Thus $\sum A_n^2\le1.14^2+.871/(6\cdot.883)$. If $\mu=\langle f\psi'\rangle$, then $\mu<.033$ and $\sup\psi'<1.166$ on both certified inputs. Changing variables and using Parseval gives the upper bound $\lambda^2(1.166)\sum A_n^2/[4(.967)^2]<.0104$ for half the variance. The transformed mean subtracts a nonnegative square in that estimate.

## Propagation in the same interval enclosures

The [checker](R394-negative-relative-entropy-quarter-turn.js) reads the two pinned complete sources and repeats their exact full integrations, inserting the moment update at the point where each true angular box has been proved. The controlling $J$ is $d_0 w_+$ where $w_+$ is that cell's upper bound for $|1/C|$. This equality of variables follows from $1/y=d_0|1/C|$. No angular grid or truncated field enters.

In $x$ units put $B=b s_x$, $B_2=3Vx(c-x^3)Z/[2(H^2+V^2)]$, and
$$
 L_x=\partial_x\log Q=1/(2x)-3x^2/[2(c-x^3)]-B-B_2 .
$$
This follows from $Q=\sqrt{x(c-x^3)}Z/\sqrt{H^2+V^2}$. Up to $x=.42$ propagate $E/Q^2$ with upper growth rate
$$
 \max\{2B(Q^2-1)-2L_x,\ BQ^2(1+J)^2\}.
$$
Thereafter propagate $E$ with upper rate
$\max\{2B(Q^2-1),\,2L_x+BQ^2(1+J)^2\}$.
The first choice uses only a lower bound on $L_x$ at the initial zero, the second only an upper bound at the terminal zero. For a cell rate $\gamma$ the factor $1/(1-\gamma\Delta x)$ bounds the exponential for either sign. On the clipped last cell an upper negative rate is increased to zero. The bound on $|m|$ uses $2B E$ with the enclosing energy on the whole cell, then the factor $1/(1-2B Q^2\Delta x)$. All divisions have positive denominators. The program uses the same exact root and radius clock as the underlying negative proof and proves on the two endpoints respectively

| Quantity | Pure $e=.02$ | Frozen seven-angle |
| --- | ---: | ---: |
| $E$ upper | .033177968 | .033166996 |
| $|m|$ upper | .010090673 | .010085217 |
| $\langle|M|\rangle$ upper | .185455909 | .185443911 |
| $\ell$ upper | .567376956 | .567285728 |

The third row uses $d_0\langle |p|\rangle\le d_0\sqrt{2E(1+|m|)}$ by Cauchy--Schwarz. Each bound is for the original smooth limit at the simple root, since the underlying continuation gives the full angular limit there.

Finally $|M|\le u_+/w_-$ pointwise from the same physical terminal enclosure in R392 or the frozen calculation. Set $X=a u_+/w_-$ and $k=X/(\ell+\sqrt{\ell^2+X^2})$. For all $z$ with $|z|\le X$,
$\sqrt{\ell^2+z^2}\le\ell+k|z|$. The reflection and half-turn symmetries give equal means of $|M|$ on each quadrant. Integrating the scalar inequality therefore gives
$$
 V_*\le (\pi/2)[\,\ell+k a\langle|M|\rangle\,].
$$
An upper endpoint for $X$, lower endpoint for $\ell$ in $k$, and $\pi<355/113$ give the asserted strict numbers. For the threshold, $\cos(1.23)>1/3$ by the alternating cosine polynomial through degree six.

The same endpoint enclosures give $|u|<.497$ and $|u_\theta|<58$ on both actual roots, using $|u_\theta|\le G/(2\inf|v|)$. The checker also explicitly tests the actual clock maximum and transformed mean used in the initial variance bound.

This has a uniform margin for interpolating the physical mixed row. For any second pair whose pointwise Euclidean distance from $(\ell,h)$ is below $.035$, the norm's triangle inequality bounds the complete quarter integral of every linear interpolant by $1.171240+(.035)\pi/2<1.23$. This verification is independent of the interpolated $C$ row. It establishes the variation input in a comparison argument whenever that mixed-row closeness has itself been obtained. It neither constructs a positive cap with the required traces nor makes a finite-frequency residual an exact zero.
