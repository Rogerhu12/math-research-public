# R2030 — The integral wild companion quotient and its exact norm at every odd layer

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-integral-wild-companion-quotient-and-its-exact-norm-at-every-odd-layer.md)。以下保留全部证明正文。

# The integral wild companion quotient and its exact norm at every odd layer

Keep the two marked systems from [the alternating packet](../notes/2026-12-11-two-cubic-twists-alternate-on-the-self-cm-orbit-and-the-exact-parity-of-the-nontorsion-old-sums.md) and [the exchanged source](../notes/2026-12-11-exchanging-the-cm-source-and-target-and-comparing-the-two-cyclic-point-indices.md), and the notation of [the split quotient](../notes/2026-12-11-the-split-ring-class-system-of-companion-quotients-and-its-exact-central-value-ratio.md). Write $K=\mathbf Q(\lambda)$, $\lambda=\sqrt{-3}$. The curves $A,B,C$ are $y^2=x^3+d$ with $d=225,2025,25$, respectively. The old torus sum in each point includes the factor $1/6$. For the exchanged system from $A$, use the fixed normalizers $v^{-1},\bar v^{-1}$ of its maps to $B,C$. Thus the old $B$ values from sources $C,A$ are respectively zero and $Q=(-9,36)$ modulo fixed torsion, in that order.

Let $p$ be any sufficiently large inert prime, $\mathcal O=\mathcal O_K\otimes\mathbf Z_p$, $\Gamma=\operatorname{Gal}(L_\infty/K)$ the anticyclotomic $\mathbf Z_p$-group, $L_n$ its layer of degree $p^n$, $\Lambda=\mathcal O[[\Gamma]]$, $T=\gamma-1$ for a generator. Use the diagonal action
$$
                  g(x\otimes a)=gx\otimes [g]^{-1}a
$$
on a Tate module tensored with $\Lambda$. The elements in brackets are the images in $\Gamma$. Shapiro then identifies multiplication by a group element in $\Lambda$ with its usual Galois action at finite level.

We construct integral classes $U,U'$ in the unrestricted-at-$p$ global Iwasawa cohomology of $B$ from the two actual point systems. There is a unique integral quotient
$$
       U=\Theta U',\qquad \Theta\in\Lambda,\qquad \Theta(0)=0 .
                                                               \tag{1}
$$
Here and below the value at zero means augmentation. For every character $\chi$ of order $p^n$, $n\ge1$ **odd**, $\Theta(\chi)$ is algebraic and
$$
  |\Theta(\chi)|^2
       =D_0\,\frac{L(\psi_A\chi,1)}{L(\psi_C\chi,1)},\qquad
                 L(\psi_C\chi,1)L'(\bar\psi_B\chi,1)\ne0 .       \tag{2}
$$
Use the complex and $p$-adic embeddings and the arithmetic character convention of the split quotient. The fixed $D_0$ is exactly the one there, with no extra local factor at $p$. In particular the norm comes from one integral quotient of classes, prior to evaluating at any character. The construction is for the sign with odd layer number, equivalently even wild conductor exponent here.

## 1. The tower of actual points

Use the full auxiliary torus at $p$ relative to the old conductor $90$. For a downward path of length $k\ge1$ it is
$$
            \mathcal O^\times/
                    \bigl(\mathbf Z_p^\times(1+p^k\mathcal O)\bigr)
$$
of order $(p+1)p^{k-1}$, simply transitive on such paths from the maximal vertex. Indeed a primitive vector modulo $p^k$ identifies with a unit of $\mathcal O/p^k$, and a cyclic quotient identifies vectors up to a scalar unit. The old torus and this auxiliary group map onto the ring class group of conductor $90p^k$ with the same kernel of order six as in the split construction, by the idele unit sequence and class number one. The old group has order $324$. Thus the $p$-quotient is the cyclic group of order $p^{k-1}$, with inversion under complex conjugation. These are the layers of the indicated tower by class field theory (the limit of the principal units modulo rational units has rank one). Fix compatible paths and transport the old marking.

For $n\ge1$ take $k=n+1$. Besides the old sum, sum over the tame subgroup of order $p+1$, without dividing by its order. Write $U_n,U'_n$ for the resulting points on $B(L_n)\otimes\mathbf Z_p$. Also write $V_n$ for the analogous exchanged point on $C$. Put $U_0=0,U'_0=Q,V_0=0$ for the old values before any $p$-path. We use rank one for $B$ and rank zero for $C$, with finite Tate–Shafarevich groups over $\mathbf Q$, as proved in [the companion calculation](../notes/2026-12-11-one-residual-scalar-for-the-complete-self-cm-derivatives-and-the-rank-one-companion.md) and the exchanged source. The conjugation eigenspaces over $K$ are exchanged by $\lambda$.

