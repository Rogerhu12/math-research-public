# Uniform complete splitting from division on the two fixed non-CM elliptic modular curves

Let $E/\mathbf Q$ be non-CM with an actual sufficiently large exceptional prime $p$. Put $J=j(E)$ and $H=h(J)$. Fix either
$$
                      r=17\qquad\text{or}\qquad r=19.
$$
Let $A_r=X_0(r)$ with origin $\infty$, and let $L_r$ be the original projective $r$-division field. On the $r+1$ lines of $E[r]$ take the points $y_i\in A_r(L_r)$ of the corresponding cyclic isogenies. Put
$$
                  B_i=(r+1)y_i-\sum_jy_j .
$$
These are fixed non-CM elliptic targets. In particular the geometric constants below do not depend on $p$.

**Theorem.** For every sufficiently large original $p$ one has $\operatorname{Gal}(L_r/\mathbf Q)=\mathrm{PGL}_2(\mathbf F_r)$. The actual $B_i$ have precisely the one relation $\sum B_i=0$ over $\mathbf Q$ modulo torsion. Suppose that
$$
                            B_i\in pA_r(L_r)                         \tag{1}
$$
for one, equivalently every, label. Then $H\gg p^2$ and
$$
  \boxed{\displaystyle
     \sum_{\substack{q:\ v_qJ<0\\
        q\text{ not completely split in }L_r\,\mathbf Q(A_r[p])}}
                         (-v_q J)\log q=o(H).}                      \tag{2}
$$
The little-oh is uniform as $p$ grows. No comparison of $H$ with a field or regulator bound is required. In particular outside this exceptional mass one has
$$
 \begin{split}
        rp\mid-v_qJ,\qquad q\equiv1\bmod rp,\qquad
        a_q(A_r)\equiv 2\bmod p,\qquad
        p^2\mid q+1-a_q(A_r),\qquad q\ge(p-1)^2 .
 \end{split}                                                        \tag{3}
$$
If (1) holds on both curves, these conditions hold simultaneously outside $o(H)$ mass. In that case outside the same exceptional mass, $q<p^4/16$ additionally implies $a_q(A_{17})=a_q(A_{19})$. This follows since the two traces are congruent modulo $p^2$ and differ by at most $4\sqrt q$.

## 1. Fixed modular data and independence

The genus formula on $X_0(r)$ gives one in both cases. The modular curve has index $r+1$ and two cusps, and the two elliptic counts are $1+(-1/r)$ and $1+(-3/r)$ in Legendre symbols. Thus its Jacobian is elliptic, new of conductor $r$ and multiplicative there by the prime-level modular description. In particular it is non-CM. The modular $j$-map is finite of fixed degree $r+1$.

