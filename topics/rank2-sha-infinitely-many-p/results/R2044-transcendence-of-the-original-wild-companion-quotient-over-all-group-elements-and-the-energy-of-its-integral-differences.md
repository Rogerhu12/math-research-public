# R2044 — Transcendence of the original wild companion quotient over all group elements and the energy of its integral differences

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-transcendence-of-the-original-wild-companion-quotient-over-all-group-elements-and-the-energy-of-its-integral-differences.md)。以下保留全部证明正文。

# Transcendence of the original wild companion quotient over all group elements and the energy of its integral differences

Retain $K=\mathbf Q(\sqrt{-3})$, $A=E_{225}$, $C=E_{25}$, $R=E_{5625}$, and a sufficiently large inert $p$. Let $\Gamma=\operatorname{Gal}(L_\infty/K)\simeq\mathbf Z_p$ be the *actual* anticyclotomic group, $T=\gamma-1$ for its chosen generator and $\Theta_p$ the quotient of the two marked point systems on $E_{2025}$. Write
$$
    \mathcal F_p=\operatorname{Frac}(\overline{\mathbf Q}_p[\Gamma])
          \ \subset\ \operatorname{Frac}(\mathbf C_p[[T]]) .
$$
Here $[\Gamma]$ means the ordinary group algebra: each of its elements is a **finite** linear combination of actual group elements, with no restriction on which $p$-adic elements are used. The embedding sends $\gamma^u$ to $(1+T)^u$ for every $u\in\mathbf Z_p$. These series are linearly independent for distinct $u$: substitute $T=e^t-1$ formally and differentiate a finite linear combination at $t=0$, obtaining the Vandermonde matrix. In particular $T\in\mathcal F_p$.

For every retained $p$ the marked $\Theta_p$ is transcendental over $\mathcal F_p$. This holds as well for its quotients by any fixed power $T^j$, including the integral quotients when the first derivative vanishes. The arithmetically normalized single theta quotient $F_0$ of $A/R$ and the doubly normalized signed reference quotient $V_p$ of $R/C$ are each transcendental over the same field. The following three *particular* series are linearly independent over $\mathcal F_p$:
$$
                     1,\qquad \Theta_p\Theta_p^\dagger,\qquad V_p.     \tag{1}
$$
The involution $\dagger$ conjugates the CM coefficients and inverts $\Gamma$; $\iota$ below denotes inversion alone. Our single-theta statement uses the arithmetic reference $a_{5625}/a_{5625}(0)$ and the complete primitive comparison. It does not change that reference to a unit trivializing section. [The fixed square and the two reference comparisons](../notes/2026-12-11-the-fixed-square-of-the-two-directed-selmer-coefficients-and-the-full-wild-companion-norm.md)

## Finite sets of arbitrary group elements

For odd $n$, put $\mathcal X_n=\{\chi:\operatorname{ord}(\chi)=p^n\}$ and $L_D(\chi)=L_K(\psi_D\chi,1)$ in the arithmetic reciprocity convention. Let $\nu_D$ be the probability measure with masses proportional to $L_D(\chi)$ on $\mathcal X_n$. In addition to the two curves in the primitive separation proof its entire calculation applies to $D=R$. At $2,\delta,5$ the valuations of its displayed discriminant are respectively $4,14,8$, so all three old primes remain genuinely ramified. Its twisted $K$-character has conductor exponent $n+1$ at $p$, and the $p$-part of the rational conductor of its automorphic induction is $p^{2(n+1)}$. The root sign is plus on the retained odd levels by the signed reference comparison. Its self-dual weight-two induction has trivial central character, so the same nonnegativity theorem applies. For each of the pairs $A/C,R/A,R/C$ the CM characters differ by the nontrivial cubic twist of $3,5,15$, respectively. Each is nontrivial by a valuation over $3$ or $5$. The preceding Fourier average and the independent split-prime Poisson factors therefore give
$$
   \sum_{\chi\in\mathcal X_n}\sqrt{\nu_{D_1}(\chi)\nu_{D_2}(\chi)}
            \longrightarrow0\quad(D_1\ne D_2;\ D_1,D_2\in\{A,C,R\}). \tag{2}
