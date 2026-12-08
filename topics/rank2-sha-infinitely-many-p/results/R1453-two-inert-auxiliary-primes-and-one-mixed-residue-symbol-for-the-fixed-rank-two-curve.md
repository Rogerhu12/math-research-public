# R1453 — 两个惯性辅助素与固定秩二曲线的混合有限群符号

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-two-inert-auxiliary-primes-and-one-mixed-residue-symbol-for-the-rank-two-curve-with-coefficient-225.md)。以下保留全部证明正文。

# Two inert auxiliary primes and one mixed residue symbol for the rank-two curve with coefficient 225

Let $K=\mathbf Q(\delta)$ with $\delta^2=-3$, let $E:y^2=x^3+225$, and let $R:y^2=x^3-1800$. Use the original quartic toric vector $f$ on the definite algebra ramified at $3,\infty$, with its fixed integral descent normalization and its original finite toric character. Write $\chi_{-8}$ for the quadratic twist relating $E$ and $R$. Use the two actual primitive CM characters, the elliptic-unit system, and the Néron and Betti coordinates of [the split-prime symbol](../notes/2026-12-08-a-finite-split-prime-symbol-for-the-ordinary-primary-group-of-the-curve-with-coefficient-225.md).

Take two **different** good rational primes $q,r$ inert in $K$, away from the old level and fixed smoothing choices. For $t=q,r$ put
$$
             C_t=\mathbf F_{t^2}^{\times}/\mathbf F_t^\times,
             \qquad d=\gcd(q+1,r+1).
$$
Identify the first neighbors at $t$ with the free transitive $C_t$-orbit of a chosen neighbor of the physical spherical base vertex. At both primes move one step, retaining the same vector at all old places. Denote the table at these $(q+1)(r+1)$ marked vertices by $f(u,v)$. Use the fixed rational normalizer of the old row. Its two local actions are inversion followed by multiplication by fixed $\kappa_q\in C_q,\kappa_r\in C_r$. This follows since it induces the nontrivial automorphism on each nonsplit torus, and $\bar u=u^{-1}$ in $C_t$. Its fixed descent and normalization from the single-split calculation give
$$
   \overline{f(u,v)}=f(\kappa_q/u,\kappa_r/v).
$$
Indeed the rational normalizer acts simultaneously at both new places, fixes the spherical datum at the remaining good places and carries the original old row to its Hermitian conjugate. The second coefficient involution fixing $K$ and negating $i$ acts on the full row by $\chi_{-8}\circ\operatorname{nrd}$. Here the norm component at the pair of vertices is $qr$. Define
$$
 \begin{array}{c|c|c}
 \chi_{-8}(qr)& F(u,v)\in\mathcal O_K & b(u,v)\in\mathbf Z\\ \hline
 +1& f(u,v)& F(u,v)+\overline{F(u,v)}\\
 -1& f(u,v)/i&(F(u,v)-\overline{F(u,v)})/\delta .
 \end{array}                                                      \tag{1}
$$
The imaginary trace in the second row is integral since $\omega-\bar\omega=\delta$ for $\omega=(-1+\delta)/2$.

Form the single residue
$$
    W_{q,r}=\sum_{u\in C_q,\,v\in C_r}b(u,v)(u\otimes v)
                 \quad\in C_q\otimes_{\mathbf Z}C_r,\qquad
    I_{q,r}=[C_q\otimes C_r:\langle W_{q,r}\rangle].
                                                                    \tag{2}
$$
The tensor group is cyclic of order $d$. Every sufficiently large inert prime divisor of
$$
                    \frac{d}{\gcd(d,I_{q,r}^{\,2})}                  \tag{3}
$$
has finite usual $\Sha(E/\mathbf Q)[p^\infty]$. The expression in (3) uses two rational primes and the fixed table with no study prime in its definition. The auxiliary admission condition for a given inert $p$ is simply $p\mid q+1$ and $p\mid r+1$.

## Two full ray groups and their degree-one toric factors

