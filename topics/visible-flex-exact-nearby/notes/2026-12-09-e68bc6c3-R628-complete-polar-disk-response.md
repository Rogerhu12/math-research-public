# Eight real scalar bounds on both complete regular polar disks

For the actual R618 response at the explicit R607 lock, take the physical Dirichlet cap at each new cut height, including the northern scale change. The following are upper bounds on the change of the scalar and its derivatives from the old cap. Each bound holds on the entire indicated disk, through its pole. Together with the annular correction in [the full Cauchy reconstruction](2026-12-09-e68bc6c3-R628-closed-cauchy-response.md), the largest of the eight real bounds on the closed surface is **less than .000999135335**.

| Physical quantity | South | North |
|---|---:|---:|
| Scalar value | \(1.975745\,10^{-8}\) | \(3.010116\,10^{-8}\) |
| Either orthonormal first derivative | \(1.077176\,10^{-6}\) | \(3.082979\,10^{-6}\) |
| Any of the three orthonormal Hessian entries | .000058733650 | .000316200560 |
| Either coordinate first derivative divided by \(w^2\) | .000058751275 | .000316295448 |

These estimates concern the specified step and its two genuine regular caps. The independent rotation equation, the linear difference between the raw and type-fixed Gauss equations, and a uniform inverse estimate for a further nonlinear step retain their own bounds.

## From the physical cut to the complete curvature history

Use the original normalized metric while comparing two Dirichlet solutions on the same cap. Write \(s=w\rho|d_A|\), where \(d_A<0\) is the original mean-normal chart parameter. The [physical cut measurements](2026-12-09-e68bc6c3-R628-directional-polar-response.md) give the unweighted curvature-input bound \(U=\sum_{n\ne0}|n|(|n|-u)|h_n|/s\), the relative mean \(m=|\langle h\rangle|/d_A^2\), and \(h_0=\|h^\circ\|_1/s\). Physical frequencies have the form \(n=3j\).

| Input bound | South | North |
|---|---:|---:|
| \(U\) | .00001209820 | .00006517239 |
| \(m\) | \(1.027694\,10^{-13}\) | \(5.640791\,10^{-13}\) |
| \(h_0\) | \(2.234805\,10^{-9}\) | \(1.320773\,10^{-8}\) |
| Original normalized angular input \(T_0\) | .00125 | .00021 |
| \(s\) | .000712 | .000128 |
| Absolute log scale \(g\) | 0 | \(2.289\,10^{-12}\) |
| Geodesic pole-to-cut length \(L\) | .01834 | .00975 |

