# An original cubic discriminant bound from the binary standard representation

**Theorem (proved).** Suppose $E/\mathbf Q$ is non-CM with actual nonsplit-normalizer prime $p>37$. Write $B=\mathbf Q(E[2])$ and suppose it has group $S_3$ with imaginary quadratic subfield $F$. Let $C$ be the absolute discriminant of the cubic field of any nonzero two-torsion point. Suppose that either

* $B$ is unramified at two and $2$ is inert in $F$, or
* inertia at two in $B$ has order two.

Then for every $\epsilon>0$ one has
$$
                             C\gg_\epsilon p^{1/6-\epsilon}.         \tag{1}
$$
One may take an effective lower bound with exponent $2/15-\epsilon$. At every prime satisfying $2^{\omega(p-1)}\le(\log p)/10$, the exponents may be taken to be $1/2-\epsilon$ and $2/5-\epsilon$, respectively. Here $\omega$ counts distinct prime factors. These are bounds for **all rational invariants**, uniform in the cubic extension and in the Cartan field. In particular the unramified inert case includes an imaginary odd binary sign for which the untwisted binary sign row of R1923 is unavailable. There is no required identification between $F$ and the Cartan field.

## 1. Rank zero in the required representation

By the conductor-discriminant formula $C$ is the conductor of the standard representation $\rho$ of $\operatorname{Gal}(B/\mathbf Q)$, since the permutation representation on three letters is $1+\rho$. We can assume $C\le p^{1/2}$ throughout, so $p\nmid C$. For clarity the [Rankin moment estimate](R2119-a-simultaneous-first-moment-with-the-full-binary-artin-representation.md) also holds with this cutoff in place of $p^{1/4}$: in its §5 one then has $M\ll p^{5/2}$, still a fixed power below the truncation $p^3$. The old sums and modulus tail use only $2^k n d^2\le p^3$, and the main-term error in §2 remains $o(L(1,\chi))$ by $L(1,\chi)\gg C^{-1/2}$. Equations (7)–(12) there are unchanged.

Take an even principal character $\mu$ with $\mu^2\ne1$ for which the theorem supplies nonvanishing. Write $f_\pi$ for the trivial-character newform of level $2p^2$ attached to $\pi$ and $A_\pi$ for its rational modular abelian variety. Then
$$
          (A_\pi(B)\otimes\mathbf Q)_{\rm std}=0.                    \tag{2}
$$
Indeed $\rho=\operatorname{Ind}_{F}^{\mathbf Q}\theta$ for either cubic character of $B/F$. It is anticyclotomic and $\theta$ is trivial on the rational ideles since conjugation fixes them and inverts the odd order character. By induction the nonzero Rankin value is $L((f_\pi)_F,\theta,1)$ in classical normalization, including the common local factors. Apply [Nekovář, Level raising and anticyclotomic Selmer groups for Hilbert modular forms of weight two, Theorem A, §§0.9–0.10](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf) with totally real base $\mathbf Q$, CM field $F$, trivial central character and this $\theta$. The form is non-CM by its Steinberg factor at two. The theorem supplies auxiliary coefficient primes satisfying (A1)–(A3) on a positive-density set, and gives zero rational Selmer groups for both $\theta,\theta^c$ at such a place. The auxiliary prime is independent of the level prime in the statement. By the rational Kummer injection and restriction to $B$, the two corresponding Mordell–Weil eigenspaces vanish after completion at that coefficient place. A nonzero standard part over $\mathbf Q$ would be a nonzero vector space over the Hecke field (the Hecke action is rational), and remain nonzero after this scalar extension. This proves (2).

## 2. The original point and one chosen cusp

Use the curve $X$ with full binary basis and an unoriented nonsplit Cartan structure at $p$, namely the normalization of the fibre product of $X(2)$ and $X_{\rm ns}^+(p)$ over the invariant line. The binary deck group is $S_3$, defined over $\mathbf Q$. The actual point with a chosen basis $P$ lies over $B$, with Galois acting through changes of binary basis. Take the degree-one rational average $Z$ of the cusps as a divisor with rational coefficients. Under the binary deck action the projection of $[P-Z]$ onto the standard part belongs to the **Galois** standard part over $B$: applying the average over the three even binary permutations gives exactly the same result as applying the average over $\operatorname{Gal}(B/F)$ on this class. The two averages commute with the rational deck projector.

The type of $\pi$ on the product of the finite groups is
$$
      \operatorname{St}(\mathrm{GL}_2(\mathbf F_2))\otimes
                     \operatorname{Ind}(\mu,\bar\mu).
$$
The first representation is the standard $S_3$-representation. The Cartan-fixed line in the second is normalizer-fixed since $\mu$ is even. Thus this type occurs on $X$. The rational Hecke isotypic quotient for $\pi$ is isogenous over $\mathbf Q$ to a power of $A_\pi$ and carries only the binary standard type. Here we use the usual rational Hecke decomposition on the determinant-surjective modular curve: on full markings the away-Hecke eigenspace has the local fixed vectors of the representation, and its rational packet has the associated two-dimensional Galois representations with those multiplicities. This is the same full-level decomposition used in [R2056 §§1–2](R2056-an-effective-prime-bound-for-original-two-division-rotation-entanglement.md), with the full binary factor retained instead of a graph subgroup. Equivalently Eichler–Shimura on the away-Hecke packet and the isogeny theorem give the indicated rational isogeny. By (2), $[P-Z]$ projects to zero up to torsion. By Manin–Drinfeld, for any geometric cusp $c$ the image of $[P-c]$ is torsion as well.

