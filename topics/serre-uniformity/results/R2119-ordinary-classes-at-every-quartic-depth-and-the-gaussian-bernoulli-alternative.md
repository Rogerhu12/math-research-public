# Ordinary classes at every quartic depth, with an explicit Gaussian Bernoulli alternative

Status: **proved for the actual quartic own-prime type; no absolute exceptional-prime bound is claimed**. Date: 2026-12-10 (UTC).

Assume the original non-CM curve over $\mathbf Q$ has integral invariant, full residual nonsplit normalizer at $p>37$, and quartic own-prime type, so $p=3\bmod4$. Allow every actual own-prime depth $\nu\ge h\ge1$. Let $\omega$ be the Teichmüller cyclotomic character, $\epsilon_4$ the quadratic character of $\mathbf Q(i)$, $K$ the **actual** Cartan quadratic field, $L=\mathbf Q(E[p])$, and $N=p^2-1$. For a Cartan exponent $j$ not fixed by multiplication by $p\bmod N$, write $V_j$ for the normalizer plane with Cartan weights $j,pj$ in the actual marking. Thus $V_j^\vee(1)=V_{p+1-j}$.

* If $B_{1,\epsilon_4\omega^{-2}}$ is a $p$-unit, then $\mathrm{Cl}(L)/p$ has a quotient of type $V_{p+3}$ or $V_{-2}$, whose class field is split at every $p$-place. At the isolated lowest depth $\nu=h=1$ the quotient has type $V_{p+3}$.
* If $p\mid B_{1,\epsilon_4\omega^{-2}}$, then the ordinary $p$-class group of $D=\mathbf Q(i,\mu_p)$ has nonzero $\epsilon_4\omega^2$ component. Thus $p\mid h(L(i))$ in **either** case, and $p\mid h(L)$ without a Bernoulli hypothesis whenever $\mathbf Q(i)\subset L$, in particular for $K=\mathbf Q(i)$. When $\mathbf Q(i)\not\subset L$, the class in the second alternative is asserted in $L(i)$.

The notation $h(-)$ in these conclusions denotes the ordinary ideal class number. The result constrains actual curves at variable $p$ without giving an absolute prime bound. The quartic hypothesis concerns the own-prime type and does not prescribe $K$.

## Four angular derivatives

Use the compatible good model $y^2=x^3+a_0x+T$, $a_0$ a unit, $T=p^\nu\pi^{N/2}t_0$, and the marking of the [all-depth theorem](R2119-bounds-at-every-nonquadratic-own-prime-depth-from-two-ordinary-unit-logarithms.md). Thus $k=\mathbf F_{p^2}$, $K_0=\mathbf Q_{p^2}$, $M=K_0(\pi)$, $\pi^N=p$, $t_0\in\mathcal O_{K_0}^\times$. On the good CM center write $w=x^{-1/2}=H_0(Z)$ in the integral LT coordinate $Z$. The invariant additive parameter is $z=\beta Z+O(Z^{N+1})$, $\beta$ a unit. Define the pure $S_m$ by
$$
                 X(z)=z^{-2}+\sum_{m\ge4}(m-1)S_m z^{m-2}.
$$
A change in the retained unit $a_0$ scales the Gaussian coefficient of weight $4b$ by a unit to the $b$th power. Thus its nonvanishing modulo $p$ can be checked at $y^2=x^3-x$.

For a genuine four-label cross-ratio $U$ take the four signed pairs $(a,b)$ with multiplicities $\delta=+1,+1,-1,-1$ as in the [second-character proof](R2119-the-second-projective-character-its-ordinary-mirror-and-the-cubic-own-prime-depth.md). Put $P_j(U)=\sum_{(a,b),\pm}\delta(a\pm b)^j$ and $Y_j$ for its log Fourier coefficient with weights $[r]^{-j}/N$. We use
$$
\begin{array}{c|cc}
 &j&m=j-p+1\\\hline
 1&p+3&4\\
 2&3p+1&2p+2\\
 3&N-2&p^2-p-2\\
 4&N-2p&p^2-3p .
