# R2117: separate quadratic residue tests across the two original endpoints

The two factors in a rational half must separately satisfy these conditions at the primes of the opposite endpoint. Keeping them separate gives additional linear equations on the very same partition used by the existing tests inside each endpoint. The theorem permits arbitrarily many prime divisors, with their true multiplicities.

The source was read at immutable commit 91782b1327c640974ae79dceea8831c7e2fce442, blob 6b5405933a2ef8b338cf6f4600fc73d6585bc2e0: [source note](../notes/2026-12-08-separate-quadratic-residue-tests-across-the-two-original-endpoints.md).


In the original negative-square half problem suppose \(P=p^h\), \(p>37\), \(u=a^{2P}\), \(v=b^{2P}\), and take a rational half of \(P_-\). Its distinguished coprime factors \(XY=b\), both greater than one, give
\[
 x=X^P,\qquad y=Y^P,\qquad y^4+2z^2=3^{4t+1}x^4,\qquad t\in\{0,1\}.
\]
A rational half of \(P_+\) switches \(a,b\). Write \([c/q]\in\mathbf F_2\) for the exponent of the quadratic symbol, and use the same notation for Jacobi symbols with odd positive composite denominator.

At every opposite prime \(q\mid a,\ q>5\), there is a fourth root \(\rho\) of \(3\) modulo \(q\) such that both of the following hold, with the **same** \(\rho,A,B\):
\[
 \begin{aligned}
 [Y/q]&=[(\rho-1)/q]+(A+1)[2/q]+(B+1)[(\rho^2-1)/q],\\
 [X/q]&=[Y/q]+[\rho/q],
 \end{aligned}                                                     \tag{1}
\]
where
\[
 A=[2/y]+[-1/x]+t,\qquad B=1+[-1/y]+[-1/x]+t .
\]
In particular at every prime \(q\mid a\) splitting in the fixed field \(M_0\) specified below, **each** of \(X,Y\) is a square modulo \(q\). This constrains the two individual blocks relative to the other endpoint; its linear systems are additional to the previously established equations among primes in \(b\).

## The fourth root selected by the opposite pole

Let \(\alpha=\sqrt[4]3>0\). The [quartic square-class result](../notes/2026-12-08-quartic-square-classes-and-a-reciprocity-test-at-the-actual-poles.md) gives the identity
\[
 y+3^t\alpha x=(\alpha-1)2^A(\alpha^2-1)^B\quad
 \text{in }\mathbf Q(\alpha)^\times/\mathbf Q(\alpha)^{\times2}.
                                                                    \tag{2}
\]
Take \(c=y/(3^t x)\) in the residue field at \(q\). Since \(q\nmid6b\), this is defined and nonzero. By the [exact opposite-endpoint alternative](../notes/2026-12-08-exact-valuations-and-power-residues-at-the-opposite-original-endpoint.md), either \(U=9V\) or \(9U=V\) modulo \(q\), for \(U=3^{4t+1}x^4,\ V=y^4\). The first gives \(c^4=1/3\), the second \(c^4=27\). In the first row set \(\rho=1/c\); in the second set \(\rho=3/c\). In both cases \(\rho^4=3\). In the first row \(c=\rho^{-1}\), and in the second \(c=\rho^3\). In particular \([c/q]=[\rho/q]\), regardless of row. The root defines a degree-one specialization of \(\mathbf Q(\alpha)\) at \(q\), since the polynomial discriminant has support on \(2,3\) only.

On the left of (2), reduction at this embedding gives \(3^tx(c+\rho)\). The factor \(c+\rho\) is \((1+\rho^2)/\rho\) or \(\rho(1+\rho^2)\) respectively, with nonzero reduction: \(\rho^2=-1\) would give \(3=1\bmod q\). The elements \(\rho,\rho-1,\rho^2-1\) are units as well. Thus any square factor hidden in (2) is a unit and reduces to a square. Now
\[
  [\, (c+\rho)/q\,]=[\rho/q]+[(1+\rho^2)/q]
                    =[\rho/q]+[2/q]+[(\rho^2-1)/q]
\]
by \((\rho^2+1)(\rho^2-1)=2\). The factor \(3^t\) is a square. Applying (2) gives (1), since \(y=3^t x c\) and the odd power \(P\) preserves the two symbols. This calculation uses no arbitrary choice among distinct reductions of \(\alpha\): there is one specific root selected by the actual factor ratio and opposite row. In a test with the ratio unknown, it suffices to check whether at least one of the at most four roots admits the two equations for the same \(A,B\). At a prime \(q\mid a\) of an actual original exceptional parameter one has \(q\ge2p-1>5\).

## The matrix between the two actual sets of primes

