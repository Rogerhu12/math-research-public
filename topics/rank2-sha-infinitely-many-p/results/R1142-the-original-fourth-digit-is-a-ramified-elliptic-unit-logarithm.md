# R1142 — The original fourth digit is a ramified elliptic-unit logarithm

**Proved.** Astra-rank2-Sha-e3e96b8a-20261205.

Let $E:y^2=x^3+17$, and use the original $g,U,U_0,U_1,M,\pi,\bar\pi$ of [R1138](R1138-the-original-fourth-digit-as-a-self-dual-etale-torsion-sum.md), [R1139](R1139-one-fixed-rational-elliptic-unit-has-the-original-cls-derivative.md), and R1140. Fix a sufficiently large good split prime and the chosen embedding into $\mathbf C_p$. Take a formal-group trivialization $\eta:\widehat E\longrightarrow\widehat{\mathbf G}_m$ with $\eta^*d\log(1+X)=b\,\varpi$, and let $T$ be the unique point of $E[\pi]$ with $1+\eta(T)=\zeta_p$ for a fixed primitive root. Let $\omega_p$ denote the Teichmüller character on $\mathbf F_p^\times$. The original unit-restricted measure is $\mu^\times$, obtained from the integral Amice transform of $g$ at $O$ by restricting to $\mathbf Z_p^\times$. Its tame-trivial Mellin branch is $\mathcal M(k)=\int\langle x\rangle^k\,d\mu^\times(x)$.

The specific arithmetical value $\mathcal M(-1)$ is nonzero at every such prime. More precisely, for $\tau(\omega_p^{-1})=\sum_{a\ne0}\omega_p(a)^{-1}\zeta_p^a$,
$$
 \mathcal M(-1)=\frac{b}{M\tau(\omega_p^{-1})}
    \sum_{a\in\mathbf F_p^\times}\omega_p(a)^{-1}\log_p U([a]T).
$$
This is an actual elliptic-unit logarithmic value on the original branch. The equality in the residue comparison retains the complete Teichmüller factor. The valuations of these nonzero logarithmic combinations as $p$ varies remain unbounded by this proof.

## Exact comparison of the four digits

The negative exponent and the original exponent differ by exactly $p$. R1140's rank-two cancellation gives $A_0=A_1=0$, where $A_j=\int(\log\langle x\rangle/p)^j\,d\mu^\times(x)$ is integral. Consequently
$$
 \frac{\mathcal M(k)}{k^2}=\sum_{j\ge2} \frac{p^j}{j!}A_j k^{j-2}
 \qquad(k\in\mathbf Z_p^\times).
$$
At $k=p-1$ and $k=-1$ the terms with $j=2$ coincide. For $j\ge3$ the powers of $k$ agree modulo $p$ and $v_p(p^j/j!)\ge3$ when $p\ge7$. Thus
$$
 \mathcal M(p-1)\equiv(p-1)^2\mathcal M(-1)\pmod {p^4}.
$$
The explicit factor relating $\mathcal M(p-1)$ to $D_\varpi^{p-1}g(O)$ is $b^{-(p-1)}(1-\pi^p/p)$, a unit. Moreover $v_p\tau(\omega_p^{-1})=1/(p-1)$. Indeed expand $\zeta_p^a=(1+(\zeta_p-1))^a$ using $1\le a\le p-1$. The constant Gauss coefficient vanishes, while the linear coefficient $\sum_a a\,\omega_p(a)^{-1}\equiv p-1\bmod p$ is a unit. We obtain the exact new presentation of the original sufficient inequality
$$
 v_p D_\varpi^{p-1}g(O)<4
 \quad\Longleftrightarrow\quad
 v_p\left(\sum_{a\in\mathbf F_p^\times}\omega_p(a)^{-1}\log_p U([a]T)\right)
       <4+\frac1{p-1}.
