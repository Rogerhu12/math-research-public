# The exact tame elliptic-unit index and the original fourth local digit

Let $E=E_d:y^2=x^3-d^2x$, $d=137,219$, $K=\mathbf Q(i)$, and let $p$ be sufficiently large and good. Fix $\mathfrak p\mid p$, let $F=K(E[\mathfrak p])$, and write $\Delta=\operatorname{Gal}(F/K)=(\mathcal O_K/\mathfrak p)^\times$. Let $\chi$ be the irreducible $p$-adic representation lifting the action on $E[\mathfrak p]$. Its coefficient ring $R$ is $\mathbf Z_p$ for split $p$ and $W(\mathbf F_{p^2})$ for inert $p$. Write $e=e_\chi$ for the rational $p$-adic idempotent in $\mathbf Z_p[\Delta]$. After unramified splitting it is the sum of the distinct idempotents of the Teichmüller character $\widetilde\chi$ and its coefficient conjugates. Put
$$
 U=e((\mathcal O_F^\times/\mu_F)\otimes\mathbf Z_p),\quad
 A=e(\mathrm{Cl}(F)\otimes\mathbf Z_p),\quad \ell=\mathrm{length}_R A,\quad r=\dim_{R/p} A/pA .
$$
Here and below a projected unit is written additively. The module $U$ is free of rank one over $R$ by Dirichlet's unit theorem (the nontrivial part is that of the regular representation) and $p\nmid|\Delta|$. The integer $r$ is also the dimension over $\mathcal O_K/\mathfrak p$ of $\operatorname{Hom}(\mathrm{Cl}(F),E[\mathfrak p])^\Delta$.

We prove that the original fixed odd Robert function evaluated at one primitive $\mathfrak p$-division point $t$ satisfies
$$
                    R\,e g_d(t)=p^\ell U.                         \tag{1}
$$
In particular, a nonzero value of $e g_d(t)\bmod p^3U$ implies $\Sha(E/\mathbf Q)[p^\infty]=0$. At split primes a failure of the fourth local divisibility of [R8](R8-original-single-first-division-unit.md) for either curve already implies $\Sha(E/\mathbf Q)[p^\infty]=0$ for that curve. No distributional assertion about these tests as $p$ varies is used.

## The conductor and the fixed old divisor

Let $\mathfrak f_0$ be the Hecke conductor of $E/K$, and put $\mathfrak m=\mathfrak f_0\mathfrak p$. Rubin's CM lectures, Corollary 5.20 and its local proof, give $\operatorname{cond}(F/K)=\mathfrak m$. At the old primes inertia acts through the finite part of the Hecke character followed by $\mu_4\hookrightarrow(\mathcal O_K/\mathfrak p)^\times$, which preserves each conductor exponent. At $\mathfrak p$ the tame inertia quotient is the full residue unit group with exponent one in the conductor. At the other primes away from $\mathfrak f_0\mathfrak p$ inertia acts trivially. The same corollary gives $K(\mathfrak m)=F K(\mathfrak f_0)$ and $F\cap K(\mathfrak f_0)=K$. Here $K(\cdot)$ denotes a ray class field. Indeed restriction from the relative ray group over $K(\mathfrak f_0)$ to $\Delta$ is an isomorphism.

Choose the old primitive point $S$ and the primitive $t$ in Rubin's Definition 8.1. Fix a rational integer $a>1$ with $a\equiv1\bmod\mathfrak f_0$ and $(a,6)=1$, and omit $p\mid6a(a-1)$. Let $\mathcal P$ be the orbit of $S$ under $\operatorname{Gal}(K(\mathfrak f_0)/K)$. In the original R8 $E_1$ chart, $\mathfrak f_0=(d\bar\lambda)$, $\lambda=(1+i)^3$, and this packet is $\{\gamma_b P_b\}$, where $P_b=\beta(1+\bar\lambda b)/(d\bar\lambda)$, $\beta$ is the real period there, and $\gamma_b=(N(1+\bar\lambda b)/d)\ne0$. Indeed the ray representatives have a unique dyadic-primary normalization and the twist acts on that chart by the quadratic character $(N(\cdot)/d)$. For $219$ the discriminant $-219$ gives this character on $K$, since $-1$ is a square there. The odd CRT coordinates range over all residue units, with the dyadic projection fixed. The total character sum is zero. The two opposite odd components have the same character value and cancel in the sum of the signed odd points. Consequently $\sum_{S'\in\mathcal P} S'=O$. Let $g_d\in K(E)^\times$ have divisor $\sum_{S'\in\mathcal P}([-S']-[S'])$ and value 1 at $O$. These conditions give existence and uniqueness, and $g_d(-Z)=g_d(Z)^{-1}$. The divisor and the value at $O$ of the original $R_d$ of R8 give $R_d=g_d^{-2}$ after the indicated chart change.

