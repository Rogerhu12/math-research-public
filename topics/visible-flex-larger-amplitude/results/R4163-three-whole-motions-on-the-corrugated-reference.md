# R4163. Three whole motions starting on the corrugated reference

Use the **same** realized surface, metric and entrance as R4143, including its fixed radius. There are three motions with this start, giving two strict decreases and final true price below $3.317$ ppb. The short initial part retains its $.007927$ ppb bound. The rest of this construction does include a return to the pressure reference.

### Paying for the initial change

Write $Y$ for the R3524 initial embedding, $g$ for its metric, $E(a,\theta)$ for R4143's proxy Gram on it. Use the operator norm relative to $g$ in this paragraph. By the proof of R4143, before averaging, for every phase
$$
 \|E(1,\theta)-E(0)\|_g<.008\cdot10^{-9}.
$$
Indeed that calculation first divides by the proxy metric of $a=1$. Returning to $g$ costs a factor below $1.0001$ by the differential bounds of R4143, stretch $.219$, and normality of $N$. The matrix $E(0)$ is independent of this phase.

Average the last inequality in $\theta$. The differential at $a=1$ has constant term $d(Y+h_sN)$ and harmonics one and two. Those harmonics integrate to zero along with their mixed product. From the R4143 extraction the bounds for $h_s,dh_s$ are $2.883\cdot10^{-10},7.624\cdot10^{-8}$. Thus the constant differential alone contributes below $1.745$ ppb of change from $g$ by
$$
 10^9(2k|h_s|+k^2|h_s|^2+|dh_s|^2/.219^2),\quad k=3.0238.
$$
The harmonic coefficient norms, summed over the sine and cosine columns of both harmonics before metric normalization, are below $6.12\cdot10^{-6}$. Indeed use $6.102\cdot10^{-6}$ for the sum from differentiating the height, $1.762\cdot10^{-10}$ times 10 for its normal term, $1.128\cdot10^{-9}$ times 3 and $3.76\cdot10^{-14}$ times 8 for the shifts, from the three fast rows of R4143. For a vector shift pair the corresponding estimate can use the joint sine and cosine norm by Minkowski's inequality in the coefficient space. By orthogonality the remaining positive squares cost less than
$$
 \tfrac12 10^9(6.12\cdot10^{-6}/.219)^2<.391
$$
ppb. Consequently $\|E(0)-g\|_g<2.144\cdot10^{-9}$ and $\|E(1,\theta)-g\|_g<2.152\cdot10^{-9}$. Only this bound on the mean uses harmonic orthogonality. The bound for the oscillating initial metric itself uses the uniform difference estimate.

### Leaving the compensator

Continue the entrance by multiplying $(V_b,h_s+h_b)$ by a common fraction decreasing from one to zero at fixed $Y$. Keep the R4087 realization. On this second piece the proxy differential is affine in the fraction, changing from $dY$ by less than $8\cdot10^{-8}$ by the slow rows of R4143. Thus the Gram differs from the affine interpolation of its end Grams by at most
$$
 10^9(8\cdot10^{-8}/.219)^2/4<.000034
$$
ppb. Relative to $E(1,\theta)$ the proxy price is below $(2.152+.000034)/(1-2.152\cdot10^{-9})$ ppb. The smaller signed reserve of R4087 holds throughout. In fact the summed slow Hessian bound is below $.0000374$, the slope below $7.68\cdot10^{-8}$, and the metric loss in the signed test is below $6k(8\cdot10^{-8})$. This leaves more than $.000020$ from $.00012098$ in R4143. Adding R4087's $.00028$ gives a true price below $2.153$ ppb on the whole joined insertion. At its end the map is exactly $Y$.

### Common clocks and comparison

Use R3844's clock construction with this joined insertion replacing its straight segment, spending half of the insertion on each part. Use the same three ensuing motions. The new pieces obey R3995's global comparison using R3532's original $.000381,.00771,.00831$ and changes below $10^{-9},.000007,0$ from the R4143 fields on $Y$ and R4087 difference smoothing. Allow R4087's radial adjustment. The original diameter and amplitude slack of R3844 still applies with an additional $10^{-8}$ position tolerance.

Let $g_I$ be this fixed initial metric. In particular $(1-2.153\cdot10^{-9})g_I\le g\le(1+2.153\cdot10^{-9})g_I$ by the insertion endpoint. For each original pressure price $M$ the new full-motion price therefore lies between
$$
 (1-2.153\cdot10^{-9})M-2.153,\qquad
 (1+2.153\cdot10^{-9})M+2.153 .
$$
Use $M>564$, $319<M<523$, $M<1.16218$ respectively as in R3844 and R3740. This gives the claimed comparison. No price comparison between different initial metrics is counted as a descent.
