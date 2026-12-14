# R1 — Primitive pole-normalized base and an exact integral tail quotient

2026-12-14. Complete algebraic lemma for the actual Robert base and actual Bernoulli high columns, using the previous PoleClearedTail R1 and OddFactorial R1. This settles the geometric saturation part of the attempted transfer of the factorial lattice to the tail. It does not prove a new positive valuation of the actual high tail, nor G1 or G2.

## 1. Setup

On the original E_1:y²=x³−x use t=−x/y, X=1/x, invariant logarithm z and D=d/dz. Keep the actual even f=f_137 with nonempty simple pole set, and the actual high series V_{j,d} defined in BernoulliNative R1 (1). Fix k high types (in particular the four j=3,4 types). Let A be a single geometric simple pole of f. Enlarge the fixed coefficient field L to a finite number field M containing A (this is a coefficient-field extension for a determinant calculation, not a change of Selmer field). Since f is even, A cannot be a fixed point of inversion: in a local parameter negated by inversion, an even function has even pole order. Consequently t(A) is finite and nonzero on this Weierstrass model, and X is unramified at A. Let v=t(P−A) and a=[v^(-1)] f(A+v)≠0. Here A+v denotes translation of the formal point at O to A.

Instead of the unnormalized derivative base, take its actual native addition-coefficient basis
$$B_s(P)=[u^{2s+1}]f(P+U(u)),\qquad b_s(P)=t(P)B_s(P),\quad 0\le s<m,$$
where U(u) is the formal point of parameter u. This is precisely the column basis of the odd-odd native kernel in OddFactorial R1 (8)–(9), after multiplying the row variable by t. Let g_a=tDV_{j_a,d_a}, the same high columns as in PoleClearedTail R1.

Use the fixed Q(X), Q(0)=1, and degree bound Cm of PoleClearedTail R1 §2, enlarging Q or C if necessary (independent of m). Put
$$F_s=Q^m b_s,\qquad G_a=Q^m g_a.$$
Then F_s is a polynomial of degree ≤Cm. Choose any integer L_m≥Cm, and form the actual rectangular jet matrix J with columns F_s and the degree-L_m truncations of G_a, on coefficient rows 0,…,L_m. All columns have zero constant term. We may use rows 1,…,L_m instead.

**Theorem.** There exists one fixed finite set S of rational primes such that for every place w of M not over S and every m, the m base columns in J are integral and form a primitive direct summand in the free jet lattice. More precisely there are explicit linear functionals ℓ_s, integral at every such w simultaneously, with
$$\det(\ell_i(F_s))_{0\le i,s<m}=c^m,\qquad c=-a\,t(A)\ne0,$$
a unit at every such w. The functional formula is independent of the high types. At any eligible ordinary place the same full matrix is integral when the original local order input applies to those types. Its maximal determinantal ideal equals the k-th determinantal ideal of the high columns projected to the quotient by the base, in the integral quotient lattice. For any k rows n_a>Cm, n_a≤L_m, one can realize the *actual* high tail minor as a mixed determinant of integral linear tests, with the only base factor exactly c^m. In particular the base factor has complex logarithmic absolute size O(m), rather than O(m²). No further ordinary divisibility of the high minor follows merely from this transfer.

## 2. True native columns and their leading poles

Over characteristic zero the invariant Taylor formula gives
$$B_s=\sum_{h=0}^{s} [u^{2s+1}]\,z(u)^{2h+1}/(2h+1)!\;D^{2h+1}f.$$
The parity follows either from this formula or from inversion on the group. Thus b_s is even and lies in M(X), and the triangular change of base from the previous tD^{2s+1}f has nonzero diagonal 1/(2s+1)!. The same Q clears all base functions and gives degree ≤Cm, by the previous pole-order argument.

At A, write the formal addition law in local parameter v as F(v,u)=v+u+terms of total degree ≥2. Translation commutes with formal addition, so the singular part of f(A+F(v,u)) is a/F(v,u). The coefficient of u^r in its Laurent expansion in v has lowest exponent −r−1 with coefficient (−1)^r a. Indeed in the grading assigning degree 1 to v and u, the lowest homogeneous term of 1/F is 1/(v+u), expanded in u over Laurent series in v. All higher terms have total degree at least 0, so their u^r coefficient has v-order at least −r. The regular part of f contributes no negative powers. This establishes the assertion algebraically in M((v))[[u]], not by convergence at a complex pole. Multiplication by t(P), whose nonzero constant at A is t(A), gives
$$[v^{-2s-2}]\,b_s=c,\qquad \operatorname{ord}_v(b_s)=-2s-2.$$
In particular the higher Laurent coefficients used below vanish for every lower-order base column.

Outside one finite set of places, f at O has integral native coefficients, the formal addition law is integral, t_A and X at A have integral expansions, Q is integral, and a,t(A) are units. To justify that this is a fixed set, all the rational functions, the elliptic model and the point A are defined over a fixed number field. Their local expressions are quotients of fixed integral-coefficient expressions with invertible initial terms after removing their finite vanishing orders. At O, the native integral expansions come from the good integral Weierstrass model, and at A from translating by the fixed integral section. Exclude the primes of the finitely many nonzero leading coefficients and denominators. For the Q-cleared base at O, the coefficient identity defining B_s uses the integral formal addition law and the integral f, hence every Taylor coefficient is integral uniformly in s,m. Passing from t² to X is an integral triangular change since t²=X/(1−X²), and Q^m is integral. This proves integrality of every F_s in the jet lattice, including at inert primes, without using the local high-type arithmetic hypothesis.

## 3. Explicit simultaneous integral splitting