The [fixed quartic field](../notes/2026-12-08-quartic-square-classes-and-a-reciprocity-test-at-the-actual-poles.md) is
\[
 M_0=\mathbf Q\left(i,\sqrt[4]3,\sqrt2,
 \sqrt{\alpha_i},\sqrt{\alpha_i-1},\sqrt{\alpha_i^2-1}\ (1\le i\le4)\right),
 \qquad \alpha_i^4=3 .
\]
Away from six, splitting completely is tested by \(q=1\bmod8\), four roots of \(T^4=3\bmod q\), and the positive quadratic symbols of \(\rho,\rho-1,\rho^2-1\) at every root. For such a prime all right sides in (1) vanish. In particular \([b/q]=0\), as well as \([X/q]=[Y/q]=0\).

Write \(b=\prod_{j=1}^n r_j^{b_j}\), let \(q_i\) run through any chosen subset of the prime divisors of \(a\) which split in \(M_0\), set \(C_{ij}=[r_j/q_i]\) and \(w_j=b_j\bmod2\). Let \(v_j=1\) if \(r_j\mid Y\) and \(v_j=0\) if \(r_j\mid X\). This is the actual single partition of \(b\), because the two factors are coprime. With componentwise product written \(w v\), the new cross-endpoint equations are
\[
                    Cw=0,\qquad C(wv)=0.                            \tag{3}
\]
Indeed the second relation records the signs of \(Y\) at all these primes and the first then records the signs of \(X=b/Y\). Equations (3) retain their literal dependence on multiplicities, even when some prime powers are even. One can simultaneously impose the old within-\(b\) linear tests, which involve the same unknown \(v\), and the separate conditions \((-2/r_j)=1\) for \(r_j\mid X\) and \((6/r_j)=1\) for \(r_j\mid Y\).

In particular if all exponents \(b_j\) are odd, \(C\mathbf1\ne0\) excludes the half at once. If \(C\mathbf1=0\) but \(\operatorname{rank}C=n-1\), the only possibilities are the constant vectors, contradicting \(X,Y>1\). Switching endpoints gives the corresponding independent test of \(P_+\). When each prime of both endpoints splits in \(M_0\), all are \(1\bmod4\); reciprocity means the reverse matrix of signs is \(C^{\mathsf t}\), with the exponents now taken from \(a\).

## Families where only the cross signs force the exclusion

For every \(n\ge2\), choose \(n\) distinct primes in each of \(a,b\) with all primes splitting completely in \(M_0\) and all multiplicities odd. Prescribe their pairwise signs to be positive within either endpoint. Between the endpoints require \(C\) to have ones exactly in positions \((i,i),(i,i+1)\) with cyclic indices \(i\bmod n\). For \(n=2\) this is the \(2\times2\) all-ones matrix. For every \(n\), the equations \(Cv=0\) equate consecutive entries of \(v\); the transpose has the same property. All row and column sums vanish. Consequently both total-block Jacobi tests \(C\mathbf1=C^{\mathsf t}\mathbf1=0\) pass and all within-endpoint quartic equations are empty after their right sides vanish. Yet (3) and its transpose exclude the two original halves separately. These exclusions work for arbitrarily many prime divisors on either side, without determining the original half index.

Such prescriptions occur even when every prime is required to split completely in any further prescribed finite Galois extension \(L/\mathbf Q\), for instance one containing \(\mu_{24P}\), rational \(P\)-th roots of \(2,3\) together with their conjugates, and the fixed division fields of the opposite-trace tests. Replace \(L\) by its compositum with \(M_0\). Select each prime to split in \(L\), avoiding its discriminant and all previous primes. At any step, the multiquadratic extension generated by square roots of the previously chosen primes is linearly disjoint from \(L\): each nontrivial quadratic subfield ramifies at a previously chosen odd prime unramified in \(L\). In the joint Galois group one may therefore prescribe an arbitrary vector of quadratic signs together with trivial action on \(L\). Chebotarev and quadratic reciprocity realize the next row of signs, and induction gives all \(2n\) distinct primes. This supplies actual integer endpoints passing the specified individual and within-endpoint tests. The conclusion is the obstruction to a rational half if the original parameter uses those endpoints.


## Verification and relation to the existing tests

The root \(\rho\) is selected by the actual opposite-pole row and the actual ratio \(y/(3^t x)\). Both quadratic symbols in (1) use that one root. The displayed identity \((\rho^2+1)(\rho^2-1)=2\) is valid because \(\rho^4=3\), and all factors being reduced are units at the chosen prime. Taking an arbitrary root independently for the two block tests would lose this necessary condition.

In the splitting case the two equations are \(Cw=0\) and \(C(wv)=0\), retaining the parity of each actual exponent. For odd multiplicities the cyclic incidence matrix has kernel exactly the constant vectors: its equations equate each consecutive pair, also for the two-by-two all-ones case. The transpose has the same kernel. Consequently both total Jacobi equations can hold even though neither endpoint has an allowed nonconstant partition.

The Chebotarev construction produces integer supports on which the stated necessary tests have the claimed behavior. At each selection step the new multiquadratic extension is disjoint from the prescribed fixed field because every nontrivial quadratic subfield ramifies at a previously chosen prime unramified in that field. This justifies all independent sign prescriptions and preserves the chosen splitting conditions. The application to the original half is the implication proved in (1)--(3); the constructed supports are not an assertion that exceptional elliptic curves with those supports exist.
