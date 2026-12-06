# The full first angular correction at either genuine turn

Use the R508 collar, true turning-circle curvature angle, positive inward distance $t$, complete coupled Poisson trial $P$, and raw boundary conormal. The inner product in $\phi$ has density $a_0$. Put $A_1=(a/a_0)_t(0)$, $D_1=(d/d_0)_t(0)$ and
$$
 C_1=\tfrac3{10}A_1+\tfrac15D_1.
$$
As an operator on all high traces at this physical reference, the whole positive form has
$$
 \|\Pi_N(\widehat\Lambda-D_0(L_0/q_0^2)-M_{C_1})\Pi_N\|
       =O(N^{-2/3}).
$$
Here $\Pi_N$ contains every true even threefold $L_0$ eigenorder at least $N$, and $M_{C_1}$ is multiplication by the displayed *one* function of the true curvature angle. The estimate is in the unnormalized boundary measure of R508. The critical normalization $T^{-1/2}$ on both sides hence gives $O(N^{-4/3})$. The earlier quantitative estimates for $\widehat\Lambda-\Lambda_P$ account for only one summand of this remainder. The proof below identifies the other constants; it does not claim that the earlier numerical table applies to the difference from $M_{C_1}$.

### Radial identities for the actual curvature

For $\nu>0$ let $Y=Y_{\nu^2}$, $f_\nu=\sqrt t\,Y'$, $g_\nu=\nu\sqrt{tk}\,Y$, $I_f=\|f_\nu\|^2$, $I_g=\|g_\nu\|^2$, in $L^2(0,L)$. Integration by parts, with $Y(0)=1,Y(L)=0$, gives
$$
 I_f+I_g=\tfrac12,\qquad
 2 I_f-3 I_g=L^2Y'(L)^2+\int_0^L \nu^2t(tk'-k)Y^2\,dt.
