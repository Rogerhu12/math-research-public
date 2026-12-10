# An off-diagonal Weil sum forces primitive rotations at a pole with only a divisor-count cost

**Proved.** Use the individual marked CM systems of [the tensor-square theorem](R2119-tensor-squaring-many-unipotent-lines-forces-three-quarter-power-rotation-support-at-any-true-pole.md) for an exceptional $p>37$ on a non-CM $E/\mathbf Q$. Let $T$ be the projective nonsplit torus, $n=p+1$, $H=T[6]$, and $J=j(E)$. Write
$$
 S_p=\sum_{a\in\mathcal A}a,\quad
 \mathcal A=\{a\in[\sqrt p/10,\sqrt p/5]:(a,6)=1,\ 
       a \text{ is the norm of a primitive integral ideal of } k\}
$$
with $k=\mathbf Q(\sqrt{-p})$ or $\mathbf Q(\sqrt{-3p})$ according as $p\equiv3$ or $1\bmod4$. Count each norm once. Suppose **either** of the following orders is missing on the given system at even one embedding:
$$
                         n,\qquad n/|H| .
$$
If $p\equiv1\bmod4$, omission can be tested jointly with either prescribed transposition sign or either prescribed cubic orientation of the three-pairing marking. For all sufficiently large $p$ we have
$$
           \frac{S_p}{p^2}\log\operatorname{den}(J)
                             \ll 1+\omega(n),                       \tag{1}
$$
with an absolute constant and $\omega$ counting distinct prime factors. In particular a **single** true pole forces both orders on all these systems if
$$
                      \frac{S_p\log p}{p(1+\omega(n))}
                                   \longrightarrow\infty.          \tag{2}
$$
For integral $J$ the same support conclusion already holds unconditionally for large $p$. One can replace $H$ by any subgroup of bounded order in the second order test, with the constant then depending on that bound.

Here is the mechanism. A short product of differences kills all nonfaithful rotations of the desired quotient. A matrix entry **away from the diagonal** removes the identity summand of this product and, after one common Gauss scaling, every surviving entry in the appropriate parity piece has bounded absolute value. This removes the $\log p$ height cost of a diagonal trace even when $\omega(n)$ grows.

## 1. An integral annihilator with small support

