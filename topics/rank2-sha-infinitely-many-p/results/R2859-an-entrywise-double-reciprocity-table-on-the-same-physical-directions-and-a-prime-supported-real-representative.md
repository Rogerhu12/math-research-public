# R2859 — An entrywise double reciprocity table on the same physical directions and a prime-supported real representative

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-an-entrywise-double-reciprocity-table-on-the-same-physical-directions-and-a-prime-supported-real-representative.md)。以下保留全部证明正文。

# An entrywise double reciprocity table on the same physical directions and a prime-supported real representative

Fix $t>5$, $K=\mathbf Q(\sqrt{-3})$, $L=K(\mu_t)$, $F=L^+$, and a primitive $\zeta\in\mu_t$. Write $J=\operatorname{Gal}(L/\mathbf Q)$, $\chi_K$ for the quadratic character of $K$ on $J$, and $\omega$ for its action on $\mu_t$. Keep the [actual forward and reverse angular markings](../notes/2026-12-12-forward-angles-on-genuine-native-rows-separated-by-the-reverse-power-residue-of-the-same-prime-direction.md).

There is a positive-density family of strong rational primes $q$ for which one may select a generator $\Pi_q$ of a prime ideal of $L$ of norm $q$, with $\Pi_q\equiv1\bmod720t^3\mathcal O_L$. Take $\pi_q=N_{L/K}\Pi_q$ and $\gamma_q=\pi_q/\bar\pi_q$. For a distinct split prime $l$ with a degree-one generator $\Pi_l$ in $L$ satisfying $\Pi_l\equiv1\bmod t^3$, put $\beta_l=N_{L/K}\Pi_l$ and $\gamma_l=\beta_l/\bar\beta_l$. In particular $l\equiv1\bmod t$, and its old generator type can be nontrivial. Use the index $\ell_q(x)$ of $x^{(q-1)/t}$ to $\zeta$ in the residue at $\Pi_q$, and likewise at $\Pi_l$. For $\sigma\in J$ put
$$
             b_\sigma(q,l)=
               \operatorname{ind}_\zeta
                          \left(\frac{\sigma\Pi_q}{(\Pi_l)}\right)_t .
$$
The following identities are all in $\mathbf F_t$:
$$
 \begin{split}
 b_\sigma(q,l)&=\omega(\sigma)b_{\sigma^{-1}}(l,q),\\
 \ell_l(\gamma_q)&=\sum_{\sigma\in J}\chi_K(\sigma)b_\sigma(q,l),\\
 \ell_q(\gamma_l)&=\sum_{\sigma\in J}
                           \chi_K(\sigma)\omega(\sigma)^{-1}b_\sigma(q,l).
 \end{split}                                                              \tag{1}
$$
Thus the two physical readings use two specified character components of a single $2(t-1)$-entry table.

**Freedom on a genuine last factor.** Fix $q,\Pi_q$, an old type $y$ with active first-power column, $k\ge1$, $h\ge k+1$, and a unit residue $d\bmod q^h$. Every vector $(x_\sigma)_{\sigma\in J}$ satisfying
$$
                      \sum_\sigma x_\sigma=\ell_q(d)                        \tag{2}
$$
occurs as the complete reverse table $(b_\sigma(l,q))_\sigma$, with $l\equiv d\bmod q^h$ and $\beta_l\bmod720=y$ up to units. A positive density of rational primes $l$ admit such marked generators and are last directions of exact-layer original products $G_n$, $v_q(n)=k$, at the fixed nonzero valuation of this old type. All other exterior directions in that product have smaller first possible index. In particular the nonconstant character components of this marked last factor can vary independently subject only to (2). If the entire native logarithm vanishes, its earlier physical factors must cancel the specified forward component, even after the other components have been prescribed.

**A representative supported only at $q$.** Let $e_\sigma$ be the centered integer representative of $\chi_K(\sigma)\omega(\sigma)^{-1}\bmod t$. Then
$$
                          A_q=\prod_{\sigma\in J}(\sigma\Pi_q)^{e_\sigma}     \tag{3}
$$
is the [marked reciprocal Kummer class](../notes/2026-12-12-an-optimal-height-totally-positive-norm-one-representative-for-the-moving-reciprocal-angular-character.md) for the given $\ell_q$. It is a totally positive norm-one element of $F$ with divisor supported only over $q$. One may balance $\Pi_q$ itself so that all real conjugates of $A_q$ have uniformly bounded positive absolute values and
$$
                            h(A_q)=\frac{t+1}{8}\log q+O_t(1).
$$
The reciprocal evaluation of (3) applies to all exterior physical directions, even those without a marked $\Pi_l$ or with $l\not\equiv1\bmod t$.

## Primary generators and the two table entries

The ray class prime theorem in $L$ supplies prime ideals of absolute degree one in any given ray class. Their rational norms are completely split in $L$ since $L/\mathbf Q$ is Galois. Those in the principal ray class modulo $720t^3$ give the stated family of $q$; the corresponding sets have natural positive density, equivalently by Chebotarev in the normal closure. At every place over $t$ an element congruent to one modulo $t^3$ is a $t$th power, by Hensel's lemma at $1$ with $v(a-1)>2v(t)$.

