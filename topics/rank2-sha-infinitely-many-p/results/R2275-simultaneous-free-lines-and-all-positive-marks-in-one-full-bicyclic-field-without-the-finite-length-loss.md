# R2275 — Simultaneous free lines and all positive marks in one full bicyclic field without the finite length loss

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-simultaneous-free-lines-and-all-positive-marks-in-one-full-bicyclic-field-without-the-finite-length-loss.md)。以下保留全部证明正文。

# Simultaneous free lines and all positive marks in one full bicyclic field without the finite length loss

Take $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-71})$ or $\mathbf Q(\sqrt{-239})$ and $p$ sufficiently large split in $F$ and the CM field. Put
$$
 T=\Sha(E/\mathbf Q)[p^\infty],\qquad
 T/T_{\rm div}\simeq\bigoplus_{i=1}^h(\mathbf Z/p^{a_i})^2,\qquad
 1\le a_1\le\cdots\le a_h .
$$
Write $n=\delta+2$ for the positive compact Selmer rank, $\delta=\operatorname{corank}T$, $d=n+2h$, $r=d-1$, $c=\lfloor\log_p r\rfloor$. Put $a=a_h$ if $h>0$ and $a=0$ otherwise. Define
$$
            L(j)=j+\sum_{i=1}^h\min(a_i,j)+(n-1)j/2,\qquad
            s_0=1+\lfloor L(\max(0,a-1))\rfloor .
$$
The saturated orbit of $P_D$ means $(\mathbf Q_p[G]P_D)\cap E(D)^\wedge_p$ for the actual conductor Heegner trace to $D$.

**Theorem.** For each $b\ge1$ take
$$
          B=\begin{cases}
            \max(b,s_0+c),& n\le p+1,\\
            \max(b,s_0)+c,& n>p+1.
          \end{cases}                                                \tag{1}
$$
There exists a full-spectrum tame field $D/F$ of group $G=C_{p^B}^2$ in which **every** element of $\operatorname{Sel}_{p^b}(E/\mathbf Q)$ restricts to a finite Kummer class in the saturated orbit of one $P_D$. In particular the whole $T[p^b]$ dies. When $n\le p+1$, one can further take any prescribed integral basis of the positive compact Selmer lattice and any $n$ quotient rows with distinct residual projective directions. In the respective cyclic fields the trace-kernel parameter lines $Y$ are **exactly** the prescribed basis lines modulo $p^B$. This last assertion on the compact lines alone holds at every $B\ge1$.

Thus for $n\le p+1$, at every sufficiently large $b$ the degree is precisely $p^{2b}$, optimal for one saturated orbit if $\delta>0$ by the [two-class lower bound](../notes/2026-12-12-two-independent-original-classes-from-one-abelian-point-orbit-cost-the-product-of-their-orders.md). No smallness condition on the number or lengths of finite pairs is needed. Even for arbitrary $n$, (1) removes the additive loss $w=\sum a_i$ in the deep part of the [Smith filtration construction](../notes/2026-12-12-all-positive-finite-marks-in-one-bicyclic-heegner-orbit-by-the-smith-filtration.md). We use saturation throughout, with no bound here on the denominators of rational orbit operators.

## A linear matrix on the full flag

Start with the large product from the [integral two-direction prescription](../notes/2026-12-12-integral-prescription-of-the-two-first-tame-blocks-with-disjoint-conductors.md). Fix the alternating graph at the origin with finite positive pairs in the indicated order on $U$ of rank $2h$, free positive block $V$ of rank $n$, and the negative coordinate last. Thus its constant positive matrix is $A\oplus0$ with $A=\bigoplus_i p^{a_i}J_2$ on $U$. Use two odd variables $u,v$.

We construct a linear matrix $P=\operatorname{diag}(P_U,P_V)$ in $u,v$. If $n\le p+1$, take the specified free basis and use $P_V$ diagonal with primitive linear forms vanishing respectively at the chosen projective rows. Use integral lifts of those rows and take the forms vanishing on the lifts. They have distinct residual zeros. For $n>p+1$ set
$$
                  P_V=u\,1_n-vD_V
$$
with $D_V$ a lift of a companion matrix of a separable irreducible polynomial of degree $n$ over $\mathbf F_p$. We can take a monic lift and its companion. It splits with distinct residual roots in the unramified extension of degree $n$, and eigenvectors corresponding to all the roots form an integral basis there. These will be **formal** directions only.

If $h>0$ take $P_U=u\,1_{2h}-vD_U$. Use a $2$ by $2$ diagonal block repeated $h$ times in $D_U$, with irreducible quadratic characteristic polynomial modulo $p$, and identity blocks immediately below the diagonal, all other blocks zero. Every suffix starting at a pair stays in that suffix. Its characteristic polynomial is coprime modulo $p$ to the determinant from $V$ in the sense of binary forms. The nonrational choice on $V$ has degree $n>p+1$.

