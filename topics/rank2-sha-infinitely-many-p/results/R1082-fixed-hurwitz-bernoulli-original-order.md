# R1082：原中心阶的固定Hurwitz–Bernoulli分母判据

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

接[单一固定Taylor序列与原Mellin](R1082-fixed-taylor-original-bdp-mellin.md)。同一固定序列的所有分母精确检测原中心阶至少三；同时给出同目标曲线、真实有限Hecke层的非恒定反例，排除仅凭跨CM、整性与解析收敛就推出原非零的做法。原球向量仍须单独处理。

Fix the marked $K=\mathbb Q(\sqrt{-7})$ source, the original map $\phi$ and the sequence $a_n$ defined by the formal primitive in the normalized self-isogeny coordinate $W$ as in the single-disk BDP comparison. Write $b_n=n!a_n$. All fixed data, including the oriented point, are algebraic. We first construct the integral differential operator giving all $b_n$ on one local model.

Pass to a fixed auxiliary fine level to carry the universal elliptic curve, and enlarge a number field $F$ and a finite set $S$ of rational primes so that the marked point, its lift, the self-isogeny correspondence and local parameters spread out smoothly over $\mathcal O_{F,S}$. A further positive power of the self-isogeny, prime to the auxiliary level, fixes its full added marking; it has the same normalized linearizer. Let $\mathcal H=H^1_{\mathrm{dR}}$ of the universal elliptic curve with its Gauss–Manin connection and Hodge subline $\omega$. Above the marked point choose a frame $e_1,e_2$ along the two eigenspaces of the CM self-isogeny, with $e_1$ spanning $\omega$. The two eigenvalues are distinct in characteristic zero. Adjoin their difference to the finite list of denominators. Work on the frame bundle of $\mathcal H$ and choose a local invariant differential $h$ generating $\omega$ on the base. Write $h=h_1 e_1+h_2 e_2$ in the tautological frame and put $w=h_2/h_1$ near the chosen point. This ratio does not depend on rescaling $h$.

On the base choose an algebraic local coordinate $s$; on an étale neighborhood its derivation $\partial_s$ is regular over the same localized integers. The connection defines its algebraic horizontal lift $L$ to the frame bundle: on that lift the two tautological frame vectors are parallel for covariant differentiation. The value $Lw$ at the marked point is nonzero, since its numerator is the image of $\nabla_L h$ modulo the Hodge line, and Kodaira–Spencer is an isomorphism on the fine modular curve. After inverting a further fixed algebraic integer it is a unit there. Thus the algebraic vector field $D_w=(Lw)^{-1}L$ is a derivation of an affine open model over $\mathcal O_{F,S}$ containing the marked section, and $D_w w=1$.

Consider its characteristic-zero horizontal germ. The self-isogeny pulls a horizontal frame back to a horizontal frame. At the center its matrix in the chosen eigenframe is diagonal, hence on the horizontal germ the matrix relative to the two parallel frames is that same constant diagonal matrix. The pullback of the chosen Hodge differential is a scalar function times the original Hodge differential, and this scalar cancels from the ratio. Therefore $w$ transforms by the eigenvalue ratio. This ratio is the actual tangent multiplier since $dw$ is nonzero there. By uniqueness of the normalized linearizer $W=d_0 w$ as germs, for a fixed nonzero algebraic scalar $d_0$. Use $D=d_0^{-1}D_w$, so that along the germ $D=d/dW$. If $\nu$ is the pullback of the original differential $\phi^*\omega_E$ to the frame bundle, then
$$
 b_n=(D^{\,n-1}(\nu(D)))(e_1,e_2),\qquad n\ge1.
 \tag{1}
$$
Every factor on the right is formed with one regular derivation on the same open integral model, and the section is integral there after this one fixed localization. This proves $b_n\in\mathcal O_{F,S}$ simultaneously for all $n$ without a choice of ordinary splitting at any prime. The geometric background is the usual Gauss–Manin connection and Kodaira–Spencer on the universal elliptic curve; the integral frame-bundle construction is also treated in T. Fonseca, *Higher Ramanujan equations I*. https://arxiv.org/abs/1612.05081

