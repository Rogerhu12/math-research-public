# The radial jumps in the first compensated Darboux test

**Status: proved, with explicitly stated source hypotheses.** This result
completes the legality of another term of the
[local compensation](../notes/2026-12-09-e68bc6c3-R633-local-compensation-for-the-actual-darboux-tests.md).
It does not assume a zero Gauss residual or a uniform nonlinear ball.
The [whole second test](../notes/2026-12-09-e68bc6c3-R633-the-whole-weak-test-and-its-local-radial-dual.md)
already combines the original radial interface terms into one distribution.
The first test has a different jump, and the construction here retains its
complete volume price.

## 1. A continuous replacement of the actual broken test

Let \(I=(t_0,t_n)\) have the original physical material interfaces
\(t_1,\ldots,t_{n-1}\). Integrals in the angular variable use normalized
measure \(d\theta/(2\pi)\). The known original test \(q\) is continuous,
piecewise \(W^{2,\infty}\), and takes values in the entire original
angular space \(E_{354}\). Its angular derivative has a common trace.
Write the right-minus-left jump as
\[
 J_i(\theta)=q_\tau(t_i+,\theta)-q_\tau(t_i-,\theta).
\]
These are genuine jumps of \(q_\tau\), not differences of two unsigned
norms, weak load moments or nominal fluxes.

For the fixed actual principal matrix \(A\), a permitted height \(h\)
and the compact density \(d\), put
\[
 p=A\nabla h=(p_1,p_2),\qquad P=d\,p_1,\qquad R=d\,p_2,\qquad
 w=Pq_\tau+Rq_\theta .
\]
Assume \(P,R\in W^{1,\infty}\), continuous across the interfaces,
and with zero traces at the two outer cuts. These assumptions follow,
for example, from a fixed \(W^{1,\infty}\) principal matrix, a \(C^2\)
height and an actual \(W^{1,\infty}\) compact density. All bounds needed
for a uniform application must hold throughout that same field set.

Choose positive widths \(\delta_i\) such that
\([t_i-\delta_i,t_i+\delta_i]\subset I\) and these intervals have
disjoint interiors. It suffices to take
\(\delta_i\le\frac12\min(t_i-t_{i-1},t_{i+1}-t_i)\).
Define the piecewise affine function
\[
 \chi_i(t_i+s)=
 \begin{cases}
  \tfrac12\operatorname{sgn}(s)(1-|s|/\delta_i),&
                                     0<|s|<\delta_i,\\
  0,& |s|\ge\delta_i .
 \end{cases}
\]
Its right-minus-left jump at \(t_i\) is one. Set
\[
 C(\tau,\theta)=\sum_i\chi_i(\tau)J_i(\theta),\qquad
 u=q_\tau-C,\qquad
 \psi=Pu+Rq_\theta=w-PC.                                  \tag{1}
\]
At every physical node, \([u]=J_i-J_i=0\).
There is also continuity at the two ends of each small interval,
since \(\chi_i\) is zero there. Consequently
\[
 \psi\in H^1_0(I\times S^1)
\]
in the radial direction, with the original angular periodicity.
The replacement has every angular order present in \(P,R\);
it is not an angular truncation. The true mean is retained.
After extending by zero past the outer cuts it is an admissible
whole-surface weak test. No boundary or polar load is suppressed
unless this zero trace actually holds.

In distributions,
\[
 \partial_\tau q_\tau
   =q_{\tau\tau}^{\rm pw}+\sum_iJ_i\delta_{t_i},\qquad
 \partial_\tau C
   =\sum_iJ_i\chi_i^{\prime\,{\rm pw}}+\sum_iJ_i\delta_{t_i}.
\]
The delta terms cancel in \(u_\tau\). This is a cancellation inside
the specified new test, not permission to discard jumps of the
original equation.

## 2. Exact norms of the repair

