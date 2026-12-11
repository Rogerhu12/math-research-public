# R1861 — A positive Robert trace and a two-place Weil cup of arbitrarily large order at the study prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-positive-robert-trace-and-a-two-place-weil-cup-of-arbitrarily-large-order-at-the-study-prime.md)。以下保留全部证明正文。

# A positive Robert trace and a two-place Weil cup of arbitrarily large order at the study prime

Keep the curve $E:y^2=x^3+225$, the CM field $K=\mathbf Q(\omega)$, a sufficiently large inert study prime $p$, and the one-sided ray field $A=D^{D_p}$ of [the independent singular residues](../notes/2026-12-11-independent-singular-residues-of-one-derived-robert-class-with-the-full-usual-selmer-group-locally-zero.md). Choose a conductor from that theorem for which the singular row over $A$ is nonzero modulo $p$. The same $p,A$ will serve for every increasing precision. Let $G=\operatorname{Gal}(A/K)$, $v$ one study place of $A$, and $\mathcal O=\mathcal O_{K,p}$. In the native differential put
$$
                 d_g=p\exp^*(\operatorname{loc}_v(gz_A))\in\mathcal O ,
                 \qquad S=\sum_{g\in G}d_g\overline{d_g}\in\mathbf Z_p ,
$$
where the bar is the nontrivial automorphism of the unramified quadratic field $K_p/\mathbf Q_p$. The same functions of the **same** class $z_A$ occur at every precision. We prove that $s=v_p(S)$ is finite. For every $a>s$, with $b=p^a$, there are split primes $q=\lambda\bar\lambda$ for which the original one-prime derivative $\kappa_{A,\lambda}$ satisfies
$$
  \Xi_\lambda=
  \operatorname{Cor}_{A/K}\big(z_A\bmod b\ \cup_{e_b}\ [\delta]\kappa_{A,\lambda}\big)
             \in \operatorname{Br}(K)[b],\qquad \delta=1+2\omega.
$$
It has local order exactly $p^{a-s}$ at $\lambda$ and at the unique place over $p$, with opposite invariants. Every other invariant vanishes. These $q$ can simultaneously have zero localization on the entire usual $\operatorname{Sel}_b(E/A\bar A)$, and indeed on the larger usual group in the cited construction. The cup uses the same Robert system twice. Its two-place assertion concerns the Weil-pairing coefficient $\mu_b$.

## Characteristic-zero comparison of the row

Use [Kato, Proposition 15.9 and (15.8.1)](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=143), with $K'=A$, $r=1$, the CM Hecke character of infinity type $(-1,0)$ of this curve in Kato's convention, a Betti generator in its coefficient field $K$, and old modulus enlarged by the one-sided conductor so that $A\subset K(p^\infty\mathfrak f\mathfrak m)$. The inclusion of ideals in the proposition permits this enlargement and the Euler omissions are the ones for the stated ray. The proposition explicitly places the semilocal dual exponential in $S(\psi)\otimes_K A$, before completion. Its Fourier transform is given for every finite character by the imprimitive Hecke value times the chosen Betti vector. The line $S(\psi)$ has a $K$-basis in the fixed algebraic de Rham marking of the CM elliptic curve. The fixed smoothing acts by an element of $K[G]$, the factor $p$ is rational, and changing the integral Tate generator from the Betti one scales all entries by one $K_p^\times$ scalar. Thus for one $x\in A$ and one common $u\in K_p^\times$ one has
$$
                        d_g=u\ \iota_p(gx)
$$
in the marked embedding. An inverse labeling replaces all $g$ by $g^{-1}$ and does not change $S$. This reasoning uses the algebraicity statement for the full semilocal vector. Choosing algebraic approximations to independent entries modulo $b$ would not suffice.

Put $M=A\bar A$. Its two factors are abelian over $K$, ramified only at relatively prime one-sided conductors. Class number one gives $A\cap\bar A=K$. Under the identification of the second Galois group with $G$ by one actual complex conjugation $c$, the group over $\mathbf Q$ is $(G\times G)\rtimes\langle c\rangle$ with $c$ exchanging the factors. Relative to $\iota_p$ the rational Frobenius $j$ at $p$ has square one because $p$ splits over $K$ in $A$ and in $\bar A$, and maps to $c$ because $p$ is inert in $K$. It therefore has the form $(h,h^{-1})c$. This is a conjugate of $c$ by $(h,1)$. There is a complex embedding $\iota_\infty$ for which $j$ is ordinary complex conjugation on all of $M$. At the single marked $p$-adic embedding, $\bar{\iota_p(y)}=\iota_p(jy)$ for every $y\in M$ since the completion is exactly $K_p$.

Consequently
$$
 S=N_{K_p/\mathbf Q_p}(u)\,\iota_p\left(\sum_{g\in G}(gx)j(gx)\right).
$$
In the one complex embedding just chosen the algebraic sum in parentheses becomes $\sum_g|\iota_\infty(gx)|^2>0$, since the nonzero singular row gives $x\ne0$. In particular $S\ne0$ in characteristic zero. The norm scalar only rescales it by a nonzero factor. Integrality of the original $d_g$ gives $s\ge0$. The argument does not assert $s=0$.

## The local cup including the second place