For the usual smoothed function put $\Lambda_a(z)=\prod_{S'\in\mathcal P}\Theta_{E,(a)}(z+S')$, and $\eta_a=\Lambda_a(t)$. The divisor of $\Theta_{E,(a)}$ is $12(a^2[O]-[a]^*[O])$. Comparing divisors and evaluating at $O$, using $[a]S'=S'$, proves
$$
 \Lambda_a(z)/\Lambda_a(-z)=\{g_d(z)^{a^2}/g_d([a]z)\}^{12}.
$$
The action of $-1\in\Delta$ on $e$ is $-1$, and the action of $[a]$ on $t$ on that component is the scalar $\omega(a)$, the Teichmüller lift of $a\bmod p$. Thus
$$
                e\eta_a=6(a^2-\omega(a))\,e g_d(t).               \tag{2}
$$
The factor is a unit in $R$ under the indicated exclusions. The equality first holds in the completed multiplicative group modulo roots of unity. Rubin's Proposition 8.2 gives a global unit on the left, hence the right-hand projected class belongs to $U$. A different primitive $t$ changes the class by an $R$-unit.

## A single smoothing generates the full faithful component

Use Rubin's full elliptic-unit group $C_F$. Oukhaba gives its norm generators in §2.1–2.2 and their exact integral relation (2.7) in *Indice des unités elliptiques dans les $\mathbf Z_p$-extensions*, pp. 301–304. They are generated, apart from $\mu_F$, by the augmentation differences of the norms of Robert's $\Psi(1;\mathfrak h,\mathfrak b^{-1}\mathfrak h)$ from $K(\mathfrak h)$ to $F\cap K(\mathfrak h)$, for all proper moduli $\mathfrak h$ and ideals $\mathfrak b$ prime to $6\mathfrak h$. No unspecified saturation by roots of unity in $F$ enters this definition.

Here are the details for the faithful component. Write $w_K=4$, let $e_{\mathfrak m}$ be the positive generator of $\mathfrak m\cap\mathbf Z$, and put $n=12w_K e_{\mathfrak m}$. For $\mathfrak g=\gcd(\mathfrak h,\mathfrak m)\ne(1)$, Oukhaba (2.5),(2.7) put the $n$-fold multiples of these generators in the group-ring span of $\varphi_{F,\mathfrak g}\in F\cap K(\mathfrak g)$. When $\mathfrak g=(1)$ their powers lie in the Hilbert class field $K$. If $\mathfrak g$ properly divides $\mathfrak m$, the conductor gives $F\cap K(\mathfrak g)\ne F$. A nontrivial subgroup of $\Delta$ then fixes the element and its faithful component vanishes. For $\mathfrak g=\mathfrak m$ all the extra Euler and augmentation factors in (2.7) are integral group-ring operators. It follows that $n e C_F\subset R\,e\varphi_{F,\mathfrak m}$, suppressing tensoring and roots of unity in this notation.

Conversely, let $z_a=N_{K(\mathfrak m)/F}\Psi(1;\mathfrak m,(a)^{-1}\mathfrak m)$. Equations (2.1),(2.5), and $r_{\mathfrak m}=1$ give precisely
$$
 n e z_a=(a^2-\omega(a))\,e\varphi_{F,\mathfrak m}.
$$
The augmentation difference belonging to the element $-1\in\Delta$ gives $e z_a\in e C_F$ since 2 is invertible. Finally the explicit Robert function to power 12 is Rubin's $\Theta_{E,(a)}$: both have the displayed divisor, and their factors agree since $\Delta(L)^{a^2}/\Delta(a^{-1}L)=a^{-12}\Delta(L)^{a^2-1}$. Evaluating at a primitive $\mathfrak m$-point amounts to changing the primitive residue by an element of the ray group, up to a Gaussian unit which fixes $\Theta$. The primitive point $S+t$ has relative conjugates $S'+t$ over $F$, by the disjoint compositum above. Therefore $\eta_a$ is a Galois conjugate of $z_a^{12}$; either convention for the ray generator gives the same $R$-line. These identities imply $n R\,e\eta_a=n e C_F$. Cancel $n$ in the torsion-free ambient $U$; even if $p\mid e_{\mathfrak m}$ this is cancellation of two genuine submodules after multiplication by the same nonzero scalar. Thus $e C_F=R e\eta_a$.

Rubin's finite-level Gras theorem, *Inventiones* 103 (1991), Theorem 3.3, equates the orders of $A$ and $U/e C_F$, since $p>3$ and $p\nmid [F:K]$. This comparison for irreducible $p$-adic characters is also stated in Oukhaba, p. 300. An $R$-module of length $j$ has order $(\#(R/p))^j$. As $U$ is free of rank one, this proves (1) by (2), including inert $p$ without replacing $R$-length by $\mathbf F_p$-dimension.

## Consequences for the usual Selmer group and the split completion

