# R1337 — 同一 Rankin 单位的两条塔及三个全局二阶类

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-same-gaussian-rankin-unit-in-the-split-elliptic-unit-tower-and-its-two-exceptional-derivatives.md)。以下保留全部证明正文。

# A fixed Beilinson–Flach unit over both split-prime towers and its two exceptional Katz derivatives

Let $K=\mathbf Q(i)$, $F=\mathbf Q(\sqrt{102})$, $K'=\mathbf Q(\sqrt{-102})$, and $M=KF=KK'$. Let $\chi$ be the character of $F/\mathbf Q$ and write $\chi_K$ for its restriction to $G_K$. Put $E:y^2=x^3-34^2x$ and $B:y^2=x^3-3^2x$. Use the same type $(1,0)$ choices for their CM characters, so that $\psi_E=\chi_K\psi_B$ as $p$-adic characters on $G_K$. Let $b$ be the actual twisted-diagonal unit for the $(E,B)$ Beilinson–Flach class and let $D=K(\sqrt[4]{34/3})$. The [twisted-diagonal calculation](../notes/2026-12-08-the-gaussian-twisted-diagonal-unit-and-its-original-rankin-obstruction.md) proves that $b$ is a nonzero multiple in the rationalized $\chi$-unit line of $\epsilon=101+10\sqrt{102}$. Constants below allow the fixed coefficient field of the twisted-diagonal projector and a choice of embeddings. Every prime under consideration is sufficiently large, split in $K$, and prime to the fixed levels, denominators, and smoothing ideals.

There are two cases. If $\chi(p)=-1$, the same $b$ is the augmentation, up to a fixed nonzero scalar, of an explicit integral system of elliptic units in both split-prime directions. Applying the $\psi_B^{-1}$ twist to the full ray system recovers the original rank-two elliptic-unit system up to central units. Its anticyclotomic restriction is nonzero, while its specialization at the base field vanishes. If $p$ splits completely in $M$, the finite-character Katz function instead has simple zeros along both CM-character directions. The two derivatives are explicit nonzero multiples of the same $\log_p b$. On the completely split quartic-dihedral primes their remaining factors are evaluations of precisely the local character defining the nonsplit Rankin lattice. These statements use different specializations of the full ray system. The order at the center of the rank-two branch remains to be determined across primes.

## The original finite-character augmentation

Take a fixed modulus $\mathfrak f$ divisible by the conductors of $\chi_K,\psi_E,\psi_B$, supported exactly over $2,3,17$, with enough depth for the ray unit convention. The conductor of $\chi_K$ has this same prime support. At $3$ the quadratic tame character remains ramified after the unramified quadratic base change, and at $17$ the place splits. At the place over $2$ its conductor exponent is $3+3-2=4$ by the conductor formula for induction of $\chi_K$ to $\mathbf Q$ and $\operatorname{disc}K=-4$. Increasing the depth of the modulus at these places introduces no imprimitive zero. Fix a nontrivial smoothing ideal $\mathfrak a$ coprime to $6\mathfrak f$, and normalize the ray theta units $u_{\mathfrak m}$ consistently as in Kato §15.5. Fixed smoothing and finite ray denominators can be inverted once for all.

Write $u_\chi$ for the $\chi_K$ projection at $\mathfrak f$, followed by norm down to $M$. The norm rescales the invariant component by a fixed nonzero number. Kato's formula (15.5.1) makes its complex regulator a nonzero multiple of
$$
 (\mathrm N\mathfrak a-\chi_K(\mathfrak a)^{-1})L'_K(\chi_K,0).
$$
The smoothing factor cannot vanish. Artin formalism gives
$$
 L'_K(\chi_K,0)=L'_{\mathbf Q}(\chi,0)L_{\mathbf Q}(\chi\epsilon_K,0)\ne0 ,
