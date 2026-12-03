# Common material metrics on noncircular radius leaves of the Green sphere

Use the exact [complete Green reconstruction](one-mirror-Green-solve-measures-the-whole-squared-radius-position-and-removes-the-conformal-kernel.md). In a material collar let \(g=dt^2+p(t)^2du^2\), \(p>0\), and choose any \(C^1\) positive radius \(R(t,u)\) with \(|dR|_g<1\). Suppose the single position \(X=R\omega\) has \(\omega^*\sigma=C h\), \(C=e^{2q}>0\), \(h=(g-dR^2)/R^2\). The following compares metrics on identical material coordinates. It also applies with an arbitrary positive continuous factor \(C\) whenever this pullback identity holds.

Fix one regular latitude, identify its tangent frames by \((\partial_t,p^{-1}\partial_u)\), and write
\[
 v=(R_t,R_u/p)^T,\qquad S=I-vv^T,\qquad A=I+(C-1)S .
\]
Here \(A\) represents the actual metric \(X^*e\). Translations of \(u\) pull these components back by evaluation at the shifted label.

**Exact comparison.** If \(R\) is nonconstant along this latitude, the pulled-back metrics for an interval of phases of positive length can all agree with one material tensor only if \(C=1\) everywhere on this latitude. Conversely \(C=1\) there gives \(A=I\). Thus choosing a new comparison tensor at the same material points does not remove the condition \(q=0\) on such a leaf.

Indeed exact equality for the phase interval makes \(A\) locally constant in \(u\), hence constant around the full circle. If \(A=I\) at any point, \(S>0\) gives the assertion everywhere. Otherwise \(C-1\) never vanishes and \(S=(A-I)/(C-1)\) lies on a single fixed matrix line. Since \(S>0\) and \(\lambda_{\max}(S)=1\), all these matrices are identical. Consequently \(vv^T\) is a fixed matrix. Its zero value would give \(R_u=0\) everywhere. For a nonzero value it has precisely two opposite vector square roots, so continuity forces \(v\) constant. The periodic function \(R\) cannot have a nonzero constant angular derivative. Both possibilities contradict the assumed variation of \(R\).

**Quantitative comparison.** Use the Frobenius inner product on real symmetric matrices and normalize \(\widehat S=S/\|S\|_F\). Nonconstant \(R\) implies the existence of two points \(u_1,u_2\) with an angle \(\theta=\arccos\langle\widehat S(u_1),\widehat S(u_2)\rangle_F>0\), by the same square-root argument. The inner products are positive because the matrices are positive definite. Then
\[
 \sup_u |C(u)-1|\,\sin(\theta/2)
 \le \sup_{u\ne u'}\|A(u)-A(u')\|_F .
\]
For any \(u\), at least one of the projective angles from \(\widehat S(u)\) to the two witness lines is at least \(\theta/2\), by the triangle inequality on real projective space. Orthogonal projection perpendicular to the chosen witness line gives
\[
 \|A(u)-A(u_i)\|_F\ \ge\
 |C(u)-1|\,\|S(u)\|_F \sin\big(\angle(S(u),S(u_i))\big).
\]
The largest eigenvalue of \(S\) is one. This proves the bound and gives a finite witness when \(u\), \(u_i\), their first radius derivatives and the factors at the chosen points are enclosed. In particular any constant comparison tensor on the leaf has worst additive Frobenius error at least one half of the left side.

The comparison tensor for a short phase interval may itself depend on the starting label. Let \(P\) be an angular period of \(A\), \(H>0\) the available continuously filled phase length, and \(n=\lceil P/(2H)\rceil\). If \((1-\epsilon)B(u)\preceq A(u+s)\preceq(1+\epsilon)B(u)\) for every \(0\le s\le H\), \(0\le\epsilon<1\), put \(M_A=\sup_u\|A(u)\|_{\rm op}\). Two labels at circular distance at most \(H\) can both be read from one starting label, possibly in reverse order and modulo \(P\). Their difference has operator norm at most \(2\epsilon M_A/(1-\epsilon)\), from the two Loewner inequalities and \(\|B(u)\|_{\rm op}\le M_A/(1-\epsilon)\). Split a shortest arc between arbitrary labels into at most \(n\) such pairs. In dimension two,
\[
 \sup |C-1|\sin(\theta/2)
 \ \le\ \frac{2\sqrt2\,n\,\epsilon}{1-\epsilon}M_A .
\]
On a half-turn symmetric input with \(P=\pi\) and phases of length \(\pi/2\), one may use \(n=1\). No trial over reference tensors or pairwise time grid is needed for this lower test. Numerically inferred derivatives and factors give numerical readings; the approximate conjugate of a discrete Green solve also has to pay its measured pullback error.

If \(R\) is constant on every latitude of an open annulus, then \(R=R(t)\) there and the phase criterion is instead angle-independence of \(C\), seen directly from \(A_{uu}=C\) in the orthonormal frame. The theorem concerns the stated coordinate translations and the uncorrected Green position. A different material action, an independently reparametrized surface or a physical correction on a donor collar must be evaluated on its own pullback tensor. It gives no existence, reach, or material-amplitude certificate by itself.
