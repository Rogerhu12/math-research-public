# R3501. A compact change near the maximizing material point of R3473

Keep R3473 on the R2698 reference surface, including the R3433 correction on piece 9. On piece 13 replace $D$ by $D'$ as follows. The central shoulder price is below $.85432$ ppb, hence the actual full-motion peak falls from above $.87716866354732$ to below $.875010$ ppb. For each fraction $0<s\le1$ interpolating the two positions the true decrease from R3473 is greater than $.00215865$ times $s$ in ppb.

[Search](https://github.com/Rogerhu12/math-research-public/actions/runs/49298697269), artifact 16757091529. Use the same 17 harmonics and open quintic convention as R3453. On the original knot grid only control rows 153 through 156 inclusive (zero based) may change. Thus the support of $D'-D$ is contained in $[x_{148},x_{157}]$ with endpoints $1.2038884327479795$ and $1.3290004160897024$. The time multiplier is unchanged. On the training grid the estimated price on that strip went from above $.87629$ to below $.82250$ in two steps. The saved coefficients specify the physical change exactly.

**Geometry.** [Report](https://github.com/Rogerhu12/math-research-public/actions/runs/49300297362). The local power sums of R3453 give bounds $4.913\cdot10^{-12},3.034\cdot10^{-10},5.447\cdot10^{-8}$ on the new field, its regular differential and Hessian. For both fields take $d$ and $h$ equal to the larger respective bounds. The R3453 loss $3.02378(82+d)d+301(5.3d)+h$ is below $.0000671$ for the entire convex combination. The R2694 support test also persists. No mark or endpoint changes. All prescribed maps and their accurate neighborhoods persist along with spatial $C^2$ continuity, the two amplitude inequalities and reach above $.3307$.

**Price.** On every interval of original knot index $j$, the controls with indices $j$ through $j+5$ determine the position there. If the R3453 report gives a value below $.864$ ppb and $j$ lies outside $148$ through $156$, retain that row. Use the new field on all other cells. The report checks equality of the unchanged rows, the R3465 arithmetic hypotheses, and $J_i<5.01$ from R3453. Thus the uncut price is below $1.38+1.321(5.01)<8$ ppb.

In R3465 use $E_\pm=\pm H+.020I-.870K$ instead. Keep its spatial meshes, filters and reserves. The corresponding uncut bound is $8(1.02)+.020+.870(.02)<8.21$. Use the R3381 kernel of degree 32 and radius $.1$, keeping the same phase indices 1230 through 3969 inclusive on the 5120 mesh. Thus $1/\cosh(3.2)<.082$ and $1.00001\sec((\pi/64+10^{-6})(1+32/128))<1.0021$. With $m$ as in R3465 take
$$
 h_\star=1.0021\max\{.082(8.21),m+.000206\}+.000206+10^{-7}.
$$
For $\|K\|\le k<.02$, use $.870+(h_\star-.890)/(1+k)$ if $h_\star<.890$ and denominator $1-k$ otherwise. The maxima reported on the three residue classes are below $.863944158,.863365001,.863355262$ ppb. Use $10^{-7}$ ppb for final rounding.

The directly recomputed rows (SIGNED_NODE, metric after $h_\star$) are below $.840397,.840868,.840643$ in residue order. For the retained rows keep the R3453 shortcut below $.805$ if used. In its other rows apply R3465's reduction from $.006$ to $.0038$ in the grid reserve. This saves at least $1.131(.0022)$ before the time factor since the competing spatial multiplier is $1.563/.988$ and division by $1-k$ only increases the saving. On these rows use the old uncut R3453 field, whose uncut price is below $2.78$, as the six relevant controls have not changed. Keep the old phase indices 461 through 1488 and change just the R3381 window degree from 64 to 19. Its cap is below $.293$ by $1/\cosh(1.9)$ and $1.00001\sec((\pi/24+10^{-6})(1+19/128))<1.0116$. Consequently the retained direct rows cost less than
$$
 1.0116\max\{.293(2.78),(.863944158-.000201)/1.020-1.131(.0022)\}+.000201+10^{-7}<.85432.
$$

Both grids use the inverse phase of R3397, with $160\theta-4\arg Q(e^{i\theta})$ equally spaced, and retain the nodes not certified outside $[.745,2.44]$. SHARP_CLOCK_RANGE counts the separate reference first, giving 462 through 1489 for R3453 and 1231 through 3970 here. They are not uniform angular nodes. Every discarded argument is certified below $.745$ or above $2.44$ by Arb, hence its distance to any support angle in $(.845,2.34)$ is strictly greater than $.1$.

The rest of the movie retains R3433's $.875010$ ppb bound by R3481 and the other piece-13 estimates of R3473. If $M$ is the true R3473 peak, then by polarization the price at interpolation fraction $s$ is at most
$$
 (1-s)M+s(.875010)+10^{-8}s(1-s),
$$
since $10^9((d+1.184\cdot10^{-10})/.22476)^2<10^{-8}$. This proves the full comparison.

**Simultaneous change.** Instead interpolate on piece 9 to R3505 in the same fraction $s$ as this compact change on the central shoulder, starting again at R3473. The two supports are disjoint. By R3505 the final price on the ninth piece is below $.797103$. Hence the final whole price is below $.85432$ and the true decrease exceeds $.02284864s$ for every $0<s\le1$, since
$$
 M-P_s\ \ge\ s(M-.85432)-1.49\cdot10^{-8}s(1-s).
$$
This is a separate comparison from the same starting movie. All assertions also hold after inserting R3513, R3417 and R3373, whose connections cost at most $.671$. If using R3437 with R3441, on the extra attenuation strip interpolate from the uncorrected exterior (price below $.661$) to the unrestricted field (price below $.85432$), with variance below $10^9(3.034\cdot10^{-10}/.22476)^2<2\cdot10^{-9}$ ppb. Thus the price on the strip stays below $.85432$ and R3473's old lower witness still applies.

**Surviving lower witness.** Cell 471 of the common shoulder partition is outside the nine modified knot spans. Indeed, in residue 0 the SIGNED_NODE list passes directly from 21 to 474, and the report includes all 375 rows. Every cell meeting one of spans 148 through 156 in its interior is recomputed and generates such a line. Cell 485 belongs to span 152 by LIMITED_KNOTS, so the span of 471 must be below 148. Thus even the right endpoint of cell 469 is outside the support. At this endpoint, angle zero and binary64 time $.6458248632678928$, R3473's SECOND_PHYSICAL_RAY gives a signed value above $.82149148334853$. It persists throughout either interpolation. In particular the final simultaneous movie has its true full peak on the central shoulder, in $(.82149148334853,.85432)$ ppb.

ZIP, array and verification reports in residue order, SHA-256

    bcc8de0629e9cf3328b0c52b97fb1717def54173a38570a6223070c798519b17
    66a30aa455a1e85d04f202afaea52ed58b4aa7530770d12be8b860f321cb097d
    e86f0ccb0b3678599f36d8cfa8d4a11855334a2894ada9a6624a9c85eb312837
    40fdee30e9daa604834336fc3794ee97573de4aecfb7ae665cb15e5d1d80427d
    80458aa590fd7f2a4cc898f7c9c9aa92ecce7ae4e6ca236dcfe1c982ecbb13de
