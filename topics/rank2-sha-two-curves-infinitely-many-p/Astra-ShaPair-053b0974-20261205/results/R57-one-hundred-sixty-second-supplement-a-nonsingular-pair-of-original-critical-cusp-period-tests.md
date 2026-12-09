# A nonsingular pair of critical cusp-period tests on the two original quadratic twists

**Status: proved intermediate result on the actual critical cusp functional.** The nonsingular auxiliary block does not prove that either of the two original untwisted readings is nonzero for infinitely many study primes.

Let $E_d:y^2=x^3-d^2x$ and $K=\mathbb Q(i)$. At a sufficiently large good split prime $p=\pi\bar\pi$, take the connected primary $\pi$ and the plus critical eigensymbol $\Phi$ of $E_1$ at $U_p=\pi$. Keep its normalization from [the level-32 critical-slope comparison](https://github.com/Rogerhu12/math-research-public/commit/ce0ad75a4949a11a1717bd636a9319608c5aaaf3). For a symbol $v$ of weight-zero distributions, write
$
 I_h(v)=v(\{0\}-\{\infty\})
       \big({\bf1}_{\mathbb Z_p^\times}(z)\langle z\rangle^h\big),
 \qquad L(v)=\left.\frac{d^2 I_h(v)}{dh^2}\right|_{h=0}.
 \tag{1}
$
The test is zero off the units. Thus $L(\Phi)=1$. Use the unnormalized translation operators
$
 A=R_{\chi_{137}},\qquad B=R_{\chi_{876}},\qquad
 R_{\chi_D}v=\sum_{a\bmod D}\chi_D(a)\,v|u(a/D),\qquad
 u(t)=\begin{pmatrix}1&t\\0&1\end{pmatrix}.
$
Here the characters are primitive of the indicated positive fundamental discriminants. Define $x=L(A\Phi)$, $y=L(B\Phi)$ and $t=L(AB\Phi)$ in $\mathbb Q_p$. It is the two numbers $x,y$ whose nonvanishing gives finiteness of the corresponding usual primary group in the cited comparison. The following theorem supplies two further tests on each of those very same eigensymbols with the same fixed cusp and the same log test.

With rows and columns in the order $1,A,B,AB$, put $H_{ij}=L(R_i R_j\Phi)$, taking $R_1=1$. Then $t\ne0$ and the complete matrix is
$
 H=
 \begin{pmatrix}
 1&x&y&t\\
 x&160&t&116y\\
 y&t&1280&1280x\\
 t&116y&1280x&204800
 \end{pmatrix}.
 \tag{2}
$
In particular the restriction to rows and columns $A,B$ has determinant $204800-t^2$. For every sufficiently large $p\equiv5\pmod8$, this determinant is nonzero in $\mathbb Q_p$. No finiteness condition on either original Tate–Shafarevich group is needed. If $x=y=0$ at such a prime, the full matrix has determinant $(204800-t^2)^2\ne0$. Equivalently, any rank bound of at most three for this particular matrix, at even one such prime, would give a nonzero original reading there. No such upper bound is assumed or obtained below.

## The local Euler factors in the critical cusp functional

The translations commute and act through a finite group on each original orbit since integral translation fixes $\Phi$. For a primitive real even quadratic character of conductor $D$, Fourier transformation on $\mathbb Z/D$ gives, as an identity on the orbit,
$
 R_{\chi_D}^2 v
     =D\prod_{\ell\mid D}(1-e_\ell)v,\qquad
 e_\ell v=\frac1\ell\sum_{a\bmod\ell}v|u(a/\ell).
 \tag{3}
$
Indeed the primitive Fourier coefficients are $\chi_D(b)\tau(\chi_D)$ with $\tau(\chi_D)^2=D$, and the others vanish. The multiplier of $\prod(1-e_\ell)$ is the indicator of the primitive frequencies. This includes the conductor-$4$ dyadic factor at $D=876$.

Suppose $\ell\nmid p$ is a good spherical place for $v$, the central character is trivial and $T_\ell v=a_\ell(v)v$. Set $s_\ell=\mathrm{diag}(\ell,1)$. In the weight-zero action central scalar matrices act trivially, so the spherical cosets $\left(\begin{smallmatrix}1&j\\0&\ell\end{smallmatrix}\right)$ together with $s_\ell$ give the identity in the tame-level tower
$
 e_\ell v=\ell^{-1}\big(a_\ell(v)\,v|s_\ell-v|s_\ell^2\big).
 \tag{4}
$
For example, the first group of cosets factors on the right as $u(j/\ell)\mathrm{diag}(1,\ell)$ and $\mathrm{diag}(1,\ell)^{-1}$ acts as $s_\ell$. Both diagonal matrices fix the two endpoints of (1). Their actions on $z$ are respectively $z/\ell$ and $z/\ell^2$, leaving the unit condition unchanged. Consequently
$
 I_h((1-e_\ell)v)=
 \left(1-\frac{a_\ell(v)}{\ell}\langle\ell\rangle^{-h}
        +\frac{1}{\ell}\langle\ell\rangle^{-2h}\right)I_h(v).
 \tag{5}
$
This is an identity of the actual even Mellin germs. It uses the unaveraged cusp path, while the spherical back-trace used to prove nonvanishing of the whole translated vector gives a different local factor. The $e_\ell$ commute; the good spherical eigenvalue at a second prime remains that of $v$ after a depletion at the first. This also follows by viewing the right side of (4) as two degeneracy maps away from that second prime. At $2$, the original vector and its odd-conductor twists have $U_2=0$, hence $e_2v=0$ by the same factorization of the two upper-triangular cosets with no $s_2$ coset. The primitive twist by $876$ has already been identified at its minimal tame level with the signed quarter-translation at $2$ followed by the twist of odd conductor $219$.

For $v=\Phi,A\Phi,B\Phi$, both $I_0(v)$ and $I'_0(v)$ are zero. This follows from the explicit logarithm and the full anticyclotomic factor at the reverse Katz centre in the critical-slope comparison. Hence the multiplier contributing to $L((1-e_\ell)v)$ in (5) is exactly $(\ell+1-a_\ell(v))/\ell$. In particular this assertion holds in characteristic zero even if $L(v)=0$.

At the three odd old primes, the untwisted eigenvalues are
$
 a_{137}=-22,\qquad a_3=0,\qquad a_{73}=-6 .
$
These follow from the primary Gaussian generators $-11+4i$, $-3+8i$ at the split primes and inertness of $3$. The actual primitive characters satisfy $\chi_{876}(137)=-1$, $\chi_{137}(3)=-1$, $\chi_{137}(73)=1$, by quadratic reciprocity, or direct modular exponentiation. Thus (3)–(5) give
$
\begin{aligned}
 L(A^2\Phi)&=(138+22)L(\Phi)=160,\\
 L(B^2\Phi)&=876\,\frac{4}{3}\frac{74+6}{73}L(\Phi)=1280,\\
 L(A^2B\Phi)&=(138-22)L(B\Phi)=116y,\\
 L(AB^2\Phi)&=876\,\frac{4}{3}\frac{74+6}{73}L(A\Phi)=1280x.
\end{aligned}
$
For $A^2B^2$ perform the three mutually disjoint good depletions at $137,3,73$ on $\Phi$, with the dyadic factor acting as the identity on $\Phi$. The product of the multipliers at zero is $160\cdot1280=204800$. This proves every entry in (2).

## The fixed rank-zero crossing

Since $137$ and $876$ are relatively prime, Chinese remaindering in the actual translations gives
$
 AB\Phi=\chi_{137}(876)\chi_{876}(137)\,R_{\chi_{120012}}\Phi
       =R_{\chi_{120012}}\Phi,\qquad 120012=4\cdot30003 .
 \tag{6}
$
Both constants before the second equality are $-1$. The twisted vector is genuinely nonzero in the minimal packet of $E_{30003}$: first use the same $\chi_{-4}$ quarter-translation at $2$ as for $876$ in the level-32 comparison, then the odd primitive character of discriminant $-30003$, whose conductor $3\cdot73\cdot137$ is coprime to $32p$. The quarter-translate is nonzero and retains the spherical system of $E_1$ at those three primes. The primitive Fourier projection on their common orbit has nonzero spherical back-trace at each prime by equation (7) of the cited comparison. Twisting the unramified local parameter at each odd conductor prime gives conductor exponent two there, and the unramified odd-conductor twist preserves the dyadic exponent five. Thus the resulting tame level is $32\cdot30003^2$. The overall sign is plus, and the selected root is $\chi_{120012}(p)\pi$; one-dimensionality of the true critical sign eigenspace applies just as for the two factors.

For completeness, $30003=3\cdot73\cdot137$ is squarefree. Define $r_b(n)$ to be the number of integral triples with $2X^2+Y^2+bZ^2=n$. For $n=30003$, the eight subtotals by $|Z|$ modulo $8$ are
$
\begin{array}{c|rrrrrrrr|r}
 b&0&1&2&3&4&5&6&7&\mathrm{sum}\\\hline
 8&40&24&80&48&88&88&64&48&480\\
 32&32&48&24&24&8&32&64&40&272 .
\end{array}
$
To reproduce the finite check, start with eight zeros, run nonnegative integers $Z$ while $b Z^2\le n$, and for each run nonnegative $X$ while $2X^2+bZ^2\le n$. Set $Y=\lfloor\sqrt{n-bZ^2-2X^2}\rfloor$. When equality $Y^2=n-bZ^2-2X^2$ holds, add $(2-{\bf1}_{X=0})(2-{\bf1}_{Y=0})(2-{\bf1}_{Z=0})$ to bin $Z\bmod 8$. This gives $2r_{32}(30003)-r_8(30003)=64$. The odd squarefree central-value formula in [Tunnell, *A classical Diophantine problem and modular forms of weight $3/2$*, Invent. Math. 72 (1983), Theorem 3 and its ternary coefficient](https://doi.org/10.1007/BF01389327) proves $L(E_{30003},1)\ne0$. This uses the unconditional direction.

Therefore the connected Katz measure at the ordinary arithmetic character of this curve is nonzero by interpolation (both ordinary Euler factors are nonzero at a good split $p$). [Agboola, Theorem A(a)](https://doi.org/10.1007/s00208-010-0533-3) gives a simple reverse zero. Its sign $W=+1$ follows already from the nonzero complex value, so the Agboola–Howard anticyclotomic factor and the Lei–Loeffler–Zerbes comparison in the level-32 result apply to this curve. They turn that reverse derivative into the nonzero second cyclotomic moment of the very vector (6). This proves $t\ne0$. No absolute $(p,d)$-dependent Kato period is canceled between different curves: all entries in (2) are measured on the one fixed rational symbol $\Phi$ with the same (1).

## Rank and its scope

For $p\equiv5\pmod8$, $2$ is a nonsquare in $\mathbb Q_p$. Since $204800=2\cdot320^2$ and $t\in\mathbb Q_p$, the $A,B$ block is nonsingular. This gives linear independence of the two original period functionals on the specified two-dimensional space of tame translates. Via $\Phi=\Theta_0^*\Psi$, each entry is also twice the corresponding first-logarithm test $\mathbf1_{\mathbb Z_p^\times}(z)\log_p\langle z\rangle/z$ on the genuine companion symbol, with the translations acting on both the path and the test. If $x=y=0$, simultaneous permutation of rows and columns splits (2) into its $1,AB$ and $A,B$ blocks, both of determinant $204800-t^2$. In particular the full Hankel pairing then detects all four translates. Here the products $R_iR_j$ are compositions of additive translation operators on the symbol. The rank of convolution by four scalar Mellin values on the group of quadratic characters is a different invariant. The common tame Hecke module itself already separates all four vectors for $p>13$. At $5,13$ the good eigenvalues of $E_1$ are $-2,6$, from the primary Gaussian generators $-1+2i$ and $3+2i$. The values of $\chi_{137}$ there are $-1,-1$, and those of $\chi_{876}$ are $1,-1$. Thus the four rows have respective $(T_5,T_{13})$ eigenvalues $(-2,6),(2,-6),(-2,-6),(2,6)$. On their span the four polynomials $(1\pm T_5/2)(1\pm T_{13}/6)/4$ are the separate projectors. Their existence is independent of the two original Selmer coranks and precludes a dimension bound obtained merely from that common-level span. An upper bound for the rank of the *period matrix* under simultaneous failure would require a further relation on the specified cusp functional. The criterion for the original curves remains $x\ne0$ or $y\ne0$.

## The normalization and columnwise character indexing

The scale $L(\Phi)=1$ is rational over $\mathbf Q_p$, with no integral-basis assertion. For $p\equiv5\pmod8$, $p>5$, the preceding determinant has valuation $0$ if $v_p(t)\ge0$, and $2v_p(t)$ if $v_p(t)<0$. Thus the unconditional assertion is nonsingularity over $\mathbf Q_p$.

There is an explicit way to see why grouping by the product of two quadratic characters does not preserve the rank of this Hankel matrix. Index the four labels by the Klein four group, and form the array $H'_{k,i}=H_{i,ik}$. Direct substitution into (2) gives
$$
 H'=\operatorname{diag}(1,x,y,t)
 \begin{pmatrix}
 1&160&1280&204800\\
 1&1&1280&1280\\
 1&116&1&116\\
 1&1&1&1
 \end{pmatrix}.
$$
The displayed constant determinant is $29911352685\ne0$. Consequently, when $x=y=0$ and $t\ne0$, this array has rank two while $H$ has rank four at the primes under discussion. The reindexing depends on the column; it is not a simultaneous change of a row basis. No bound for $H$ follows just by counting nonzero product-character rows in $H'$.

The complete ternary counts and the five elliptic Frobenius traces used in the proof were independently recomputed by the root session at 2026-12-09 04:14:40 UTC. The counts are an exact finite certificate for the fixed rank-zero reference curve. They are not a finite sample offered as an infinitude argument.