$$
The second identity follows by integrating the derivative of $t^2(Y'^2-\nu^2 kY^2)$. With $k\ge c t>0$ inside and $k(0)=0$ simple, the R508 $t^2$ energy identity, $|tk'-k|\le\|k''\|_\infty t^2/2$ and $|Y'(L)|^2\le8L^{-3}\int Y^2$ give
$$
 |I_f-3/10|=|I_g-1/5|
 \le \tfrac15\left(8/L+\|k''\|_\infty/(2c)\right)\int_0^L Y^2\,dt .
$$
In particular this is $O(\nu^{-2/3})$. An estimate localized before a thin blend can replace the global $k''$ bound. If $H=\partial_{\log\nu}Y$, differentiating the regular Dirichlet problem gives zero boundary values for $H$ and $-H''+\nu^2kH=-2\nu^2kY$. Multiplication by $tH$ makes the term $\int H'H$ vanish. Consequently
$$
 \|\partial_{\log\nu} f_\nu\|^2+
 \|\partial_{\log\nu}g_\nu\|^2=I_g\le\tfrac12 .
$$
This statement holds for the actual finite collar with its actual $k(t)$. For each of the two kernels, its mixed inner product equals the arithmetic mean of its own two diagonal entries minus half the squared difference of the two vectors. Thus the sum of the two absolute deficits is at most $\frac14\log^2(\nu/\mu)$ for all pairs $\nu,\mu>0$. The sharper pure-Airy constants apply to the infinite linear-profile model. [Exact pure-Airy comparison](2026-12-07-e68bc6c3-R508-exact-airy-offdiagonal-moment-deficits.md)

### Recovering one multiplication operator on the complete angular space

Set $\mu_j=\sqrt{\ell_j}$ and let $e_j$ be orthonormal $L_0$ eigenfunctions. The functions $v_j=e'_j/\mu_j$ for $j\ge1$ are orthonormal in $L^2(a_0\,d\phi)$ on the odd subspace. Their eigenoperator is $-\partial_\phi(a_0^{-1}\partial_\phi(a_0\,\cdot))$. Conjugating both operators by $\sqrt{a_0}$ gives Schrödinger potentials $V_\pm=\pm p'/2+p^2/4$, $p=(\log a_0)'$. Their first derivatives are bounded at the actual roots by the R498 potential and $p'=2V_+-p^2/2$. All relevant multiplication coefficients are even and smooth in angle.

For either of these bases and an even four-times differentiable multiplier $M$, write $M_{mn}$ for its matrix. Double commutation in the unweighted Schrödinger coordinate gives
$$
 [L,[L,M]]=4M''\partial_\phi^2+4M'''\partial_\phi+M''''+2M'V_\pm'.
$$
Use full periodic extension when integrating by parts. If $m,n\ge N\ge978$, $h=|m-n|>0$, $d=\min(m,n)$, the R498 min-max bounds give $|\ell_m-\ell_n|\ge8.99(m+n)h$. For either potential bounded by $V_*$ and $|V_\pm'|\le V'_*$ one can use
$$
 |M_{mn}|\le C(M)\frac{d^2}{(m+n)^2h^2},\quad
 C(M)=\frac{4(9+(2.520+V_*)/N^2)\|M''\|_\infty+
 4\sqrt{9+(2.520+V_*)/N^2}\,\|M'''\|_\infty/N+
 (\|M''''\|_\infty+2\|M'\|_\infty V'_*)/N^2}{8.99^2}.
$$
Indeed apply the double commutator to the smaller eigenorder and use $\|\partial_\phi^2 e\|\le\ell_d+V_*$ in normalized unweighted coordinates. The two sectors have the same positive eigenvalues. For unequal $m,n\ge N$, $|\log(\mu_m/\mu_n)|\le1.002h/d$, by $\sqrt{9j^2-2.520}\le\mu_j\le\sqrt{9j^2+2.520}$. Combining this with the last kernel inequality and summing $(m+n)^{-2}$ by Schur bounds the total off-diagonal deficit by
$$
 \frac{.252}{2N-1}\,[C(A_1)+C(D_1)].
$$
The errors from replacing the two diagonal moments by $3/10,1/5$ are bounded in operator norm by their uniform errors times $\|A_1\|_\infty,\|D_1\|_\infty$. This uses the exact anticommutator of each diagonal error with its bounded multiplier, before estimating off-diagonal deficits.

It remains to compare the angular multiplication in the odd derivative basis to the multiplication in the original even basis. The product rule for $L_0$ gives exactly
$$
 \langle v_m,M v_n\rangle=
 \left(1+\frac{(\mu_m-\mu_n)^2}{2\mu_m\mu_n}\right)M_{mn}
 -\frac{(L_0 M)_{mn}}{2\mu_m\mu_n} .
$$
The first excess costs at most $.504 C(M)/(2N-1)$ by the same Schur sum, using $|\mu_m-\mu_n|\le3.003h$ and $\mu_j\ge2.999j$. The last operator is the spectral sandwich of multiplication by $L_0M$, of norm at most $\|L_0M\|_\infty/(2(2.999N)^2)$. The first excess vanishes on the diagonal as required. This proves the assertion for the $tA_1,tD_1$ terms of the full Poisson form without any diagonalization of the variable coefficients.

The remaining Taylor errors $A-1-tA_1,D-1-tD_1$ are bounded by constants times $t^2$ over the compact collar. Near zero the actual $C^4$ scalar and smooth metric give bounded second material derivatives of the coefficients along the common drift. On the rest of the collar their bounded magnitude suffices after division by the positive cutoff squared. The $t^2$ energy identity bounds the two complete quadratic forms by a constant times $\sup_{j\ge N}\int Y_{\nu_j^2}^2$, just as the bounded potential does. Finally the R508 second-variation error is $O(N^{-2/3})$ in raw units. Polarization controls arbitrary superpositions. The bounds concern both projections onto high modes. Conjugation of the coupled middle-plus-cap resolvent, including transitions to finite modes, is an additional operation.

### The true compensated multiplier

With $\epsilon=-1$ on the south and $+1$ on the north, $A_1=\epsilon(g+h)$, $D_1=\epsilon(g-h)$ in the notation of R498 and R500. At $k=0$ this gives
$$
 C_1=\epsilon\left[-\frac u2+\frac{u}{10}\left(\frac{B_{12}}{B_{22}}\right)^2+
 \frac{uF}{10b^2}-\frac{11v_\tau F}{10Wb}\right],\qquad b=-B_{22}.
$$
Use the actual root $u$ brackets, $|v_\tau|<2.105w$, the R497 residual, and the true first R498 layers $|B_{12}/B_{22}|<.455507,.244285$. On the complete southern circle $.0214072<C_1<.0223342$, and on the complete northern circle $-.1947754<C_1<-.1924505$. These bounds include the angular variation even off shell. [Root state and metric](2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json) · [Full angular turning layers](2026-12-06-e68bc6c3-R487-low-schur-complete-material-receipt.json)

For a fixed boundary label write $k=\kappa_1t+\kappa_2t^2+o(t^2)$. The positive Langer coordinate is $x=(\tfrac32\int_0^t\sqrt{kD/A}\,dt)^{2/3}$. Its derivative at zero satisfies
$$
 \frac12\partial_t\log(a x_t)=\frac{3A_1+2D_1}{10}+\frac{\kappa_2}{5\kappa_1}\quad(t=0).
$$
The purely radial $k$ term is already present in $D_0$. Thus the remaining first polar correction is exactly the logarithmic amplitude derivative of the same signed-turn coordinates. This identity specifies the interface term required of a central parametrix. It does not bound that parametrix or its full scattering error. [All-angle variational formula](2026-12-06-e68bc6c3-R508-polar-poisson-form-and-entire-spectral-tail.md)
