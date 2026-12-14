# R3470 — One fixed Fricke-stable set of genuine cusps realizes every punctured second symbol and its prime data extend through all exact squarefree Euler norms

**已证明（本文明确陈述的中间结论），主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-fixed-fricke-stable-set-of-genuine-cusps-realizes-every-punctured-second-symbol-and-its-prime-data-extend-through-all-exact-squarefree-euler-norms.md)。以下保留全部证明正文。

# One fixed Fricke-stable set of genuine cusps realizes every punctured second symbol and its prime data extend through all exact squarefree Euler norms

Let $F$ be the fixed integrally normalized even modular symbol of $E:y^2=x^3+225$, of conductor $N=24300$. For a positive conductor $Q$ coprime to $N$, write $U_Q=(\mathbf Z/Q)^\times$, $f_Q(a)=F((a\bmod Q)/Q)$ and
$$
             \Theta_Q=\sum_{a\in U_Q} f_Q(a)[a]\in\mathbf Z[U_Q],
             \qquad \kappa=-1/N .
$$
Use the original coefficient orientation consistently. Its opposite replaces every group basis element by its inverse. The following construction uses one fixed finite set of rational labels $a$ valid for all conductors in one fixed progression, independently of every study prime.

There exist three fixed good rational primes $g_1,g_2,g_3$, a fixed integer polynomial $P$ with $P(1)=P'(1)=0$, $P''(1)=C\ne0$, and a fixed reduced progression of conductors $Q$, such that deleting the complete even and Fricke orbits of the indicated fixed labels removes an actual element $D_Q^{\rm phys}$ of the original table. In every odd-order quotient its exact value is
$$
            D_Q^{\rm phys}=
                2\sum_{i=1}^3\left(P([g_i])+[\kappa]P([g_i]^{-1})\right).  \tag{1}
$$
In the full group ring the factor two is replaced by $1+[-1]$. The full element belongs to the square of the augmentation ideal. For an odd cyclic quotient of order $M$, with index $l$, its degree-two coefficient is exactly
$$
                       2C\sum_{i=1}^3 l(g_i)^2\pmod M.               \tag{2}
$$
The groups in (1) are weighted by their own original signed modular-symbol entries. Neither the weights nor the set of rational positions is adjusted as $M$ varies.

Consequently, at all sufficiently large study primes and at arbitrary simultaneous depths, one can have the original $H_q$ identically zero modulo $M$ and the second coefficient of the physically remaining table equal to *any* specified element of $\mathbf Z/M$. This holds on positive-density sets of good prime conductors $q$ in the fixed progression. At those primes all data used to force the vanishing of $H_q$ may be required to split completely. The original augmentation and degree-one class of the table are preserved by the deletion. We also describe which Euler norm identities the literal physical packet obeys and how its prime values extend through all the genuine norm operators.

## A fixed symmetric polynomial of the true values

For every $Q$ under consideration the actual Fricke relation is
$$
                          f_Q(a)=f_Q(\kappa/a).                       \tag{3}
$$
Indeed choose integers $x,y$ with $xQ-Nay=1$. The matrix with rows $(x,a),(Ny,Q)$ belongs to $\Gamma_0(N)$. Its product with the Fricke matrix $\bigl(\begin{smallmatrix}0&-1\\N&0\end{smallmatrix}\bigr)$ sends $\infty$ to $a/Q$ and $y/Q$ to $\infty$. The Fricke eigenvalue of the weight-two form is $-1$ because its functional equation sign is positive. Reversing the path gives (3), since $y\equiv-(Na)^{-1}\bmod Q$. The separate even symmetry is $f_Q(-a)=f_Q(a)$.

Choose one fixed $q_0=7^b\equiv1\bmod N$ large enough that the integral table $f_{q_0}$ is nonzero by cyclotomic nonvanishing, as in the [fixed full symbol minor](../notes/2026-12-14-one-fixed-full-rational-modular-symbol-minor-occurs-with-every-prescribed-angular-pattern-at-split-primes-of-every-auxiliary-galois-field.md). Its sum over all units is zero. For example the full path sums at successive powers of seven satisfy the usual two-term Hecke recurrence, starting with the vanishing value $F(0)$ of this original curve; removing the multiples of seven still gives zero. Equivalently the trivial character reads the imprimitive central value, zero since $L(E,1)=0$.

