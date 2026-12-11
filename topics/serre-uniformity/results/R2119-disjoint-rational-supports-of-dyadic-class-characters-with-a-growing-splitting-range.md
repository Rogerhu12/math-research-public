# Disjoint rational supports of dyadic class characters with a growing splitting range

Let $E/\mathbf Q$ be non-CM with an actual nonsplit-normalizer prime $p>37$. Write $\chi$ for the sign of the imaginary rotation field $K=\mathbf Q(\sqrt\kappa)$, with squarefree $\kappa<0$. Write $J=j(E)$, $S$ for its true poles and $S_-$ for the poles inert in $K$. Let $V$ be any finite set of rational primes containing two, with $v=|V|$. The same $V$ will be used at all levels.

**Theorem.** For **every** integer $h\ge6$ there is a totally imaginary field $F_h$ with solvable normal closure such that
$$
        [F_h:\mathbf Q]\le 6\cdot4^h,\qquad
        [F_h K:F_h]=2,\qquad F_hK/F_h\ \text{everywhere unramified}.
$$
Let $\mathcal B_h$ be the rational primes under at least one nonsplit prime of this last extension. These nonempty sets are pairwise disjoint. More precisely, $q\in\mathcal B_h$ requires $q\notin V$, $q\equiv7\bmod8$, $q$ inert in $K$ and one of the following alternatives.

* At a nonpole there is a quadratic twist good over $\mathbf Q_q$ with integer trace $a_q$ satisfying
  $$
            p\mid a_q,\qquad v_2(a_q)=h,\qquad
                             q\ge 4^{h-1}p^2 .
  $$
* At a pole $p\mid q+1$ and $v_2(q+1)=h$, so $q\ge 2^h p-1$.

In particular, with $S_-\subseteq V$, all primes over $q<4^{h-1}p^2$, over $V$ and over $S$ split completely, including at arbitrary residue degree. Without putting any poles into $V$, all poles split at all but at most $|S_-|$ indices. For every $h$ the displayed nonsplit support tests an actual nonzero quadratic character of the ordinary class group, and no rational prime can detect two of them even at different residue degrees.

There is one positive squarefree $d$, independent of $h$, such that the normal closure of $F_hK$ lies in
$$
        \mathbf Q(\mathbf P E[2^{h+1}])\,K(\sqrt d),\qquad
                    \log d\le2v\log2+O(\log(2+v)).
$$
If $\mathcal N$ denotes the conductor of any quadratic twist of $E$, this closure has log root discriminant
$$
                 \ll h+\log(\mathcal N|\operatorname{disc}K|)+v.       \tag{1}
$$
For instance, put $J=A/B$ in lowest terms and take all primes of $6AB(A-1728B)$ for $V$. With $H=h(J)$ denoting height only in this sentence and the last paragraph, the log root discriminant is $o(H)$ along $p\to\infty$ and $h=o(H)$.

## 1. A variable trace valuation

In $T_2E$ choose a primitive eigenvector of complex conjugation $c$ for eigenvalue one and complete it to an integral basis. Its matrix is upper triangular with diagonal $1,-1$. Work with the joint representation on the Tate module and $\chi$. Let $J_h$ be the subgroup defined by upper triangularity modulo $2^{h+1}$ and, writing $a,b$ for the two diagonal entries, the condition
$$
             a/b\equiv\begin{cases}
                            1 & \chi=1,\\
                           -1+2^h & \chi=-1
                          \end{cases}
                             \pmod {2^{h+1}} .
$$
These are subgroup conditions since the second ratio squares to one. Their index is at most $3\cdot4^h$, by first counting the $3\cdot2^h$ free lines and then the $2^h$ possible unit ratios after dividing by the prescribed ratio. The conditions factor through projective torsion and the sign.