For completeness the projective group assertion follows uniformly for these two fixed auxiliary levels. The Borel alternative is impossible by [Lemos, *Some cases of Serre's uniformity problem*, Theorem 1.3](https://arxiv.org/pdf/1808.03110#page=2). If the projective image does not contain $\mathrm{PSL}_2(\mathbf F_r)$, Dickson's classification leaves Cartan normalizers or the exceptional groups. Its determinant modulo squares is onto. Its intersection $G$ with $\mathrm{PSL}_2(\mathbf F_r)$ therefore has order at most $r+1$ prime to $r$: the Cartan normalizers have order $2(r\pm1)$ and among the exceptional groups only $S_4$ admits a quotient of order two.

The resulting fixed modular curves have genus greater than one. Indeed put $D=\mathrm{PSL}_2(\mathbf F_r)$ and $\nu=[D:G]\ge r(r-1)/2$. All cusp cycles have length $r$. The numbers $e_i$ of cosets fixed by the elliptic elements $s_i$ of orders $i=2,3$ are
$$
        e_i=|\operatorname{Cent}_D(s_i)|\,|G\cap s_i^D|/|G|.
$$
The centralizers are at most $r+1$ and $(r+1)/2$ respectively, by the split or nonsplit torus description, allowing inversion for the involution. Since the two classes are disjoint, $e_2/4+e_3/3\le(r+1)/4$. Thus the genus is at least
$$
       1+\nu(1/12-1/(2r))-(r+1)/4>1 .
$$
The full determinant gives connected curves over $\mathbf Q$. By Faltings there are only finitely many rational invariants on the finitely many resulting curves. Each fixed non-CM invariant has only finitely many exceptional primes by Serre's open image theorem and invariance of the projective representations under twisting. This proves the group assertion, since the full determinant modulo squares excludes the index-two projective subgroup.

Take a component $C$ of the full projective basis curve at $r$, over the quadratic determinant field. The point with the given projective marking is defined over $L_r$, of degree at most $r(r^2-1)$. All label maps to $X_0(r)$ are defined on this component. The sum of the $y_i$ as elliptic-curve maps is constant since it is the sum on the fiber of $j:X_0(r)\to\mathbf P^1$, hence factors through the projective line. This constant is torsion by specializing at a cusp and using Manin–Drinfeld. Thus each $B_i$ is a nonconstant fixed map with torsion cusp images.

At the actual point the $B_i$ are nontorsion for sufficiently large $p$. Otherwise bounded degree and Northcott allow only finitely many values, and the maps are finite. This would bound the exceptional $p$ as above. The full projective group is doubly transitive, so its rational augmentation is absolutely irreducible and this proves independence modulo the displayed relation. Taking the first $r$ maps, the induced map $J_C\to A_r^r$ is surjective even geometrically: the endomorphism ring of the non-CM elliptic curve is $\mathbf Z$, so a proper image would give a nonzero integral combination constant on $C$, contradicting independence by the torsion cusp values. Finally $\widehat h(B_i)\ll 1+H$ by height comparison on fixed curves. A nonzero division in (1) gives $H\gg p^2$ by Northcott in the same bounded degree.

## 2. The residue determinant tests with fixed constants

We give the details needed to pass from [the three-dimensional exterior-square argument](R2119-a-large-common-division-of-the-ternary-augmentation-forces-complete-splitting-on-the-pole-mass.md) to these higher-dimensional, fixed targets. Let
$$
  \Gamma=\mathbf Z^{r+1}/\mathbf Z(1,\ldots,1),\qquad
  m=\binom r2 .
$$
Use the first $r$ permutation classes as a basis. Choose a fixed positive integer $c$ killing all cuspidal $B_i$ and put $U_i=cB_i$. Under (1) there are unique $P_i\in A_r(L_r)$ with $pP_i=U_i(x)$ for large $p$, where $x$ is the marked point on $C$. Uniqueness holds by bounded degree and the finiteness of bounded-degree torsion on the fixed curve. In particular the $P_i$ have the exact permutation law and sum zero. Their heights are $O((1+H)/p^2)$.

At a true pole $q$ choose a place above it. By the original Tate test $q\ge2p-1$ and $p\mid-v_q J$. On $C$ the marked point is congruent to a cusp to depth $b_q=-v_q J/r$ since the width is $r$. Thus the $P_i$ are $p$-torsion modulo that depth. Let $\chi_q$ on $\bigwedge^2\Gamma/p$ be the character given on $e_i\wedge e_j$ by the squared Weil pairing of $\overline P_i,\overline P_j$. It is equivariant for the local Galois group. For every fixed nonzero integral wedge $v=(v_{ij})$ we have
$$
                   \sum_{q:\chi_q(v)=1} b_q\log q=o(H).              \tag{4}
$$
Here is the uniform estimate underlying this assertion. Extend the coefficients $v_{ij}$ skew-symmetrically and put $T_j=\sum_i v_{ij}P_i$. At least one is nontorsion, and the heights are $O_v((1+H)/p^2)$. By surjectivity on Jacobians, the bundle
$$
               \bigotimes_{j=1}^r
                       \mathscr P(T_j,U_j(y))^{\otimes2}
$$
on $C$ is nontorsion, where $\mathscr P$ is formed using the canonical principal polarization. At $x$ the two terms for $i,j$ compare $\mathscr P(P_i,pP_j)$ with $\mathscr P(pP_i,P_j)$ by the rigidified isomorphism, raised to $2v_{ij}$. Thus the product gives a norm-one vector specializing to $\chi_q(v)$ up to inversion. As $q\ne p$, when this is one the vector agrees with the cusp rigidification modulo depth $b_q$ itself: the comparison over that truncated ring is a $p$-th root of unity and reduction on these roots is injective.

Use the [line-bundle height lemma](R2119-small-division-points-and-the-total-pole-mass-with-trivial-poincare-pairing.md) on $A_r^r$ as in the three-row proof, with the fixed degree bound $r(r^2-1)$ in place of six and coefficient field containing the determinant field. All data of the lemma except the parameter and the evaluated point are fixed. We get, for each $\epsilon>0$,
$$
      \sum_{\chi_q(v)=1} b_q\log q
            \le\epsilon H+C_{\epsilon,v,r}(1+(1+H)/p^2).
$$
This proves (4), since $p$ grows and $H\gg p^2$ on this branch. No auxiliary coefficient bound depending on the growing level occurs.

## 3. All the permutations and the elliptic torsion

For each nonidentity permutation $\sigma$ in the fixed group, $\bigwedge^2\sigma$ fixes a nonzero integral wedge $u$ and has a nonzero integral difference $w=(\bigwedge^2\sigma-1)v$. Indeed in dimension at least three there is a conjugate eigenvalue pair or a repeated real sign. The exterior-square action cannot be trivial since the original action would have to be scalar $\pm1$, excluded by its permutation trace and faithfulness. These are finitely many fixed tests.

If $\sigma$ occurs in inertia then $\chi_q(w)=1$. If it occurs as Frobenius, either $\chi_q(u)=1$ or this root has exact order $p$, forcing $q\equiv1\bmod p$ and thus $\chi_q(w)=1$. This excludes every nontrivial permutation off a total mass $o(H)$ by (4). Consequently $q$ splits in $L_r$ there. Taking also $v=e_1\wedge e_2$ shows that the reductions of the first two $P_i$ are independent in $A_r[p]$ and rational over the residue field $\mathbf F_q$. Thus Frobenius acts as the identity on the entire $p$-torsion. This proves (2), since $r$ is fixed.

Projective splitting on $E[r]$ forces $q\equiv1\bmod r$ and $r\mid-v_qJ$ by the two Tate characters and the tame translation. The elliptic torsion gives the remaining congruences and divisibility in (3), and the Hasse bound $p^2\le(\sqrt q+1)^2$ gives the size bound.
