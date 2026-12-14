# R4211. Frequency needed to correct two negative null tests

In the frozen orthonormal frame of R4115 take $K=\operatorname{diag}(-m,v)$ and $0<m,v<k$. Use the R3851 class of single or paired characteristic cells with physical angular frequencies $N_i=1/\ell_i$ and no change of reference. Put
$$
 C=m+v,\qquad \sigma=\frac{2\sqrt{mv}}C,\qquad
 \eta_\pm=(\sqrt v,\mp\sqrt m)/\sqrt C,\qquad
 \xi_\pm=(\sqrt m,\pm\sqrt v)/\sqrt C.
$$
For a symmetric residual $E$ in physical units let $E'=E+tK+\sum z_i\xi_i\xi_i^t$ with $t$ arbitrary. Then
$$
 E'[\eta_\pm]=E[\eta_\pm]+\sigma^2 z_\mp .
$$
If $\|E'\|\le \varepsilon$, both energies must separately satisfy
$$
 z_\mp\ \ge\ u_\mp=\sigma^{-2}\max(0,-E[\eta_\pm]-\varepsilon).
$$
Set $D_i=N_i\sqrt{u_i}$, $a=2k(k^2-mv)/((k^2-m^2)(k^2-v^2))$, $L=\pi/\sqrt3$, $R=(k^2+mv)/(kC)$. Necessarily
$$
 aD_i\le L,\qquad
 (L-aD_1)(L-aD_2)\ge a^2 R^2D_1D_2 .
$$
Indeed these follow by decreasing the two $d_i$ in the Cauchy estimate of R3851. This uses the actual paired-cell restriction, before taking any convex hull.

In particular if $N_i\ge N$ the smaller of the two increases in the null tests is at most
$$
 P(N)=\frac{4\pi^2mv}{3N^2(\alpha^{-1}+\beta^{-1})^2},\qquad
 \alpha=\frac{k-m}{k+m},\quad\beta=\frac{k-v}{k+v}.
$$
To see this, reduce both $d_i$ to $N\sqrt{\min z_i}$. Then $a(1+R)N\sqrt{\min z_i}\le L$, and R4115 gives $Ca(1+R)=\alpha^{-1}+\beta^{-1}$. The bound is sharp in closure by R4115 with equal frequencies and profiles at scale $1/N$. For a single direction the smaller increase is zero.

Here are two frozen inputs motivated by the two PRESSURE_TIP rows at $.668$ in [49267779307](https://github.com/Rogerhu12/math-research-public/actions/runs/49267779307). Use the following decimal matrices exactly, giving symmetric matrices by upper triples in the logged frame before diagonalization. The first column is $K$ and the second is $10^9 E$.

| $K$ | $10^9 E$ |
|---|---|
| $(-.270416,.092685,.909104)$ | $(-.155570,.025885,-.209029)$ |
| $(-.020866,.067804,1.347534)$ | $(-.179068,.032318,-.171226)$ |

Even allowing independent entry changes of at most $.000001$ in the table, both $K$ are indefinite and both $10^9 E\prec-.14I$, by the two by two determinant test. A single characteristic direction with any multiple of $K$ leaves error above $.14$ ppb on either input. On the second, $mv=-\det K<.0331$ and $v>1.347$, so for $k=3.0238$ the reciprocal sum exceeds $3.60$. Thus $10^9P(21000)<.077$ and $10^9P(16200)<.13$. At frequencies at least $21000$ the paired error still exceeds $.063$ ppb. Reaching $.01$ ppb requires at least one frequency below $16200$, or, if both stay at least $21000$, a change in the slow or reference terms increasing at least one null test by more than $.053$ ppb.

These are restrictions on frozen leading corrections to the specified matrices. The printed inputs are not interval certificates on a surface. Changing the slow fields, the initial metric, the profile class or the scale can change the tests. The estimate does not control the finite errors of a tapered wave.