$$
since the first character is even nontrivial and the second odd. The units are genuine global units as the fixed ray conductor has several prime divisors. Dirichlet's theorem gives rank one for the units of the quartic CM field $M$, already realized in $F$. Consequently $u_\chi=C_0 b$ with a single fixed nonzero scalar $C_0$. All unit-group formulas here are additive in its rationalized Kummer module.

Write $p=\mathfrak p\bar{\mathfrak p}$. For $n,m\ge1$ take the theta unit at $\mathfrak f\mathfrak p^n\bar{\mathfrak p}^m$. Repeated powers of an existing prime have exact norm compatibility. Removing a prime for the first time acts at the lower level by $1-\operatorname{Fr}^{-1}$ for that prime. The iterated norm at $\mathfrak f$ in the indicated character is exactly
$$
 (1-\chi_K(\mathfrak p)^{-1})(1-\chi_K(\bar{\mathfrak p})^{-1})u_\chi .
 \tag{1}
$$
One can first norm the full ray units into $M$ times the pro-$p$ towers at each positive level and then take the bottom norm. This construction requires no lift of the old idempotent to a noncanonical direct-product decomposition of the full ray group. When $\chi(p)=-1$, (1) gives $4C_0b$, or $2C_0b$ for one prime. Dividing by this fixed factor supplies a genuine bounded norm-compatible system with bottom $b$, for every sufficiently large such $p$. The primes have density $1/4$, by the independent quadratic characters of $K$ and $F$. When $p$ splits in $M$, (1) gives zero. In this latter case the ramified CM-place $\mathbf Z_p$-extension also excludes a bounded untwisted unit with nonzero $b$ as its augmentation since its local Artin logarithm on $b$ is nonzero.

## The rank-two specialization

Retain the full compatible theta system, including tame inertia at $p$, when twisting. The underlying coefficient becomes
$$
 \mathbf Q_p(1)\otimes\chi_K\otimes\psi_B^{-1}
       =\mathbf Q_p(\bar\psi_E)
 \tag{2}
$$
by the Weil pairing and the quadratic twist. In inverse-limit cohomology this is the actual twisting construction of Agboola–Howard, Proposition 2.3.1 and equations (2.6) and its preceding Coleman isomorphism. Equivalently one may twist the original theta family directly by $\psi_E^{-1}$. This equality of twists holds before specialization, since $\chi_K\psi_B^{-1}=\psi_E^{-1}$. The conductor of $E$ is supported over $2,17$, and its character is ramified over $17$ by the quadratic twist. More generally any common-modulus prime at which the primitive CM character is unramified contributes a nonzero central Euler factor: its Frobenius has complex absolute value the square root of the residue norm. The extra prime $(3)$ in our modulus is a good inert prime for $E$. Its arithmetic Frobenius on the CM Tate character is $-3$ since $a_3(E)=0$ and the residue degree over $\mathbf Q$ is two. The usual imprimitive group-ring Euler factor from adjoining $(3)$ therefore has nonzero augmentation (the character and its inverse both differ from $1$). It is a unit in the localization at the anticyclotomic augmentation. Increasing an exponent already present introduces no additional Euler factor. The nontrivial smoothing has nonzero central factor since $|\psi_E(\mathfrak a)|=(\mathrm N\mathfrak a)^{1/2}$. Thus the primitive CM system at the center and the imprimitive fixed-ray system give the same localized ideal.

Let $D_\infty/K$ be the anticyclotomic $\mathbf Z_p$-extension, let $t=\gamma-1$ and let $S$ be the relaxed CM Selmer module over its Iwasawa algebra. Agboola–Howard, Propositions 2.4.3–4, prove that the system of twisted units $C$ over $D_\infty$ is nonzero, $S$ is torsion-free of rank one and the characteristic ideal of the Pontryagin dual $X_{\rm str}$ of the complementary strict group divides the characteristic ideal of $S/C$. Proposition 2.4.16 gives equality. All these statements permit conjugating the CM prime; we use the choice in (2).