$$
The total $L$-masses for any two of the three have ratio tending to one. We use the fixed prime limit in this note. [Primitive separation, equations (3)–(10)](../notes/2026-12-11-separation-of-the-two-primitive-central-value-distributions-in-every-sufficiently-deep-wild-layer.md)

Let $J\subset\Gamma$ be the image of ideals prime to $30p$ under the marked Artin map. Modulo the rational ideals this map is injective. Indeed if $\mathfrak a=(a)$ has trivial image, $a/\bar a$ is a root of unity in the local norm-one torus, hence belongs to $\mu_6\subset K$. Then $a$ is a rational multiple of a unit or of $\delta$ times a unit. A $\delta$ multiple has odd valuation at $\delta$ and is excluded. A rational multiple has trivial class. Thus $J$ is the free abelian group on one selected prime above each good split rational prime away from $30p$, with the other prime giving its inverse. Inert primes are rational ideals.

For *every* $g\in\Gamma$ the Fourier limit is now determined:
$$
 \lim_{n\ {\rm odd}\to\infty}\mathbb E_{\nu_D}\chi(g)^{-1}=
  \begin{cases}
   \psi_D(\mathfrak a)/N\mathfrak a,&g\in J,\\
   0,&g\notin J ,
  \end{cases}                                                       \tag{3}
$$
where $\mathfrak a$ is the unique primitive integral good ideal in the oriented form for $g$. The first case is the normalized Fourier formula already proved. In the second, represent $g$ by a norm-one local unit modulo the Teichmüller subgroup. The same primitive-character projector selects the $p+1$ fixed $p$-adic projective directions above this representative, modulo $p^k$ or $p^{k-1}$ with $k=n+1$. The split-at-the-center exponential in both sums still uses $k$. Each compatible direction has its shortest **allowed primitive** integral length tending to infinity. Otherwise a bounded primitive vector occurs at infinitely many levels in that direction; its principal ideal is good and represents $g$ in all levels, contrary to $g\notin J$. In the planar count of the separation proof use this length $L_j$ in place of its explicit lower bound for rational tests. The weight of a direction after summing its rational multiples is $O(L_j^{-1}+p^{k/2-j})$ for $j=k,k-1$. There are only $p+1$ directions at our fixed $p$, and this proves (3).

For a finitely generated subgroup $H\subset\Gamma$, view $\chi|_H$ as a point on the compact torus $\widehat H=\operatorname{Hom}(H,S^1)$ of the **discrete** group $H$. Every nonempty open subset has positive limiting mass for each of the three measures. To prove this, put $H_0=H\cap J$, a finitely generated subgroup of the finite-rank free abelian group $H$. A finite list of good split primes supports all its generators, because each generator has finite ideal support in $J$. By (3) its limiting distribution is the pushforward of the strictly positive continuous product of Poisson densities on the corresponding finite product of circles. Restriction from the latter character torus onto $\widehat H_0$ is surjective, even if $H_0$ is not primitive in the finite free group: for instance use Smith normal form and surjectivity of all power maps on $S^1$. This pushforward has density bounded above and below by positive constants relative to Haar probability. On $\widehat H$ take its Haar lift along restriction to $\widehat H_0$, including the possibly disconnected kernel. Its Fourier coefficients agree with (3) because the integral on a kernel coset vanishes on $H\setminus H_0$. Fourier uniqueness on the torus and convergence of all its character moments prove the assertion (or use the positive lower density on an open box contained in the given open set).

## The coefficient fields and the polynomial root bound

