# R3269 — One split and one inert Steinberg place always attain the full minimum and realize the original truncated Sha as an entire rank-zero group

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-split-and-one-inert-steinberg-place-always-attain-the-full-minimum-and-realize-the-original-truncated-sha-as-an-entire-rank-zero-group.md)。以下保留全部证明正文。

# One split and one inert Steinberg place always attain the full minimum and realize the original truncated Sha as an entire rank-zero group

Let $E:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$. For every sufficiently large prime $p$ split in $K$ and **every** $a\ge1$ there are a good split $q$ and a good inert $r$, and a genuine characteristic-zero newform $g$ of weight two, trivial character and exact level $Nqr$ for $N=\operatorname{cond}(E)$, such that

* at a completion $\mathbf Q_p$ its lattice $T_g$ is congruent to $T_p E$ modulo $p^a$, both new signs are positive, both actual monodromy valuations are $a$, and the old types are unchanged;
* the **whole** usual discrete Selmer group of this lattice is finite and
$$
          G(T_g)\ \simeq\ \Sha(E/\mathbf Q)[p^a] .                     \tag{1}
$$
In particular there are no extra elementary divisors of length greater than $a$. For $a>\mu_E$ (in particular for all $a\ge2$) the central value is nonzero and
$$
       v_p(L^{\rm alg}(g,1))
           = 2a+\ell\Sha(E/\mathbf Q)[p^a]
           = \ell\operatorname{Sel}_{p^a}(E/\mathbf Q),                \tag{2}
$$
with the canonical plus period and $v_p(p)=1$. Here $\ell$ denotes length. Infinitely many such pairs exist at each fixed $p,a$. The number of new primes is independent of the size and corank of the original usual primary group. No assumption about the finiteness of that group is used.

The [minimum theorem](../notes/2026-12-13-the-minimum-absolute-central-value-valuation-of-genuine-steinberg-lifts-is-the-entire-original-truncated-selmer-length.md) attained (2) using as many new places as the number of length-$a$ factors in the old truncated Selmer group. In the construction below exactly two old rational directions are removed. Every surviving length-$a$ factor is retained but prevented from lifting further.

## Residual directions and a matrix to be forced

Use $T_0=T_p E$, $S_a,U_a,b_{T,a}$ and $h_{ij}$ as in the [two-step obstruction formula](../notes/2026-12-13-a-two-step-galois-extension-and-the-exact-change-of-the-last-selmer-lifting-obstruction-under-genuine-steinberg-raising.md). Write $P_1,P_2$ for a fixed rational Mordell–Weil basis modulo torsion. Their Kummer classes give two independent directions in $U_a(T_0)$. Complete these to a basis by $x_1,\ldots,x_e$. Thus $e$ is even and $e\le p-3$ by the parity and dimension bounds in the minimum theorem. Choose the extra representatives and center cochains there as in the obstruction formula. Let
$$
                 D=(b_{T_0,a}(x_i,x_j))_{i,j=1}^e .
$$
Fix an invertible alternating $e$-by-$e$ matrix $J$ over $\mathbf F_p$. Use the empty determinant $1$ when $e=0$. We will arrange that the actual new obstruction matrix on the surviving directions equals
$$
                              D+A_q J                                  \tag{3}
$$
for a nonzero scalar $A_q$ avoiding the roots of $\det(D+XJ)$. The polynomial is nonzero of degree $e$. In particular there is a $\delta\in\mathbf F_p^\times$ such that $\det(D+\delta J)\ne0$. This argument does not need a determination of $D$ or an alternating-pairing theorem for the new abelian variety.

## Candidate split primes

Use the adjoint classes and trace functionals of the [strong double-raising theorem](../notes/2026-12-13-arbitrarily-deep-strong-double-level-raising-with-rational-p-adic-coefficients-exact-tame-depths-and-the-entire-original-truncated-usual-sha.md). For each split candidate $q$, its old Frobenius has eigenvalues $1+p^a d$ ($d$ a unit) and a unit not congruent to $\pm1$ modulo $p$. Set $n_q=(q+1-a_q(E))/p^a\bmod p\ne0$. Prescribe the finite row on the two marked points to be $(1,0)$ and all the extra $x_i(F_q)$ to be zero **as vectors**. At a chosen residual Frobenius with ordered eigenvalues $1,q$, normalize the positive tame root inertia to be any fixed nonzero matrix from the first line to the second, using a chosen tame generator. Let $z_q$ denote the corresponding old adjoint class minimally ramified elsewhere.

We can prescribe, at $q$,
$$
                 -\operatorname{inv}_q(z_q\cup h_{ij})=J_{ij}.        \tag{4}
$$
Here the left side uses only the prescribed local root, not a yet unknown global trace. For precision in this Chebotarev prescription, fix a primitive $p$th root of unity globally and at the chosen place normalize tame inertia by its action on a $p$th root of a local uniformizer, with this same primitive root as ratio. Then the local unramified–tame pairing, for given residual Frobenius and a fixed inertia matrix, is the same nonzero functional on $W/(F_q-1)W$ at all candidates. Indeed the tame restriction of a cocycle is a map $\mu_p\to A$ by that ratio. Cupping with the unramified class and taking the residue in $H^1(\mathbf F_q,\mathbf F_p)$ contracts this map with the unramified Frobenius value and evaluates on arithmetic Frobenius, up to the fixed cup-order sign. This follows from the unramified/tame edge map or the Kummer pairing of a uniformizer with an unramified character. In particular one could first prescribe a common nonzero scalar times $J$ and rescale the inertia generator of the adjoint class to get (4).