One can work directly over $K$ for the scalar sequence. The oriented $x_0$ lies over $K$, and the level-prime horizontal branch is defined over $K$ since the CM isogeny is. An auxiliary fine level for (1) does not alter the original value. In the class number one case $cx_0=w_Nx_0$: the ideal action in the complex conjugation formula is trivial at conductor one. On the local field of rational functions the semilinear involution $w_Nc$ fixes the point. An invariant uniformizer exists by applying Galois descent to the cotangent line and lifting an invariant cotangent vector: take any lift of that vector and average it with its involute in characteristic zero. Under $w_N c$ the CM branch becomes the conjugate isogeny branch. The latter is inverse to the former on germs, because their composition is the scalar multiplication-by-norm Hecke branch, which is the identity on the modular base. Both share the same normalized linearizer. For this choice of $s$, $W$ is invariant under the semilinear involution. If $w_NE$ acts on the newform by sign $w$, one obtains $\bar a_n=w a_n$ by taking zero constants in the primitive. In particular the two valuations over a rational split prime coincide. Equivalently one may retain both embeddings and apply the single-disk formula separately at both. Arbitrary other choices of tangent and of invariant differential change the values by a fixed scalar and the $n$-th power of another, both units outside a fixed $S$.

Take one fixed elliptic curve $A$ with CM by $\mathcal O_K$ in the isomorphism class of the source after extending the coefficient field, a fixed integral parameter $u$ at its identity, and a normalized fixed invariant differential. After enlarging $S$ the formal logarithm is
$$
 F(u)=u+\sum_{i\ge1}c_i\,u^{i+1}/(i+1),\qquad
 c_i\in\mathcal O_{F,S}.
$$
Indeed the coefficients of $F'$ belong to the complete smooth local model over the same ring. Let $G=F^{-1}$ and define the divided Hurwitz–Bernoulli numbers $H_n$ by
$$
 z/G(z)=1+\sum_{n\ge1} nH_n z^n/n!.
 \tag{2}
$$
For every odd good unramified $p$ outside $S$ there are two cases. If $p-1\nmid n$, the universal divided Bernoulli number, and hence $H_n$, is $p$-integral. If $n=(p-1)k$, $v=v_p(n)$ and $k=p^v k_0$, Clarke's universal von Staudt theorem gives
$$
 H_n\equiv z(p,n)c_{p-1}^{\,k}/p^{v+1}\pmod{\mathcal O_{F,\mathfrak p}},
 \qquad k_0 z(p,n)\equiv1\pmod {p^{v+1}}.
 \tag{3}
$$
The possible extra dyadic term for $n\equiv2\bmod4$ is integral here. The formulas for $n=1,2$ are integral for $p>3$. Equivalently the exceptional partition contributes exactly $(-1)^{k-1}(pk-2)!/(p^k k!)$ times $c_{p-1}^k$ before reduction. The factorial recursion $v_p((pk)!)=k+v_p(k!)$ verifies its valuation $-1-v_p(n)$.

The coefficient $c_{p-1}$ is nonzero modulo $\mathfrak p$ precisely when the reduction of $A$ is ordinary. In fact the constant coefficient of the Cartier transform of $F'(u)du$ is $c_{p-1}^{1/p}$, and the space of holomorphic invariant differentials has dimension one. Good reduction of the CM elliptic curve is ordinary precisely at split rational primes and supersingular at inert ones, excluding the fixed ramified primes. If $p$ is inert, (3) is integral for every $n$, because $k\ge p^v\ge v+1$. If $p$ splits and $p-1\mid n$, its valuation is exactly $-1-v_p(n)$. This determines every possibly negative valuation of (2), including all $p$-power multiples of the first exceptional index.

F. Clarke, *The universal von Staudt theorems*, Theorem 5. A. Adelberg, S. Hong and W. Ren, *Bounds of divided universal Bernoulli numbers and universal Kummer congruences*, equations (2)–(3) and Theorem 3.1, pp. 62 and 66–67. https://doi.org/10.1090/S0002-9939-07-09025-9

Form the fixed sequence $C_n=b_n H_n^3$. At every inert prime outside $S$ all $C_n$ are integral by (1)–(3). At a split prime $p\ge7$ outside $S$, let $A_p(T)$ be the original central BDP Mellin transform on the single marked Serre–Tate chart, including the $x^{-1}$ weight from its actual central twist. Equations (4)–(6) of the single-disk comparison, differentiated to order any $n>0$ with $p-1\mid n$, give
$$
 A_p((1+p)^n-1)=\lambda_p^n b_n+E_n,\qquad v_p(E_n)\ge n-1
 \tag{4}