Fix embeddings of $\overline{\mathbf Q}$ into $\overline{\mathbf Q}_p$ and into $\mathbf C$ with the CM type and roots of unity of the wild point comparison. Match a primitive $p$-adic character and a complex character by these embeddings on the *same* values in $\mu_{p^\infty}$. At every retained level the ratio $\Theta_p(\chi)$ is the scalar in the equality between the two projected points in the same one-dimensional $K(\chi)$-space. The two points and idempotents are defined over $K(\chi)$ in the rational Mordell–Weil representation. Consequently its $p$-adic and complex evaluations come from one algebraic number with these fixed embeddings. Galois conjugation transports the character, idempotent and ratio together. The complex specialization of $\Theta_p\Theta_p^\dagger$ is its squared ordinary absolute value. For $V_p$ the primitive specialization is the ratio of $L_R(\chi)/L_C(\chi)$ to the same ratio at the trivial character. These are the algebraic normalized CM specializations with the same embeddings, as also follows from the identity with the actual point quotient and the arithmetically rigidified finite theta quotient. The $\iota$ in the single-theta formula transports $\chi$ to $\chi^{-1}$ uniformly. [The wild marked point quotient](../notes/2026-12-11-the-integral-wild-companion-quotient-and-its-exact-norm-at-every-odd-layer.md) [The full-series comparison, equations (4)–(5)](../notes/2026-12-11-the-fixed-square-of-the-two-directed-selmer-coefficients-and-the-full-wild-companion-norm.md)

Suppose a nonzero finite polynomial relation over $\mathcal F_p$ holds for $\Theta_p$. Clear the group-ring denominators and let $H$ be generated by the finitely many group elements in its coefficients. Evaluate at each primitive character: bounded power series converge there and the cleared coefficients are polynomials in group elements. The resulting homogeneous linear identities on the finitely many scalar coefficients have entries in the embedded $\overline{\mathbf Q}$, by the preceding paragraph. Choose a basis over this embedded field of the finite span of the scalar coefficients. On expanding in that basis, each coordinate is a polynomial relation in the specialized values now with algebraic-number coefficients, valid at all the characters simultaneously. At least one has nonzero formal polynomial (choose a basis coordinate nonzero in the largest nonvanishing polynomial degree). Thus no embedding of arbitrary $p$-adic coefficients into $\mathbf C$ is needed.

Transfer this last relation to the complex numbers. Its leading coefficient is a nonzero Laurent polynomial on $\widehat H$, hence has absolute value bounded below by a positive constant throughout some nonempty open box. All other coefficients are bounded on the compact torus. The elementary Cauchy bound for roots of a polynomial therefore bounds $|\Theta_p(\chi)|$ uniformly on the box whenever the relation holds. But (2) and the true equality $|\Theta_p|^2=D_0 L_A/L_C$, with $D_0>0$ fixed, make $|\Theta_p|\to\infty$ in $\nu_A$-probability. By (3) the box has positive lower $\nu_A$-mass. This contradiction proves transcendence. The same argument applies to $V_p$, since its absolute value is a fixed positive multiple of the $R/C$ ratio and tends to infinity in $\nu_R$-probability. For the fixed-reference $F_0$, the primitive formula from the corrected definite comparison gives, after uniformly inverting the character and taking ordinary complex absolute values, a fixed positive multiple of $L_A/L_R$ as its squared absolute value. The finitely many possible zero or pole specializations of a nonzero bounded quotient at this fixed $p$ can be omitted by increasing the layer. The root argument applies again, and $\iota$ preserves $\mathcal F_p$.

For (1), a putative linear relation descends as above to algebraic coefficients and after specializing and multiplying by $L_C(\chi)$ has the form
$$
 B_C(\chi|_H)L_C(\chi)+b_A B_A(\chi|_H)L_A(\chi)
                +b_R B_R(\chi|_H)L_R(\chi)=0,
$$
where $b_A,b_R$ are fixed nonzero complex constants and the $B_D$ are Laurent polynomials. For an index $D$ with nonzero polynomial, choose a box on which it is bounded away from zero. From (2), for $D'\ne D$, the ratio $L_{D'}/L_D$ tends to zero in $\nu_D$-probability (the expectation of its square root tends to zero, using the mass ratios). On a positive-mass part of the box both other ratios are arbitrarily small. Dividing the displayed relation there by $L_D>0$ gives a contradiction. This proves precisely the linear independence in (1); it does not require an assertion of joint algebraic independence of two series.

## The second moment of the actual canonical inverse

Let $j\ge1$. At a positive primitive character the coefficient of the canonical $j$-th inverse $X_{n,j}$ relative to the actual exchanged point is
$\Theta_p(\chi)/(\chi(\gamma)-1)^j$. Its weighted squared norm satisfies
$$
 \mathbb E_{\nu_C}\left|{\Theta_p(\chi)\over(\chi(\gamma)-1)^j}\right|^2
    = D_0{\sum_\chi L_A(\chi)\over\sum_\chi L_C(\chi)}
              \mathbb E_{\nu_A}{1\over|\chi(\gamma)-1|^{2j}}
       \ \longrightarrow\ \infty.                                  \tag{4}
