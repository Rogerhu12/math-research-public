# The complete R497 forcing in material Sobolev norms

For the final state beginning `27cddcefea` and its actual phase-corrected metric, write $F=\det(\nabla^2_g v-g)-KW$ and $N=W^{-3/2}F$. The measures below are $d\tau$ and $d\theta/(2\pi)$ on the annulus between the two genuine polar cuts. At every material time,
$$
\|F\|_{L^2_\theta}<1.636\,10^{-9},\quad
\|F\|_{H^1_\theta}<2.569\,10^{-8},\quad
\|F\|_{H^2_\theta}<1.826\,10^{-5},\quad
\|F\|_{H^3_\theta}<.013135 .
$$
Over the complete annulus,
$$
\|N\|_{L^2_{\tau,\theta}}<2.565\,10^{-9},\qquad
\|w^2N\|_{L^2_{\tau,\theta}}<7.608\,10^{-9}.
$$
The full data for a weak problem also contain the true polar cap boundary terms. This calculation bounds the interior forcing.

## Material Fourier coefficients

The R497 receipt bounds $U_j=\sup_\tau|a_j(\tau)|$ for all 195 coefficients in $F=\sum_{j=0}^{194}a_j\cos(jy)$. Put $\phi=3\theta$, $z=e^{i\phi}$, $a$ equal to the exact binary64 warp $.43$, and $b(z)=(z-a)/(1-az)=e^{iy}$. Then $f_k=\sum_j a_j c_{jk}$ in the physical cosine series, where $c_{jk}=[z^k]b(z)^j$. Multiplication by $1-az$ gives
$$
 c_{jk}=c_{j-1,k-1}-a c_{j-1,k}+a c_{j,k-1}.
$$
Use $c_{00}=1$, zero at negative subscripts and $c_{0k}=0$ for $k>0$. With $a=p/D$ dyadic, round each recurrence to nearest on the grid $2^{-512}$. If the preceding row error in integer units is $E_{j-1}$, the uniform error in the new row is at most
$$
 E_j=\left\lceil\frac{(D+p)E_{j-1}+D/2}{D-p}\right\rceil,\qquad E_0=0 .
$$
This follows by induction in $k$, since the propagated error from the same row has coefficient $a<1$. Multiply the resulting absolute coefficient enclosures by the outward-rounded $U_j$ and add over $j$. This covers $0\le k\le2048$ at every radius.

For larger $k$, set $R=3/2$. The maximum of $|b(z)|$ on $|z|=R$ is $b(R)$. Apply Cauchy's inequality to the positive-power series $\sum_j a_j b(z)^j$ to obtain $|f_k|\le R^{-k}\sum_j U_j b(R)^j$. Weighted tails follow by summing a decreasing-ratio geometric majorant. Some uniform bounds are

| material harmonics | sum of absolute coefficients | $H^1_\theta$ | $H^2_\theta$ |
|---|---:|---:|---:|
| $k>256$ | $4.031\,10^{-11}$ | $5.167\,10^{-9}$ | $4.052\,10^{-6}$ |
| $k>384$ | $1.103\,10^{-16}$ | $2.044\,10^{-14}$ | $2.389\,10^{-11}$ |
| $k>512$ | $1.077\,10^{-24}$ | $4.192\,10^{-22}$ | $6.471\,10^{-19}$ |

Here $\partial_\theta$ has multiplier $3ik$, and $H^m_\theta$ uses $(1+9k^2)^{m/2}$. The full absolute coefficient sum is less than $7.057\,10^{-9}$.

## Gram matrix of physical derivatives

Let $J(y)=(1+a^2+2a\cos y)/(1-a^2)$. Then $\partial_\theta=3J\partial_y$, and the physical normalized angular average uses $dy/(2\pi J)$. The Gram entries at order zero are
$$
 G^0_{jk}=\tfrac12\big[(-a)^{|j-k|}+(-a)^{j+k}\big] .
$$
This follows from the Fourier series of the Poisson kernel $1/J$, including the constant mode. For $m\ge1$ define $T_j=\partial_y(3J\partial_y)^{m-1}\cos(jy)$. The Gram entries are $G^m_{jk}=9\langle J T_j\overline{T_k}\rangle_y$. They vanish for $|j-k|>2m-1$ by Fourier support. The coefficients of $J$ are rational, so finite Fourier multiplication and integer dot products evaluate each entry exactly. Thus $\sum_{jk}U_jU_k|G^m_{jk}|$ bounds the squared derivative norm. Binomial summation gives the complete Sobolev norms above.

## Normalized forcing, including its infinite high tail

On the complex material circle $|z|=\rho=1017/1000$, $1\le|b(z)|\le b(\rho)$, so
$$
 |\cos(jy)|\le [b(\rho)^j+b(\rho)^{-j}]/2 .
$$
R496 proves $\operatorname{Re}W>.5689$ on $|\operatorname{Im}\phi|\le.017$, which contains this circle and its reflection. The positive real branch extends there and $|W^{-3/2}|<2.34$. Summing the residual coefficients gives $|F|<1.1950\,10^{-8}$ and $|N|<2.797\,10^{-8}$ on the circle. Parseval applied to the positive and negative halves yields, with this last bound denoted by $M$,
$$
 \|P_{k>h}N\|_{H^m_\theta}
 \le\sqrt2 M \sup_{k>h}(1+3k)^m\rho^{-k}.