The joint prescriptions are possible. Over $F=\mathbf Q(E[p])$ the old higher division group is abelian and unaffected by the commutators of the obstruction formula. The residual vector translations are independent of it by the nontrivial scalar action on $V=E[p]$ and trivial conjugation on the diagonal division group. After fixing those vectors, arbitrary central corrections give (4) by that formula. At each new place choose a decomposition embedding giving the chosen representative of the Frobenius conjugacy class. All the extra cocycles then vanish on the full decomposition group since they were unramified. Choose $p-1$ distinct $q$ this way. They need not have small norm.

## One common inert prime and the unknown self term

At $r$ prescribe residual Frobenius in the complex-conjugation class and
$$
                  r\equiv-1+p^a\delta\bmod p^{a+1}.
$$
Take the finite marked row to be $(0,1)$, all extra vectors $x_i(F_r)=0$ and all $h_{ij}(F_r)=0$. With $D_v(z)=\operatorname{tr}(z(F_v)\bar\rho(F_v))$, prescribe also for every candidate
$$
        D_r(z_q)=1,\qquad
        \frac{(\alpha_q-\bar\alpha_q)
                        \log_r(\alpha_q/\bar\alpha_q)}{n_q}
                    \quad\text{nonzero and pairwise distinct}.         \tag{5}
$$
Here $\alpha_q$ is the oriented CM generator and the order-$p$ ray logarithm is read by the $p$th-power symbol with a common identification. The private-inertia argument of the strong double-raising theorem applies to the already chosen $q$. Namely, inertia at $q$ changes the $q$-adjoint root and the $q$-radical translation, leaving all the other readings and the old residual translations unchanged. Conjugation by a residual scalar with square different from one separates the root from the radical. On the inert Frobenius component the root has nonzero trace reading and the radical has twice the chosen translation on squaring. The determinant and two-point prescriptions are compatible by the scalar argument. Finally the central correction over $F$ changes none of these prescriptions: each $z_q$ restricts to a homomorphism on $G_F$, the radicals are Kummer over $F$, and the determinant is abelian. Thus even after (5) the centers may all be set to zero. Chebotarev gives infinitely many $r$.

Let $z_r$ be the positive inert root class, with one fixed nonzero normalization. Its diagonal projection gives
$$
        D_q(z_r)=C_r(\alpha_q-\bar\alpha_q)
                              \log_r(\alpha_q/\bar\alpha_q),\quad C_r\ne0 .
$$
This is the ray-character formula of the strong double-raising theorem. The scalar $C_r$ and the self reading $w=D_r(z_r)$ are common to all candidates. The actual positive lifts exist and are congruent modulo $p^a$ by that theorem: its invertible two-by-two tangent matrix only requires the two cross terms nonzero, and replacing its prescribed nonzero determinant discrepancy by $\delta$ changes only the right side of the trace equation. In particular the split self term is zero and the adjoint difference of each lift at the next digit is
$$
               t=A_q z_q+B_q z_r,\qquad
          B_q=n_q/D_q(z_r),\quad A_q=\delta-w B_q                      \tag{6}
$$
in cohomology. By (5) the $B_q$ run through $\mathbf F_p^\times$. If $w=0$, every $A_q=\delta$ works. Otherwise the $p-1$ distinct choices of $A_q$ avoid the at most $e+1<p-1$ forbidden values for at least one candidate. Fix it. Both entries are nonzero, so both positive monodromy valuations are exactly $a$.

## Exact stopping of all surviving factors

The original marked plane maps bijectively onto the two depth-$a$ finite local groups by its residual rows. The true new conditions therefore give
$$
 S_a(T_g)=\ker\big(S_a(T_0)\longrightarrow
                         H^1_f(\mathbf Q_q,E[p^a])\oplus
                         H^1_f(\mathbf Q_r,E[p^a])\big)
                  \simeq\Sha(E/\mathbf Q)[p^a].
$$
This is the finite local computation of the strong double-raising theorem. Under the residual identification $U_a(T_g)$ is precisely the span of the extra $x_i$: their rows vanish at both places, and any old lift of an $x_i$ can be made strict there by subtracting a combination of marked points with both coefficients divisible by $p$. This supplies the common lifts required by the obstruction formula, including when $a=1$. The quotient by the marked plane removes exactly two free summands.

Now (4), the zero centers at $r$ and (6) give (3) by that formula. The matrix is nonsingular. Therefore $U_{a+1}(T_g)=0$, proving (1) for the entire group. For $a>\mu_E$ apply the [integral cyclotomic transfer](../notes/2026-12-13-deep-congruences-transfer-the-integral-cyclotomic-main-conjecture-from-the-original-cm-curve-to-every-simultaneously-raised-ordinary-form.md) and the rank-zero specialization in the minimum theorem. The two exact rational component valuations $a,a$ give (2).

Consequently one may take the minimum in the earlier theorem over **only** a positive split and a positive inert Steinberg place, at every permitted depth, even if the old usual $p$-primary has positive corank. Nonvanishing of one such central value alone cannot distinguish the old corank. One still needs value strictly below $4a$ at some depth for infinitely many different study primes.
