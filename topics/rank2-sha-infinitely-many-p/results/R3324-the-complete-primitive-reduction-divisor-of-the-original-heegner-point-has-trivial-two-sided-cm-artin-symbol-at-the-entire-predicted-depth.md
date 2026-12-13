# R3324 — The complete primitive reduction divisor of the original Heegner point has trivial two-sided CM Artin symbol at the entire predicted depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-complete-primitive-reduction-divisor-of-the-original-heegner-point-has-trivial-two-sided-cm-artin-symbol-at-the-entire-predicted-depth.md)。以下保留全部证明正文。

# The complete primitive reduction divisor of the original Heegner point has trivial two-sided CM Artin symbol at the entire predicted depth

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $p$ be a sufficiently large ordinary study prime. Use $N=p^b$, $F=L_b$ and the genuine integral point $Y_b$ of the [original Stickelberger numerator theorem](../notes/2026-12-13-one-ordinary-integral-stickelberger-numerator-on-the-fixed-elliptic-curve-and-its-exact-division-depth.md). Set $M=K(A[7])$ and $C=FM$. For every nontorsion $W=Y_b+[N]R$, $R\in A(F)$, and every $e\ge1$, form the integral ideal of $C$
$$
 \mathcal I_e(W)=\prod_{\substack{w\nmid p\\
              \operatorname{Ann}_{\mathcal O_K}(\bar W)=(p^e)}}
              \mathfrak w^{d_w([p^e]W)}.
$$
At each $w$ reduction and intersection multiplicity $d_w$ with the zero section use the good elliptic model over $\mathcal O_{C,w}$. Then
$$
 \operatorname{Art}_{C(A[p^{e+b}])/C}(\mathcal I_e(W))=1.                 \tag{1}
$$
This holds for finite as well as infinite original usual primary. It includes primes over $2,3,5$ and every exceptional mark of the [single-mark construction](../notes/2026-12-13-primitive-reductions-of-one-genuine-heegner-translate-have-a-unique-rational-mark-and-read-the-full-two-sided-cm-division-ray.md). The products on any subset of the places and on the complementary places have inverse Artin symbols at this precision. Individual prime factors could still distinguish global division.

The fixed field $M$ has degree dividing $36$ over $K$, since $7$ splits in $K$ and all endomorphisms are defined there. The curve has good reduction at $7$ and outside $2,3,5$. At each remaining place the integral $j$ gives potential good reduction. The inertia image on $T_7A$ is finite, and the kernel of reduction of $\mathrm{GL}_2(\mathbf Z_7)$ modulo $7$ is torsion-free. After adjoining $A[7]$ the inertia image is trivial. The good reduction criterion gives the asserted models.

## Local weights and ordinary heights

Choose either coordinate of the CM representation on $T_pA$ and compose it with the Iwasawa logarithm, zero on Teichmüller units. Restrict to $G_C$ and use local reciprocity, with uniformizers giving arithmetic Frobenius on the unramified quotient. At $w\nmid p$ write $\ell_w\in p\mathbf Z_p$ for the value at Frobenius. The representation there is unramified. At $v\mid p$ let $l_v:C_v^\times\longrightarrow p\mathbf Z_p$ be the negative of the local reciprocity logarithm. For $a\in C^\times$, global reciprocity gives
$$
             \sum_{v\mid p}l_v(a)=
             \sum_{w\nmid p}\operatorname{ord}_w(a)\ell_w.               \tag{2}
$$
These weights are invariant as a system under $\operatorname{Gal}(C/K)$, since the two characters come from the abelian CM representation over $K$.

Use the fixed rational equation at $v\mid p$, where it has good reduction. At $w\nmid p$ write $x=u_w^2 x_w+r_w$ in a local good Weierstrass equation, and put $d_w^\circ(P)=d_w(P)-\operatorname{ord}_w(u_w)$. Local good models with a unit change have the same quantities. Write $\sigma$ for the canonical ordinary $p$-adic sigma function at $v\mid p$ normalized on the fixed equation. One positive integer $c$ prime to $p$ takes all of $A(F)$ and all of $A(F_{v_0})$ at each $v_0\mid p$ into the formal group there. Indeed $F/K$ has full projective ratio character modulo $p^b$, already surjective on inertia at each split place. The two ordinary characters on inertia are the cyclotomic unit and the trivial character in the appropriate order. The residue fields of $F$ there are $\mathbf F_p$. Take $c=\#A(\mathbf F_p)$, prime to $p$ since the fixed rational point $(0,15)$ has order three and $0<\#A(\mathbf F_p)<2p$ by Hasse. The same $c$ takes points from $F$ into the formal group after base change to $C$.

For the nontorsion local points used below put
$$
 s_v(P)=c^{-2}\big(l_v(\sigma([c]P))-l_v(\psi_c(P))\big).
$$
Here $\psi_m$ is the normalized multiplication division function on the given model. The sigma multiplication and division-function composition identities give
$$
 s_v([m]P)=m^2s_v(P)+l_v(\psi_m(P)),\qquad s_v(P)\in p\mathbf Z_p.      \tag{3}
$$
Signs in the division functions disappear in the logarithms. The ordinary height with these weights on $A(F)$ is
$$
 H(P)=\sum_{v\mid p}s_v(P)-\sum_{w\nmid p}d_w^\circ(P)\ell_w.           \tag{4}
