# R2298. Three continuous time refinements on the same frozen tile initial map

**Measured refinement with one frozen R2246 section 3 initial map.** The peaks on the independent grid at the same eighteen positive test times are $.35745445$, $.38335139$ and $.34622220$ ppb. All occur at $t=.703125$. At the finest level the peak is at shoulder $(x,q)\simeq(1.407062,1.136846)$, away from the chart joins. At the terminal time the measured error is $.098265$ ppb. This is a second fixed-reference refinement test, separate from R2266. It does not improve monotonically in the maximum.

Use the R2266 physical reconstruction. In the R2246 archive keep the positive-time knots with zero-based even indices, then add indices congruent to one modulo four, then use all indices. Include the initial knot at each level, using the same initial position. Form the not-a-knot cubic interpolant of the position corrections. The three moving quintic spaces have $(n_x,n_y,L,c)=(146,98,53,.58),(193,134,65,.74),(256,174,79,.844)$, with the R2246 sine knot modulation $c$. Use the R2266 five-probe fit and a separate seven-probe audit at shift $.215$.

Use seven damped weighted Gauss–Newton steps. For the projected step $y$ and its quadratic Gram correction $u$, consider $z+h y+h^2u$. Its weighted squared Frobenius cost $C(h)$ is a polynomial of degree at most eight. At each iteration take a weighted mean of zero and eight successive dyadic fractions beginning with the nominal step. Weights are proportional to
$$
 \exp\left(\frac{\min_j C(h_j)-C(h)}{.003(C(0)+10^{-29})}\right).
$$
The update rule is continuous through cost ties. The positive diagonal damping and single nonzero linear waist constraint give a continuous solve. In exact arithmetic at zero time the residual and both step vectors are zero. Thus the rule specifies a continuous position path, with spatial two-jets continuous in time. The audit covers only the table times.

|Time|11 moving knots|16 moving knots|21 moving knots|
|---:|---:|---:|---:|
|0.015225383132953851|0.078367|0.050336|0.027491|
|0.051|0.160757|0.111621|0.096268|
|0.109375|0.110479|0.079766|0.068227|
|0.202|0.245339|0.151093|0.135788|
|0.26|0.330444|0.070970|0.041688|
|0.31640625|0.109431|0.087782|0.044870|
|0.421|0.140618|0.138909|0.046984|
|0.519|0.158455|0.131315|0.049803|
|0.622|0.289807|0.220653|0.279075|
|0.703125|0.357454|0.383351|0.346222|
|0.776|0.291888|0.304006|0.268980|
|0.814|0.231588|0.225738|0.206636|
|0.8809|0.267972|0.223719|0.198626|
|0.926|0.277939|0.231159|0.167904|
|0.9703|0.299926|0.243260|0.109196|
|0.989|0.303376|0.248632|0.097192|
|0.995|0.304226|0.250628|0.098326|
|1|0.308104|0.252027|0.098265|

All errors in the table are relative spectral peaks in ppb. The three largest observed absolute principal curvatures including the initial time are below $3.014001$, $3.014010$ and $3.014013$, respectively. At the finest level the RMS Frobenius error is $.221491$ ppb at the worst time. Merely clipping a narrow peak would leave a substantial residual. A curvature and reach certificate on the continuum is still needed for this distinct frozen input.

[continuous.py](../scripts/r2298/continuous.py) prints the SECTION 0–8 solver in the R2162 environment. Sections 0–2 use level one, 3–5 level two, 6–8 level three. Each triple covers the three successive groups of six table times. [Run 48913099345](https://github.com/Rogerhu12/math-research-public/actions/runs/48913099345), archive IDs and SHA-256:

~~~text
Stitch 0 16591479222 268cb1bdae265693c42824eaaab766cd1b3138fea7218a0efdc4061ffc8ae854
Stitch 1 16592752290 171ec786970d57adb11c5fd514f40162b3236707d4cbd569b274985a2b350863
Stitch 2 16592651644 794909c984cde5b28e94d44644f8884eba063d55406b6ae9a133e4f9cffd1461
Stitch 3 16591762621 7967aab29eb681964724c77f5cf76105911876d207b415466b103433f0291643
Stitch 4 16592147955 eb3497dbc378937490fea671671afda8467278d338e29f9af21a6370fe961ea2
Stitch 5 16592741792 64a7f53d80df590f20d8c8c52654a0f338ac1627cf7f7079be84cbcd2f70b12e
Stitch 6 16593266058 ec1f10f5c3e044891305cf74ea56957344b8aec34d1503401e84acb17a8837f0
Stitch 7 16591948088 2aa667e427a12190898ed49b80dd841cf41669d62aee7ae278ba238b9b8c1f03
Stitch 8 16592218275 f781bfb16cf0f7c762e3bae63b2cc1c80c52f8b50b654768c26eded2a40cdea0
~~~