Rubin's *Descents on elliptic curves with complex multiplication*, Theorem 1, gives $r\le s\le r+1$, where $s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$. For these rank-two curves $s$ is even by the registered usual parity and Cassels pairing (R102). Thus $s=2\lceil r/2\rceil$ and $\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]=2\lceil r/2\rceil-2$. In particular $1\le r\le\ell$. A cubic nonpower test in (1) succeeds whenever $\ell\le2$, sufficient for $r\le2$. The converse would require controlling higher invariant factors. At an inert $p$ this test is in $U/p^3 U$ over $W(\mathbf F_{p^2})$, or in its two-coordinate rational idempotent lattice over $\mathbf Z_p$.

Now suppose $p$ splits, $w$ is the unique place of $F$ over $\mathfrak p$, and $U_w=e(\mathcal O_{F_w}^{\times}\otimes\mathbf Z_p)$. This is free of rank one over $\mathbf Z_p$. Rationally the logarithm and normal basis give its rank. There is no $\mu_p$ in $F_w$. Indeed the cyclotomic and $\mathfrak p$-division characters on $G_{K_{\mathfrak p}}$ agree on inertia and are surjective there. If $\mu_p\subset F_w$ the former would factor through the latter, thus agreeing everywhere, making the opposite unramified CM character trivial mod $p$. That would give $p\mid\#E(\mathbf F_p)$; the full rational 2-torsion and the Hasse bound exclude this for all sufficiently large $p$.

Rubin's CM lectures, Lemma 6.8, give a surjective $\Delta$-equivariant local homomorphism $\delta_1:\mathcal O_{F_w}^\times\to E[\mathfrak p]$. Its restriction to $U_w$ has kernel exactly $pU_w$. If $\delta_1(\mathcal O_F^\times)\ne0$, the exact idèle class sequence in the proof of Corollary 6.10 has zero local kernel. The quotient by a power of the prime $w$ in the remaining ideal class group has the same $p$-part as $\mathrm{Cl}(F)$, since $w^{p-1}$ is principal. Theorem 6.9 therefore gives dimension $r$ for the $\mathfrak p$-Selmer group over $K$. This dimension equals $s$: restriction from $\mathbf Q$ identifies its usual $p$-Selmer group with the conjugation-invariant part of the full usual group over $K$ (the extension has degree two); conjugation interchanges its two CM summands, and projection identifies the invariants with either summand.

If $\Sha(E/\mathbf Q)[p]\ne0$, then $s\ge4$. If $r\ge4$, (1) gives $\operatorname{loc}_w e g_d(t)\in p^4 U_w$. Otherwise $r=3$ and $s=4>r$, forcing $\delta_1(\mathcal O_F^\times)=0$ by the preceding paragraph. Now $\operatorname{loc}_w U\subset p U_w$, while (1) gives $\ell\ge3$; again $\operatorname{loc}_w e g_d(t)\in p^4U_w$. For the actual integer-lift product $V_{d,p}$ of R8, the exponents modulo $p^4$ give $(p-1)e$ and $R_d=g_d^{-2}$. All other isotypic components vanish after this product modulo fourth powers of $p$ in the exponents. Consequently
$$
 V_{d,p}\notin(F_w^\times)^{p^4}\ \Longrightarrow\
             \Sha(E_d/\mathbf Q)[p^\infty]=0 .
$$
By the equivalence already proved in R8 this conclusion applies when the original CLS digit has valuation $<4$. No assertion on the global size of $\ell$ as $p$ varies follows from the nonzero logarithm. The split local step uses the rank-one local lattice; at inert $p$ its counterpart generally has $R$-rank two.

### Sources

- K. Rubin, *Descents on elliptic curves with complex multiplication*, Theorem 1, p. 166. [Publisher preview](https://page-one.springer.com/pdf/preview/10.1007/978-1-4757-4267-1_12).
- K. Rubin, *Elliptic Curves with Complex Multiplication and the Conjecture of Birch and Swinnerton-Dyer*, Corollary 5.20, §§6–9, especially the proof of Corollary 6.10 and Definitions 7.16 and 8.1. [Author lectures](https://swc-math.github.io/aws/1999/99RubinCM.pdf).
- H. Oukhaba, *Indice des unités elliptiques dans les $\mathbf Z_p$-extensions*, pp. 300–304, (2.1), (2.5), (2.7). [Published paper](https://www.numdam.org/article/BSMF_2007__135_2_299_0.pdf).
- K. Rubin, *The “main conjectures” of Iwasawa theory for imaginary quadratic fields*, Theorem 3.3. [Published paper](https://doi.org/10.1007/BF01239508).


The original R8 file was read in full at blob fefe125ba191b855f2b2edbc3c45d22bf9aa188d (last file commit 9f9fd0217983f770e28817a708b326527117d72a): its theorem fixes the actual integer lifts and its section “Non-torsion and nonzero full projection” gives the signed divisor used here. This strengthens the conclusion of that same fourth-digit test while retaining its unit and local field.