For northern log scale \(\gamma\), first replace the new cut datum \(V_A+h\) by \(e^{-2\gamma}(V_A+h)\). Set \(e=1+3g\). In the fixed metric the angular input and mean increments are at most \(U'=eU+3gT_0,\ m'=em+3g(.500802)\). The complete weighted trace segment is inside the chart by the cited cut calculation. The coefficient bounds in the [full polar differential](../results/R597-complete-nonlinear-polar-rows-at-the-cauchy-matched-root.md) hold in the unweighted Wiener norm by decreasing the exponent to zero for the same solution. Equations (9) and (14) there give, along the segment,
\[
 x=|\partial_\lambda\log |d_0||\le
 \frac{m'/.998^2+.000426\,U'/.998}{1-.00080284},
 \qquad a_*=\|\partial_\lambda A\|_1
 \le \frac{U'}{.998(.989153)}+.003000411x .
\]
Here \(A\) is the complete nonconstant curvature datum at the cut. The physical signed support on the cut is \(d_0(1+D)\), with \(|d_0|<1.002(2.12)\), \(\|D\|<.0000012\) and \(\|\partial_\lambda D\|\le .000343201a_*+.0000004128x\). Integrating the differential therefore bounds its change by
\[
 d_c=1.002(2.12)\{1.0000012x+.000343201a_*+.0000004128x\}.
\]
This keeps the mean and all angular orders of the support.

Use the [R478 half-line curvature equations](../results/R478-two-genuine-threefold-polar-caps-with-full-quantitative-boundary-graphs.md). Their history norm sums the coefficientwise suprema weighted by \(e^{-\tau/2}\), with the cut at zero. In that norm \(\|\Delta a\|+\|\Delta b\|\le 2a_* /(1-.091)\) throughout the complete disk. Both curvature histories lie in the original .007 ball. In a common orthonormal meridional and angular frame their respective shape operators have the formula
\[
 B=\frac{\rho}{w}
 \begin{pmatrix}(b^2+c)/(1+a)& b\\b&1+a\end{pmatrix}.
\]
The clock \(c\) agrees for the two fixed-metric solutions, \(|c-1|<.000022\), and \(\rho/w<1.000025\) on both caps. By bounding the absolute row sums of the difference, we obtain
\[
 D_B=\|\Delta B\|_{\infty,\mathrm{op}}\le
 1.000025\max\!\left\{\frac{1.000022+.007^2}{.993^2},\
                   1+\frac{.014}{.993}\right\}\frac{2a_*}{.909}.
\]
The two separate bounds \(d_c,D_B\) are below \(1.991366\,10^{-8},2.734870\,10^{-5}\) south and \(1.072813\,10^{-7},1.473261\,10^{-4}\) north. Each individual shape operator has norm below 1.021 by the same row sum, using \(\|a\|+\|b\|\le .007\).

## Interior scalar and support

For the intrinsic scalar \(v=|X-O|^2/2\) and signed support \(d=(X-O)\cdot N\), the Gauss and Weingarten equations in the stated convention give
\[
 \nabla^2v=I+dB,\qquad \nabla d=-B\nabla v .
\]
The [whole positive-cap estimates](2026-12-08-e68bc6c3-R607-whole-positive-strong-recovery.md) give \(|d_A(\tau,\theta)|\le\sqrt{2v_A}<2.145\) and \(\|\nabla^2v_A\|<3.17\) on the base disk. Here \(d_A(\tau,\theta)\) denotes its support function in the interior. Threefold invariance forces each scalar differential to vanish at the pole. In outward conformal time the radial arc to any point has length \(\ell(\tau)=\int_{-\infty}^{\tau}w\,dt\le w(\tau)/.9997\), since \(w'=uw\) and \(u>.9997\) throughout. In particular \(\ell\le L\) as tabulated.

Write \(H=\sup\|\nabla^2\Delta v\|_{\rm op}\), \(D=\sup|\Delta d|\) on the fixed disk. These suprema are finite by regularity of the two charts. Parallel transport along each meridian from its pole gives \(|\nabla\Delta v|\le\ell H\) and \(|\nabla v_A|\le3.17\ell\). Integrate the difference of the support gradients from the cut. The two identities yield
\[
 D\le d_c+1.021 L^2H+3.17 L^2D_B,\qquad
 H\le1.021 D+2.145D_B .
\]
Hence
\[
 H\le
 \frac{1.021d_c+(2.145+3.17(1.021)L^2)D_B}{1-(1.021L)^2}.
\]
The denominators are positive. At every radius either orthonormal gradient component costs \(LH\), and either coordinate derivative divided by \(w^2\) costs \(H/.9997\). The inequality extends by limits to the pole, where the regular Cartesian Hessian is defined. The cut value changes by at most \(2.12^2m'+s(eh_0+3gT_0/6)\), since \(|n|(|n|-u)\ge6\) on the nonconstant threefold orders. Add \(L^2H\) to obtain the value bound everywhere.

Finally use the exact homothety \(v_{\gamma,V}=e^{2\gamma}v_{0,e^{-2\gamma}V}\). In the two physical metrics the value, orthonormal gradient, and orthonormal Hessian or \(w^{-2}\) derivatives have outer factors \(e^{2\gamma},e^\gamma,1\), respectively. In the common original material frame the scalar increment can instead be compared with the single factor \(e^{2\gamma}\) on each slot. Each original slot has magnitude below 3.3. The table uses the uniform upper bound \(e\,b+3.3(3g)\) for either comparison, where \(b\) is its fixed-disk bound. The zero-height annular lift preserves these Dirichlet caps exactly. [Rational evaluation of every bound](2026-12-09-e68bc6c3-R628-complete-polar-disk-response.mjs).
