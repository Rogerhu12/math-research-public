# R3103 — Every inverse-weight value of the genuine ordinary point quotient is transcendental and both normalized rows are linearly independent

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-every-inverse-weight-value-of-the-genuine-ordinary-point-quotient-is-transcendental-and-both-normalized-rows-are-linearly-independent.md)。以下保留全部证明正文。

# Every inverse-weight value of the genuine ordinary point quotient is transcendental and both normalized rows are linearly independent

Use $K=\mathbf Q(\sqrt{-3})$, $A=E_{225}$, $B=E_{2025}$ and $C=E_{25}$, and let $p$ be a sufficiently large split study prime on the fixed strong ray of [the inverse-weight nonvanishing theorem](../notes/2026-12-13-the-actual-ordinary-point-quotient-is-nonzero-at-every-inverse-weight-wild-character-by-a-holomorphic-rank-one-cm-point.md). Fix the common Igusa normalization for the bounded Artin and Eisenstein rows $J_B,J_C$. Write $\gamma=1+p$ and $z_\chi=\gamma^{-1}\chi(\gamma)-1$ for the inverse-weight translate of a finite wild character. We include the trivial character.

In a fixed embedding into $\mathbf C_p$, all of the following numbers are linearly independent over $\overline{\mathbf Q}$:
$$
          \{\,J_B(z_\chi,0),\ J_C(z_\chi,0)
                             \;:\;\chi\text{ finite wild}\,\}.           \tag{1}
$$
In particular $J_B(z_\chi,0)/J_C(z_\chi,0)$ is transcendental at every such point. The actual native point quotient $\Theta_\iota$, in the matching real-origin and reciprocity normalization, is transcendental at every corresponding inverse-weight point. As a bounded series it is transcendental over $\overline{\mathbf Q}(T)$.

## Simultaneously choosing one genuine geometric level

Take any finite list of distinct $\chi$. Choose one $\nu$ of conductor $p^a$ with $a\ge4$ larger than all the conductor exponents on the list. By [the integral reference identity](../notes/2026-12-13-the-unit-eisenstein-factor-removes-the-entire-opposite-weight-and-gives-the-same-valuation-for-every-primitive-cm-point-logarithm.md), inserting this same opposite character in (1) multiplies *every entry of both rows* by the same nonzero scalar $J_C(0,\nu(\gamma)-1)/J_C(0,0)$. The scalar need not be algebraic for this step. It suffices to prove independence with this opposite character inserted.

At each entry one then has an actual algebraic linear combination of abelian logarithms of CM points, in the modular differential with first Fourier coefficient one. Indeed after conjugating the ideal, the form before taking the modular primitive has numerator
$$
       \xi_{B,\chi}((\beta))
                 =\Omega^{-1}((\beta))\,\beta\,
                            \omega_p(\bar\beta)\chi(\bar\beta)\nu(\beta).
$$
For $C$ delete the finite cubic factor. Both primes over $p$ are ramified, so division of the Fourier coefficients by their indices is the exact cusp-normalized point primitive. The degree corrections at the old isogenies are $c_r\langle d_r\rangle^{1/2}(\chi\nu)(d_r)^{-1/2}$, all algebraic. The resulting Igusa weight has only its finite marking character. Hence there is no power of a transcendental Igusa differential in this identification. The proof using the CM abelian quotient and the cusp is [the actual inverse-weight logarithm formula](../notes/2026-12-13-one-negative-ideal-weight-gives-actual-cm-point-logarithms-on-primitive-weight-two-quotients-and-a-depth-independent-two-digit-test.md).

## Distinct character spaces on one CM elliptic curve

Write $\psi_B((\beta))=\epsilon_B(\beta)\beta$, so that $\epsilon_C=\epsilon_B\Omega^{-1}$. The geometric orbit characters are respectively $\epsilon_B(\beta)\omega_p(\beta)(\chi\nu)(\beta)$ and $\epsilon_C(\beta)\omega_p(\beta)(\chi\nu)(\beta)$. The holomorphic $(1,0)$ Hecke characters after the orbit projection are therefore
$$
 \begin{aligned}
   \Phi_{B,\chi}((\beta))
     &=\Omega^{-1}((\beta))\,\epsilon_B(\beta)^{-1}\,
                  \beta\,\omega_p(\bar\beta/\beta)\chi(\bar\beta/\beta),\\
   \Phi_{C,\chi}((\beta))
     &=\Omega((\beta))\,\epsilon_B(\beta)^{-1}\,
                  \beta\,\omega_p(\bar\beta/\beta)\chi(\bar\beta/\beta).
 \end{aligned}