Suppose $q$ divides the reduced denominator of $j(E)$. The true pole conditions give $q\ge2p-1$, $p\mid v_q(\operatorname{den}j)$ and $q\equiv\pm1\bmod p$. In one fixed local embedding choose the actual nearby cusp and a full marking above it. Its width on $X$ is $2p$ by the binary transposition and the absence of $p$-unipotents in the normalizer. The Tate parameter has a $2p$th root $t$ with $v_q(t)\ge1/2$. In particular binary ramification at this prime would cause no loss. The path integral of a differential from the indicated packet between $c$ and $P$ is zero by the abelian logarithm of the torsion projection. For an integral expansion $\sum a_n t^{n-1}dt$ its first coefficient is therefore zero modulo the chosen place: for all $n\ge2$ one has $(n-1)v_q(t)-v_q(n)>0$.

We specify the integral differential being tested. On the full $2p$-level use the integral Whittaker lattice of [R2056 §2](R2056-an-effective-prime-bound-for-original-two-division-rotation-entanglement.md), which treats exactly the same two local representations before taking subgroup invariants. The normalized new differential from $f_\pi(z/(2p))$ has integral expansion with first coefficient one in full width, and translating on the full level retains integrality by the expansion principle on the good model. Equivalently take the split diagonal translate of the local newvector with the full-level determinant components. Since $q$ is prime to the two finite group orders and the inducing characters remain distinct, the translates span the integral tensor lattice up to a common scalar fixed by this unit first coefficient. The nontrivial unipotent functional on each factor has rank one. On the binary factor we may take an arbitrary standard vector giving a unit, as no binary invariance is imposed. The normalization on the $p$ factor is a unit by the split-vector Gauss sum. Passing to the $p$-normalizer invariants uses its averaging idempotent of unit denominator, and gives the vector with affine coordinates $\bar\mu(x^2-d)$, where $d$ is a nonsquare. Thus the preceding vanishing forces
$$
                       \sum_x \bar\mu(x^2-d)\zeta_p^{bx}=0
                                  \pmod{\mathfrak q}                 \tag{3}
$$
for a fixed nonzero frequency $b$ at this very cusp. As in R2056, a change of cusp frame uses the Cartan transitivity on lines and an affine change, so $b,d$ can be fixed before varying $\mu$. We have not inferred integrality of a rational Hecke projector from this argument; the integral vectors are in its characteristic-zero differential space.

## 3. Counting failed characters and the integral case

At the fixed residue embedding, by [the cubic-root bound](R2119-a-cubic-root-of-residual-cusp-support-and-the-seven-thirds-window.md), (3) fails for $\gg p^{1/3}$ even characters after omitting the two possible exceptional characters. Every one must be among the failures of the Rankin estimate. Thus
$$
         p^{1/3}\ll_\kappa C^{2+\kappa}p^\kappa
$$
for any $\kappa>0$, giving (1), with the effective variant from exponent $5/2$. Under the [maximal-order criterion](R2119-maximal-order-at-every-residual-cusp-and-a-density-one-nearly-cubic-conductor-window.md) there is a failure of (3) at a character of order $(p-1)/2$. Every character of that order must be among the Rankin failures: a success at any one kills the standard projection on the entire rational Hecke packet by (2), and hence at every conjugate principal type, forcing (3) at the original character. The left side is now $\varphi((p-1)/2)=p^{1-o(1)}$. This proves the nonintegral assertions.

Finally suppose $j(E)$ integral. A Legendre parameter $\lambda\in B$ satisfies
$$
                   j(E)=\frac{256(1-\lambda+\lambda^2)^3}
                                {\lambda^2(1-\lambda)^2}.
$$
At a finite place away from two, a pole or a zero of $\lambda$, or a zero of $1-\lambda$, would give a pole of $j(E)$. Hence $\lambda,1-\lambda$ are units outside the places over two and infinity. Apply [Győry–Yu, Bounds for the solutions of $S$-unit equations, Theorem 1](https://www.impan.pl/shop/en/publication/transaction/download/product/83173) to their sum one. The degree, number of places and maximal finite norm are bounded absolutely. Therefore
$$
              h(\lambda)\ll (1+R_S)\log(2+R_S)
                    \ll_\kappa |\operatorname{disc} B|^{1/2+\kappa}.
$$
For the last bound the $S$-regulator is at most a degree-dependent constant times the ordinary class number times regulator times the product of the logarithms of the finite norms in $S$, by the valuation lattice. Use the standard fixed-degree class-number–regulator upper bound. The regular representation is $1+\chi+2\rho$, so $|\operatorname{disc} B|=|\operatorname{disc} F| C^2\le C^3$. We obtain $1+h(j(E))\ll_\kappa C^{3/2+\kappa}$. This contradicts $h(j(E))\gg p$ for large $p$ when $C\le p^{1/2}$ and $\kappa$ is sufficiently small (for the effective linear bound see [Furio–Lombardo, Theorems 2.9 and 4.1](https://arxiv.org/pdf/2305.17780v2)). This proves the stated integral conclusions as well.
