# R3884 — The entire original CM point quotient is the explicit regulator of a fixed rank-zero Kato line in a crossed diagonal family

**已证明（本文明确陈述的中间结论），主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-entire-original-cm-point-quotient-is-the-explicit-regulator-of-a-fixed-rank-zero-kato-line-in-a-crossed-diagonal-family.md)。以下保留全部证明正文。

# The entire original CM point quotient is the explicit regulator of a fixed rank-zero Kato line in a crossed diagonal family

Let $E=E_{225}$, $B=E_{2025}$, $C=E_{25}$, and work over $K=\mathbf Q(\sqrt{-3})$ in the fixed CM type. Write $\psi=\psi_E$, $d=\psi_C/\psi$, and $\eta=d^2$. These are the old cubic twist characters: $d=\xi_9$ and $\eta=\xi_3$ in [the cubic comparison](../notes/2026-12-14-one-tame-admissible-cm-triple-gives-both-the-original-polar-projection-and-the-native-generalised-kato-class.md). Thus $\eta^2=d$ and $\psi\eta=\psi_B$. The rank and signs of $E,C$ and the positive center of $C$ are given by [the fixed certificates](../notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md).

The study primes below lie on the strong old splitting ray of [the original quotient](../notes/2026-12-13-the-true-inverse-weight-cm-point-logarithms-measure-exactly-half-the-anticyclotomic-katz-lambda-invariant.md). In that note $Q$ is the true quotient of the two old periods at the same CM source. Write $K_E,K_C$ for the primitive anticyclotomic Katz measures, with the same period pair and the same arithmetic coordinate in both. Its identity and the earlier [ordinary point comparison](../notes/2026-12-11-the-ordinary-physical-first-derivative-detects-finiteness-in-both-directions-and-its-mixed-point-height-fixes-the-scale.md) give
$$
 Q(0)=0,\qquad Q(T)^2K_C(T)=cK_E(T),\qquad
 K_C\in\mathcal W[[T]]^\times,\qquad
 Q'(0)\ne0\ \Longleftrightarrow\ \#\Sha(E/\mathbf Q)[p^\infty]<\infty. \tag{1}
$$
Here $c\ne0$ is fixed, $\mathcal W$ denotes the complete coefficient integers after the common CM normalization, and sufficiently large $p$ are understood. Put $\iota T=(1+T)^{-1}-1$. The actual integral symmetric factor
$$
 H_C(T)=K_C(0)\left(\frac{K_C(T)K_C(\iota T)}{K_C(0)^2}\right)^{1/2}       \tag{2}
$$
uses the square root with constant one, unique and integral for odd $p$.

**Theorem.** There are two fixed dihedral weight-one forms and the original fixed weight-two form $f_B$ with the following property on a positive-density subset of the old ray. On reversing just the second weight-one ordinary refinement, take the antidiagonal slice $W_1=0,W_2=T$ in the actual two-variable generalised Kato construction. Its reciprocity-law image on this slice satisfies the unsquared identity
$$
 \mathscr L^\varphi(0,T)=d_p\,Q(T)H_C(T),\qquad d_p\ne0,                 \tag{3}
$$
with one scalar for the entire series. Its complete diagonal class on the formal neighborhood of $T=0$ is
$$
 \Delta(0,T)=F_p(T)z_{Y,p},\qquad F_p(T)=Q(T)u_p(T),\qquad u_p(0)\ne0,   \tag{4}
$$
where $z_{Y,p}$ is an ordinary Kato zeta element of a fixed rank-zero CM modular form. The coefficient representation in (4) is constant along the slice, so its derivative needs no choice of parallel transport. In particular $\Delta'(0)\ne0$ exactly in the finite case of (1). Formula (3) is an equality of bounded series after one constant normalization. The unit assertion in (4) is in the characteristic-zero completed local ring; it gives every order at the origin, without a claim that its constant has $p$-valuation zero. Neither nonzero multiplier is obtained by assuming that the original primary group is finite.

## A fixed external character compatible with the old splitting ray

Choose an odd split prime $\ell>5$ outside all old moduli and take anticyclotomic characters in the ring class $\mathbf Z_\ell$-extension, unramified off $\ell$. There exists a single fixed character $\theta$ of order $\ell^m>1$ for which
$$
 X=\psi\theta^2,\qquad Y=\psi_C\theta^{-2}
$$
have nonzero complex central values. In fact the split conductor preserves the global sign $+1$ of the two untwisted self-dual CM characters. The one-variable Greenberg--Rohrlich nonvanishing theorem applied to each excludes finitely many characters of this tower; squaring and inverse squaring permute each layer. This is the same one-variable input used in [Castella, Proposition 6.1.1 and its proof](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf). Once $\theta$ is chosen it is fixed for every study prime. The symbols $X,Y$ denote Hecke characters; their modular coefficient fields may have degree greater than one.

