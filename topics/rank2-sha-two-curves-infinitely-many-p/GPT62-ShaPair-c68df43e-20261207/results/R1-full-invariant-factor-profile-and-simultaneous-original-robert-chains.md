# R1 — Full invariant-factor profile of the actual Robert derivatives, and simultaneous optimal chains for the two split CM sources

**Status: proved intermediate result, using the registered R159 exact index and its canonical derivative normalization.** No new study prime of finite usual primary group is supplied.

## 1. Data and statement

Use the actual objects of [R159](../../Astra-ShaPair-053b0974-20261205/results/R159-the-exact-tame-unit-index-and-the-fourth-local-digit.md) (328d32269d169f533deff37791fa0137f76c5699) and its [two-auxiliary-prime supplement](../../Astra-ShaPair-053b0974-20261205/results/R159-supplement-the-two-auxiliary-prime-test-for-the-usual-primary-group.md) (6ecf3e53e314f33d732ec703b9cc576866479d5b). In particular we do not replace the source by a different Euler system or take new roots in the auxiliary fields.

For either $E_d$, $d=137,219$, a sufficiently large good odd study prime $p$, and $\mathfrak p\mid p$ in $K=\mathbf Q(i)$, set $F=K(E_d[\mathfrak p])$, $\Delta=\operatorname{Gal}(F/K)$ and let $e$ be the idempotent for the faithful CM representation $\chi$. Its coefficient ring $R$ is $\mathbf Z_p$ in the split case, $W(\mathbf F_{p^2})$ in the inert case. Write
$$
 A=e(\operatorname{Cl}(F)\otimes\mathbf Z_p)
   \simeq\bigoplus_{j=1}^r R/p^{\lambda_j}R,\qquad
 \lambda_1\ge\cdots\ge\lambda_r\ge1,\qquad
 \ell=\sum_j\lambda_j.
$$
The list is empty if $A=0$. Choose $M=p^N$ so large that $N>\ell$ and $p^{N-\ell}$ kills the full $p$-part of $\operatorname{Cl}(F)$. Let $\kappa_M(\mathfrak n)$ be the canonical derivative of the same single-smoothed Robert Euler system, with the same smoothing as R159. The permitted squarefree $\mathfrak n$ are supported on primes of $K$ split completely in $F(\mu_M)$, outside the finitely many excluded primes of Rubin's Definition 8.3; additional finite exclusions are permitted. For each prime $\mathfrak q_i\mid\mathfrak n$ choose a prime $\mathfrak Q_i$ over it in $F$, and put $C(\mathfrak n)=\sum_i R\,e[\mathfrak Q_i]\subset A$. The submodule does not depend on which prime above $\mathfrak q_i$ is chosen, since $\Delta$ acts on this summand by units of $R$.

Write $t(\mathfrak n)$ for the additive order of $e\kappa_M(\mathfrak n)$ in $F^\times/(F^\times)^M$ (zero class has order one). Then
$$
 t(\mathfrak n)\le \frac{M}{p^{\operatorname{length}_R(A/C(\mathfrak n))}}. \tag{1}
$$
Consequently the exact maximum for support size at most $k$ is
$$
 \boxed{\ \max_{\omega(\mathfrak n)\le k}t(\mathfrak n)
 =p^{N-\sum_{j>k}\lambda_j}.\ } \tag{2}
$$
An optimal nested chain can achieve (2) at *every* step, and all its successors can be chosen in positive-density sets of permissible auxiliary primes. More generally every chain starting at the original unit and detecting the entire order of the preceding canonical derivative at each new auxiliary prime satisfies equality in (1) at every step, whether or not its classes have maximal order in the current quotient.

For the two original curves simultaneously, suppose $p$ is split and fix the same prime $\mathfrak p$ of $K$. Choose $N$ large enough for both. Then a **single common chain** $\mathfrak n_0=(1),\mathfrak n_1,\ldots$ achieves (2) for both curves at every step, including when their invariant factors or numbers of generators differ. At an arbitrary fixed prefix where the projected derivatives have positive order $t_d>1$, write $B_d=A_d/C_d(\mathfrak n)$, and let $m_d$ be the multiplicity of the largest nonzero invariant factor of $B_d$. Set $b_d=1-p^{-m_d}$ when $B_d\ne0$, and $b_d=1$ when $B_d=0$. Among primes of $K$ split completely in
$$
 B=F_{137}F_{219}(\mu_M)
