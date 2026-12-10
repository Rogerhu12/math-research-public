# A closed finite group cycle for the original supersingular digit

Keep either original target \(d=137,219\), its dyadic toric level, normalized weight-two vector \(v\), original study prime \(p\equiv7\bmod8\) on the split-target ray, and permissible auxiliary \(q\) of the two-sphere test. Assume \(p\ge7\) is outside the fixed exclusions of that test. Put \(G=\operatorname{PGL}_2(\mathbf F_p)\), \(Q=(X^pY-XY^p)^2\). The representation \(V=\operatorname{Sym}^{2p+2}\det^{-(p+1)}\) is taken over \(\mathbf F_p\). In what follows one may identify \(G\) with its opposite group using the iterated substitutions of the Brandt action. Concretely we use the group of pullback operators \(P(X,Y)\mapsto\det(g)^{-(p+1)}P(AX+BY,CX+DY)\), with multiplication the composition of these operators; its action on \(V\) is a left action. The dual is a right module with \((L g)(P)=L(gP)\). This convention fixes the signs of the bar boundary.

There is a three-dimensional \(G\)-submodule \(J=d\mathfrak{sl}_2\cdot Q\) in \(V\); set \(M=V/J\). With coefficients in \(\mathbf F_p\),
\[
                H^1(G,M)=\mathbf F_p[c],\qquad
                H_1(G,M^*)=\mathbf F_p[\ell_R[u]] .                         \tag{1}
\]
Here \(u:t\mapsto t+1,\ t=X/Y\), and \(\ell_R\) is the explicit coefficient below. These two generators pair to 2. The complete original three-index test, including its actual toric labels, gives an explicit *closed* chain \(C_{d,p,q}\) with
\[
 [C_{d,p,q}]=-B_{d,p}(q)\,[\ell_R[u]],\qquad
                \langle C_{d,p,q},c\rangle=-2 B_{d,p}(q).                   \tag{2}
\]
Thus the same original test, with no change of finite coefficient, is the evaluation of one group-cohomology generator on a closed cycle. In particular \(w_d=2\) precisely when this particular cycle is a generator. The ambient cohomology is nonzero for every allowed \(p\). Whether the actual cycles generate at infinitely many original primes remains open.

## The divided coefficient

Use the binary polynomial \(Q\) over \(\mathbf Z_p\) as well. For \(\bar g\in G\) choose a lift \(g\) in the integral maximal compact. The determinant normalization makes the action of scalar matrices trivial and \(Q\bmod p\) invariant. Define
\[
                c(\bar g)=(gQ-Q)/p\bmod(p,J).
\]
Changing a lift by \(1+pE\) alters the vector modulo \(p\) by \(d\rho(E)Q\) up to a \(G\)-action, where \(\rho\) is the displayed normalized substitution. The scalar direction acts trivially and \(p\) is odd. Conjugation by an integral \(g\) on this differential shows \(J\) is \(G\)-stable since \(Q\bmod p\) is fixed by \(G\). Thus \(c\) is defined on the finite group, and \(c(gh)=c(g)+g c(h)\) by the integral action.

In the affine polynomial model put \(S=t^p-t\), so \(Q(t,1)=S^2\). The upper unipotent derivative, the normalized diagonal derivative, and the lower unipotent derivative give
\[
          J=\langle S,\ S^2+2St,\ S^2t+St^2\rangle .
\]
For instance translation differentiates \(S^2\) to \(-2S\), the factor from the denominator of a lower substitution contributes \(2tS^2\), and differentiation of its argument contributes \(2St^2\). The three elements are independent. Extraction \(L=[t^{p+1}]\), the original middle coefficient, annihilates each: the second element is \(t^{2p}-t^2\), the third is \(t^{2p+1}-t^{p+2}\). Hence \(L\in M^*\). The integral middle calculation of the two-sphere formula gives
\[
        L c(\bar g)=-2k_p(\bar g),\qquad
        k_p(\bar g)=-\sum_{j=1}^{p-1}r^j/j-2+n_0(\bar g),
        \quad r=\bar A\bar D/\det(\bar g).
\]
In particular the endpoint and constant terms are retained. Their disappearance from a different projected expression does not authorize removal at the individual terms of this cochain.

## The actual arithmetic boundary

For every occurrence \(x\) of the \(1,q,q^2\) Brandt terms use exactly the concatenated integral \(p\)-matrix \(g_x\) of the two-sphere proof, including old stabilizer averages and frame transports. Write \(w_x\in\mathbf F_p\) for the reduction of the old weight (the value of \(v\) at the source label times the given masses) multiplied by the Hecke coefficient \(q-2a,a-2,1\) on the respective index. The exterior factor \(\Delta\) of the Hecke projector is included via these coefficients, just as in the original definition of \(B_{d,p}(q)\). Form \(C_{d,p,q}=\sum_xw_x L[\bar g_x]\) with the standard normalized term for the identity. Its boundary in \(M^*\) is
\[
               \sum_x w_x L\bar g_x-\left(\sum_xw_x\right)L .
\]
The second summand vanishes because the unweighted toric period of \(v\) at the target is zero, and at each good index the corresponding low-weight Hecke operator acts on \(v\) by its scalar. For the first take *any* \(P\in V\) and lift it integrally. At each source label use \(v_iP\) with its original stabilizer average. Applying the actual high-weight Hecke combination and taking the target toric period gives \(\sum_xw_x L(\bar g_xP)\bmod p\). On the full high-weight space that combination reduces to \(\Delta\Pi\), not just on the Dickson seed. Its integral image is generated by the projected Dickson seed. The reduction of this generator is exactly \(vQ\), whose target middle class sum is \(L(Q)\) times the zero old \(F_d\)-period of \(v\). Consequently the entire first summand is zero in \(V^*\), hence in its subspace \(M^*\). This argument uses the target split frame with integral middle and the whole target class sum. It would not apply upon deleting an old translate or replacing the target by a rank-zero donor with nonzero bottom period. With the boundary now established, the cochain equality proves the pairing in (2).

