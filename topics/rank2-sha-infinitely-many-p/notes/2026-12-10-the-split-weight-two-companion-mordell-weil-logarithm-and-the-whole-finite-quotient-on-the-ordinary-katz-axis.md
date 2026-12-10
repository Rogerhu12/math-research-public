# The split weight-two companion, its Mordell--Weil logarithm and the whole finite quotient on the ordinary Katz axis

Let $W=E_{225}$ or $E_{5625}$, and let $p\equiv1\bmod360$ be sufficiently large, with $a_p(W)\ne1$. Write $(p)=\mathfrak p\bar{\mathfrak p}$ in $K=\mathbf Q(\sqrt{-3})$, taking the CM character $\psi$ to have its formal Tate direction at $\mathfrak p$. Set $T^c=\mathbf Z_p(\psi^c)$, $\theta=[\overline{\psi^c/\psi}]$ and $\rho=\langle\psi^c/\psi\rangle$ in the arithmetic marking. Let $\eta=\psi\theta$. The [two-sign theorem](2026-12-10-the-two-signs-and-local-lines-of-the-conjugate-residual-weight-two-companion.md) gives analytic and algebraic rank one over the Hecke field for its theta newform, and a finite usual Tate--Shafarevich group. Let $B$ be its marked Bloch--Kato group over $\mathbf Q$, with $\mathbf Z_p$ coefficients, and put $d=\operatorname{length}(B/B_{\rm div})$.

Use the anticyclotomic Coleman isomorphism of Agboola--Howard with coefficient $T^c$ and localization at $\mathfrak p$. In their notation this is the $q=\mathfrak p^*$ case of Proposition 2.3.4 with the names of the two Tate ideals exchanged: the original $T^c$ is the weight-zero unramified Tate direction at our localization place. Write $\mathcal K_W$ for the resulting ordinary Katz measure on $\Gamma=\operatorname{Gal}(D_\infty/K)$ with the primitive old character and the smoothing $(11)$ divided out. The latter is a unit on this branch, as $(11)$ is rational and $\psi((11))=-11$. The sign-positive original curve uses precisely this nonzero measure by Corollary 2.1.5 of that paper.