Fix $p\mid d$ outside the finite exclusions, and put $h=v_p(d)$ and $k_t=v_p(t+1)$. The full maximal ray $p$-group for the prime $(t)$ of $K$ is the $p$-quotient $G_t$ of $C_t$ and has order $p^{k_t}$. In fact $p\nmid(t-1)$, the global units have order six, and $h_K=1$. The fields for $q$ and $r$ have disjoint ramification and their product has group $G_q\times G_r$. Conjugation acts by inversion throughout. The prime $(p)$ splits completely since its rational generator is a residue-field scalar in either $C_t$. Likewise $(q)$ splits completely in the $r$-field and $(r)$ in the $q$-field. Both primitive CM characters at $(t)$ have arithmetic Frobenius $-t$, as the eigenvalue of the square of trace-zero good rational Frobenius. Thus each is one modulo $p^h$ and the cyclotomic character $t^2$ is also one there. Both primes are admissible over $K$ for the original rank-one coefficient module. The two full ray groups can have different orders, and we use each with its own generator and full derivative before reducing coefficients modulo $p^h$.

Let $\Theta$ be the unaveraged pushforward of $f(u,v)$ to the full product $G_q\times G_r$ with the original Artin signs. Its pushforward to either single group is exactly zero. On a fiber this is the adjacency sum over all first neighbors in the omitted place. Its spherical eigenvalue is $a_t=0$ because the fixed ambient representation is dihedral induced from $K$ and $t$ is inert. This proves both zero marginals, pointwise already on the full residue circles.

Here is the local constant in the complete signed product comparison. On the normalized spherical vector at $t$ let $\phi(2)$ be the inner product of two different first neighbors. The adjacency recurrence gives $0=1+t\phi(2)$. The torus acts freely and transitively on those $t+1$ neighbors. For a nontrivial character $\xi$ of $G_t$ the probability toric integral on one chosen neighbor against its Hermitian dual is
$$
             \frac{1-\phi(2)}{t+1}=\frac1t.
$$
At $t$ the two unitary Satake parameters are $i,-i$. The adjoint factor is $(1-t^{-1})^{-1}(1+t^{-1})^{-2}$. The factor $L_t(1,\eta_K)$ is $(1+t^{-1})^{-1}$, and the primitive ramified base-change Euler factor is one. Thus the usual local normalization $L_t(1,\eta_K)L_t(1,\operatorname{Ad}\pi)/\zeta_t(2)$ multiplies the raw integral by $(1+t^{-1})^{-2}$. The resulting factor is $t/(t+1)^2$. The actual unaveraged table pays $(t+1)^2$ in the squared period and leaves exactly $t$. This applies independently at $q,r$.

Use the two finite Robert arrays $Z_C$, $C=E,R$, on this product, localized at the shared split study prime and normalized by $p\exp^*/(p+1)$. Kato's Proposition 15.9, identity (15.9.1), gives the primitive-period value with the auxiliary Euler factors deleted and with opposite Fourier characters on the two primitive curves. The fixed Betti ideal label, if recorded in an Artin coordinate on this product, contributes its group element. The fixed smoothing factor is either removed by the original normalization or retained as a unit: its augmentation in each $p$-group is a fixed unit at all the allowed study primes. Kato's Fourier identity already reads the imprimitive value, so no additional local Gauss sum is divided out from either integral array. At $p$ both fields are split, so the deleted study factor is the common $1+1/p$ as before. [Kato, Proposition 15.9](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=143)

At a character primitive at both auxiliaries, Waldspurger's formula on the fixed quartic transfer, with the two local calculations above, therefore gives the same fixed nonzero period comparison times $qr$, up to the integral units just specified. The comparison has no new factor divisible by $q+1$ or $r+1$. At a character primitive at just one auxiliary the $E$ and $R$ primitive central values both vanish. To see the sign, for the nontrivial odd-order character at $t$ compute its finite unit Gauss sum by partition into $\mathbf F_t$-lines in $\mathbf F_{t^2}$. The unique trace-zero line has nonzero-point sum $t-1$, the others have sum $-1$, and the nontrivial quotient character sums to zero on all lines. The Gauss sum is $t\,\xi(\delta)=t$ because $\delta^2$ is rational and the character has odd order. The unramified unitary CM value at the uniformizer is $-1$, so the conductor-one epsilon factor changes the original sign by $-1$. At other places the unramified twisting factors are $p$-power roots of unity. Their product must be one because the global CM twists are conjugate self-dual and have real root number. Both original signs are positive. This proves the claimed zero along either nontrivial axis, even when the Euler factor at the omitted inert prime is kept. At the trivial character the $E$ value is zero by its known central vanishing. The axes of the table are zero as proved by the adjacency recurrence. Finite Fourier inversion consequently yields on the full product
$$
     \Theta\Theta^\dagger=\mathcal U_{q,r}\,qr\,Z_E Z_R^\iota ,       \tag{4}
