# Infinitely many independent actual anti-invariant CM unit values with positive odd binary sign

**Theorem (proved).** Let $E/\mathbf Q$ be non-CM with an actual nonsplit-normalizer prime $p>37$ and sign field $K$. Assume the sign character on $E[2]$ is trivial or cuts out a real quadratic field $k$ of odd discriminant. In the trivial case put $k=\mathbf Q$. Equivalently the sign square class $j(E)-1728$ is positive with trivial or odd-discriminant quadratic field.

On the oriented nonsplit Cartan curve add an isomorphism $\iota:E[2]\to A[2]$ to the variable elliptic curve $A$, and take the smooth projective modular curve $Z$ over $\mathbf Q$ so obtained. Let $w$ reverse the Cartan orientation and keep the binary marking. The original point $P=(E,\mathrm{id},T)$ is over $K$ with $P^c=wP$, for either choice of the trace-zero Cartan generator of prescribed nonsquare square. Then there exist infinitely many functions $f_j\in\mathbf Q(Z)^\times$ supported in divisor on CM points only, such that
$$
                  \frac{f_j(P)}{f_j(wP)}\in K^\times
$$
are multiplicatively independent, even modulo $\mathbf Q^\times$. They all have norm one. This differs from the [simultaneous reversal identity without the auxiliary marking](R2119-complex-conjugation-and-simultaneous-reversal-on-all-oriented-cm-orbits.md). The conclusion is about the original point, not just the ranks of groups of functions.

Here geometrically $Z$ is the compactification of the simultaneous full binary and Cartan marking problem. It is connected by the Chinese remainder theorem on the geometric special-linear groups, since at two the full basis has unique Weil pairing and at $p$ the Cartan determinant is onto. Equivalently normalize the corresponding fibre product over the $j$-line. Over $j\ne0,1728,\infty$ the moduli description is unambiguous, with residual automorphism $-1$ acting trivially on the specified data.

## 1. Ordinary reductions with three local requirements

Let $S$ consist of $2,p$ and the odd primes dividing $\operatorname{disc} k$. There are arbitrarily large good primes $q$ splitting in $K$ at which the ordinary reduction $E_q$ has geometric endomorphism order $\mathcal O$ with fraction field $M$ and these properties:

* $\mathcal O/2=\mathbf F_4$,
* $\mathcal O/r$ is the algebra of dual numbers over $\mathbf F_r$ for each odd $r\mid\operatorname{disc}k$,
* if $p\nmid\operatorname{disc}k$ then the algebra $\mathcal O/p$ is split, and relative to its two eigenlines the specialized operator $T$ has nonzero diagonal coefficient.

Indeed by Serre's adelic open image theorem for the fixed non-CM curve the simultaneous image at $S$ contains a product of principal congruence groups. Choose $a_\ell$ sufficiently large at each $\ell\in S$, at least two at $2$. Prescribe Frobenius in the congruence class
$$
                 1+\ell^{a_\ell} U_\ell \bmod \ell^{a_\ell+1}.
$$
At two take $U_2$ irreducible modulo two. At the odd primes of the discriminant use a single nontrivial Jordan block. At $p$ when $p\nmid\operatorname{disc}k$ use a split regular matrix whose eigenlines give the required coefficient: choose a basis with first vector $v$ and second vector $Tv-v$, for example. Chebotarev applies to a simultaneous conjugacy class. At $p$ conjugation by the original image preserves $T$ up to sign, so the nonzero diagonal condition is preserved. These primes split in $K$ since Frobenius is the identity on $E[p]$. The trace at $q$ is $2\bmod4$, hence nonzero, and $q$ is ordinary by Hasse for $q>3$.

For clarity, at a prime $p$ **also** dividing $\operatorname{disc} k$ use the following replacement for the third requirement instead of prescribing a split algebra. Take a nonzero nilpotent Jordan block at $p$ as at the other odd discriminant primes. In a basis with that block strictly upper triangular, the lower-left entry of $T$ is nonzero since $T$ has no rational eigenline. Throughout the proof this gives the alternative third requirement of a dual-number algebra with this nonzero entry. No unramifiedness of $k$ at $p$ is required.

By the finite-field Tate theorem the order tensored at each $\ell$ is the centralizer of Frobenius on the Tate lattice: all geometric endomorphisms in the ordinary case are already defined over the prime field since the endomorphism algebra is commutative. Subtracting the identity and dividing the matrix by $\ell^{a_\ell}$ leaves the same centralizer. This normalized matrix has nonscalar reduction and hence a cyclic vector lifting one in the residue module. Its integral centralizer is exactly the algebra it generates, giving all the assertions on reduction of the order. We omit the finitely many primes at which $j(E)$ specializes to a special or infinite value.

