# The two original signed elliptic units and a fixed quadratic Bockstein

**Status: proved reductions; the nonvanishing of the original second coefficient remains open.**

Take $K=\mathbf Q(\sqrt{-3})$, $A:y^2=x^3+8$, $E:y^2=x^3+37^3$, and let $\eta$ be the character of $F=K(\sqrt{74})/K$. The construction uses both original Coates–Wiles global elliptic-unit systems. It gives a global test of the second coefficient, with no upper bound on its allowable finite valuation. The [finite-level quadratic-pencil calculation](2026-12-07-an-abelian-quadratic-descent-and-one-complete-pencil-for-e37-cubed.md) uses a different first input.

Let $p$ be sufficiently large and inert, satisfying the signed-to-usual Selmer control of the original $E$ branch; omit $2,3,37$. Write $\mathcal O=\mathcal O_{K,p}$, $\Phi=K_p$, $\Gamma=\operatorname{Gal}(K_\infty/K)$ for the anticyclotomic $\mathbf Z_p$-extension, $G_n=\Gamma/\Gamma^{p^n}$, $\Lambda=\mathcal O[[\Gamma]]$, $t=\gamma-1$, $\iota([\sigma])=[\sigma^{-1}]$. The class number is one. Each $K_n$ has one prime above $p$ and its completion is the full degree-$p^n$ local anticyclotomic layer.

For $B=A,E$ use the CM orientation of Burungale–Kobayashi–Ota, §§2–3 (the published reference is given below). Their rank-one lattice is $T_B$; $z_{B,n}$ is the genuine norm-compatible system of Proposition 3.1 in $H^1(K_n,T_B^\vee(1))$, including the Coates–Wiles twist. Complex conjugation in their (3.1) sends $z_{A,n}$ to $\widetilde z_{A,n}\in H^1(K_n,T_A)$ and inverts the $\Gamma$ action. The $\mathcal O_K$-linear isomorphism of curves $E\to A$ over $F$ is $(x,y)\mapsto((2/37)x,(2/37)^{3/2}y)$ for a chosen square root; its Galois sign is $\eta$. Hence
$$
 T_A\otimes_{\mathcal O}T_E^\vee(1)\simeq\mathcal O(1)\eta . \tag{1}
$$
The differential scalar at $p$ is a unit. Each inert $p\nmid74$ splits in $F/K$ since $74$ is a square in $\mathbf F_{p^2}$. Choosing a place identifies (1) locally with $\mathcal O(1)$.

## Integral trace of the two global systems

For $S$ containing the archimedean places and those over $2,3,37,p$, take the group-ring cup
$$
 \mathcal C_n=\sum_{\sigma\in G_n}
 \operatorname{Cor}_{K_n/K}\big(\widetilde z_{A,n}\cup
                     \sigma z_{E,n}\big)[\sigma]
 \in H^2(G_{K,S},\mathcal O(1)\eta)[G_n]. \tag{2}
$$
Summation over a fibre of $G_{n+1}\to G_n$ replaces the second input by the restriction of its corestriction. The projection formula then replaces the first by its corestriction as well. Both corestrictions are the previous level's classes. Therefore (2) gives an integral measure $\mathcal C$ with values in a fixed global group, with no division by $p$.

At the chosen $p$-place apply the local invariant. Since the invariant commutes with corestriction, the result at each level is exactly the group-ring pairing (2.11) of Burungale–Kobayashi–Ota. Their (3.14) gives $\operatorname{loc}_p z_B=\mathscr L_B v_{\epsilon(B)}$; the sign is minus for $A$ and plus for $E$. The local change of curve transports the actual signed lines: it commutes with all field traces and changes the dual-exponential coordinate by a nonzero constant, preserving the vanishing conditions of (1.2) at every character of either parity. It is an integral isomorphism, so a transported minus basis is still a basis. By Lemma 3.15 its mixed pairing with the plus basis is a $\Lambda$-unit $b$. With the group-ring orientation in (2), translating the first input by $\tau$ multiplies the sum by $[\tau]$, and translating the second multiplies it by $[\tau^{-1}]$. Complex conjugation has already inverted the action on the first input. Thus
$$
 \operatorname{inv}_p\operatorname{loc}_p\mathcal C
 =b\,\iota(\mathscr L_A)\,\iota(\mathscr L_E). \tag{3}