$$
where $\mathcal U_{q,r}$ is integral and invertible after the same fixed exclusions. Here the involution includes conjugation of coefficients on the left and inversion of group elements. The Robert and torus orientations on the right are those giving opposite twists. The unchanged old and Betti factors, group elements, and fixed smoothing units are the only units used in (4).

## The mixed coefficient

Take actual augmentation variables $S,V$ for the two full cyclic groups and work modulo $p^h$. Local norm relations show that both $Z_C$ have identically zero pushforward onto either axis in this ring: the omitted prime has Frobenius one on the other ray field, and its constant Euler multiplier is zero modulo $p^h$ by $-t\equiv1$. Therefore both belong to $(SV)$ in the reduced group ring. This ideal assertion follows by splitting each factor into its constant and augmentation summands over the coefficient ring.

Suppose $\Sha(E/\mathbf Q)[p^\infty]$ is infinite. The dual module in the original proof then has zero Fitting ideals of indices zero, one and two. The corrected one- and two-prime Kolyvagin derivatives of the original Robert system vanish at these indices, as do the raw derivatives by the lower-index correction formula. Use the full operators $\sum_{a=1}^{p^{k_t}-1}a\,\sigma_t^a$ as in [the two split-prime indices](../notes/2026-12-08-two-indices-at-a-split-prime-for-all-inert-divisors-of-the-point-count-of-the-curve-with-coefficient-225.md). Applying the integral study functional to the raw two-prime derivative gives the vanishing of the coefficient of $SV$ in $Z_E$ modulo $p^h$. Reversing an Artin generator changes only its unit factor. Consequently there
$$
           Z_R\in(SV),\qquad Z_E\in(S^2V,SV^2).
$$
Since $p>3$ and $k_q,k_r\ge h$, the cyclic relations have all coefficients through degree two separately zero modulo $p^h$. The coefficient of $S^2V^2$ on the right of (4) is zero.

Choose discrete logarithms $i_q,i_r$ in the two $p$-quotients. The two exact zero marginals give $\Theta\in(SV)$ even before reduction. Up to the unit phase of (1), its $SV$ coefficient is
$$
                  M=\sum_{u,v} i_q(u)i_r(v)F(u,v)\bmod p^h .
$$
Inversion on both coordinates preserves this mixed sign. The $S^2V^2$ coefficient of the left of (4) is $M\bar M$, so $v_p(M)\ge\lceil h/2\rceil$ at the unique inert place. Reflection of both indices changes the product $i_q(u)i_r(v)$ by terms depending on at most one of the coordinates. Their sums against the table vanish by the two marginals. Therefore $\bar M=M$ for the first line of (1) and $\bar M=-M$ for the second, modulo $p^h$. The coordinate of $W_{q,r}$ in (2) is respectively $2M$ and $2M/\delta$, both with the same valuation. A change of origins again contributes only marginals. Changes of generators multiply the coordinate by a unit. We have proved
$$
   \Sha(E/\mathbf Q)[p^\infty]\ \text{infinite}
        \quad\Longrightarrow\quad 2v_p(I_{q,r})\ge v_p(d).
$$
This is the contrapositive of (3). Dirichlet's theorem gives arbitrarily many admissible pairs for any fixed inert $p$, by taking both primes congruent to $-1$ modulo $3p^h$. It imposes no restriction on their mixed residue (2). The required infinitude of distinct prime divisors in (3) remains open.
