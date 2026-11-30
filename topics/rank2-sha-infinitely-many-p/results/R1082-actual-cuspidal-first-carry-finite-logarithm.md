# The actual first coefficient of the cuspidal torus matrix coefficient is the finite logarithm

**会话核验：2026-11-30。** 接续 [真实整旧新投影及全首项](R1082-integral-old-new-projector-first-carry.md)。以下恒等是原 cuspidal 矩阵系数的首项，逐一适用于全部原 CM/tame/Hecke 标；最后的全局有号和非零仍是未付门。

Work at a research prime \(p\ge11\), \(p\equiv3\bmod4\). Put \(m=p+1\), \(G=\mathrm{PGL}_2(\mathbf F_p)\), and let \(T=\mathbf F_{p^2}^\times/\mathbf F_p^\times\) be the actual nonsplit torus with its specified embedding. The physical cuspidal representation \(\tau\) is the one attached to \([u]^{1-p}\) or its conjugate. Let \(e_T\) be the integral torus average. In the original three-shell proof
\[
 K(g)=\operatorname{Tr}(\tau(g)e_T),\qquad
 C(g)=\frac{K(g)-1}{p}\pmod p .
\]
The torus character field is unramified at the physical place, and \(K(g)\in\mathbf Z_p\). We give an exact formula for every entry, then apply it to the full packet. We use the finite logarithm
\[
 \mathcal L_1(x)=\sum_{k=1}^{p-1}x^k/k\quad\text{in }\mathbf F_p .
\]

## A normalized integral polynomial cocycle

Write \(V_j=\operatorname{Sym}^j(\mathbf F_p^2)\). Reduzzi, Proposition 4.1 and Theorem 4.2, applied with \(q=p,k=2\) and twisted by the inverse determinant, supplies a lattice in the dual physical type whose reduction is
\[
 Q=(\det^{-1}V_m)/(\det^{-1}\mathscr D V_2),\qquad
 \mathscr D=X^p\partial_X+Y^p\partial_Y,\qquad
 0\longrightarrow\mathbf F_p\theta\longrightarrow Q
 \longrightarrow W=\det V_{p-3}\longrightarrow0 .
\]
Here \(\theta=X^pY-XY^p\) is invariant in this twist. The three-dimensional subspace being divided out is spanned by \(X^m,X^pY+XY^p,Y^m\). The multiplicative cuspidal parameter in Reduzzi before the twist is the square of the fundamental character; the determinant twist contributes exponent \(-(p+1)\), giving precisely \(1-p\). The extension is nonsplit already on \(\mathrm{SL}_2\) (his Proposition 3.14). A lattice may be chosen here since \(K\) itself is a characteristic-zero trace and independent of the lattice.

For \(s\in\mathbf F_{p^2}\setminus\mathbf F_p\) fixed by \(T\) projectively, with conjugate \(\bar s=s^p\), put
\[
 L_s(P)=\frac{P(s,1)-P(\bar s,1)}{2(\bar s-s)}.
\]
This kills all three discarded polynomials, and \(L_s(\theta)=1\). On row variables use \(\rho(g)P(X,Y)=(\det g)^{-1}P((X,Y)g)\). The factor \(N(cs+d)\) in the degree-\(m\) homogeneous value cancels the determinant and the transformed endpoint difference, so \(L_s(\rho(g)P)=L_{g\cdot s}(P)\) in compatible fractional coordinates. Thus \(L_s\) is exactly the normalized invariant vector of \(Q^\vee\). The other factor \(W\) has no \(T\)-invariants: the exponents on \(\mathbf F_{p^2}^\times\) are \((p-1)(j+2)\) up to inversion, \(0\le j\le p-3\). In particular \(Q^T=Q^G=\mathbf F_p\theta\).