This subgroup contains elements of negative sign. By Rouse and Zureick-Brown, [*Elliptic curves over the rationals and 2-adic images of Galois*, Corollary 1.3](https://users.wfu.edu/rouseja/cv/2adic.pdf#page=2), the dyadic image contains the kernel of reduction modulo $32$. The matrix $\operatorname{diag}(1-2^h,1)$ is a square of a matrix in this kernel for $h\ge6$, since squaring maps $1+32\mathbf Z_2$ onto $1+64\mathbf Z_2$ by the dyadic logarithm. Thus it can be lifted with positive sign. Multiplying by $c$ gives the required negative element.

Let $D_h$ be the field fixed by $J_h$. It does not contain $K$. Every negative element in any conjugate of $J_h$ has
$$
            v_2(\operatorname{tr})=h,\qquad
            \det\equiv-1\bmod8,\qquad
            \text{a primitive invariant line modulo four}.           \tag{2}
$$
In particular $D_h$ has no real embedding. Its normal closure is solvable by the pro-two kernel and the residual subgroup of $S_3$.

## 2. Why passage to a higher residue degree does not create a new support

Use [the dyadic trace argument](R2119-an-odd-sign-coset-of-nonzero-dyadic-traces-and-a-solvable-class-field-base-of-degree-at-most-twenty-four.md), §3, and [the local trace test](R2119-a-quadratic-class-extension-with-every-small-nonpole-split-for-arbitrary-rotation-field.md), §2. At every odd nonpole the negative inertia elements have trace zero, and at $p$ every negative element of the local group has trace zero. The same holds for the entire decomposition group on its negative part at the small nonpole three. Thus none of these elements can contribute to (2). At poles $K$ is unramified and $p$ is not a pole. This proves the unramified assertion over $D_h$ away from two.

Suppose now the sign is nontrivial on the local group above an odd $q$ in $D_h$. We may use an element in a conjugate of $J_h$ of the form $W=\phi^m i$, with $\phi$ an arithmetic Frobenius lift, $m$ a positive integer and $i$ in inertia. Indeed such elements are dense, and membership and sign are open conditions. Take $W$ negative. Its determinant gives $q^m\equiv-1\bmod8$, so $m$ is odd and $q\equiv7\bmod8$. We have $q>3$ and $q\ne p$.

If $q$ is a pole, the Tate description gives trace $\pm(q^m+1)$, whose valuation is exactly $v_2(q+1)$ since $m$ is odd. The negative sign then means $q$ is inert, and the exceptional Tate condition gives $q\equiv-1\bmod p$.

For a nonpole, note first that a matrix in the units of an unramified quadratic integral torus cannot satisfy (2). Regard the lattice as its unramified quadratic integers. Every primitive vector is a unit, so preserving the line of such a vector modulo four implies that the multiplier is scalar modulo four. Its determinant is then one modulo four.

The potentially good inertia image at $q$ is cyclic of order $1,2,3,4$ or $6$, and Frobenius acts on it by the $q$-th power. For order four, $W$ inverts a generator and interchanges its two eigenlines, hence has trace zero. For order three or six the same argument applies if $q\equiv-1\bmod3$. Otherwise $W$ commutes with an element of order three and lies in the unramified quadratic torus just excluded. Indeed the order-three generator has irreducible residual polynomial and the lattice is free of rank one over the ring it generates.

Only scalar inertia remains. A quadratic twist has good reduction, since the possible nontrivial scalar inertia character is killed by a ramified quadratic twist at this odd prime. The sign is unramified, as negative inertia could not be scalar. Since $m$ is odd, $q$ is inert. Write $P$ for Frobenius of the good twist, so $W=\pm P^m$ and $a_q=\operatorname{tr}P$ is a multiple of $p$. If $a_q$ is odd, $P$ has irreducible residual polynomial and $W$ again lies in an unramified quadratic torus. If $a_q$ is even, the recurrence for power traces gives
$$
     \operatorname{tr}(P^m)=a_q\big(m(-q)^{(m-1)/2}+a_q^2 C\big)
                            \qquad(C\in\mathbf Z).
$$
Indeed the trace polynomials start with $2,X$ and have recurrence $T_{n+2}=XT_{n+1}-qT_n$, giving the stated linear coefficient for odd $m$. The parenthesis is odd. Now (2) forces $a_q\ne0$ and $v_2(a_q)=h$. Hasse gives the claimed lower bound. Any two good quadratic twists differ by an unramified twist, so this valuation is determined by $q$ alone. This proves disjointness at all odd primes already over the fields $D_h$.

## 3. A common quadratic change and discriminants

The compositum $L_\infty$ of the dyadic tower and $K$ has boundedly many quadratic subfields, with an absolute bound. In fact each quadratic character kills the principal kernel at level $64$ with positive sign: each such matrix has a square root congruent to the identity modulo $32$ by the matrix logarithm and exponential, and any lift of the root squares to a positive lift. So these characters factor through the joint image at level $64$ and $\chi$.

Use [the two-prime construction](R2119-all-three-rational-fibers-and-all-small-primes-split-in-a-nontrivial-class-field-of-bounded-base-degree.md), §1, with a sufficiently large absolute number of primes in one pattern. It gives $d$ as stated, a square locally at every $q\in V$, with $\sqrt d\notin L_\infty$. Take
$$
                          F_h=D_h(\sqrt{\kappa d}).
$$
This still omits $K$, and makes the sign trivial locally at every $q\in V$. All conclusions on ramification and support now follow from §2. Nonemptiness follows from Chebotarev for the nontrivial quadratic extension.

Finally, the Galois field $\mathbf Q(\mathbf P E[2^{h+1}])K$ is unramified away from $2\mathcal N\operatorname{disc}K$ by projective twist invariance. Its order divides $2^{O(h)}\cdot3$ (a power of two times at most one factor three). At each ramified prime $r$ the different bound gives a contribution at most $(1+v_r(e_r))\log r$ to the log root discriminant, with $e_r$ the ramification index. Thus the extra terms beyond the radical sum are $O(h)$. Adjoining $\sqrt d$ costs at most $\tfrac12\log(4d)$ by the tensor order bound. This proves (1). For the last assertion use the [small-conductor twist](R2119-the-sharp-weighted-split-kernel-gain-with-a-total-degree-budget.md) and $v=O(H/\log(2+H))$ by the factorial bound.
