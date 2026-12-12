# The product of the two focal pressures has a lower bound at every small scale on the saddle phase

**Proved.** In the [double saturation theorem](./R940-the-selected-thick-peak-can-be-forced-to-have-both-principal-curvatures-extremal-almost-everywhere.md) we can select a peak with the following further properties. Denote the two positive spatial projections of its focal measures by $\mu_+,\mu_-$. At almost every area point $p$ of the saddle phase, in local coordinates let $m_\pm(r)=\mu_\pm(B(p,r))$. For every $\delta>0$ and all sufficiently small radii
$$
        m_+(r)m_-(r)\ge r^{6+\delta},
       \qquad \min(m_+(r),m_-(r))\ge r^{4+\delta}.                    \tag{1}
$$
In particular the sign not seen in the area density, if there is such a sign, cannot be completely absent even locally, and its rate of disappearance is coupled to the mass of the other sign. Each nonspherical open patch contains a positive-area set of these points. This selection uses a different frequency sequence from the one imposing very long quadratic blocks. We do not use a conclusion about disjointness of the area densities that requires those blocks.

## Frequencies covering all logarithmic scales

Use the scalar and radius correction of the double saturation proof. For integers $j$ starting sufficiently large set
$$
                K_j=2^{j^2},\qquad a_j=2^{-j^{3/2}},\quad
                L_j=K_j a_j=K_j^{1-o(1)}.
$$
Use $a_j$ as the coefficient of $B_j$ in the series. In a periodic schedule use each of the six offset tests $(s,d)$ with $s=\pm1$ and $d$ a coordinate unit vector, and also ordinary image frequencies in each of the three coordinate directions. One extra position of each period can run through a dense sequence of ordinary directions with repetitions.

Both $\sum_{i<j}L_i=o(L_j)$ and $\sum_{i>j}a_i=o(a_j)$ follow from consecutive ratios. Thus (4) of the double saturation proof gives the same truncation and calibration. On ordinary bumps of width $h=1/K_j$ and amplitude $h^2$ the main price is at least a constant times $L_j h^4$. The lower and higher costs are bounded by constants times $h^4\sum_{i<j}L_i$ and $h^3\sum_{i>j}a_i$ respectively, both little-oh of the main price. This suffices for the nonzero multiplier and full-support tests at ordinary frequencies. On each offset subsequence the moving graph argument gives (5) there with $L=L_j$ because these same two ratios tend to zero and $L_j\to\infty$. The errors $h^{-1/2}$ and $\sqrt{L_j}$ in the resonant determinant test are $o(L_j)$, and the contributions of other terms are $O(\sum_{i<j}L_i+K_j\sum_{i>j}a_i)$. This proves $S^2=k^2 I$ a.e. for this selection too. The orientation-preserving phase alone on a connected open disk would give $dN=\sigma k\,dX$ with a binary scalar, hence constancy by commuting weak derivatives as in the [signed phase argument](./R940-no-locally-finite-perimeter-choice-of-curvature-sign-on-a-nonround-pressure-patch.md). This proves the assertion on nonspherical patches.

## Local oscillatory price with no Hessian cutoff on the favorable sign

Take a saddle Lebesgue point of $S$ in a free chart off the mirrors and net, at which $m_+(r)+m_-(r)\le C_p r^2$ for all small $r$, valid a.e. by area differentiation. Work in the positive octant after reflection. For either $s$ choose one coordinate direction $d$ for which the amplitude $A_s=\langle (I+sRS)d_T,d_T\rangle$ in (3) of the linked proof is positive at $p$. Such a choice exists since the sum is 2. Write $\phi=d\cdot C_s$, and use the corresponding designated offset subsequence.

For a smooth nonnegative bump $\eta_r$ obtained by rescaling a fixed nonzero bump supported in the unit disk to $B(p,r)$, use the first-jet test with normal speed
$$
                      \eta_r\sin(K_j\phi).
$$
Whenever $r\to0$, $j\to\infty$ and $K_j r\to\infty$ along this subsequence, the contribution from the designated term has absolute value at least $c_p L_j r^2$. Indeed its leading integral in magnitude up to the factor $R L_j$ is
$$
             \int \chi \eta_r A_s\sin^2(K_j\phi)\,dA.
$$
Replace the amplitude and coordinate density by their values at $p$, at cost $o(r^2)$ by differentiation. To average the squared sine choose a constant chart vector $v$ with $\partial_v\phi(p)\ne0$, possible by the amplitude condition. Insert the factor $\partial_v\phi/\partial_v\phi(p)$ at the same $o(r^2)$ cost, since the derivative is a Lebesgue function there. Integration by parts of the double-frequency cosine then costs $O_p(r/K_j)=o(r^2)$. This argument works at variable radii, with no pointwise Taylor remainder multiplied by the high frequency. The order-zero remainder is $O(r^2)$ before weighting. The other frequencies cost
$$
         O_p\left(r^2\sum_{i<j}L_i+
             r^2(K_j+r^{-1})\sum_{i>j}a_i\right)=o(L_j r^2).
$$
Tangential velocity does not enter these costs, the localized net term or the diameter term. The last two are $O_p(1)$ by finiteness, and in fact $O_p(r^2)$ after also choosing an area differentiation point of the finite diameter endpoint measure, using the bounded off-net kernel for the net.

At sign $s$ the oscillatory focal terms cancel through first order in the cutoff, by (8) of the double saturation proof. Its price is at most $C r^{-2} m_s(r)$. At sign $-s$ the price is at most $C (K_j^2+K_j/r+r^{-2})m_{-s}(r)$. Therefore
$$
       c_p L_j r^2\le C_p\{r^{-2}m_s(r)+K_j^2 m_{-s}(r)\}.          \tag{2}
$$
All estimates hold along any sequence of these frequencies and radii satisfying the stated limits.

## Choosing the relevant frequency using the other mass

Fix $\theta>0$ small and put
$$
       T=r^{-\theta}\max(r^{-1},r^{-4}m_s(r)).
$$
Choose the first frequency of the designated subsequence at least $T$. Its index has at most a fixed spacing from the preceding such index. Since consecutive logarithms for that subsequence have ratio tending to one, $T\le K_j\le r^{-\theta}T$ eventually, using $T\le C_p r^{-2-\theta}$. Also $a_j\ge r^{\theta/2}$ eventually. Thus the first term on the right of (2) is $o(L_j r^2)$. We conclude
$$
     m_{-s}(r)\ge c'_p r^{5\theta/2}\min\{r^3,r^6/m_s(r)\},
$$
with the infinite convention if $m_s=0$. Since $m_s\le C_p r^2$, this gives the individual lower bound in (1) on taking $\theta$ small. If one sign has mass at least $r^3$, use it as $s$ to get the product. Otherwise use the estimate for both signs. Taking $5\theta<\delta$ proves (1). All estimates are simultaneous at the same area points and for the same peak.