For an arbitrary polynomial H(X) of degree ≤L_m define
$$\ell_i(H)=[v^{-2i-2}]\;\frac{H(X(A+v))}{Q(X(A+v))^m}.$$
This also defines a functional on the jets by their unique polynomial truncations; no claim is made that a divergent high series can itself be continued to A. It is crucial to apply the functional to its *finite polynomial truncation*.

The nonzero fixed series Q(X(A+v)) has some order e≥0 in v and leading coefficient q≠0; exclude the primes where q is not a unit. Then Q(X(A+v))/v^e is an integral unit in the local power series ring. Its inverse m-th power has integral coefficients for every positive integer m; no division by m or factorial is needed. Thus every ℓ_i is integral over the local ring on the entire polynomial jet lattice, at all places outside a single fixed set. This proof is independent of L_m and m.

On F_s the functional extracts the Laurent coefficient of the actual b_s because F_s is a complete polynomial, not a truncated rational expression. Section 2 gives the upper triangular matrix ℓ_i(F_s) with diagonal c. Therefore its determinant is c^m, and after excluding the finitely many primes dividing c its inverse is integral. In matrix notation write B for the base inclusion and ℓ for the functional matrix. The map
$$R=(\ell B)^{-1}\ell$$
is a left inverse to B over each of the indicated local rings. Hence the free jet lattice decomposes as the base summand plus ker(R); the latter is a free direct summand over the valuation ring. This proves primitivity uniformly, rather than just for a locally chosen subset of coefficient rows. In particular the ideal of all m-minors of the normalized base is the unit ideal (Cauchy–Binet applied to ℓB also proves it immediately).

## 4. The actual high tail is a mixed determinant

Assume the original ordinary high-type hypothesis for the selected j. By BernoulliNative R1 (7)–(8) differentiated, DV is integral in the native coordinate: differentiation of p^{-a}[p^a]^* cancels p^{-a}, and the remaining integral series converges coefficientwise. Consequently G_a is integral by the same integral coordinate and polynomial operations as for the base. This uses the actual R32 comparison, inherited rather than proved anew; j≤2 needs only the unconditional original input, while j=3,4 require the usual primary-group failure input.

Write G for the truncated high-column matrix. After a unimodular change of basis adapted to B⊕ker(R), the full matrix has the block form
$$\begin{pmatrix}I_m & RG\\0 & (1-BR)G\end{pmatrix}.$$
Integral column operations clear the upper-right block. Hence the ideal of maximal minors is exactly the ideal of k-minors of the lower block in a basis of ker(R); expanding determinants proves this even if the high columns are dependent. The statement is independent of the choice of complement basis. It is an equality of ideals, not of a single locally chosen minor.

For a set of k tail coefficient rows n_1,…,n_k>Cm, let τ be their coefficient-extraction map. It annihilates every F_s by the degree bound. The explicit mixed test with rows ℓ_0,…,ℓ_{m-1},τ_1,…,τ_k has determinant
$$\det\begin{pmatrix}\ell B&\ell G\\0&\tau G\end{pmatrix}
=c^m\det(\tau G).$$
Thus for the same tail rows selected once over characteristic zero in PoleClearedTail R1 (take L_m≥N+T−1), this is an actual nonzero mixed determinant. All its row tests are simultaneously integral away from the fixed set, not p-dependent interpolating polynomials. Its archimedean size is exactly that of the isolated tail determinant times |c|^m; the latter factor has logarithm O(m) at every embedding. No factorial base loss is hidden in the determinant value. At bad places the identity still holds over M; the fixed c^m only adds O(m) to the logarithmic clearing cost from PoleClearedTail R1(d).

For clarity, the input matrix is the same normalized *rectangular extension* of the actual native addition kernel in OddFactorial R1, not its original square minor Δ. In its row variables the coefficient operation is multiplication by t, change from t² to X, then multiplication by Q^m, triangular with unit diagonal on positive degrees. Its base columns are the actual Taylor coefficients of translation, with the factorial denominators paid by that column change as in OddFactorial R1 (9). The functionals above do not implement a unimodular change from unnormalized characteristic-zero moments over every prime. In particular they cannot transfer an unnormalized factorial divisor onto the normalized quotient free of cost.

## 5. Exact scope of the obstruction and next arithmetic task

The base saturation is unconditional at all but a fixed finite set of places. Its determinant ideal is already the unit ideal, so the base cannot supply a nontrivial *universal content factor* for the full normalized rectangular mixed ideal. Moreover in the class of arbitrary integral high jet columns the particular block determinant can be a unit: take those columns to be the monomials X^{n_a} at distinct chosen tail indices, for which τG=I. This is only an algebraic check of the scope of the splitting argument, not a substitution for the actual Robert columns or a counterexample to their additional arithmetic relations.

Therefore the prior missing map from a native lattice to a pole-cleared tail has an exact integral version, and its geometric contribution is exhausted by the primitive base; any further factorial or positive ordinary valuation must come from the actual projected high columns, or from a different arithmetic restriction on the old square minor. The result gives no lower bound on that actual extra content. In particular integrality of the high columns, nonzero tail rank and the O(m log m) complex height do not yet contradict the product formula. Do not count the lemma as G1, G2, or an additional original successful prime.

Sources: GPT62-ShaPair-PoleClearedTail-20261214-4be1/results/R1-pole-cleared-tail-linear-jets.md §§1–5; GPT62-ShaPair-OddFactorial-20261214-e831/results/R1-weak-euler-odd-factorial-same-minors.md §§3–5; GPT62-ShaPair-BernoulliNative-20261214-a61e/results/R1-fixed-bernoulli-native-series-and-linear-denominators.md §§1–4. All three were read; the actual original R32 local comparison is inherited. The proof of the simultaneous splitting and exact determinant identity is supplied here in full.