For degree-one prime generators at distinct rational primes, the Hilbert product formula for the pair $\sigma\Pi_q,\Pi_l$ gives
$$
                   \left(\frac{\sigma\Pi_q}{(\Pi_l)}\right)_t
                     =\left(\frac{\Pi_l}{(\sigma\Pi_q)}\right)_t.
$$
Both are primary at every place over $t$. At all other finite places except the two marked prime ideals both elements are units, so the tame Hilbert symbol is one. The complex places have trivial symbol. Taking the index and moving the denominator back by $\sigma^{-1}$ proves the first identity in (1), including the factor $\omega(\sigma)$. The physical direction is exactly $\gamma_q=\prod_{\sigma\in J}(\sigma\Pi_q)^{\chi_K(\sigma)}$. Taking its index at $\Pi_l$ gives the second identity. Interchanging $q,l$ and using the first identity proves the third. A change of a generator of the physical prime of $K$ only changes that direction by an old root of unity, killed by the index.

To realize (2), prescribe $\Pi_l$ at the distinct prime powers $(\sigma^{-1}\Pi_q)^h$ so that the residues of $\sigma\Pi_l$ at $(\Pi_q)^h$ are units $u_\sigma$ of indices $x_\sigma$. Their product is $N_{L/\mathbf Q}\Pi_l\bmod q^h$. Choose all but one of the units freely in their index classes, and determine the last from their prescribed product $d$; it has the required index precisely by (2). At the old primes prescribe a unit class with norm to $K$ equal to $y\bmod720$. The extension $L/K$ is unramified there, so local norms of units are onto and lift to the required precision. Prescribe one modulo $t^3$ as well. The Chinese remainder theorem and ray class prime theorem in $L$ give positive density of marked primes. The positive density passes to rational norms even if more than one marking works, by the finite Galois closure and the bounded number of markings as ray classes. The indices are unchanged by the allowed ray generator changes. Remove the nonremovable primes using [the exact-layer elimination](../notes/2026-12-12-eliminating-exterior-prime-directions-by-genuine-multiples-up-to-a-set-smaller-than-every-logarithmic-density-bound.md). In this first-power type the frontier index is linear in $l$, so the $O_{q,k}(X/\log^2 X)$ exception is negligible in every fixed positive-density prescription. This proves the last-factor assertion. The characters of $J$ form a basis over $\mathbf F_t$ since $J$ is abelian of exponent dividing $t-1$ and $t\nmid |J|$.

## The marked real representative and arbitrary exterior primes

Full complex conjugation $c$ has $\chi_K(c)=\omega(c)=-1$, so $e_{c\sigma}=e_\sigma$. Pairing conjugates shows $A_q\in F$ is totally positive. Its valuations at the $t-1$ primes of $F$ above $q$ are the centered nonzero residues, each once, and their sum is zero. Thus its norm is one. The logarithms of the absolute values of $\Pi_q$ at complex embeddings can be balanced about $\log(q)/[L:\mathbf Q]$ within a bounded distance by multiplying by a ray unit congruent to one modulo $720t^3$. This follows from the unit theorem for the full-rank ray-unit subgroup. The common mean cancels in (3), proving the claimed archimedean bounds. The symmetric height calculation in the linked theorem gives the stated height.

To verify the exact marking for all physical directions, take any split exterior prime $l\ne t,q$ with generator $\beta$ in $K$, and take a prime $\mathfrak L$ above $(\beta)$ in $L$. Let $f=f(\mathfrak L/\beta)$. The class of $A_q$ transforms by $\omega$ under $\operatorname{Gal}(L/K)$, so its residue symbol at all $(t-1)/f$ primes above $(\beta)$ has the same $\zeta$-index $b$. Apply the Hilbert product formula over $L$ to $\beta,A_q$. The local terms at $t$ are trivial because $A_q$ is locally a $t$th power. At the primes above $(\beta)$ the exponent from the residue of $A_q$, with the symbol placed on the opposite side of the product formula, totals $(t-1)b/f$. At the primes above $q$, the sum of the corresponding exponents from the residue of $\beta$ is
$$
 \sum_{\sigma\in J} e_\sigma\omega(\sigma)
                         \ell_q(\sigma^{-1}\beta)
       =(t-1)(\ell_q(\beta)-\ell_q(\bar\beta))
       =(t-1)\ell_q(\gamma_l).
$$
This uses that $\sigma^{-1}\beta$ is either $\beta$ or $\bar\beta$, so the displayed applications of $\ell_q$ take place in $K$. The two sums are equal by the tame symbol formula. Hence $f^{-1}b=\ell_q(\gamma_l)$. When $l=t$ splits in $K$, the same product formula with its prime generator gives $\ell_q(\gamma_t)=0$, matching the locally trivial Kummer character. Corresponding equalities for prime ideals of $K$ inert over $\mathbf Q$ give zero on rational generators, by the same product formula; equivalently the displayed equality for all split primes already identifies the two characters on degree-one primes and hence everywhere by Chebotarev over $K$ after descent. For the latter descent, the Kummer group over $L$ has trivial conjugation action by $\operatorname{Gal}(L/K)$, and the central extension of a cyclic group by the coprime cyclic group of order $t$ is abelian. Its unique $t$-part is defined over $K$.

In particular (3) supplies an exterior-error-free representative for every physical summand of $G_n$ on this positive-density family. The independent character components in (1) are compatible with cancellation of the complete forward sum on a native row; a bound or relation for its earlier factors is still needed.