$$
the exact relative natural and Dirichlet densities of primes that simultaneously detect full preceding order and have maximal possible projected class order in both quotients are
$$
 \boxed{\ (1-1/p)^2 b_{137}b_{219}.\ } \tag{3}
$$
If one preceding class is zero, its factor $1-1/p$ is replaced by 1 for the density statement (though a zero prefix is not asserted to be optimal). These are actual auxiliary prime ideals in Rubin's Euler system, not the marked geometric test primes of R112.

## 2. The arbitrary-prefix upper bound

Use additive notation for the Kummer quotient and let $t_0=M/p^\ell$. R159 gives $t((1))=t_0$, since the original faithful unit generates $p^\ell U$ in the rank-one torsion-free unit lattice. The faithful part of $F^\times\otimes\mathbf Z_p$ has no $p$-torsion: in the split case $\mu_p\not\subset F$; in the inert case the determinant character on $\mu_p$ differs from the faithful CM character. These are the same exclusions and torsion checks as R159.

First, suppose a given prefix $\mathfrak n$ has $t=t(\mathfrak n)<t_0$. Then (1) holds immediately since $\operatorname{length}_R(A/C)\le\ell$. If $t\ge t_0$, it kills the full $p$-class group, by the choice of $N$. If $C=A$, the bound is just $t\le M$. Otherwise choose a nonzero additive functional on $A/(C+pA)$, with values in $\mathbf Z/p\subset\mathbf Z/M$ and extend it to the full ideal class group via $e$. Nakayama ensures such a functional exists. Rubin, Proposition 9.4 (using its two kernel avoidance argument, Lemmas 9.2 and 9.3 and Chebotarev), gives a new permissible prime $\mathfrak q$, a chosen $\mathfrak Q$ above it, for which the functional of $e[\mathfrak Q]$ is nonzero and $\phi_{\mathfrak q}(e\kappa_M(\mathfrak n))$ has entire order $t$. All finitely many existing primes can be avoided.

