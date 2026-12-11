# Matched pole mass for zero ternary Kummer classes

**Proved.** Let $(E,p)$ be an original sufficiently large non-CM exceptional pair. Put
$$
 J=j(E)=A/B,\qquad (A,B)=1,\quad B>0,\qquad H=h(J),
$$
and let $K$ be the actual nonsplit Cartan quadratic field. Let $M$ be the field of the four projective three-isogeny lines. Use the four values $t_i$ and the normalized cusp coordinates $u_{ijk}$ of
[the ternary cross-ratio detection theorem](R2119-ternary-cross-ratios-detect-every-integral-original-point.md).

Assume that every $t_i/t_j$ is a $p$-th power in $M$. There is a set $\mathcal S_3$ of true denominator primes of $J$ such that
$$
 \sum_{\substack{q\mid B\\q\notin\mathcal S_3}}
                    (-v_qJ)\log q\le6H/p+O(1).                    \tag{1}
$$
Every $q\in\mathcal S_3$ satisfies all of the following conditions.

* $M/\mathbf Q$ is unramified at $q$.
* $3p\mid-v_q(J)$.
* With $\chi_{-3}$ the character of $\mathbf Q(\sqrt{-3})$,
  $$
               q\bmod p=\chi_{-3}(q)=\chi_K(q)\in\{1,-1\}.         \tag{2}
  $$
* Frobenius on the four three-isogeny lines is the identity when $q\equiv1\pmod p$ and a transposition when $q\equiv-1\pmod p$.

The constants are absolute, independent of the degree, discriminant and class groups of the actual field $M$. Moreover
$$
               \sum_{q\in\mathcal S_3}(-v_qJ)\log q
                          \ge(1-O(\log(2p)/p))H.                  \tag{3}
$$

If the two original Legendre classes also vanish over $\mathbf Q(E[2])$, then outside pole mass at most $8H/p+O(1)$ both division fields are unramified, the pole order is divisible by $6p$, and
$$
                 q\bmod p=\chi_2(q)=\chi_{-3}(q)=\chi_K(q).        \tag{4}
$$
Here $\chi_2$ is the sign character on the three nonzero two-torsion points.

## 1. The bounded-degree roots

By equations (4)–(6) of the ternary detection theorem, the assumed vanishing gives
$$
                       u_{ijk},\,1-u_{ijk}\in M^{\times p}
$$
for every ordered triple of distinct cusp labels. There are twenty-four such coordinates, and
$$
                     h(u_{ijk})=H/12+O(1).                        \tag{5}
$$
Since $[M:\mathbf Q]\le24<p-1$, each nonzero value has a unique $p$-th root in $M$.

The same archimedean proof as in that theorem applies without assuming $J$ integral. It gives
$$
                    W_\infty=\log^+|J|
                                  \ll(1+H/p)\log(2p).             \tag{6}
$$
The only inputs are the fixed degree-twelve $j$-map, its cusp widths three, and the bounded-degree two-logarithm estimate.

## 2. Three residue values above a pole

Every true pole of the original exceptional curve satisfies $q\ne p$ and
$q\equiv\pm1\pmod p$. For large $p$ these primes are at least five. Fix a place $w$ of $M$ above such a prime, with normalized valuation $v_w(q)=1$.

The full three-level point specializes to one of the four cusps, say $c_i$. For distinct $k,j$ among the other three labels, put
$$
                         a_{kj}=u_{kji}.
$$
It has value one at $c_i$, zero at $c_k$ and a pole at $c_j$. Let
$$
                       \delta_{kj}^p=a_{kj},\qquad\delta_{kj}\in M.
$$
Each $\delta_{kj}$ is a unit at $w$, with reduction a $p$-th root of unity. The normalized Möbius functions satisfy the exact identities
$$
                         a_{kj}a_{jl}=a_{kl}.
$$
Uniqueness of their $p$-th roots gives the same identities for the $\delta$'s. Choose a primitive $p$-th root $\zeta$ in the residue algebraic closure. There are consequently three numbers $b_j\in\mathbf F_p$, determined up to common translation, such that
$$
                        \overline{\delta}_{kj}=\zeta^{b_k-b_j}.
                                                                  \tag{7}
$$

Call a pole exceptional for this construction when two of these three values $b_j$ coincide. The condition is independent of the choice of $\zeta$, of the common translation, of the cusp labelling and of the place above $q$. All these changes either scale or translate the three values, or transport them by Galois. Define $\mathcal S_3$ to consist of the other true poles.