Choose a \(T\)-eigenbasis in unramified integral coordinates, and lift its fixed points \(s,\bar s\) compatibly. With \(s_0\) the chosen lift and \(\bar s_0\) its conjugate define
\[
 E_s=\frac{(X-\bar s_0Y)^m-(X-s_0Y)^m}{s_0-\bar s_0}.
\]
It reduces to \(\theta\). The lifts of torus elements diagonal in these coordinates with their conjugate Teichmüller eigenvalues fix \(E_s\) exactly under \(\rho\), since either eigenvalue to the power \(p+1\) equals their determinant. For any representative of \(g\), choose a lift \(G_0\) whose determinant is exactly the Teichmüller lift of its residual determinant. Define
\[
 B(g)=\frac{\rho(G_0)E_s-E_s}{p}\bmod(\,p,\mathscr D V_2\,)\quad\in Q .
\]
For the ambiguity \(1+pA\), \(A=\left(\begin{smallmatrix}a&c\\b&d\end{smallmatrix}\right)\), the divided change of \(\theta\) under the indicated row action is
\(cX^m-aX^pY+dXY^p-bY^m\). Equal Teichmüller determinants force \(a+d=0\) modulo \(p\); hence this change lies in the three discarded polynomials. The difference between \(E_s\) and the polynomial lift of \(\theta\) makes no change to this calculation. Changing the scalar representative by a lifted Teichmüller scalar also gives no change, since its degree after twisting is \(p-1\). Products of normalized lifts again have normalized determinant. Thus \(B\) is a true \(G\)-cocycle and vanishes on \(T\).

Its image in \(H^1(G,W)\) is nonzero. Changing \(E_s\) to the integral polynomial \(\theta\) changes the cocycle by a coboundary. Take the Sylow unipotent generator acting by \(X\mapsto X+Y\). In the quotient \(W\) the surviving monomials are \(X^jY^{m-j}\) for \(2\le j\le p-1\), and the top one cannot lie in the image of \(u-1\). Its coefficient in the divided change of \(\theta\) is \(\binom p{p-1}/p=1\). Further, \(H^1(G,\mathbf F_p)=0\), so \(H^1(G,Q)\) injects into \(H^1(G,W)\). Restriction of the latter to the cyclic Sylow subgroup is injective. On \(W\), this generator has one Jordan block of size \(p-2\), giving a one-dimensional first cohomology there. This proves uniqueness up to scalar of the nonzero cohomology class.

Take integral \(T\)-fixed vectors \(\lambda\) in the stated dual lattice and \(v\) in its dual with \(\lambda(v)=1\), normalized so their reductions are \(\theta,L_s\). Then \(b(g)=(\tau^\vee(g)\lambda-\lambda)/p\bmod p\) is a cocycle in \(Q\) vanishing on \(T\), with \(b(g)(v)=C(g^{-1})=C(g)\) by symmetry of the real multiplicity-one toric matrix coefficient. The row sum of \(C\) on \(G/T\) equals \(-(p-1)\), so this cocycle is not zero. A coboundary vanishing on \(T\) comes from \(Q^T=Q^G\), hence is zero. Therefore \(b\) is a fixed nonzero scalar multiple of \(B\) as cocycles, not merely after projection to \(W\).

## The scalar at an actual quaternion and its exact normalization

In the original rational Hamilton algebra use \(i^2=j^2=-1,\ ji=-ij\). After the true two-sided frame changes, write a unit lift of the resulting \(p\)-adic matrix as \(g_0=a+bj\), \(a,b\in\mathbf Z_{p^2}\), \(n=Na+Nb\in\mathbf Z_p^\times\). This also works for every abstract element of \(G\), via the split algebra at the study prime. Represent \(I_p\) on itself and \(j\) by \(z\mapsto J\bar z\), choosing the Teichmüller unit \(J\) with \(J^{p+1}=-1\). It has norm \(-1\). A compatible choice of matrix coordinates has entries \(a,bJ,\bar b\bar J,\bar a\) in the two CM lines. This choice is possible for the standard Hamilton marking; conjugating both local frames transports the same construction. The norm of either coefficient \(a,b\) is independent of the unit-norm ambiguity in the choice of \(J\).

Normalize the integral lift of the endpoint functional by its value on \(E_s\), a \(p\)-unit, so that it takes value one there. In the two eigenlinear forms it reads the normalized difference of the two extreme degree-\(m\) coefficients. Choose \(G_0=\langle n\rangle^{-1/2}g_0\), with \(\langle n\rangle=n/[n]\). The integral normalized endpoint scalar of \(\rho(G_0)E_s\) is exactly
\[
 \mathscr K(g_0)=
 \left(\frac{n}{p}\right)
 \frac{a^m+\bar a^m+b^m+\bar b^m}{2n^{m/2}} .
\]
Indeed \([n]^{(p-1)/2}=(n\mid p)\) is the determinant correction, and the two off-diagonal \(m\)-th powers have acquired the sign \(J^m=\bar J^m=-1\). Equivalently use the coordinates \(s=i,\bar s=-i\) initially; the two endpoint differences have matching factors \((2i)^m\), which cancel against the normalization at the identity. Transposition or replacing an element by its inverse has no effect on the resulting \(Na/n\). Thus \(L_s(B(g))=(\mathscr K(g_0)-1)/p\bmod p\).

