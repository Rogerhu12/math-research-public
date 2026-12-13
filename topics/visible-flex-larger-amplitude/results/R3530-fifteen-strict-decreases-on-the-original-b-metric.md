# R3530. Fifteen strict decreases at the original B metric

After R3514 use R3522 with its designated witness, R3514's exteriors and the narrower upper bound on the unchanged disk from R3534. On this sixteenth level the true whole-time, whole-sphere maximum in ppb satisfies
$$
 .47086<M<.476451<.483713841 .
$$
The initial surface, induced metric, material labels and time interval are the same at all sixteen levels. Keep the endpoints, prescribed neighborhoods, R3523 amplitude bounds and R3522 geometry. The maximum is attained on the shoulder of 36. This level still misses $.01$ ppb.

## Extension of the two signed tests

Use the precise R3522 array on 36, including the exact binary64 scalar $.98$. In R3514's test subtract $hK$ inside the frame, with the sign convention of R3522 (the cross product on this chart). Test at $.4700$ in place of $.486$. Use [the signed test](https://github.com/Rogerhu12/math-research-public/commit/dda405816b3dfd6027aed86cec53692a07e4bed9) in [49169191205](https://github.com/Rogerhu12/math-research-public/actions/runs/49169191205). Write $Y=X_4$, $J_t=|Y_r\times Y_q|$ and use $J_0$ for the area density of B. At each strip fix the actual binary64 coefficients of the DCT fit $\Lambda$ of radial degree 6 and angular degree 32. Replace $K_{ij}$ by
$$
 2\Lambda (Y_r\times Y_q)\cdot Y_{ij}.
$$
The following argument checks the fit separately, so the fitting method needs no stability assumption.

For Gram and Lie use R3514 without changing the charges. In particular R3522's smaller velocity and derivative suffice for $.00005$ including the sampled cubic and trigonometric contractions. For the new term take 49 time cosine points, every fifth grid index. At each, approximate the first and second spatial derivatives by degree 20 in local radius, then form these triple products. Interpolate them at degree 48 in time and multiply by the **full** height. The resulting framed normal term has degree bounds
$$
 (3\cdot20+6+3,\ 3\cdot165+32+32+280,\ 48+16)=(69,839,64).
$$
R3498's tensor error on 200 radial, 1344 quadrant and 240 time intervals is below $.00365$. The frame defect still has factor below $1.36$.

## Spatial and time errors in the triple product

The true combined spectral tangent mass per entry at the 49 clocks is below $.03$ as in R3514. On the global ellipse of parameter 1.5 use $|T'_m|\le m(1.5^m+1.5^{-m})/(1.5-1/1.5)$ by the boundary formula. Thus even after one spatial derivative the ellipse maximum is below $6(1.5)^{119}$, using radial scale $2/3.2$ or angular multiplier at most 57. On R3203's local ellipse 35, the degree 20 tail per entry is below
$$
 12(1.5)^{119}/(35^{21}(1-1/35))<5\cdot10^{-11}.
$$
All other pieces are polynomial already. The same bound covers the initial jets.

The R2618 time approximation uses common scalar weights before spatial differentiation. Each Cartesian tangent column error is below $2.51\cdot10^{-14}$ by initial stretch at most 2.5. For one more derivative use the **separate positive contributions** of R2618. Native tangent polynomials on each native interval cost at most $2\cdot5^2/.0038$ for radial differentiation by Markov. Spectral ones on the whole shoulder cost $2\cdot119^2/3.2$. Angle costs at most 57. These multipliers apply to the respective bounds before summing the time tails, so $10^{-9}$ suffices in tensor norm for second-derivative error. The correcting fields are unchanged, and these time proxies give triple products of degree at most 48. The interpolation operator has norm below $5.3$ throughout, by the checked row sums below five at the 241 grid points, then R2558 with $48,240$ applied to any signed data.


## Arithmetic and normalization

Denote the raw residual for $(\Lambda J_0)^2-1$ by $d$. The exact polynomial after initial spatial approximation has degrees $(92,724)$ or lower. On the given grids R2558 costs below $1.5$. R3494's $10^5$ unit roundoffs on the R3522 masses give first derivative error below $10^{-9}$, also allowing the spatial tail. The fitted coefficient sum is below 125. The table contraction error is below $10^{-11}$, and the fitted samples exceed $.01$. With minimum stretch $.22$ the area relative error is below $10^{-8}$. Thus, including the spatial restoration, the true defect is bounded by $1.5(d+2\cdot10^{-7})$. This is below $.01$ so the scale stays positive. R3199 gives $|J_t/J_0-1|<10^{-9}$. Passing from $2\Lambda$ to the exact moving denominator after extension therefore costs below $1.4(d+2\cdot10^{-7})$ in the framed test: use $1.5\cdot.51\cdot6.2\cdot.273\cdot1.03<1.34$, since the actual bound for the frame defect is below $.03$.