## 3. The total exceptional mass

At an exceptional place choose distinct $k,j$ with
$\overline\delta_{kj}=1$. The function $1-a_{kj}$ has a simple zero at $c_i$, while $j$ has a pole of order three there. Since the fixed three-level model has good cusp parameters away from three,
$$
                         -v_qJ=3v_w(1-a_{kj}).
$$
The factorization of $1-\delta_{kj}^p$ and $q\ne p$ give
$$
                v_w(1-a_{kj})=v_w(1-\delta_{kj}).                  \tag{8}
$$
Assign each exceptional place to one such coordinate. Sum (8) with the normalized local height weights. There are twenty-four possible $a_{kj}$, each having height (5), so
$$
 \begin{aligned}
 \sum_{\substack{q\mid B\\q\notin\mathcal S_3}}
                    (-v_qJ)\log q
   &\le3\sum_a h(1-\delta_a)\\
   &\le3\sum_a\{h(\delta_a)+\log2\}\\
   &\le6H/p+O(1).
 \end{aligned}
$$
This proves (1). The estimate uses heights of the actual bounded-degree roots, with no choice of a basis of units.

## 4. Distinct residue values force unramifiedness

Suppose $q\in\mathcal S_3$. Its three $b_j$ are pairwise distinct. The local decomposition group fixes the specialized cusp $c_i$ and permutes the other three labels. The normalized coordinates, and their unique roots, transform by this same permutation.

An inertia element acts trivially on the residue roots of unity, since $q\ne p$. If its permutation on the other three labels is $s$, equation (7) gives
$$
                  b_{s(k)}-b_{s(j)}=b_k-b_j
                         \quad\hbox{for every }k,j.
$$
Thus $b_{s(j)}=b_j+c$ for one common $c\in\mathbf F_p$. A set of three elements of $\mathbf F_p$ cannot be stable under a nonzero translation when $p>3$. Hence $c=0$. Since the three values are distinct, $s$ is the identity. Inertia fixes all four three-isogeny lines, so $M/\mathbf Q$ is unramified at $q$.

Choose now any $u_{ijk}$ vanishing at $c_i$. It is a $p$-th power in $M$, and its valuation is an integer at the now unramified place. Therefore
$$
                         p\mid v_w(u_{ijk}),\qquad
                  -v_qJ=3v_w(u_{ijk})\in3p\mathbf Z.              \tag{9}
$$

## 5. The Frobenius permutation

Frobenius acts on residue roots of unity by raising to the $q$-th power. If its permutation on the other three labels is $s$, the same calculation gives
$$
                            b_{s(j)}=q b_j+c                      \tag{10}
$$
for a common $c$.

When $q\equiv1\pmod p$, the translation argument of §4 makes $c=0$ and $s$ the identity. When $q\equiv-1\pmod p$, (10) is an affine reflection. It has only one fixed point in $\mathbf F_p$. On its stable set of three distinct values it fixes one and exchanges the other two. Thus $s$ is a transposition.

The sign character of the action on the four projective three-lines is the mod-three cyclotomic character, which is $\chi_{-3}$. It follows that
$$
                           q\bmod p=\chi_{-3}(q).
$$
The original Tate representation in the nonsplit normalizer also gives
$q\bmod p=\chi_K(q)$. This proves (2) and the precise Frobenius assertion. Both are statements about the original curve.

## 6. Height mass and simultaneous binary vanishing

For rational $J$,
$$
                                H=\log B+W_\infty.
$$
The original exceptional-height estimate gives $H\gg p$. Equation (6) consequently makes $W_\infty/H=O(\log(2p)/p)$. Removing the exceptional mass from (1) proves (3).

If the two Legendre classes also vanish, apply
[the binary matched-pole theorem](R2119-uniform-height-and-matched-pole-mass-on-the-zero-legendre-kummer-branch.md).
Its exceptional pole mass is at most $2H/p+O(1)$. On the intersection of the two good sets, the pole order is divisible by both $2p$ and $3p$, and both division fields are unramified. Their two Frobenius sign identities yield (4). The union of the two exceptional sets has mass at most $8H/p+O(1)$.

These conclusions leave poles at arbitrarily large primes with the stated signs and divisibilities. The proof supplies no upper bound for that remaining denominator mass.
