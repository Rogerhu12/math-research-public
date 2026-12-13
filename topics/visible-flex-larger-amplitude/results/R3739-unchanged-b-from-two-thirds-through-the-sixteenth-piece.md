# R3739. The unchanged B pieces 14–16 cost below .371 ppb

Use $Y_*$ of R3179 from stored $2/3$ to $.735$. The disk costs below $.318$ by R3227 and R3463. On the shoulder take [R3227's grid](https://github.com/Rogerhu12/math-research-public/actions/runs/49072471241/job/150948974900), with 154 ordinary cosine intervals in each piece. At its clocks R3463 with R3231's radial degree 32 gives in ppb
$$
 \frac{(.288191+1.563(.0045))/.953+.002}{1-1.32(.013412+2\cdot10^{-7})}<.318 .
$$

Fix a $g_B$-unit vector. Use R3227's $A_9,A_{14},L,V$ on it. By R2618 the degree pairs for the first two are $(14,19),(8,11),(15,20)$. Here $L$ has degree at most 8 and $V$ at most 32, with no denominators. Put
$$
 F=10^9(|A_{14}+L+V|^2-1),\qquad
 H=10^9|A_{14}-A_9+V|^2-.0285 .
$$
R2618 changes the true signed price by less than $.000021$, using speed below $1.000001$ by R3227. Also $|H|\le.0285$ since $10^9(1.002\cdot10^{-9}+1.69\cdot10^{-6}/.22477)^2<.057$ by R3179 and the material stretch. Subtraction leaves degree at most $15+32=47$ for $F-H$.

In the cosine angle these degrees still apply. At a maximum of $|F|$ the derivative of $F$ vanishes, including at either end. The nearest grid angle is within $\pi/308$. Taylor's bound using Bernstein separately on $F-H,H$ therefore gives for $M=\|F\|_\infty$
$$
 M\le .318021+\tfrac12(\pi/308)^2[47^2(M+.0285)+64^2(.0285)],
$$
hence $M<.370$. Restoring $.000021$ suffices.

All four ends are grid clocks. The frozen chord coefficients are at most $.020,.31,.31,.41$ in order by R3342, R3302 and R3306. Thus the live insertions cost below
$\max_{0\le s\le1}(.318(1-s)+.04s+.41s(1-s))+.000002<.329$.
One may also replace the middle piece by R3334's common arc below $.00973$. All these bounds are strictly below either lower witness on 10 and 11 from R3463.