Set \(A=Na,\ B'=Nb\). For \(A\) a unit,
\[
 (a^m+\bar a^m)/2\equiv (A\mid p)\,A^{m/2}\pmod {p^2}.
\]
To see this, divide by \(A^{m/2}\). The two remaining terms are inverse to each other; their common Teichmüller sign is
\([a/\bar a]^{m/2}=(A\mid p)\), and the first-order principal-unit parts cancel in their mean. The identical calculation applies to \(B'\). If either is nonunit its two powers are zero to the needed precision and its norm is a multiple of \(p^2\). For a unit \(u\) use
\((u\mid p)u^{(p-1)/2}\equiv1+\tfrac12(u^{p-1}-1)\bmod p^2\).
It follows, retaining \(A+B'=n\), that
\[
 L_s(B(g))=
 \frac{A^p+(B')^p-n^p}{2pn}\bmod p
 =-\tfrac12\mathcal L_1(A/n).
\]
In the last step expand \((1-x)^p+x^p-1\), using \(\binom pk/p\equiv(-1)^{k-1}/k\) for \(0<k<p\). This also proves the endpoint values at \(x=0,1\).

The proportionality factor for the original trace is fixed by its whole row, without any choice of crystalline generator. The map \(gT\mapsto x=Na/(Na+Nb)\) has one element in each of the two endpoint fibers and \(p+1\) elements over each other \(x\). Indeed \(b/a\) parametrizes the non-axis norm ratio up to a norm-one factor, and the norm-one group forms one orbit of size \(p+1\) on each such fiber; equivalently count pairs of nonzero elements of \(\mathbf F_{p^2}\) of prescribed norms and divide by the simultaneous projective and right-torus actions. For \(0<k<p-1\), \(\sum_x x^k=0\), and \(\sum_x x^{p-1}=-1\). Together with \(\mathcal L_1(0)=\mathcal L_1(1)=0\) these give \(\sum_{G/T}\mathcal L_1(x)=1\) in \(\mathbf F_p\). The trace row sum is also \(1\bmod p\), fixing the scalar:
\[
 \boxed{\displaystyle C(g)=\mathcal L_1\!\left(\frac{Na}{Na+Nb}\right)\ \in\mathbf F_p .}
\]
Equivalently \(b=-2B\) on the actual dual lattice in this normalization.

## The full packets

In the original projected Hecke sum for the \(L\)-packet replace each \(C(g)\) by this finite logarithm, using \(a,b\) after **all** fixed CM transports, the original \(2,137,d\) markings, stabilizer averages and good Hecke arrows. The coefficients and signs of norms \(1,q,q^2\) (and the backtracking multiplicity) remain exactly those of the projected Hecke polynomial. For a split-torus average replace each term by the full average over the true split torus, applying the formula to its products with \(g\). The result computes the same first coefficient of the complete period. It is independent of all the auxiliary choices of lifts. The proof of nonzero normalization on the local row does not establish that the specified signed global sum is nonzero.

Source: D. Reduzzi, “Reduction mod \(p\) of cuspidal representations of \(\mathrm{GL}_2(\mathbf F_{p^n})\) and symmetric powers,” Proposition 3.14, Proposition 4.1 and Theorem 4.2, https://arxiv.org/pdf/0909.1359 . The unweighted total row, the three actual projected Hecke shells, and the stable-lattice normalization preceding this calculation come from the original integral old and new projector.

## 核验记录

根直接核对 Reduzzi v2 的 Proposition 3.14（印刷第 14 页）、Proposition 4.1 与 Theorem 4.2（印刷第 20–21 页）。本条使用其真实晶体格及非分裂约化；余下相对 cocycle、归一提升歧义、全行常数和有限对数等式在上文直接证明。$G/T$ 的完整计数为 $2+(p-2)(p+1)=p(p-1)$；两个端点均不可删。此处不把任意高权多项式格直接认作原光滑格，二者由唯一非零相对 cocycle 和整个行和校准。
