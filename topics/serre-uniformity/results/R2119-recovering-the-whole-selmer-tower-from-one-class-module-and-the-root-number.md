# Recovering the whole Selmer tower from one class module and the root number

**Theorem (proved).** Let $E/\mathbf Q$ be non-CM with an actual nonsplit Cartan normalizer level $p^e$ for $p>37$, $e\ge1$. Take any rational quadratic twist $B$ of $E$. Set
$$
 R=\mathbf Z/p^e,\quad V=B[p^e],\quad L=\mathbf Q(V),\quad G=\operatorname{Gal}(L/\mathbf Q).
$$
For integral $j$ form the finite group
$$
                 C_B=\operatorname{Hom}_G(\operatorname{Cl}(L),V).
                                                                  \tag{1}
$$
For arbitrary $j$ use the following replacement of (1). Let $\mathfrak m$ be the product, to exponent one, of the primes of $L$ above true poles. Use the ray class group $\operatorname{Cl}_{\mathfrak m}(L)$. For each $w\mid q$ above a pole let $J_w$ be the image of $L_w^\times$ by local inclusion in the ideles and passage to this ray class group. Let $T_w\subset V$ be the local Tate line for that embedding. Set
$$
 C_B=\{f\in\operatorname{Hom}_G(\operatorname{Cl}_{\mathfrak m}(L),V):
                         f(J_w)\subseteq T_w\text{ for all such }w\}.           \tag{2}
$$
The whole group of local elements, including a uniformizer, is used.

For $1\le i\le e$ let $c_i$ be the number of cyclic summands of $C_B$ of order at least $p^i$. Let $\beta\in\{0,1\}$ be given by $(-1)^\beta=W(B)$. Then **the number of cyclic summands of $\operatorname{Sel}_{p^e}(B/\mathbf Q)$ of order at least $p^i$ is**
$$
                  b_i=c_i+\begin{cases}
                      0&c_i\equiv\beta\bmod 2,\\
                      1&c_i\not\equiv\beta\bmod 2 .
                  \end{cases}                                      \tag{3}
$$
These data also determine all lower groups by truncation. No assumption on the Tate–Shafarevich group is made. When $C_B=0$ one gets the zero group for positive sign and a single cyclic group of order $p^e$ for negative sign. In the latter case the Selmer corank is one and the finite $p$-primary Tate–Shafarevich quotient by its divisible part is zero.

The second twist by the Cartan character has the **same** field $L$ and torsion action after the graph identification. Its formula uses the other Tate lines from the [pole comparison](R2119-selmer-intersection-at-all-true-poles-and-an-every-digit-rank-bound.md). In (2) the intersection of the two modules is obtained by killing all $J_w$, hence is the ordinary class-group module with the prime classes above the poles killed.

## 1. Restriction, including the local group at the coefficient prime

We claim that $C_B[p^i]$ is the kernel of localization at $p$ in $\operatorname{Sel}_{p^i}(B/\mathbf Q)$. Put $V_i=V[p^i]$. The group $G$ contains a central scalar nonidentity modulo $p$: take a nonidentity residual scalar and raise a lift to a sufficiently large power of $p$ to get the scalar Teichmüller lift at the finite level. For existence in the residual group, conjugation by a reflection gives the norm of every rotation as a scalar, and determinants of rotations have index at most two in the cyclotomic image. The central scalar lemma annihilates both $H^1(G,V_i)$ and $H^2(G,V_i)$, since its action on cohomology is trivial and its difference from the identity is invertible on coefficients. Restriction consequently gives
$$
      H^1(\mathbf Q,V_i)\simeq\operatorname{Hom}_{G,\mathrm{cont}}(G_L,V_i).
                                                                  \tag{4}
$$
This works even when $p\mid |G|$.

