# A single algebraic weight detects the derived Robert class to every precision

Let $E=E_{137}$, $p=\varpi\bar\varpi$ be a sufficiently large ordinary split study prime, and $g\in K(E)^\times$ the fixed Miller function of the complete original odd old divisor, with $g(O)=1$. Put $\mathfrak p=(\varpi)$ for the connected axis, $\mathfrak p^*=(\bar\varpi)$ for the other, and choose primitive CRT components $A_l,B_l$ as in the marked-isogeny theorem, compatible by $[p]$. The old conductor and positive family are fixed, since the rational integer $p$ belongs to $\ker\epsilon$. Write $U_l=(\mathbf Z/p^l)^\times$, $K_l=K(E[p^l])$, $F_{0,h}=K(E[(\mathfrak p^*)^h])$ and $F_h=F_{0,h}D_h$. On units put $J(u)=\log\langle u\rangle/\log(1+p)$, reduced modulo $p^h$ when the argument is specified modulo $p^{h+1}$. All finite exponents denote integral lifts in the indicated power quotient.

Let $h\ge1$, $N=2h$, $l=N+1$ and $n=(p-1)p^{h-1}$. Define
$$
 C_n=\prod_{a,b\in U_l} g(aA_l+bB_l)^{a^n b^{-n-1}}
 \quad\text{in }K_l^\times/K_l^{\times p^N}.
 \tag{1}
$$
The exponent $n$ may equally well be replaced by $dn$ for any integer $d$ prime to $p$; the displays below then acquire the factor $d$ in the leading coefficient. This includes negative weights. No division values at the old conductor are repeated in (1). Put $\kappa=(p-1)\log(1+p)/p\in\mathbf Z_p^\times$. With the same anticyclotomic generator $(1+p,1)$ as in the first quotient theorem one has
$$
 [C_n]=\big[\operatorname{res}_{K_l/F_h}W_h(g)\big]^{-\kappa p^h}.
 \tag{2}
$$
Thus nontriviality of the one product (1) in the $p^{2h}$-power quotient is equivalent to nontriviality of the original derived class modulo $p^h$.

To prove (2), first note the exact norm identity
$$
 \prod_{R\in E[p^d]} g(Z+R)=g([p^d]Z).
 \tag{3}
$$
Indeed both sides have the same divisor since $[p^d]$ permutes the entire old packet. At $O$ the nonzero kernel points cancel in opposite pairs and $g(O)=1$. For $v=\varpi$ or $\bar\varpi$ chosen as the value of the CM character of the prime ideal, one has $\epsilon(v)=1$ and the same proof gives (3) with $[p^d]$ replaced by $[v^d]$ and its own kernel.

Let $C_0$ mean the product (1) at weight zero, still at precision $p^N$. In the notation of the fixed odd source let $V_g=N_{K_l/F_N}g(A_l+B_l)$ and $U_g=\prod_{a\in U_N}(\tau_aV_g)^{[a^{-1}]}$. The complete norm $N_{F_N/F_{0,N}}U_g$ represents $C_0$: the second $p$-coordinate of $\tau_a\gamma^i$ reduces to $a\bmod p^N$, and the remaining kernel and these lifts run through every pair in $U_l^2$ once. For the original smoothed $H$ the analogous norm is an actual $p^N$-th power in $F_{0,N}$ by the augmentation theorem at depth $N$. The odd-source identity and the two diagonal reindexings by $-1,d$ show that $[C_0(H)]=[C_0(g)]^{6d(d-1)}$ for fixed admissible $d\equiv1\bmod\mathfrak f$. This exponent is prime to $p$. Consequently $[C_0(g)]=1$ at exactly the required precision.

For any unit $v$, the identity $v^n=\exp(n\log(1+p)J(v))$ gives
$$
 (a/b)^n\equiv1+\kappa p^h(J(a)-J(b))\pmod {p^{2h}} .
 \tag{4}
