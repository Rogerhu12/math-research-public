# The exact Miller radical on the original division fiber has canonical height up to an absolute additive constant

Let $A:y^2=x^3+225$, write $\widehat h_A$ for its canonical height attached to $[O]$, and let $h$ denote the absolute logarithmic Weil height on $\mathbf G_m$. For every $N$, every nontrivial character of $A[N]$ with label $S$, and any torsion point $U$, put
$$
       W_0=[N]U,\qquad [N]Q=Y,\qquad W=W_0+Y .
$$
Assume that $W_0,W$ avoid $O,S$. The genuine radical $\beta=s_\chi(Q+U)/s_\chi(U)$ satisfies
$$
                       |h(\beta)-\widehat h_A(Y)|\le C_A.                \tag{1}
$$
The same constant works for all algebraic $Y$, all coefficient fields, and arbitrary orders of $S,U$. At the ordinary conductors the radical is the actual ratio of two [degree-two chord Fourier sums](2026-12-13-one-moving-chord-recovers-the-exact-miller-radical-and-fixed-coordinate-derivatives-recover-arbitrarily-many-simultaneous-conductor-digits.md). No choice of an $N$-th root affects its height.

## The local distance bound

Enlarge the base once to give $A$ everywhere good reduction. This is possible since its $j$-invariant is integral: a finite extension giving good reduction at all the finitely many bad places suffices, and good reduction persists under extension. Let $\lambda_v(P)$ be the Néron function for $[O]$ in the usual canonical normalization. Use local weights $n_v=[F_v:\mathbf Q_v]/[F:\mathbf Q]$ in any further number field $F$ defining the data. Then $\sum_v n_v\lambda_v(P)=\widehat h_A(P)$. At a finite good place $\lambda_v$ vanishes outside the residue disk of $O$ and equals $-\log|t(P)|_v$ inside it for an integral formal parameter with unit linear coefficient. The sum, translation, and principal-divisor rules used below are the local height theorem, for instance in [Silverman, Canonical Heights on Abelian Varieties, §7](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf).

For $P,P-S,S\ne O$ one has
$$
 \lambda_v(P)\ge -c_v,\qquad
 \min(\lambda_v(P),\lambda_v(P-S))\le \lambda_v(S)+c_v.                \tag{2}
$$
At every finite place take $c_v=0$. If both points are in the formal group, the power series for their difference has integral coefficients and no constant term, so the depth of $S=P-(P-S)$ is at least their minimum depth. If either point is outside the formal group the minimum is zero. At infinity choose a translation-invariant metric on the compact complex torus and truncate it at $1$. The difference between $\lambda_v(P)$ and the negative logarithm of the truncated distance from $O$ is bounded. The triangle inequality bounds the distance of $S$ from $O$ by twice the larger of the distances of $P,P-S$ from $O$, with the same bound after truncation. This proves (2) with finitely many archimedean constants independent of the point and of field extensions. Write $C$ for a uniform bound on $\sum n_v c_v$.

## Removing the torsion terms

For $M_S$ of divisor $N([S]-[O])$ we have $\beta^N=M_S(W)/M_S(W_0)$. The principal-divisor identity for local heights and translation invariance up to constants give
$$
 -\log|\beta|_v
  =\lambda_v(W-S)-\lambda_v(W)-\lambda_v(W_0-S)+\lambda_v(W_0).         \tag{3}
$$
The constants drop out when the two evaluations are subtracted. For each nonzero torsion point $T$, the sum of its local heights is zero. Since $\lambda_v(T)\ge-c_v$, it follows that $\sum n_v|\lambda_v(T)|\le2C$. This applies to both $W_0,W_0-S$, including when their orders vary.

Put $a_v=\lambda_v(W-S)$, $b_v=\lambda_v(W)$. The two global sums are each $\widehat h_A(Y)$ by torsion invariance of the canonical height. Moreover (2) bounds $\sum n_v\min(a_v,b_v)$ from below by $-C$ and from above by $\widehat h_A(S)+C=C$. Therefore
$$
 \sum_v n_v |a_v-b_v|=2\widehat h_A(Y)+O_A(1).
$$
Applying (3) and the torsion bounds replaces its left side by $\sum n_v|\log|\beta|_v|$ with bounded error. The product formula identifies the latter sum with $2h(\beta)$, proving (1).

## A quadratic correction on the original rational plane

Fix independent points $P_1,P_2\in A(\mathbf Q)$ of infinite order. For a given $(N,S,U)$ use the same torsion reference in all three evaluations and assume $W_0\ne O,S$. For integers $(u,v)\ne(0,0)$ let
$$
  P=[u]P_1+[v]P_2,\qquad
  E_{u,v}=\frac{\beta(P)}{\beta(P_1)^u\beta(P_2)^v}.
$$
No translated nontorsion argument can equal $O$ or $S$. Then
$$
 E_{u,v}\in K(A[N],U)^\times,\qquad
 h(E_{u,v})=\widehat h_A(P)+O_{A,P_1,P_2}(1+|u|+|v|).                 \tag{4}
$$
Indeed over the full torsion and reference field $s_\chi$ is defined and the Galois action on $\beta(P)$ is the character of the translation of a division point of $P$. Division points can be taken additively for $uP_1+vP_2$. Changing any choice contributes only roots of unity in the base, so the three translation characters cancel for every choice. This gives the field assertion, which for this CM curve is abelian over $K$. The height of the denominator in (4) is bounded by $|u|h(\beta(P_1))+|v|h(\beta(P_2))$, uniformly by (1). The two triangle inequalities for multiplicative heights now give (4). The leading term is a positive definite quadratic form in $u,v$.

Thus on the actual rational Mordell–Weil plane the coefficient in the abelian field that compares a single division-fiber evaluation with a product of the two basic evaluations carries the full quadratic canonical height to linear error. The estimate also applies directly to the conductor-dependent numerator $Y$; its size there is governed by its own canonical height.