$$
The actual scalar $b$ depends on the signed bases and orientations. Only its unit property enters below.

The two independent rational points of $E$ give $\mathscr L_E\in t^2\Lambda$ by the original signed rank bound in [R1231, The two original directions](../results/R1231-two-native-inert-directions-and-one-low-coefficient.md), together with [R1249](../results/R1249-the-entire-global-second-elliptic-unit-class-at-every-precision.md). The curve $A$ is Cremona 576a1, LMFDB 576.e4. Its exact analytic rank one is proved below, independently of the displayed database approximation; see also [its model and data](https://www.lmfdb.org/EllipticCurve/Q/576/e/4). The supersingular formula of Theorem 1.1 of Burungale–Kobayashi–Ota gives $\mathscr L_A(1)\ne0$: it includes the square of the logarithm of a non-torsion rational point and a nonzero local normalization. Here $1$ means the trivial character. Since $\iota(t)=-t/(1+t)$,
$$
 \operatorname{inv}_p\operatorname{loc}_p[t^2]\mathcal C
 =b(1)\mathscr L_A(1)[t^2]\mathscr L_E. \tag{4}
$$

Both degree-one rational local cohomology groups vanish away from $p$. After a finite extension giving good reduction, the representations are unramified of weight one. Their invariants and those of their Cartier duals have no eigenvalue one, and the local Euler characteristic gives vanishing. Restriction followed by corestriction multiplies by the extension degree, which is invertible over $\mathbf Q_p$. Thus the rational localizations of (2) away from $p$ vanish at every level. On restriction to $F$ the two $p$-invariants are opposite by the $\eta$ action. The Kummer sequence for $\mathbf G_m$, finiteness of the $S$-ideal class group of the fixed field, and the Brauer invariant exact sequence embed $H^2(G_{F,S},\mathbf Q_p(1))$ in the tuples of local invariants at $S$ with sum zero. Restriction to $F$ is injective on our twisted group. Consequently the rational global class $[t^2]\mathcal C$ is nonzero precisely when $[t^2]\mathscr L_E$ is nonzero. By control, such nonvanishing implies finiteness of the usual $\Sha(E/\mathbf Q)[p^\infty]$. No converse concerning $\Sha$ is required.

## Two Bocksteins of the same fixed unit

Let $\varepsilon=43+5\sqrt{74}$, of norm $-1$ in $\mathbf Q(\sqrt{74})$. Its Kummer class has rational character $\eta$, since the nontrivial automorphism of $F/K$ sends it to $-1/\varepsilon$. Take nonzero additive characters $d_{\rm cyc},d_{\rm ac}$ of the cyclotomic and anticyclotomic $\mathbf Z_p$-extensions of $K$. The cup of $\varepsilon$ with $d$ is the Bockstein $\beta_d(\varepsilon)$ of this first-order deformation up to sign. Its local invariants vanish away from $p$ because the extensions are unramified there and $\varepsilon$ is a unit.

Local reciprocity on $\mathcal O_\Phi^\times$ identifies $d_{\rm cyc}$ with a nonzero multiple of $\operatorname{Tr}_{\Phi/\mathbf Q_p}\log_p$, and $d_{\rm ac}$ with a nonzero linear functional on the trace-zero line killing the rational line. This follows from the local logarithm, the action of complex conjugation, and total ramification of the anticyclotomic extension. The invariant of the local Bockstein is evaluation on $\varepsilon$ under the same reciprocity convention. For $(74/p)=1$ the local image of $\varepsilon$ lies in $\mathbf Q_p$, with nonzero logarithm since it is not a root of unity. Hence the cyclotomic Bockstein is nonzero and the anticyclotomic one is zero. For $(74/p)=-1$, local Frobenius sends $\varepsilon$ to $-1/\varepsilon$, and its nonzero logarithm has trace zero; the roles reverse. At the two $p$-places the local values are opposite.

The nonzero Bockstein spans exactly the anti-invariant rational line supported at $p$ that contains (4), after scalar extension to $\Phi$. To prove the requested horizontal statement by this route requires nonvanishing of the coefficient of (4) on this line for infinitely many $p$. One-dimensionality does not determine that coefficient. A change of the two CM characters to $(\chi_{\rm cyc}\eta,1)$ would put the first input in an Artin unit and the second in additive Galois characters. Interpolation on a single principal branch retains the order-$p^2-1$ Teichmüller character, and the split Artin branch moreover has a vanishing unramified Euler factor. Neither issue is removed by the cohomology comparison (4).

## An elementary strict certificate for the auxiliary analytic rank

The analytic-rank-one input for $A$ does not require accepting a numerical approximation in a database. Its discriminant is $-2^{10}3^3$. Tate's algorithm at $2$ reaches the $I_0^*$ cubic $T^3+1$, separable modulo $2$; at $3$, replace $x$ by $x+1$, obtaining $a_2=a_4=3,a_6=9$ and $v_3(b_8)=2$, the type III case. The conductor exponents are respectively $10+1-5=6$ and $3+1-2=2$, so $N=576$. Both local Euler factors are $1$. The point $P=(1,3)$ has $2P=(-7/4,-13/8)$; Nagell–Lutz therefore proves that $P$ is not torsion.

Write $L(A,s)=\sum a_n n^{-s}$ and $c=2\pi/\sqrt N=\pi/12$. CM by $\mathbf Q(\sqrt{-3})$, together with the Euler factors at $2$ and $3$, implies $a_n=0$ unless $n\equiv1\bmod6$. Indeed a prime congruent to $5$ modulo $6$ can occur to an odd exponent only in a zero coefficient. Hasse and the Euler recurrences give $|a_n|\le d(n)\sqrt n\le2n$. Put $S=\sum a_n e^{-cn}/n$. Since $1/4<c<1/3$,
$$
 S\ge e^{-c}-\frac{2e^{-7c}}{1-e^{-6c}}
 >\frac23-\frac8{15}=\frac2{15}.
$$
Here $e^{3/2}>4$ and $e^{7/4}>5$ follow already from their first four Taylor terms. If the functional-equation sign were $+1$, the Mellin split at $1$ would give $L(A,1)=2S>0$; the analytic-rank-zero theorem would force $\operatorname{rank}A(\mathbf Q)=0$, contradicting $P$. Thus the sign is $-1$, $L(A,1)=0$, and differentiation of the same Mellin identity gives
$$
 L'(A,1)=2\sum_n\frac{a_n}{n}E_1(cn),\qquad
 E_1(x)=\int_x^\infty e^{-t}\frac{dt}{t}.
$$
Since $e^{-t}\ge1-t$ for $0<t<1$,
$$
 2E_1(c)>2(\log3-2/3)>2/3.
$$
The last inequality uses $\log3>1$, which follows from $e<3$. The complete tail over $n\equiv1\bmod6,n\ge7$ satisfies
$$
 \left|2\sum_{n\ge7}\frac{a_n}{n}E_1(cn)\right|
 \le \frac{4e^{-7c}}{7c(1-e^{-6c})}<\frac{64}{105}.
$$
Consequently **$L'(A,1)>2/35>0$**. This proves exact analytic rank one. Only the accepted analytic-rank-zero theorem, the functional equation, and the elementary coefficient bounds are used; no finite numerical rank list is an input.

Reference for the signed formulas: Ashay A. Burungale, Shinichi Kobayashi and Kazuto Ota, *p-adic L-functions and rational points on CM elliptic curves at inert primes*, Journal of the Institute of Mathematics of Jussieu 23 (2024), 1417–1460, Theorem 1.1, Proposition 3.1, formula (2.11), and Lemma 3.15; [published full text](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7F847A218FE1F6DBB390CC0279089C34/S147474802300021Xa.pdf/padic_lfunctions_and_rational_points_on_cm_elliptic_curves_at_inert_primes.pdf).
