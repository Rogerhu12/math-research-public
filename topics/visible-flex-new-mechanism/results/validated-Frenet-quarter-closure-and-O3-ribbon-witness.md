# A validated nearby closed Frenet ribbon specified by piecewise-cubic curvature

The exact input consists of an integer $N$ divisible by 25, shared dyadic knot values and knot slopes for four real functions on $[0,1]$, a positive dyadic quarter arclength $h$, and the plateau width $14/25$. Each function is the cubic Hermite interpolant on the rational mesh $i/N$. The first function is a reference signed curvature, and the other three are possible curvature corrections. All four are constant on the plateau, with the correction functions zero there; slopes at both ends vanish. The official sampled profile selects these exact data. It is not assumed to solve the closing equations. The saved binary arrays specify the new functions exactly.

## Two scalar periods and their rigorous correction

On one quarter solve the Frenet system with constant signed torsion one, normalized coordinate $x=s/h$, initial position zero and initial frame $T,N,B$ the three Cartesian coordinate vectors. For the homogeneous matrix $M=(T,N,B,\gamma;0,0,0,1)$, this is $M'=hM A(\kappa)$, where the nonzero columns of the upper-left block are $(0,\kappa,0)^T,(-\kappa,0,1)^T,(0,-1,0)^T$ and the translational column is $(1,0,0)^T$. Given the terminal position $p$ and unit normal $n$, require $e_2\cdot n=0$, $p\cdot(e_2\times n)=0$. The endpoint normal axes $\mathbb R e_2$ and $p+\mathbb R n$ are then perpendicular and coplanar, hence intersect.

Let $A_0,A_1$ be the spatial half turns about these normal axes. The next quarter is $A_1\gamma(h-s)$, and the second half of the curve is $A_1A_0$ applied to the first half. The product of half turns about perpendicular intersecting axes has order two. At an endpoint the tangent and binormal reverse under the half turn, exactly as under reversal of the arclength coordinate, while the normal is fixed. The reflected curvature extends evenly and is $C^1$, so Frenet uniqueness across each join gives a genuine periodically closed curve with its full frame. The signed frame remains well defined at any zero of the signed curvature through the differential system. The constant-curvature plateau gives the stated rigid helical corridor.

Within a normalized polynomial interval $0\le t\le1$, write the scaled matrix $J(t)=\sum_{j=0}^3t^j J_j$. For the transition $X'=XJ,\ X(0)=I$, Taylor coefficients satisfy
$$
 X_{k+1}=\frac1{k+1}\sum_{j=0}^{\min(k,3)}X_{k-j}J_j .
$$
A parameter derivative satisfies the differentiated recurrence with $X_{k-j}(J_j)_{,v}$ added. Point and sensitivities are the first block row of one triangular linear system. On $|t|\le R=6$, a common induced norm bound on its polynomial coefficient is
$$
 M_R=\sum_{j=0}^3R^j\left(\sum_{a,b}|(J_j)_{ab}|+
                  \sum_v\sum_{a,b}|((J_j)_{,v})_{ab}|\right).
$$
The initial extended fundamental matrix has norm one. Picard iteration along radial segments gives a bound $\exp(RM_R)$ on that complex disk. Cauchy's coefficient bound therefore encloses the error of truncation after order $m$, at any real $0\le t\le1$, componentwise by
$$
 \exp(RM_R)\frac{R^{-(m+1)}}{1-R^{-1}} .
$$
All knot values, polynomial construction, products, derivatives, terminal periods and the remainder bound use real ball arithmetic. Floating linear algebra chooses a pair of controls, a center $v$ and an approximate inverse $C$; the resulting binary approximations are treated as exact dyadic choices in the verification. For a parameter box $X$, compute
$$
 \mathcal K=v-C f(v)+(I-C Df(X))(X-v).
$$
If $\mathcal K$ lies strictly inside $X$ and the interval norm of $I-C Df(X)$ is less than one, the mean value theorem and contraction mapping give a unique root in $X$, contained in $\mathcal K$. A parameter prediction or nominal frame residual alone never activates the certificate.

## True material witness and band injectivity

For the actual enclosed closed solution, take $F(s,u)=\gamma(s)+uB(s)$, $|u|\le3/200$. Then $F_s=T-uN,\ F_u=B$, giving exactly $g=(1+u^2)ds^2+du^2$. The unit normal $(N+uT)/\sqrt{1+u^2}$ is the chosen sign. The material phase is fixed as a dyadic physical arclength $H$, and all source and shifted label coordinates within a quarter are rational $4j/320$ and $4j/320+H/h$. Independent interval evaluation of all their true frames includes the actual corrected parameters.