Choose each auxiliary prime by the full-array assertion (3) and its Chebotarev proof in the cited note, specifying that the finite Frobenius values of $gz_A$ in a single $\mathcal O/b$-basis of $E[b]$ are exactly $d_g\bmod b$. Equivalently the singular inertia values of the single $\kappa_{A,\lambda}$ on the translated places are $-d_g$. The field $A$ is fixed before choosing $a$, and the array for each $a$ is the reduction of the characteristic-zero array above. The primes $\lambda$ split completely in $A$ and in the full old, conductor and $b$ ray field $L$ used to define the derivative.

One can require in addition that the original study place split completely in the new cyclic degree-$b$ extension $K(\lambda)_{(p)}$. Adjoin $N=K(\mu_{pb},p^{1/b})$ to the Chebotarev fields. Over $K(\mu_{pb})$ the cyclic Kummer degree is $b$: if $p$ had a $p$th root there then the real pure field $\mathbf Q(p^{1/p})$ would be contained in an abelian extension of $\mathbf Q$, which is impossible since $X^p-p$ is Eisenstein and that pure field is not normal. All choices of the root differ by an existing root of unity. The semidirect product over $K$ splits via the lifts fixing the real radical, as follows also from the degrees, and its largest abelian subextension is cyclotomic since a tame cyclotomic element $r$ has $r-1$ invertible modulo $p$. The abelian field used for the ray and torsion prescriptions intersects $N$ in $K(\mu_{pb})$ (this cyclotomic field is present by the Weil pairing). Lift its prescribed Frobenius to fix $p^{1/b}$ while retaining its action on $\mu_{pb}$.

Over this abelian compositum the extra Kummer kernel and the Selmer translation kernel are independent. Indeed the central Cartan scalar $2$ acts on the Selmer evaluations by $2$ and on the pure-radical translations by its cyclotomic determinant $4$. It can be taken to fix $B^*$ by disjointness of the torsion field and $B^*$ and extended to the abelian ray compositum. The additional prime-to-$p$ degree in the ray compositum preserves the full Selmer translation kernel. Its common quotient with the radical kernel is killed by $4-2$ and is therefore zero. This leaves the full-array Frobenius choice available. At the resulting $\lambda$ the $b$th power residue symbol of the rational number $p$ is one. Since $v_p(q-1)=a$, the class of $(p)$ has trivial $p$-part in the cyclic ray quotient at $\lambda$, even after the quotient by the six global units. This is the claimed splitting.

At $\lambda$, after identifying the local $b$th roots of unity by the same tame generator at all the places in the transfer, the local cup pairs the value of an unramified class on arithmetic Frobenius with the singular value of the second class on tame inertia, up to a common orientation sign. This is the unramified–tame formula for the local invariant: it follows by evaluating the unramified character on Frobenius and the Kummer class of a uniformizer on inertia, then by linearity for split constant coefficients. The choices of an abstract primitive root, Frobenius, and generator only introduce a common invertible scalar. Both local Tate frames and the inertia generator are transported over $K_\lambda$; in particular the Weil pairing is transported as well.

In a basis $e$ of the CM line $E[b]$, the alternating perfect Weil form satisfies
$$
                       e_b(xe,[\delta]xe)=e_b(e,[\delta]e)^{x\bar x}.
$$
Indeed the Rosati adjoint of $x$ is $\bar x$, first for CM endomorphisms and then modulo $b$. The pair $e,[\delta]e$ is a $\mathbf Z/b$-basis since $p>3$ is inert and $\delta$ generates $\mathcal O$ over $\mathbf Z_p$. The root $e_b(e,[\delta]e)$ has exact order $b$. Thus the invariant at $\lambda$ of the corestriction is a common unit times $S/b$ in $\mathbf Q/\mathbf Z$, read with numerator modulo $b$. Its exact order is $p^{a-s}$.

To locate the compensation, recall from the explicit derivative that at $L'=LK(\lambda)_{(p)}$ there is a global unit $u'=\sigma_\lambda(x')/x'$ and that (before transfer) $\kappa$ is the twisted Kummer class of $(N_{L'/L}x')^{-1}$. The fractional ideal of $x'$ is invariant because $u'$ is a unit. At every prime of $L$ away from $\lambda$ the extension is unramified, so invariance of the valuations gives
$$
                 v_w(N_{L'/L}x')=b\,v_{w'}(x')\qquad(w'\mid w).
$$
At any good place away from $\lambda,p$, this Kummer class and the original unit class are both unramified. This includes $\bar\lambda$. Restriction to inertia and the double coset formula show that transfer preserves the unramified condition also when the base change $L/A$ ramifies at an old conductor prime. The cup of two unramified classes vanishes since the residue field has cohomological dimension one. At bad primes of $E$ the field $A/K$ is unramified; the nontrivial finite old CM inertia kills invariants of $E[b]$ and its Tate dual, and local duality and the local Euler characteristic give $H^1=0$. The archimedean fields over $K$ are complex. Global Brauer reciprocity now gives
$$
                 \operatorname{inv}_p\Xi_\lambda
                    =-\operatorname{inv}_\lambda\Xi_\lambda
$$
at the unique study place of $K$, with the same exact order. In particular the study-prime invariants obtained at varying $a,q$ generate all of $\mathbf Q_p/\mathbf Z_p$.

The first corestriction $\operatorname{Cor}_{A/K}z_A$ still vanishes. In characteristic zero the positive sum is the squared norm of the entire marked vector: complex Fourier orthogonality writes it as the sum of the squared absolute values of its character coordinates divided by $|G|$. Its trivial-character term is zero. The Brauer class above retains the pairings of nontrivial components and shows their exact joint contribution at the original study place. It gives no bound on the usual $T$-Selmer quotient of $E/K$.
