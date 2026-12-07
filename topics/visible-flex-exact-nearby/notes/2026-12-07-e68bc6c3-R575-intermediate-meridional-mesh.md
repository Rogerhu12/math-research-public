# An exact finite nodal reduction through material frequency 354

Fix the [R575 matched two-phase solution](../results/R575-twenty-five-complete-material-meridians-at-the-matched-two-phase-solution.md) and its ambient type-fixed operator with the two original physical columns and gauges. On the original 19,601-element clock let $Z_m$ be the material modes $0,\ldots,m$ that vanish at every node. In squared meridional derivative norm the complete zero-node form on $Z_{354}$ is coercive by **.08797911330**. Its inverse in material $H^1$ and its dual costs **less than 11.985596**. The original clock also works through $m=900$. Alternatively, a new explicit clock with at most 2,153 elements including the amplitude gauge leaves a bordered nodal dimension at most **764,672** for $m=354$. The Schur complement in each case eliminates all zero-node meridians exactly. Its finite inertia is a further requirement for a full intermediate-frequency inverse. [Directed source](2026-12-07-e68bc6c3-R575-intermediate-meridional-mesh.mjs) · [Short receipt](2026-12-07-e68bc6c3-R575-intermediate-meridional-mesh-receipt.json)

| Highest mode | Common clock coercivity | Common zero-node inverse | Common nodal dimension |
|---:|---:|---:|---:|
| 24 | $.09802433747$ | $10.204104$ | $490052$ |
| 354 | $.08797911330$ | $11.985596$ | $6958712$ |
| 512 | $.07485741554$ | $14.881211$ | $10055828$ |
| 900 | $.00391359819$ | $345.501259$ | $17661404$ |

Use the sign of the R570 zero-node form and its gradient entries $D,S,G$ and value potential $V$. On a mesh element of length $h$, set $q=h/3.14$, $p=3m q$. For a zero-node field the one-dimensional Dirichlet inequality gives $\|z\|\le q\|z_\tau\|$, and Parseval gives $\|z_\theta\|\le p\|z_\tau\|$. Thus a lower bound in derivative norm is
$$ d-2s p-gp^2-\overline Vq^2, $$
where $D\ge d$, $|S|\le s$, $G\ge-g$. Take $g=0$ on elements entirely in the true positive region: $D>0$ and the determinant of the corrected gradient form is nonnegative there by the [two complete positive cap and cutoff proofs](2026-12-07-e68bc6c3-R571-ambient-material-head.md). This sign is needed throughout the element, since its two Dirichlet nodes are used in the inequality. The cap endpoint forms drop out on $Z_m$. For a crude value bound use $\overline V=4000$: $W>.629,w<1.724,|K|<10,|v|<2.214$, and the actual frame bounds $|X|<8.6,|M|<1.2,|C|<7.6$ give $|F|\le |XC|+M^2+|K|W<112$, with $W\le2v$. In $V=2kJ+3w^2JF/W$ take $k=w^2K$.

In each of the 96 middle groups use the R539 receipt entries $1/D_{\min},\sup|S|,\sup|XJ|$. The [matched-field coefficient transfer](2026-12-07-e68bc6c3-R571-twenty-five-mode-complement.md) allows a decrease $.000028$ in $d$ and increases $.000022,.000045$ in $s,g$. On the outer polar regions $D>.129,|S|<.014$ and $G\ge0$. The middle/outer overlaps have width greater than the longest common-grid element. Each middle element meets at most two adjacent groups; take the worse of each separate coefficient over both. Every element meeting the possible mixed region $[4.670,6.233]$ lies strictly inside the 2,600-density part of the R565 clock and has $q<1/8160.86$. For positive-only elements retain the full-clock $q<1/4549.86$. The source enlarges the positive-group test to every pair reaching outside $[4.673,6.228]$, as well as testing the entire region intersecting the mixed cover with the signed lower bound. For $m=354$ the separate minima are $.1222711890$ on the wings, $.0879791133$ on the positive middle, and $.2191441870$ on the mixed cover. Squared material norm costs at most $1+(1+9m^2)/(4549.86)^2$ times squared derivative norm.

For the smaller independent mesh include the group boundaries and both mixed-cover endpoints. There the exact same $d,s,g$ apply to every point of an element without pairing groups. Separate the actual residual part of $V$. The complete forcing of norm $<4.448\,10^{-9}$ has zero polar rows. The modewise evaluation inequality with
$$ C_m^2=1.000000001\left(1+2\sum_{j=1}^m(1+9j^2)^{-1/2}\right) $$
and the product estimate in R575 give the residual potential a form cost
$$ r_m=3(4.448\,10^{-9}) C_m(2/.629+25.467)+3(1.683\,10^{-9})(12.1)/.629. $$
Keep the geometric potential $2kJ$ in each group. Its absolute value in the middle is bounded by $2w_{\max}^2K_{\max}J_{\max}+.000014575$, and on the wings by $.042$. Subtracting $r_m\|z\|_{H^1}^2$ globally is bounded by replacing $d$ by $d-r_m$ and this geometric value bound by $v_i=|2kJ|_{\max}+r_m(1+9m^2)$ on every cell.

Write $n=3m$, $c=d-r_m-.06$, and $t=n^2g+v_i$. Split a group of length $L$ into the upward integer ceiling of $L/h_*$ equal pieces, where
$$ h_*={3.14\,c\over ns+\sqrt{n^2s^2+tc}}. $$
The resulting cell inequality holds by direct substitution, also checked with 160-bit directed arithmetic. At $m=354$ this gives 2,152 elements, actual lower bound $.06005806838$ and zero-node material inverse $<8828.387$. Adding the true gauge location as an extra node only improves the bound. Either mesh leaves both genuine polar operators, both parameter columns and both constraints in the nodal Schur problem. The independent E24 inverse concerns the physical compression before this new elimination; combining the different eliminations requires their common cross-coupling.

