# A single CM-generated quotient with large exact rational rank at every prime

Write $X=X_{\rm ns}^+(p)$ and $J=\operatorname{Jac}(X)$. Use all the inertia orders $\mathcal D_s$ for $s\mid p-1$ and $D_d=[\mathbf Q(\zeta_d+\zeta_d^{-1}):\mathbf Q]$ of [the individual order theorem](R2119-multiplying-rational-rank-bounds-at-each-individual-inertia-order.md). Set
$$
               \beta=\frac12-\frac{1}{8\sqrt{\exp(1)}}.
$$

**Theorem (proved).** For each $\epsilon>0$ and every sufficiently large $p$ there is a single imaginary quadratic field $K$ inert at $p$, and a rational Hecke quotient $A$ of $J$ up to isogeny, with the following properties.

* The rational rank of $A$ is exactly its dimension. Its rational Mordell–Weil space is generated over the rational good-Hecke algebra by the image of $z=[Z_K-h_K c]$, with $Z_K$ the maximal-order CM trace and $c$ any geometric cusp. Equivalently use $(T_2-3)Z_K$ as a rational class.
* At **every** order $d\in\mathcal D_s$, simultaneously, its dimension contributed by that order is $\gg_\epsilon D_d p^{\beta-\epsilon}$. When $p\equiv3\bmod4$ one can replace $p^{\beta-\epsilon}$ by $\sqrt p$ with an absolute constant.
* For every rational point $P$ of the original curve, on this same quotient the class $[P-c]$ is $a_P z$ for a unique element $a_P$ of the rational Hecke algebra acting faithfully on $A$. All equalities of classes here are after tensoring with $\mathbf Q$.

Thus for $a=v_2(p-1)$, $b=v_2(p+1)$, the lower bound for $\dim A$ has multiplier
$$
 \sum_{\substack{s^v\Vert p-1\\s\ \mathrm{odd\ prime}}}\frac{s^v-1}{2}
 +\begin{cases}2^{a-2}&a\ge2,\\2^{b-2}&a=1.\end{cases}
$$

## 1. A single choice with no exceptional weight loss

If $p\equiv3\bmod4$, among $2,3,6$ at least one is a quadratic residue modulo $p$. Choose such a $t$ and put $K=\mathbf Q(\sqrt{-t})$. Then $p$ is inert and the absolute discriminant $D$ is at most $24$. None of these fields is $\mathbf Q(i)$.

If $p\equiv1\bmod4$, take the least positive quadratic nonresidue $t$ modulo $p$, necessarily prime. The same choice of $K$ has $D\le4t$ and $p$ is inert. We recall the bound
$$
                    t\ll_\eta p^{1/(4\sqrt{\exp(1)})+\eta}
$$
for every $\eta>0$. Indeed choose $x=p^{1/4+\delta}$ and $1<u<\sqrt{\exp(1)}$. The Burgess bound for the Legendre character gives $\sum_{m\le x}(\frac{m}{p})=o(x)$ by taking a sufficiently large fixed moment parameter. If $t>x^{1/u}$, every nonresidue up to $x$ has a prime factor between $x^{1/u}$ and $x$. There are at most $x(\log u+o(1))$ such integers by the prime reciprocal sum. This contradicts $\log u<1/2$. Taking $\delta$ small and $u$ close to $\sqrt{\exp(1)}$ proves the bound. This uses D. A. Burgess, *On character sums and primitive roots*, Proc. London Math. Soc. 12 (1962), 179–192, or the [prime-modulus bound in Theorem 2.6 of Treviño's survey](https://campus.lakeforest.edu/trevino/SurveyLeastNonResidue.pdf).

## 2. The quotient and its generator

In both cases take $N=\lfloor\sqrt{p/D}/7\rfloor-1$ in [the inert CM trace theorem](R2119-inert-cm-traces-force-many-simple-derivatives-at-each-inertia-order.md). Its hypotheses hold for all sufficiently large $p$ and all primes $s\mid p-1$. In the second case use $\eta$ sufficiently small in terms of $\epsilon$. We obtain the asserted count of normalized forms at each order with nonzero CM projection and simple central zero.

Take $A$ to be the product up to isogeny of the factors with these listed inertia orders and nonzero projection of $z$. This is a rational quotient since these properties are stable under conjugation. The $p^2$ Fricke-plus newspace description gives multiplicity one. For each orbit of forms $f$ thus selected, with coefficient field $K_f$, the associated $A_f$ has rational rank exactly $[K_f:\mathbf Q]$ by the Kolyvagin–Logachev theorem in the form of N. Dogra and S. Le Fourn, [*Quadratic Chabauty for modular curves and modular forms of rank one*](https://doi.org/10.1007/s00208-020-02112-3) (2021), Appendix, Proposition 8. Indeed the level is odd, the sign is Fricke plus and the derivative is nonzero. This assertion passes through the rational isogenies identifying the factors on $J$.

Consequently $A_f(\mathbf Q)\otimes\mathbf Q$ is a line over $K_f$. The projection of $z$ is a basis of that line. The rational good-Hecke algebra on $A$ is the product of these fields by multiplicity one. The two classes $z$ and $[P-c]$ are rational after tensoring, by Manin–Drinfeld and averaging over a field of definition of the cusp. The basis assertion gives the unique coefficient $a_P$ simultaneously on all factors. Invertibility of $T_2-3$ over $\mathbf Q$ gives the alternative generator. Summing $D_d$ gives the displayed multiplier.

This assertion does not force $a_P$ to be nonzero in any particular factor. The rank equals the dimension, so no strict classical Chabauty rank inequality follows on this quotient.
