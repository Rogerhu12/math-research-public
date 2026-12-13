# R3141 — The density exponent of small primitive lifts of the original point is three or four according to the entire usual primary

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-density-exponent-of-small-primitive-lifts-of-the-original-point-is-three-or-four-according-to-the-entire-usual-primary.md)。以下保留全部证明正文。

# The density exponent of small primitive lifts of the original point is three or four according to the entire usual primary

Take $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathbf Z[\omega]$. Fix **any** sufficiently large split study prime $p$, a depth $b\ge1$, $N=p^b$, and the genuine raw point $X_b$ with its fixed old trace from the [all-split point theorem](../notes/2026-12-13-the-original-integer-point-formula-and-the-full-global-orbit-square-for-every-sufficiently-large-split-prime.md). Write
$$
 L_b=K((\psi_A/\bar\psi_A)\bmod N),\qquad
 Y_b=\sum_{a\in(\mathbf Z/N)^\times}[a]\sigma_{a^{-1}}X_b\in A(L_b)
$$
using ordinary least positive representatives. We count degree-one primes $\mathfrak q$ of $K$ of rational norm $q\nmid30p$. All densities are natural among prime ideals of $K$.

Count $\mathfrak q$ if the following finite search succeeds. Adjoin to $L_b$ at most $2\sqrt{\log q}$ square roots of positive rational integers at most $(\log q)^7$, prime to $p$, obtaining $F$. Require a place $w$ above $\mathfrak q$ of residue field $\mathbf F_q$. Seek $W\in A(F)$ satisfying
$$
 \begin{gathered}
       W\in Y_b+[N]A(F),\qquad \widehat h(W)\le \exp(40\sqrt{\log q}),\\
             \operatorname{Ann}_{\mathcal O}(\widetilde W_w)=(N).
 \end{gathered}                                                        \tag{1}
$$
Finiteness of the search space of points follows from Northcott. The last condition concerns the **entire** reduced point, including the prime-to-$p$ part. Every allowed representative retains precisely the order of the original class modulo $N$, by the oddness of $N$ and trace. The product of its field degree and its height is $q^{o(1)}$ for fixed $p,b$.

Set $t=\min(b,k_p)$, where
$$
         k_p=e_p+\tfrac12\ell_{\mathbf Z_p}\Sha(A/\mathbf Q)[p^\infty]
$$
as in the all-split theorem, with infinity allowed. The density of success exists and equals
$$
 \boxed{\displaystyle
 \delta_{p,b}=\frac{p^{-b}}{\varphi(p^b)^2}
      \left(\frac{p-1}{p+1}p^{-t}+\frac{2}{p+1}p^{t-2b}\right).}          \tag{2}
$$
Thus for each $p$ the limit of $-\log_p(\delta_{p,b})/b$ is **three** when the entire usual primary is finite and **four** when it is infinite. The threshold without a limit is
$$
 \delta_{p,b}>\frac{p^{-2b}}{\varphi(p^b)^2}
                  \quad\Longleftrightarrow\quad b>k_p .
$$
This replaces the fixed-lattice lower count in the [two-sided primitive mark test](../notes/2026-12-13-primitive-reductions-of-one-genuine-heegner-translate-have-a-unique-rational-mark-and-read-the-full-two-sided-cm-division-ray.md) by an exact density for a larger, explicitly height-restricted class of representatives. The input for the density calculation is the all-split theorem. Neither the abc inequality nor a primitive root hypothesis enters the passage from local classes to small lifts.

## The local criterion

Write $g_x,g_y$ for the valuations of the two components of $\psi_A(\mathfrak q)-1$ at $p$, with $x$ the connected coefficient in the all-split theorem. The two $p$-groups in $A(\mathbf F_q)$ are cyclic of orders $p^{g_x},p^{g_y}$ by the CM description as the kernel of Frobenius minus one. Condition (1) forces both exponents at least $b$, hence complete splitting in $K(A[N])$ and in $L_b$. Fix any place above $\mathfrak q$ of $L_b$.

