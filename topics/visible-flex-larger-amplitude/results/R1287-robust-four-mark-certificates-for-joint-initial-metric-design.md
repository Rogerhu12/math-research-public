# R1287. Robust four-mark certificates permit a small joint initial-metric design

**Proved conditional geometric certificate; no new movie or full-metric numerical success is asserted.** R1286 supplies a quantitative image certificate for a particular initial metric. This result allows the actual initial embedding and the one fixed target metric to vary in explicit, independently checkable neighborhoods. It uses the complete ten-wave material torus throughout. The newly prepared Laurent-section input still fixes its initial surface exactly; this result does not change that input or any earlier scientific run.

Let
$$
 C(q)=(\cos q,\sin q,\epsilon\sin(10q)),\qquad
 \epsilon=1/200,\quad \rho=2/5,\quad
 (q,v)\in M=(\mathbb R/2\pi\mathbb Z)^2 .
$$
Let $U,V$ be the periodic parallel normal frame in R1286 and put
$$
 X(q,v)=C(q)+\rho(U(q)\cos v+V(q)\sin v),\qquad g_*=X^*e .
\tag{1}
$$
The initial arclength $s_*(q)$ and its period $L_*$ are those of this ten-wave curve. In particular the two marked stations are $q=0,\pi$, equivalently $s_*=0,L_*/2$. No arclength coordinate belonging to the two-wave comparison or to a subsequently designed center curve is substituted for this fixed material coordinate.

Suppose that a connected closed $C^2$ embedded movie $F_t:M\to\mathbb R^3$, continuous in the strong $C^2$ topology for $0\le t\le1$, and a single fixed positive definite tensor $G$ on this same $M$ actually satisfy all the following inequalities:
$$
 (1-2\cdot10^{-5})g_*\le G\le(1+2\cdot10^{-5})g_*,
\qquad
 (1-10^{-6})G\le I_t=F_t^*e\le(1+10^{-6})G
\quad\text{for every }t,
\tag{2}
$$
$$
 \sup_{p\in M}|F_0(p)-X(p)|\le4\cdot10^{-5}.
\tag{3}
$$
Label the four material points by $\sigma,\delta\in\{-1,1\}$: $\sigma=1$ means $q=0$ and $\sigma=-1$ means $q=\pi$; $\delta=1$ means $v=0$ and $\delta=-1$ means $v=\pi$. Write these fixed points as $p_{\sigma\delta}$. Require
$$
 \left|F_1(p_{\sigma\delta})-
 Q_{\sigma\delta}\right|\le4\cdot10^{-5},\qquad
 Q_{\sigma\delta}=\sigma(73/100)e_x+\delta(2/5)e_z+\epsilon e_z,
\tag{4}
$$
and $\operatorname{reach}(F_1(M))\ge3/10$. Then, with the actual initial diameter $D_0=\operatorname{diam}F_0(M)$, one has
$$
 D_0<2.800105,\qquad
 \inf_{A\in E(3)}\sup_{p\in M}|F_1(p)-A F_0(p)|
 \ge\sqrt{0.3929}-8\cdot10^{-5}>0.626>0.2D_0,
\tag{5}
$$
and
$$
 \inf_{A\in E(3)}d_H(F_1(M),A F_0(M))\ge6\cdot10^{-5}>0 .
\tag{6}
$$
All orthogonal parts of $E(3)$ are allowed, including reflections. If the assumed reach bound $3/10$ holds for every $t$, it is larger than $0.1D_0$, so the complete thickness requirement also follows. The material and image discrepancies defined by maximizing over the movie are at least their terminal values in (5) and (6).

## 1. The image lemma has an explicit metric-error margin

We first strengthen the numerical hypothesis of R1286, without changing its geometry or its conclusion. For the ten-wave surface (1), let $Y:M\to\mathbb R^3$ be a $C^2$ embedding with reach at least $3/10$. Suppose
$$
 (1-3\cdot10^{-5})g_*\le I_Y\le(1+3\cdot10^{-5})g_*.
\tag{7}
$$
If the distance between the world midpoints of the two pairs
$(Y(p_{+,+}),Y(p_{+,-}))$ and
$(Y(p_{-,+}),Y(p_{-,-}))$ is at most $7/4$, then, for every $A\in E(3)$,
$$
 \sup_{p\in M}\operatorname{dist}(Y(p),A X(M))>10^{-4}.
