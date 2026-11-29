# R150 finite. True degree96 mean ports and the scalar trace-removing gauge on the whole positive side

This [new exact reader](../scripts/fourfold_codazzi_finite_positive_mean_and_trace_gauge.py) takes the original actual full real-family rows on $[r_b,25/8]$ and the complete original true-root collar native; it does not run the [old ac1 full-interval mean computation](../results/R133-supplement-actual-final-complete-mean-Green.md). The old result uses a different saved background, includes the negative side and reaches the waist. The present inputs use the exact continuous repair plus $\delta Z$, all $|\delta|\le10^{-8}$ at the selected intrinsic parameter, with the true positive root $a=r_*$, the output trace at $a$, and a separate source column from $j\ge33$. No numerical value from this new evaluation is asserted until the run completes.

## Ordered raw mean and the small high-to-mean forcing

Use the full physical variables and $S=u_{\rm bg}^2+K v_{\rm bg}^2$, $m=\langle v_{\rm bg}\rangle$. The true linearized mean $z=\langle h_2\rangle$ obeys the [original signed row](../results/R133-supplement-exact-mean-elimination-full-adjoint-and-nu-Schur.md)
$$
 z'=c_m z+f_0-B_{\rm int}y,\qquad
 c_m=\beta(1-\langle S\rangle-2Km^2),\quad
 B_{\rm int}y=2\beta m\langle u_{\rm bg}\,y_1+K(v_{\rm bg}-m)y_2\rangle .
$$
All prescribed physical mean jumps $j_i=[z]_i$ enter independently. With $R=25/8$ and $H(r,s)=\exp(-\int_r^s c_m)$ the exact solution is
$$
 z(r)=H(r,R)z(R)-\int_r^R H(r,s)(f_0-B_{\rm int}y)(s)\,ds
                  -\sum_{r<r_i<R} H(r,r_i)j_i .
$$
The terminal value is its independent physical mean chart $\ell_R P_{\ne0}v(R)+g_R$ with the original affine height and mean columns. It may instead be supplied as the raw terminal datum when the mean row is being eliminated. The body row $B_{\rm int}$ is supported through mode96; only the explicit family increment can read $j\ge33$, since the repaired centre has degree32. On every original body cell a valid row norm on these inputs is
$2|\beta|\,|m|(1+K_+)e_0$ with the *actual* saved full-family $e_0$. On the collar it is $2|\beta||m|(e_u+K_+ e_v)$, where $e_u,e_v$ are the original degree96 direction norms multiplied by $10^{-8}$. These factors do not apply to the complete exterior mean chart, which retains its infinite-dimensional input. At modes $\ge97$ the volume forcing is exactly zero; the exterior contribution still remains.

The three source weight columns are $1$, the full nonmean row bound, and the $j\ge33$ bound. The full column includes every finite nonmean mode. To use the smaller column for the high part of a field, apply the full bound only to the complementary part. On the body the complete signed $\texttt{mean_own_rate}$ interval is read directly. On the collar the physical budget bounds $|c_m|\le|\beta|(1+U^2+K_+V^2+2K_+m^2)$ by the actual full-family coefficients. Both endpoints of the uncertain physical root interval are retained and the larger collar length is harmless in this symmetric bound.

## Radial integrals without independent row-supremum inflation

For cell $I_i$ of length $h_i$, let $p_i\ge e^{-h_i c_{m,i}^-}$ and $q_i=\max(1,p_i)$. The first majorizes the whole cell propagation and the second every partial cell. Starting with $e_0=0$, $k_0=1$, set
$$
 e_{i+1}=p_i^2e_i+h_iq_i^2,\qquad k_{i+1}=p_i k_i.
$$
Then $e_i$ dominates $\int_a^{r_i}|H(r,r_i)|^2dr$ and $k_i$ dominates $|H(a,r_i)|$. For each source weight $w_i$ the complete squared Hilbert–Schmidt body map and squared root-source receiver are bounded respectively by
$$
 \sum_i h_i q_i^2 w_i^2(e_i+h_i/2),\qquad
 \sum_i h_i q_i^2w_i^2 k_i^2 .
$$
The term $h_i/2$ is the same-cell ordered triangle. The induction follows by composition of the exact physical propagator. The terminal column is bounded in body and at the root by $\sqrt{e_{\rm end}}$ and $k_{\rm end}$, and the independent $\ell^1$ jump columns by $\sup_i q_i\sqrt{e_i+h_i}$ and $\sup_i q_i k_i$. All bounds apply simultaneously to each fixed physical family member.

The arithmetic uses 80-bit outward dyadic endpoints in the cumulative sweeps. Its exponential bound reduces $|x|$ by powers of two to $a\le1/4$, sums 16 positive Taylor terms plus the constant, and bounds the remaining positive tail by its first term divided by $1-a/18$. For $x<0$ the reciprocal of the finite positive partial sum already bounds $e^{-a}$ above. Repeated squaring rounds upward. Square roots round upward by integer square-root and an exact comparison. Source records include the hull of the complete printed ball and both separately printed endpoints. Root native and all 13 whole-body input parts are verified before scientific evaluation.

## The trace-removing radial factor

Define the member-dependent scalar weight
$$
 w(r)=\exp\!\int_a^r4\beta\,\langle S\rangle\,dr .
$$
It has no angular derivative. The reader bounds both endpoints and the range of this *signed* cumulative integral on all cells, hence the maximum weight ratio $\sup w/\inf w$. In the angular energy, replace $Q$ by $wQ$. Dividing its derivative by $w$ adds exactly $4\beta\langle S\rangle Q$ to $Q'+A^*Q+QA$. In the $(u,v)$ entry its non-reflected diagonal had value $-4\beta\langle S\rangle$ before this change. At lag $l\ne0$ the original exact sum of the local reactions and symmetric drift is $-3\beta S_l$. These identities follow from $a_{\rm loc}+e_{\rm loc}=-4\beta S$ and $4l d_l=\beta S_l$. Thus the entire constant Fourier coefficient of this off-diagonal part cancels identically on every mode, with no interval subtraction. The retained nonzero Toeplitz part costs only $3\|d_\phi\|_{A^0}$; reflected coefficients, the $b$-dependent term, the added $4b\beta\langle S\rangle$ even diagonal and the complete primitive remain. Applying this weight to a form including the independent mean likewise adds the corresponding mean diagonal term. The scalar range calculation pays the change of units; coercivity of a new conditional angular form must still be tested on its actual whole operator.
