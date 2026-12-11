# R2049 — A primitive central value generating the two-dimensional CM division subfield

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-primitive-central-value-generating-the-two-dimensional-cm-division-subfield.md)。以下保留全部证明正文。

# A primitive central value generating the two-dimensional CM division subfield

Let $K=\mathbf Q(\delta)$ with $\delta^2=-3$, and let $D$ be any one of $E_{225},E_{25},E_{5625}$, with its fixed curve over $\mathbf Q$, differential $dx/(2y)$ and arithmetic CM character $\psi_D$. Let $p$ be a sufficiently large inert prime and $n$ a positive odd integer. Write $L_n/K$ for the degree-$p^n$ anticyclotomic layer, $\chi$ for a character of exact order $p^n$, and $k=n+1$ for its conductor exponent at $p$. The notation $\mu_{p^n}$ means the full group of $p^n$-th roots of unity. Choose an $\mathcal O_K$-generator $\Omega_D$ of the complex period lattice, and choose a positive integer $f_0$ supported on $2,3,5$, divisible by all three old CM conductor ideals and by the three rational primes. The integer $f_0$ stays fixed. Set $F=f_0p^k$ and define the single algebraic number
$$
              B_\chi=\left({6F\over\Omega_D}
                           L_K(\psi_D\chi,1)\right)^6.                 \tag{1}
$$
The period generator can be changed by a sixth root of unity without changing (1).

For every fixed retained $p$, in **every sufficiently high odd layer and for each primitive $\chi$**,
$$
 \begin{aligned}
  \mathbf Q(B_\chi^{p^n})&=K(\mu_{p^n})^+,\\
  K(B_\chi^{p^n})&=K(\mu_{p^n}),\\
  K(B_\chi)&=K(\mu_{p^n})\,L_n .
 \end{aligned}                                                       \tag{2}
$$
Here plus denotes the field fixed by ordinary complex conjugation. Thus the same individual critical value, to the sixth power in the displayed period normalization, generates the full indicated two-dimensional subfield over $K$. In the range $p\to\infty$, $n\ge(2+\epsilon)p$ odd for any fixed $\epsilon>0$, the degree $[K(B_\chi):K]$ already has exact $p$-part $p^{2n-1}$ uniformly. In that range the remaining index in $K(\mu_{p^n})L_n$ is an odd divisor of $p-1$. We first establish the needed absolute-value stabilizer and then give the algebraic descent with the precise anticyclotomic factor.

## Stabilizers of the true complex values on one primitive orbit

Give the exact-order-$p^n$ characters the probability measure $\nu_D$ proportional to their individual $L_K(\psi_D\chi,1)$. For the three curves this is the nonnegative, positive-sign measure of the primitive Fourier calculation, and its total unnormalized mean tends to the same positive $c_p$ with $c_p$ bounded away from zero. The conductor of the induced rational form has $p$-exponent $2k$. There are no $2,3,5,p$ Euler factors in the ideal expansion. The primitive projector subtracts the $p^{k-1}$ condition while keeping the actual exponential at $p^k$. For any primitive good integral ideal $(a)$ the normalized Fourier moment satisfies
$$
 \mathbb E_{\nu_D}\chi((a))^{-1}
    ={\psi_D((a))\over |a|^2}
     +O\!\left(|a|p^{1-n/(p+1)}+p^{\,2-k/2}+p^{-k/2}\right),        \tag{3}
$$
uniformly in the two limits, with the fixed curve controlling the constant. For fixed $p$ and any $g\in\Gamma$ outside the actual image $J$ of good ideals the corresponding moment tends to zero. The group $J$ is free abelian on one choice above each good split rational prime. These assertions, including all three original bad prime ideals, are the established primitive moment formulas. [The uniform Fourier error](../notes/2026-12-11-separation-of-the-two-primitive-central-value-distributions-in-every-sufficiently-deep-wild-layer.md) [The extension to arbitrary group elements](../notes/2026-12-11-transcendence-of-the-original-wild-companion-quotient-over-all-group-elements-and-the-energy-of-its-integral-differences.md)

