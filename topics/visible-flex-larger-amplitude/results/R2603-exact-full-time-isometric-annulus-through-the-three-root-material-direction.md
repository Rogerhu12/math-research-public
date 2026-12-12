# R2603. An exact full-time isometric annulus through the three-root material direction

At the original R2151 shoulder latitude $x_*=1/4$, the actual moving closed curve admits periodic, noncharacteristic Cauchy data for all three components of the original initial metric. There is one positive radial width for the entire circle and the entire clock interval. The resulting new immersion has precisely $g_0$ on that annulus, including the three curvature-zero times of R2599. On its central circle the new position differs from the actual R2151 motion by less than $3.8\,10^{-8}$. A quantitative radial width, transition to an unchanged exterior, and global error of a joined sphere require further bounds.

Write $P=P_t(x_*,q)$, $s_t(q)=\int_0^q|P_q|\,dq$, $L_t=s_t(2\pi)$. Set $\gamma=L_0/L_t,\ \psi=s_t^{-1}(s_0/\gamma),\ \beta(q)=\gamma P_t(x_*,\psi(q))$. The circle closes, respects the original mirror symmetries, and $|\beta'|^2=G$ for $G=(g_0)_{qq}$. Here $q$ remains the original material label of the new immersion. Write $E=(g_0)_{xx},H=(g_0)_{xq},e=E-H^2/G$. Its required signed geodesic curvature in the conormal pointing toward increasing $x$ is
$$
 k_g=\frac{H_q-G_x/2-HG_q/(2G)}{G\sqrt e}.
$$
For the Frenet tangent $T$, principal normal $C$ and $J=T\times C$ of the actual curve $\beta$, choose
$$
 W=\frac{H}{\sqrt G}\,T+\sqrt e\left[\frac{k_g}{\kappa_\beta}C+
              \sigma\sqrt{1-k_g^2/\kappa_\beta^2}\,J\right].
$$
The constant sign $\sigma$ is chosen from $P_{0,x}\cdot J_0$. Then $|W|^2=E,\ W\cdot\beta'=H,\ W\cdot\beta''=H_q-G_x/2$. The signed square-root branch recovers $P_{0,x}$ at the original initial clock.

| Original clock slab | Certified lower bound for $\kappa_\beta^2-k_g^2$ | Fine angle cells per quadrant | Time cells |
|---|---:|---:|---:|
| $[0,1/4]$ | .24497081167 | 1536 | 128 |
| $[1/4,3/4]$ | .18582908099 | 1536 | 128 |
| $[3/4,1]$ | .10780879144 | 1536 | 128 |

The certificate encloses $P_x,P_q,P_{qq}$ in radial child 18 of 64 in native interval 54, containing $x_*$ in its interior. It takes $\kappa_{P_t}^2=|P_q\times P_{qq}|^2/|P_q|^6$ at the shifted material argument and $k_g^2=((P_{0,q}\times P_{0,qq})\cdot(P_{0,x}\times P_{0,q}))^2/(|P_{0,x}\times P_{0,q}|^2|P_{0,q}|^6)$ at the unshifted argument. For $\eta=7.401\,10^{-9}$, $\gamma^{-2}\ge1-\eta$. Symmetries fix each quadrant endpoint. Integrating the relative speed difference, and inverting with the minimum speed, gives $|\psi-q|\le(\pi/2)(v_{\max}/v_{\min})(\sqrt{(1+\eta)/(1-\eta)}-1)$, with a uniform choice of extrema over all clocks including the reference. The preliminary shift $10^{-5}$ fits within one angular cell even at fine depth. Taking the smaller curvature bound from each cell and both neighbors therefore encloses $\kappa_\beta^2$. The output also certifies $.77258<|P_q|<1.392$, improving the shift below $2.2\,10^{-8}$. R2591 gives $|P|<1.792134$, so $|\beta-P| \le |\gamma-1|\,|P|+v_{\max}|\psi-q|<3.8\,10^{-8}$. The pivot satisfies $|\det(W,\beta',\beta'')|=\sqrt{\det g_0}\,G\sqrt{\kappa_\beta^2-k_g^2}>.0101$, using the R2159 area-square floor .00269.

To develop the new annulus write $U=Y_x,V=Y_q$, and $P^0=P_0(x,q)$. Set $Y_x=U,\ V_x=U_q,\ U_x=A$, solving
$$
 U\cdot A=P^0_x\cdot P^0_{xx},\quad V\cdot A=P^0_q\cdot P^0_{xx},\quad
 V_q\cdot A=P^0_{qq}\cdot P^0_{xx}-|P^0_{xq}|^2+|U_q|^2 .
$$
Initial data are $Y=\beta,\ V=\beta',\ U=W$. The pivot makes the right hand side analytic in $(x,q,U,V,U_q,V_q)$. The first relation propagates $|U|^2$. The second then propagates $U\cdot V$. The third, together with the $q$-derivative of the second, propagates $\partial_x^2|V|^2=\partial_x^2(g_0)_{qq}$. Its two initial traces follow from $|\beta'|^2=G$ and $W\cdot\beta''=H_q-G_x/2$. Also $Y_q=V$ by its initial trace and evolution. Uniqueness gives the original surface at $t=0$. The native time slabs extend analytically in their parameter at each end. The analytically inverted arclength maps and the sign branch also do so locally. Apply Cauchy–Kovalevskaya with the clock as a passive variable, then compactness in $q,t$. Uniqueness glues the periodic coordinate neighborhoods and the matching endpoints of adjacent clock slabs, with strong spatial $C^2$ continuity in time. A local formulation and proof are given by Tsogtgerel Gantumur, [*The Cauchy–Kovalevskaya Theorem* (2011), Theorem 18 and Corollary 20](https://www.math.mcgill.ca/gantumur/math580f11/downloads/notes2.pdf).

Public [run 48956860963](https://github.com/Rogerhu12/math-research-public/actions/runs/48956860963) restores the original twelve-direction body including signed derivative reservations. [Immutable workflow](https://github.com/Rogerhu12/math-research-public/tree/6a070370d2063a9ea3a5c8fe3d582ceb82e5531d/.github/workflows). The coarse and fine checks each cover all angles and clocks. SHA-256 of the six NPZs in slab-major coarse/fine order:

```
34bdb86b1fdbc7188234fae160271dbca240983713d11bf5806743118975fd65
948e188cae5c70c71719651d501030135ca3a38259524b3a2bace57f71fb4a6d
92d8ab4dbf8b3875e7321baddb71353870367f2c645da25c32e73c063ea2c2ba
0c1913f64f945696cb1098a04af43ed87c925d7ff54514a7561a428b72521d7d
098a169802227735b962a9142261c3c1c6fa2ab50aee69bb3397b717261fa782
faf96d868397d7db55f300616ba4a46db4da726079a5793d8715e6bbcb74bd7e
```
