# R1 — Integral extension across squarefree conductors: limitation of Hecke norm relations alone

2026-12-13. Complete proof of a group-ring extension lemma, an obstruction to a possible analytic route. It does not assert a new system of actual modular symbols and does not prove G1 or G2.

## Statement

Let \(\mathcal Q\) be any set of primes away from the fixed bad conductor. For each \(q\in\mathcal Q\), let \(G_q\) be any quotient of \((\mathbf Z/q)^\times\), for instance its odd-order quotient. For finite \(J\subset\mathcal Q\) put \(G_J=\prod_{q\in J}G_q\), \(R_J=\mathbf Z[G_J]\); the following proof also works over \(\mathbf Z[1/2]\) or with coefficients in a free integral lattice. For \(T\subset J\), let \(\pi_{J,T}\) be the projection and \(\iota_{T,J}\) the section putting identity elements in the omitted factors.

For \(\ell\notin T\), denote the class of \(\ell\) in \(G_T\) by \([\ell]_T\), and put \(P_{\ell,T}=a_\ell-[\ell]_T-[\ell]_T^{-1}\), for any fixed integers \(a_\ell\). These are the usual shape of the squarefree good-prime Mazur–Tate norm factors (a consistent inversion convention does not affect the proof). One can more generally take any family \(P_{\ell,T}\in R_T\) compatible under projections.

Given \(A_\varnothing\) and arbitrary \(A_{\{q\}}\) such that
$$\pi_{\{q\},\varnothing}A_{\{q\}}=P_{q,\varnothing}A_\varnothing,$$
there is an integral family \(A_J\) for every finite \(J\) extending them and satisfying every norm relation
$$\pi_{J,J\setminus\{\ell\}}A_J=P_{\ell,J\setminus\{\ell\}}A_{J\setminus\{\ell\}}.$$
In particular there is no congruence linking the independently chosen prime-level quadratic coefficients as a consequence of these identities alone.

## Proof

Induct on \(|J|\). With all proper subsets constructed, prescribe for every proper \(T\subset J\) the value
$$B_T=\left(\prod_{\ell\in J\setminus T}P_{\ell,T}\right)A_T\in R_T.$$
These are compatible: for \(U\subset T\subsetneq J\), use projection-compatibility of the factors and the inductive norm relations to get \(\pi_{T,U}B_T=B_U\). The group rings are commutative, so the order of factors does not matter.

For \(|J|\ge2\) set
$$A_J=\sum_{T\subsetneq J}(-1)^{|J|-|T|+1}\iota_{T,J}B_T.$$
All maps are integral; this is not a Chinese remainder argument requiring denominators. For any proper \(U\subset J\), project to \(R_U\). For a fixed \(V\subset U\), all terms with \(T\cap U=V\) project to \(\iota_{V,U}B_V\) by compatibility. Their coefficient is
$$\sum_{\substack{W\subset J\setminus U\\ V\cup W\ne J}}(-1)^{|J|-|V|-|W|+1}.$$
If \(V\ne U\) there is no excluded term and the sum is zero by the binomial theorem since \(J\setminus U\ne\varnothing\). If \(V=U\) there is exactly one excluded term, of coefficient \(-1\), so the sum is 1. Thus \(\pi_{J,U}A_J=B_U\) as required. Induction proves simultaneous extension over all finite sets. The set of possible lifts for a given \(J\) is the affine coset of \(\bigcap_{\ell\in J}\ker\pi_{J,J\setminus\{\ell\}}\), which equals \(\bigotimes_{\ell\in J}I_\ell\) under \(R_J=\bigotimes_{\ell\in J}R_\ell\). Indeed split each \(R_\ell=\mathbf Z\,1\oplus I_\ell\) by augmentation; a tensor component survives all kernels precisely when every factor is \(I_\ell\).

The same argument respects any coefficient-lattice grading or conjugation eigenline preserved by the factors. When all groups have odd order and the factors are inversion-invariant, one can also impose inversion invariance on all \(A_J\), provided the supplied prime data have it, since the inclusions commute with inversion and the construction is linear. This assertion concerns inversion invariance without an additional varying functional-equation translate.

## Relevance and exact limit

The previous [open note](../open.md) explicitly constructs at each original auxiliary q an integral element with augmentation and first derivative zero, full S-primary projection zero, and arbitrary prescribed outside-S quadratic coefficient, with at most four grouped nonzero entries for each sign. Taking the difference of two systems, its ground value is zero. R1 extends these freely chosen differences to a compatible family under all squarefree norm relations above, preserving the input at each q. Thus those norm relations, even imposed exactly at every composite auxiliary conductor and with no restrictions on the support of S, do not by themselves resolve the horizontal gap. This is a stronger obstruction than absence of a known norm comparison at one conductor.

This extension need not satisfy the Manin relations, Hecke action on a fixed modular form, bounds at composite conductors, prime-power recurrences, or signed functional equations with varying translations. It is not an alternative family of genuine Mazur–Tate elements. The original weak-vanishing/Fitting constraints may force further conditions. A successful use of genuine automorphy must go beyond the displayed projective norm identities, e.g. a quantitative integral constraint linking the actual lifts and the individual modular symbols. We do not assert that such a constraint is impossible. No new successful prime is proved.