$$
This uses $p$ odd, including at $h=1$. Let $k=h+1$. The complete high-level fibers of $U_l^2\to U_k^2$ give cosets of $E[p^{l-k}]$ on the primitive arguments. By (3) they collapse exactly to $g(aA_k+bB_k)$. No $p$ multiplies the low-layer coefficient. At depth $h$ the norm kernel in (1) of the marked-isogeny theorem has representatives $(\omega(e)(1+p^h t),1+p^h t)$, so the raw exponent in $W_h(g)$ is $-b^{-1}(J(a)-J(b))$ for every pair in $U_k^2$. These statements, (4) and the vanishing of $C_0$ prove (2).

The resulting power test preserves the field lattice. If $W_h(g)^{p^h}=x^{p^{2h}}$ in $K_l^\times$, their quotient before the outer $p^h$ power is in $\mu_{p^h}\subset(\mu_{p^{2h}})^{p^h}$. Thus $W_h(g)$ is a $p^h$-th power in $K_l$. The abelian group $\operatorname{Gal}(K_l/F_h)$ contains $(\omega,1)$ for a tame unit $\omega\not\equiv1\bmod p$ on the connected axis. On $\mu_{p^h}$ this element acts by $\omega$, so Sah's lemma and inflation–restriction give injectivity of $F_h^\times/F_h^{\times p^h}\longrightarrow K_l^\times/K_l^{\times p^h}$. The fixed smoothing and the monic normalization of $g$ then give the original test.

There is also a Galois interpretation retaining this integral precision. Trivialize the two one-dimensional CM Tate modules compatibly with the chosen division frames, and write $\rho_c,\rho_e$ for their characters. The *power class* (1) has eigencharacter $\rho_c^{-n}\rho_e^{n+1}$, by reindexing both coordinates. Its Kummer Galois character is
$$
  \chi_{\rm cyc}\,(\rho_c^{-n}\rho_e^{n+1})^{-1}
              =\rho_c^{n+1}\rho_e^{-n}.
 \tag{5}
$$
Equivalently, twisting its Kummer cocycle by $\rho_c^n\rho_e^{-n-1}$ gives the restriction of a unique global class with coefficients $\mathbf Z/p^{2h}(\rho_c^{n+1}\rho_e^{-n})$. In fact the same central $(\omega,1)$ acts on these coefficients by $\omega$, giving both the $H^1$ and $H^2$ vanishing needed for descent. Modulo $p^h$ the character in (5) is precisely $\rho_c$. The inclusion of this low-precision representation into the upper one is multiplication by $p^h$ in the fixed frames. Under it the global class is $-\kappa$ times the image of the original $z_g\bmod p^h$. To check this last equality one restricts to $K_l$, uses (2) and functoriality of the Kummer coefficient inclusions, and uses the same injectivity.

At either place over $p$ the original $z_g$ is strict by the two original local conditions. Therefore the high-weight class is locally zero there at precision $p^{2h}$. In particular the nonvanishing of a characteristic-zero critical value for the weight in (5) cannot by itself be used as a power test at this precision. A nonzero value at some auxiliary Frobenius still tests the global class. The theorem leaves open a supply of study primes where such a value occurs.


### Source and scope of the original augmentation statement

The all-ordinary-prime statement used above is already proved, for both fixed curves, in Astra-2Sha-a091f83b-20261203, [R28, original integral Robert system](../../Astra-2Sha-a091f83b-20261203/results/R28-original-integral-robert-system-and-quadratic-anticyclotomic-moment.md), read at blob a60e20ff9b550b42a4630aad693a6e4c39929614. Its actual Agboola–Howard class has augmentation order one in the finite-primary case and at least three in the infinite-primary case, integrally. Only its separate BSV comparison has the stated quadratic-symbol restrictions. The fixed smoothing change is an integral unit outside a fixed finite set, as in R157. Consequently the R155 power computation and the present algebraic-weight identity for E137 need no BSV splitting restriction. The same finite formulas do not rely on an assumed nonzero specialization: natural cohomological base change is injective, as corrected in R154. This citation extends the scope of the existing source calculation; it does not assert a new supply of successful study primes.
