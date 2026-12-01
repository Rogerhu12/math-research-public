# Full moving angular cap bound from radius $67/64$ by a two-ended periodic kernel

At every actual solution in the closed [R244](../results/R244-positive-continuum-with-one-pointwise-amplitude-exit.md) domain on its $s=0$ split construction,
$$
 \sup_{67/64\le r\le25/8}
    [\|(T-Q_b)_1(r)\|_\infty+\|(T-Q_b)_2(r)\|_\infty]
 <5.526\,10^{-7}<5.6\,10^{-7}.
$$
The physical data at $L=9/10$, the independent true regular exterior and its height, and both original mean coordinates belong to this same state. The estimate persists with a strict contact margin on the corresponding sufficiently small positive pinned parameters by [R246](../results/R246-nonzero-pinned-bridge-parameters-in-the-new-positive-continuations.md).

## The real characteristic and the full Fourier kernel

Write $p=(u,v)=T-Q_b,\ z=\Pi v,\ \mu=\sqrt K,\ \sigma=-\gamma m_T\mu>0$, $x=\int_L^r\sigma$ on the actual cap. For any fixed output follow its actual scalar characteristic $\Phi'=-d(r,\Phi)$, and use $y=\phi-\Phi(r)$. Let $a_0$ be the intrinsic radius factor with $a_0'/a_0=\beta$, $s_0=1/C_{\rm ref}$ the rotational even state, and $\ell=Ks_0^2$. Put
$$
 h={a_0^2\over s_0^2\sqrt\mu},\qquad U=u+i\mu v,\qquad \mathcal U=h U .
$$
The coefficients and the states are evaluated in their original moving angle translated by $\Phi(r)$. In the [exact oriented equation](R254-full-pointwise-positive-interior-from-true-characteristic-Cauchy-kernels.md), after multiplication by $h$ the principal operator in $x,y$ is $\partial_x-i\partial_y$, plus the real scalar term $(d(r,\Phi+y)-d(r,\Phi))\partial_y/\sigma$ on the right. The rotational part of the remaining local matrix has diagonal entries $-\beta(1+\ell),\beta(1-3\ell)+\mu'/\mu$ before weighting. The original radial identity $s_0'=\beta s_0(1-\ell)$ gives $h'/h=2\beta\ell-\mu'/(2\mu)$. Thus its weighted residual has norm
$$
 |\beta(1-\ell)+K'/(4K)|.
$$
This signed scalar is evaluated on each native interval before absolute values.

Set $b=\mu|s_0|$ and take $\epsilon$ to bound the error of each of $(Q_{b,1},\mu Q_{b,2})$, $(T_1,\mu T_2)$ from $(0,\mu s_0)$ in Euclidean pointwise norm. The complete native cubics and their selected corrections give
$\epsilon=u_b^++\mu v_b^++5.6\,10^{-7}$ with $u_b^+\ge|Q_{b,1}|,\ v_b^+\ge|Q_{b,2}-s_0|$; throughout $0<\mu<1$. The local weighted reaction correction has operator norm at most $|\beta|(6b\epsilon+3\epsilon^2)$. Indeed the square $S_T$ changes by at most $2b\epsilon+\epsilon^2$, and the outer product of the weighted reference state and the sum of the two weighted states changes by at most $4b\epsilon+2\epsilon^2$. The scalar drift satisfies $\|d_\phi\|_\infty\le D_d=2|\beta|(2b\epsilon+\epsilon^2)$ after subtracting its angular mean. The full periodic primitive contribution costs at most $.454|\beta|D_1(2b+2\epsilon)\sup_\phi|U|$ in the unweighted $dr$-source. Here $D_1$ is the actual native angular derivative of the fixed reference, and the normalized $L^2\to L^\infty$ primitive bound is $\pi/\sqrt{48}<.454$. The independent mean and ordinary source cost $g=g_0+\gamma\mu D_1 Z$ with $Z=6.667889\,10^{-9}$.

For each positive Fourier number $4j$, $(\partial_x+4j)\mathcal U_{4j}$ is propagated from the **left**, and for $j<0$ from the **right**. In normalized angular measure the nonzero one-sided kernel at optical distance $t>0$ is
$$
 {\cal K}(t,y)=\frac{q e^{4iy}}{1-qe^{4iy}},\qquad q=e^{-4t},
 \qquad \|{\cal K}(t)\|_1\le k(t)=\sqrt q\,\operatorname{atanh}\sqrt q .