The even quotient of $U_{q_0}$ is cyclic of odd order $h=3\cdot7^{b-1}$. Choose a generator $g$ of this quotient, put $c_j=f_{q_0}(g^j)$, and let $b_0$ denote the index of $\kappa$. Then $\sum_{j\bmod h}c_j=0$ and $c_j=c_{b_0-j}$. Fix an even integer $B_0\equiv b_0\bmod h$. Choose integer lifts $e_j\equiv j\bmod h$ with $e_j+e_{b_0-j}=B_0$, using $B_0/2$ at the unique fixed index. Consequently $\sum c_j e_j=0$. There is a nonzero weight on at least one nonfixed pair: otherwise the zero total mass would also kill the one fixed weight. Adding $th$ to one exponent of that pair and subtracting $th$ from the other preserves all the conditions. The new $\sum c_j e_j^2$ is quadratic in $t$ with nonzero leading coefficient. Select a nonzero value, then translate all the exponents by the same sufficiently large multiple of $h$ to make them strictly positive. Adjust $B_0$ by twice this translation. The sum, first moment and second moment remain unchanged. Thus
$$
                       P(T)=\sum_{j\bmod h} c_j T^{e_j}
$$
has the asserted derivatives, with $P''(1)=\sum c_j e_j^2$. In particular $(T-1)^2$ divides this fixed integer polynomial.

Choose the three distinct primes $g_i$ in the chosen generator class modulo $q_0$, disjoint from the fixed set of bad primes for the original curve and its two rational point and Poincaré data. Put $V=N\prod_i g_i^{\max e_j}$. For all sufficiently large $Q\equiv q_0\bmod V$, and also prime to $N$ as stipulated, the [neighboring-cusp identity](../notes/2026-12-14-one-fixed-full-rational-modular-symbol-minor-occurs-with-every-prescribed-angular-pattern-at-split-primes-of-every-auxiliary-galois-field.md) with $v=N g_i^{e_j}$ gives
$$
                    f_Q(\kappa/g_i^{e_j})=
                    f_{q_0}(\kappa/g_i^{e_j})=c_j.
$$
The last equality uses (3) and evenness at $q_0$. Equation (3) at $Q$ then gives the same value at $g_i^{e_j}$. All labels $\pm g_i^{e_j},\ \pm\kappa/g_i^{e_j}$ are distinct as rational numbers; increasing $Q$ excludes their finitely many modular coincidences. These four physical entries for every $(i,j)$ give (1) exactly. Expanding $P$ to second order, with each $[g_i]$ written $(1+X)^{l(g_i)}$, proves (2). The Fricke involution in this orientation is $D\mapsto[\kappa]D^\#$ where $\#$ inverts the group basis, so the complete physical packet is Fricke invariant even before passing to the odd quotient.

## The remaining genuine coefficient at simultaneous study primes

Let $M$ be any product of powers of sufficiently large study primes, coprime in particular to $2CV$ and the fixed exceptional set. For the [identity-Frobenius comparison on this curve](../notes/2026-12-13-one-common-integral-scalar-for-the-actual-prime-conductor-second-symbols-and-the-squared-weil-pairings-at-all-identity-frobenius-primes.md), take $L$ to be the compositum of the full required division and point Kummer fields for $p^a\parallel M$. Complete splitting forces the original degree-two regulator and hence $H_q$ to vanish modulo $M$ by the [full prime-conductor comparison](../notes/2026-12-13-the-complete-prime-conductor-second-symbol-is-one-fixed-semiabelian-frobenius-determinant-times-the-same-local-scalar-without-any-reduction-group-exclusions.md). Concretely the two Kummer columns are zero on the identity branch. The field is unramified at the fixed $g_i$. For the elliptic division and point Kummer data this follows from good reduction, properness and the finite étale multiplication-by-$M$ cover away from $M$. The fixed semiabelian models and markings of the two point extensions have the same property after inverting one fixed integer: their extension groups, marked sections and compatible $M$-division covers extend at every other good place of residue characteristic prime to $M$. One can also just split the elliptic division and the two point Kummer fields here, since on identity division Frobenius the determinant is the square of the two-column determinant, independently of the torus entries.