For any of these three systems $Y_n$,
$$
     \operatorname{Tr}_{L_1/K}Y_1=-(p+1)Y_0,\qquad
     \operatorname{Tr}_{L_n/L_{n-1}}Y_n=-Y_{n-2}\quad(n\ge3).
                                                               \tag{3}
$$
At the penultimate vertex there are $p$ forward choices and one backward neighbor. The complete Hecke sum is zero since each source has $a_p=0$. The backward term is the preceding point two steps earlier. The composite in the two cancelling steps is multiplication by $p$, which preserves the cyclic old marking. The cubic isomorphisms are defined over the old field and commute with this sum of point values. The Hecke relation for the point maps holds with no constant since the maps kill cusps. At the first trace the return value is repeated $p+1$ times in the tame sum. This gives (3) including its first factor. Only odd $n$ will be used.

## 2. An integral division with no loss of precision

We record the division argument also for the mixed classes below. Let $M$ be the relevant Tate module over $\mathcal O$, or its quotient by $p^h$, and work with $H^1$ over $K$ unramified outside a fixed finite set containing the bad and study primes. One may enlarge it by a fixed auxiliary. There are no invariants of the residual module over $L_\infty$. For instance the image over $K$ contains scalar two modulo $p$ by the CM ideal argument, and the index in the residual image is a power of $p$ whereas this image has order prime to $p$. Thus $H^0$ also vanishes after tensoring with any of the finite group rings or polynomial quotients below, by restriction to the kernel of the tower action. At finite level it suffices to restrict to $G_{L_n}$.

For $n$ odd write
$$
 \begin{split}
       \omega_n&=(1+T)^{p^n}-1=d_n e_n,\\
       d_n&=T\!\!\prod_{1\le j\le n,\ j\ {\rm odd}}\Phi_{p^j}(1+T),
       \qquad
       e_n=\!\!\prod_{1\le j\le n,\ j\ {\rm even}}\Phi_{p^j}(1+T).
 \end{split}
$$
Tensoring $M$ with finite quotients of $\Lambda$ uses $\mathcal O$. Suppose $y_n\in H^1(L_n,M)$ are classes satisfying (3), with trace read as corestriction and the right side of the second identity restricted from $L_{n-2}$. Their Shapiro classes are killed by $d_n$. Indeed at $n=1$ this is automatic, and for $n\ge3$ restriction after corestriction is multiplication by $\Phi_{p^n}(\gamma)$, reducing the assertion to $n-2$.

There is a unique $x_n$ with coefficients $M\otimes\Lambda/(d_n)$ mapping to $y_n$ by multiplication by $e_n$ into coefficients modulo $\omega_n$. For this, use the exact sequences
$$
     0\longrightarrow \Lambda/(d_n)
      \xrightarrow{e_n} \Lambda/(\omega_n)
      \longrightarrow \Lambda/(e_n)\longrightarrow0
$$
and the sequence with $d_n,e_n$ interchanged. They remain exact on tensoring by $M$, as the quotients are free over $\mathcal O$. Both left maps are injective on $H^1$ by the $H^0$ vanishing. Their composite with the corresponding quotient realizes the kernel test just asserted.

Projection from level $n$ to $n-1$ sends $e_n x_n$ to the negative of the restriction of $e_{n-2}x_{n-2}$. Under Shapiro restriction from $n-2$ to $n-1$ multiplies by $\Phi_{p^{n-1}}(\gamma)$, so the right side is $-e_n x_{n-2}$. Since $\omega_{n-1}=e_n d_{n-2}$, the same injection gives $x_n\bmod d_{n-2}=-x_{n-2}$. This step does not cancel $p$ in a finite coefficient ring. The compatible classes $(-1)^{(n-1)/2}x_n$ define a unique
$$
                  \mathcal Y\in H^1(K,M\otimes\Lambda),\qquad
                      \mathcal Y(0)=-(p+1)y_0 .                 \tag{4}
$$
Here the ideals $(d_n)$ decrease to zero and are contained in arbitrarily high powers of $(p,T)$. Completeness and the vanishing of the $H^0$ terms give the asserted cohomological limit. Equivalently, compatible cocycles may be chosen by adjusting by coboundaries at each successive quotient, whose coefficient projection is surjective.

