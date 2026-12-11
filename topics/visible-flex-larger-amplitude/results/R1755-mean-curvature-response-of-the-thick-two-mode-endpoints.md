# Mean curvature response of the thick two-mode endpoints

**Status: proved for the variation formula and the two-mode control; numerical for the sign and the search.** On the four endpoint pairs with certified normal tubes in [R1751](R1751-two-sided-reach-on-four-pairs-of-closed-isometric-jacobi-spheres.md), cancellation-resistant quadrature gives differences between $-4.04\times10^{-6}$ and $-3.59\times10^{-6}$ in total signed mean curvature. The sampled controls below did not find a sign bracket. This numerical evidence does not exclude an arbitrary strongly spatially $C^2$-continuous movie.

Use $I=\int H\,dA$, $H$ the half trace with $\mathrm{II}_{ij}=\partial_{ij}F\cdot N$ and outward $N$. R1562 established invariance on the stated time-regular class, including spatial-$C^2$ Hölder time exponent $>1/3$. With $Z_b=X+e_2V_2+bV_8$, applying an ambient quarter turn and an opposite material quarter turn to the negative endpoint identifies its image with $Z_{-e_8}$. Under a normal speed $w$ the signed half trace varies by $(\Delta w+|\mathrm{II}|^2w)/2$, and the area form by $-2Hw\,dA$. Integration on a closed surface therefore yields $\delta I=-\int K w\,dA$. Tangential variations integrate to zero. The same formula on the logarithmic-pole spheres follows by deleting polar circles and passing to the limit: the fields and second derivatives extend continuously and the boundary terms are bounded times the shrinking boundary length; derivatives of the area and the variation of $H$ can equivalently be obtained by differentiating a family of $C^2$ positions linearly in $b$. Hence
$$
 I(Z_{e_8})-I(Z_{-e_8})
 =-\int_{-e_8}^{e_8}\int K_b\, V_8\cdot(Z_{b,q}\times Z_{b,y})\,dq\,dy\,db .
$$
The outward orientation is the one used in R1751. The intermediate $Z_b$ are immersions throughout this parameter range because the simultaneous fields have zero linearized strain, giving $g_{Z_b}=g_X+d(e_2V_2+bV_8)^\top d(e_2V_2+bV_8)>0$. Thus the integral can use the continued orientation even without a separate intermediate embedding result.

The producer evaluates the displayed response directly, avoiding subtraction of the two much larger total curvatures. Three Gauss nodes integrate in $b$, the angular quadrature is periodic, and Simpson integration uses positive $y$ and equatorial reflection. The $(y,q)$ grids are $(129,96),(257,192),(513,384)$. The final values below are diagnostics on the chosen finite meridians.

| $s$ | $e_2$ | $\Delta I/(2e_8)$ | $\Delta I$ |
|---|---:|---:|---:|
| .12 | .323 | -.05140265159 | $-3.5981856113\,10^{-6}$ |
| .12 | .330 | -.05552131177 | $-3.8864918236\,10^{-6}$ |
| .32 | .323 | -.05334178142 | $-3.7339246997\,10^{-6}$ |
| .32 | .330 | -.05760535242 | $-4.0323746693\,10^{-6}$ |

## Changing the response without dividing at the higher-mode nodes

Keep the deformed $f_2$ of R1739 and set $\widetilde f_8=e^\psi f_8$. If $\delta=\psi''+2(f_8'/f_8)\psi'+(\psi')^2$ extends smoothly, then
$$
 \widetilde D=\widehat D-\delta/15,\qquad
 \widetilde B=\widehat B-\delta/60
$$
preserve $\widetilde D-4\widetilde B=\widehat D-4\widehat B$ and change $\widetilde D-64\widetilde B$ by exactly $\delta$. Both complete Jacobi equations still hold. Set $P=1-(16/s+3)\tanh^2(\sqrt{s}y)$ and $U=P^2/(1+P^2)$. The profile
$$
 \psi=c[U\,b(y)-b(0)/2]
$$
has $\psi(0)=0$ and $\psi'$ divisible smoothly by $P$. The two nodes of $f_8$ remain regular. The code differentiates $P$ explicitly and uses $\psi'/P=c[2P'b/(1+P^2)^2+P b'/(1+P^2)]$ there.

Each $s$ takes both $b=e^{-(y/w)^2}$ and $b=(y/w)^2e^{-(y/w)^2}$, widths $.23,.40,.67,1.05,1.65$ and eleven amplitudes from $-6$ through $6$ listed literally in the source. Both words naturally returned 110 tested profiles, of which 42 stopped at the outgoing radial guard. Among the remaining profiles, consecutive accepted samples gave no sign-changing bracket. The result concerns these finite controls.

Reproduce using [mean_curvature_balance.py](../scripts/r1755/mean_curvature_balance.py) with [deformed_two_eight_geometry.py](../scripts/r1739/deformed_two_eight_geometry.py) on the import path. Original run 48706638367. Each word writes mean_curvature_balance.json with the diagnostics, all sampled settings and bracket list.

| I_BALANCE | Job | SHA-256 of mean_curvature_balance.json |
|---|---:|---|
| narrow | 149719366169 | 18dd14d4958586ec087ae0fd2b2290f23f429efbd421253b7e13e27a738a35e9 |
| middle | 149719365988 | aefab305f4d018952d4e088fd58f0315519573a8c0010f921e544939a54da2f1 |
