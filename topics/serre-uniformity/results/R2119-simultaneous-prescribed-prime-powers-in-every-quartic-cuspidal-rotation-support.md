# Simultaneous prescribed prime powers in every quartic cuspidal rotation support

**Proved.** Keep the hypotheses of [the individual supercuspidal difference theorem](R2119-rotation-differences-at-every-individual-supercuspidal-form-including-the-quartic-type.md). Assume $J$ nonintegral and the prescribed $f$ has quartic label at $p$. Write $n=p+1$, let $T$ be the rotation group of order $n$, and $S_f$ the actual support for this one embedding. For any set $\mathcal P$ of $s\ge1$ distinct prime divisors of $n$ write $B_0=1$, $D_0=0$ and $B_{j+1}=B_j(1+2B_j)$, $D_{j+1}=D_j+2B_j$. If
$$
                             D_{2^s-1}+2<p                         \tag{1}
$$
there exists a **single** $\nu\in S_f$ with
$$
             v_\ell(\operatorname{ord}\nu)=v_\ell(n)
                                 \quad(\ell\in\mathcal P).             \tag{2}
$$
In particular any two prime divisors can be specified together for every $p>52$. If (1) holds for $s=\omega(n)$ then a primitive rotation occurs.

For the Gross theta systems of [the class twist theorem](R2119-one-rotation-order-for-all-ideal-class-twists-of-the-gross-system.md) the resulting order $m$ works simultaneously for all $2^e h$ forms in that theorem and for **every** character of order $m$. In particular if $3\mid n$ and $p>52$ one can obtain such an $m$ with full three-primary part and $m\gg\log n$: include the prime carrying the largest prime power dividing $n$. That power is $\gg\log n$ since $n$ divides the lcm of all integers up to the power, by Chebyshev's estimate. For (1) with all prime divisors this gives an entire primitive family of simultaneous central zeros.

## 1. Sparse relations in the odd model

Fix any pole $q$, use the leading $U$-eigenvector $w$ in the residue field of characteristic $q$ and the odd-function model of [§4 of the supercuspidal theorem](R2119-rotation-differences-at-every-individual-supercuspidal-form-including-the-quartic-type.md). Thus $w$ on the first summand is supported at $\{1,-1\}$, with values $1,-1$. The two summands are interchanged by nonsquare determinant. The character $\psi$ in the model is a fixed nontrivial additive character of $\mathbf F_p$ with values in the coefficient field.

We prove that a relation among $m$ distinct translates $t w$, $t\in T$, is impossible if $D_{m-1}+2<p$. Translating a hypothetical relation from any nonzero term, include the identity with nonzero coefficient and restrict to the first summand. Only the square-determinant terms survive. Each such term except the identity is a sum of at most two functions of the form
$$
                              c\,\psi(Ax^2+Bx)
$$
with one common quadratic coefficient $A$ for the term. Indeed only the identity in $T$ fixes infinity, and the Bruhat decomposition with nonzero lower-left entry applies. The rightmost translation scales $w$ by a scalar, the Weyl matrix gives two opposite exponentials, and the remaining dilation and translation give the displayed form by the explicit formulas there.

Let $R$ act by $Rf(x)=f(x+1)$ and let $M_A$ be multiplication by $\psi(Ax^2)$. Remove the nonidentity terms successively. After $j$ steps each remaining term is a sum of at most $2B_j$ functions with its original quadratic coefficient and possibly different linear coefficients. For the next term let $A$ be that quadratic coefficient and $\mathcal B$ the set of current linear coefficients. Apply
$$
               M_A\prod_{b\in\mathcal B}(R-\psi(b))M_A^{-1}.
$$
This kills the whole term. For a term with quadratic coefficient $C$ a summand with shift $i$ merely adds $2(C-A)i$ to its linear coefficient, up to a constant multiplier. Thus the number of frequencies increases by a factor at most $1+2B_j$, giving the stated recurrence. Already killed terms remain zero. The total order in forward shifts used is at most $D_j$ after $j$ steps. The coefficient of the shift by zero is always a nonzero scalar, including after composition, as all shifts are forward and the total is less than $p$.

If $D_{m-1}+2<p$, at the argument $x=1$ the contribution of the initial odd function survives. The positive shifts have size at most $D_{m-1}<p-2$, so neither $1$ nor $-1$ is reached by any of them. The shift-zero coefficient is nonzero. This contradicts the putative relation and proves the independence assertion.

## 2. Imposing the prime powers

For each $\ell\in\mathcal P$ choose $t_\ell\in T$ of order $\ell$. The expansion of $\prod_{\ell\in\mathcal P}(1-t_\ell)$ contains $2^s$ distinct terms, since the selected cyclic subgroups have relatively prime orders. Under (1) this operator does not annihilate $w$. The torus action is semisimple in the residue field, and the eigenvalue on a character is nonzero exactly under (2). Transfer to the actual point follows by [the leading functional argument, §2](R2119-a-full-rotation-difference-set-for-each-individual-principal-or-steinberg-form-at-one-original-pole.md). For two primes $D_3=2+6+42=50$. Finally the canonical systems have this quartic type and their entire order sets agree by the class twist theorem. This proves all the assertions. The recurrence is independent of $E$ and $q$, but does not in general allow the number of prescribed primes to grow as fast as $\omega(n)$.