Apply this to the Kummer classes of the three point systems to obtain $U,U',V$. For an order $p^n$ character at an odd $n$, the specialization is the corresponding component of the actual level $n$ class scaled by $(-1)^{(n-1)/2}/e_n(\chi)$ in characteristic zero. This formula follows directly from the injection at level $n$, since no even cyclotomic factor vanishes there. The factor is common to the three systems.

## 3. The free companion module and the missing projection

In $H^1(K,T_p B\otimes\Lambda)$ use the finite set of bad and study primes. Every class at augmentation belongs to $\mathcal O Q$. Indeed at each fixed bad prime local cohomology vanishes for sufficiently large $p$, by the fixed local groups, duality and the local Euler characteristic. At good places away from $p$ unramified classes satisfy the finite condition. At $p$, global reciprocity against $Q,[\lambda]Q$ forces the usual local condition after inverting $p$. Their two logarithms span the whole finite line over $K_p$, viewed as a plane over $\mathbf Q_p$, because $Q$ has infinite order. The local condition is saturated by the Kummer sequence, whose quotient is a Tate module. The asserted global statement now follows from the ordinary rank-one result with fixed index excluded.

The class $U'$ generates this unrestricted global Iwasawa module freely. Its value $-(p+1)Q$ generates the entire possible image at augmentation. Subtract the corresponding constant multiple of $U'$ from any class, divide by $T$ in $H^1$ by the coefficient exact sequence, and repeat. This is unique since multiplication by $T$ is injective by the vanishing of $H^0$ at the bottom. The resulting series gives equality by separatedness, for example by projecting to every finite quotient modulo $(p^a,T^b)$ and using the inverse limit of cochains as in Section 2. In particular (1) follows by applying the argument to $U$.

Also $U'$ does not vanish at **any** finite order character. Indeed $\Phi_{p^n}(1+T)$ is irreducible over the unramified coefficient field. The cohomology with that quotient of the coefficient ring is torsion free over $\mathbf Z_p$ by residual $H^0$ vanishing (restrict to $G_{L_n}$). Vanishing at a primitive character in characteristic zero would therefore make $U'$ divisible in global cohomology by this polynomial, making its augmentation divisible by $p$. This contradicts the fixed index condition on $Q$. The trivial character is immediate.

We next prove $V=0$. This requires a separate argument since higher layers are ramified at $p$. Locally $B,C$ are isomorphic over $\mathbf Q_p$ by the cubic isomorphism of the old system, because $p\equiv2\bmod3$ gives a cube root of three in $\mathbf Q_p$. Identify their local lattices by this map. Let $\Xi$ be the localization of $U'$, so $\Xi(0)$ is a nonzero local Kummer class. Take the local Iwasawa cup product of ${\rm loc}_p V$ with $\Xi$ and with $[\lambda]\Xi$, using the Weil pairing and inversion of the group variable in the second slot. Concretely this is the ordinary local cup product over $\mathbf Z_p$ extended to $\mathbf Z_p[[\Gamma]]$, pairing two group coefficients $g,h$ to $gh^{-1}$, followed by the local invariant. Thus at $\chi$ it pairs the two specializations at $\chi,\chi^{-1}$. At every odd layer these are local Kummer classes after restriction to that layer by Section 2. Their local invariant vanishes by the finite local condition, also downstairs since the extension degree is invertible in characteristic zero. Both integral power series are therefore zero by Weierstrass preparation.

It follows that $V(0)$ satisfies the ordinary local condition at $p$ by pairing against the two independent logarithms just as for $B$. Consequently $V(0)=0$ by the ordinary rank-zero statement for $C$. Divide $V$ by $T$ in global cohomology. Both local pairings still vanish, since the target power series ring has no $T$-torsion. Repeating proves $V=0$. In particular the actual exchanged projection to $C$ at every character of odd layer is zero. We have not used any assertion about all of $C(L_n)$.

## 4. The precise norm

At a primitive character of odd layer, the relation in (1) becomes
$$
                 U_n[\chi]=\Theta(\chi)\,U'_n[\chi]
$$
in the chosen CM embedding, with $Y[\chi]=\sum_{g\in\Gamma/\Gamma^{p^n}}\chi(g)^{-1}gY$. The Kummer injections over the finite layer and the common nonzero factor of Section 2 give this point relation and $U'_n[\chi]\ne0$. The projected actual points have algebraic coordinates in any rational basis of the point space after applying the CM idempotent. Comparing one nonzero coordinate therefore makes the ratio algebraic and transports the equality to the complex embedding.

