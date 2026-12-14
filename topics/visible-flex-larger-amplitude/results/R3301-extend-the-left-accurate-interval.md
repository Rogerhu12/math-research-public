# R3301. Extending the left accurate interval from its third position

In R3273 put $f=.6296172111947489$ in binary64 and $h=f-3\cdot2^{-27}=.6296171888430071$. Replace the interval from $s_3$ to $f$. The resulting R2698 motion has relative Gram price below $.01$ ppb on $[q,h]$ and its marked half-distance decreases there by more than $.00512569$. Keep the entire R3293 accurate interval including subsequent right extensions, all 27 prescribed positions and their neighborhoods, both endpoint maps, R3082 amplitude, continuity into spatial $C^2$, reach $>.3307>.1D'_0$ and the R3305 bounds. Full time accuracy remains open.

## The sextic

Use $X_3,X_2,X_1$ in that order, the R3273 positions at exact $s_j=q+(a-q)j/32$ with the full R3265 disk replacement at $s_3$. For $x=(t-s_3)/(h-s_3)$ take
$$
 X_3+\sum_{k=1}^6 x^k\left(\sum_{i=0}^2 W_{0,k-1,i}X_{3-i}+A Z_{0,k-1}\right),
$$
with $A$ of R3261. Use the exact dyadics of artifact 16706032119, [run 49180859133](https://github.com/Rogerhu12/math-research-public/actions/runs/49180859133). The exchange starts with [run 49151966034](https://github.com/Rogerhu12/math-research-public/actions/runs/49151966034) and refits end and interior fields with additional spatial labels. Keep only step zero. Its two held prices were below $.009941,.009605$ ppb on 3385607 labels each. ZIP, report and array SHA-256

    63248c75e22c11f39865e0f73fdff92b2f658422d28706167749db19a3299033
    bbb964f9f51c72ce485c9e7c9fde6aa1e6e5e8ad7cdb1530cfa5132ac5ad9437
    3a6131fbe9a2ca8584234da8ad17430fee5fd0f4d36a249793746450164d3cad

[Whole sextic](https://github.com/Rogerhu12/math-research-public/actions/runs/49186637049). Test as in R3293. Compare each half to $P$ at the binary64 rounding of $q+(a-q)(3+x/4)/32$ for the midpoint $x$. On the 1278 shoulder and 834 disk cells the Gram margin, regular stretch and signed curvature margin exceed $.000001649,.21755,.001191$ and $.00001351,.70740,.41871$ respectively. Position and regular differential differences are below $.000184,.000959$ and $.000107,.002677$ by the restricted Bernstein sums, within R3293's support test except for the second disk bound, which still gives normal distance below $.0032$. The six Bernstein coefficients of the marked half-distance derivative in $x$ belong to $(-.000394043,-.000393998)$.

## The right chord

[Connection](https://github.com/Rogerhu12/math-research-public/actions/runs/49186637067). Use the R3257 tests on the final map and the actual $L(f)$ on piece 13, with all R3362 and R3179 updates. On 1378 shoulder and 909 disk cells respectively the variance is below $10.5,.010$ ppb and the exterior prices below $.520,.080$. The margins are above $.0000202,.00757$ after reserves. The unscaled chord's regular stretch and signed margins exceed $.21780,.0004883$ and $.81765,.42081$. Endpoint differences in position and regular differential are below $.00001305,.000312$. By R3257 and R3458 the position error against $P(f)$ is below $.000412$ and normal distance below $.037$ by the comparison stretches $.22777,.86250$. This preserves positive R2694 support slack. Dilation preserves reach.

On $[h,f]$ traverse this chord at constant unscaled speed with $c=5.25$ in R3257. Its price is below
$$
 \frac{.520+(5.25-.520+.01)^2/21}{1-5.25\cdot10^{-9}/4}<1.590 .
$$
The unscaled marked decrease rate exceeds $1.1580$ and dilation costs below $.118$ by R3257. Thus strict decrease continues to $f$. The unscaled marked half-distance at $h$ is below $.94672101208$.

SHA-256 for the sextic and chord reports, shoulder then disk

    436e1631a2b0330f29ad66c909b02889c565061a83a5c2b4e804bcd79cc87d2c
    3a22d752024d17ac3c95d66fb96b611862d205116f831cf0a697b5450495c8a1
    673f522f7c0a6a8f0324fbdf5aa2bfb83337fa8984aa24ab12473276fd193f75
    20c843602f9c309952cd755b613db0ef66f923b9bfaffe4bdeedf57386d1e847