Take $H'=1$ or $H'=H$, write $h=|H'|$ and $m=n/h$. For every prime $\ell\mid m$ take a lift $t_\ell$ of a generator of the order-$\ell$ subgroup of $T/H'$. Form
$$
               C=\left(\sum_{t\in H'} t\right)
                              \prod_{\ell\mid m}(1-t_\ell).
$$
Its support consists of $b=h2^{\omega(m)}=p^{o(1)}$ distinct terms of coefficients $\pm1$, since the subgroups of distinct prime orders in the quotient form a direct product. On characters this element is supported exactly on those of order $m$. By independence of coefficient conjugation and the joint-label argument in [the joint-label theorem](R2119-simultaneous-ternary-labels-at-every-large-rotation-and-the-rank-in-each-large-ring-subextension.md) and its unmarked antecedents, the omission hypothesis annihilates the whole orbit at all coefficient embeddings. In the cubic test both orientations must miss the order if one does, since simultaneous inversion bijects their rotation sets of that order. Thus $C$, on the prescribed auxiliary factor when present, annihilates the marked point in the indicated Mordell–Weil tensor. Equivalently it kills the occurring subspace on the dual finite type; replacing every term by its inverse has the same effect.

At any pole $q$ put $d_q=-v_q(J)$. On the integral dual lattice of the $p$-type, for every $a\in\mathcal A$ and a primitive generator $e_{i_q(a)}$ of the corresponding nontrivial unipotent line, [the complementary minor theorem, (5)](R2119-almost-linear-rotation-support-at-any-pole-by-one-complementary-minor.md) gives
$$
                 v_q(Ce_{i_q(a)})\ge 2a d_q/w,                    \tag{3}
$$
since the action of $C$ is integral and kills the occurring part. Here $w=p,2p$ or $3p$ and $v_q(q)=1$. The indices have the form $i_q(a)=r_q a$ in $\mathbf F_p^\times$ for a common $r_q$. As there, the cusp unipotent can be identified with the fixed one by conjugation by $T$. Conjugate the torus once by an upper unipotent to put it in the algebra with equal diagonal entries. This preserves each input line and acts by units. All the slope choices below can thus be made once independently of $q$.

## 2. A common off-diagonal test for every leading index

Let $C_0$ consist of the terms of $C$ in $T^2$. It includes a nonidentity term. Indeed if $H'$ already meets $T^2$ nontrivially this is immediate. Otherwise $h\le2$. Odd-prime order generators in the quotient may be taken with lifts of odd order when $H'$ is trivial or of order two. If $m$ is a power of two tending to infinity, the order-two subgroup of the quotient has its lifts in $T^2$ for $4\mid m$. Equivalently $C_0$ is nonempty beyond the identity by counting products in the index-two group.

In either parity piece of the Weil model, projection back to that same piece after applying $C$ amounts to applying $C_0$, by the interchange in §1 of [the prescribed-restriction theorem](R2119-many-rotations-with-each-prescribed-restriction-to-the-six-torsion-with-or-without-a-pole.md). The standard parity lattices may be used in (3). Indeed projection onto a special-linear constituent is integral by character orthogonality since $q$ is prime to the group order. On each constituent any two stable lattices agree up to homothety after extension: scale one into the other with nonzero reduction and use irreducibility on reduction and Nakayama. The same scaling affects input and output. Thus each primitive input becomes a unit times $\delta_y+s\delta_{-y}$ for $s=(-1/p)$, and some $y\ne0$, with label $i=\kappa y^2/2$ in the model for $e(x)=\zeta_p^{\kappa x}$, $\kappa$ a square or nonsquare scale as appropriate.

Choose determinant-one lifts $\left(\begin{smallmatrix}a_t&b_t\\c_t&d_t\end{smallmatrix}\right)$ of the nonidentity terms of $C_0$. For $r$ in the prime field consider the polynomials
$$
               P_{t,\pm}(r)=
                        (a_t r^2\pm 2r+d_t)/c_t .
$$
They are pairwise distinct: for different $t$ their leading coefficients are distinct by freeness at the cusp, and the two signs give different linear terms. Choose $r\ne0,\pm1$ for which all their values are distinct. There are at most $3+2\binom{2b}{2}<p$ forbidden choices for large $p$.

Evaluate the output at $x=ry$. The identity term vanishes. By formula (3) of the tensor-square theorem multiplication by the common Gauss factor $G_\kappa$ gives the following algebraic integer with $i=i_q(a)$:
$$
       Z_i=\sum_{\substack{t\in\operatorname{supp}(C_0)\\t\ne1}}
            C_t(c_t/p)
                  \left(\zeta_p^{iP_{t,-}(r)}
                           +s\zeta_p^{iP_{t,+}(r)}\right),           \tag{4}
$$
where $C_t=\pm1$. The formula is independent of which piece was used, since the additive scale is incorporated in $i$. The Gauss factor is a unit at $q$ as its square is $sp$. Distinct exponents, nonzero coefficients and fewer than $p$ terms imply $Z_i\ne0$: the only rational relation on the $p$ powers is a multiple of their complete sum. All $Z_i$ for $i\ne0$ are conjugates of $Z_1$ with absolute values at most $2b$.

## 3. One norm

At each pole $q$, (3) and (4) give $v_q(Z_{i_q(a)})\ge 2a d_q/w$. All the indices here are distinct, so
$$
    \frac{2S_p}{w}\log\operatorname{den}(J)
           \ \le\ \log|N_{\mathbf Q(\zeta_p)/\mathbf Q} Z_1|
           \ \le\ (p-1)\log(2h\,2^{\omega(m)}).
$$
This proves (1) since $w\le3p$. At a pole $\log\operatorname{den}(J)\ge p\log(2p-1)$, giving the claimed application. For the integral case use the large-order real-cusp theorem and the joint-label theorem directly.

This controls the exact orders, not just the number of elements in the support. It does not establish (2) for all primes. In particular the maximal order of $\omega(n)$ cannot simply be replaced by its normal order in an argument about an isolated exceptional prime.
