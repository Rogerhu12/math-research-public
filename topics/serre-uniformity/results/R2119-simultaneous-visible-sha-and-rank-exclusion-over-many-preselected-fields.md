# Simultaneous visible Sha and rank exclusion over many preselected fields

Fix a sufficiently large prime $p$. For each positive integer $k$ and each $\varepsilon>0$ one can preselect a finite list of disjoint pairs of primes $(r_i,s_i)$, all greater than $p$, such that for **every** actual maximal exceptional pair $(E,p)$ the following holds.

Let $H_i=\mathbf Q(\mathbf P E[r_i],\mathbf P E[s_i])$ and $H$ be their compositum. Among the receiving primes
$$
                 t\not\equiv0,\pm1\bmod p,\qquad q_p(t)\ne0,
$$
a set of relative natural density at least $1-\varepsilon$ has at least $k$ distinct indices with the following properties simultaneously on the receiving fundamental component of $J_t$ over $H$:

* There is no Mordell–Weil multiplicity of $W_i=\mathrm{St}_{r_i}\otimes\mathrm{St}_{s_i}$.
* The actual mixed-square class of that type gives a copy of $W_i$ in $\Sha[p]/p\Sha[p^2]$, visible under the degeneracy map to $J_{r_it}$. These copies sum directly.

Thus the field for the whole assertion may be fixed before varying $t$, once the original pair is given. Its degree is not bounded independently of the desired number of types.

## 1. A positive absolute proportion of spectral choices

Take $s>p$ with $s\equiv-1\bmod(p-1)$, $s\equiv3\bmod4$ and any admissible non-Wieferich residue modulo $p^2$. The first two conditions agree on the common modulus, so arbitrarily large such primes exist by Dirichlet. Choose
$$
      r\equiv1\bmod\operatorname{lcm}(4,p-1,s-1,s+1)
$$
in an admissible class modulo $p^2$, with $r\ge p^5(s+1)^2$. This is compatible since $s\not\equiv\pm1\bmod p$. We can require $\varphi(r+1)/(r+1)>0.45$. To prove this, further require $r\equiv1$ modulo every odd prime up to $B$ except $p$, taking $B$ arbitrarily large after $p,s$ are fixed. The log modulus is $O(B)$ by Chebyshev. By Linnik's theorem on the least prime in an arithmetic progression (for example T. Xylouris, [On Linnik's constant](https://arxiv.org/abs/0906.2749)), choose such an $r$ with $\log r=O(B)$. It tends to infinity by the imposed divisibilities of $r-1$. No odd prime at most $B$ divides $r+1$, including $p$. The remaining prime divisors have reciprocal sum $O(1/\log B)$ by their number. The totient ratio therefore tends to $1/2$. We can repeat these choices avoiding all previous primes.

On the first projective group take generators of nonsplit tori, acting as full cycles. Their proportion is $\varphi(r+1)/(2(r+1))$ by the normalizer order and the unique torus of a generator. On the second group take nonidentity split semisimple elements of odd order. Their proportion is
$$
                     \frac{(s-1)/2-1}{2(s-1)}
$$
by the unique pair of fixed lines and $s\equiv3\bmod4$. Both proportions exceed $1/5$ for our large primes. In the tensor, each eigenvalue is a product of a nonidentity $(r+1)$-st root and a root of odd order dividing $(s-1)/2$. These orders are coprime between the two factors because $\gcd(r+1,s-1)=2$. Also $\gcd(s-1,p-1)=\gcd(r+1,p-1)=2$. Thus the product is never one, and if it is in $\mathbf F_p^\times$ it can only be $-1$. This proves the spectral hypothesis of [the uniform matrix theorem](R2119-uniform-alternating-lift-matrices-and-visible-nondivisible-sha-in-a-fixed-field.md) for every allowed residue of $t$.

## 2. Independence over a common field

All the projective groups have product image. Induct on the number of primes using Goursat: the new nonabelian simple derived group has not occurred, and the new determinant square class has a new ramified prime. The compositum is disjoint from $\mathbf Q(\zeta_{p^2})$ by the same determinant argument and its prime-to-$p$ degree. The $W_i$ inflated to this product are pairwise inequivalent absolutely simple orthogonal modules. Their common Selmer multiplicities are the same as over the individual $H_i$. Indeed taking invariants under the other factors is exact. Kummer conditions descend by restriction and corestriction, and so does being unramified for the residual representation outside $p$, as inertia indices are prime to $p$. These assertions apply as well to the actual receiving Selmer groups at either height by norm on points. Each common dimension $D_i$ is positive even by [the parity theorem](R2119-parity-and-a-second-independent-copy-in-the-common-actual-selmer-space.md).

Fix all Frobenius projections on $H$ and $K_p$ of the uniform matrix theorem and take the indices satisfying Section 1. The alternating forms for these indices are **jointly** uniform. Here are the details that prevent correlations from the shared residual representation. Take the union of their bases and correcting cochains as in §§1–2 of that theorem, working on the common extension unramified over $H$ outside $p$. Over $H\mathbf Q(M)$ the simultaneous translation group projects to the full translation image for each basis: the restriction argument of §1 applies directly with $H$ because $W_i$ is still nontrivial and the field is disjoint from $\mathbf Q(M)$. The simultaneous image is stable under $\operatorname{Gal}(H/\mathbf Q)$ acting independently of $\mathbf Q(M)$. Its distinct isotypic parts are exactly the individual images, since each block has only type $W_i$ and these types are distinct. Thus the needed rational-line translations for any two basis coordinates of one block can be taken zero on every other block. Their commutator changes only that one upper triangular entry over the entire list. The Frobenius count of §3 there now gives all lists of alternating forms equally often in each compatible fiber. The fiber conditions and matrix values are conjugacy invariant, so this counts primes by Chebotarev.

A uniform alternating form in any positive even dimension is nonsingular with probability
$$
              \prod_{j=1}^{D_i/2}(1-p^{1-2j})
                      \ \ge\ 1-\frac{p}{p^2-1}.
$$
Given any allowed cyclotomic data, the spectral events themselves are independent and each has probability greater than $1/25$ by Section 1. Conditioning first on those projections and then using the joint count gives independent success events (spectral choice and nonsingular matrix), each with probability greater than $1/30$. The rank and nondivisibility conclusions now follow from §4 of the uniform matrix theorem. Visibility persists by functoriality of restriction. Nondivisibility also follows by corestriction since the degrees are units modulo $p$.

Partition the chosen list into $k$ groups each of size $m$. The probability of a group with no success is at most $(29/30)^m$. Taking $k(29/30)^m<\varepsilon$ proves the result. These are finite Chebotarev counts for each list. We make no interchange between natural density and a countable intersection of prime sets.
