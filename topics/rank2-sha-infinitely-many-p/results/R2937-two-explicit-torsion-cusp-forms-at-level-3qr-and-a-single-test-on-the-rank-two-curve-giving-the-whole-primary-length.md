# R2937 — Two explicit torsion cusp forms at level 3qr and a single test on the rank-two curve giving the whole primary length

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-two-explicit-torsion-cusp-forms-at-level-3qr-and-a-single-test-on-the-rank-two-curve-giving-the-whole-primary-length.md)。以下保留全部证明正文。

# Two explicit torsion cusp forms at level 3qr and a single test on the rank-two curve giving the whole primary length

Use $K=\mathbf Q(\sqrt{-3})$, $A:y^2=x^3+225$, and $g=\theta(\Omega)$ with the old cubic character. Let $n=p^a$, $p$ sufficiently large of either type. Choose two distinct good split regular primes $q,r\equiv1\bmod n$, both trivial on $\Omega$, mutually split in the degree-$n$ angular fields. Write $h_q,h_r$ for their angular logarithms on ideals, using a generator divided by its conjugate in the marked residue fields. In the following expansions first use indices coprime to $qr$, then at any other index erase its powers of $q,r$ before looking up the coefficient. Write $Q$ for the Fourier variable.

The following two series with zero constant term are weight-one **cuspidal** sections of level $\Gamma_0(3qr)$ and character $\chi_K$ over $\mathbf Z/n$:
$$
 \begin{split}
     E_0 &=\sum_{\mathfrak a} Q^{N\mathfrak a},\\
     H_{q,r} &= \sum_{\mathfrak a}
                         h_q(\mathfrak a)h_r(\mathfrak a) Q^{N\mathfrak a}.
 \end{split}                                                             \tag{1}
$$
Both use **all** ideals at $3$. They form a split free plane over $\mathbf Z/n$, with $U_3=U_q=U_r=1$. The connecting classes of the two sections are independent of exact order $p^a$ in the integral first coherent cohomology of the cuspidal weight-one sheaf. The first is the reduction of an Eisenstein form. No nonzero multiple of the second lifts even as a holomorphic form of this weight, level and character.

Use the one fixed old $\mu_A$-test of [the bare product identity](../notes/2026-12-13-a-bare-product-identity-with-trivial-inducing-character-and-the-original-rank-two-toric-test.md), with the indicated cyclic horizontal subgroups at $q,r$. Denote this functional by $P_A$. Its values satisfy
$$
 P_A(E_0)=0,\qquad
    \nu_a(P_A(H_{q,r}))=\min\{a,\nu_a(d_q)+\nu_a(d_r)\},                 \tag{2}
$$
where $d_s$ is the original first coefficient of the bounded cubic Brandt table at $s$. In particular
$$
       \min_{q,r}\nu_a(P_A(H_{q,r}))
         =\min\{a,\log_p|\Sha(A/\mathbf Q)[p^\infty]|\},                  \tag{3}
$$
with infinity allowed. The test uses no old cubic conductor in the modular form and no point on the companion curves in its evaluation. The finite length in (3) is the full length, with no factor of two left to take.

## Cuspidality on the actual integral lattice

Let $e=\theta(1)$ at level three with first positive coefficient one. In characteristic zero use the one-sided ideal series with **trivial** old inducing character. At each of $q,r$ choose either prime to omit and use the corresponding one-sided residue labels on generators of the ideals, with formal group elements in $C_n\times C_n$. This is the construction of the one-sided theta series using the first power of the labels. It is well defined since the units have order dividing six. Its nontrivial angular specializations are cuspidal: on any active split letter the finite inducing character is ramified on exactly one side, so it is not fixed by conjugation. At missing letters the omitted Euler root gives the one-sided stabilization. The trivial specialization is $(1-V_q)(1-V_r)e$, where $V_s f(z)=f(sz)$. Its constant term at infinity is zero, so the series as written with zero constant term has the correct specialization. Fourier inversion proves modularity on the common diamond cover, and the expansion principle gives integrality of every group coefficient at $p$.

At **any cusp**, the constant term in the group ring is supported in character space only at the trivial character. Consequently it is the product of the two group norms times a scalar integral at $p$: that scalar is its identity-label coefficient. This conclusion uses the integral coefficients on the cover, so there is no division by $n^2$ after reduction. For sign choices $\epsilon_q,\epsilon_r$ send the two group generators to $1+2\epsilon_q x,1+2\epsilon_r y$ in $(\mathbf Z/n)[x,y]/(x^2,y^2)$. Both norm elements then vanish since $n$ is odd. In particular every resulting coefficient vanishes at all cusps.