The original choice of finite inducing characters is $\theta,\eta\theta^{-1}$. The crossed choice used in (3) is
$$
       \lambda_0=\psi_B=\psi\eta,\qquad
       g=\theta,\qquad h=(\eta\theta^{-1})^c=\eta^{-1}\theta.
$$
Conjugating the finite inducing character leaves its classical theta series unchanged and exchanges its two ordinary $U_p$ roots. Each finite character is anticyclotomic and trivial on rational ideles. Both nebentypes are $\chi_K$, and their product with the weight-two nebentype is trivial. At the external prime only the two Artin levels can ramify. At old primes the first Artin character is unramified, so its induced rational level has no old square factor (the discriminant of $K$ contributes $3$ only once). Thus Castella's condition (T) holds. All four global signs are positive, and the class number is one.

Let $F$ be the fixed old ray field defining complete old splitting, enlarged by the old character fields if needed. Each nontrivial subextension of the $\theta$-field ramifies at $\ell$: the inertia groups at the two conjugate primes agree as subgroups of a cyclic anticyclotomic group, and their quotient is everywhere unramified over the class-number-one field. Thus the $\theta$-field has trivial intersection with $F$. Among rational primes splitting completely in $F$, the relative density with $\theta(\mathfrak p)\ne1$ is $1-\ell^{-m}$ by Chebotarev and inversion symmetry. Exclude finitely many primes dividing the fixed levels, coefficient torsion, or orders of the prime-to-study-level ray groups. At each remaining prime, $\eta(\mathfrak p)=1$ and both order-$\ell$-power root pairs are distinct modulo $p$. The weight-two form is good ordinary, with distinct unit and nonunit roots. This checks residual distinction for the same fixed classical forms on a positive-density set independently of (1).

## The four characters and the missing root

In the order of Castella's (1.2), the character list of the crossed triple is
$$
 (\lambda_0gh,\lambda_0g^ch^c,\lambda_0gh^c,\lambda_0g^ch)
                  =(X,Y,\psi_C,\psi).
$$
The ordinary and balanced conditions differ in the second slot. Use $u=1+p$ and put
$$
 1+S_1=u(1+T),\qquad 1+S_2=u(1+T)^{-1}.
$$
Then $W_1=u^{-1}[(1+S_1)(1+S_2)]^{1/2}-1=0$ and $W_2=[(1+S_1)/(1+S_2)]^{1/2}-1=T$. Identify the anticyclotomic groups before choosing their coordinate, taking the fourth Katz factor in the arithmetic direction of (1). A change of topological generator is applied to all series simultaneously. Castella's measures preceding Proposition 3.3.1 are the primitive Katz measures for each character's own prime-to-$p$ conductor, twisted by its inverse. This matches (1) with a common CM normalization. One may choose the same periods, embeddings and arithmetic reciprocity in both constructions. At finite-order anticyclotomic twists their infinity type is fixed; the common period normalization is thus independent of the finite character. Equality for primitive finite characters determines the bounded series. A constant change of the relative normalization in a quotient of two equal infinity types is allowed in $c$.

Proposition 3.3.1 gives, with a constant $w_p\ne0$ independent of both weights,
$$
 \mathscr L^\varphi(0,T)^2
      = w_p K_X(0)K_Y(0) K_C(\iota T)K_E(T).                         \tag{5}
$$
The variables of the first and second factors are both zero, while only the *third* factor is inverted. The two constants $K_X(0),K_Y(0)$ are nonzero by interpolation and the nonzero complex centers. The local Euler factors cannot be zero: the underlying weight-two Frobenius roots have complex absolute value $\sqrt p$ and the finite twists have absolute value one. Formula (1) now shows that the squared ratio of the two sides of (3) with $d_p$ omitted is the constant
$$
                   d_p^2=(w_p/c)K_X(0)K_Y(0)\ne0.                    \tag{6}
$$
Since $Q$ is a nonzero series, in the characteristic-zero fraction field a quotient with constant nonzero square is constant (for example, differentiate). Comparing any nonzero coefficient fixes the single sign. The factor $w_p$ may depend on the normalization of the Hida congruence ideal. The proof of (6) uses its nonvanishing, not an integral estimate uniform in $p$.

## The actual global class on the constant slice

