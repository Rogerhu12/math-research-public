# R2201. Rigorous terminal metric strains under angular projection

For the two complete R2189 spatial projections at time 1, the relative metric strain against the original R2118 material metric $g_0$ is at least **2.378 ppm** at order 19 and **3.205 ppm** at order 25 throughout the entire interval $1/8\le\gamma\le1$ of damping fractions. This applies to every temporal representation ending at the indicated projected position field with that damping. In particular it covers the order-25 fixed-endpoint fits of R2193.

Use the terminal additive field $V$ of the archived native projection and let the candidate end at $F_1+\gamma V$. For the material tangent $v=\partial_q$ put $a=dF_0(v)$, $b=dF_1(v)$, $c=dV(v)$. The signed relative length-squared deficit in ppm is the quadratic

$$
h(\gamma)=10^6\frac{|a|^2-|b|^2-2\gamma\langle b,c\rangle-\gamma^2|c|^2}{|a|^2}.
$$

The certified witnesses are on the shoulder and have the same angular coordinate $u=\tan(q/2)=1$. The table gives the physical material coordinate in the radial chart and its zero-based native cell index.

| Cutoff | Radial cell | Exact radial coordinate | Lower bound for $h$ in ppm |
|---:|---:|---|---:|
| 19 | 87 | $4519896835999175/9007199254740992$ | 2.378 |
| 25 | 156 | $5965705651210667/4503599627370496$ | 3.205 |

Evaluate the original and terminal native Hermite quintics from the exact dyadic values of their saved nodal jets. Multiply the archived terminal coefficients by the archived angular projection and radial jets in rational arithmetic, including the separate low polar modes. From rational $u$, the trigonometric recurrence with $\cos q=(1-u^2)/(1+u^2)$, $\sin q=2u/(1+u^2)$ is exact at all retained angular orders. Angular differentiation supplies the integer frequency multiplier for each term. These computations give exact rational vectors $a,b,c$. The two witnesses lie strictly inside ordinary shoulder cells, so neither a pole limit nor a physically reconstructed seam appears.

The program tests both signs of the Gram difference. For each signed quadratic it checks both interval endpoints and any interior stationary minimum. Both witnesses above have positive deficit, and $h$ is concave here. The rational minimum, rounded down to an integer number of thousandths of a ppm, gives the table entries. A directional Rayleigh quotient bounds the whole relative spectral norm from below. Floating-point eigenvectors were used solely to locate possible witnesses before the rational checks. The result concerns the archived R2189 projected terminal fields. The local half-angle terminal data in R2197 are different.

## Reproduction

[Run 48864962649](https://github.com/Rogerhu12/math-research-public/actions/runs/48864962649), job 150265644754, artifact 16565217170, ZIP SHA-256 `45ddfade00f43d8b9fac4e53a6e411ea8d6304254e896dea97930bd116f06839`. The result JSON has SHA-256 `e63b5cd795d6b182a0ac22c2316e361ff2d2b6781c312bd78c1d443fd5233ae2`. The order-19 and order-25 R2189 arrays have respective SHA-256 values `bef0ffada9c723814582ee4725bb2f115508b04dc82a19cebc88e6a10a1eec0e` and `f3e1c8de9ebcbe7981f3695ca58a345ce1d6f7a2e130166ea8911a7deea46032`. Restore the scripts from the [rational witness descriptor](../notes/r2201-179.json) and [native projection descriptor](../notes/r2189-176.json).