Let $J$ be the alternating matrix of size $d+1$ with all entries above the diagonal one. Prescribe as the initial quadratic block and linear mixed column the entries in
$$
                 \operatorname{diag}(P,1)^{\rm t}
                           J\,\operatorname{diag}(P,1).             \tag{2}
$$
The linear mixed column has independent coefficients: on a split $V$ use any two distinct diagonal factors, and on an irreducible $V$ a dependence would give a residual left eigenvector over the base field. We will vary only the cross terms from $U$ to $V$ by multiples of $p$. As usual the additional wedge with the linear column in the integral prescription is allowed. It disappears on the kernel of that column.

Delete any initial segment of whole finite pairs. On the resulting positive suffix the positive submaximal Pfaffians of (2) are an integral basis of the binary forms in their degree. To prove this, the submatrix on the suffix still has the given shape by the invariant-suffix property. The Pfaffian vector transformation formula gives, for the positive part, $\operatorname{adj}(P)c_0$ using the corresponding smaller $P$, with $c_0$ the positive part of the signed Pfaffian vector of the smaller $J$. Every coordinate of $c_0$ is $1$ or $-1$, since the Pfaffian of an even principal submatrix of $J$ is one by expansion along the first row.

Modulo $p$ the coordinates of the adjugate vector in each block separately form a basis of the forms of degree one less than the block size. For the split block this is evaluation at the distinct zeros of the diagonal factors. For a block $u\,1-vD$ it is cyclicity of the corresponding part of $c_0$ for $D$: a linear functional killing the adjugate vector kills every $D^j c_0$ by expanding the inverse at infinity. Irreducibility proves cyclicity on $V$. On any nonempty finite suffix with $h'$ pairs, the quadratic minimal polynomial $g$ of a diagonal block has $g(D_U)$ strictly lower block triangular with first subdiagonal $g'$ of that block, invertible by separability. Thus $g(D_U)^{h'-1}c_0$ has nonzero last block since the first block is nonzero. Its annihilator is $g^{h'}$, proving cyclicity. In the combined adjugate vector the two lists are multiplied respectively by the determinant of the other block. Their spans have zero intersection by coprimality and the degrees. This proves the full assertion, also when $d>p$.

In particular every nontrivial character of a quotient with these residual blocks has nonzero Pfaffian. For a character of maximal coordinate order $p^j$, both odd coordinates have valuation at least $1/\varphi(p^j)$, with equality in at least one. The two normalized residues give a nonzero projective direction. All finite constant entries have valuation at least one, strictly larger than $2/\varphi(p^j)$, so the initial positive Pfaffians are those of the full residual basis just proved. They have no common nonzero zero. Full spectrum follows by the [actual point theorem](../notes/2026-12-10-the-actual-heegner-point-is-a-unit-times-the-integral-pfaffian-over-every-acyclic-split-field.md).

## Prescribing the compact lines simultaneously

At each of the $n$ free determinant zeros $\rho_i$ choose the corresponding primitive free kernel vector $e_i$ of $P_V(\rho_i)$. These form the given basis in the split case, and can be chosen as a Frobenius orbit forming a basis over the unramified integer ring in the second case. The full positive Pfaffian vector at $\rho_i$ is proportional to $e_i$ by the adjugate formula, and is primitive. The same holds on the free suffix. In particular the linear column $l_i$ is primitive on $V$, annihilates $e_i$, and the alternating quadratic block on $\ker l_i$ has radical precisely $e_i$ modulo $p$. The last rank statement follows by pairing off the pivot of $l_i$ against the negative coordinate. Choose such a pivot in $V$, and on the remaining coordinates use the decomposition
$$
              \ker l_i = U_i\oplus W_i\oplus\langle e_i\rangle ,
$$
where $U_i$ is $U$ corrected by multiples of the free pivot and $W_i$ is a free complement of $e_i$ inside $V\cap\ker l_i$. All choices in the nonsplit case are made on one root and transported by Frobenius. The constant form on $U_i,W_i$ is $A_i=A\oplus0$.

Let $e_i^\vee$ denote the duals of the **common** basis $(e_i)$ of $V$, extended by zero on $U$. Pick a quadratic scalar form $Q_i(u,v)$ with $Q_i(\rho_i)=1$, again compatibly under Frobenius where necessary. Add to the positive quadratic block
$$
                    \sum_i Q_i(u,v)\,\gamma_i\wedge e_i^\vee ,
                             \qquad \gamma_i\in pU^\vee .            \tag{3}
