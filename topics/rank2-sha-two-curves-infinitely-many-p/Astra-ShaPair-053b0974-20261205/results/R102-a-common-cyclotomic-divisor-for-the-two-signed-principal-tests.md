# A common cyclotomic divisor for the two signed principal tests

**Proved intermediate result.** The infinitude target remains open.

Let $p\equiv3\bmod4$ be sufficiently large. Keep $F=4d$, $C_d=\Omega/(4F\Omega_d^+)$ and the original old elliptic function $j_d$ for $d=137,219$ from [the original weight-two Fourier calculation](R102-supplement-the-original-weight-two-chirps-and-exact-tower-fourier-relation.md). The finite-layer conventions and the precise signed coefficient reading are those of [the all-precision signed calculation](R102-supplement-both-supersingular-leading-coefficients-at-every-precision.md); the real Fricke relation is fixed in [the original Fricke calculation](R102-supplement-linear-fermat-weights-and-the-common-fricke-involution.md). Put $\zeta_h=\exp(2\pi i/p^h)$ compatibly, let $\Delta_h$ be the image of $\mu_{p-1}$ modulo $p^h$, and set $K_h=\mathbf Q(\zeta_h)^{\Delta_h}$ and $\Gamma_h=\operatorname{Gal}(K_h/\mathbf Q)$. Write $\sigma$ for the automorphism with cyclotomic exponent $\kappa=1+p$. Its order on $K_h$ is $p^{h-1}$. For $T_w=\Omega w/p^h$ define
$$
 P_h(Z)=\prod_{\substack{w\bmod p^h\mathbf Z[i]\\ Nw\in 2\Delta_h}/\mu_4}
                    (Z-x(T_w)^2)\in K_h[Z].                             \tag{1}
$$
The quotient in (1) counts each orbit once. Both curves use the same $P_h$, including its norm class $2\Delta_h$.

In fact the points are primitive and their $\mu_4$-orbits have size four. The function $x^2:E_1\to\mathbf P^1$ is the quotient by this group. Thus the polynomial is separable of degree $(p^2-1)p^{h-1}/4$: the norm on $(\mathbf Z[i]/p^h)^\times$ is onto, of kernel size $(p+1)p^{h-1}$. Galois over $\mathbf Q(i)$ acts on division points by multiplication by a unit with norm the cyclotomic character, by the Weil pairing. Outside $\mathbf Q(i)$ it acts by multiplication composed with conjugation, for which the determinant gains a minus sign. Since $-1\in\Delta_h$ this gives (1) over the asserted real field. More generally $\sigma^aP_h$ corresponds to the class $2\kappa^a\Delta_h$.

The map $f_p(x(T)^2)=x([p]T)^2$ is a rational function over $\mathbf Q$ of degree $p^2$. For $h\ge2$ the field norm of $P_h$ to $K_{h-1}$ is the monic polynomial obtained by clearing the $f_p$-denominator in $P_{h-1}(f_p(Z))$. Indeed its $p$ conjugate root sets partition all lifts $w$ of the preceding norm class, and reduction $w\bmod p^{h-1}$ is precisely $[p]T_w$. Each downstairs root has all $p^2$ preimages, with no multiplicity or pole, since these are primitive odd-order points unramified for the quotient $x^2$.