$$
The negative kernel is its conjugate. The bound follows by $\sin(|4y|/2)\ge |4y|/\pi$ for the nearest angular representative and integration of the resulting elementary reciprocal square root. Moreover
$$
 |y\,\partial_y{\cal K}|\le{\pi\over1+q}|{\cal K}|
$$
on the nearest quarter-period, since $|1-qe^{4iy}|\ge(1+q)|\sin(2y)|$. Integrate the true scalar drift by parts in angle at the output characteristic $y=0$, retaining the derivative of the scalar too. This costs $(1+\pi)D_d k(t)$ on $\sup|\mathcal U|$, with the radial $1/\sigma$ canceled by $dx=\sigma dr$. One can first take distinct output and source radii and then omit a shrinking radial interval. The integrable bound $k(t)=O(1+|\log t|)$ justifies the limit; the original state is $C_rH^3$ with bounded differentiated angular fields on compact pieces. Thus the total radial coefficient on $\sup|U|$ is the sum $G$ of the signed rotational norm, local correction, full primitive norm and $(1+\pi)D_d$. The independent zero mode is restored at the output as $i\mu z$, since the odd state has mean zero.

## Four left modes at the actual moving angle

For a true state let $\phi=\phi_T(\theta)$ denote its inverse physical angle. Then $\phi_\theta=m_TC_T,\ \phi-\theta=m_TI_\theta C_T$ by parity and the common angular origin. At $L$, [the four weak cut observations](R257-slope-free-weak-defect-and-four-genuine-physical-cut-coefficients.md) give $|Y_{4j}|\le y_j=(532.652,28.202,11.633,9.927)_j10^{-12}$ for the actual $Y=P_\perp(C_T-C_b)$. The charged [outer calculation](R251-three-slope-free-derivatives-and-pointwise-exterior-from-55-over-32.md) also gives $\|Y(L)\|_2<1.06\,10^{-7}$, $\|B_T-B_b\|_\infty<2\,10^{-7}$ on the cap and $\|d(R)\|_A<5.5\,10^{-12}$, where $d_M=(JD)_M+q_{|M|}Y_M,\ D=B_T-B_b,\ q_{|M|}<1.39$. For a single $M=4j$, the same original R133 backward reference kernel bounds
$$
 |D_M(L)| \le 1.39\,y_j+5.5\,10^{-12}
 +{1\over\sqrt2}\int_L^R e^{-M\int_L^r s_D}
 \big[1.431 M s_D Q+.365\, g_0\big]\,dr .
$$
Here $Q$ is the full local physical Gauss source from the outer calculation and $s_D$ is its lower native rate with the same $1.431$ compensation. Both signs occur in the $L^2$ norm of each real forcing mode. The factor $1/\sqrt2$ applies also to the fixed real Hilbert multiplier rows. The four new left outputs are evaluated separately using their actual $M$, with full radial edges and the original common cubic and ordinary source expenses.

The fixed selected angle obeys $\|\phi_b-\theta\|_\infty<.013336/4=.003334$ from the original [cut Jacobian estimate](../results/R195-actual-selected-positive-continuation-to-a-single-body-exit.md). This uses the fixed baseline alone and the Fourier primitive there. Also $\|(C_b)_\perp\|_\infty<.0043$, using $|m_b|>3.2,\ \|j_b-1\|_\infty<.013336$ in $C_b=1/(m_b j_b)$ and $\Pi C_b=1/m_b$. The [genuine cut scalar](../results/R133-supplement-actual-selected-cut-shape-mean-and-component-bounds.md) and $Z$ give $|m_T|<3.3$. Both physical odd components are $<.0068$ by the [actual centre](../results/R207-actual-unweighted-full-angular-positive-cap-displacement.md) and the pointwise cap box. For the angular difference,
$$
 \Delta\phi=m_T I_\theta Y+z I_\theta C_b,\qquad
 \|\Delta\phi\|_2\le
 3.3(1.164822\,10^{-9}/4+1.06\,10^{-7}/20)+Z(.0043)/4<1.9\,10^{-8}.
$$
Here the first four and the remaining Fourier pairs have their respective actual reciprocal frequencies.

At the moving coefficient, changing variables gives the exact moment formulas
$(u_{\rm state})_M=m_{\rm state}\langle B_{\rm state}e^{-iM\phi_{\rm state}}\rangle_\theta$ and
$(v_{\rm state})_M=m_{\rm state}\langle e^{-iM\phi_{\rm state}}\rangle_\theta$.
Write $P=.003334,\ Q_\phi=1.9\,10^{-8}$.
For $u=T_1-Q_{b,1}$, comparing the $D$ coefficient first at $\theta$, then at $\phi_b$, and translating the full $B_T$ to $\phi_T$ gives
$$
 |u_M|\le3.3[|D_M|+MP(2\,10^{-7})+M(.0068)Q_\phi]+Z(.0068).