## 2. The two closed orbits

Take the canonical CM lift of $E_q$, transporting both prime-to-$q$ markings by étaleness, and denote the resulting point of $Z$ by $x$. The canonical lift of an ordinary elliptic curve lifts its full geometric endomorphism ring, so the CM order is $\mathcal O$. In particular its discriminant is odd. We show that $x,wx$ are in **different** rational closed-point orbits.

The ring class field $H_\mathcal O$ of $M$ contains $k$. Indeed the quadratic character of $k$ pulled back by the idele norm to $M$ is trivial on every local order unit. At odd primes $r$ of its conductor it is the quadratic residue symbol on units, and the norm of an order unit reduces to a square by the dual-number condition, including the alternative at $p$. At all other finite primes it is unramified. It is trivial at infinity since norms there are positive. The assertion follows by ring class reciprocity.

Conjugate to the principal CM lattice, whose invariant $j_0$ is real. Its order has discriminant congruent to one modulo four. On two-torsion complex conjugation acts by the nontrivial bar involution on $\mathbf F_4$, hence as a transposition. The linear order units at two have order three after reduction and act by even permutations. Consequently any element fixing $j_0$ and acting nontrivially on $M$ acts by an odd permutation on this CM two-torsion. Indeed the action is semilinear, and the same holds if one composes the identification with an automorphism of the CM curve. In contrast its action on $E[2]$ is even: the ring class field is $M(j_0)$, so the restriction of such an element to it agrees with complex conjugation, fixing the real subfield $k$. Thus such an element cannot respect the binary marking.

An element fixing $j_0$ and acting trivially on $M$ acts on the CM $p$-torsion by an order unit. In the split case conjugation by it preserves the diagonal entries of $T$, hence cannot reverse $T$. In the dual-number case conjugation by an invertible upper triangular matrix with equal diagonal entries preserves the lower-left entry, again preventing reversal. These nonvanishing tests persist upon passage to the principal conjugate since the CM algebra and the marking are transported together. Automorphisms of the CM curve belong to the same unit group. This proves the orbit assertion.

## 3. Independent intersection coordinates and actual values

Write $D_q$ for the sum of the geometric points in the rational orbit of $x$ minus the corresponding sum for $wx$. This is a rational degree-zero divisor with $wD_q=-D_q$. Fix the place of $K$ used in the lift. At this place $P$ meets the positive part and misses the negative part. To verify the second assertion, any conjugate of $wx$ reducing to this same marked point would also be a canonical lift there. Indeed its CM order is the same $\mathcal O$, maximal at $q$ since the ordinary Frobenius discriminant is prime to $q$. In the ordinary deformation theory the lifted order is then split maximal at $q$, so the two idempotents of $\mathcal O\otimes\mathbf Z_q$ split the connected-étale extension of the deformed $q$-divisible group. This is the unique canonical deformation by Serre–Tate theory. Good reduction and the comparison can be taken after a finite local extension. The prime-to-$q$ markings lift uniquely as well. This would identify the two geometric points in characteristic zero, contrary to §2. All intersections are at good nonstacky coarse points; one can work on the smooth model at primes outside a fixed finite set, with geometrically integral special fibre.

Choose the $q_i$ successively so that $P,wP$ miss the supports of every earlier $D_{q_j}$ at $q_i$. This excludes finitely many primes at each step since the original invariant is non-CM. The intersection numbers with $P$ at the chosen places give a triangular array with nonzero diagonal. In particular the $D_{q_i}$ are independent. The kernel of
$$
     \bigoplus_i \mathbf Z D_{q_i}\longrightarrow \operatorname{Jac}(Z)(\mathbf Q)
$$
has infinite rank by Mordell–Weil. Each element of the kernel is the divisor of a rational function over $\mathbf Q$, by descent or Hilbert 90. For a nonzero combination in this kernel take its largest index $i$. At the chosen place above $q_i$ the difference between the valuations of the function at $P$ and at $wP$ is twice the coefficient there times the positive diagonal intersection number, nonzero. Indeed the involution exchanges the two horizontal parts, and any vertical multiple of the good integral fibre contributes equally to both sections. The place splits in $K$ and the ratio has norm one. Its nonzero valuation therefore precludes membership in $\mathbf Q^\times$. Choosing independent elements of the kernel proves the theorem. This argument supplies new valuations at split primes, without a uniform bound on the indices of the relations in the Jacobian.