**Fixed old evaluations.** For any rational function $P$ with no zero or pole at the indicated old points, put
$$
 E_d(P)=2C_d\sum_{b\in(\mathbf Z[i]/F)^\times}\bar\varepsilon_d(b)
                 x(Q_b)\,Dx(Q_b)\,\frac{P'(x(Q_b)^2)}{P(x(Q_b)^2)}.
 \tag{2}
$$
Here $Q_b=\Omega b/F$ and $D$ is dual to $\omega=dx/(2y)$. This is additive under multiplication of rational functions and is unaffected by scaling $P$. The poles of (1) at infinity and its finite roots are disjoint from the old marked points. The two addition formulas at $T,-T$ and $iT,-iT$ give
$$
 \sum_{\xi\in\mu_4}\big(U(Q+\xi T)-U(Q)\big)
             =\frac{2x(Q)Dx(Q)}{x(Q)^2-x(T)^2}.
$$
Consequently $E_d(P_h)=-C_d\sum_{Nw\in2\Delta_h}j_d(T_w)$. The zero constant here is the actual $j_d(0)=0$. Define $B_{d,h}=(-1)^h E_d(P_h)$ and $B_{d,0}=0$.

Let $v_h=\sum_{\delta\in\Delta_h}\zeta_h^\delta$ and let $\Theta_{d,h-1}$ be the full tame-traced modular symbol in the integral R102 convention, with generator $\kappa$. Then
$$
 B_{d,h}-B_{d,h-1}=\Theta_{d,h-1}(\sigma^{-1})v_h .
 \tag{3}
$$
In particular $B_{d,1}=0$. To verify every scale, use the Fourier calculation's clopen masses
$$
 b_h(w)=(-1)^h p^{-h}j_d([F(1+i)]^{-1}T_w),\qquad
 \nu_h(s)=\sum_{Nw=s}b_h(w).
$$
Their pushforward $\nu_h$ descends by summation from children to parents. The even additive transform at a unit $u$ is
$$
 g_h(u)=\sum_s\nu_h(s)(\zeta_h^{us}+\zeta_h^{-us})/2
       =-C_d^{-1}s_d(bu^{-1}/p^h),\qquad b=-(4F^2)^{-1}\in\mathbf Z_p^\times .
$$
Indeed set $w=F(1+i)v$ in the sum defining $g_h(u)$. Since $N(F(1+i))=2F^2$ and $\bar\varepsilon_d(p^h)=(-1)^h$, the exact weight-two formula first gives $g_h(u)=-C_d^{-1}s_d(2u/p^h)$. The original real Fricke identity is $s_d(a/p^h)=s_d(-(N_da)^{-1}/p^h)$, with $N_d=2F^2$; the eigenvalue is $-1$ and the integration orientation contributes the other minus sign. Apply it to $a=2u$ to obtain the displayed $b/u$. One has $g_h(p^a u)=g_{h-a}(u)$ and $g_h(0)=0$. Sum the full additive inverse over $s\in r\Delta_h$, with $r=b^{-1}$. The orbit is stable under sign, so this gives the full mass on that orbit. The left side before the inversion factor is
$$
 -C_d p^h\sum_{\delta\in\Delta_h}\nu_h(\delta r)=B_{d,h}.
$$
In fact the norm of the Gaussian inverse $[F(1+i)]^{-1}$ times $r$ is $-2$ modulo $p^h$. The right side groups into exact additive conductor $p^l$, $1\le l\le h$. At level $l$ its contribution is
$$
 \sum_{u\bmod p^l}^{*}s_d(bu^{-1}/p^l)\sum_{\delta\in\Delta_l}\zeta_l^{-u r\delta}
 =\Theta_{d,l-1}(\sigma^{-1})v_l .
$$
The projection $\Delta_h\to\Delta_l$ is one-to-one. The old scalar, the common norm orbit, and the inversion in (3) are thus fixed before passing to any primitive character.

**The single compatible divisibility test.** Put
$$
 b_h^*=1+\sum_{l=2}^h v_l,\qquad
 \mathcal L_h=\mathbf Z_p[\Gamma_h]\, b_h^*\subseteq
                  \mathcal O_{K_h}\otimes\mathbf Z_p .
$$
The action map from the group ring onto this lattice is injective over $\mathbf Q_p$. Indeed at a character of exact conductor $p^l$, $l\ge2$, the only nonzero resolvent among these summands comes from $v_l$; it is the nonzero ordinary primitive Gauss sum, multiplied by the inflation index $p^{h-l}$. Earlier levels are fixed by a subgroup on which the character is nontrivial. Later levels have trace zero to the previous field, since each conjugate subsum over $p$ lifts of a primitive root is zero. The constant summand supplies the trivial character. It follows that $\mathcal L_h$ retains the full integral group ring. We do not replace this specified lattice by the entire ring of integers.

Define a single rational function over $K_h$ by
$$
 \mathcal P_h(Z)=
 \prod_{\substack{2\le l\le h\\ l\equiv h\ (2)}}
        \big(P_l(Z)P_{l-1}(Z)\big)^{(-p)^{(h-l)/2}}.                     \tag{4}
$$
Then
$$
 A_{d,h}:=(-1)^h E_d(\mathcal P_h)
              =\Theta_{d,h-1}(\sigma^{-1})b_h^* .                         \tag{5}
$$
All signed denominators in the modular symbols are fixed and are units locally at $p$. Indeed augmentation vanishes on $\Theta_{d,h-1}$. On the $v_l$ summand its value vanishes at the opposite parity by the opposite Pollack cyclotomic factor. At the same parity the original two-step Hecke projection multiplies the lower value by $(-p)^{(h-l)/2}$. Apply (3) and the product rule in (2) to get (4)–(5), keeping the lower parent $P_{l-1}$. Every polynomial in (4), each exponent and the lattice are common to the two curves.

For a fixed sign write $\epsilon(h-1)=+$ at even $h$, $-$ at odd $h$. For $h\ge2$ of that parity one has
$$
 a_d^{\epsilon(h-1)}=0\ \Longleftrightarrow\
 A_{d,h}\in(\sigma-1)^3\mathcal L_h\ \text{at every such }h
 \ \Longleftrightarrow\
 A_{d,h}\in(\sigma-1)^3\mathcal L_h\ \text{at cofinally many such }h .    \tag{6}
$$
For the forward implication both lower Taylor coefficients of the genuine signed series already vanish by rank-two control. Hence $a_d^\epsilon=0$ puts it in $T^3\mathbf Z_p[[T]]$, which gives (6) by the exact finite-layer Pollack formula. Conversely (5) and the injective group-ring map put $\Theta_{d,h-1}$ in the third augmentation power at the indicated levels. Taking its second Euler derivative at one modulo $p^{h-1}$, the original R102 reading implies
$$
 v_p(a_d^{\epsilon(h-1)})\ \ge\ \lceil(h-1)/2\rceil .
$$
Inversion of the generator preserves the ideal. The bound tends to infinity along any cofinal subsequence. This proves (6).

The restriction in (6) involves two fixed old logarithmic evaluations of one explicit rational function, not just the nonzero values at individual additive frequencies. At one character of exact order $p^{h-1}$, divisibility by the third power of $\zeta_{p^{h-1}}-1$ can already hold because a constant is a multiple of $p$. The full integral lattice in (6) retains the increasing precision that the primitive quotient alone loses. A proof that either fixed evaluation escapes this lattice at some level for infinitely many study primes would establish the required nonvanishing. Neither the fixed pole divisors nor the Lattès norm identity by themselves give that escape.
