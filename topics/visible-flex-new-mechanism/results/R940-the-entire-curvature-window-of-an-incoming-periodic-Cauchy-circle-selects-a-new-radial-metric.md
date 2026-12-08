# The signed curvature interval of the complete Cauchy circle

Write the prescribed material metric as $dl^2+J(l)^2ds^2$. In the inward orthonormal frame let $k,m,n$ be the angular, mixed and meridional coefficients of the second fundamental form. Suppose $k>0$, set $p=1/k$, $q=m/k$, and write $K=-J''/J$. The Gauss equation gives
$$
 S=\begin{pmatrix}1/p&q/p\\q/p&Kp+q^2/p\end{pmatrix}.
$$
If $p>r$, fixing the incoming pair $(p,q)$ permits exactly the following scalar values of $K$ under both principal-curvature bounds $-I/r\preceq S\preceq I/r$,
$$
 -\frac1{rp}-\frac{q^2}{p(p+r)}
 \ \le K\le\
 \frac1{rp}-\frac{q^2}{p(p-r)} .
$$
Each inequality is the Schur complement of the positive angular entry in one of $I/r\pm S$. At $p=r$ both inequalities require $q=0$ and $|K|\le1/r^2$. For $p<r$ the angular coefficient already exceeds $1/r$. The admissible scalar interval on a complete latitude is obtained by taking the supremum of the lower endpoints and the infimum of the upper endpoints. A global radial curvature profile must satisfy these intervals on the shape fields it actually induces at all latitudes. Applying an interval computed at one latitude to a later physical circle would require control of the intervening Cauchy evolution.

## A uniform window at the actual end of the negative shoulder

In the [true periodic shoulder](R940-two-long-periodic-common-metric-saddle-shoulders-have-reach-0944-and-a-sharp-necessary-diameter-test-for-the-closed-carrier.md) the two positive characteristic variables lie in $[a,Z]$, where $a=(1+.16(10/13)^5)^{-1}$ and $Z=300J/\sqrt{1-300^2J'^2}$. At $b=.43$, $d=.12b$, $p$ is their average, and $q/d$ is their signed half-difference. Hence $q^2\le d^2(p-a)(Z-p)$. If $a>r$ and $rZd^2\le1$, the whole intersection contains $[-1/(rZ),1/(rZ)]$. In fact $q^2\le(p-r)(Z-p)/(rZ)$, which implies the upper endpoint is at least $1/(rZ)$. The lower endpoint is at most $-1/(rZ)$ since $p\le Z$. This guarantee uses the correlation between $p$ and $q$. The hypothetical pair $(Z,0)$ reaches both endpoints of the guaranteed interval.

Here $J(b)\le(1-.0144b^4/12)^{-1}<1.000042$ and $0<J'(b)\le .0144 b^3J(b)/3<.000382$, by twice integrating $J''=.0144l^2J$ and using monotonicity. Thus $Z<303$. At $r=.941$ the complete known boundary admits every $|K|\le.00350$ in this pointwise algebraic test. A $C^2$ metric extending the prescribed shoulder has the exact initial value $K(b)=-(.12b)^2$ and changes continuously. This endpoint window by itself provides no positive-width continuation estimate.

## Actual continuation of the independently tested 21-control metric

The [first complete shoulder target](R940-one-new-complete-radial-sphere-metric-retains-the-entire-genuine-negative-shoulder-through-the-circular-wavefront.md) has positive global integral margins for every waist arc. We restored the saved complete periodic Cauchy data at $b$ and advanced only the new exterior, up to the first large computed principal curvature. The logarithmic offset from the shoulder end is $z=-\tfrac12\log u$. At the seam every method gives $\max|\kappa|=1.04305$ to the displayed precision. The first prescribed zero of $K$ is at $z=.20227393394$.

| Angular coordinate | Source nodes | Evaluation nodes | First sampled $|\kappa|>1/.935$ at $z$ | First sampled $|\kappa|>8$ at $z$ |
|---|---:|---:|---:|---:|
| Material arclength | 2,048 | 2,048 | .04347646 | .04890291 |
| Material arclength | 4,096 | 4,096 | .04342764 | .04890638 |
| Turning mass | 2,048 | 8,192 | .04364040 | .04904040 |
| Turning mass | 4,096 | 16,384 | .04364040 | .04899681 |

The two material-arclength runs locate the final sampled extremum at the same arclength $14.92598786$. The two mass runs accumulate material-period errors $.52440$ and $.17608$. The original two angular derivative diagnostics were $.07315$ and $.03682$. These finite fields give a reason to redesign the outgoing curvature; they do not certify an exact focal crossing for every $C^2$ embedding. The complete physical fields, both material maps, and partially advanced states were saved. Source `d3e7c19bd17ae8eddbc0636ee15b3497521784bd`, blob `22b98a90bc14d0d0d3eb55e68e59e383686703f1`, trigger `0fb808d03973f2828b9a8d9fbc26f7a7ff90c413`, run `48112280658`, job `147640267561`, artifact `16191053472` (4,154,161 bytes, SHA-256 `362bd2f47f9bc63f437bb903feeb4dbe65ae7062e4a746bf318d03d06706a542`).

The subsequent inverse problem uses one radial control for the entire periodic circle. In the same logarithmic coordinate put $L=\log J$, so $L_{zz}=-R^2e^{2L}K$. A piecewise linear $L_{zz}$ determines one $C^2$ metric by two integrations. Once the control interval is complete a quintic Hermite adjustment can restore the original polar metric while matching all three radial jets at both ends. This constructs a global metric candidate. Its realized shoulder, the thickness of the new outer Cauchy field, the realization of its polar disk, and the radius of the entire closed surface require their own checks.