The two ordinary character periods on the sources $C,A$ are the $V_D(\chi)$ in Section 2 of the split quotient calculation, now using conductor $90p^{n+1}$. Its equations (5) and (6) apply. In detail, summing the old torus, the tame group and the new character counts every ideal class six times, exactly cancelled by the fixed $1/6$. The complementary CM projection from $C$ is zero by (9) of the alternating packet since the path degree $p^{n+1}$ is $1\bmod3$. The old pairing computation applies to the transported basis through the whole cyclic isogeny, using its degree in the Weil pairing. The complementary projection from $A$ is zero by the result for $V$ just proved. Thus both height norms see just the specified projection and
$$
                 |\Theta(\chi)|^2
                     =|v|^2 \frac{\|V_C(\chi)\|^2}{\|V_A(\chi)\|^2},
                \qquad \|V_A(\chi)\|^2>0 .                       \tag{5}
$$

Use the Yuan–Zhang–Zhang formula and its normalization as in Sections 3–4 of the split quotient calculation, namely *The Gross–Zagier formula on Shimura curves* (2013), Theorem 1.2, as recorded in [W. Zhang, §§3.6–3.8, Theorem 3.2](https://math.mit.edu/~wz2113/math/online/CDM2013%20final.pdf). Only the new place requires calculation. The local character has conductor exponent $k=n+1$, even, and is trivial on $\mathbf Q_p^\times$. Its restriction to the last unit quotient is nontrivial by the order $p^n$. Normalize the compact unit torus to volume one. The matrix coefficient of the moved spherical vector at a translate has value $\phi_{2(k-j)}$ when the two paths agree for the first $j<k$ edges, and one for $j=k$. Here $j$ is the depth of the unit modulo scalars, truncated at $k$. Each stabilizer of depth at most $k-1$ has zero character integral. The stabilizer of depth $k$ has volume $1/((p+1)p^{k-1})$. Thus the raw integral is
$$
                      \frac{1-\phi_2}{(p+1)p^{k-1}}=p^{-k},
$$
using $\phi_2=-1/p$ from $a_p=0$. The local normalizers are identical for the two sources since the unramified spherical parameters are identical and the twisted local factors are one. The old local factors are unchanged, as at two and five the unramified anticyclotomic character is trivial, and at three the square of a uniformizer can be taken rational.

The individual central signs are also unchanged. For each CM character the unramified unitary part at the inert prime has value $-1$ on $p$, by the scalar $[-p]$ of square Frobenius. Its conductor multiplier at exponent $k$ is one. The normalized Gauss sum of the ramified anticyclotomic character is one. Indeed group the additive sum modulo $p^k$ by rational unit multiples, using the trace and the basis $1,\lambda$. The only nonzero inner sums have representatives $\lambda+p^{k-1}a$, $a\bmod p$. For $a=0$ the sum is $p^k-p^{k-1}$; for the other $a$ it is $-p^{k-1}$. The character at $\lambda$ is one by odd order and $\lambda^2=-3$, and its values on these $p$ representatives sum to zero by primitivity. Hence the sum is $p^k$ before division by the square root of the residue-ring size. The calculation is unchanged for the inverse character. At other split unramified places the two conjugate factors of the new character cancel in the root number.

The Rankin products therefore have precisely the factors in Section 4 of the split quotient calculation. The denominator in (5) gives the nonzero product $L(\psi_C\chi,1)L'(\bar\psi_B\chi,1)$. Cancelling the common second factor proves (2), with the very same
$$
                   D_0=|v|^2\,\frac{b_C}{b_A}
                         \frac{L(1,\pi_A,\operatorname{Ad})}
                              {L(1,\pi_C,\operatorname{Ad})}
$$
defined there from the fixed maps and the old local factors. In particular no comparison of two varying period lattices has been inserted at the wild prime.

One may read the left side of (2) on the integral ring as $(\Theta\Theta^\dagger)(\chi)$, where dagger conjugates $\mathcal O$ and inverts $\Gamma$. Indeed $\mathcal O[1/p]$ is unramified and the field of the character values is totally ramified. The simultaneous operation on the coefficients and the character values restricts on the algebraic point coordinates to the indicated complex conjugation. Equation (2) alone fixes a norm, without specifying the first signed coefficient of $\Theta$.