Specialization at $\gamma\mapsto \rho(\gamma)$, with the inverse regular action on the coefficient of the Iwasawa complex, replaces $T^c$ by $T'=\mathbf Z_p(\eta)$, since $\psi^c/\rho=\eta$. Let $P$ generate the rank-one compact group $H^1_f(K,T')$ over $\mathbf Z_p$. Its image under Shapiro is the marked Mordell--Weil line; any generator can be used. Define
$$
  t=\operatorname{length}_{\mathbf Z_p}
       H^1_f(K_{\mathfrak p},T')/\mathbf Z_p\,\operatorname{loc}_{\mathfrak p}P .
$$
This is the index of the actual local Kummer class. In a formal logarithm formula the primitive local finite lattice, including its tame character, must be used as denominator. Then
$$
              0\ne\mathcal K_W(\rho),\qquad
                v_p(\mathcal K_W(\rho))=d+2t.                       \tag{1}
$$
This identity holds for the complete finite quotient at the specified coefficient place, not only its residual rank. If $W=E_{5625}$, both $d$ and $t$ are zero. In particular this supplies an actual primitive arithmetic reference on the same ordinary argument. The formula for each curve uses its own integral Coleman isomorphism, so it does not require that five be a local cube. Under the optional additional splitting in $K(\sqrt[3]5)$ the two original local curves are isomorphic by a unit change of differential and the two local bases can also be compared directly.

## The exchanged finite and singular directions

The finite character $\theta$ has nontrivial tame inertia at each prime over $p$. At $\mathfrak p$ the line $T'$ has Hodge weight of the formal Tate direction; at $\bar{\mathfrak p}$ it has Hodge weight of the étale direction. Each local $H^1(T')$ has rank one. The vanishing of the local residual invariants and of the Tate-dual invariants follows from the nonanomalous hypothesis and the residue swap. Hence these groups are free, and the local finite submodules are saturated. After restriction to the tame extension killing $\theta$, de Rham duality for the original good ordinary CM curve gives
$$
 H_f^1(K_{\mathfrak p},T')=H^1(K_{\mathfrak p},T'),\qquad
 H_f^1(K_{\bar{\mathfrak p}},T')=0 .
$$
The dual line $T''=(T')^*(1)=\mathbf Z_p(\eta^c)$ has the other finite place. These statements apply integrally by saturation; the fixed old places have zero local cohomology because their residual inertia is nontrivial.

Shapiro and the integral Kummer sequence identify $H_f^1(K,T')$ with the rank-one compact Mordell--Weil lattice of the marked coefficient place of the modular abelian variety $A_\eta$. There is no Tate module of its finite Tate--Shafarevich group. Absolute irreducibility of the residual representation makes the induced integral lattice homothetic to the marked abelian-variety lattice, and homothetic transport carries both its global and its local integral subgroups together. In particular this statement also fixes the lattice used to measure $t$.

Both this line and the dual line have nonzero localization. For this last point choose a nontorsion $Q\in A_\eta(\mathbf Q)$. Its multiples are Zariski dense: their closure is defined over $\mathbf Q$ and $A_\eta$ is simple over $\mathbf Q$. Take a nonzero algebraic eigendifferential at the marked Hecke embedding. If its pairing with the formal logarithm of $Q$ were zero, the $p$-adic analytic subgroup theorem would place a nonzero multiple of $Q$ in a proper algebraic subgroup (apply it to that differential's Lie kernel). For dimension one the nonvanishing also follows from the formal logarithm. Thus the marked component of $Q$ has nonzero logarithm. Its only finite local summand after induction is the place $\mathfrak p$ just described. Conjugation supplies the dual assertion. As a result the two strict dual groups in rational coefficients are zero. [Fuchs--Pham, Theorem 2.2](https://arxiv.org/pdf/1502.00768). [Gross--Zagier and Kolyvagin for this marked companion](2026-12-10-the-two-signs-and-local-lines-of-the-conjugate-residual-weight-two-companion.md).

## Descent of the global elliptic unit and the two indices

Let $S$ consist of the old bad places, the two places over $p$ and infinity. Poitou--Tate gives $H^2(G_{K,S},T')[1/p]=0$ by the strict rational vanishing and the local dual invariant vanishing. The Euler characteristic then gives rational dimension one for $H^1(G_{K,S},T')$. It is torsion-free since the global residual invariants vanish; its finite submodule is saturated and already has rank one. Consequently
$$
               H^1(G_{K,S},T')=H^1_f(K,T')=\mathbf Z_p P .
$$

Let $z'$ be the actual two-variable CM Robert unit specialized to $T'$, equivalently the $\rho$-specialization of the original anticyclotomic unit for $T^c$. Both operations use the same finite character of the ray algebra: $\eta/\chi_{\rm cyc}=\theta/\psi^c$ reduces to $1/\bar\psi$. On the principal part specialization multiplies the finite-level twists as usual and commutes with corestriction. Choose the arithmetic smoothing $(11)$, which has value $132$ after removing the Tate normalization, so its local smoothing ideal is the unit ideal. The old ray degree is fixed and prime to $p$ for the primes under consideration. The primitive old inertia excludes any deleted Euler factor.

In this finite-character component Johnson-Leung--Kings Theorem 5.2 identifies the determinant lattices integrally. To check that $z'$ survives even though the complex central value is zero, localize the two-variable algebra at the kernel of this characteristic-zero arithmetic evaluation. The derived fiber has just one-dimensional $H^1$, by the preceding computations, and no other cohomology. A minimal free representative over the local ring therefore has one free generator in degree one. The morphism from the free smoothing line given by the elliptic unit is now a scalar map, with unit determinant by Theorem 5.2. It is an isomorphism there, hence has nonzero fiber. At the integral arithmetic evaluation the cone is rationally acyclic. Specializing the same integral determinant trivialization gives
$$
     \operatorname{length}\bigl(\mathbf Z_pP/\mathbf Z_p z'\bigr)
                 =\operatorname{length}H^2(G_{K,S},T').             \tag{2}
$$
This uses the perfect complex and derived base change, so it retains possible finite cohomology contributions to the specialization. [Johnson-Leung--Kings, Theorem 5.2, Corollary 5.3 and Lemma 6.1](https://arxiv.org/pdf/0804.2828#page=24).

The only nonzero local *singular* quotient for $T'$ is
$Q_{\bar{\mathfrak p}}=H^1(K_{\bar{\mathfrak p}},T')$. The map to it from global $H^1(T')$ vanishes, since the entire global group is finite in the Bloch--Kato sense. The integral Poitou--Tate sequence gives
$$
  0\longrightarrow Q_{\bar{\mathfrak p}}\longrightarrow
     \operatorname{Sel}_f(K,T''\otimes\mathbf Q_p/\mathbf Z_p)^\vee
       \longrightarrow H^2(G_{K,S},T')\longrightarrow 0 .
$$
The middle module is an extension of a free copy of $\mathbf Z_p$ by a finite torsion module of length $d$. Indeed conjugation exchanges the two Tate lines and Shapiro gives the full marked $B$; its finite quotient and divisible summand have the indicated lengths. On the free quotient the injection from $Q_{\bar{\mathfrak p}}$ is dual to localization of the primitive dual Mordell--Weil generator in $H^1_f(K_{\bar{\mathfrak p}},T'')$. Integral local Tate duality pairs this finite lattice perfectly with $Q_{\bar{\mathfrak p}}$, since neither local line has residual invariants. Conjugation of $K$ identifies that localization index with $t$; it carries the two integral Galois character lattices, not just their rationalizations. The injection into the middle module has nonzero projection to its free quotient and therefore misses its torsion. Thus
$$
          \operatorname{length}H^2(G_{K,S},T')=d+t .
$$
Writing $z'=aP$, equation (2) gives $v_p(a)=d+t$. Localization at $\mathfrak p$ introduces the second index $t$. This proves
$$
   \operatorname{length}\bigl(H^1(K_{\mathfrak p},T')/
             \mathbf Z_p\operatorname{loc}_{\mathfrak p}z'\bigr)=d+2t .
                                                                    \tag{3}
$$

## The original ordinary measure

Agboola--Howard's Proposition 2.3.4, over the anticyclotomic extension $F=D_\infty$, sends the original local Robert unit to the Katz power series, with precisely its specified smoothing. Their $R_0$ is the ring of integers of the completed unramified coefficient extension. The integral version applies here since the original ray degree is prime to $p$ and we are on the conjugate place of their Tate line. Alternatively their fixed generator $(11)$ maps to a unit of the smoothing ideal. The proposition gives an isomorphism on this axis. Complex conjugation in their Remark 2.1.3 exchanges their two presentations. [Agboola--Howard, Theorem 2.2.1, Proposition 2.3.4 and Corollary 2.1.5](https://aif.centre-mersenne.org/item/10.5802/aif.2206.pdf#page=23).

Evaluation of the local cohomology module at $\rho$ identifies its integral fiber with $H^1(K_{\mathfrak p},T')$: the local residual $H^0,H^2$ vanish, and a minimal perfect representative has a single free generator in degree one. Consequently the evaluation of the Coleman isomorphism sends a primitive generator of that group to a unit. Extension of unramified coefficients preserves normalized valuation. Formula (3) now proves (1). This argument uses a specialization of the actual cohomological map at an infinite-order point, so it does not infer interpolation there from a formula restricted to finite-order characters.

On the rank-zero reference the original residual group vanishes. By the split local-line switch the companion residual group is one-dimensional and its finite quotient is zero. The relaxed global line must be the companion line, so this one-dimensional residual group has nonzero localization (the common strict group is contained in the zero original group). The primitive companion generator maps to that residual group, proving $t=0$ and the unit reference assertion.

On $C=E_{225}$ the same local switch shows $v_p(\mathcal K_C(\rho))\ge2$. If $t=0$, the original residual dimension is the companion residual dimension *minus* one, because its relaxed local image is the companion line. Therefore $\dim\mathrm{Sha}(C/\mathbf Q)[p]=\dim (B/B_{\rm div})[p]-2$. If $t>0$, the valuation bound follows directly from (1). In particular
$$
                 v_p(\mathcal K_C(\rho))=2
             \quad\Longrightarrow\quad \mathrm{Sha}(C/\mathbf Q)[p]=0.
$$
Indeed $t=0$ then gives $d=2$ and residual rank of the finite quotient exactly two, while $t=1$ gives $d=0$ and the original residual dimension two. A larger value in (1) need not distinguish vanishing from nonvanishing of the original central derivative.