The class of $Y_b$ modulo $N$ has zero $y$-component and $x$-component of order $p^{b-t}$ even over $K^{\rm ab}$. Indeed the integer moment lies in the indicated first tame exponent modulo $N$ by change of variables in its sum. In that exponent the opposite coefficient has zero point rank as in the all-split theorem and there is no $p$-torsion over $L_b$ by the diagonal scalar. The order and its preservation over $K^{\rm ab}$ are (1) there. Equivalently the Kummer map on $G_{K^{\rm ab}}$ has image exactly $p^t\mathbf Z/p^b$ on the $x$-line, and zero on the other. Here the coefficients over $K^{\rm ab}$ are trivial and the Kummer map is injective on point classes. All Frobenius evaluations below use finite division fields.

Let $j$ be the valuation, truncated at $b$, of the $x$-component of the reduction class modulo $N$ in $A(\mathbf F_q)/N$, using any cyclic generator. This is independent of the choice over $\mathfrak q$ because Galois over $K$ scales $Y_b$ modulo $N$ by units. A cyclic group of order $p^g$ with $g\ge b$ has elements of order exactly $p^b$ in a prescribed class modulo $p^b$ exactly when that class has truncated valuation $\min(b,g-b)$. Therefore a local representative satisfying the annihilator condition exists precisely when
$$
          g_x\ge b,\qquad g_y\ge2b,\qquad
                        j=\min(b,g_x-b).                               \tag{3}
$$
The prime-to-$p$ part imposes no condition in the full finite group. The zero component in the $y$ slot is what forces the stronger lower bound there.

Fix the two scalar residues modulo $p^{2b}$ with $g_x,g_y\ge b$, so Frobenius fixes $A[N]$ and $L_b$. Conditional on these residues, $j$ has the law of the truncated valuation of a uniform element of $p^t\mathbf Z/p^b$. To see this, all Frobenius lifts give values divisible by $p^t$, since the global class over $L_b$ is killed by $p^{b-t}$. Multiplication by elements fixing $K^{\rm ab}$ sweeps out the full subgroup by the preceding Kummer image. Over $\mathbf F_q$ the map to $A[N]$ given by the Frobenius difference on an $N$-division point is an isomorphism from the reduction quotient, by injectivity and equal sizes. Thus the valuation is preserved. Chebotarev gives the claimed uniformity, using the normal closure of the finite fields of definition of all the divisions involved. The valuation events are conjugacy invariant.

## Supplying the missing global representatives

We first explain why, apart from density zero, there is a point over $K$ composed with a real quadratic field split at $q$ whose image generates the entire $p$-part of $A(\mathbf F_q)$ over $\mathcal O$. This assertion only concerns primes with $g_x,g_y\ge b$.

Choose arbitrarily many independent positive rational square classes $d_i$ prime to $p$ with $A(K_i)$ having a nontorsion point negated by $\operatorname{Gal}(K_i/K)$, where $K_i=K(\sqrt{d_i})$. The new ramified primes argument in the [small representative lemma](../notes/2026-12-13-subpower-height-representatives-for-every-reduction-in-a-growing-split-multiquadratic-group-on-the-original-curve.md) supplies them and keeps them independent over $L_b$. For each $i$ choose an actual anti-invariant point $V_i$ primitive at both primes over $p$ in $A(K_i)$. Indeed the minus part of the torsion-free quotient is a nonzero free $\mathcal O$-module. Lift a basis element and apply one minus the involution, multiplying that element by two. The two projections of the resulting class are nonzero modulo $p$ because the minus part is a direct summand after inverting two.

Over $K^{\rm ab}$ the two mod-$p$ Kummer components of each $V_i$ are nonzero. Restriction from $K_i$ is injective on this cohomology because the group of the intervening abelian extension has a scalar acting with invertible difference from one on the coefficient line. Such scalars come already from the two independent CM inertia characters at $p$, since the $K_i$ are unramified there. All these components jointly have full image. In fact as functions on $G_{K^{\rm ab}}$ they transform under conjugation by the characters $\chi_i w_x,\chi_i w_y$, where $\chi_i$ is the sign of $K_i/K$ and $w_x,w_y$ are the two residual CM characters. These are pairwise distinct by inertia and the choice of quadratic fields. Nonzero vectors with distinct characters are independent, and a subgroup of an elementary abelian group is a vector subspace.