Use the cyclic multiplicative group $(\mathbf Z/p^n)^\times$ acting on the *entire* array by $\chi\mapsto\chi^v$. We claim its stabilizer is trivial for fixed $p$ in all sufficiently high odd layers. We first eliminate its order-$p$ subgroup uniformly. Take $n\ge2$. If the array is invariant under $1+p^{n-1}$, it is invariant under adding any fixed order-$p$ character to the dual cyclic group (multiplicatively, $\chi\mapsto\eta\chi$). Indeed write $\chi=\chi_0^i$ with $p\nmid i$. The powers of $1+p^{n-1}$ move $i$ throughout $i+p^{n-1}\mathbf Z/p^n$ since $i$ is invertible. Thus the Fourier moment on any $g$ with $\eta(g)\ne1$ vanishes exactly.

There is an integral ideal $(a)$ prime to $30p$ representing such a $g$, with $a$ primitive and $|a|\ll\sqrt p$ uniformly. In a square of sidelength $R=C\sqrt p$ in a fixed integral basis of $\mathcal O_K$, take pairs $(x,y)$ with $x\equiv1,\ y\equiv0\bmod30$ and $\gcd(x,y)=1$. There are $\gg R^2$ of them, with absolute constant: Möbius inversion on $(d,30)=1$ gives a positive product times $R^2$ and an error $O(R\log(2R))$. Take $C$ a large absolute constant. These vectors avoid $2,3,5$ and every primitive vector is a $p$-unit since $p$ is inert. A vector with trivial image in the order-$p$ layer must lie on one of $p+1$ projective scalar lines modulo $p^2$. Two vectors on the same line have determinant divisible by $p^2$. For the square under consideration its absolute value is $O(C^2p)<p^2$ for large $p$, so the vectors are collinear over $\mathbf Q$ and their primitive representatives differ at most by sign. There are more than $2(p+1)$ candidates for large enough $C$. Some $(a)$ therefore generates the order-$p$ quotient, as claimed.

For this $a$ the absolute main term in (3) is $1/|a|\gg p^{-1/2}$. When $n\ge(2+\epsilon)p$ the error is $o(p^{-1/2})$, uniformly as $p\to\infty$. For any one fixed retained $p$ it is likewise smaller than the fixed positive main term for all high odd $n$. Thus the order-$p$ stabilizer is impossible. In the uniform range the order-two element $-1$ is also excluded by (3) for any single fixed good split prime ideal $\mathfrak l$ outside the study prime: the actual moments at $\mathfrak l,\bar{\mathfrak l}$ have distinct limiting values $\psi_D(\mathfrak l)/N\mathfrak l$ and its complex conjugate. They differ since $\psi_D(\mathfrak l)$ has the norm of a split rational prime and is an element of $K$ that is not rational. A fixed split prime is distinct from all the inert study primes.

For the other tame elements fix $p$ and $u\in\mu_{p-1}\setminus\{1,-1\}\subset\mathbf Z_p^\times$. This $u$ is an algebraic irrational number in the chosen $p$-adic embedding. For any fixed good split $\mathfrak l=(\alpha)$, one has $u\operatorname{Fr}(\mathfrak l)\notin J$ in additive notation. Indeed in the local norm-one logarithm the ideal has coordinate proportional to $\log_p(\alpha/\bar\alpha)$. These logarithms for distinct oriented good split primes are linearly independent over $\mathbf Q$: an integer relation forces the associated product of ratios to be locally a root of unity, hence a global one, and the separate valuations at the split primes give zero exponents. If necessary take the same nonzero power of a finite list to place the units in the exponential disk. The $p$-adic linear independence theorem of Brumer makes each such finite list independent also over algebraic-number coefficients. An equality between $u\log_p(\alpha/\bar\alpha)$ and an integral combination would contradict this assertion (or would make $u$ an integer if there is only the single term). Invariance of the full array under $u$ along an unbounded sequence of $n$ would now equate its nonzero Fourier limit at $\operatorname{Fr}(\mathfrak l)$ with its zero limit at $u\operatorname{Fr}(\mathfrak l)$. The finitely many tame elements are all eventually excluded. Since $(\mathbf Z/p^n)^\times$ is cyclic, elimination of the tame subgroup and of its unique order-$p$ subgroup proves the full claim. [Brumer, On the units of algebraic number fields](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-units-of-algebraic-number-fields/8390DA0413F8229C2961A35604480784)

