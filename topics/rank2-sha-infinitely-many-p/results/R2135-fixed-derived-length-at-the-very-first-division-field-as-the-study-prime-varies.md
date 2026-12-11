# R2135 — Fixed derived length at the very first division field as the study prime varies

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-fixed-derived-length-at-the-very-first-division-field-as-the-study-prime-varies.md)。以下保留全部证明正文。

# Fixed derived length at the very first division field as the study prime varies

Use $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, one CM orientation $T=\mathcal O(\psi)$, its complement $\bar\psi$, coefficient field $F$ and usual corank $r_p$ as in [the fixed-ramification tower](../notes/2026-12-11-a-single-fixed-ramification-tower-in-every-nilpotence-class-forced-by-excess-usual-selmer-rank.md). Put $k=\mathcal O/p$, $\epsilon=\psi\bar\psi$. Let $S$ consist of infinity, the original bad places and the places over $p$.

**Theorem.** For each positive integer $h$ there exist $J=J(h)$ and a finite exceptional set such that at every remaining inert $p>J+2$, if $\Sha(E/\mathbf Q)[p^\infty]$ is infinite, then the usual Hilbert $p$-class field tower of the **first division field** $K(E[p])$ has a finite quotient of derived length greater than $h$. This also holds at remaining split primes $p>J+2$ with $p\nmid a_p(E)^j-1$ for $1\le j\le J$, over both $K(\psi\bmod p)$ and $K(E[p])$. The extra exceptional split primes in $[X,2X]$ number $O_J(\sqrt X)$. The quotients have exponent $p$ and nilpotence class at most $J$. All places over $S_f$ split in the relative extension.

Consequently one $h$ and infinitely many remaining primes with first-layer tower of derived length at most $h$ suffice for the original fixed curve. Positive upper relative density of such split primes suffices before the extra exclusions. No such infinitude of bounded tower lengths has been established.

## A fixed window of integral CM weights

Put $T_j=\mathcal O(\epsilon\psi^{-j})$, $V_j=T_j\otimes F$, $A_j=V_j/T_j$. For each fixed $j\ge2$ the usual torsion Bloch–Kato Selmer group of $A_j$ over $K$ vanishes for all but finitely many rational $p$. Apply Kato, Theorem 14.2(1), p. 235, to the fixed weight-$j+1$ CM theta newform induced by the $j$th power of the Hecke character of $E$. For a critical twist $1\le r\le k_f-1$ with $r\ne k_f/2$, his theorem gives finiteness for every coefficient prime and zero for almost every coefficient prime, for every stable lattice, over any fixed finite abelian extension of $\mathbf Q$. Here $r=1$ and the extension is $K$. Kato uses the inverse arithmetic Frobenius polynomial in §13.3, so on restriction to $K$ the twist contains $\epsilon\psi^{-j}$. Extend coefficients to a fixed number field containing the CM character values. Finite flat scalar extension preserves the local conditions and the asserted vanishing. For large $p$ the restricted integral summands split since their residual characters are distinct by CM inertia for fixed $j$, so an element distinguishing them gives integral projectors. A lattice in a character line is unique up to homothety. This proves the assertion for $A_j$. Remove the finite exceptions for all $2\le j\le J$ together.

For these weights the remaining primes satisfy
$$
 \dim_k H^2_c(G_{K,S},k(\psi^j))=\dim_k H^1(G_{K,S},T_j/p)=1.\tag{1}
$$
The equality is compact-support duality with the finite-field trace pairing at inert primes. At each fixed old bad place $v\nmid p$ pass to a fixed finite extension giving good reduction and exclude primes dividing its degree. Singular inertia classes with divisible coefficients there are controlled by Frobenius invariants in $A_j(-1)$, zero after excluding finitely many $p$ because the fixed eigenvalue of $\psi^{-j}$ has nonzero weight. The unramified part is the full image of the rational unramified classes, since Frobenius on that divisible line either is one or has surjective difference from one. Restriction and averaging descend the assertion. For the unramified global classes away from $S$ the propagated finite condition holds by the same last observation.

At $v\mid p$, both $T_j/p$ and its Tate dual $k(\psi^j)$ have zero invariants. At inert $p$, CM inertia gives the full nonsplit Cartan on $\psi\bmod p$, and its exponents $p+1-j$ and $j$ are nontrivial in this window. At a split place where $\psi$ is ramified up to unramified twist, the inertia exponents are $1-j,j$. At the other place $\epsilon\psi^{-j}$ has nontrivial cyclotomic inertia and the unramified value of $\psi^j$ reduces to $a_p(E)^j\ne1$. Thus $H^0(K,A_j)=0$ and $H^2(K_v,T_j)=0$ by local duality. The group $H^1(K_v,A_j)$ is rational local cohomology modulo a lattice. Its quotient by the propagated finite subspace is cofree of the rational singular dimension. Summed over $v\mid p$ this dimension is one. The labeled Hodge–Tate weights are $j-1,-1$, the local Euler dimensions sum to two, and the Bloch–Kato finite dimensions sum to one in both splitting types.

