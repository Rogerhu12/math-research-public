# Positive-collar Taylor bounds on the explicit R607 meridian

At the R612 physical roots the full .006 collars admit essential bounds $7.572\,10^9$ south and $1.665\,10^{10}$ north for both normalized second rates. The coefficient comparison in R557 uses the **Taylor remainder measured from the turning circle**. The following smaller bounds price that remainder directly along the actual material drift. Here $a(0)=d(0)=1$, $A_1,D_1$ are the R612 rates at the starting label and the last two columns bound $2|a-1-A_1t|/t^2$ and $2|d-1-D_1t|/t^2$ throughout the indicated collar.

| End | $T$ | $\sup\lvert a'/a\rvert$ | $\sup\lvert d'/d\rvert$ | Twice the $a$ remainder | Twice the $d$ remainder |
|---|---:|---:|---:|---:|---:|
| South | 0.001 | 0.100060 | 0.115806 | 98.030388 | 94.318658 |
| South | 0.003 | 0.261359 | 0.250044 | 100.237615 | 96.434379 |
| South | 0.006 | 0.555887 | 0.533340 | 102.196628 | 98.290406 |
| North | 0.001 | 0.399580 | 0.429405 | 13.836840 | 20.571327 |
| North | 0.003 | 0.452505 | 0.490368 | 47.445096 | 70.917800 |
| North | 0.006 | 0.479442 | 0.526347 | 47.470584 | 70.954903 |

The negative control pulse and polar correction vanish on these collars. The field is $v_b+t_{\rm low}-s$, with $|\delta\eta|<8.449\,10^{-13}$. In the positive frame let $X=B_{\tau\tau}$, $M=B_{\tau\theta}$, $b=-B_{\theta\theta}$, $p=v_\tau$ and $u=w'/w$. With $T=p(-Xb-M^2)/(Wb)$ the signed rates are $G+H,G-H$, where
$$
G=-u-2T,\qquad H=-uX/b-T+pk/(w^2b).
$$
The southern time orientation reverses both signs. Evaluate the original coefficients and their finite differences on the complete closed boxes. Differentiate both slots along the same actual drift $M/b$, with $w'=wu,\ u'=-k$ and the true $k'$. The full .006 meshes contain 681 southern and 704 northern time cells, each with 1,024 closed angular cells. Lower bounds for $(W,b)$ are $(.6488689,.5558481)$ south and $(1.1513299,.4952192)$ north.

Use the stored physical harmonics $3j$ of every active P6 polynomial and all three parameter Bernstein coefficients. On the short end intervals of length $\ell$ the smoothed polynomial has degree at most six, so Markov gives $\sup|s_{\tau\tau\tau}|\le32\sup|s_{\tau\tau}|/\ell$. The real and $65/64$ weighted angular arrays enclose the mixed derivatives. For a low quintic on length $h$ use $18\sup|t_{{\rm low},\tau\tau}|/h$. The reference uses all 97 Möbius coefficients and both northern balancing moments. Split at every material and metric node, low quintic node, narrow transition, and root bracket boundary.

For $L=a'/a$ or $d'/d$, put $\delta=L-L_b$, where $L_b$ is evaluated on the reference field at the actual characteristic. On a row starting at least $s>0$ from the true root, bound $|\delta(t)-\delta(0)|/t$ by the lesser of the maximum of $|D_{\rm actual}\delta|$ on all rows up to and including this row, and $(\sup_{\rm row}|\delta|+\sup_{\rm turn}|\delta|)/s$. At the root use the derivative bound. Add the maximum of $|D_{\rm actual} L_b|$ through this row and call the largest such sum $B$. If $l=\sup|L|$, integration of $(a-1)L+[L(t)-L(0)]$ gives $2|a-1-L(0)t|/t^2\le l^2e^{lT}+B$. The formula for $d$ is identical. The log rates are continuous across each C² join. The unrestricted second rates refer to their smooth pieces.

[Verified source](r508_physical_material_integral/r607_explicit_positive_rates.py) · [Run 48074334467](https://github.com/Rogerhu12/math-research-public/actions/runs/48074334467) · [Root symbols](../results/R612-the-signed-phase-and-both-turning-symbols-at-the-explicit-rotation-lock.md). The southern and northern artifacts are 16174687020 and 16173784646, with ZIP SHA256 prefixes 9ed367f8fa73 and aaaeee82c1e2.