Impose $q\equiv q_0\bmod V$, $q\equiv1\bmod M$ and complete splitting in $L$. These conditions are compatible because the conductor of $L\cap\mathbf Q(\mu_{VM})$ divides $NM$: the additional primes in $V$ are the unramified $g_i$, and the part of $V$ at $N$ is $N$ itself. Now the Kummer indices of the three $g_i$ may be independently specified. Over $\mathbf Q(\mu_M)$ the $M$th roots of these primes give three independent order-$M$ coordinates, generated by the tame inertia groups at the three different primes. In $L\mathbf Q(\mu_{VM})$ the same inertia groups have central image, since $L$ is unramified there and the other factor is abelian. In the common field they are also inverted by complex conjugation; their odd orders force each image to be trivial. Hence the intersection is just $\mathbf Q(\mu_M)$. Chebotarev gives the simultaneous conditions on a positive natural density of primes, using the index convention specified by a place above the rational prime and the corresponding generator.

Every element of $\mathbf Z/M$ is a sum of three squares. At each odd residue prime, the sets of squares and a translate of the negatives of squares have more than $p$ elements in total, so every residue is a sum of two squares. To obtain a smooth solution of the three-square equation even at target zero, fix the third coordinate to one and represent the remaining residue by two squares. Lifting the smooth solution through every prime power and using Chinese remaindering proves the assertion. Formula (2) now lets the second coefficient of $\Theta_q-D_q^{\rm phys}$ take every specified residue on a branch with $H_q=0$.

## What the complete squarefree Euler norms impose

At distinct prime factors the true modular element has the exact projection
$$
      \pi_{Q\ell,Q}\Theta_{Q\ell}
              =(a_\ell-[\ell]-[\ell]^{-1})\Theta_Q,\qquad\ell\nmid NQ.   \tag{4}
$$
Indeed over any fixed unit $a\bmod Q$ the $\ell$ lifts before excluding nonunits give $a_\ell f_Q(a)-f_Q(\ell a)$ by the good Hecke relation. Removing the unique lift divisible by $\ell$ subtracts $f_Q(a/\ell)$. On the fixed physical progression formula (1) projects with factor one instead. At $\ell\equiv1\bmod QV$ completely split in $E[M]$, the factor in (4) becomes zero modulo $M$, while (1) retains its preceding value. Thus the same literal physical deletions at both levels generally fail (4).

There is nevertheless an integral extension of the *prime data* through all of (4). This holds for arbitrary choices of primitives. Use the full product $U_Q=\prod_{s\mid Q} U_s$ at squarefree $Q$ and the natural group-algebra embedding $i_S^Q$ using identity coordinates outside $S$. Write $I_s$ for the integral augmentation ideal. For each squarefree support $S$, assign a seed $d_S\in\bigotimes_{s\mid S} I_s$ and at the empty support allow a scalar. For $\ell\mid Q$, write $\ell^{(Q)}\in U_Q$ for the tuple with coordinate one at $\ell$ and the residue of $\ell$ at the other primes. Set
$$
    T_Q=\sum_{S\mid Q} i_S^Q(d_S)
              \prod_{\ell\mid Q/S}
                   (a_\ell-[\ell^{(Q)}]-[\ell^{(Q)}]^{-1}).          \tag{5}
$$
Projection dropping $r$ kills every summand with $r\mid S$ by augmentation in $I_r$. Each other term produces the Euler factor for $r$ and the correct term at $Q/r$. Conversely subtract from a given norm family the proper-support terms in (5), inductively. Its remaining value at $Q$ is killed by dropping any prime of $Q$, hence lies in precisely $\bigotimes_{s\mid Q} I_s$. This last equality follows by tensoring $\mathbf Z[U_s]=\mathbf Z\cdot[1]\oplus I_s$. Thus (5) also records exactly the freedom allowed by these Euler norms.

In particular choose only singleton seeds, setting $d_q=D_q^{\rm phys}$ on the fixed prime progression and zero at the other primes; take all other seeds zero. Every $T_Q$ lies in the square of the full augmentation ideal, and $T_q$ keeps the prescribed prime data. Over $\mathbf Z[1/2]$ one may project at every conductor to the even and Fricke-invariant parts by the commuting projectors $(1+[-1])/2$ and $(1+[\kappa]\#)/2$. They commute with the Euler projections because the Euler element is invariant under inversion. They preserve the already symmetric prime data. The family $\Theta_Q-T_Q$ therefore obeys all the same squarefree Euler norm relations, parity and Fricke symmetries and agrees with the actual finite punctures at prime conductors. No claim identifies this chosen extension at composite conductors with the actual physical punctures there. An arithmetic restriction using the genuine composite elements themselves, beyond the projected Euler identities, is needed to transfer the punctured nonvanishing to the original $H_q$.