\end{array}                                                     \tag{1}
$$
The first two form a Frobenius pair, as do the last two. Each $j=2\bmod4$. Simultaneous $\mu_4$ symmetry kills the CM constant multiplicatively on principal units and permits only **odd** deformation degrees because the perturbation has weight $6\bmod4$.

With one common unit $c$ all four rows satisfy
$$
       p[T]Y_j=-c\,\beta^{m-1}S_m P_j(U)\pi^j
                       \pmod{\pi^{j+1}}.                            \tag{2}
$$
The primitive to differentiate is
$$
 F_T=\int(1+a_0w^4+Tw^6)^{-1/2}dw,\qquad
 D_1=[T]F_T=-\tfrac12\int w^6(1+a_0w^4)^{-3/2}dw .
$$
On the Gaussian special fiber $dD_1$ is a nonzero constant times $dx/y^3$. It is regular at the origin. At the three finite 2-torsion points it has at most double poles and zero residues, since $x$ is even in the parameter $y$. Cartier takes it to a holomorphic differential, thus to a scalar multiple of the invariant differential. In $Z$ the latter has no exponents $1,\ldots,N-1$ by the LT Teichmüller action. Therefore the only possibly surviving degree modulo $p$ in $pD_1(H_0(Z))$ below $p^2$ is $p$. Its coefficient is a unit by the $w$-integral coefficient $\binom{-3/2}{(p-7)/4}a_0^{(p-7)/4}$ and the integral change with unit linear term. Terms of degree prime to $p$ gain a factor $p$. To evaluate the tail in the original integral, its degrees are $n=3\bmod4$. If $v_p(n)=2$ then $n\ge3p^2$; if $b=v_p(n)\ge3$ then $n-(b-1)N>N$. Terms with $v_p(n)\le1$ after multiplication by $p$ have integral coefficients, including after substitution. Thus
$$
               -pD_1(H_0([a]\pi))=c[a]^p\pi^p+O(\pi^N).
$$
First invariant differentiation of the log of a difference costs at most $\pi^{-1}$ and each $j\le N-2$. By the sigma addition identity this log derivative in invariant directions $b_a,b_b$ is
$$
 (b_a+b_b)\zeta(P+Q)+(b_a-b_b)\zeta(P-Q)-2b_a\zeta(P)-2b_b\zeta(Q).
$$
The singleton terms cancel in a cross-ratio. The rational log derivative of the $x$-difference has an integral Laurent expansion in the common LT scaling variable with at most a simple pole, since the labels are distinct up to sign. Replacing the additive arguments by the straight paths $\beta[a]Z,\beta[b]Z$ preserves its coefficients through $m-1<N-3$. Do this formal comparison before evaluation. The $\zeta$ coefficient is $-S_m$, and $([a]^p\pm[b]^p)([a]\pm[b])^{m-1}\bmod p=(a\pm b)^j$. The possible total orders start at $p-1$, so projection to $j<N$ keeps just that degree modulo $\pi^{j+1}$. This proves (2) also for $m=p^2-3p$: $m-1$ remains a unit and no division by $m$ occurs.

## The two reflection factors

Write $S=S_{2(p+1)}$. On this center $E_{p-1}=0$ by its fourth-root symmetry, and $B=E_{p+1}/12$ is a unit by the supersingular congruence or the nonzero Cartier coefficient of $x\omega_E$. None of the four pure weights in (1) is a Robert exceptional $p+1,p^2-1,p^2+1$. The involution $n^*+pn=p+1\bmod N$ gives
$$
 4^*=p^2-3p,\qquad (2p+2)^*=p^2-p-2,\qquad (n^*-n)/(p+1)=p-4 .
$$
Robert's level-one formula is $S_{n^*}=b_nB^{(n^*-n)/(p+1)}S_n\bmod p$ [R980 §3, with primary citations](R980-original-level-one-Hurwitz-reflection-and-distinct-mirror-pairs.md). For the constants, Gillard [§1.1.1, printed II.4](https://www.numdam.org/article/STNG_1981-1982__10__A2_0.pdf#page=5) gives in Robert's convention $b_n=v!/(p-k+v)!$ if $n=k+v(p-1)<pk$, $2\le k\le p$. Here $k=4$ and respectively $v=0,2$; both satisfy that inequality. Wilson gives $b_4=6$, $b_{2p+2}=2\bmod p$. Hence
$$
       S_{p^2-p-2}=2B^{p-4}S,\qquad
       S_{p^2-3p}=6B^{p-4}S_4\pmod p.                             \tag{3}