\tag{8}
$$

Here is the precise constant substitution in the already proved R1286 argument. That proof uses the complete metric error only when converting the nearest-point projection to its metric bounds (equation (5) there). Its geometric normal-angle estimate uses the two reach bounds and a hypothesized one-sided distance $d=10^{-4}$; it gives $|u\cdot n_*|<0.055$ by a whole surface geodesic of length $0.01$. The projection is a proper local diffeomorphism. Ordering its disjoint normal-height sheets and using connectedness gives one sheet, hence a material diffeomorphism $\Psi$.

With (7), its upper metric factor is bounded by
$$
 \frac{1.00003}{(1-1/3000)^2}<1.0007 .
\tag{9}
$$
For example, multiplication by $9\,000\,000$ reduces the needed comparison to
$9\,000\,270<1.0007\cdot8\,994\,001=9\,000\,296.8007$.
Its lower factor is bounded below by
$$
 \frac{0.99997(1-0.055^2)}{(1+1/3000)^2}>0.996 .
\tag{10}
$$
The numerator in (10) is $0.99694509075$, whereas
$0.996(3001/3000)^2<0.996665$. Thus the same complete estimate as R1286 holds:
$$
 0.996g_*\le\Psi^*g_*\le1.0007g_*.
\tag{11}
$$
The dimension-two area dilation obeys these same bounds.

For clarity, every remaining use in R1286 is unchanged: the complete meridian has zero longitudinal winding and angular degree $\eta=\pm1$; its total longitudinal variation is $<0.143$; the angular error between its two marked half-circle points is $<0.00111$. The exact lifted area primitive
$$
 \alpha=\rho S\,dZ+\rho^2(k_1(S)\sin Z-k_2(S)\cos Z)\,dS
$$
has $d\alpha=\rho H(S,Z)dS\wedge dZ$. The two boundary estimates and the area of the whole half-annulus give
$\big||S_1-S_0|-L_*/2\big|<0.321$.
The centers therefore have horizontal separation $>1.974$; each true pair midpoint is within $0.105$ of its respective center. The pair-midpoint distance is consequently $>1.764>7/4$, a contradiction. The ten-wave bounds $0.539<H<1.461$, $L_*<6.292$, the periodic material frame, the initial reach and all orientation and lift choices were already proved for this exact input in R1286. They are not inferred from the new tensor $G$. Equations (9)--(11) are the only changed constants. This proves (8).

## 2. Compose the actual fixed-metric inequalities

Quadratic-form inequalities are transitive under multiplication by positive scalars. The two inequalities in (2) imply, pointwise and at every time,
$$
 (1-10^{-6})(1-2\cdot10^{-5})g_*
 \le I_t\le
 (1+10^{-6})(1+2\cdot10^{-5})g_*.
$$
The upper excess is
$2.100002\cdot10^{-5}<3\cdot10^{-5}$;
the lower deficit is
$2.099998\cdot10^{-5}<3\cdot10^{-5}$.
Thus (7) holds for the actual terminal $Y=F_1$. No assumption that $G=I_0$ is needed; both $G$ and $I_0$ are defined on the same fixed material domain. In particular this argument also applies when $G=I_0$ and that tensor has the stated closeness to $g_*$.

The two target midpoints in (4) are
$+(73/100)e_x+\epsilon e_z$ and
$-(73/100)e_x+\epsilon e_z$.
The error of either actual midpoint is at most $4\cdot10^{-5}$ by the triangle inequality. Their distance is therefore at most
$$
 1.46+8\cdot10^{-5}=1.46008<7/4.
\tag{12}
$$
The strengthened image lemma applies.

## 3. The image gap is relative to the actual initial image

By (3), $d_H(F_0(M),X(M))\le4\cdot10^{-5}$: the same material point supplies the comparison in both directions. Fix any $A\in E(3)$. If
$d_H(F_1(M),A F_0(M))\le6\cdot10^{-5}$,
then for every $y\in F_1(M)$ there is a closest point $z\in A F_0(M)$, since that image is compact. The corresponding point of $A X(M)$ is within $4\cdot10^{-5}$ of $z$. Consequently
$$
 \sup_{y\in F_1(M)}\operatorname{dist}(y,A X(M))
 \le6\cdot10^{-5}+4\cdot10^{-5}=10^{-4}.