Put $t'=t(\mathfrak n\mathfrak q)$ and $s=\operatorname{ord}(e[\mathfrak Q]\bmod C)$, both rational powers of $p$. Proposition 8.10(ii) says that the $\mathfrak q$-part of the principal divisor of $e\kappa_M(\mathfrak n\mathfrak q)$ modulo $M$ has order $t$. Hence $t\mid t'$. Write that derivative as $(M/t')\nu$ in the faithful component of the exponent-$M$ quotient, possible by the preceding torsion check (or the free abelian divisor sequence). Its principal divisor modulo $t'$ is supported on the old primes and the new orbit, by Proposition 8.10(i); the new coefficient in the rank-one $R/t'$ ideal orbit has valuation $v_p(t'/t)$. Thus its class in $A/C$ gives
$$
 (t'/t)\,e[\mathfrak Q]=0\quad\bmod C
$$
after removal of a unit. Here reduction of a principal divisor modulo $t'$ gives a genuine relation in $A$ because $t'$ kills $A$. In particular $s\mid t'/t$. This is exactly the divisibility from the proof of Rubin's Theorem 9.5, now starting at an arbitrary prefix rather than the original unit.

Iterate until the chosen projected classes generate $A$: the dimension of the span in $A/pA$ increases each time. If the successive new cyclic quotient orders are $s_i$, their product is $p^{\operatorname{length}_R(A/C)}$ because $R$ is unramified with uniformizer $p$ and the cyclic quotients have lengths $v_p(s_i)$. If $t_{\rm final}$ is the final derivative order, the above divisibilities give
$$
 t\,p^{\operatorname{length}_R(A/C)}
 \mid t_{\rm final}\mid M.
$$
This proves (1) without any assumption that the starting prefix is an optimal chain.

## 3. Attaining the bound and all invariant factors

Start with the original unit, so equality holds in (1) at the empty prefix. Suppose equality holds at a prefix and choose any new permissible prime detecting the entire preceding order. The same divisibility proof gives $t'\ge ts$ where $s$ is the order of the new class in $A/C$. The upper bound (1) for the longer prefix gives
$$
 t'\le M/p^{\operatorname{length}_R(A/C)-v_p(s)}=ts.
$$
Therefore $t'=ts$ exactly. This proves the equality assertion for *all* fully detecting chains, including ones whose projected classes are already in $C$.

For an optimal chain let $B'=A/C\ne0$ have exponent $p^\lambda$. Choose a nonzero additive functional on $p^{\lambda-1}B'$ and compose it with multiplication by $p^{\lambda-1}$ and the projection $A\to B'$. Proposition 9.4 with this functional simultaneously gives entire order detection and a new projected class of order $p^\lambda$ in $B'$. In a direct sum of cyclic modules over a DVR, an element of maximal order has a unit coordinate in a summand of maximal length; elementary automorphisms send it to a generator of such a summand (all other coordinates can be subtracted using maps from this longest summand). The quotient removes exactly one largest invariant factor. Repeat. After $r$ steps the derivative order is $M$, and further full-detection primes exist by Kummer injectivity and Chebotarev even without a nonzero class functional.

For every submodule $C$ generated by at most $k$ elements, its length is at most $\sum_{j\le k}\lambda_j$. One way to see this is to write its invariant factors and note that the injection $C\hookrightarrow A$ induces injections $C[p]\cap p^{j-1}C\hookrightarrow A[p]\cap p^{j-1}A$ for each $j\ge1$. The former dimensions are also bounded by $k$. Summing the minimum of these two dimension bounds over $j$ gives $\sum_{j\le k}\lambda_j$. Apply (1) for the upper bound in (2); the nested chain just constructed attains it. At every step the chosen Frobenius requirements are finite, conjugacy-stable order requirements and at least one conjugacy class satisfies them, so their natural and Dirichlet densities are positive.

This recovers R159's minimum support statement by looking at the first $k$ with maximum order $M$, and recovers the entire Smith profile, not just that first $k$. No comparison with a fictitious primitive Kolyvagin system is needed.

## 4. Simultaneous split prime independence

We now prove (3), not an assumption of independence of the choices at the two curves.

For split $p$, use subscripts $d$ for the fields, faithful characters, and actual preceding derivatives. Both $F_d/K$ are cyclic of degree $p-1$, and unramified at the opposite prime $\bar{\mathfrak p}$ because $E_d[\mathfrak p]$ is étale there (CM ordinary good reduction). Thus $F_{137}F_{219}$ is unramified there and has degree prime to $p$. The extension $K(\mu_M)/K$ is totally ramified at $\bar{\mathfrak p}$, so
$$
 F_{137}F_{219}\cap K(\mu_M)=K.
$$
In particular $\operatorname{Gal}(B/K)$ is abelian and has a cyclotomic subgroup acting trivially on both $F_d$, with every value in $(\mathbf Z/M)^\times$ on $\mu_M$.

Let $H_d/F_d$ be the unramified abelian $p$-extension with Galois group $A_d$, obtained by projecting the Hilbert $p$-class field via $e_d$. It is Galois over $K$, and conjugation on its Galois group over $F_d$ is multiplication by the Teichmüller character $\widetilde\chi_d$. The intersection $H_d\cap B=F_d$: the $p$-part of $B/F_d$ is supplied entirely by the cyclotomic extension and its inertia at the opposite prime contains that $p$-part. Any unramified $p$-quotient is therefore trivial. So $\operatorname{Gal}(H_dB/B)=A_d$, with this same character action.

Let $x_d=e_d\kappa_{d,M}(\mathfrak n)$ and $t_d=\operatorname{ord}(x_d)$. Choose a representative in $F_d^\times$. Its image in $B^\times/(B^\times)^M$ still has order $t_d$: Rubin Lemma 9.3 gives injectivity on adjoining $\mu_M$ to $F_d$, and the further degree dividing $[F_{137}F_{219}:K]$ is prime to $p$, so norm proves injectivity of the second restriction. Let $L_d/B$ be the Kummer extension obtained by adjoining one $M$-th root of the representative. It is cyclic of order $t_d$ and is Galois over $K$, because $x_d$ is an eigenvector in the power quotient and $B$ contains $\mu_M$. The conjugation action on $\operatorname{Gal}(L_d/B)$ is the character $\omega_M\widetilde\chi_d^{-1}$ modulo $t_d$, with $\omega_M$ the cyclotomic character. Indeed Kummer duality is the pairing into $\mu_M$ of the Galois group with the cyclic module spanned by $x_d$; action on its second argument is $\widetilde\chi_d$, action on the value is $\omega_M$.

For these two *specific* curves their CM representations on the same $\mathfrak p$ differ by the quadratic character of $K(\sqrt{30003})/K$, as is seen from the quadratic-twist isomorphism with scale $\sqrt{219/137}$. It commutes with the CM action. The character is nontrivial over $K$ (the primes over 137, for example, have odd valuation in 30003), so the two faithful characters are distinct modulo $p$. Consequently their two Kummer conjugation characters are also distinct modulo $p$. Each class character differs from each Kummer character, since on the cyclotomic subgroup fixing both $F_d$ the former is trivial and the latter has the nontrivial mod-$p$ cyclotomic action. This argument uses $p>3$ and the split case; in the inert case the rational coefficient-conjugate components need not separate this way.

The four fields $H_{137}B,H_{219}B,L_{137},L_{219}$ are jointly linearly disjoint over $B$. For a direct proof, the Galois group of their compositum over $B$ is a subgroup of the product of their four abelian $p$-groups surjecting onto each. It is stable under $\operatorname{Gal}(B/K)$ by normality of the four fields. The action is well defined independently of lifts, since that subgroup is abelian. On its ambient product the prime-to-$p$ subgroup of $\operatorname{Gal}(B/K)$ acts through four distinct characters mod $p$. The corresponding integral idempotents in its $\mathbf Z_p$ group ring separate the four factors. Applying them to the surjecting stable subgroup gives every factor, so the subgroup is the full product. Trivial factors may simply be omitted.

For a prime of $K$ split completely in $B$, Frobenius in this product (after choosing a prime above it) yields the actual class of each $\mathfrak Q_d$ projected to $A_d$ and the two Kummer Frobenius elements. The class coordinate in $A_d/C_d$ has the correct distribution as the image of a uniform element of $A_d$. The Kummer coordinate has full order $t_d$ with probability $1-1/p$ if $t_d>1$. This is exactly the order of the residue of $x_d$ in the exponent-$M$ quotient at that prime; at all its conjugates the order is the same because $x_d$ is an eigenvector. Rubin's $\phi_{\mathfrak q}$ is an isomorphism from the residue quotient to the ideal orbit quotient (Proposition 8.10), so it detects full preceding order precisely on this event, away from the finite set of bad primes and divisors of representatives.

A uniform element of $B_d=A_d/C_d$ has maximal order with probability $1-p^{-m_d}$, since the elements of smaller order are the kernel of multiplication by $p^{\lambda_{\max}-1}$, whose image has size $p^{m_d}$. If $B_d=0$ every element is maximal. These four order conditions are invariant under the full conjugation action, so Chebotarev gives the exact relative density in (3) by counting the four product factors, with no selection of a noncanonical prime required for the event. Excluding finitely many primes does not change it.

In particular, choose a common auxiliary prime meeting these requirements at each prefix of a common chain. It is permissible for both actual Euler systems; section 3 shows both derivative orders are simultaneously optimal. Once one curve's quotient is zero, continue using its full order requirement and the other curve's maximal-class requirement. This proves the simultaneous statement for every finite depth. The positive densities depend on the fixed study prime and on the permitted splitting field; no uniform lower bound among all rational primes as the study prime varies is claimed.

## 5. Scope and remaining gap

This result shows exactly what can be recovered from the *maximum* order of the original derivatives with a prescribed support size, including the simultaneous optimum for the two curves at a fixed split study prime. It does not establish a uniform horizontal upper bound on the number of invariant factors, on the sum of their lengths, or on the usual Selmer coranks as $p$ varies. Even the existence of a two-prime common full-order witness for infinitely many different study primes is still unproved. By R159 it would suffice for whole-primary vanishing on the corresponding curve(s); the present result does not imply this horizontal existence. Inert simultaneous independence is not asserted. The two original usual-Shа objectives remain open.

### References and attribution

- R159 and its supplement, cited above: fixed source, exact single-unit index, minimal support, parity and actual usual local-condition interface. The exact index is reused, not independently reproved here.
- Karl Rubin, *Elliptic Curves with Complex Multiplication and the Conjecture of Birch and Swinnerton-Dyer*, Cetraro lectures, pp. 44–46 (PDF pages 43–45), Lemmas 9.1–9.3, Proposition 9.4, proof of Theorem 9.5; Proposition 8.10 on the exact local derivative formula. Author PDF: https://swc-math.github.io/aws/1999/99RubinCM.pdf . The pages of §9 were reread from the original PDF, including page images.
- The finite Gras equality and the original odd source are used with the precise R159 conventions, not replaced by an assertion of Leopoldt or a new unverified comparison.
