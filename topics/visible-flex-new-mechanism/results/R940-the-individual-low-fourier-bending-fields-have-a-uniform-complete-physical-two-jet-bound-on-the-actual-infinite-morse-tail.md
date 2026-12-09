# Uniform complete two-jets of the two actual natural Morse-tail fields

Use the [true flat lines through every cell $n\ge7$](R940-the-actual-physical-morse-tail-has-unique-flat-low-mode-lines-with-a-uniform-cone-from-cell-seven.md) and the [whole-cell and join geometry](R940-the-whole-physical-morse-tail-fits-inside-the-old-circle-and-preserves-the-thick-closed-reference.md). Use exactly their model cells, wide physical joins for $7\le n<200$, and deep logarithmic joins beyond. The present estimate permits $1\le s_7\le2$, $\lambda_7=10^{-7}$ and their unchanged subsequent scale ratios. It therefore applies after any finite prefix that joins those two natural lines with these scales. All normalization below is by the true height amplitude $|f_7|$ at the inner end of cell seven. There is no assertion here about the transfer of an independent inlet through a finite prefix.

For either $j=2,3$, put $m=j^2$, $\Lambda=m(m-1)$. Every entry of the full Cartesian linear bending displacement and its first and second material derivatives, including mixed and angular derivatives, is bounded on the entire infinite tail by $e^{1100}|f_7|$. Cartesian derivatives on the horizontal parameter plane satisfy the same bound. A common multiplier of $w$ preserves the scalar mode equation. The finite scale window also bounds the horizontal displacement itself. A general upper scale would require retaining its factor in the zero-order horizontal norm.

## The true scalar second derivative

Measure radial lengths in units $s_7$ and write $s=s_n/s_7\ge1$. The model cell radius is $R(X)$, $V=R_X$, and $r=sR$. The reference gives $.99<R<1.01$, $V\ge.01A^5$ and $|\rho R|/V<12$ for the Morse potential $\rho$. Equations $f_{XX}=-m\rho f$, $V_X=-\rho R$ give the exact physical derivative
$$f_{rr}=\frac{\rho}{s^2V^2}(R f_X/V-mf).$$

Normalize $u=f/f(X_R)$ at the start of the long outer ramp. In the notation of the cone proof, on the inner part $|u-\phi_m|\le A^3$, $|u'-\phi_m'|\le300A^4$ and $|V-\phi_1'|<3A^5$. Here $t=e^{-X}\in(0,3/2]$. Pointwise the Volterra derivative satisfies
$$|\phi_m'-mA(t-t^2/2)|\le mA\|\phi_m-1\|_\infty(t+t^2/2).$$
The quotient of the two displayed $t$ weights is at most seven. The source bound $\|\phi_m-1\|\le mA(33/16)/(1-mA(33/16))$ proves $|\phi_m'|<2m\phi_1'$ all the way to the far end, even where the leading derivative tends to zero. Also $|f(X_R)|\le1.001|f_n|$. Thus
$$|f_X/V|\le (31000/A)|f_n|,\qquad |f|\le4|f_n|.$$
On the outer ramp its length in $X$ is $.01A^{-4}$, terminal-inward data obey $|f_X(X_R)|\le200A^4|f(X_R)|$, and $|f_{XX}|\le9B|f|$ with $B\le A^9$. Two integrations give $\sup|f|\le3.01|f(X_R)|$ and $\sup|f_X|\le201A^4|f(X_R)|$. The same two inequalities above follow there. Consequently on every whole cell
$$ |f_{rr}|\le10^8 A_n^{-6}|f_n|. \tag{1}$$

For either join set $g=w(f_r-mf/r)$, so that exactly $f_{rr}=-(\log w)'g/w$. Scale $w$ by $1/s_7$ while using the normalized radius. In these units the cone proof gives $w\ge.009\lambda_n A_n^5$, $g_R\le.35\Lambda\lambda_{n+1}A_{n+1}^2 |f_{n+1}|$, and $|f_{n+1}|\le2000|f_n|/(\Lambda Q_n)$, where $Q_n=(\lambda_{n+1}/\lambda_n)A_{n+1}^2/A_n^4$. Its mass/resistance inequalities for $v=f/r^m$, $z=r^mg$ give $\sup|z|\le(1+3A_{n+1})|z_R|/(1-10^{-24})$. As $r^{\pm m}<1.1$, these yield
$$|g|/w\le 300000\,|f_n|/A_n.$$
On a wide join the proven slope is at most $12\lambda_n+12\lambda_{n+1}+2.1\lambda_{n+1}/A_{n+1}$. The ratio $A_{n+1}\lambda_n/\lambda_{n+1}$ is below $.001$, since its logarithm is bounded by $\log(1.001)-(n+1)^2+(5/2)(n+1)^{3/2}$ decreasing from $n=7$. Therefore the slope is at most $100\lambda_{n+1}/A_{n+1}$. On the entire wide join
$$|f_{rr}|\le10^{10}(\lambda_{n+1}/\lambda_n) A_{n+1}^{-1} A_n^{-6}|f_n|. \tag{2}$$