On the 49 clocks and at zero, [49172444475](https://github.com/Rogerhu12/math-research-public/actions/runs/49172444475) bounds the first derivative mass below $2.369$ and the norms of its two differentiated masses below $2.983,4.126$. Use $3,6$ by order. The two differentiated arrays together count the mixed derivative twice. Before temporal summation the native masses are below $2.36,2.83,4.10$ for each of the 27 clocks and the correction layers, summed positively with absolute clock weights, are below $.0023,.070,.071$. Thus R3494's relative charge $10^5$ unit roundoffs and the same additive floors work on native and correcting terms even when differentiating before cancellation. For the spectral radial derivative allow $8\cdot2^{-53}$ from the long-double contraction on individual mass $1.75$ times $2(119)^2/3.2$ per entry, then $1000\cdot2^{-53}$ on combined mass $.03$ times this same derivative multiplier. Indeed the Chebyshev recurrence only adds lower terms of one parity with the same sign for each source, and every path including the final contractions has fewer than 500 operations. Angle uses only multiplier 57. Thus $10^{-8}$ per jet tensor covers computation relative to the local polynomials.

At the 49 clocks the error in $\Lambda(Y_r\times Y_q)$ from these evaluations is below $10^{-7}$: apply the perturbation to a $g_B$-orthonormal frame, paying $2.01(10^{-8}/.22)$ and the fit factor. In the framed term with height the total grid cost stays below $.00012$ even after interpolation: use
$$
 5.3\cdot 2\cdot.273\cdot4.81^2(6\cdot10^{-7}+1.02\cdot10^{-8})<.000043 .
$$
All short contractions and the evaluation of $h$ fit the surplus by the preceding and R3522's $.727$ mass (use $10^5$ unit roundoffs on this mass, without height differentiation). The return to the untruncated jets and time law costs less than this same allowance. Indeed the $5\cdot10^{-11}$ per entry and the time derivative error above each fit inside one fifth of the componentwise jet allowances. Apply the 5.3 interpolation bound to the difference at the 49 clocks, restoring the degree-48 proxy product exactly, then return to the true time law. At either end of this comparison the proxy first and second derivatives stay bounded by $3,6$ at the 49 clocks. For the latter bound at arbitrary clocks, one may instead use $6\sec(16\pi/96)$ by R2558.


## Signed bounds

Take $F_\pm=\pm W^t(E-\mathcal L_Vg_B-hK)W-.47(W^tg_BW-I)$, with the scaled $E$ of R3522. For each strip use R3498's filter and $m,p$ on this pair. With $d_0$ of R3514, including its per-component native bound, form
$$
 \begin{aligned}
 \delta&=3.31(d_0+.0000235+.00012)+.0000031,\\
 B_*&=m+\delta+.00365(p+\delta)/.99635
        +.000150+1.4(d+.0000002).
 \end{aligned}
$$
The $.000150$ pays the second $.00012$ and R3498's return cost. Put $\kappa=1.36(k_0+2\cdot10^{-7})$ from the sampled reference defect $k_0$. Use $.47+(B_*-.47)/(1\mp\kappa)$, taking the smaller denominator for positive numerator, as follows directly by testing each direction against $W^tg_BW$.

For $1362$ strips grouped by index modulo six the resulting maxima are below $.47633030,.47485170,.47420826,.47359558,.47250492,.47249752$ in that order. The actual $\kappa$ is below $.03$ and $d$ below $.00005$. This proves the R3522 linear hypothesis. Its exterior bound uses $.479666$ only for the disk, now below $.4521$. Use $.467$ elsewhere off the shoulder by R3514. Adding the R3522 allowance $.00012$ proves the asserted upper bound, and its lower witness proves the peak localization. The decrease exceeds $.007262$ ppb even with the smoothing and endpoint cutoffs in that result.

SHA-256 for the derivative report followed by the six signed tests

    fb7c42be0a7911240b5e6b8b6f806ffc7fbedfbfba18b58aaf8a3dad1575fd5b
    496c1c1bdcbbffbd47ae03367e59973eb279e136be40044c00d9fd1efd39041d
    124cc9c98be6dab354eb7a8b27aa6dfaee7ea4af27c8c285733a700f713807a8
    a8624aad6b2eda65d4f1980d72d1d18cc5a272bd77a669ab78099a4c0f592b57
    9496c99fb0193f7256c3e7935f733350afa7f24e61fd69d6ee00e84f42a433d5
    f3dbf75d2ccd868aa9a29aae05e5e6a7bcd97aa3c57c2228ecd54694ca6382f6
    052e344eefacecf93eeaedfab96bfd91c9967f90b00361920a332c4061a9a230