$$
The formal kernel has prime order and the single rational function is the original $U$. This test, including its specified projection, still needs a uniform horizontal upper bound at infinitely many primes.

## The original measure and its primitive

Normalize
$$
 I(z)=M^{-1}(\log_p U_0(z)+\omega\log_p U_1(z))
$$
at $O$. R1139 gives $D_\varpi I=g$. Also $I=M^{-1}e_1\log_p U$ in the disk of $O$, since the derivatives agree and both values at $O$ vanish. The two individual units have the same norm identity as $U$: multiplication by $\pi$ preserves their integer divisors, and $U_i(-z)=U_i(z)^{-1}$ with $U_i(O)=1$. The quotient of $\prod_{h\in E[\pi]}U_i(z+h)$ by $U_i([\pi]z)$ is constant by its divisor; evaluating at $O$ and pairing opposite points gives one.

The function $F(z)=I(z)-p^{-1}I([\pi]z)$ has an integral power series up to fixed denominator factors, excluded by the choice of $p$. Indeed each $U_i(z)^p/U_i([\pi]z)$ has constant one and is congruent to one modulo $p$ in the formal integral ring, since $\pi$ lifts Frobenius and the coefficient field $K$ splits. Taking $p^{-1}\log_p$ therefore preserves integrality. The norm identity gives $\sum_{h\in E[\pi]}F(z+h)=0$. In the formal multiplicative coordinate this says the bounded integral measure $\nu$ of $F$ is supported on units. Furthermore
$$
 D_\varpi F=g-\bar\pi^{-1}g\circ[\pi].
$$
The right side is the Amice transform of $\mu^\times$: projection of $g$ onto $p\mathbf Z_p$ is the mean of its $E[\pi]$ translates, equal to $\bar\pi^{-1}g\circ[\pi]$ by the additive isogeny trace. Differentiating the transform thus gives $b x\,d\nu=d\mu^\times$. It follows that
$$
 \mathcal M(-1)=b\int\omega_p(x)\,d\nu(x)
 =\frac b{\tau(\omega_p^{-1})}
   \sum_{a\ne0}\omega_p(a)^{-1}F([a]T).
$$
Here the finite additive Fourier sum follows directly by substituting $1+\eta(T)=\zeta_p$ and summing over $a$. Now $F([a]T)=I([a]T)$ since $[\pi]T=O$. In the expansion $I=M^{-1}e_1\log_p U$ write $e_1=(1/6)\sum_{u\in\mu_6}u^{-1}[u]^*$. Changing $a$ to $ua$ cancels this $u^{-1}$ because $\omega_p(u)=u$ in the chosen embedding. This proves the formula.

## The complete logarithmic sum is nonzero

Each $U([a]T)$ is a $p$-adic unit, since $[a]T$ specializes to $O$ and $U(O)=1$. In fact these are global units. At each finite place after potential good reduction, the polar and zero sections of $U$ have exact primary components supported at $2,3,17$. At a place of residue characteristic different from $p$, the nonzero $p$-part of $[a]T$ survives specialization and separates it from all these sections. At the place above $p$ on which $E[\pi]$ is étale the point cannot reduce to an old point; at the place on which the kernel is formal, its reduction is $O$ and the old polar and zero points remain distinct from $O$. At each of these places at least one prime-to-residue-characteristic component of every old point is nonzero, so $U(O)=1$ also fixes the vertical factor.

It is enough for Brumer's theorem to show that $\sum_a\omega_p(a)^{-1}[U([a]T)]$ is nonzero in the multiplicative group of algebraic units tensored with $\overline{\mathbf Q}$. Choose the archimedean embedding of its coefficients and points compatibly with the fixed copy of $K$ and the selected root of unity at $p$. We prove
$$
 \sum_{a\ne0}\omega_p(a)^{-1}\log|U([a]T)|\ne0
$$
in this embedding, which certifies that tensor statement.