$$
In the nonsplit case take a single $\gamma$ over the unramified integers and use its conjugates. Then the polynomial (3) descends integrally to $\mathbf Z_p$. At $\rho_i$, pairing the modification with $e_i$ in the second slot gives exactly $\gamma_i$ on $U_i$ and zero on $W_i$, since every $e_j$ is in $V$. Other terms can change the complementary block, which stays invertible modulo $p$. Thus there is no residual interpolation loss.

Take a simultaneous congruence-preserving choice of the two exponent rows for these small changes. Here is the detail for the integral prescription. Its equation (2) has a unit Jacobian minor on the first support. Its equation (3), including the wedge variable, has a unit Jacobian minor in the second support and wedge variables once the first support is fixed. Take their combined block triangular minor, hold the other variables fixed, and solve from the same residual point one digit at a time. This gives a section for targets agreeing with (2) of this note modulo $p$, preserving agreement to every precision. The mixed column is unchanged. The possible wedge ambiguity vanishes on $\ker l_i$, including over the unramified extension, so the specified cross column there remains exact.

In the split case substitute the actual cyclic projection of row $\rho_i$ using odd parameters with a single odd variable $z$. In the nonsplit case **after** the two integral exponent rows have been substituted, set $(u,v)=\rho_i z$ as an ordinary linear substitution of formal variables. No powering of a group element by an exponent outside $\mathbf Z_p$ is used. In either case put $t=z^2$. Kill the mixed column away from the fixed free pivot as in the [compact-line construction](../notes/2026-12-12-a-full-cyclic-heegner-field-of-the-exact-order-for-every-divisible-usual-class.md). Use (2) at $\rho_i$ and the fact that $P(\rho_i)e_i=0$ integrally. On the remaining positive block the matrix takes the form
$$
                   \begin{pmatrix}
                       A_i+t C_i(t)&t b_i(t)\\
                        -t b_i(t)^{\rm t}&0
                   \end{pmatrix},
            \qquad C_i(0)\text{ invertible},\qquad
                        b_i(0)=(\gamma_i,0).                        \tag{4}
$$
The last scalar coordinate is along $e_i$. Pivot correction uses a free vector and therefore does not change $A_i$. In particular $A_i$ is singular if $W_i$ is nonempty; this is harmless.

For two choices of the whole input agreeing modulo $p^l$ the coefficients in degree $j$ of $C_i,b_i$ agree to valuation at least $l-\lfloor\log_p(2j+2)\rfloor$. This is estimate (6) of the compact-line construction, applied first to the group powers in the two variables. Ordinary integral linear substitution over the unramified ring costs nothing in this estimate. In the split case the two successive group substitutions can be composed into one exponent row.

We repeat the contraction briefly to account for the simultaneous changes in (4). Seek kernel coordinates $(t Z_i,1)$, and put $\partial g=(g-g(0))/t$. First solve
$$
           Z_i=-C_i^{-1}\partial b_i-C_i^{-1}A_i\partial Z_i .
$$
The operator in the second term is divisible by $p$, so the series solution is unique. Its constant $Z_i(0)$ preserves all input congruences: in the $j$th iterate contributing to the constant there are $j$ factors $A_i$ and coefficients through at most $j+1$, with $\lfloor\log_p(2j+4)\rfloor\le j$. The remaining condition on all lines at once is
$$
                         (\gamma_i,0)=-A_i Z_i(0).
$$
The last coordinates on the right are identically zero. The first coordinates define a contraction of the product of the $pU^\vee$ spaces because of the additional factor $A$. In the nonsplit case they respect the conjugacy condition and we use that closed subspace. The fixed point gives (4) an exact integral formal kernel with constant $e_i$ after restoring the pivot and negative coordinates. Its $e_i$ coordinate in the adapted basis is one.

In the split case the [cyclic trace comparison](../notes/2026-12-10-exact-largest-cyclic-capitulation-and-smallest-point-norm-at-every-depth.md) now gives $Y_i=\langle e_i\bmod p^B\rangle$ for all $i$: fullness and a coordinate one force this generator over the cyclic order. All these marks are therefore represented in the saturated orbit at full depth, simultaneously.

## Dividing a formal identity without losing the finite half-length

Work in the saturated trace-zero lattice for all nontrivial characters. Its finite Kummer test is the integral orthogonality test of [the close-direction theorem](../notes/2026-12-12-the-entire-saturated-kummer-lattice-on-close-cyclic-directions-and-unequal-orders.md). Explicitly, test the old positive parameter against every integral formal row $\lambda$ with $\lambda f=0$ in the group ring, where $f$ is the Pfaffian vector. This includes all integral annihilators: full spectrum realizes each nontrivial Pfaffian line by points, and at the trivial character $f$ itself vanishes. The test on an original parameter $y$ is exactly $\lambda(0)y=0\bmod p^b$, by the coefficient pairing with the group sum. This description works for the **entire** positive finite kernel, since the proof by orthogonality in the free parameter module does not require $y$ to lift to compact Selmer.