$$
At $h=1024,2048,4096$, respectively, the uniform $H^1_\theta$ bounds are $3.814\,10^{-12},2.430\,10^{-19},4.932\,10^{-34}$. The $H^2_\theta$ bounds are $1.174\,10^{-8},1.494\,10^{-15},6.063\,10^{-30}$.

The normalized forcing also obeys the full, unprojected real bound $\|N\|_{H^1_\theta}<3.461\,10^{-7}$. For clarity, compose $W$ on $|\operatorname{Im}\phi|<s=.017$ with the half-plane map taking the real value $W_0$ at a chosen angle to zero, using $L=.5689$ as the lower real-part bound. Schwarz's lemma and the strip map $\tanh(\pi(\phi-\phi_0)/(4s))$ give $|W_\phi'|\le\pi(W_0-L)/(2s)$. Consequently
$
 |\partial_\theta W^{-3/2}|\le {9\pi\over4s}\sup_{W_0>L}(W_0-L)W_0^{-5/2}
 <180.15 .
$
The maximum occurs at $W_0=5L/3$. Use $W^{-3/2}<2$ on the real axis and the complete physical $L^2$ bounds above separately on $F$ and $\partial_\theta F$.

On the real axis $W>.6315$ implies $W^{-3/2}<2$. R497 bounds $\int\sup_\theta|F|\,d\tau<1.004316869\,10^{-9}$. Hence
$$
 \|N\|_{L^2_{\tau,\theta}}\le
 2\big(\sup_\tau\|F\|_{L^2_\theta}\int\sup_\theta|F|\,d\tau\big)^{1/2}.
$$
The same-state R496 full-radius bound $w<1.722$ gives $w^2<2.966$ in the area density. The [paired metric transfer](2026-12-06-e68bc6c3-R487-low-schur-paired-transfer.md) and [whole-annulus receipt](2026-12-06-e68bc6c3-R487-low-schur-bidirectional-operator-receipt.json) specify its input.

## Linear and quadratic errors in using the corrected mixed operator

Write $B=\nabla^2v-g$, with $B_{22}$ in the orthonormal angular direction $e_2$. For a fixed metric the exact weak identity from R476 is
$$
\begin{aligned}
 W^{-3/2}F(v+h)={}&N+\widetilde Lh+
 \operatorname{div}\left(\frac{\chi F W^{-3/2}}{B_{22}}
              (e_2\otimes e_2)\nabla h\right)\\
 &+3F W^{-5/2}(h-\langle\nabla v,\nabla h\rangle)
 +W^{-3/2}\big(\det\nabla^2 h+K|\nabla h|^2\big).
\end{aligned}
$$
The factor on the left is frozen at $v$. The divergence identity first applies to compactly supported tests. Its bilinear form on the full annulus uses the corresponding conormal boundary terms. The linear defect has norm at most $5.126\,10^{-8}$ from $H^1(g)$ to its weak dual with this convention. Indeed the divergence coefficient is bounded by $\|F\|_\infty/(\inf W^{3/2}\inf|B_{22}|)$ and the remaining coefficient by $3\|F\|_\infty\sqrt{1+\|\nabla v\|_\infty^2}/\inf W^{5/2}$, with $|B_{22}|>.3882$ and $|\nabla v|<2.105$. No inversion or small-divisor loss is included in that price. In two dimensions the quadratic determinant uses one radial Hessian factor times one angular Hessian factor, minus the square of the mixed factor. In an angular Sobolev algebra it therefore admits an $L^1_\tau$ cost using respectively $L^1_\tau$ times $L^\infty_\tau$, and $L^2_\tau$ squared.

For a true corrected solution, compare orthonormal components using each metric's radial and angular directions. Algebraically,
$$
 \delta B_{11}=
 \frac{2B_{12}\delta B_{12}+(\delta B_{12})^2+
       \delta(KW)-F-B_{11}\delta B_{22}}{B_{22}+\delta B_{22}} .
$$
Set $d=2.5\,10^{-5}$ and assume $|\delta v|\le d$ and $|\delta v_\tau|,|\delta v_\theta|\le dw$ with $w$ the reference radius. If $|\delta\log w|\le e$ then
$$
 |\delta W|\le 2d+ e^{2e}(2\cdot2.105\sqrt2d+2d^2)+(e^{2e}-1)2.105^2,
 \quad |\delta(KW)|\le9.582|\delta W|+|\delta K|(7.001+|\delta W|).
$$
R494 gives $|B_{11}|<18.02$ and $|B_{12}|<17.015$. For fixed metric, $|\delta B_{12}|,|\delta B_{22}|\le.00165$ imply the operator norm of the full Hessian difference is below $.22878$ by the maximum absolute row sum. With $e\le10^{-5}$, $|\delta K|\le.00025$, the corresponding two component bounds $.00160$ give $.22870$. Both fit the $.23$ R494 allowance. These are sufficient correction budgets contingent on a genuine zero.

## Reproduction

The [executable](2026-12-06-e68bc6c3-R497-complete-physical-forcing.mjs) reads the [original R497 receipt](2026-12-06-e68bc6c3-R487-continuous-physical-residual-receipt.json), checks its Git blob, and compares the complete material-envelope hash and its bounds with the [short receipt](2026-12-06-e68bc6c3-R497-complete-physical-forcing-receipt.json). It uses the original 11906 closed radial pieces through their certified coefficient envelopes. No radial re-sampling is involved.