For each determinant branch of $O(3)$, a finite probability on labels bounds the uniform material distance below by its optimal weighted RMS rigid-registration error. After centering and optionally reflecting the first Cartesian coordinate of the source, form $S=\sum w_i (x_i-\bar x)(y_i-\bar y)^T$, and $E=\sum w_i(|x_i-\bar x|^2+|y_i-\bar y|^2)$. Let $z=(S_{23}-S_{32},S_{31}-S_{13},S_{12}-S_{21})$, and
$$
 Q=\begin{pmatrix}\operatorname{tr}S&z^T\\z&S+S^T-(\operatorname{tr}S)I\end{pmatrix}.
$$
Expansion of the unit-quaternion formula for rotation shows that the maximum weighted cross term is the largest eigenvalue of $Q$. Therefore strict interval positive definiteness of $(E-L^2)I/2-Q$ proves that every rigid alignment in this branch has RMS error exceeding $L$. The script verifies this by interval $LDL^T$ pivots. The minimum of the two independently certified branch bounds applies under full orthogonal alignment and translation. An inconclusive positive-definiteness test does not constitute an upper bound.

A separate check verifies that the entire ribbon is embedded. Let $K$ bound $|\kappa|$, $w=3/200$, and take $a=1/8$. For $0<d\le a$, the projection of $\gamma(s+d)-\gamma(s)$ on $T(s)$ is at least $d(1-K^2a^2/6)$, since $T(s)\cdot T(s+v)\ge1-K^2v^2/2$. The possible opposite transverse corrections $u B(s)-u'B(s+d)$ have tangential projection of magnitude at most $wd$, because $|B'|=1$. The positive local margin excludes coincident band points. For larger circular arclength separations, approximate both arguments by their nearest nodes of an exact $m$-point uniform arclength grid with spacing $D_s=4h/m$. The two selected nodes have circular separation at least $a-D_s$. If all such interval-enclosed chords exceed $2w+D_s$, the actual two core points are separated by more than $2w$. Equal arclength and different transverse labels give distinct points directly. Regularity of the immersion follows from the exact metric.

Optional checks can retain one of the explicit finite skin's auxiliary weighted centers and evaluate its one-sided contact inequality at a rational label of this genuine band. A strictly negative upper endpoint certifies incompatibility of that fixed center/weight with the prescribed jet at that label. A positive pointwise reading does not certify all continuous labels. No closed carrier, reach comparison across the entire continuous band or full closed-surface material flow follows automatically from the closed one-dimensional core.

The ball and matrix operations use Python-FLINT 0.8.0 and Arb. The release and implementation are available from the official project.

https://pypi.org/project/python-flint/0.8.0/

https://github.com/flintlib/python-flint/tree/0.8.0


## Actual directed return on 2026-12-02

The public run [46918772533, job 143594043439](https://github.com/Rogerhu12/math-research-public/actions/runs/46918772533/job/143594043439) returned the required strict inequalities. The exact quarter length is $6954530356246491/4503599627370496$. The 200-piece shared Hermite specification has SHA256 2e45ef2cb0f618e8687ef64b8564db770aafea385fed7637030f722f5182aab8. With correction columns 0 and 1, the directed Krawczyk image lies strictly in the radius-$2\cdot10^{-12}$ box centered at the exact binary64 values $(-1.4456315594080484\cdot10^{-8},-1.0624811958192807\cdot10^{-7})$. The derivative contraction bound is less than $2.787313\cdot10^{-10}$. All hypotheses of the preceding closure construction therefore hold for a genuine root in that box.

At phase $2318176785415497/2251799813685248$, the complete two-branch $O(3)$ argument yields material displacement at least $2827742269/4294967296$; the other branch has the larger lower bound $6037823071/8589934592$. The whole ribbon $|u|\le3/200$ is embedded: the directed local projection margin exceeds $.9578579$, and all distant labels satisfy squared centerline separation greater than $.0132660$, above the enclosing-grid threshold $.0024308$. This establishes a true closed centerline and embedded open-width periodic material ribbon. It does not close its transverse boundary or assert a common-metric motion of a closed carrier.

For the four auxiliary sites numbered 840 through 843 in the separately certified finite skin, directed evaluation at actual ribbon labels gives strictly negative contact slacks, with upper bounds below $-2.3792\cdot10^{-5}$. Thus the unchanged finite completion does not satisfy the continuous contact hypothesis. This is a strict counterexample to that particular transfer; it does not invalidate the finite skin certificate or rule out a completion with revised weights. The exact labels, intervals and accepted root are preserved in [the compact actual state](../computations/true-frenet-and-field-returns-20261202.json). The receipt and exact scope of subsequent all-label tests are in [the actual-return note](../notes/2026-12-02-actual-true-frenet-and-field-restoration.md).