$$
Within one row these differ by the corresponding nontrivial wild angular character whenever the labels differ. Between rows the ratio has nontrivial cubic part and a possibly trivial $p$-power part, so equality is impossible. The $(0,1)$ companion is the ideal conjugate of $\psi_C\nu_{\rm ac}$ in both rows, and its central value is nonzero for these depths. Its Mordell–Weil component has rank zero. The same sign and large-order proof from the inverse-weight nonvanishing theorem works for the reference row, or one can use the integral unit $J_C$. In particular all the point-logarithm readings being considered are nonzero and lie in their specified holomorphic components.

For clarity, fix one old elliptic curve $E_0/K$ with CM by $\mathcal O_K$ and Grossencharacter $\psi_0$ of the same infinity type. Every type $(1,0)$ character $\Phi$ displayed above is $\psi_0$ times a finite character. Over a finite abelian extension of $K$ the associated CM factors split up to isogeny into powers of $E_0$. Resolve a modular eigenprojection under these isogenies and pull back its algebraic differential. The corresponding scalar logarithm, including any algebraic old linear combination, is the image under the elliptic logarithm of a vector in
$$
                 E_0(\overline K)\otimes_{\mathcal O_K}
                                  \overline{\mathbf Q},                 \tag{2}
$$
using the holomorphic embedding for the tensor product. This vector is in the eigenspace for the finite twisting character $\Phi/\psi_0$, up to simultaneous inversion. One way to check the character is to write the projected factor as the finite-character twist of $E_0$, trivialize that twist over its character field, and apply Galois to the trivializing isogeny. Descent of its rational vector then gives exactly the twisting character or its inverse, according to the common choice of isogeny direction. The same argument in the modular coefficient-field eigenline gives a scalar extension of that space. Scaling the eigenform differential or the isogeny by an algebraic constant preserves the eigenspace. This construction uses the algebraic Galois action on the first tensor factor of (2); it does not extend an automorphism of $\overline{\mathbf Q}$ continuously to all the logarithm values in $\mathbf C_p$.

The scalar readings with level $\nu$ thus come from nonzero vectors in pairwise distinct finite-character eigenspaces of (2). Those vectors are linearly independent over $\overline{\mathbf Q}$. The elliptic logarithm on (2) is injective: for a finite-dimensional span, choose a basis of actual points modulo torsion over $K$. Their $p$-adic elliptic logarithms are linearly independent over $\overline{\mathbf Q}$ by the $p$-adic analytic subgroup theorem on a power of $E_0$, whose proper subgroups are cut out up to isogeny by CM linear equations. Equivalently a purported relation over $\overline{\mathbf Q}$ would give a proper algebraic subgroup containing a nonzero multiple of the point tuple. This proves independence for the common $\nu$ and hence (1).

## The native series

The original physical comparison with the one-variable ratio has a nonzero algebraic scalar for each fixed $p$. To see the algebraicity, specialize at any primitive finite character where the native numerator is nonzero. The ordinary horizontal Artin–Eisenstein ratio there is a ratio of algebraic modular values of the same weight, and the corresponding physical point scalar is algebraic by its construction on the finite CM point module. Their quotient gives the comparison constant. Choose the matching real origin as in [the full ordinary comparison](../notes/2026-12-13-the-original-ordinary-wild-derivative-is-the-weight-derivative-of-the-same-fixed-old-artin-cm-form-that-reads-the-tame-spectrum.md), so that no undetermined translation is inserted. The common old width factor has already canceled. Thus the transcendence of each ratio proves the assertion for $\Theta_\iota$ (after the stipulated coordinate inversion if necessary).

If a nonzero polynomial over $\overline{\mathbf Q}[T]$ annihilated that bounded analytic series, specialization at each algebraic $z_\chi$ would give a polynomial over $\overline{\mathbf Q}$ annihilating its value. In the inverse reciprocity convention use $(1+z_\chi)^{-1}-1$, also algebraic. Only finitely many such inputs could make all the polynomial coefficients vanish simultaneously. The infinitely many transcendental values just proved give a contradiction. Transcendence of the series and its inverse-weight values leaves its original transverse order at zero undetermined.