Write $s$ for the dimension of the base-field usual Selmer group with complementary rational CM coefficient. Rationally, its only possibly nonzero finite condition at $p$ has dimension one, and the other finite local condition is zero (Agboola–Howard §1.1). Thus the strict subgroup has dimension at least $s-1$. Restriction of the discrete strict Selmer group to $D_\infty$ has zero kernel because the complementary $p$-torsion has a tame inertia character of order $p-1$, which survives a pro-$p$ extension. Dualizing and then inverting $p$ shows that $X_{\rm str}/tX_{\rm str}$ has dimension at least $s-1$. Over the DVR $\Lambda_{(t)}$ the length of $X_{\rm str}$ is at least that dimension. Thus
$$
 C_{(t)}\ \subseteq\ t^{s-1}S_{(t)} . \tag{3}
$$
Two independent rational points on $E$ give $s\ge2$: a relation over $K=\mathbf Q(i)$ splits into two rational relations by complex conjugation. The image of every bounded actual class in (2) at the base is zero by (3); clear the localized denominator prime to $t$ before specializing. Neither nonvanishing of $C(D_\infty)$ nor (1) implies nonvanishing of a specified first derivative. The latter needs a bound on the order of the *twisted* augmentation. In particular, the finite augmentation in (1) tests trivial tame inertia, whereas the specialization by $\psi_B^{-1}$ on connected tame inertia uses its nontrivial inverse Teichmüller character.

## Two exceptional derivatives and the Rankin extension

Now suppose $p$ splits completely in $M$, write $\mathfrak p=(\pi)$, use an embedding inducing this place, and put $\bar\pi=p/\pi$ up to a root of unity. Let $\mathfrak P'$ be the place over $p$ in $K'$ selected by the same embedding. Choose a positive integer $h$ making $\mathfrak P'^{\,h}$ principal and a norm-one $p$-unit $v'$ with divisor $h(\mathfrak P'-\bar{\mathfrak P}')$. Write
$$
 L'=\frac{\log_p(v')}{h},\qquad d_p(x)=\log_p x-L'\operatorname{ord}_p(x).
 \tag{4}
