# R2818. Actual end slabs after transferring the initial and two terminal positions

**First and last closed intervals on a single new reference.** There is an embedded motion through the exact R2698 initial and $.972$ positions and R2786 terminal position with fixed metric $g'$ and full relative spectral error below $.184$ ppm throughout
$$
 [0,7/512]\ \cup\ [.972,1].
$$
It has the R2798 amplitude and focal reduction. It is a new choice within that geometric family. The separate curvature proofs on the original B motion do not automatically apply to this one.

**Transfer retaining the clock.** Write $Y=Y_R$ of R2742, $g=Y_0^*e$, and choose the indicated first-grid knots $t_i$, including zero. Let $D_i=X'_i-Y(t_i)$ with the actual new positions above. Let $L_i$ be the piecewise linear cardinal on the original 26-interval grid. For $\gamma=10^{-4}$ define
$$
 m_i(t)=\|dY(t)-dY(t_i)\|_{g,\infty},\quad
 \lambda_i=L_i(1-m_i/\gamma)_+,\qquad
 X(t)=Y(t)+\sum_i\lambda_i D_i.
$$
The norm takes the supremum over all unit material directions. It is continuous in time. For a version using only scalar time weights, one may replace $m_i$ on either adjoining piece by $1200\sum_j|w_j(t)-w_j(t_i)|$. Here the weights multiply the R2778 individual native and spectral fields, both total endpoint displacements and each unweighted interior correction. The first fields have each tangent component bounded by 101 there, and the other fields have the tighter R2694 bounds. Thus $\sqrt6(101)/(.22777-.003)<1200$ suffices. Only the part of the formula where $L_i>0$ is needed. At each selected knot the new position is attained exactly. Since $\lambda_i\le L_i$, the entire secant part still uses convex combinations as in R2798, replacing just that much of each old knot by its new position. The time interiors are unchanged. Thus R2798 applies including strong spatial $C^2$ continuity.

For a fixed $g$-unit vector put $u_t=dY(t)v$, $b_i=dD_i v$, $e_t=|u_t|^2-1$, $a=g'(v,v)-1$, and $f_i=|u_{t_i}+b_i|^2-1-a$. Write $\ell=\sum\lambda_i$. Then
$$
 |dX(t)v|^2-1-a=e_t-(1-\ell)a+\sum_i\lambda_i(f_i-e_{t_i})
 +2\sum_i\lambda_i(u_t-u_{t_i})\cdot b_i
 -\left(\sum_i\lambda_i|b_i|^2-\left|\sum_i\lambda_i b_i\right|^2\right).
$$
The final parenthesis is in $[0,d^2]$ for $d\ge\max_i|b_i|$ by including zero with weight $1-\ell$. The preceding cross term costs at most $\gamma d/2$ since $m_i\lambda_i\le L_i\gamma/4$. Thus if $|a|\le\eta$ and $|e_t|\le M$ throughout a slab including every relevant knot, then
$$
 E_{g'}(X)\le
 \frac{M+\max(\eta,M+\max_i|f_i|)+\gamma d/2+d^2}{1-\eta}.
$$
This comparison allows adjacent supports. It uses no time discretization of the transition.

**Actual constants.** Take $\eta=1/6000000$, $d=.000024$, $M=14.5\cdot10^{-9}$. R2698 and R2786 give $|f_i|\le(1+\eta)10^{-11}$, including zero. The displayed expression is below $184\cdot10^{-9}$.

* For $W=D_0$ apply R2594 to the forms $g\pm k(g'-g)$ and $g-k(64dW)^T(64dW)$, where $dW$ here denotes the differential. Use the exact initial R2698 row 1 with 640-bit reconstruction. The least successful multipliers over 460 shoulder and 296 disk cells are $(6000000,6000000,25000000000)$ and $(25000000,25000000,90000000000)$ respectively. Use the R2594 integer packing, absolute mass test and $2\cdot10^{-5}$ final reserve. The new tangent $64dW$ is a scaled quintic derivative with the same verified mass and tail checks. This gives both $\eta$ and $\|dW\|_{g,\infty}<10^{-7}$.
* At $1,.972$ cancel the common three layers. Add the third and new fourth displacements, subtracting the first-grid one. On each common radial cell sum like Fourier modes in powers of the centered variable before taking absolute values. Bound position derivatives radially by differentiating the powers and angularly by multiplying by frequency, dividing on the disk by the left radius or cancelling the zero term on its first cell. Use the Euclidean norm of the three component sums. The two regular columns have bounds $(.755,5.094)$ and $(10.505,2.775)$ in millionths on shoulder and disk respectively, over $784,520$ cells. These are ball bounds with a checked outward increment $10^{-13}\max(1,|x|)$. Combine in quadrature and divide by $.22777-.003$ and $.86250-.0082$ by R2159 and R2506. Both are below $d$.
* For $M$ use R2706 on the common degree-eight intervals 25 and 0 with $70,58$ cosine-angle subdivisions by R2618. Use $72,384$ spatial subdivisions, $965,634$ radial cells, weight sum below six, row mass below $.013$, frame mass below $4.8$, transformed speed below $.00176$ and enlarged frame defect below $.09$. Both measured correction norms are below $2.604$ ppb. R2292 and R2558 give the original background price $4.51$. Hence the upper bound in ppb is $1.415(1.266(1.62)(2.604+.5)/.91+.013)+.013+4.51<14.5$.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/239ea1950e5a0bed24424a520fd82df317282085/.github/workflows/larger-6b811939-compare-the-full-initial-metrics-and-all-initial-position-derivatives.yml) · [Public run 48976370303](https://github.com/Rogerhu12/math-research-public/actions/runs/48976370303) parts 0–1, [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/139b61820db3c9cc7c2f5fbd46459da7bfaf90bf/.github/workflows/larger-6b811939-match-the-thirteen-new-spheres-to-the-continuous-time-motion-by-actual-spatial-jets.yml) · [Public run 48977239463](https://github.com/Rogerhu12/math-research-public/actions/runs/48977239463) parts 0–1 and [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/f38213206ebb3dad2e3e9b656dceb5b974e77285/.github/workflows/larger-6b811939-complete-continuum-price-on-the-other-twenty-four-physical-intervals.yml) · [Public run 48963797912](https://github.com/Rogerhu12/math-research-public/actions/runs/48963797912) parts 8–11 with pinned input hashes. SHA-256 of coupled-report.json in that order follows.

```
31cb91e1d38c186c2a16a1695b6167524c9b89a8d59d4e99264bb808115a2ea8
6901159186bc3e6e7be5e097d07918d58a70d2c646f9696c4cdfed616d726d76
c84b711e1dbb4c7ce0ce72d6f630ab41289334c9c2c144e1106370eae099a640
1ac7acadd3a62ea49354c40e40b58a08e5f98d3d9a3bd0b2caf26e7535696cf7
79f2d1c9d6047ccf89438a65fd52d70f3dd70a3d248d2ab6e36ba0f91c5f967a
b6a467784a4583a3805b6abc395dddc1d8cec8bd0cf96b42e87307a02aa77227
b951842a2b7aa4a599e0e7c5e126fcee18625c9b916c66be85bee636527c9e5f
3ee2fd1a04e23c1012cb515d5423c563dafbb9f5d8b0cb78b200c93674a94bda
```