Take the equal average over the four choices, using the marked side for positive sign and its conjugate for negative. By the [sign calculation at the ramified Fourier indices](../notes/2026-12-13-the-exact-weight-one-quotient-without-mutual-splitting-and-a-simultaneous-sign-average-at-every-squarefree-level.md) the average descends to trivial moving diamonds. Explicitly, away from $qr$ averaging at $s$ replaces the one-sided signed factor by $1+h_s(\mathfrak a)t_s$, $t_q=x,t_r=y$. The retained prime at the other letter contributes no directed change by mutual splitting, and the signed scalar from its own power or a diamond change averages out. Conjugation of ideals kills the two linear coefficients. The average is therefore $E_0+xy H_{q,r}$ with precisely the coefficient rule (1). Descent can be made on a fine old cover with the old $\chi_K$ projector. At $3$ the ramified ideal has trivial odd angle, proving the last remaining $U$-identity.

## Genuine torsion and distinction from the Eisenstein line

For every split prime $s\nmid3qrp$ the coefficient recursion gives
$$
      (T_s-2)H_{q,r}
          =2 h_q(\mathfrak s) h_r(\mathfrak s)\, E_0,\qquad
                         (T_s-2)E_0=0 .                                  \tag{4}
$$
The two operators $T_s$ on the plane are zero for inert $s$. Indeed the ideal character on the two variables before averaging over conjugates is the product of the two angular factors, with fixed rational determinant. The split trace is $2+2xy h_q(\mathfrak s)h_r(\mathfrak s)$. One can prescribe both angles one by the split ray sequence and Chebotarev. The coefficients at $1,s$ then show this plane is split and free.

There are no characteristic-zero cusp forms here. At an exact new prime of exponent one with unramified central character, the two trace identities force $U_s^2=1/s$ on a weight-one new form when $\chi_K(s)=1$, contradicting bounded denominators as in [the old-plane obstruction](../notes/2026-12-13-one-nonliftable-weight-one-class-at-first-power-level-gives-the-original-horizontal-derivative-with-exact-precision.md). Removing both primes leaves level three, where the valence bound $[\mathrm{SL}_2(\mathbf Z):\Gamma_0(3)]/12=1/3$ excludes even the required order one at infinity. Thus the integral connecting map from the cusp sections modulo $n$ is injective. The characteristic-zero Eisenstein space is spanned by the degeneracies of $e$: a nontrivial inducing character at a new prime would force both inducing characters ramified there, impossible at exponent one. At level three the two orders of the pair $1,\chi_K$ give the same weight-one Eisenstein line. Therefore $T_s-2$ vanishes on every characteristic-zero form for split $s$ as above. Relation (4) excludes a lift of any nonzero multiple of $H_{q,r}$ in the full space.

## The period and the exact length

The double deletion $(1-V_q)(1-V_r)$ on the average gives the bare series for trivial inducing character specialized at $1+x,1+y$, since both $U$ operators act by one. On the original oriented old torus sum this deletion multiplies the value by
$$
                        (1-b_{A,q}/q)(1-b_{A,r}/r)
$$
using the oriented arithmetic roots from the bare comparison. This is a unit at the study place. The constant value is zero since the empty Eisenstein period on $A$ vanishes. By the mixed formula of the bare product identity the value on the $xy$ coefficient is a unit times the product of the two first bare $B$ coefficients. The latter have the same valuations as $d_q,d_r$: the other letter deletes by a unit at augmentation, and the empty $B$ period is zero. This proves (2).

For the upper bound on the attained valuation choose two scalar primes attaining the original half-length separately, while imposing mutual angular splitting. This is allowed by the [successive prescription of cross labels](../notes/2026-12-13-recovering-all-elementary-lengths-when-every-two-first-power-levels-have-lost-their-mixed-term.md), taking both labels zero: the independent inertia translations used there fix the full-depth control field for the original first obstruction. Use the full-depth two-row commutator prescription when the finite half-length is below $a$, and the baseline when it is not. Thus for finite half-length $v$ successive positive-density choices give both valuations $\min(a,v)$, and every pair has both valuations at least that large. For the infinite case both vanish modulo $n$ on every allowed pair. This proves (3).

The whole usual primary is consequently finite exactly when $H_{q,r}$ has nonzero horizontal test at some depth and pair. A general nonvanishing statement at the specified old CM test for infinitely many different study primes has not been obtained from the independent torsion classes.