$$
Indeed (3) applied to $H=\langle\gamma\rangle$ gives a limiting measure on the circle bounded below by a positive multiple of Haar measure. Its integral of $|z-1|^{-2j}$ is infinite. Truncate this function at each finite height to obtain a continuous function on the circle, pass to the limit, and then increase the height. No denominator in (4) vanishes at a primitive character of positive order. For comparison the same squared norm at $j=0$ tends to $D_0$. Thus even when the genuine first inverse is a sequence of global integral points, its squared norm in (4) is unbounded. This norm uses the specified $L_C$ weights. A Néron–Tate height formula for the point would also include the derivative factor of $E_{2025}$; equation (4) does not drop it from such a height formula.

There is an effective version along a genuine fixed split Artin direction. Choose a good split prime $\mathfrak l_0=(a_0)$, write $g_0=\operatorname{Fr}_{\mathfrak l_0}\in\Gamma$, and put $E=(n/(p+1)-1)\log p$. For all sufficiently large $E$, every exact primitive character satisfies $\chi(g_0)\ne1$. Indeed a primitive character is faithful on the cyclic quotient of order $p^n$. If $g_0$ maps to zero there then the nonzero algebraic integer $a_0^{p+1}-\bar a_0^{p+1}$ is divisible by $p^{n+1}$, forcing $p^{n+1}\le 2|a_0|^{p+1}$, which fails in this range. Uniformly for the same ideal $\mathfrak l_0$ and all sufficiently large $E$, the finite right-hand kernel in (4), with $\gamma$ replaced by $g_0$, has the lower estimate
$$
       \mathbb E_{\nu_A}\,|\chi(g_0)-1|^{-2j}
                   \ \gg_{\mathfrak l_0,j}\ E^{2j-1}.               \tag{5}
$$
For the actual canonical inverse relative to $\gamma$ this estimate applies when $\gamma=g_0$ generates $\Gamma$; for any original generator the qualitative (4) already holds.

To verify (5), take $M=\lfloor c_{\mathfrak l_0,j}E\rfloor$ with sufficiently small fixed positive $c_{\mathfrak l_0,j}$. The polynomial
$$
             K_{M,j}(z)=\left|\sum_{a=0}^{M-1}z^a\right|^{2j}
$$
has maximum absolute Fourier exponent $j(M-1)$ and coefficient sum $M^{2j}$. It is pointwise bounded above by $4^j|z-1|^{-2j}$. The ideal generators for its monomials have absolute value at most $|a_0|^{jM}$. By the uniform primitive moment error for these monomials, the difference between its exact $\nu_A$-average and its full Poisson integral is $O(M^{2j}e^{-E/2})$. The fixed Poisson density is bounded below on the circle. On an arc $|\arg z|\le 1/M$, $|\sum_{a<M}z^a|\gg M$. The integral is thus $\gg_{\mathfrak l_0,j} M^{2j-1}$, proving (5). The proof does not assume that one chosen prime ideal generates the wild group at every $p$. [The uniform error for actual ideal tests](../notes/2026-12-11-separation-of-the-two-primitive-central-value-distributions-in-every-sufficiently-deep-wild-layer.md)

An augmentation zero of higher order gives an integral inverse in the signed Mordell–Weil lattice. It gives no polynomial identity in a finite set of group elements. In fact, for each retained $p$ and each $j$, multiplying or dividing the nonzero $\Theta_p$ by $(\gamma-1)^j$ preserves transcendence over $\mathcal F_p$. Likewise (4) is compatible with an unbounded sequence of integral points in that lattice. To use the divergent norm to rule out integrality requires an independent uniform estimate for the actual integral inverse in these precise primitive weights, or a separate law producing an algebraic relation from its integrality. Neither follows from density of auxiliary Frobenius directions alone. [The exact global Mordell–Weil denominator](../notes/2026-12-11-canonical-integral-differences-in-the-full-odd-ring-class-point-lattice-and-their-first-unbounded-denominator.md)