For the normalized angular \(L^2\) norm define
\[
 \begin{split}
 R_0^2&=\sum_i{\delta_i\over6}\|J_i\|_2^2,\\
 R_1^2&=\sum_i{1\over2\delta_i}\|J_i\|_2^2,\\
 R_\theta^2&=\sum_i{\delta_i\over6}\|(J_i)_\theta\|_2^2 .
 \end{split}                                               \tag{2}
\]
The elementary integrals are
\[
 \int|\chi_i|={\delta_i\over2},\qquad
 \int\chi_i^2={\delta_i\over6},\qquad
 \int|\chi_i^{\prime\,{\rm pw}}|^2={1\over2\delta_i}.
\]
Since the interiors of their supports are disjoint, \(R_0,R_1,R_\theta\)
are exactly the respective \(L^2\) norms of \(C,C_\tau^{\rm pw},C_\theta\).

Let the actual weak-test norm on this chart be
\[
 \|v\|_{H^1_\omega}^2
   =\int\bigl(|v_\tau|^2+|v_\theta|^2+\omega^2|v|^2\bigr).
\]
For a conformal metric the physical norm has \(\omega=w_{\rm metric}\).
Use the actual such norm in the source certificate. Write
\(\Omega=\|\omega\|_\infty\) on the repair supports,
\(P_*=\|P\|_\infty\),
\(P_{\tau,*}=\|P_\tau\|_\infty\), and
\(P_{\theta,*}=\|P_\theta\|_\infty\).
If \(B_w\) denotes the broken \(H^1_\omega\) norm of \(w\), its
derivatives being evaluated inside the original open elements, then
\[
 \|\psi\|_{H^1_\omega}
 \le B_w+
 \left[
   (\Omega P_*R_0)^2+
   (P_{\tau,*}R_0+P_*R_1)^2+
   (P_{\theta,*}R_0+P_*R_\theta)^2
 \right]^{1/2}.                                           \tag{3}
\]
To prove (3), on each refined open element subtract \(PC\) from \(w\).
The ordinary product rules give
\[
 \|(PC)_\tau^{\rm pw}\|_2\le P_{\tau,*}R_0+P_*R_1,\qquad
 \|(PC)_\theta\|_2\le P_{\theta,*}R_0+P_*R_\theta.
\]
The value term costs at most \(\Omega P_*R_0\). Apply the triangle
inequality in the direct sum of these three \(L^2\) spaces. By (1)
the piecewise gradient of \(\psi\) is its actual global weak gradient.
Neither \(w\) nor \(PC\), considered separately, has been asserted to
belong to global \(H^1\).

All derivatives in (3) involve at most two derivatives of \(h\).
For example \(P=d(a h_\tau+b h_\theta)\).
Differentiating this expression uses one derivative of the fixed
matrix and the Hessian of \(h\). It introduces no third radial
derivative of the unknown height. The actual \(q_{\tau\tau}\),
\(q_{\tau\theta}\) and \(q_{\theta\theta}\) are known on each element
and remain in \(B_w\).

## 3. The whole weak source and the remaining volume term