For $m$ such auxiliaries the signs over $K$ are independent unbiased signs even conditional on the two torsion residues modulo $p^{2b}$. Indeed one can choose their fresh ramified primes also outside the discriminant of $K(A[p^{2b}])$, and the auxiliary square roots are independent over this larger field by the same argument. Conditional on the abelian data, the mod-$p$ Kummer differences for the indices with split signs are uniform and independent by the full image just proved. For such an index, nonzero differences on both lines mean that the reduction of $V_i$ generates the $p$-part as an $\mathcal O$-module. This follows from the same finite-field Kummer isomorphism at level one. By Chebotarev the conditional proportion with no successful index is
$$
             \left(1-\frac{(1-1/p)^2}{2}\right)^m.
$$
This estimate does not condition on the value of the Kummer class of $Y_b$. Its absolute exceptional density tends to zero, so it suffices even after restricting to (3).

Fix a successful $i$ from this finite set. Work first over $L_bK_i$, where $q$ is completely split, at a place extending the chosen mark. In the group generated over $\mathcal O$ by $Y_b,V_i$ the coset of $Y_b$ modulo $N$ now contains a representative of the desired reduction. Indeed first choose the target in the $p$-part by (3). Its difference from the $p$-part of $\widetilde Y_b$ belongs to the $N$-multiple of the module generated by the $p$-part of $\widetilde V_i$. All prime-to-$p$ parts can be removed because in the image of our two-generator group the primary projections are given by integer multiplications and $N$ acts invertibly off $p$. This step does not require either point to be primitive at any other prime.

Apply the small representative lemma with this fixed base and group, excluding $p$ from the radicands and using positive radicands. The chosen mark extends to every further split field in that lemma. The result has exactly the desired reduction and remains in the true coset of $Y_b$. The growth constants in (1) allow every fixed choice made above. Indeed $r+1\le 2\sqrt{\log q}$ eventually, the radicands are $O((\log q)^6)$ besides the fixed $d_i$, and the covering bound there gives
$$
          \log\max(1,\widehat h(W))\le(22+o(1))\sqrt{\log q}
$$
for fixed initial rank and fixed $N$, by squaring its last minimum bound. For fixed $m$ take the finite union of the exceptional sets, still of density zero. Sending $m$ to infinity proves that (3) is sufficient outside a set of upper density zero. Necessity holds without this exception.

## Summing the density

The two scalar components are independent Haar units by the two full inertia images over $K$. The conditions $g_x\ge b$, $g_y\ge2b$ have probability $p^{-b}/\varphi(p^b)^2$. Given them, write $c=\min(b,g_x-b)$. Its probabilities are $(1-1/p)p^{-c}$ for $0\le c<b$, and $p^{-b}$ at $c=b$. The conditional probabilities of equality $j=c$ at those scalar residues are
$$
 \begin{cases}
  0 & c<t,\\
  (1-1/p)p^{t-c}&t\le c<b,\\
  p^{t-b}&c=b .
 \end{cases}
$$
Multiplication and summation give the bracket in (2), since
$$
       (1-1/p)^2\sum_{c=t}^{b-1}p^{t-2c}+p^{t-2b}
               =\frac{p-1}{p+1}p^{-t}+\frac{2}{p+1}p^{t-2b}.
$$
For $t=b$ this is $p^{-b}$, and for $t<b$ it is strictly larger. The claimed two limiting exponents follow as $t$ either stabilizes at a finite value or equals $b$ at every depth. The remaining assertion for the original problem would follow from strict excess at some depth for infinitely many different study primes. Positivity of (2) by itself holds in both cases.
