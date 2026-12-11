# R1946. Two material tangents exclude quadratic time at one ppm and quartic time at the tighter tolerance

**Proved for the R1808 endpoints.** No global Cartesian position polynomial of degree at most two in one common real parameter connects the two endpoints at uniform relative angular metric error at most $.0012$. For degree at most four such an interpolation requires error greater than $2\cdot10^{-10}$. Either endpoint may be placed independently by any Euclidean motion. The fixed positive reference angular coefficient can even be chosen separately at every material point, subject to the claimed uniform tolerance. No degree assumption in the spatial variables is needed.

The conclusion also applies to a continuous reparametrization that traverses such a polynomial, and to a common time-dependent ambient motion of it. It does not constrain polynomial controls followed by a nonlinear material development. In particular the assertion is about the actual positions, not the degree of a fitted height, a rotation vector, a density or a material clock.

## Observable from just two angular derivatives

Choose $q=\pi/4,3\pi/4$ at $x=0$. Denote the two actual material derivatives in each end by $v_{i,+},v_{i,-}$. Let $p=3e/2=.498$, $A=1+p$, $B=1-p$, where $e=.332$. Before alignment the two tangents in one end are $(-A,\pm B,0)/\sqrt2$, and in the other they are $(-B,\pm A,0)/\sqrt2$. This follows by differentiating $(\cos q\pm e\cos^3 q,\sin q\mp e\sin^3 q,0)$ on the waist. Using the aligned waist of [R1820](R1820-a-closed-motion-of-the-fixed-balanced-pair-with-three-quantitative-isometric-patches.md), the aligned derivatives are therefore
$$
 v_{0,\pm}=(-u_0\pm B e_y)/\sqrt2,\qquad
 v_{1,\pm}=(-u_1\pm A e_y)/\sqrt2,
$$
where the $xz$ components of $u_0,u_1$ are
$$
 \frac1{\sqrt{1+b^2}}\big(cA+dB,b(cA+dB)\big),\quad
 \frac1{\sqrt{1+b^2}}\big(cB+dA,b(cA+dB)\big),
 \qquad c=\sqrt{1+b^2+d^2}.
$$
Here $b=.004$, $0<d<.000007$. Each $u_i$ has zero $y$ component. We have $|u_0|<1.499$, $|u_1|<.503$, $|u_0|^2-|u_1|^2=A^2-B^2$, so $|u_0|-|u_1|>.995$ and all four derivative norms are less than $1.12$.

For every $Q\in O(3)$ the parallelogram identity gives
$$
 \frac12\sum_{\pm}|v_{0,\pm}-Qv_{1,\pm}|^2
 =\tfrac12\left(|u_0-Qu_1|^2+|B e_y-AQe_y|^2\right)
 \ \ge\ \tfrac12\left((|u_0|-|u_1|)^2+(A-B)^2\right)>.995^2.
$$
Thus at least one of the two derivatives must move by more than $.995$ in any choice of relative pose. This uses material labels, unaffected by a translation.

## Extrapolate the norm and use the odd part of the vector

Scale the common time interval to $[-1,1]$. At the selected mark divide the angular derivative by the square root of the time-independent reference coefficient and call it $v(t)$. It is a vector polynomial of degree at most $n$ if the positions are. For example its spatial derivative may be taken on the Lagrange representation using $n+1$ spatially differentiable time slices. Suppose
$$
 \big||v(t)|^2-1\big|\le\epsilon\quad(-1\le t\le1).
$$
Then for any real $s>1$ and $|t|\le s$,
$$
               |v(t)|\le M_s=\sqrt{1+\epsilon T_{2n}(s)} .          \tag{1}
$$
Here $T_j$ is a Chebyshev polynomial. To verify (1), interpolate the scalar defect at the $2n+1$ extrema of $T_{2n}$. At any point beyond the right endpoint the Lagrange basis signs alternate from the largest node, so the sum of their absolute values is exactly $T_{2n}$ there. Use reversal at the left endpoint. On the original interval the estimate holds directly. The extension is only a polynomial estimate, with no metric hypothesis outside the given parameter range.

The odd part $V(t)=(v(t)-v(-t))/2$ has the same norm bound on the enlarged interval. For $n=2$ it is linear, so
$$
 |v(1)-v(-1)|\le2M_s/s.
$$
At $s=3$, $T_4(3)=577$. Even for $\epsilon=.0012$ this gives less than $.868$. The lower bound from the two marks, normalized using the original error bound at the first end, is at least $.995\sqrt{1-\epsilon}/1.12>.887$.

For $n=4$, $V$ is odd cubic. Write $z=1/s$, $0<z<1/2$. Interpolating an odd cubic at $s/2$ and $s$ gives
$$
 V(1)=\tfrac83 z(1-z^2)V(s/2)+\tfrac13 z(4z^2-1)V(s).
$$
Thus $|v(1)-v(-1)|\le2(3z-4z^3)M_s$. At $s=8$, $T_8(8)<128\cdot8^8$. For $\epsilon=2\cdot10^{-10}$ the upper bound is less than $.880$, contradicting the same two-mark lower bound.

## Test for other moving inputs

The argument needs only two vector pairs. For arbitrary tangent data let $a_i=(v_{i,+}+v_{i,-})/2$ and $b_i=(v_{i,+}-v_{i,-})/2$. Replace $.995$ by
$$
       \sqrt{(|a_0|-|a_1|)^2+(|b_0|-|b_1|)^2}
$$
and $1.12$ by the maximum of the two initial speeds. A lower bound exceeding the corresponding right side excludes the proposed full time interpolation even if every time node has small error. In particular a three-position fit at these fixed endpoints does not justify using its unique quadratic interpolant between the positions. An independent change of the endpoint embeddings requires evaluating this test anew.