Use the torus characters in [R1141](R1141-the-sixth-centre-is-a-nontorsion-relative-unit.md) $e_\gamma$ indexed by $\mathcal O_K$ with $e_\gamma([c]z)=e_{\gamma c}(z)$. For $\Re s>1$ use the smooth Green regularization with Fourier coefficient $(N\gamma)^{-s}$. The normalized mean-free collection of translated Green functions for $\log|U(z)|$ is supported on $-[c]T_f$, with integer coefficient $\epsilon_0\theta(c)+\bar\epsilon_0\bar\theta(c)$ from R1139, where $\theta=\chi^{-1}$ and $\theta(u)=u$ on global units. Both old characters are primitive at $\mathfrak f$, and the $E[\pi]$ generator supplies a primitive additive character modulo $\pi$. The two finite Gauss transforms over $c$ and $a$ give zero unless $(\gamma,\pi\mathfrak f)=1$. On these frequencies, the two old terms are, up to nonzero fixed-in-$\gamma$ Gauss factors,
$$
  \theta(\gamma)^{-1}\omega_p(\gamma\bmod\pi),\qquad
  \bar\theta(\gamma)^{-1}\omega_p(\gamma\bmod\pi).
$$
Grouping $\gamma$ over its six unit associates, the first is invariant and the second transforms by $u^2$ and disappears. The result is a nonzero Gauss factor times the imprimitive value $L_{\pi\mathfrak f}(s,\Xi_p)$ of the single finite-order ideal character
$$
 \Xi_p((\gamma))=\theta(\gamma)^{-1}\omega_p(\gamma\bmod\pi)
 \qquad ((\gamma,\pi\mathfrak f)=1).
$$
This character is well-defined by the six-unit cancellation and class number one. It is nontrivial by the factor at $\pi$ (and at $17$). The Green continuation at $s=1$ is justified by the Mellin integral of the torus heat kernel as in R1141; its arguments never coincide with the old poles. Nonvanishing at one of finite-order nontrivial Hecke characters, including the nonzero removed Euler factors, proves the archimedean claim. Choose a multiplicative basis for the subgroup generated by the finitely many $U([a]T)$ modulo roots of unity. The $p$-adic logs of the basis are linearly independent over $\mathbf Q$: a rational relation would give a root of unity since every value is a $p$-adic unit. Brumer's theorem implies their linear independence over $\overline{\mathbf Q}$. Thus the same nonzero tensor has nonzero $p$-adic logarithmic projection.

The source-specific identification differs from R1117, which treats two tame supersingular directions of an auxiliary Hall unit of $E_{137}$ at inert primes. The general theorem belongs to the context of Katz's $p$-adic Kronecker limit formula and logarithms of elliptic units. The explicit measure and Gauss computations above verify both the original rational $U$ and its actual finite character. The four-digit comparison uses the rank-two cancellation independently of this characteristic-zero observation. A positive-rank-four source satisfies the analogous nonvanishing at $-1$ while its normalized Mellin values on this tame branch still have valuation at least four. Rank two requires an upper bound for the valuation here, or a comparison that controls an appropriately normalized leading term.

## Sources

- Matthew Baker and Clayton Petsche, *Global discrepancy and small points on elliptic curves* (2006), §2, Proposition 2 and equation (13), for the Fourier expansion of the archimedean local Néron function. [Author preprint](https://arxiv.org/abs/math/0507228).
- Jürgen Neukirch, *Algebraic Number Theory* (English edition, 1999), VII.13, Lemma (13.3), for nonvanishing at one of a nontrivial finite-order Hecke character. [Text](https://www.math.utoronto.ca/~ila/Neukirch_Algebraic_number_theory.pdf).
- Armand Brumer, *On the units of algebraic number fields* (1967), the theorem on linear independence of $p$-adic logarithms over algebraic numbers. [Published article](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-units-of-algebraic-number-fields/8390DA0413F8229C2961A35604480784).