First use the formal directions when $n>p+1$. The coefficient in degree $j\ge1$ of
$$
                         (\lambda f)(\rho_i z)
$$
has valuation at least $B-\lfloor\log_p j\rfloor$. Indeed before the linear substitution $\lambda f$ belongs to the ideal of the two group relations. Their coefficients have exactly this lower bound by binomial expansion in the two original parameters and integral change to odd parameters. At $\rho_i$ write
$$
           f(\rho_i z)=P_i(z) Y_i(z),\qquad
                  Y_i(0)=e_i ,
$$
using the integral kernel above in the original coordinates. This identity follows in the fraction field from rank one, and the scalar is integral by the coordinate one in the adapted basis. Up to a unit it is the Pfaffian deleting that coordinate in the transformed matrix,
$$
               z\operatorname{Pf}(A_i+z^2 C_i(z^2)).
$$
In particular $P_i$ has order $r$ modulo $p$, and its coefficient of degree $r-j$ for $1\le j\le r$ is divisible by $p^{\lceil j/2\rceil}$. Each saving of two degrees in the Pfaffian needs a constant entry of $A_i$, and multiplication by a unit preserves the lower bound.

Write $L_i=\lambda(\rho_i z)Y_i(z)=\sum_{k\ge0}l_k z^k$. We prove $v_p(l_0)\ge B-c$ without dividing by $p^w$. One may use the Weierstrass factor of $P_i$ of degree $r$: dividing out its unit preserves the coefficient lower bounds below degree $r$ and those on the product with $L_i$. Denote the resulting monic polynomial by $z^r+\sum_{j=1}^r u_j z^{r-j}$. Comparison at $z^{r+k}$ gives
$$
   l_k+\sum_{j=1}^r u_j l_{k+j}=b_k,\qquad
      v_p(u_j)\ge\lceil j/2\rceil,\quad
      v_p(b_k)\ge B-\lfloor\log_p(r+k)\rfloor .
$$
Solving by repeated substitution converges coefficientwise since the forward-shift operator on the left after the identity has all entries in $p$. In a term reaching $b_k$ from $l_0$ the product of coefficients has valuation at least $\lceil k/2\rceil$. For $p\ge5$,
$$
            \lfloor\log_p(r+k)\rfloor
                  \le\lfloor\log_p r\rfloor+\lceil k/2\rceil ,
$$
since $r+k\le r(1+k)\le r p^{\lceil k/2\rceil}$. Hence every term is divisible by $p^{B-c}$, proving the claim. This gives the evaluation of $\lambda(0)$ on all $e_i$. They are a basis over the unramified ring, so the same bound holds on $V$ over $\mathbf Z_p$. In the split case the actual cyclic representatives already show $\lambda(0)V\subseteq p^B\mathbf Z_p$.

## The other coordinates

In both cases $\lambda f=0$ in the group ring implies vanishing modulo $(p^{B-c},(u,v)^{r+1})$. Since $B-c\ge s_0$, the first line of the weighted relation estimate (4) in the Smith filtration construction applies, using the binary basis on each suffix proved above. Thus for both coordinates of each finite pair the corresponding positive constant of $\lambda$ is divisible by $p^{a_i}$. To recall why this step has no $b+w$ requirement, normalize the paired constants by subtracting matrix relations and take the smallest surviving valuation $k<a$. Give the variables weight $t/2$ for $t$ just above $k$. The initial Pfaffians then use exactly the constant pairs with $a_i\le k$. The residual relation of weight
$$
             k+\sum_i\min(a_i,t)+(n-1)t/2
$$
would be a nontrivial linear combination of the basis on the remaining suffix, at degree at most $r$. This weight is strictly below $B-c$ by (1) and the definition of $s_0$. Nonconstant multipliers cannot cancel it, by projecting to the odd relation and using $t>k$. This is precisely the paired part of the earlier estimate. Its weaker free bound is replaced here by the cyclic lines or the formal division just proved.

At precision $b$ the two finite coordinates in pair $i$ are killed by $p^{a_i}$, and on the free block the annihilator constants are divisible by $p^b$ by (1). This proves the required orthogonality for every positive original class. Saturation and finite Kummer give the assertion, and representatives at finite precision can be taken in the actual integral trace-zero lattice. Every class in $T[p^b]$ lifts to this positive Selmer group.

The construction attains the two-class degree cost on a single orbit for the entire packet whenever $n\le p+1$ and $b$ is sufficiently large. It controls splitting fields. It does not yet bound the original corank as the study prime varies.