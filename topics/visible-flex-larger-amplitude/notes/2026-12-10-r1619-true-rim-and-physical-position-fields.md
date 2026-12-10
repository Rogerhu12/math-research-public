# R1619. Physical position fields with measured cap two-jets

This is a fixed-$g$ numerical test of the whole intervening wall for [the area result](../results/R1619-exact-area-between-every-two-latitudes-on-a-thick-closed-movie.md), not a continuation proof. The trial positions are independent of that result's area correction. Instead of soft Neumann residuals on a first-order frame, use the measured elliptic response to clamp the **positions** through two jets and directly enforce all three Gram entries. Source [rim.py](../scripts/r1619/rim.py), Python 3.12, NumPy 2.2.6, SciPy 1.15.3; OPENBLAS_NUM_THREADS=2, OMP_NUM_THREADS=4. Use the R1604 [native data](https://github.com/Rogerhu12/math-research-public/actions/runs/48572760571), artifact 16417858903 as cap.zip, disk_to_normal.json 171962 bytes SHA-256 0944f307262a81dc0f7d37e9eea79116b2919a82f340873f5117705b08e05db0. Final stage, $X=4$. The [first setup](https://github.com/Rogerhu12/math-research-public/actions/runs/48599012701) with the two strings "k,coefficients=polar(amp)" and "z=coefficients[i]" replaced by "k,a=polar(amp)" and "z=a[i]" in project shadows the coefficients by a radial value and raises IndexError before solving.

At the seam use the R1609 ring frame $Y_q=A T,\ Y_x=H T+D U$ with $A,H,D$ fixed by the original metric. The prescribed height gives the vertical component of $T$, and the measured conormal gives that of $U$ with sign reversed. Integrate the tangential connection equation $T_q\cdot U=(H_q-A_x)/D$ for the horizontal phase, keeping 48 even harmonics of the correction and reporting discarded constant drift. With the usual cylindrical basis the periodic inverse derivative divides horizontal complex modes of index $2k$ by $i(2k+1)$ and nonconstant vertical modes by $2ik$. This recovers the seam position up to a free height. For $n=T\times U$ get the mixed and angular second derivatives by angular differentiation. Transport the original tangential components of $Y_{xx}$ into $(T,U)$ and set
$$
 n\cdot Y_{xx}=\frac{K_g\det g+(n\cdot Y_{xq})^2}{n\cdot Y_{qq}} .
$$
At amplitude $.332$ the three measured jet differences from the analytic initial position are at most $4.45\,10^{-16},1.52\,10^{-13},1.94\,10^{-13}$ before setting the correction to zero.

Extend the corrections (indices $0,2,\ldots,168$) by $x^4$ times the quadratic endpoint Taylor polynomial after division by $x^4$. Add tensor quintic clamped splines with free planar waist shape, fixed first two waist derivatives, and only a constant height free at the cap. The terminal ansatz keeps multiples of four. The three CAP_JET words use $(x$ intervals, largest half-frequency$)$ sequences $(9,4),(17,7),(26,10)$; $(10,5),(17,8),(24,10)$; $(11,5),(18,8),(27,10)$ with curvature weights $.018,.055,.006$. Solve by damped sparse normal equations, with penalties above $3.005$ absolute principal curvature and below $.342$ weighted support ratio. The audit uses denser samples and shifted angles. Report the sampled maximum operator norm of the Gram error in an original orthonormal frame at all three orders, then finest seam and waist maxima, largest absolute curvature, smallest support ratio and location $x$ of the worst Gram error.

|word|amplitude|Gram sequence|seam|waist|curvature|support|$x$|
|---:|---:|---|---:|---:|---:|---:|---:|
|0|0.332|6.665e-16/6.679e-16/6.679e-16|4.446e-16|4.441e-16|2.910|0.6680|1.607|
|0|0.331|0.0001342/0.0001521/0.0001477|9.064e-15|0.000004714|2.919|0.6688|0.1429|
|0|0.32|0.001609/0.001810/0.001893|5.745e-15|0.0002532|3.008|0.6767|0.1429|
|0|0.28|0.006928/0.008188/0.008002|6.447e-15|0.003727|3.261|0.7045|0.7500|
|0|0.24|0.01094/0.01150/0.007948|5.694e-15|0.003040|3.289|0.7402|1.607|
|0|0.16|0.02249/0.009662/0.007506|5.139e-15|0.002646|3.304|0.8153|1.214|
|0|0.08|0.01206/0.005179/0.005937|5.842e-15|0.003055|3.352|0.8834|0.1429|
|0|0|0.007506/0.002673/0.001867|5.213e-15|0.0003429|3.018|0.9590|3.750|
|1|0|0.006794/0.001583/0.001785|5.270e-15|0.0003813|3.060|0.9520|3.731|
|1|0.08|0.006843/0.004894/0.005032|7.094e-15|0.0008416|3.092|0.8850|1.269|
|1|0.16|0.01205/0.009033/0.007741|9.386e-15|0.003031|3.086|0.8144|1.192|
|1|0.24|0.01378/0.01149/0.009096|6.600e-15|0.003735|3.142|0.7422|1.346|
|1|0.28|0.007225/0.008238/0.008037|6.355e-15|0.003857|3.401|0.7045|0.4615|
|1|0.32|0.001791/0.001843/0.001901|6.469e-15|0.0002448|2.984|0.6768|0.1538|
|1|0.331|0.0001505/0.0001544/0.0001483|8.200e-15|0.000004782|2.915|0.6688|0.1538|
|2|0|0.007539/0.001606/0.001912|5.270e-15|0.0004752|3.096|0.9518|3.759|
|2|0.16|0.01090/0.009313/0.008214|9.386e-15|0.003009|3.550|0.8155|1.207|
|2|0.28|0.007172/0.008948/0.008051|6.355e-15|0.003844|3.516|0.7047|0.7241|

The measured seam Gram error is at roundoff, which does not bound the true cap fitting error. Even the best finest terminal result is about .00178, and all three finest .16 trials exceed .007. The largest discrepancy moves into the wall. These trials fail the full metric test and do not exclude other cap data or solutions.

Run 48599404737; words in increasing order.

join.json (SHA-256):

- 0: 4a512ed18e64bd241b3dcea29c80ddc3599e65d94e752bf68f03afa30cbb32fe
- 1: 1db97f74e73c76b07211617ac851006397a287f0638f8714d2b4cfbc3aa12b22
- 2: aace4c89d6e9a3a8bbfe71a888ef2fc238691fbdf388de12749d297a6c6e452a

join.npz (SHA-256):

- 0: a0e9d60d27c79f93b1df3ccad42dca43bbfc9b58aac8a2bac44b317cd698d9df
- 1: a3824f9e258de47573fece7728ed78ee26d9b968c6caa8b022a726b7c7717212
- 2: 3f35950832c250b63387d7e6b508077f82bc0d28c9f5adaaa3734e0192e77d30