$$
It is quadratic, $\operatorname{Gal}(C/K)$-invariant, zero on torsion and valued in $p\mathbf Z_p$. We use the absolute local characters on $C$ without dividing by $[C:\mathbf Q]$ or by $p$.

For clarity, on points formal at $p$ the quadratic identity follows from the sigma addition law and its good-model identity away from $p$. For distinct points up to sign on a good Weierstrass model the latter reads
$$
 d_w(P+Q)+d_w(P-Q)-2d_w(P)-2d_w(Q)
                   =\operatorname{ord}_w(x_w(P)-x_w(Q)).
$$
Indeed the divisor of the difference on the product of good models has its two diagonals $P=Q$ and $P=-Q$ and poles of order two along the two zero sections. There is no vertical component since the reduced $x_w$ is nonconstant. Replacing $d_w$ by $d_w^\circ$ changes the right side to the valuation of $x(P)-x(Q)$. The sigma addition formula similarly gives $l_v(x(P)-x(Q))$, and (2) cancels the sum. The multiplication identity away from $p$ is $d_w^\circ([m]P)=m^2d_w^\circ(P)+\operatorname{ord}_w\psi_m(P)$. This is the good-model identity for $[m]^*[O]-m^2[O]$, using $\psi_m=u_w^{m^2-1}\psi_m^{\rm min}$ under change of model. The good-model multiplication coordinates have good reduction as a morphism. These identities extend the quadratic height from the formal subgroup by $c^{-2}H([c]P)$ and cover doubling by the multiplication law. Equivalently one uses the sigma construction of Mazur, Stein and Tate, *Computation of p-adic heights and log convergence*, §§2.6–2.8, with the indicated idele character. Since $c$ is a $p$-unit, the height and its polarization on the entire global point group of $F$ take values in $p\mathbf Z_p$.

## The native height and local division

The actual sum $Y_b=\sum_a a\,\sigma_{a^{-1}}X_b$, with $a$ running through units modulo $N$, satisfies
$$
                    \sigma_jY_b\equiv[j]Y_b\pmod{[N]A(F)}               \tag{5}
$$
by reindexing. Choose $j$ whose square is different from one modulo $p$. The automorphism of $F/K$ lifts to $C/K$. By the integrality of the height and its polarized form, (5) and Galois invariance imply $(1-j^2)H(Y_b)\in p^{b+1}\mathbf Z_p$. Consequently
$$
                     H(W)\in p^{b+1}\mathbf Z_p                          \tag{6}
$$
for all the indicated $W$. Meanwhile the [full local division theorem](../notes/2026-12-13-the-full-local-division-of-the-original-stickelberger-point-and-the-exact-denominator-digits-left-by-the-primitive-torsion-norm.md) gives $W=[N]U_v$ with $U_v\in A(F_{v_0})$ at every $v$ over $v_0\mid p$.

## The complete primitive intersection product

Use the monic polynomial $f_e(x)$ vanishing at the $x$-coordinates of full $\mathcal O_K/p^e$-generators modulo sign, with $d_e=(p-1)^2p^{2e-2}$ simple zeros on $A$. At each $w\nmid p$ its good-model version has as zeros precisely those primitive sections, each simple, with pole $d_e[O]$. Indeed $[p^e]$ is étale there, and the points of odd order greater than one are away from the branch locus of the quotient by sign, also in residue characteristic two. In the fixed model $f_e=u_w^{d_e}f_e^{\rm min}$. Thus, writing $i_w$ for the exponent in $\mathcal I_e(W)$, including zero exponents,
$$
                i_w=\operatorname{ord}_w f_e(W)+d_e d_w^\circ(W).        \tag{7}
$$

At $v\mid p$ the multiplication identity is $f_e([N]U)=f_{e+b}(U)/\psi_N(U)^{d_e}$. Every root field $C_v(x(T))$ of the numerator restricts the action on $A[p^{e+b}]$ to the scalar subgroup $\{1,-1\}$. The point $T$ generates the whole CM module and equality of $x$ means equality up to sign. Each irreducible factor evaluated at $x(U_v)$ is a local norm from such a root field. The torsion field is abelian over $C_v$. Local reciprocity for its subfield therefore gives, in each CM coordinate,
$$
 l_v(f_e(W))\equiv-d_e\,l_v(\psi_N(U_v))\pmod{p^{e+b}}.                \tag{8}
$$
The possible common sign has zero logarithm.

Multiply (7) by $\ell_w$, sum over $w\nmid p$ and use (2), (8), (4) and (3). Then
$$
 \sum_{w\nmid p}i_w\ell_w
 \equiv -d_e H(W)+d_eN^2\sum_{v\mid p}s_v(U_v)
                          \equiv0\pmod {p^{e+b}}.                        \tag{9}
$$
The first term has valuation at least $2e-2+b+1\ge e+b$ by (6), and the second has valuation at least $2e-2+2b+1\ge e+b$. An individual $w$ occurring in the ideal fixes a full generator of $A[p^e]$ in its reduction and all CM endomorphisms are defined over its residue field. Good reduction then makes its Frobenius the identity on the entire $A[p^e]$. Both coordinates lie in $1+p^e\mathbf Z_p$, where the logarithm detects triviality modulo $p^{e+b}$. This proves (1). A single adverse prime would still obstruct global $[N]$-division; the complete primitive divisor always eliminates its Artin contribution at the predicted depth.