## Torsion evaluation with its arithmetic Galois character

Write $\psi_D((z))=\varepsilon_D(z)z$ on ideals prime to $f_0$. The fixed finite character $\varepsilon_D$ takes values in $\mu_6$, since the CM generator of $(z)$ differs from $z$ by a unit. For a unit residue $a\bmod F$ write $\chi(a)=\chi((a))$; rational units, and $\mu_6$, have trivial image in this pure wild character. Let $P_F$ be the point of $D(\mathbf C)$ represented by $\Omega_D/F$ in the complex uniformization with coordinate $dz=\omega_D$. It generates the full $\mathcal O_K/F$-module of $F$-torsion. Define $m=F+1$. If $\Psi_m$ denotes the elliptic division function with divisor $[m]^{-1}(O)-m^2(O)$, and $\partial$ is the invariant derivation dual to $\omega_D$, put
$$
          w_m={1\over m(1-m)}\,{\partial \Psi_m\over \Psi_m}.
$$
This is a rational function over $\mathbf Q$; the scalar chosen for $\Psi_m$ cancels. It has no pole at any of the nonzero $F$-torsion points being evaluated, since $mP=P$ there. We claim the exact identity
$$
 S_\chi:={6F\over\Omega_D}L_K(\psi_D\chi,1)
      = \sum_{a\in(\mathcal O_K/F)^\times}
                   \varepsilon_D(\bar a)\chi(\bar a)\,
                                w_m([a]P_F).                         \tag{4}
$$

Indeed, for $\operatorname{Re}s>3/2$ sum over generators of integral ideals and divide by six. After changing the generator to its conjugate, the term at $z$ has kernel $1/(z|z|^{2(s-1)})$ with coefficient $\varepsilon_D(\bar z)\chi(\bar z)$. Split into residue classes modulo the **rational** integer $F$. At $s=1$, analytic continuation of the lattice sum gives $F^{-1}E_1^*(a/F;\mathcal O_K)$, where $E_1^*(z;\Lambda)$ is the periodic completion of the Weierstrass zeta function with principal part $1/z$. Equivalently it is $K^*_1(z,0,1)$ in the Eisenstein--Kronecker--Lerch notation. Its homogeneity changes this to $\Omega_D F^{-1}E_1^*(a\Omega_D/F;\Omega_D\mathcal O_K)$. The completion differs from $\zeta(z)$ by a real-linear function of $z$, so for our positive integer $m$,
$$
  E_1^*(mz)-mE_1^*(z)=\zeta(mz)-m\zeta(z)
                    ={1\over m}\partial\log\Psi_m(z).