Suppose the actual volume source \(f\) on this chart has a whole weak
bound
\[
 |\langle f,v\rangle|\le\epsilon\|v\|_{H^1_\omega}
\]
for the just-constructed zero-outer-trace test, and also has the stated
local volume bounds below. The exact identity is
\[
 \sum_{\rm cells}\int f\,w
     =\langle f,\psi\rangle+
        \sum_i\int_{|\tau-t_i|<\delta_i} fP\,J_i\chi_i .     \tag{4}
\]
If
\[
 F_i=\|f\|_{L^\infty(S_i)},\quad
 E_i=\|f\|_{L^2(S_i)},\quad P_i=\|P\|_{L^\infty(S_i)},\qquad
 S_i=(t_i-\delta_i,t_i+\delta_i)\times S^1,
\]
then each last summand has either of the valid bounds
\[
 {\,\delta_i\over2}F_iP_i\|J_i\|_1,\qquad
 \sqrt{\delta_i/6}\,E_iP_i\|J_i\|_2 .                      \tag{5}
\]
The first follows from the exact \(L^1\) norm of \(\chi_i\);
the second is Cauchy--Schwarz on \(S_i\).
Whenever both volume bounds have been established, (3)--(5) give
\[
 \boxed{\quad
 \left|\sum_{\rm cells}\int fw\right|
 \le\epsilon\left\{B_w+
 \sqrt{(\Omega P_*R_0)^2+
   (P_{\tau,*}R_0+P_*R_1)^2+
   (P_{\theta,*}R_0+P_*R_\theta)^2}\right\}
 +\sum_i P_i\min\left(
   {\delta_i\over2}F_i\|J_i\|_1,\
   \sqrt{\delta_i/6}E_i\|J_i\|_2\right).
 \quad}                                                    \tag{6}
\]
If only one volume bound is available, use only that corresponding
term. Source bounds may be kept cellwise or on the smaller true strips.
The widths are free mathematical parameters, subject to the support
condition. Any optimization must still include both the reciprocal
width in \(R_1\) and the actual volume term in (5).

A bound on \(f\) only as an abstract \(H^{-1}\) distribution is not
sufficient for the correction term in (4). Likewise a bound on only
\(P_{354}f\) cannot be applied to the full angular \(\psi\). An additional
angular projection and its complete return would be required in that
case. The actual whole-angle Gauss source can be used when its stated
weak and volume bounds apply. If \(L_Ah\) contains that source plus
a potential, parameter, nonlinear or calibration term, those remaining
terms retain their own true charges.

For a single open material element there are no interior \(J_i\).
With a density vanishing at its two outer cuts, \(w\) itself is already
an \(H^1_0\) test and (6) reduces to its usual whole weak pairing.
This observation does not remove the derivatives of the cutoff.

## 4. The original local inputs and the size of their jumps

The original two complete Darboux tests have already had all 4118
internal jumps computed by subtracting their two signed one-sided
radial traces before taking angular absolute sums. The full physical
Wiener bounds, including the original arithmetic radii, are in
run **48257708052**, artifact **16261951320**, member
two-wave-hessians-and-radial-jumps.npz, SHA256
0787374bb9efac8e00570274697392b113b745217a05ccc02e6be518cd44c2b1.
Their definition is the one in the original note
[R628 two complete second variations](../notes/2026-12-09-e68bc6c3-R628-two-complete-darboux-second-variations.md).
The field jumps has the original 4120-node indexing and two columns.
It is not the signed weak-load array from the later compact adjoint run.

For the two nine-element patches the existing genuine bounds give:

| Original internal nodes | Test | Sum of jump bounds | Largest jump bound | Square sum root |
|---|---|---:|---:|---:|
| 3032 through 3039 | \(q_1\) | \(3.284330\,10^{-6}\) | \(1.162842\,10^{-6}\) | \(1.633763\,10^{-6}\) |
| 3032 through 3039 | \(q_3\) | \(3.254484\,10^{-6}\) | \(1.142387\,10^{-6}\) | \(1.625552\,10^{-6}\) |
| 3077 through 3084 | \(q_1\) | \(7.329973\,10^{-8}\) | \(9.746170\,10^{-9}\) | \(2.594593\,10^{-8}\) |
| 3077 through 3084 | \(q_3\) | \(6.469413\,10^{-8}\) | \(8.230209\,10^{-9}\) | \(2.287455\,10^{-8}\) |

All entries are strict outward upper bounds. They bound the normalized
angular \(L^1\) and \(L^2\) norms needed above. Since these are the
original physical modes \(3j\), \(0\le j\le354\),
\[
 \|(J_i)_\theta\|_2\le1062\|J_i\|_2
       \le1062\|J_i\|_{\rm Wiener}.
\]
An actual differentiated signed array can improve this last inequality;
it is not replaced by a soft-band assumption. These input bounds were
read from the existing complete member, without a new PDE calculation.