On a deep join the nonnegative physical logarithmic slope is the partition of the two endpoint logarithmic derivatives and a positive constant. The endpoint log gap is at most $5n^2$, the middle cutoff integrates to $1/4$, and join length is at least $.0099 A_{n+1}^{12}$. The constant is below $2100n^2 A_{n+1}^{-12}$. The continued left germ has $|\rho|\le B_n$, $V\ge.01A_n^5$, hence log slope below $11000/A_n$. The continued right germ near its inner endpoint has $|\rho|\le1.5A_{n+1}$, $V\ge.18 A_{n+1}$, hence log slope below $100/A_{n+1}$. Both are below the same middle bound for $n\ge200$. It follows that throughout the deep join
$$ |f_{rr}|\le10^{10}n^2 A_n^{-1}A_{n+1}^{-12}|f_n|. \tag{3}$$

## Sum over all cells and all world components

From $.999e^{-n^2}\le A_n\le1.001e^{-n^2}$ and the exact scale ratio, telescope $\log Q_n$ before estimating. For $n\ge7$, $|f_n|\le e^{L(n)}|f_7|$ where
$$L(n)=-2n^3/3+3n^2-n/3+84+n^{5/2}-7^{5/2}+(n-7)\log[2000/(.99\,12)].$$
The worst choice $\Lambda=12$ covers both modes. For $7\le n\le35$ direct interval evaluation of (1) and (2), dropping the favorable $\lambda$ ratio and retaining every factor $.999^{-1}$ in the powers of $A$, gives natural log bounds strictly below 920. For $n\ge36$, $\sqrt n\le n/6$. The large wide and cell log bounds are below $-n^3/2+10n^2+7n+26<0$. For $n\ge200$ the large deep bound is below $-n^3/2+16n^2+30n+37<0$, using $2\log n\le n$. Both polynomials decrease over the ranges used. Thus the full normalized radial second derivative is bounded by $e^{920}|f_7|$. The previously proved actual flat endpoint values $f=f_r=0$ and normalized radial length less than $.02$ give the same bound for $f$ and $f_r$. Restoring the physical radial unit divides derivatives by $s_7$ and $s_7^2$, respectively.

For signed reference slope $w$, a real linear bending displacement has horizontal components $A_0(r)\cos(j\theta)e_r-(A_0(r)/j)\sin(j\theta)e_\theta$ and vertical component $f(r)\cos(j\theta)$, with a possible common sign change of the horizontal pair according to the height convention. The linear metric equations give
$$ A_0=\frac{rwf_r-mwf}{m-1},\qquad A_0'=-wf_r,\qquad A_0''=-w_r f_r-wf_{rr}.$$
The sine phase has identical bounds. In the stated scales $r>.98$, $r<2.02$, $|w|<1$ and $|w_r|<3$. For the last two bounds the cell uses (6) of the cited geometry result, a wide join uses the sharp slope bound $12\lambda_n+12\lambda_{n+1}+2.1\lambda_{n+1}/A_{n+1}<.066$ (the ratio $\lambda_8/A_8<.031$ decreases thereafter), and a deep join uses the log slope estimate times its upper endpoint $.4s_n\lambda_{n+1}A_{n+1}$. These are conservative for the actual cells. Angle differentiation of the displayed world expression costs at most $(j+1)^2$ in a component. The horizontal Cartesian coordinate conversion $\partial_x=\cos\theta\,\partial_r-(\sin\theta/r)\partial_\theta$, $\partial_y=\sin\theta\,\partial_r+(\cos\theta/r)\partial_\theta$ has bounded first derivatives on this tail. An overall factor $10^5$ more than covers all entries through order two. Since $920+\log(10^5)<1100$, the claimed complete world bound follows. No nonlinear inverse estimate is used here.

[New directed scalar check](../scripts/r940_bound_the_complete_two_jets_of_the_two_natural_fields_beyond_morse_cell_seven.py) and [parameters](../computations/20261209-directed-complete-physical-two-jet-bound-on-the-morse-tail-from-cell-seven.json). The computation evaluates only the new constants and the finite list of log bounds; the infinite natural lines, radius equation and physical joins are those of the two cited proofs.


The directed check ran as `48365733766`, job `148524061493`, from source/parameter commit `61ffba3921492586f19e4151981cc05906ab699b`. All 79 Arb checks passed at 256 bits. The largest finite logarithmic upper bounds were 672.033 on cell 14 and 915.821 on wide join 15. Artifact `16315291089` has 4156 bytes and SHA-256 `455225cea1be66ba7b2fe7016f52675bb418e0331eb0c4d4e05251c5e24b34d5`.