$$
The last equality follows by differentiating the sigma quotient $\sigma(mz)/\sigma(z)^{m^2}$, which has exactly the indicated division divisor and is periodic for integral $m$. At the indicated nonzero points $mz\equiv z$ modulo the period lattice. The last display gives $E_1^*(z)=w_m(z)$ and proves (4). Enlarging the old modulus only groups the same terms differently, since its prime support remains exactly $2,3,5$. [Bannai, Furusho and Kobayashi, Eisenstein–Kronecker functions and the Kronecker limit formulas](https://arxiv.org/pdf/0807.4007) [Bannai, Kobayashi and Tsuji, the classical zeta and theta conventions in §1](https://smf.emath.fr/system/files/2017-08/ens_ann-sc_43_185-234.pdf)

Take $\sigma\in G_K$, let $\sigma P_F=[u_\sigma]P_F$, and let $\sigma$ act on $\mu_{p^n}$ by $v_\sigma\in(\mathbf Z/p^n)^\times$. All endomorphisms and the rational function in (4) are defined over $K$. Replacing $a u_\sigma$ by the new summation variable gives
$$
  \sigma S_\chi=\left(\varepsilon_D(\bar u_\sigma)
                     \chi(\bar u_\sigma)^{v_\sigma}\right)^{-1}
                         S_{\chi^{v_\sigma}},\qquad
  \sigma B_\chi=\chi(\bar u_\sigma)^{-6v_\sigma}
                         B_{\chi^{v_\sigma}} .                        \tag{5}
$$
Complex conjugation preserves the period lattice of this rational curve and differential. Thus $\bar\Omega_D/\Omega_D\in\mu_6$, and $B_\chi$ is real in the chosen complex embedding, by individual nonnegativity of $L_K(\psi_D\chi,1)$. It need not be totally real. All character values and all torsion points in (4) use one fixed arithmetic CM type. In (5) the character is transported at the same time as its values in the group algebra.

The wild character $\sigma\mapsto\chi(u_\sigma)$ in (5) is precisely the one cutting out the marked $L_n$. To verify the global identification, at arithmetic Frobenius of a prime $\mathfrak a=(a)$ away from $30p$ the CM torsion multiplier is the actual $\psi_D(\mathfrak a)$ modulo $F$. Its quotient by $a$ is in $\mu_6$, killed by the odd $p$-power character. Chebotarev gives equality of the characters on $G_K$. Also $\chi(\bar u_\sigma)=\chi(u_\sigma)^{-1}$ because the norm of a scalar residue is rational. This calculation keeps the same wild character in (5) for all three curves even though the old functions and their CM characters differ.

Write $H=K(\mu_{p^n})$, $M=H L_n$. These two indicated extensions of $K$ have trivial intersection: the $p$-part of $\operatorname{Gal}(H/K)$ is fixed by conjugation, whereas conjugation acts by inversion on the odd group $\operatorname{Gal}(L_n/K)$. Equation (5) gives $B_\chi\in M$, and $x_\chi=B_\chi^{p^n}\in H^+$ has Galois transport $\sigma x_\chi=x_{\chi^{v_\sigma}}$. The mean with empty test in (3) and its nonzero limit show at least one nonzero value in the stated ranges. Formula (5) and transitivity then give **every** primitive value nonzero there. In fact this nonvanishing alone already holds uniformly for $n\ge(1+\epsilon)p$ as $p\to\infty$, by the empty test.

Since $H/K$ is abelian, a stabilizer of a single $x_\chi$ stabilizes its values at all conjugate characters. The factor in (1) is fixed at that layer and positive critical values are determined by any fixed positive power of their absolute value. Thus a stabilizer of $x_\chi$ acts as a stabilizer of the entire array of true complex $L$-values. The preceding computation proves that $K(x_\chi)=H$ for fixed $p$ and all sufficiently high odd $n$. Because it is real and $K$ is imaginary quadratic, $\mathbf Q(x_\chi)=H^+$. On $\operatorname{Gal}(M/H)=\operatorname{Gal}(L_n/K)$ the transformation of the nonzero $B_\chi$ is multiplication by the faithful sixth power of a character of order $p^n$. Hence $H(B_\chi)=M$. Since $H=K(x_\chi)\subset K(B_\chi)$, this proves (2). In particular the least exponent that can remove the anticyclotomic part of this marked sixth power is precisely $p^n$. The real marked value $B_\chi$ itself generates over $\mathbf Q$ the subfield fixed by the chosen complex conjugation in $M$: it is real and $[K(B_\chi):K]=[M:K]$. In general that real-embedded subfield has nonreal conjugates, since conjugation acts noncentrally on the nontrivial anticyclotomic factor.

For the uniform bound the stabilizer of $B_\chi$ in $\operatorname{Gal}(M/K)$ maps into the stabilizer of $x_\chi$ in $\operatorname{Gal}(H/K)$, and the kernel of this map is trivial by faithfulness on $\operatorname{Gal}(M/H)$. The latter stabilizer of $x_\chi$ has odd order prime to $p$, by exclusion of the order-two and order-$p$ elements. As $[M:K]=(p-1)p^{2n-1}$, the asserted uniform index and degree follow.

Finally the common wild character in (5) gives an exact distinction for products of actual nonzero values. For integers $t_A,t_C,t_R$, over $H$ the product $\prod_D B_{D,\chi}^{t_D}$ generates the degree
$$
          p^{\,n-\min(n,v_p(t_A+t_C+t_R))}
$$
subextension of $M/H$, using $v_p(0)=+\infty$. In particular the same-character ratio for two different curves has trivial anticyclotomic character and already lies in $H$, even though either individual sixth power generates the whole compositum for fixed $p$ high in the tower. The relative value in the signed Selmer comparison is such a ratio. This common cancellation explains why the full two-dimensional orbit for the individual primitive numerator does not imply nonvanishing of the ratio's first derivative at augmentation.