The displayed jump sizes make the legal replacement available with
explicit local costs. They do not yet establish a numerical value of
(6) for a uniform field ball: its true \(B_w,P_i,P_{\tau,*},
P_{\theta,*},F_i,E_i\) and cutoff widths still have to be supplied.
The independent second-test return, all other terms of the Darboux
remainder, the true caps, physical controls and phase, and the remaining
full finite matching problem are unchanged requirements.


## 5. Exact prices for the original physical widths

Take exactly
\(\delta_i=\frac12\min(t_i-t_{i-1},t_{i+1}-t_i)\) at these sixteen
nodes. Their actual dyadic values lie between
.00043721747674130285 and .00043721747674174694.
Using the original Wiener bound \(b_i\) in place of the smaller
angular \(L^2\) jump norm, the following are strict upper bounds.
The last column is \(\sum_i\delta_i b_i/2\), the coefficient of a
common \(F_*P_*\) in the \(L^\infty\) version of (5).

| Nodes | Test | \(R_0\) | \(R_1\) | \(R_\theta\) | Volume coefficient |
|---|---|---:|---:|---:|---:|
| 3032 through 3039 | \(q_1\) | \(1.394641\,10^{-8}\) | \(5.524912\,10^{-5}\) | \(1.481109\,10^{-5}\) | \(7.179839\,10^{-10}\) |
| 3032 through 3039 | \(q_3\) | \(1.387631\,10^{-8}\) | \(5.497144\,10^{-5}\) | \(1.473665\,10^{-5}\) | \(7.114592\,10^{-10}\) |
| 3077 through 3084 | \(q_1\) | \(2.214842\,10^{-10}\) | \(8.774164\,10^{-7}\) | \(2.352163\,10^{-7}\) | \(1.602398\,10^{-11}\) |
| 3077 through 3084 | \(q_3\) | \(1.952658\,10^{-10}\) | \(7.735513\,10^{-7}\) | \(2.073724\,10^{-7}\) | \(1.414272\,10^{-11}\) |

No floating-point integration or square-root rounding is needed to
verify this table. Regard every binary64 entry of the original arrays
as its exact dyadic rational. Form the positive rational numbers
\[
 s_0=\sum_i\delta_i b_i^2/6,\quad
 s_1=\sum_i b_i^2/(2\delta_i),\quad
 s_v=\sum_i\delta_i b_i/2.
\]
For the four rational decimal bounds in a row,
\((r_0,r_1,r_\theta,v)\), check
\(s_0<r_0^2,\ s_1<r_1^2,\ 1062^2s_0<r_\theta^2,\ s_v<v\).
All sixteen inequalities hold strictly. The root independently read the
original member SHA256 above and performed these integer-rational
comparisons on 2026-12-09 after native execution was restored.

For reproduction the arithmetic is exactly the following function;
arrays are the original member, and b is an exclusive upper node index.

~~~python
from fractions import Fraction as F

def exact_repair_sums(nodes, jumps, a, b, column):
    s0 = s1 = sv = F(0)
    for i in range(a, b):
        left = F(float(nodes[i])) - F(float(nodes[i - 1]))
        right = F(float(nodes[i + 1])) - F(float(nodes[i]))
        delta = min(left, right) / 2
        bound = F(float(jumps[i, column]))
        s0 += delta * bound * bound / 6
        s1 += bound * bound / (2 * delta)
        sv += delta * bound / 2
    return s0, s1, sv
~~~

The generating program for the original member is
[r628_darboux_null_test_pairings.py](../notes/r508_physical_material_integral/r628_darboux_null_test_pairings.py).
Its recorded artifact ZIP is
137c214cbeab52eff75df40fbbe26fa29a568fd94d1a1bae669a32d45ac9f74c.
This verification reuses that already established data and does not
repeat the original field solve. The new numbers price only the explicit
test repair. The source and broken-test factors in (6), and every
other original nonlinear term, retain their stated requirements.
