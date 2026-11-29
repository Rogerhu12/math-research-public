# R150 finite. Actual full-family mean input, endpoint and jump bounds on the whole positive side

The [mean and signed-gauge reader](../scripts/fourfold_codazzi_finite_positive_mean_and_trace_gauge.py), SHA256 \texttt{619507a5a8fe9cc86cf78de86458b33411c935285a2cde617bca4ceb5e8b7234}, completed in [run 46260615919/1, job 141339197543](https://github.com/Rogerhu12/math-research-public/actions/runs/46260615919/job/141339197543). It used the exact 4650 closed body cells, all 3594 original body interfaces and the full actual true-root collar native of the [contract](../notes/2026-11-29-R150-finite-positive-mean-and-trace-gauge-contract.md). The complete scientific JSON has SHA256 \texttt{ad7aa674f06870f140e0915527f9c42b7f568838ccc4e6c34537574974e3b9af}. This is the continuously repaired family $Q^0+\delta Z$ on $[r_*,25/8]$, for every real $|\delta|\le10^{-8}$, including the selected member.

The independent even mean $z$ solves the exact signed scalar equation and genuine jump/terminal conditions of the contract. The table gives outward bounds from each indicated single input. Radial norms are ordinary $L^2$ and source rows use the complete angular $L^2$ norm.

| Input | $\|z\|_{L^2_r}$ | $|z(r_*)|$ |
|---|---:|---:|
| Ordinary mean source | .448671 | .623995 |
| Complete nonmean body field | .164142 | .243018 |
| Body field on $j\ge33$ only | $5.642\,10^{-8}$ | $8.062\,10^{-8}$ |
| Raw terminal mean datum $|z(25/8)|$ | .258970 | $6.367\,10^{-12}$ |
| Sum of absolute independent mean jumps | .504362 | 1.052039 |

In the small high-field row, only the explicit degree96 increment acts on these modes. At $j\ge97$ this **volume** input is identically zero. For the [actual high65 inverse](R150-finite-actual-positive-high65-inverse-and-129-coordinate-complement.md), split the nonmean body into $1\le j\le64$ and $j\ge65$. The first may use the complete row and the second the displayed small row. Thus the entire genuine eliminated high state contributes less than $5.642\,10^{-8}\|P_{\ge65}x\|$ to the mean body and $8.062\,10^{-8}\|P_{\ge65}x\|$ to its root trace. The actual terminal mean remains $\ell_R v_{\ne0}(25/8)+g_R$, with the independent height and mean residual and the complete exterior field. It does not inherit the zero high-frequency volume support. The mean scalar inverse now removes one radial unknown from the 129-coordinate complement, leaving 128 nonmean radial components with its explicit signed Volterra and terminal corrections. It does not prove invertibility of this remaining coupled operator.

The separate trace-removing gauge $w'/w=4\beta\langle u_{\rm bg}^2+K v_{\rm bg}^2\rangle$ satisfies
$$
 -57.483521<\log w(r)<.097107,\qquad
 -57.483521<\log w(25/8)<-52.407808,\qquad
 \sup w/\inf w<1.017\,10^{25},\quad w(r_*)=1 .
$$
This describes the size of using the full signed gauge everywhere. Its algebraic cancellation is exact; this global comparison constant is too large for a sharp quantitative inverse. The source, mean and jump columns above use the physical unweighted scalar ODE rather than this angular gauge.