By vanishing of the torsion Selmer group, $H^1(G_{K,S},A_j)$ embeds in one $F/\mathcal O$. It contains a divisible line since $H^1(G_{K,S},V_j)$ has dimension one by global Euler characteristic, rational Selmer vanishing and the same local upper bound, with compact integral global cohomology finitely generated. Its $p$-torsion therefore has dimension one. Since $H^0(K,A_j)=0$, that torsion is $H^1(G_{K,S},T_j/p)$, proving (1).

The original strict lattice has rank $1+r_p$ and $r_p$ is even. At each $v\in S_f$ the local $H^1(K_v,T)$ is torsion-free for remaining primes. At $p$ use residual inertia or the $j=1$ unit-root exclusion, and at old places exclude the prime divisors of the fixed potential good-reduction weight-one eigenvalues minus one and the degrees used for good reduction. Thus the strict kernel is saturated in the global compact lattice, which is torsion-free by residual invariant vanishing. If $r_p>0$, three strict basis directions reduce to independent elements of $H^1(G_{K,S},k(\psi))$, with local restrictions still coboundaries.

## A uniform truncation degree

Impose at most one homogeneous relation per degree from two through $N$ in the free Lie algebra with three degree-one generators, and truncate there. Lift these relations to the full free Lie algebra and omit the truncation temporarily. The enveloping Hilbert series satisfies coefficientwise
$$
                  H(t)(1-3t+t^2/(1-t))\succeq1
$$
by Golod–Shafarevich, since inserting missing relator counts only increases the left hand side. The reciprocal $(1-t)/(1-2t)^2$ is coefficientwise nonnegative, so the degree-$N$ coefficient is at least $(N+2)2^{N-1}$. Truncating above $N$ preserves it.

A characteristic-independent majorant for three-generated Lie algebras of derived length at most $h$ is obtained from $X_0=3t$ and
$$
              X_{i+1}=X_i^2\prod_{m\ge1}(1-t^m)^{-[t^m]X_i}.
$$
Here $X_i$ bounds generator counts in the $i$th derived ideal. Its derived ideal modulo the next derived ideal is a module over the symmetric algebra of its abelianization, generated by brackets of pairs of generators, by Jacobi. Homogeneous lifts of a basis generate the next derived ideal as a Lie algebra by induction on degree. This proves the recursion. Each $X_i(t)$ converges for every $0<t<1$. With $Y_h=\sum_{i<h}X_i$, PBW bounds the enveloping series of any such solvable algebra by $\prod_m(1-t^m)^{-[t^m]Y_h}$, convergent for every $0<t<1$. Some degree $J=J(h)$ has upper coefficient strictly smaller than $(J+2)2^{J-1}$. The preceding lower bound forces derived length greater than $h$ in that truncation, in every characteristic.

## The group over the first layer

Use three true residual strict coordinates and $p>J+2$. In class $J<p$ the Baker–Campbell–Hausdorff group is defined over $k$ by the Lazard correspondence and has exponent $p$. The actual CM character scales degree $j$ by $\psi^j\bmod p$. The degree-one map is conjugate to the diagonal at $S_f$. At each higher degree retain the earlier homogeneous relations. For the remaining central kernel $W_j$ the obstruction to a lift together with compatible local conjugators lies in $W_j\otimes_k H^2_c(G_{K,S},k(\psi^j))$. Take the multiplication defect of a continuous lift of the global map and compare it locally with lifts conjugate to the diagonal. The local comparison cochains have differential the restricted global defect, and a zero mapping-cone class corrects the global map and conjugators. By (1) killing at most one homogeneous line of $W_j$ suffices. Induction through $J$ realizes the Lie quotient above, with no new ramification.

Over $K(\psi\bmod p)$ the three first coordinates span $k^3$, since any dependence inflates from a group of order prime to $p$. The actual additive image is a $k$-space as the residual scalar image generates $k$. The argument is unchanged over $K(E[p])$, also abelian of degree prime to $p$ over $K$. Under Lazard the logarithm of the image is an $\mathbf F_p$-Lie subalgebra surjecting onto degree one. Brackets of lifts span each successive graded piece over $\mathbf F_p$ because arbitrary $k$-multiples already occur in degree one. Thus the entire group is obtained. Lazard preserves derived length by the subgroup, quotient and abelian-object correspondences. The extension is unramified outside $S$, and its local conjugacies give complete splitting over either first layer at $S_f$.

Finally $|a_p|\le2\sqrt{2X}$ on $[X,2X]$. For each integer $a$ in that range with $a^j\ne1$, at most $O_J(1)$ primes in the interval divide $a^j-1$. The finitely many $j\le J$ cost $O_J(\sqrt X)$ primes. For $a=\pm1$ the ordinary CM Frobenius in $\mathcal O_K$ gives $4p=a^2+3b^2$, $b\in\mathbf Z$, with the same bound.

K. Kato, *p-adic Hodge theory and values of zeta functions of modular forms*, Astérisque 295 (2004), §§13.3, 14.1, Theorem 14.2(1), p. 235 [published proof](https://www.numdam.org/article/AST_2004__295__117_0.pdf).