The decomposition group $D$ at $p$ also has such a scalar. In fact its residual image cannot be contained in the nonsplit Cartan. Otherwise the local image is abelian of order prime to $p$. Wild inertia acts trivially, and Frobenius conjugation on tame inertia forces its image to have exponent dividing $p-1$. Such elements in the nonsplit Cartan are scalar, contradicting surjectivity of the determinant on inertia. Thus a reflection coset is present locally, and the determinant and norm argument works in $D$ itself. In particular
$$
                 V_i^D=0,\qquad H^1(D,V_i)=0.
$$
A homomorphism on the right of (4) unramified over $L$ above $p$ is zero on the entire corresponding local group of $L$: conjugation by the local absolute group acts trivially on the unramified quotient, so its image lies in $V_i^D$. Injectivity of local restriction now gives zero already over $\mathbf Q_p$.

## 2. The other local conditions

At finite places away from $p$ and the poles the inertia action on $V$ has order prime to $p$ by potential good reduction. In the good case the local condition is unramified. In the additive case the whole local $H^1$ is zero by the fixed-vector and local duality argument in [the local comparison](R2119-simultaneous-positive-even-analytic-ranks-on-the-matched-rational-twists.md). In either case unramifiedness after restriction to $L$ is equivalent to the required local condition. For the converse in the good case inertia already acts trivially on $V$.

At a pole $q$ the [two-line calculation](R2119-selmer-intersection-at-all-true-poles-and-an-every-digit-rank-bound.md) gives a decomposition into the Tate line and its complement at the top level, with local image of order prime to $p$ (both characters have order at most two since $q\equiv\varepsilon(q)\bmod p^e$). The Kummer condition at level $i$ is exactly vanishing in the complement. This can be tested after restriction by the prime-to-$p$ local degree. Every resulting homomorphism on the local group of $L$ is at most tamely ramified, since $q\ne p$. Thus the ray modulus of exponent one suffices, and by local reciprocity the test is precisely the inclusion in (2). Archimedean cohomology is zero. Global reciprocity applied to (4) proves the claim for every $i$ using just the one field $L$. The intersection assertion follows since the two lines are complementary, and killing local units and uniformizers kills the ray contribution and the indicated ordinary prime classes.

## 3. Restoring the missing localization

There is no global rational $p$-torsion, and the same is true locally at $p$ by §1. The usual Kummer sequences therefore identify $\operatorname{Sel}_{p^i}$ with the $p^i$-kernel of $\operatorname{Sel}_{p^e}$, and also with the $p^i$-kernel of the infinite Selmer group. Indeed in the exact sequences with the point quotient on the left and the corresponding Tate–Shafarevich kernel on the right, multiplication of point representatives by $p^{e-i}$ identifies the lower point quotient with the $p^i$-kernel in the higher one. Alternatively use the injective cohomology map on torsion inclusion and the compatibility of the maps to $H^1(\mathbf Q,B)$ and its local analogues.

The local point group at $p$ has pro-$p$ completion $\mathbf Z_p$, by its open formal subgroup of rank one and the absence of $p$-torsion. Hence the image $I_i$ of localization in $B(\mathbf Q_p)/p^i$ is cyclic. The maps up by inclusion of torsion send $I_{i-1}$ injectively into $I_i$ by multiplying point representatives by $p$. The maps down by reduction send $I_i$ into $I_{i-1}$ with kernel of size at most $p$. Thus
$$
               0\le\log_p|I_i|-\log_p|I_{i-1}|\le1,\quad I_0=0 .
$$
Taking successive lengths in the exact sequence with kernel $C_B[p^i]$ gives $b_i-c_i\in\{0,1\}$. The Cassels–Tate pairing on the finite quotient by the divisible part and [the parity theorem over $\mathbf Q$](https://doi.org/10.4007/annals.2010.172.567) give $b_i\equiv\beta\bmod2$ at every $i$, as in the pole comparison. This proves (3) and its corollaries. The formula leaves the problem of controlling the specified class modules as both the original curve and the prime vary.