$$
For $v=T_2-Q_{b,2}$, the zeroth term costs $Z|\langle e^{-iM\phi_b}\rangle|\le Z(.013336)$ by the moving Jacobian $j_b$. The true exponential difference has leading term $-iM\langle e^{-iM\theta}\Delta\phi\rangle$, where $M|(\Delta\phi)_M|\le3.3\,y_j+Z(.0043)$ exactly. Replacing $\phi_b$ in this first variation costs $M^2 P Q_\phi$; the full exponential remainder costs $M^2 Q_\phi^2/2$. Therefore
$$
 |v_M|\le3.3[3.3 y_j+Z(.0043)+M^2(PQ_\phi+Q_\phi^2/2)]+Z(.013336).
$$
The common native cap entrance has $\mu(L)<.41$. These calculations bound $|U_{4j}(L)|\le h_j=|u_{4j}|+.41|v_{4j}|$ for $1\le j\le4$. Arbitrary real characteristic translations preserve each modulus. All higher positive boundary modes are retained via the translated kernel $q^4 e^{16iy}{\cal K}$, costing $q^4 k(t)X$. At the right boundary the entire other Hardy projection costs $k(t)X$. Thus no new regular endpoint identity is presumed.

## Full spatial bounds from the integral inequality

The definite kernel integral is $S(t)-S(t+v)$, with
$$
 S(t)=\tfrac14[(1+e^{-2t})\log(1+e^{-2t})+(1-e^{-2t})\log(1-e^{-2t})],
 \qquad S(0)=\log(2)/2 .
$$
On each closed physical radial cell $i$, bound $\sup |U|$ by $b_i$. A source cell $j$ of length $v$ with optical speed lower $s_j$ contributes at most
$$
 {h_j^+\over h_i^-}\ {S(t)-S(t+s_jv)\over s_j}\,(G_j b_j+g_j).
$$
Here $h_j^+$ is the upper bound for the radial weight, unrelated to the four indexed boundary coefficients. The distance $t$ may use the accumulated lower speeds between the two facing cell edges. For the same cell, pay this whole expression twice, once in each direction. This follows by monotonicity of $k$, integrating in the original $dr$ with the source's own lower speed. Add the two nonzero boundary responses, including their actual weight ratios with the output, and $\mu_i^+Z$ for the mean. Start with the closed $X$ everywhere and the stronger $4.78\,10^{-7}$ on the [previous exterior](R251-three-slope-free-derivatives-and-pointwise-exterior-from-55-over-32.md). At either exterior endpoint the direct $X$ bound suffices. Sixteen applications of the nonnegative inequality, intersecting each new bound with its predecessor, are valid without a contraction or an inverse hypothesis. Finally the two separate component suprema cost $b_i(1+1/\mu_i^-)$.

The [verifier](../notes/astra-fa7bea82-positive-periodic-cap-gates.py) reads in order the original native parts directory, complete PRIMITIVE log, 949 original physical rates, and the complete signed Part004 cubic archive. Coefficients are intersected with their midpoint plus whole derivative enclosures. The coarse outward rate and radial weight boxes are taken only after intersection with every original mark. The table for the decreasing kernels first rounds distances down and widths up on a $2^{-15}$ optical mesh, then encloses the elementary functions in decimal precision 55 and the iterations in integer fixed point. The individual entropy logs have arguments between $1-e^{-2/32768}$ and $2$ away from the separately evaluated $n=0$. The additive $10^{-50}$ enlargement covers arithmetic and all final transcendental roundoffs on this range. The complete successful output is

    full optical cells 570 lower endpoint 67/64 left positive coefficients [4.5804848918732364e-08, 5.975997571085352e-08, 7.874856254559732e-08, 9.982366535405789e-08] bulk pointwise 5.525017091605798e-07 exterior including outer proof 5.525017091605798e-07

The inequality is on the entire true angular field at every radius of the stated interval.

Verifier SHA256: `52ed2c04c1e3a2725b706d483f67d0fecd6f587b80d09fa2f6063f15b61be0e1`. The original four input identities and the full source are retained. Enlarging the displayed final binary64 number by one ulp still gives the stated $5.526\,10^{-7}$ strict bound; the exact integer comparison is against $5.6\,10^{-7}$.
