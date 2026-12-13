# R3554. A missed stretching direction at 133 over 256

Use the R3526 initial metric $g'$ with R3182's fourth map at $133/256$ (16604669077, 16609439413) plus the R3538-type Z increment of 16702472531 from [49174947282](https://github.com/Rogerhu12/math-research-public/actions/runs/49174947282) part 3. Both separate repricings returned below $.00972$ ppb. Its true whole-sphere price in ppb satisfies
$$
 .01000065<E<1/99.5.
$$
This excludes that increment alone. Any further change vanishing to first order at the following point still misses tolerance on this metric.

In [49177637239](https://github.com/Rogerhu12/math-research-public/actions/runs/49177637239) apply R3538. At multiplier $100100000000$ every cell except shoulder 853 passes, using zero-based numbering. [49179575671](https://github.com/Rogerhu12/math-research-public/actions/runs/49179575671) on that one closed cell passes both signs at $99500000000$ with margins above $.000127$. This proves the upper bound.

Let $[a,b]$ be that cell. At $r=(a+b)/2+5(b-a)/16$, $q=501\pi/1024$ use GRID_DIAG with $M=100000010000$. At this actual node the computed smaller eigenvalue of $g'-M(g_e-g')$ is below $-.00018695$. Use only the $.00002$ arithmetic charge from R3506. No interpolation is needed to test a single direction. On Euclidean unit vectors $g'<2.50$ by R2159 and R3506's $.00771$ shoulder allowance. Thus in a minimizing direction the stretching price exceeds
$$
 10^9(1+.0001669/2.50)/M>.01000065 .
$$

SHA-256 of the increment, both full reports and the single-cell report

    f927943fc7db51bb4df1513c4272d666ec9c69fe5becea66b0d3897aff115edf
    17fa4158e5e9e39f89deb0aa2a9d6eb2a0e780342183b44f4e9fe8abd661f3ce
    447fedf88a5ad660208b7ab3c6698c217f43a64dc69c1b28fa9030ac8358f766
    59d55567e42ec0da9f5578c3f49858610b9680407a8cc71554cf616b32d32446
