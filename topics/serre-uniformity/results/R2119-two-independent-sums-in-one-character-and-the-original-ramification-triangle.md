# R2119: two independent sums in one character and the genuine ramification triangle

This result compares two actual marked points on one rational Mordell twist. It first gives independence for fixed distinct orders at large original height, and then pays the constants uniformly for the first directed ramification cycle left by the earlier rank-zero argument. The varying-prime conclusion requires precisely the stated three-prime squareclass support.

The source was read in full at immutable commit b1113a6c4db86917dc758a062ab87bc5321836b2, blob 37468acb2248d1affb602cb0b853be4d02e2f622: [source note](../notes/2026-12-08-two-independent-neighbor-sums-in-one-character-and-the-original-ramification-triangle.md).


Let \(E/\mathbf Q\) be non-CM and let \(J=j(E)\) be a nonintegral rational cube. Write \(H=\operatorname{den}J>1\), \(\delta=[J-1728]=[\Delta]\) in rational squareclasses, and \(\Delta=t^3\) with \(t\in\mathbf Q^\times\); this last identity follows from \(c_4^3=J\Delta\). For a finite set \(T\) of actual nonsplit-normalizer primes \(p>37\), put \(R=\max T,\ T'=T\setminus\{R\}\). Let \(D_S=\prod_{p\in S}D_p\) be the actual quadratic character of the [signed composite-neighbor sum](../notes/2026-12-08-the-regular-quadratic-representation-from-all-composite-order-neighbors.md). The sign on *each* primary component in this sum is its quadratic norm character. Set \(n_S=\prod_{p\in S}p\), with \(n_\varnothing=1\) and the original rational mark used for the empty set.

1. For fixed \(T\), if \(S_1,S_2\subseteq T'\) are distinct and \(D_{S_1}=D_{S_2}=D\), for all sufficiently large \(h(J)\) the two actual signed sums are **linearly independent modulo torsion on the same rational twist** of \(B_{-1728\Delta}:y^2=x^3-1728\Delta\) by \(D\). This applies with different signs \(n_{S_i}\bmod6\): the choice \(\Delta=t^3\) identifies the two target curves over \(\mathbf Q\). The height threshold depends on \(T\); §4 treats a family in which the primes themselves vary.
2. Suppose \(\delta=[\pm p_1p_2p_3]\), with three distinct \(p_i\equiv11\bmod24,\ p_i>37\). If all three \(p_i\) are actual exceptional primes and so is some prime \(R>\max_i p_i\), then \(R\) and \(h(J)\) are bounded by absolute constants. In particular there are only finitely many such rational invariants and ordered selections of the four primes. Here every possible Cartan quotient field is allowed. The earlier [rank-zero character test](../notes/2026-12-08-rank-zero-characters-in-the-regular-mordell-representation-of-a-rational-cube.md) already excludes the acyclic case. In the remaining directed triangle the two repeated-character sums must both lie on a twist of rank at most one. Comparing their heights and their logarithms at the actual rational places gives the asserted finiteness. This concerns the indicated support without additional primes in \(\delta\).

## 1. Heights of the coefficients in a putative dependence

For \(S\subseteq T'\) set \(n=n_S,\ \psi(n)=\prod_{p\mid n}(p+1)\), with \(\psi(1)=1\). The indicated neighbor point \(Y_n\) is the signed sum of \(\psi(n)\) marked points on \(y^2=x^3-1728\Delta^{\epsilon}\), \(\epsilon=\pm1,\ \epsilon\equiv n\bmod6\). Each term is attached to an actual cyclic order-\(n\) isogeny. For \(\epsilon=-1\) use the rational isomorphism \((x,y)\mapsto (t^2x,t^3y)\) to the positive target. In either case \(Y_n\) transforms by the single character \(D_S\) and descends to a rational point of the corresponding quadratic twist. Points with the same character can now be compared in that one group. The composite-neighbor theorem gives their infinite order, and for \(n=1\) the [original-mark theorem](../notes/2026-12-08-the-quadratic-characters-of-all-the-neighbor-sums-on-one-original-mordell-curve.md) gives it as well.

Use the fixed curve \(B_0:y^2=x^3-1728\) to measure canonical heights. If \(U\) is one of the cyclic isogeny kernels, the corresponding marked point after transfer to \(B_0\) has \(x\)-coordinate \(x_U\) satisfying \(x_U^3=j(E/U)\), by its definition using \(c_{4,U}\) and a sixth root of \(\Delta_U\). Each transfer is an isomorphism of curves over \(\overline{\mathbf Q}\) and preserves canonical heights. The bound
\[
 h(j(E/U))\le \psi(n) h(J)+C n\psi(n)
\]
holds with an absolute constant \(C\), including \(n=1\) after increasing \(C\). Here and below \(h\) is the absolute logarithmic Weil height. One elementary verification uses the monic modular polynomial \(\Phi_n(J,Y)\in\mathbf Z[J,Y]\), of degree \(\psi(n)\) in either variable for squarefree \(n\). Its logarithmic coefficient sum is at most \(C n\psi(n)\): on \(|J|=1\) choose a representative \(\tau\) in the closed fundamental region. This part of the region stays in a fixed compact set, since \(j\) has a pole at its unique cusp. The \(\psi(n)\) quotient parameters have the form \(z=(a\tau+b)/d\) with \(ad=n\), so \(c/n\le\Im z\le Cn\) for absolute positive constants. For every \(\gamma\in\operatorname{SL}_2(\mathbf Z)\), \(\Im(\gamma z)\le\max(\Im z,1/\Im z)\le C'n\), by the denominator \(|cz+d|^2\) in the transformation rule. Moving to a fundamental representative and using the convergent Fourier expansion at the cusp gives \(|j(z)|\le \exp(C'' n)\). The elementary symmetric functions of these roots bound the coefficients as polynomials evaluated at \(|J|=1\); Cauchy's coefficient bound on that circle bounds each integer coefficient. The at most \((\psi(n)+1)^2\) coefficients cost at most \(2\log(\psi(n)+1)\) in their logarithmic sum. At nonarchimedean places the monic equation gives \(\max(1,|j(E/U)|)\le\max(1,|J|)^{\psi(n)}\); at the archimedean places the coefficient sum and the usual monic-polynomial root bound give the displayed height inequality.

On \(B_0\) the difference between \(\hat h(Q)\) and \(h(x(Q))/2\) is bounded by an absolute constant. The norm \(\sqrt{\hat h}\) on points modulo torsion satisfies the triangle inequality. Therefore
\[
             \hat h(Y_n)\le C_1\psi(n)^3\,(h(J)+n+1).             \tag{1}
\]
Every rational point of the common \(D\)-twist maps to a point of \(B_0\) of bounded algebraic degree: that twist has coefficient \(-1728(tD)^3\) and already becomes isomorphic via \(\sqrt{tD}\). Northcott on \(B_0\) and positivity of canonical height on nontorsion points give an absolute positive lower bound \(c_0\) for the heights of the nontorsion points of this bounded degree. Indeed those of height at most one form a finite set. This uniform bound applies also to a generator of the saturated rank-one subgroup containing any two dependent sums.

If the two prescribed sums are dependent, write on this rational twist \(Y_{n_i}=k_i G+T_i\) with \(G\) of infinite order, nonzero integers \(k_i\), and rational torsion \(T_i\). This only assumes dependence of these two points; the full group may have higher rank. From (1),
\[
   \log\max(1,|k_1|,|k_2|)
     \le C_2+2\log(\max_i\psi(n_i))+
                    \tfrac12\log(h(J)+\max_i n_i+1).              \tag{2}
\]
Indeed \(\hat h(Y_{n_i})=k_i^2\hat h(G)\), with \(\hat h(G)\ge c_0\). Multiplying \(k_2Y_{n_1}-k_1Y_{n_2}\) by \(M=2520\) gives zero: \(M\) is divisible by every possible rational torsion order of an individual point, by Mazur's theorem. All analytic comparisons below use this *same* rational relation and its same integer coefficients.

## 2. The exact finite depth and a product over every pole

For a true pole \(q\mid H\), \(d=v_q(H)\), the original Tate constraints give \(d\) divisible by \(P_T=\prod_{p\in T}p\) and \(q\equiv\pm1\bmod p\) for every \(p\in T\). Thus \(q\ge2R-1\), and \(P_T\mid(q-1)(q+1)\) gives \(\log q>\tfrac12\log P_T\). For \(n=n_S,\ S\subseteq T'\), write \(s=d/(6n)\). On \(B_0\) in a common local extension, the [composite-order expansion](../notes/2026-12-08-the-regular-quadratic-representation-from-all-composite-order-neighbors.md) gives a formal logarithm with first contribution of valuation \(s+v_q(A_{n,q})\), where \(A_{n,q}\) has, up to a root of unity, the form \(\prod_{p\mid n}\sigma_{p,q}(S_p)\). Here each \(S_p\) is the real cyclotomic quadratic Fourier sum in that note. Its positive integral norm \(N_p\) satisfies \(\log N_p\le(p-1)\log(p+1)/4\). All other contributions have valuation at least \(7s\); this includes the mixed subgroups with higher initial order. For \(n=1\) the usual marked Tate series gives the same assertion with \(A_{1,q}=1\).

The coefficient bound is strictly below the possible cancellation threshold at **each** \(q\). Indeed
\[
 \frac dn\log q\ \ge R\log q >
 \frac R2\sum_{p\in T}\log p >
 \frac14\sum_{p\mid n}(p-1)\log(p+1)
 \ \ge\sum_{p\mid n}\log N_p .
\]
Since \(0\le v_q(A_{n,q})\le\sum_{p\mid n}v_q(N_p)\), the leading value is strictly below \(7s\) and is therefore the exact valuation of the logarithm. To compare the two sums use the common isomorphism to \(B_0\) on their common character field, choosing the sixth root of \(\Delta=t^3\) with square \(t\). For sign \(-1\) the rational change by \(t\) uses the inverse of the corresponding root; changes by sixth roots of unity preserve the valuations. The normalization of the differential from the Tate parameter changes marked roots compatibly; the entire transfer is the one to the fixed good curve \(B_0\). All these points lie strictly in the formal logarithm disk. Consequently a relation as in §1 gives
\[
 v_q(k_1)-v_q(k_2)
       =\frac d6\left(\frac1{n_1}-\frac1{n_2}\right)
           +v_q(A_{n_1,q})-v_q(A_{n_2,q}).
\]
This identity follows by applying the additive formal logarithm to the relation multiplied by \(M\), without needing \(G\) itself in the formal disk. Assuming \(n_1<n_2\), multiplying valuations by \(\log q\) and summing at the rational poles gives
\[
 \log |k_1|\ \ge\ \frac{\log H}{6}
       \left(\frac1{n_1}-\frac1{n_2}\right)
         -\sum_{p\mid n_2}\log N_p.                              \tag{3}
\]
Here \(v_q(k_2)\ge0\) and \(\sum_{q\mid H}v_q(N_p)\log q\le\log N_p\). The embeddings of the cyclotomic elements are allowed to differ from pole to pole.

## 3. The complex place if its height dominates

Put \(X=\log^+|J|\), \(Y=\log H\), so \(h(J)=X+Y\). If \(X\) is large, let \(Q=e^{2\pi i\tau}\) be the complex Tate parameter near the unique cusp of \(X(1)\); its Fourier expansion gives \(-\log|Q|=X+O(1)\) with absolute constant. Choose \(w_n\) with \(w_n^{6n}=Q\), and put \(W_n=|w_n|\). There is a representative \(\ell_n\) of the elliptic logarithm of the transferred \(Y_n\), on the *fixed* complex torus of \(B_0\), with
\[
            \ell_n=w_n A_{n,\infty}+O(C_3\psi(n)W_n^7),
 \qquad
   \exp(-\tfrac12\textstyle\sum_{p\mid n}p\log p)
                  \ \le |A_{n,\infty}|\le n.                    \tag{4}
\]
These statements apply whenever \(W_n\) is less than a fixed small absolute radius. For the local expansions, use the power series of the formal logarithm of \(B_0\) after the Tate substitution from the [composite marking](../notes/2026-12-08-the-regular-quadratic-representation-from-all-composite-order-neighbors.md). It is analytic near zero and equals \(z+O(C|z|^7)\), the next possible exponent being seven. This is one fixed series, independent of \(n\). The étale subgroups have parameters the \(n\)-th-root phases of \(w_n\); their marked sixth roots have the common phase given by the eta quotient. Thus the sum of their first terms is \(w_n\) times the product of the primitive Fourier sums of the several distinct signed primes, up to one unit complex root of unity, exactly as in the formal Tate calculation. For a mixed subgroup with multiplicative intersection of size \(a>1\), the normalized parameter has modulus \(W_n^{a^2}\) and each mixed contribution is \(O(CW_n^7)\) since \(a\ge41\). This applies to either sign \(\epsilon\) after the rational twist identification and transfer to \(B_0\); changes in the common complex differential cancel in the normalized marking, up to sixth-root phases of modulus one. The sum of these small elliptic logarithms is a representative of the sum in the complex torus, which need not be its principal logarithm. For \(n=1\) it is the ordinary marked series.

The coefficient does not vanish: each real cyclotomic sum \(S_p\) has nonzero integer norm. Every complex conjugate has absolute value at most \(p\) by its definition as a sum of \(p\) signs times roots of unity. Each conjugate thus has absolute value at least \(p^{-(p-3)/2}\) from that norm and the \((p-1)/2\) real embeddings. Multiplication gives (4), with its slightly weaker displayed lower bound. In particular if
\[
   C_3\psi(n)W_n^6\le\tfrac12
              \exp(-\tfrac12\textstyle\sum_{p\mid n}p\log p),
\]
then
\[
 -\frac{X}{6n}-\tfrac12\sum_{p\mid n}p\log p-O(1)
 \ \le\ \log|\ell_n|\
 \le -\frac{X}{6n}+\log(2n)+O(1).                               \tag{5}
\]
All constants here are absolute; the lower bound paid for every embedding and for possible cancellation among the signed étale lines.

For fixed \(T,n_1<n_2\), suppose a sequence of dependent sums has \(h(J)\to\infty\). If \(X\le Y\), (3) and (2) contradict each other as \(Y\to\infty\). If \(X>Y\), then \(X\to\infty\); the hypotheses of (5) hold for both \(n_i\). The complex number \(M(k_2\ell_{n_1}-k_1\ell_{n_2})\) belongs to the fixed period lattice of \(B_0\). By (2) and the upper bounds of (5), its absolute value tends to zero. A period lattice has a positive least nonzero absolute value; hence this period is zero eventually. It follows that
\[
 \log|k_2|\ge\log|\ell_{n_2}/\ell_{n_1}|
  \ge \frac X6\left(\frac1{n_1}-\frac1{n_2}\right)
         -\tfrac12\sum_{p\mid n_2}p\log p-\log(2n_1)-O(1).       \tag{6}
\]
Again this contradicts (2). This proves the fixed-order independence assertion. Passing to a subsequence for the dominating place is enough as there are only two cases.

## 4. An absolute application to the first remaining directed cycle

Assume the support and congruences in assertion 2. The [ramification and rank-zero argument](../notes/2026-12-08-rank-zero-characters-in-the-regular-mordell-representation-of-a-rational-cube.md) shows that on the three \(p_i\) the arrows \(p_i\to p_j\) for ramification of \(K_{p_i}\) at \(p_j\) contain a directed cycle, and that no two-cycle occurs. More explicitly, \(D_{p_i}=[p_i k_i']\) with \(K_{p_i}=\mathbf Q(\sqrt{-k_i'})\) and \(k_i'\) positive odd and squarefree. Every prime of \(k_i'\) divides \(\delta\) and differs from \(p_i\), by the original odd-inertia and own-prime results. Thus no extra support away from the three vertices, including \(2,3\), can contribute to \(k_i'\). In an acyclic graph the three columns for \(D_{p_i}\) are triangular with diagonal one on this support, and some product character cancels all three valuations of \(\delta\). By regularity on \(T'\) its Mordell twist has positive rank, contradicting the rank-zero result for the remaining squareclass \(\pm1\). The only possible cycle is therefore a three-cycle. It has no other arrows by exclusion of mutual ramification. Each \(k_i'\) is exactly the successor prime, so
\[
                D_{p_1}D_{p_2}D_{p_3}=1\quad
                       \text{in }\mathbf Q^\times/\mathbf Q^{\times2}.
\]
Number the primes so \(p_1\) is the smallest, leaving their orientation arbitrary. Take \(n_1=p_1,\ n_2=p_2p_3\). The two signed sums have the same quadratic character \(D_{p_1}\), and \(\delta D_{p_1}\) has signed squarefree representative \(\pm\ell\) with \(\ell\) the one remaining vertex. In particular \(\ell=11\bmod12\).

The associated rational Mordell curve is three-isogenous over \(\mathbf Q\) to \(M_d:y^2=x^3+d^3\), \(d\) representing \(\delta D_{p_1}\), as proved in the rank-zero calculation. Its rank is at most one. Indeed in the rational two-isogeny descent on
\[
 y^2=x(x^2-3dx+3d^2),\qquad y'^2=x'(x'^2+6dx'-3d^2)
\]
the first descent image has positive representatives. A representative divisible by \(\ell\) would require the quadratic with discriminant \(-3(d/\ell)^2\) to split modulo \(\ell\), by the primitive quartic descent calculation there. This is impossible at \(\ell=11\bmod12\); thus the first image has just \(1,3\). In the second image, projecting the squareclass onto its \(\ell\)-valuation leaves kernel exactly \(1,-3\): in the kernel only \(\pm1,\pm3\) are possible, and the class \(-1\) is excluded modulo three by \(b^2=-u^4+6du^2v^2+3d^2v^4\) with \((u,v)=1,\ 3\nmid d\). If \(3\mid u\), the right side has valuation one, and otherwise it is a non-square modulo three. Hence the second image has dimension at most two. Subtracting two in the two-isogeny rank formula gives the stated bound. This is a common rank upper bound on the exact rational twist containing the two points, so (2) must hold.

It remains to verify that the size estimates of §§2–3 are uniform here. Put \(T=\{p_1,p_2,p_3,R\}\), \(P_T=p_1p_2p_3R\), \(m=n_2\). Every true pole gives
\[
 Y\ge P_T\log(2R-1),\qquad
 g:=1/p_1-1/m\ge(1-1/41)/p_1,\qquad \psi(n_i)\le4R^2.
\]
Indeed \(m/p_1\ge\max(p_2,p_3)\ge41\). Both the finite norm loss in (3) and the two individual coefficient losses in (5) are at most \(2R\log R\), for \(R>37\). On the other hand
\[
   gY/6\ \ge\ (1-1/41)\,p_2p_3R\log(2R-1)/6\ >250R\log R.
\]
For \(X\le Y\), (2) is \(O(1+\log(2+Y))\) since \(R\le Y\); also \(p_1^4\le Y\). Thus \(gY/6\gg Y^{3/4}\), and even after paying \(2R\log R\) the right side of (3) exceeds (2) whenever \(Y\) is sufficiently large, with an absolute threshold.

For \(X>Y\), one has \(X/m\ge p_1R\log(2R-1)>40R\log R\). Thus \(W_{n_i}\) is in the fixed disk and the coefficient condition for (5) holds for both \(n_i\) when \(R+X\) is sufficiently large: for the larger \(m\), \(-\log W_m^6=X/m+O(1/m)\), the coefficient loss is at most \(2R\log R\) and \(\log\psi(m)=O(\log R)\); for the smaller order the same bounds are stronger. Moreover
\[
 \log(2+X)\ \le\ O(1)+2\log R+\log(X/m)
\]
as \(m\le R^2\), so \(X/m\) dominates both this expression and \(\log R\) as \(R+X\to\infty\). By (2) and (5) the lattice period again tends to zero, hence vanishes. Applying (6) gives growth at least \(gX/6-2R\log R-O(\log R)\). Since \(X>Y\) this still leaves a fixed positive fraction of \(gX\), and \(gX\gg X^{3/4}\) by \(p_1^4\le Y<X\). It contradicts (2) uniformly. Both cases preclude \(R+h(J)\to\infty\), as claimed. Bounded rational height gives finitely many \(J\), and bounded \(R\) finitely many choices of primes.

This argument uses a repeated character forced by all three actual ramification fields. The finite Fourier test alone gives first-order nonvanishing for each sum, while the height and period comparison gives independence of the two points when the stated size thresholds hold.


## Verification of the common point, coefficients and place

The rational cube assumption is used to identify the two curves when the signs of the orders differ modulo six. The transfer of their common rational twist to \(B_0\) is defined over a field of degree at most two, including for a primitive generator of the saturated rational line. The lower height bound therefore applies to that generator rather than only to the displayed neighbor points. The dependence coefficients in the finite valuation identity and in the complex period identity are the same integers.

The comparison at finite places pays the product of the norms over all actual rational poles once. At the complex place every conjugate of every Fourier coefficient is bounded below before estimating the error. Multiplication by \(2520\) kills rational torsion; the resulting period belongs to the one fixed lattice of \(B_0\), so its convergence to zero forces an equality of logarithms. No varying period lower bound is assumed.

The full proof was independently reviewed by root, height, kummer and global. The upper bound from \(\Phi_n\), the degree bound for the primitive point, the signs of \(k_1,k_2\), and the lower estimate \(gY/6>250R\log R\) were checked separately. This proves absolute finiteness of the specified genuine directed triangle with a larger attained prime. It does not cover arbitrary extra squareclass support or a lone exceptional prime.