$$
The logarithm has $\log_p p=0$. Replacing the choices of generators by roots of unity does not change these formulas. There is a unique anticyclotomic additive $p$-adic character of $G_{K'}$, up to scaling, unramified outside $p$. Locally at the selected split place its coefficient of $\log_p$ is nonzero: otherwise it would be everywhere unramified at finite inertia, and the class group is finite. Its value on $v'$ there is zero. Indeed the two local contributions to global reciprocity on $v'$ are equal by anticyclotomicity and $\bar v'=1/v'$, and all other contributions vanish. Normalizing the local logarithmic coefficient to $1$ gives exactly (4). When $p$ splits completely in $D$, the nonsplit $(2,1)$ lattice in the [four-branch calculation](../notes/2026-12-08-four-ordinary-cm-branches-and-a-nonsplit-gaussian-rankin-lattice.md) has connecting cocycle $\lambda J\phi$ for an anticyclotomic character of this very $K'$. Its coefficient of $\log_p$ is nonzero by the local calculation on the CM Hida branch. Accordingly (4) is its normalized local character. The $(2,2)$ Beilinson–Flach connecting obstruction projected to $J$ is a nonzero multiple of $d_p(b)=\log_p b$.

Let $\mathcal K_\chi$ denote the Katz function with finite branch $\chi_K$ and ordinary type $\{\mathfrak p\}$, and $\xi$ the Rubin–Stark normalization of its elliptic unit. By the same rank-one unit computation $\xi=C_1b$ with $C_1\ne0$ fixed. For an additive character $\ell$ of the two-variable pro-$p$ group write $D_\ell\mathcal K_\chi$ for evaluation of its augmentation class modulo $I^2$ by $\ell$. Use local reciprocity with arithmetic Frobenius at unramified places; hence the logarithm of the cyclotomic character on local reciprocity at a $p$-place is $-\log_p$ on units. Let $\ell_B=\log_p\psi_B$ be the CM coordinate ramified at $\mathfrak p$, with $\ell_{\bar B}=\log_p\bar\psi_B$ and $\ell_{\rm cyc}=\ell_B+\ell_{\bar B}$. We claim the simultaneous identities
$$
 \big(D_{\ell_B}\mathcal K_\chi,D_{\ell_{\bar B}}\mathcal K_\chi\big)
 =
 -\left(1-\frac1p\right) C_1\log_p b\,
                 \big(d_p(\bar\pi),d_p(\pi)\big).
 \tag{5}
$$

Indeed Büyükboduk–Sakamoto, Theorem 1.1, Remark 1.3 and (30), give the common factor $-(1-1/p)\log_p\xi$ times the evaluation of one vector-valued $\mathcal L$-invariant by the chosen logarithmic coordinate. Their theorem for an imaginary quadratic base requires $p$ split, $p\nmid h_K$ and $\chi_K(\bar{\mathfrak p})=1$, all valid here. The normalization of the factor in (5) follows (30); reversing reciprocity changes consistently the corresponding coordinate convention. For the first direction the character $\psi_B$ is unramified at $\bar{\mathfrak p}$. The definition of the invariant by $\operatorname{rec}_{\bar{\mathfrak p}}/\operatorname{ord}_{\bar{\mathfrak p}}$ gives $\log_p\psi_B(\operatorname{Fr}_{\bar{\mathfrak p}})=\log_p\bar\pi$. The ambiguity by a CM unit has zero logarithm. This is the actual logarithmic coordinate, as opposed to the coordinate in which the unramified Frobenius is declared to be $1$ in §6.1.1 of that paper. For the cyclotomic direction Remark 1.3 and equations (40)–(41) give $-\log_p(v')/h$: the Gross unit belongs to the odd $\chi\epsilon_K$ line, which is exactly the rationalized norm-one $p$-unit line of $K'$. Subtract the first coordinate from the cyclotomic one and use $\log_p\pi=-\log_p\bar\pi$. This gives precisely $d_p(\pi)$ in the second coordinate.

Both coordinates of (5) are nonzero, and no nonzero algebraic linear combination of them vanishes. To see this put $w=v'/p^h$. Both $w$ and $\bar\pi$ are units under our $p$-adic embedding, and $\log_p w=\log_p v'$. Their logarithms are rationally independent: the divisors in the four primes of $M$ above $p$ of $w$ and of $\bar\pi$ are independent, since the respective supports are determined by the $K'$ and $K$ coordinates of those primes. Any multiplicative relation up to roots of unity would yield a relation in these divisors. The kernel of the logarithm on the local units is torsion. Brumer's theorem therefore upgrades rational to algebraic linear independence. The two entries on the right of (5), after division by their nonzero common factor, arise from these two logarithms by a rational invertible matrix. This proves in particular simple zeros on either ramified CM weight axis and on every nonzero algebraic combination of the indicated logarithmic coordinates.

These are derivatives at the *finite* $\chi_K$ branch. Formula (5) computes the exact local character from the original nonsplit Rankin lattice on the two CM uniformizers and uses its original Beilinson–Flach graph unit. Formula (3) concerns $\bar\psi_E$ and proves that its base class vanishes for a different arithmetic reason. To apply either (1) or (5) to the whole usual Tate–Shafarevich group one still needs control of the first allowed derivative on the latter branch for infinitely many primes. The finite-character derivatives do not supply that comparison.

## Three actual second-derived global elliptic-unit classes

Suppose again that $p$ splits completely in $M$. Let $S$ consist of the infinite place of $K$, the two primes above $p$, and the primes ramified in $M/K$. Write
$$
 U=\big(\mathcal O_{M,S}^{\times}\otimes\mathbf Q_p\big)^{\chi_K}.
$$
After scalar extension we use $b$ as before. The two primes of $K$ over $p$ each contribute one $\chi_K$-valuation. The old ramified primes contribute none, and the ordinary unit subspace has dimension one. Thus $\dim U=3$. Choose a principal power of a prime of $F$ selected by the embedding and take the quotient of its generator by its conjugate. Dividing this element additively by the class exponent gives $v_F$ whose two valuations, at compatible primes above $\mathfrak p,\bar{\mathfrak p}$, are $(1,1)$. Here and below the second prime of $M$ used for evaluation is the complex conjugate of the first. Put $v_-=v'/h$ in the additive rationalized unit module; its valuations are $(1,-1)$. A basis of $U$ is $(b,v_F,v_-)$. Set
$$
 u=\log_p b,\quad f=\log_p v_F,\quad g=\log_p v_-,
 \quad w=\log_p\bar\pi .
$$
The two embeddings have logarithms $u,u$ on $b$, $f,f$ on $v_F$ and $g,-g$ on $v_-$. The numbers $u$, $w$ and $g+2w$ are all nonzero by the logarithm and divisor arguments above.

Take in turn the one-variable directions $\Gamma_{\mathfrak p},\Gamma_{\bar{\mathfrak p}},\Gamma_{\rm cyc}$ given by $\ell_B,\ell_{\bar B},\ell_{\rm cyc}$. No finite prime in $S$ splits completely in any of these towers. In the one-sided tower the other $p$-prime has nonzero Frobenius logarithm $w$. Each other finite prime away from the ramified $p$-prime has Frobenius given, up to a root of unity, by a generator of an ideal of positive norm (or its conjugate). Its value is a $p$-adic unit and its logarithm cannot vanish. This calculation uses the class-number-one ray description of the one-sided tower, including at primes where the finite part of $\psi_B$ ramifies: the additive CM character kills that finite part. For the cyclotomic tower the corresponding norm is an ordinary integer greater than one; both $p$-primes ramify.

Let $z_\Gamma$ be the full, $S$-imprimitive, finite-character elliptic-unit system on this one-variable tower. More precisely use the Rubin–Stark normalization of Büyükboduk–Sakamoto (12); in any fixed smoothing normalization smooth both sides of its distribution by the same group-ring factor. This yields the same derived **line** for the Kato ray units. Indeed at every finite layer and every character extending $\chi_K$, the rank-one Rubin–Stark unit at the complex place is identified by its complex regulator. Kato (15.5.1) gives the same value multiplied by the smoothing Euler factor with the fixed root-of-unity/stabilizer convention. If a missing $p$-Euler factor vanishes, the ordinary-unit character component is zero by the same regulator formula and injectivity on global units. Equivalently the distribution removes that prime before evaluating at the character. Thus the full system, with both $p$-Euler factors retained, agrees up to a bounded smoothing multiplier with nonzero central value. This distinction matters in a one-sided tower: first deleting the *unramified* $p$-prime without its Frobenius factor changes the order of the class.

For a generator $\gamma$ of the chosen $\Gamma$ set $t=\gamma-1$. The Iwasawa theoretic Mazur–Rubin–Sano formula, Büyükboduk–Sakamoto Conjecture 2.9 and Remark 2.10(ii), is a theorem here since $K$ is imaginary quadratic, $p$ splits and $p\nmid h_K$. In their notation $g=1$, $r=2$, $V=\{\infty,\mathfrak p,\bar{\mathfrak p}\}$. The rank-three bottom Rubin–Stark element $\Xi$ is nonzero: the primitive complex $L$-function has a simple zero, and the two split $p$-factors of the $S$-imprimitive $L$-function each have a simple zero. The regulator defining $\Xi$ is an isomorphism on this third exterior power. The theorem gives divisibility by $t^2$ in the actual Iwasawa cohomology, and identifies the specialization
$$
 \kappa_\Gamma=\left.t^{-2}z_\Gamma\right|_{t=0}
 \quad\text{with}\quad
 (\operatorname{rec}_{\Gamma,\mathfrak p}\wedge
 \operatorname{rec}_{\Gamma,\bar{\mathfrak p}})(\Xi)
 \tag{6}
$$
after evaluating the $I^2/I^3$ coefficient in the generator and ordering the two places. An overall nonzero scalar does not affect the normalization below. Formula (6) is about a global Kummer class, before applying a logarithm. Since $\Xi$ is a volume element of a three-dimensional space, two independent reciprocity rows give a nonzero vector spanning their common kernel.

Here these rows can both be computed. For the logarithmic character $a\ell_B+b_0\ell_{\bar B}$ they are, in the basis $(b,v_F,v_-)$,
$$
 \begin{pmatrix}
 -a u &-a f+(b_0-a)w&-a g+(b_0-a)w\\
 -b_0 u &-b_0 f+(a-b_0)w& b_0 g+(b_0-a)w
 \end{pmatrix}.
 \tag{7}
$$
To check the first row in the $\ell_B$ direction, the character on units at $\mathfrak p$ is $-\log_p$ and its uniformizer value is $-w$. The latter follows from $\ell_B+\ell_{\bar B}=\ell_{\rm cyc}$ and from the value $w$ of the unramified conjugate character at $\mathfrak p$. At $\bar{\mathfrak p}$ the $\ell_B$ character is the unramified functional $w\operatorname{ord}_{\bar{\mathfrak p}}$. Exchanging the two places gives the other column direction, since $B/\mathbf Q$ is fixed under conjugation. These checks give every entry of (7), including the sign on $g$.

For the selected three directions $(a,b_0)=(1,0),(0,1),(1,1)$ the two rows are independent, and their common kernel has nonzero coefficient of $v_F$. Normalize $\kappa_\Gamma$ to have that coefficient equal to $1$ and denote the resulting vector by $\widehat\kappa_\Gamma$. This normalization can be made directly on the class with the arithmetic functional $(\operatorname{ord}_{\mathfrak p}+\operatorname{ord}_{\bar{\mathfrak p}})/2$. Solving (7) gives
$$
 \begin{aligned}
 \widehat\kappa_{\mathfrak p}
   &=-(f+g+2w)b/u+v_F+v_-,\\
 \widehat\kappa_{\bar{\mathfrak p}}
   &=-(f+g+2w)b/u+v_F-v_-,\\
 \widehat\kappa_{\rm cyc}
   &=-fb/u+v_F .
 \end{aligned}
 \tag{8}
$$
In particular the elliptic-unit system has order exactly two in each of these towers. The three global derived classes form a basis of $U$, since $g+2w\ne0$. Their normalized combination recovers the original graph class itself by the global identity
$$
 \tfrac12(\widehat\kappa_{\mathfrak p}
       +\widehat\kappa_{\bar{\mathfrak p}})
        -\widehat\kappa_{\rm cyc}=-\frac{g+2w}{u}\,b .
 \tag{9}
$$
This includes the contribution of the $p$-units, which cancels only after the indicated three classes are combined. The proof uses the original characteristic-zero $\chi_K$ subspace and gives an equality in global cohomology on every sufficiently large prime split in $M$. It does not identify different tame inertia characters in (2). In particular (9) does not assert nonvanishing of the first derived class of the rank-two curve.

### Primary sources

* Kato, [*p-adic Hodge theory and values of zeta functions of modular forms*](https://www.numdam.org/item/AST_2004__295__117_0/), §15.4–15.5.
* Agboola–Howard, [*Anticyclotomic Iwasawa theory of CM elliptic curves*](https://web.math.ucsb.edu/~agboola/papers/cm1-final.pdf), §§1.1, 2.3–2.4.
* Büyükboduk–Sakamoto, [*On the non-critical exceptional zeros of Katz p-adic $L$-functions for CM fields*](https://arxiv.org/abs/1904.01644), Theorem 1.1, Remarks 1.2–1.3 and §6.1.
* Dasgupta, [*Factorization of $p$-adic Rankin $L$-series*](https://services.math.duke.edu/~dasgupta/papers/Factorization.pdf), §7.2.