Work first over the big ordinary coefficient ring $R$. By [Castella, Theorem A, Proposition 4.3.2, Theorem 5.1.1 and §5.2](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf), the balanced compact Selmer group has $R$-rank one and decomposes as four summands over $K$. The second, reversed summand has nonzero image under the big logarithm because the full two-variable $\mathscr L^\varphi$ is nonzero. The other three have rank zero. Each is contained in the first cohomology of a rank-one character module $M$. That cohomology is torsion-free over $R$: for every nonzero nonunit $f\in R$, one may choose an element of $G_K$ acting on the residual character by a scalar different from one (use the nontrivial ordinary inertia of the weight-two CM line). It acts on $M/fM$ by a scalar differing from one by a unit. Hence $H^0(K,M/fM)=0$, and the long exact sequence gives $H^1(K,M)[f]=0$. Thus only the second summand of the class is present even before specialization.

Its character on $W_1=0$ is the constant CM Galois representation $V_Y$ over $K$, in Castella's inverse-character convention. Equivalently over $\mathbf Q$ take its induced representation, the weight-two modular representation for $\theta(Y)$. The relaxed Selmer group, with no condition above $p$ and the usual finite conditions elsewhere, has dimension one. Indeed both the usual rational Selmer and its dual are zero by the nonzero center and the CM rank-zero theorem (equivalently [Castella, Theorem 4.1.4, control and §6.3](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf)). Global duality then identifies the relaxed group with the one-dimensional local singular quotient. Self-duality here uses the polarization of the induced weight-two representation with trivial central character. Its genuine normalized [Kato zeta element, §12](https://www.numdam.org/item/AST_2004__295__117_0/) has nonzero dual exponential, proportional to the algebraic central value with nonzero Euler factors; it spans this line. The rational local $H^1$ at every finite prime away from $p$ is zero for these potentially good weight-two representations: inertia invariants have no Frobenius eigenvalue one, and the same holds on the Tate dual. Thus the zeta element does meet the required conditions away from $p$.

Each Taylor coefficient of the second component on our slice belongs to this one-dimensional relaxed group, since its representation and local restrictions are constant. This can be read in each truncated coefficient algebra, a finite direct sum of copies of the constant representation. Consequently $\Delta(0,T)=F_p(T)z_{Y,p}$. The series is not identically zero by (3) and explicit reciprocity. In particular its nonzero coefficient puts the generator itself in the reversed group. On that group its singular component lies at the relaxed prime in Castella's convention.

The big local logarithm induces on this slice a scalar power series $\ell_p(T)$ on the localized generator $z_{Y,p}$. For a base-change justification, complete at the characteristic-zero center. On the one-dimensional local CM summand both $H^0$ and $H^2$ of the closed fiber vanish: the unramified ordinary root is different from one, as is the corresponding root on the dual, and the connected character has nontrivial inertia. The perfect local Galois cochain complex therefore has free $H^1$ of rank one near this point, with formation commuting with the two indicated specializations. This follows also by splitting the unit differential blocks in a finite free model and reducing modulo the maximal ideal. The unit-root inequality here is an inequality in characteristic zero. At $T=0$ Theorem 5.1.1 specializes $\ell_p(0)$ to a nonzero local interpolation constant times the dual exponential of $z_{Y,p}$, hence $\ell_p(0)\ne0$. Explicit reciprocity gives
$$
           \ell_p(T)F_p(T)=d_p Q(T)H_C(T).
$$
This proves (4). In particular the zeroth-order crossed class vanishes at every retained prime, and its first-order crossed class, in a rank-zero representation with injective singular localization, detects the original usual primary group. The distinguished refinement in the $E$ representation instead has a possibly nonzero zeroth-order class with zero localization.

## What heights would have to control

The target equality is now a cohomological comparison with a nonzero multiplier. It does not identify $Q'(0)$ with the determinant of the cyclotomic height restricted to the two known Mordell--Weil points. There are two distinct issues. The coordinate $T$ in (5) is anticyclotomic. Moreover, even if the first Bockstein pairing on the Mordell--Weil plane is known to be nondegenerate, a further summand in the full Selmer complex can raise the central order. Over a characteristic-zero power series discrete valuation ring, two elementary differential factors $T,T$ give a nondegenerate leading two-dimensional block. Adding two factors $T^2,T^2$ preserves that block and raises the order of the determinant from two to six, so its square root has order three. This is an algebraic illustration of the missing condition, without any assertion that those factors occur for $E$. A proof that a Mordell--Weil height alone computes $Q'(0)$ must therefore supply both a comparison of directions and a bound on the complementary Selmer factors, or an independent identity evaluating the derivative of the actual crossed class. Here the physical object compared to the diagonal cycle is the original period and point quotient in (1). The comparison of its full series does not evaluate a particular two-point Gersten cochain on the diagonal cycle. The existence of infinitely many study primes with a nonzero first derivative remains open.
