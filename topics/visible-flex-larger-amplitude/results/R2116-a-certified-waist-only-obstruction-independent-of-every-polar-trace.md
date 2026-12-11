# R2116. The frozen waist trace alone excludes the bounded shoulder

**Proved.** Prescribe the continuous R2016 Fourier waist trace defined in R2112 on $x=27/16$. In the class of fixed-metric movies starting at the original balanced endpoint, at clocks 30 and 32 no exact shoulder with $\max|\kappa_i|\le3.014$ can realize that trace, for any polar boundary data. The obstruction also applies to a single shoulder having the R2028 orientation on every positive-curvature region. The allowed uniform perturbation of the incoming unit traction is at least .017 at clock 30 and .021 at clock 32.

For each clock take the 78 stored dyadic coefficients from the fine R2100 polar-zero field. Use their exact combinations $P_j(\zeta)-1$ on the full material annulus $27/16\le x\le16/5$. Then $W=0$ at the polar rim at every angle, and the entire signed load must come from the waist. For the original endpoint movie the negative elliptic orientation is forced pointwise in time, because R1972 gives the negative initial angular coefficient and $K>0$ forbids either principal curvature from crossing zero. Weak Codazzi, Gauss and the curvature ceiling give
$$
 I_{\rm waist}(W)\le\int H_{3.014}(K,\operatorname{sym}\nabla W)\,dA .
$$
The left integral uses the exact affine endpoint tensors and the full real trigonometric interpolant of the R2016 increment, including the Nyquist mode. The right bound uses the same continuous signed support verification as R2112, evaluated for these new fields.

| Clock | Incoming load lower | First range upper | Second range upper | Third range upper | Fourth range upper | Total support upper | Strict gap lower |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 30 | .58640 | .917125 | .183334 | −.192489 | −.379924 | .52805 | .05835 |
| 32 | .65080 | .976945 | .197071 | −.201112 | −.397293 | .57562 | .07518 |

The four radial ranges have boundaries $1080,1322,1564,1806,2048$ in units of $1/640$. Each directed integral uses 4096 closed angular intervals and radial width $1/5120$. The two incoming enclosures use 65,536 angular intervals, with modes through 96 evaluated and the higher coefficient sum bounded as in R2112. The R2108 weight bounds give $.017(3.315067)<.05835$ and $.021(3.552747)<.07518$. Thus even the displayed nonzero perturbations of the unit traction leave a strict contradiction. This proof uses no polar solution, no conormal approximation and no assumption that the incoming trace equals an exact Cauchy evolution from $x=0$.

[Run 48897415594](https://github.com/Rogerhu12/math-research-public/actions/runs/48897415594) used [workflow d4a44258263d0e5ce6462d3bcce75c59822173b6](https://github.com/Rogerhu12/math-research-public/blob/d4a44258263d0e5ce6462d3bcce75c59822173b6/.github/workflows/larger-6b811939-osc-frozen-metric.yml). The input field archive is R2100 artifact 16581375347. The incoming source is R2016 artifact 16566560870 and the two trace outputs are the region $-1$ jobs of this same run.
