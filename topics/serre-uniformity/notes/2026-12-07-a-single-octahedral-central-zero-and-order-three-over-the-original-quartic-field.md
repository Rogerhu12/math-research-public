# A single octahedral central zero and a third-order zero over the actual quartic field

Let $E/\mathbf Q$ be non-CM. Suppose the actual quadratic Cartan field of its exceptional nonsplit-normalizer prime $p>37$ equals the sign field $k$ of $E[2]$, that $\mathbf Q(E[2])/k$ is unramified at $p$, and that the dyadic image first escapes its nonsplit Cartan normalizer at level eight. Use the actual surjection to $S_4$ on the four lifts of the mod-four Cartan described in the [eight-line note](2026-12-07-the-first-octahedral-escape-at-eight-and-positive-central-values-at-a-genuine-pole.md). Denote its standard representation by $T$, its sign by $\delta$, the character $(2/\cdot)$ by $\eta$, and put $\gamma=\delta\eta$. Let $F$ be the quartic fixed field of a point stabilizer in this specific quotient. Its four choices are conjugate. Put $H=\mathbf Q(\mathbf P(E[8]))$, the splitting field of all cyclic eight-kernels. It contains $F,k,\mathbf Q(\sqrt2)$.

**Theorem.** If $p$ is sufficiently large and $j(E)$ has a denominator prime, there are $\gg p^{1/3}$ unordered odd principal-series pairs $\{\alpha,\alpha^{-1}\}$ on $\mathbf F_p^\times$. In each such pair there are $\gg p^{1/3}/\log p$ distinct normalized complex cuspidal weight-two eigenforms $g$ of exact level $p^2$ and trivial character for which
$$
 L(g\eta,1)\ne0,\qquad
 \operatorname{ord}_{s=1}L(g\otimes\gamma T,s)\ge2,\qquad
 \operatorname{ord}_{s=1}L(g/F,\gamma|_{G_F},s)\ge3.                   \tag{1}
$$
These forms have
$$
 \operatorname{Hom}_{G_{\mathbf Q}}(\gamma T,A_g(H)\otimes\mathbf Q)\ne0,
 \qquad
 \operatorname{rank} A_g^\gamma(F)>\operatorname{rank} A_g^\gamma(\mathbf Q).
                                                                      \tag{2}
$$
The implicit constants and the threshold for these estimates are absolute. Distinct normalized complex eigenforms are counted separately, including Galois conjugates. No bound on $d_k$ or on the conductor of the octahedral representation enters.

## Odd characters at the original pole

Choose one prime $q\mid\operatorname{den}j(E)$. The eight actual transverse Tate kernels give a nonzero $q$-adic leading term for all the active types at the same place. In the notation of the eight-line note, $q>p+1$ and the function on $\mathbf F_p^\times$ is
$$
      F_0(v)=\sum_{x^2=d+v}\zeta_p^{ax},
 \qquad (d/p)=-1,\quad a\in\mathbf F_p^\times .
$$
The sum is in the algebraic closure of its one residue field of characteristic $q$. For an odd character $\alpha$ its Mellin coefficient is half that of $F_0(v)-F_0(-v)$. The separate-parity rank argument at the end of R2074 applies with the odd sign. It gives $\gg p^{1/3}$ nonzero coefficients in this parity in that residue field. In detail, the character product expansions of degree at most three have support $O(s^3)$ if the parity has $s$ terms. Their difference produces the Fourier-inversion commutator kernel of R2074, whose restricted rank is $\gg p$ for either sign. The finite calculation only uses the square-root fibers displayed here. The factor from the eight-level marking, $2\zeta_8^{c b_0}(1\pm\zeta_8^{2c})$ with $c$ odd, is a unit at this same $q$ in both cases. Discard the bounded set with $\operatorname{ord}(\alpha^2)\le2$ and identify inverse pairs. For every genuine $g$ in each resulting principal series the eight-line theorem gives
$$
   \operatorname{Hom}_{G_{\mathbf Q}}(\gamma T,A_g(H)_{\mathbf Q})\ne0,
   \qquad L(g\eta,1)L(g\otimes\gamma T,1)=0.                            \tag{3}
$$
Both factors in (3) have root number $+1$. In particular the scalar twist on all these odd types is the fixed $\eta$, even if the field of the original curve varies.

## A uniform Hecke moment for the scalar factor

Fix one of the odd characters. Use the normalized newforms $h$ of $S_2(\Gamma_0(p),\alpha^2)$ and set $g=h\otimes\bar\alpha$. The primitive nebentypus at $p$ makes the full space new. Its local component has one unramified character and one character of conductor $p$. The twist is new of conductor $p^2$ with inertial pair $\{\alpha,\alpha^{-1}\}$. Twisting is injective among the normalized systems for a fixed $\alpha$. At every $n$ prime to $p$, $a_n(g)=\bar\alpha(n)a_n(h)$; the local Euler factor of $g$ at $p$ is one. We put $\lambda_m(g)=a_m(g)/\sqrt m$, which is real. The coprime quadratic twist formula gives conductor $(8p)^2$ and root number $+1$ for $g\eta$. The exact two equal Mellin halves at the center give
$$
  L(g\eta,1)=2\sum_{n\ge1}\eta(n)\bar\alpha(n)
               \frac{a_n(h)}n\exp(-2\pi n/(8p)).                       \tag{4}
$$
The Dirichlet characters at nonunits are extended by zero. This formula also includes the ramified Euler factor one at two.