$$
with $\lambda_p$ a unit. In particular $v_p((1+p)^n-1)=1+v_p(n)$ and $n-1\ge3(1+v_p(n))$ on these indices. If $T^3$ divides $A_p$, (4) pays exactly the possible denominator $3(1+v_p(n))$ of $H_n^3$. Conversely integrality of all $C_n$ forces this same bound for all these $b_n$. Apply (4) at $n=(p-1)p^j$ and let $j$ grow; if $A_p$ had order $d<3$, the bounded unit factor after dividing it by $T^d$ would give valuation $d(j+1)+O_p(1)$ there. This contradiction gives the equivalence
$$
 C_n\in\mathcal O_{F,\mathfrak p}\ \ \forall n\ge1
 \quad\Longleftrightarrow\quad
 T^3\mid A_p(T)
 \qquad(p\ \text{split in }K).
 \tag{5}
$$
Thus a finite $S$ suffices for integrality of all $C_n$ exactly when all but finitely many split primes have central order at least three at the indicated conjugate places. At primes for which a Selmer implication to that order is known, one nonintegral $C_n$ rules out the corresponding bad usual full $\Sha$. Formula (5) itself is an analytic and arithmetic equivalence rather than a converse for a Selmer bound.

A geometric check specifies what further information an algebraization argument must use. Keep the identical target $E$, source CM point, and non-real horizontal isogeny. Choose in a complex uniformization its rational Hecke matrix $M$ fixing the CM point in the upper half-plane. For $i=0,1,2,3$ the maps $z\mapsto M^i z$ all descend from one fixed common finite congruence cover, by intersecting the four pullbacks of the original level. They are algebraic Hecke degeneracy maps $h_i$ over a fixed number field. At the lifted point all four have the original image, and the fixed linearizer satisfies $W\circ h_i=\delta^i W$ using $h_0$ as the source coordinate. The genuine map to the same elliptic curve
$$
 \phi_\triangle=\sum_{i=0}^3(-1)^{3-i}\binom3i\,\phi\circ h_i
 \tag{6}
$$
is algebraic, and its fixed divided Taylor coefficients are exactly $b_n(\delta^n-1)^3$. It is nonconstant since $\phi$ is nonconstant and $\delta$ is not a root of unity. At every good split prime of $K$ outside fixed denominators $\delta$ has reduction in $\mathbb F_p^\times$ since $\delta\in K^\times$. Consequently $v_p(\delta^n-1)\ge1+v_p(n)$ whenever $p-1\mid n$. The full sequence in (5) for this new map is integral outside fixed $S$ without any Selmer assumptions. This example concerns the true higher-level Hecke map and does not identify it with the original fixed-level eigenvector. It shows that cross-CM geometry, integrality of this complete sequence and archimedean convergence of the original primitive by themselves allow nonconstant maps even to the same target. In particular they do not supply the missing infinitude of denominator primes for the original vector.


## Scope and source check

The root checked Adelberg–Hong–Ren Theorem 3.1, including its separate odd-index and dyadic exceptions. Only odd \(p>3\) outside the fixed set is used here, so those extra dyadic fractions are integral. At \(n=(p-1)p^v k_0\), the coefficient \(z(p,n)\) is a unit with \(k_0z(p,n)\equiv1\bmod p^{v+1}\); replacing it by a first-index approximation would lose the higher precision required by (5).

The finite set \(S\) is chosen once for the algebraic frame bundle, the fixed derivation and the CM formal group. No ordinary splitting depending on \(p\) enters (1). The counterexample (6) is an algebraic map on an actual fixed common finite cover. It shows a limitation of the proposed general argument; it supplies no statement that the original modular parametrization has central order at least three.

For the original E137 at the supersingular primes covered by [the usual-Selmer bridge](R1081-cm137-original-bdp-three-coefficients.md), one failure of integrality at that prime implies finiteness of the usual entire \(\Sha[p^\infty]\). Infinitely many such failures have not been established.