## The Sylow group and the generator

As a module for \(U=\langle u\rangle\) of order \(p\), let \(P_i\) denote the polynomials of degree at most \(i\) in \(t\). Translation fixes \(S\), and there is an exact direct sum of vector spaces and translation modules
\[
          V=P_{p-1}\oplus S P_{p-1}\oplus S^2 P_2 .
\]
Successive leading degrees give the decomposition. The first two summands are regular indecomposables because \((u-1)^j t^j=j!\) for \(j<p\); the last is a length-three block. The quotient by \(J\) leaves the first summand intact. On the other two summands the dimension drops from \(p+3\) to \(p\). They still have two coinvariant generators, since \(J\subset(u-1)(SP_{p-1}\oplus S^2P_2)\). They are represented by \(R=S t^{p-1}\) and \(S^2t^2\). The norm \(N_U=\sum_{j=0}^{p-1}u^j\) now kills both remaining blocks, since the only possible image before quotient is spanned by \(S\). In fact the translated \(R\) has Jordan length \(p-1\): \((u-1)^{p-2}R\) has a nonzero \(St\) coefficient modulo the span of \(S\); \(St\) equals \(-S^2/2\) in the quotient and is nonzero there. The other block has length one. The regular first summand contributes nothing to \(H^1(U,M)=\ker N_U/(u-1)M\).

For \(D_h\) acting by \(h^{-(p+1)}P(ht)\), \(h\in\mathbf F_p^\times\), one has \(D_huD_h^{-1}=u^{1/h}\). The two coinvariant vectors \(R,S^2t^2\) have respective characters \(h^{-1},h^2\). In \(H^1\) the factor from conjugating the argument of the cocycle multiplies these by \(h\). Only the first weight is invariant. The restriction from \(G\) is injective since \([G:U]=p^2-1\) is a unit, and its image is contained in the normalizer invariants. At the genuine integral translation,
\[
             c(u)=2S \sum_{j=1}^{p-1}{\binom pj\over p}\,t^j\quad\bmod J
\]
by the integral binomial formula. Its coefficient on \(R\) is 2. Thus restriction already exhibits a nonzero element and the one-dimensional upper bound is attained; no surjectivity theorem or additional stable-elements assumption is needed. Let \(\ell_R\) extract precisely the coefficient on \(R\) in the displayed direct sum; it descends to \(M\), is \(U\)-invariant, and pairs with \(c(u)\) to 2. Therefore \(\ell_R[u]\) is a genuine cycle with nonzero pairing, giving the dual generator of (1). Finite group cochains and chains over a field are degreewise dual, which gives (2) with its stated sign.

## A congruence-extension interpretation

The quotient \(V\to M\) used here is essential. The same Sylow calculation in \(V\) before dividing out \(J\) has only the single nonregular \(S^2P_2\) contribution, of top character \(h^2\), which acquires \(h^3\) in \(H^1(U,V)\). It gives \(H^1(G,V)=0\) for \(p\ge7\). Consequently the connecting map \(H^1(G,M)\to H^2(G,J)\) is injective. Choose any set-theoretic section of the reduction of the projective maximal compact modulo \(p^2\) to \(G\). Using \((\rho(\tilde g)Q-Q)/p\) in \(V\) as a chosen lift of \(c\), its two-coboundary on \(g,h\) is \(d\rho(E_{g,h})Q\), where \(1+pE_{g,h}\) is the discrepancy of \(\tilde g\tilde h\) from \(\widetilde{gh}\) modulo central scalars. This identifies the connecting class with the pushforward of the true projective congruence extension by its tangent representation \(E\mapsto d\rho(E)Q\), a three-dimensional isomorphism at these primes. In particular (2) is sensitive to an actual congruence obstruction. Vanishing of the ordinary unquotiented group \(H^1(G,V)\) cannot force it to vanish.

The cycle in (2) and its dual concern the original three finite Hecke spheres. Their explicit construction supplies neither a lower bound on the cycle's order over varying \(p\) nor a proof that it is nonzero even for a given \(p\) without evaluating the arithmetic input.


## Registration and relation to the original tests

This is R57 Supplement 295. The original digit and complete Hecke matrices are those of [Supplement 291](R57-two-hundred-ninety-first-supplement-a-finite-logarithm-on-the-first-two-hecke-spheres.md). The root and independent global reviewer read the complete 9,385-byte draft and checked the full arithmetic boundary on every coefficient input, the lift-independent divided cocycle, the two Sylow blocks, their normalizer weights and the projective congruence-extension interpretation. This is not a construction of an unrelated abstract cycle.

The [complete source-frame comparison](../notes/the-logarithm-of-the-complete-three-sphere-products-under-source-frame-variation.md) proves a separate characteristic-zero nonfactorization statement for the same products. Its discrepancy lies in \(p^2\mathbf Z_p\), so it does not contradict the present first-digit cycle, nor exclude a more refined global comparison. Under inclusion \(M^*\hookrightarrow V^*\), this cycle has zero homology class because \(H^1(G,V)=0\); the effective class is in \(M^*\). Likewise the abstract congruence extension can split upon pullback to an actual group of integral quaternion matrices. Neither observation proves that the specific original arithmetic cycle is nonzero.