Use Petersson norms with the usual unnormalized hyperbolic measure at level $p$ and weights $w_h=(4\pi\langle h,h\rangle)^{-1}$. For $m=1$, a product of two distinct odd primes different from $p$, or the square of one such prime, write
$$
  L_m=\sum_h w_h\lambda_m(g)L(g\eta,1)
    =\frac{2\eta(m)}{\sqrt m} e^{-2\pi m/(8p)}
      + O\left(\sqrt{m/p}\right).                                     \tag{5}
$$
All constants are absolute. To see the uniformity insert (4) in the Petersson formula using $\overline{\lambda_m(g)}$, equal to $\lambda_m(g)$. The diagonal phases cancel. The off-diagonal with $c\equiv0\bmod p$ contains the twisted Kloosterman sum $S_{\alpha^2}(m,n;c)$ up to switching the arguments or conjugating the character. It satisfies
$$
 |S_{\alpha^2}(m,n;c)|\ll \tau(c)\sqrt c\,(m,c)^{1/2}.                 \tag{6}
$$
Away from $p$ use the usual Weil prime-power bound with $(m,n,c)$. At $p$ to the first power the mixed Kummer and additive sum over the multiplicative group has bounded conductor and is bounded by $O(\sqrt p)$, including $p\mid n$ since $p\nmid m$. At $p^v$, $v\ge2$, the character is constant on the principal unit group. For $v=2u$ sum first over the lifts $z=z_0+t p^u$ of each unit modulo $p^u$. The inner additive sum vanishes unless $m z_0^2=n\bmod p^u$ and in the surviving classes contributes $p^u$. There are at most two classes because both arguments must then be units and $p$ is odd. For $v=2u+1$ first sum over lifts modulo $p^{u+1}$ to impose the same congruence modulo $p^u$. For each root modulo $p^u$ the remaining $p$ lifts contribute a quadratic Gauss sum, its quadratic coefficient $n z_0^{-3}$ a unit. The bound is $2p^{u+1/2}$. Unit factors introduced by Chinese remaindering preserve the argument.

The Bessel bound $|J_1(x)|\ll x$ reduces the full error to
$$
 \ll\sqrt m\sum_{n\ge1} e^{-2\pi n/(8p)}
       \sum_{p\mid c}\frac{\tau(c)(m,c)^{1/2}}{c^{3/2}}.
$$
The inner sum is $O(p^{-3/2}\sum_{d\mid m}\tau(d)/d)=O(p^{-3/2})$. Indeed $p\nmid m$, and after setting $c=pb$ one may bound $(m,b)^{1/2}$ by $\sum_{d\mid(m,b)}\sqrt d$ and use $\tau(dv)\le\tau(d)\tau(v)$. This proves (5), with absolute convergence also in weight two.

Take all primes $r\in (R/2,R]$, $R=p^{1/3}$, numbering $k\asymp R/\log R$. Consider the real symmetric matrix
$$
 M_{rs}=\sum_h w_h L(g\eta,1)\lambda_r(g)\lambda_s(g)
       =L_{rs}+\mathbf 1_{r=s}L_1 .
$$
The equality is the ordinary Hecke relation with trivial central character. By (5) its trace is $(2+o(1))k$, its diagonal is uniformly bounded and its off-diagonal entries are $O(R^{-1}+R/\sqrt p)$. Thus
$$
 \|M\|_{\rm HS}^2\ll k+k^2(R^{-1}+R/\sqrt p)^2\ll k .
$$
Cauchy–Schwarz on its real eigenvalues gives $\operatorname{rank}M\gg k$. Each $h$ with nonzero scalar central value contributes at most one to this rank. Consequently every specified odd physical pair supplies $\gg p^{1/3}/\log p$ different eigenforms with $L(g\eta,1)\ne0$. This estimate uses neither positivity of the individual central values nor an integral Hecke projector. Combining with (3) and its positive root gives the first two assertions of (1). The octahedral spin $\vartheta$ of the eight-line note satisfies $\operatorname{Ad}^0\vartheta=\delta T$. Its adjoint lift is cuspidal since the spin is nondihedral; the $GL_2$ by $GL_3$ Rankin–Selberg function is holomorphic at the center. Thus the order assertion is for the actual analytic function.

## The quartic field of the same four letters

Artin induction from its $S_3$ point stabilizer gives $\operatorname{Ind}_{G_F}^{G_{\mathbf Q}}\mathbf 1=\mathbf 1\oplus T$. Therefore
$$
 L(g/F,\gamma|_{G_F},s)=L(g\gamma,s)L(g\otimes\gamma T,s).
$$
This is the equality of the Euler factors of the restricted representation, including the bad factors by induction. It also gives continuation at the center. Here $\delta(-1)=-1$, $\eta(-1)=+1$, $p\nmid\operatorname{cond}\gamma$, and $w(g)=+1$. The coprime quadratic twist formula gives $w(g\gamma)=\gamma(-p^2)=-1$. This supplies the additional order of vanishing in (1). On the actual rational Mordell–Weil module, Frobenius reciprocity identifies the increase in rank from $\mathbf Q$ to $F$ after twisting by $\gamma$ with the multiplicity of $\gamma T$, which is positive by (3). This proves (2). The count over the distinct unordered finite types is $\gg p^{2/3}/\log p$. It is a necessary analytic and arithmetic consequence of one denominator prime; an exclusion of the point would require an upper bound or a further nonvanishing input for these same octahedral factors.

The single-parity argument is in R2074, final section. The cusp calculation, original octahedral spin and the rank implication are proved for this marking in the eight-line note linked above. For the adjoint lift see [Gelbart and Jacquet, *A relation between automorphic representations of GL(2) and GL(3)*](https://doi.org/10.24033/asens.1355).