$$
Also $S_4=g_2/60$ is a unit. Assume for the following local computation that $S$ is a unit.

## The normalized packets and their Hilbert symbol

The genuine cross-ratios are ordinary units by potential good reduction away from $p$, where the signed prime-to-residue-characteristic points remain distinct, and the equal valuations of the four differences at $p$. There is just one original $p$-place in this quartic case: the inertia exponent in the CM comparison has shape $\pm1+bN/4$, coprime to $N$ since $8\mid N$, and Frobenius acts on this local Cartan by the nontrivial $p$-power. Cf. [R1267, §1](R1267-original-integral-j-full-marked-Hilbert-pair-and-Gaussian-cancellation.md). That earlier undivided Hilbert test used division functions. Here the high-angle cross-ratio packet is divided by one more power of $p$ than the low-angle packet.

Write $A=P_{p+3}(U)$ and $D_0=P_{N-2}(U')$ using independent tuples. Their respective mates are $A^p,D_0^p$. The low values span $k$: for four mutually distinct signed labels $P,Q,R,V$ from $\mathbf F_p^\times$, the power restricts to the fourth and its moment is $12(P^2-V^2)(Q^2-R^2)$. For the high packet the restriction is the inverse square, with pair function $2(x^2+y^2)/(x^2-y^2)^2$. Fix mutually distinct $Q,R,V$ up to sign. The signed combination as a rational function of $P$ has a double pole at $Q$, numerator degree at most eight, and more than eight admissible $P$ for $p>37$. For each of the two nonzero moments its Cartan translates span $k$ over $\mathbf F_p$ since neither character is Frobenius-fixed.

The projected normalized units are inside the exponential disk by the common working-disk inequality at $v(T)=\nu+1/2\ge3/2$. Take canonical local $p^{\nu-1}$-roots of the low packet and $p^\nu$-roots of the high packet by dividing the log and exponentiating. The valuation estimates immediately below prove that both operations remain inside the exponential disk. At $\nu=1$ the low packet is unchanged. The four grades $i$ and log coefficients of $\pi^i$ after these normalizations are
$$
\begin{array}{c|c|c}
 &i&\text{coefficient}\\\hline
 1&s=N/2+p+3&-ct_0\beta^3 S_4 A\\
 2&s'=N/2+3p+1&-ct_0\beta^{2p+1}S A^p\\
 3&r=N/2-2&-ct_0\beta^{p^2-p-3}S_{p^2-p-2}D_0\\
 4&r'=N/2-2p&-ct_0\beta^{p^2-3p-1}S_{p^2-3p}D_0^p .
\end{array}                                                       \tag{4}
$$
Indeed the normalized linear terms in (2) are independent of $\nu$ since precisely the extra factor $p^{\nu-1}$ from $T$ is removed in each comparison with $\nu=1$. Each omitted odd Taylor degree $d\ge3$ has raw Gauss bound $(p+1)/N+d(\nu-1/2-2/N)$. Relative to $\nu=1$, in *each normalized packet* the bound increases by $(d-1)(\nu-1)$. Thus it suffices to check $\nu=1$. After the high packet's division by $p$ the bound starts at $1/2+(p-5)/N$, strictly above **both** displayed high grades divided by $N$. In each fixed angle the grade of every odd term is the same modulo $N$, because $T=p^\nu\pi^{N/2}t_0$ and the angular Taylor coefficient is in $K_0\pi^j$. The next possible grade after that displayed therefore exceeds $H=p(p+1)$. In the low angles the normalized third-degree bound exceeds $H/N$ already. Errors in (2) advance by $N$ after angular projection. Hence (4) determines the logarithms modulo terms of order $>H$. Every listed grade exceeds $N/(p-1)$; ordinary exponentials may be replaced there by Artin–Hasse exponentials since $p i/N-1>H/N$ for all four.

The two endpoint pairs have $s+r=s'+r'=H$. The other sums are $H-2(p-1)$ (prime to $p$) and $H+2(p-1)$. By Vostokov §6.4, Proposition 9 (64), or [R1267 (IH.4)](R1267-original-integral-j-full-marked-Hilbert-pair-and-Gaussian-cancellation.md), only the two endpoints contribute with a common scale times the first grade and residue trace of the product. The four grades reduce to $5/2,1/2,-5/2,-1/2\bmod p$. The product pairs have the same $\beta$-power $\beta^{p^2-p}$. Using (3), the total Hilbert exponent is
$$
             \operatorname{Tr}_{k/\mathbf F_p}\big(C(5 A D_0+3 A^pD_0^p)\big),
             \qquad C\in k^\times .                                \tag{5}
$$
The common nonzero scale absorbs the fixed Hilbert normalization, $c^2t_0^2 B^{p-4}S_4S$, and the common $\beta$-power. It cannot vanish for every $A,D_0$, since then $5C+3C^p=0$, whereas $(-5/3)^2\ne1\bmod p$ and $C^{p-1}$ has norm one. The same compatible good LT field is used in all rows; restriction multiplies a local Hilbert value by the prime-to-$p$ comparison degree. As above there is a single original $p$-place.

Put $d_{\rm low}=\nu-1$ and $d_{\rm high}=\nu$. If each packet were contained globally in $p^{d_i}$ times its ordinary unit block, both normalized local classes in (4) would come from global ordinary units to the required finite precision. Divide inside the $\mathbf Z_p$ group-ring blocks projecting to the pairs of conjugate characters and approximate by integer products of actual units. Local $p$-power torsion has residual character $\det$ and is killed by both blocks, since on the full local Cartan none of the four weights is $p+1$. This removes any ambiguity between global and canonical local roots. At all other finite places two ordinary units have zero $p$-Hilbert symbol; the archimedean symbols are trivial. Formula (5) would violate global reciprocity.

Consequently at least one packet has largest global ordinary divisibility exponent $a_i<d_i$. The exponent exists since its localization has nonzero grade in (4) for some angular translate. Divide the full packet globally by $p^{a_i}$. Its image in the ordinary unit group modulo $p$ is nonzero of its indicated irreducible type (the ordinary multiplicity is one by Dirichlet); locally at $p$ it is still $p$-divisible by $d_i-a_i\ge1$ and the absence of projected torsion. Its Kummer extension over $L$ is everywhere unramified and split at $p$, giving a quotient of the ordinary class group of the mirror type. Thus the high packet gives $V_{-2}^\vee(1)=V_{p+3}$, or the low packet gives $V_{p+3}^\vee(1)=V_{-2}$. At $\nu=1$ one has $d_{\rm low}=0$, so only the high packet can cause the failure and the first specified quotient must occur.

## The medium Hurwitz coefficient and the complementary ordinary class

In this instance
$$
             S_{2(p+1)}=0\bmod p
              \quad\Longleftrightarrow\quad p\mid B_{1,\epsilon_4\omega^{-2}}. \tag{6}
$$
To show this take $I=\mathbf Q(i)$, $D=I(\mu_p)$, $\Delta=\operatorname{Gal}(D/I)$, $\Phi=\omega^2|_\Delta$. The conductor of $D/I$ is $(p)$, $p$ is inert, $[D:I]=p-1$, $h(I)=1$. On a principal ideal $(a)$ prime to $p$, the cyclotomic character in the ideal Artin convention reduces to $N_{I/\mathbf Q}a=a^{p+1}\bmod p$. Thus the type for $\Phi$ is $n=2(p+1)$. It is a one-dimensional $\mathbf F_p$ character, distinct from $1,\omega$, and $p\nmid n$.

Gillard [*Séries d'Eisenstein et critère de Kummer*, §§2.3.2–2.3.2.2, printed II.12–II.13](https://www.numdam.org/article/STNG_1981-1982__10__A2_0.pdf#page=13) defines $B(\Phi)$ by an ideal-class and translated Eisenstein sum and identifies its unit status with injectivity on the $\Phi$-part of the map from elliptic units modulo $p$th powers to local units modulo primary units. Here the prime-to-$p$ conductor is one, the auxiliary level is one, and the sole Hilbert ideal class is represented by the unit ideal. The correction in the case $p\nmid n$ is one, but the defining normalization of $B(\Phi)$ is retained. Its factor $12(-1)^{n-1}/n$, and the $n$th power of the unit linear coefficient comparing formal and invariant-differential coordinates, are $p$-units. The sum over $\mathcal O_I/(1)$ has one term at zero with weight one. Thus $B(\Phi)$ is a $p$-unit multiple of $E_n^*(0,\Omega_\infty\mathcal O_I)=S_n$; no equality with an omitted nonunit factorial is used. Here $n=2p+2$ and $n-1=1\bmod p$. Its two Frobenius-conjugate characters in this criterion coincide since $\Phi$ is $\mathbf Q_p$-valued. In particular the $\Phi$-part of $T_{\rm loc}$, the kernel of this elliptic-unit localization, is nonzero exactly when $S_n$ vanishes mod $p$. See also Robert 1978, [Appendix B, Proposition B.1(a), printed p.353](https://www.numdam.org/article/ASENS_1978_4_11_3_297_0.pdf#page=58).

The local calculation can first be made in the full ray field $H/I$ of modulus $(p)$. It contains $D$ and $[H:D]=(p+1)/4$, prime to $p$; passing first to the full CM $p$-torsion field adds only a degree dividing four. Robert, [*Une curieuse symétrie des unités elliptiques*, §2 and §5, printed IV.3 and IV.7](https://www.numdam.org/article/STNG_1978-1979__7__A4_0.pdf#page=4), gives $C(D)=\mu(D)N_{H/D}C(H)$ and the corresponding idempotent description of the local kernel. On the inflated $\Phi$-block, extension followed by norm is multiplication by $[H:D]$, a $p$-unit. The $p$-power roots of unity have character $\omega\ne\Phi$ and disappear. A local Kummer extension is unramified if and only if it remains so after a comparison of degree prime to $p$, since its ramification index is either one or $p$. Consequently this is precisely the $\Phi$-part of the local kernel in $D$, not the entire kernel of a larger ray field.

Charkani El Hassani–Gillard, [*Unités elliptiques et groupes de classes*, §2.2, Theorem 3.1.3 and Proposition 3.3.1, printed pp.33–36](https://www.numdam.org/item/10.5802/aif.1057.pdf#page=9), give two statements for this abelian extension of $\mathbf Q$. With $\delta(\Psi)$ equal to one when $p\mid b(\Psi)$ and zero otherwise, the preceding kernel is nonzero precisely when $\delta(\Phi^*)\vee\delta(\Phi\omega^{-1})=1$. The second term vanishes because $\Phi\omega^{-1}=\omega$, for which $b(\omega)$ is a unit by their definition. The odd extension of $\Phi^*=\omega^{-2}|_\Delta$ to $\operatorname{Gal}(D/\mathbf Q)$ is $\epsilon_4\omega^{-2}$. Thus $b(\Phi^*)$ equals $B_{1,\epsilon_4\omega^{-2}}$ up to a $p$-unit (the character values lie in $\mathbf Z_p$). This proves (6). Their Theorem 3.1.3 also gives the $p$-order of the ordinary class group in the odd extension $\Phi_-=\epsilon_4\omega^2$ as $b(\Phi^*)$ up to a unit, proving the claimed class in $D$. No eigenspaces of the actual nonabelian $L$ have been identified with each other. Finally $D\subset L(i)$ by Weil pairing and $p\nmid[L(i):D]$. Indeed $[L(i):\mathbf Q]$ divides $4(p^2-1)$ by the full normalizer assumption. Extension of ideals is injective on $p$-parts by norm, so when $I\subset L$ this class is already visible in $L$. The same norm argument preserves the first alternative's original class if one adjoins $i$. All computations are symbolic.
