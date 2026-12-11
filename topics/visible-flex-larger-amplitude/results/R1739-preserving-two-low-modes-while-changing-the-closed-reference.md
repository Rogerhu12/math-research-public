# Preserving both low Jacobi modes while changing the closed reference

**Status: proved for the potential transformation.** The four sets of geometric measurements below are evaluations on finite grids. They identify four new, fixed parameter words for a full rotation-field trial. Spatially uniform bounds, an intervening isometric motion and its reach remain open.

Keep the two functions $f_2,f_8$ and the potentials $D,B$ defined in [R1735](R1735-two-low-jacobi-modes-and-a-positive-curvature-obstruction.md). Let $\phi$ be an even smooth real function. Set
$$
 \widehat f_2=e^\phi f_2,\quad \widehat f_8=f_8,\quad
 \Delta=\phi''+2(f_2'/f_2)\phi'+(\phi')^2,\qquad
 \widehat D=D+64\Delta/60,\quad\widehat B=B+\Delta/60 .
$$
Indeed, $\widehat D-4\widehat B=(D-4B)+\Delta$ while $\widehat D-64\widehat B=D-64B$. It follows that both second-order field equations hold identically. No division by the high mode at its two nodal latitudes is required. Integrate the new even reference functions $H''=\widehat D H$ and $G''=(\widehat D-\widehat B)G$ with unit central values and zero first derivatives. Wherever $H,G>0$, the actual positions and both whole-field linearized isometries are recovered by the formulas of R1735 with the hatted data:
$$
 r=H/G,\quad z=L\int_0^yG^{-2},\quad a_j=\widehat f_j/G,\quad
 b_j=\frac H L\left[(G'/G-(1-j^{-2})H'/H)\widehat f_j-\widehat f_j'/j^2\right],
$$
$$
 F_\pm=r e_r+z e_z\ \pm\!
 \sum_{j=2,8} e_j\bigl(a_j\cos(jq)e_r-(a_j/j)\sin(jq)e_q+b_j\cos(jq)e_z\bigr).
$$
The two full metrics agree exactly on their regular domain. If the positive outgoing solutions satisfy $H\sim a|y|$, $a>0$, $G\sim c\exp(|y|/\sqrt{s})$, $c>0$, both ends close as $C^2$ poles by the estimates of R1735: here $\phi$ tends to a constant with all nonconstant terms Gaussian. This family changes the two actual reference ODEs simultaneously, preserving the eighth-mode solution pointwise. A constant rescaling or relabeling of an already unsuccessful fixed endpoint does not produce these new potentials.

## Whole material and curvature measurements

The exact input uses $\phi=a(1-e^{-(y/w)^2})+b(1-e^{-(y/v)^2})$. Three separate words take $s=.12,.32,.66$. Each has the original radial control at zero plus 64 unscrambled four-dimensional Sobol points with $(a,w,b,v)=(-.75+1.45u_0,.42+.83u_1,-.65+1.45u_2,1.26+1.82u_3)$. The scan takes all $L=.48,.61,.78,.98,1.25,1.55$ and $e_2=.281,.305,.323,.330$, with $e_8=.000035$ fixed. Every word contains 30 radial settings stopped by the recorded positivity/outgoing guard and 35 settings passing it, giving 840 evaluated parameter tuples per word. The $65\times40$ scan evaluates complete first and second jets of each end. Its twelve best tuples per word are evaluated at $195\times160$. The source retains every guard outcome and every tuple.

For each $y$ the eight marks are $(\pm y,q)$ with $q=0,\pi/2,\pi,3\pi/2$. Center both eight-point configurations and use the sum of the three singular values of their cross-covariance to minimize RMS over all proper and improper Euclidean motions. The maximum of the resulting lower bounds over sampled latitudes is $\delta_{\rm mark}$. Both ends are centrally symmetric, so the exact initial diameter is twice the supremum of $|F_+|$. The table gives its sampled value. Signed mean and Gauss curvature use the continuously chosen $F_q\times F_y$ orientation at each end. The sign diagnostic is the largest positive common $K$ at a point where the two signed mean curvatures have opposite signs, with return zero if no sampled point qualifies.

Four tuples pass all three sampled tests $\delta_{\rm mark}/D\ge.2$, $D\max|\kappa_i|\le10$ and zero sign diagnostic. All have Sobol setting 43 and $L=.78$. The printed $(a,w,b,v)$ are $(.6773437499999999,.69234375,-.62734375,2.5965625)$.

| $s$ | $e_2$ | $D$ | $\delta_{\rm mark}$ | $\delta_{\rm mark}/D$ | $D\max|\kappa_i|$ | Sign diagnostic |
|---|---:|---:|---:|---:|---:|---:|
| .12 | .323 | 3.1860755 | .6460000 | .2027573 | 9.60583 | 0 |
| .12 | .330 | 3.1897015 | .6600000 | .2069159 | 9.63240 | 0 |
| .32 | .323 | 3.1704329 | .6460000 | .2037577 | 9.79396 | 0 |
| .32 | .330 | 3.1741218 | .6600000 | .2079315 | 9.82093 | 0 |

The corresponding two fine values for $s=.66$ have curvature-diameter products $10.10734$ and $10.13488$. That word produced no passing tuple. Equal intrinsic $K$ at the two ends is an independent finite-precision cross-check, with discrepancies below $4.1\times10^{-15}$ in the four selected fine-grid tuples. The measured curvature bounds are necessary local tests for reach. Continuous angular coverage, nonlocal normal chords and all intermediate positions still require separate analysis. The three fixed R1735 obstructions continue to apply to those earlier, different endpoints.

Reproduce with [deformed_two_eight_geometry.py](../scripts/r1739/deformed_two_eight_geometry.py), exact blob a66dba68079642fb23714e393a607973ec2f4ad4. The workflow trigger was d1be657deb8423e2e385e3a57891f3e7f156b63a, run 48704336087. Each job naturally completed and wrote jacobi_shape.json with settings, stopped radial words, all tested tuples and all fine verifications.

| JACOBI_SHAPE | Job | SHA-256 of jacobi_shape.json |
|---|---:|---|
| narrow | 149711567137 | e79c7e8e18443240d07e646ea4eec8767c72d93435ea17ad34ec4b69a8fd0d14 |
| middle | 149711567778 | fb20aa42829dae9aea401c37ac216a898381f08f2c01402c201ddff56d7913eb |
| wide | 149711567482 | e67e4fd1d3f8fa1a7c824406f7d96b5d85bdd107ea5e099055c412f938dac4ec |