$$
This contradicts (8). Hence the Hausdorff distance exceeds $6\cdot10^{-5}$ for each individual placement. Infimizing gives the non-strict positive bound (6). This step pays explicitly for the change of the initial image; it does not identify $F_0$ with $X$ or compare two unrelated reference surfaces.

## 4. Four perturbed material marks and the actual diameter

At the four fixed labels, the exact baseline points are
$$
 P_{\sigma\delta}=X(p_{\sigma\delta})
 =\sigma(1-\delta\rho)e_x.
\tag{13}
$$
The parallel-frame phase in (1) is zero at $q=0,\pi$, and the center height there is zero, which verifies (13) directly. For any orthogonal matrix $R$ and translation $b$, the root-mean-square error of matching $P_{\sigma\delta}$ to $Q_{\sigma\delta}$ is at least $\sqrt{0.3929}$.

To see this without imposing an orientation, average over all four signs. Their means are $\overline P=0$ and $\overline Q=\epsilon e_z$. The optimal translation for the sum of squares is therefore $b=\epsilon e_z$. The mean squared norms are $1+\rho^2$ and $(73/100)^2+\rho^2$. The only nonzero cross term is
$$
 \frac14\sum_{\sigma,\delta}
 (Q_{\sigma\delta}-\overline Q)\cdot R P_{\sigma\delta}
 =(73/100)e_x\cdot R e_x\le73/100 .
$$
It follows that the mean squared discrepancy is at least
$$
 1+(73/100)^2+2\rho^2-2(73/100)
 =(27/100)^2+2(2/5)^2=0.3929 .
\tag{14}
$$
A maximum over these four material points is at least its root-mean-square. For any Euclidean isometry $A$, its actual error at a marked point is at least the reference error there minus $8\cdot10^{-5}$, by (3), (4) and preservation of distances by $A$. Taking the maximum, then the infimum over $A$, proves the first lower bound in (5). Since $0.62608^2<0.3929$, this lower bound exceeds $0.626$.

Every center point in (1) has norm at most $\sqrt{1+\epsilon^2}$ and the tube displacement has norm $\rho$. Therefore
$$
 \operatorname{diam}X(M)
 \le2\sqrt{1+\epsilon^2}+2\rho
 <2.800025 .
$$
The two endpoint errors from (3) give $D_0<2.800105$. In particular
$0.2D_0<0.560021<0.626$ and $0.1D_0<0.280011<0.30$.
These estimates concern the diameter of the entire actual initial image, not the four labels alone.

## 5. Exact scope for a subsequent joint design

The independent quantities that a candidate must supply are the actual $C^2$ movie, the one fixed tensor $G$, the full-domain inequalities (2), the material initial-position bound (3), the four terminal inequalities (4), and the applicable terminal or whole-time reach bound. With these hypotheses, the conclusions above hold on the complete continuous surfaces. A change of material coordinate is harmless only if it is applied consistently to every tensor, map and marked point in this statement; optimizing or re-registering them separately does not meet its hypotheses.

This certificate allows a small genuine joint initial-metric choice. It does not construct such a choice or give a nontrivial isometric branch at $g_*$. It does not transfer the baseline's excess positive total Gaussian curvature to an arbitrary nearby $G$ or $F_0$: the stated pointwise metric and position bounds alone provide no such curvature control. It also supplies no common-metric refinement, error floor or strong-$C^2$ continuation. Those remain separate obligations of an actual scientific input. In particular the fixed-initial-surface Laurent preparation and Run164 retain their own distinct contracts and parameters.

Dependencies: [R1285](R1285-a-closed-inner-loop-thickness-obstruction-and-a-revised-thick-torus-with-four-controlled-material-marks.md) for the revised four-target geometry; [R1286](R1286-four-material-marks-certify-a-quantitative-image-gap-on-the-thick-sinusoidal-torus.md) for the proved global meridian, area and normal-projection image argument. The only extension of that image proof is the explicit relaxed-metric calculation in Section 1, and the remaining stability bounds are proved above.
