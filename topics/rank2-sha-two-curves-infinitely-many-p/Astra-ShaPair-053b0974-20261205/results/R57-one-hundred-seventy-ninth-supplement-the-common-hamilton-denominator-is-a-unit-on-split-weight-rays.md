# The common Hamilton denominator is a unit on every sufficiently large split weight ray

Use R176's fixed $S=\{2,3,73,137\}$, Hecke character $\psi_1$ of $E_1:y^2=x^3-x$, Néron differential, square lattice, and actual $S$-depleted elliptic function
$$
 G(w)=\sum_{z\ne0}\frac{\varepsilon_1(z)^2}{(\bar z-wz)^2},\qquad
 g_t=(D_0^{2t}G^\circ)(y_0).
$$
Write $\pi_{\rm c}$ for the circular constant. Take a fixed positive rational integer $M$ supported on $S$ and divisible by the old character modulus, with prime divisors exactly $S$, and take $\mathfrak f=(M)$. The finite character is extended by zero at all ideals meeting $\mathfrak f$. Let $\Omega$ be the real period used in R176. In Bannai–Kobayashi, §3.3, fix once the auxiliary CM elliptic curve over the ray class field of $\mathfrak f$ coming from their character of exact conductor $\mathfrak f$, together with an algebraic invariant differential, and write its period lattice as $\Gamma=\mathfrak f\Omega_B$. This auxiliary curve need not initially be the original $E_1$. Both curves have full multiplication by $\mathbf Z[i]$ and $j=1728$, so an isomorphism over $\overline{\mathbf Q}$ identifies their invariant differentials up to a fixed nonzero algebraic scalar. The Gaussian ideal generators give only additional algebraic factors. Hence $\Omega_B/\Omega$ is a fixed nonzero algebraic number. Fix these choices before choosing $p$, and exclude their finitely many bad reduction or nonprimitive-differential primes. Keep the ratio throughout. In the following $t$ ranges over the nonnegative multiples of four.

**The undivided derivative.** Define the algebraic Hecke character
$$
 \varphi_t((z))=\varepsilon_1(z)^2 z^{2t+2}\bar z^{-2t},
 \qquad
 b_t=\frac{(2t+1)!\,\pi_{\rm c}^{\,2t}}
                {\Omega_B^{4t+2}}\,L_{\mathfrak f}(\varphi_t^{-1},0).
$$
The character on ideals is well-defined since $\varepsilon_1(u)=u^{-1}$ for a Gaussian unit $u$ and $u^{4t}=1$. The value $\varepsilon_1(z)^2$ is real and unchanged under conjugation, including the zero extension. Differentiating the Cayley expression and replacing $z$ by $\bar z$ gives
$$
 \partial_w^{2t}G(0)
 = (2t+1)!\sum_{z\ne0}
             \varepsilon_1(z)^2\,\frac{\bar z^{2t}}{z^{2t+2}}
 =4(2t+1)!\,L_{\mathfrak f}(\varphi_t^{-1},0).
 \tag{1}
$$
For a justification at the conditional convergence boundary, insert $(Nz)^{-s}$ first for $\Re(s)>0$ in the differentiated lattice sum. The four generators of each principal ideal give the same term there, and the identity extends to $s=0$. Equivalently use the old periodic complete-cell sum. The weight $\varepsilon_1^2$ has mean zero by multiplication by $i$; after cancellation of the constant part within each cell the summand and its first spatial derivative have orders $O(|z|^{-2})$ and $O_t(|z|^{-3})$. The same bound $O_t(|z|^{-3})$ for the complete cell is uniform for $0\le s\le1$ outside a fixed ball. This gives the same value at $s=0$ as (1).

In particular $G(0)\ne0$. This follows from the same depleted norm as in R176, at weight two. Explicitly, the adjoint factor for $\mathrm{AI}(\psi_1)$ consists of $\chi_{-4}$ and $\mathrm{AI}(\psi_1^2/N)$. The Rankin residue at $s=1$ of the complete series of squared Fourier coefficients of $f_1^S$ is a positive constant times its Petersson norm. After extracting the simple zeta pole, all factors besides the last Hecke factor are finite and nonzero. At unramified omitted primes every unitary Euler root has absolute value one, and the Euler argument is $N\mathfrak l^{-1}$. At $2$ the ramified local factors are finite and nonzero there as well. The Hecke factor or its conjugate is $L_{\mathfrak f}(\varphi_0^{-1},0)$. This also follows from the nonvanishing at one for the nontrivial unitary Hecke character $\varphi_0^{-1}N$.

There is no variable binomial or factorial in the comparison of the two algebraic normalizations. In the fixed R176 Cayley/de Rham frame $w=k_0(2\pi_{\rm c}i/\Omega^2)s$, the constant relating the algebraic weight-two section to the affine-cone tube function is independent of $s$. Consequently
$$
 \frac{g_t}{g_0}
 =\left(k_0\frac{2\pi_{\rm c}i}{\Omega^2}\right)^{2t}
          \frac{\partial_w^{2t}G(0)}{G(0)},\qquad
 g_t=\frac{g_0}{b_0}
        \left(2i k_0\frac{\Omega_B^2}{\Omega^2}\right)^{2t} b_t .
 \tag{2}
$$
In the ratios the same factor $(2t+1)!$ comes from differentiating the exponent $-2$ in (1) and from the critical-value normalization in $b_t$. Algebraicity of $b_0$ follows, for example, by writing the old lattice sum as the finite character combination of $e^*_{0,2}$ on the fixed Néron lattice in the Eisenstein–Kronecker algebraicity theorem (Bannai–Kobayashi, Corollaries 2.10–2.11). Thus $g_0/b_0$ and the base of the power in (2) are fixed nonzero algebraic numbers.

**The two Euler factors and the weight congruence.** Take a split prime $p=\pi\bar\pi$ outside $S$, where $\pi$ is primary and a uniformizer of the selected embedding. Both $\pi$ and $\bar\pi$ have $\varepsilon_1=1$. Equip the fixed auxiliary CM curve, whose chosen differential is primitive outside the fixed excluded set, at this good ordinary place with the formal group isomorphism to $\widehat{\mathbf G}_m$ over the completed maximal unramified extension. Its differential period $\Omega_p$ is a unit, since the linear coefficient of the isomorphism between the two smooth formal groups is a unit. Fix this one period at all the weights being compared for that $p$. In [Bannai–Kobayashi, Duke Math. J. 153 (2010), §3.3, Theorem 3.11](https://arxiv.org/pdf/math/0610163) the infinity parameters are $k=2t+2,l=2t$, the local finite character is trivial, its Gauss factor is $1$, and the sign $(-1)^{k+l-1}$ is $-1$. Separating the omitted $\bar{\mathfrak p}$ Euler factor gives exactly
$$
 {\cal L}_{p,\mathfrak f}(\varphi_t)
 =-\Omega_p^{4t+2}
     \left(1-\frac{\pi^{2t+2}}{p\bar\pi^{2t}}\right)
     \left(1-\frac{\pi^{2t}}{\bar\pi^{2t+2}}\right)b_t .
 \tag{3}
$$
For $t>0$ the two factors are $1$ modulo the maximal ideal. At $t=0$ they are $1-\pi/\bar\pi$ and $1-\bar\pi^{-2}$. The latter is also a unit for all sufficiently large split $p$: writing $\pi=m+ni$ gives $\bar\pi\equiv 2m\bmod\pi$ and $|2m|\le 2\sqrt p<p-1$ for $p>7$. The even rational integer $2m$ is therefore neither $1$ nor $-1$ modulo $p$. The argument with the two places exchanged gives the same assertion for the opposite embedding.

Let now $p-1\mid t$, $t>0$, and put $h=1+v_p(t)$. The two continuous $p$-adic avatars on the ray class group satisfy
$$
                     \varphi_t^{(p)}\equiv\varphi_0^{(p)}\pmod {p^h}.
$$
On ideals prime to $\mathfrak f p$ their ratio is $(z/\bar z)^{2t}$ with both $z,\bar z$ in $\mathbf Z_p^\times$ at the chosen embedding. This proves the congruence by density. The Katz measure is integral on this group. In the construction of §3.3, Definitions 3.8–3.9, take each of the finitely many ray class representatives prime to $p$. The ordinary formal theta measure is integral there, its two unit restrictions remove the possible poles by Proposition 3.5, and the changes $x\mapsto N\mathfrak a\,x$, $y\mapsto N\mathfrak f\,y$ involve $p$-units. The remaining factor $\Omega_p x^{-1}$ is integral on the unit locus. Therefore
$$
        {\cal L}_{p,\mathfrak f}(\varphi_t)
              \equiv{\cal L}_{p,\mathfrak f}(\varphi_0)\pmod {p^h}.
 \tag{4}
$$
Since $b_0$ is a fixed nonzero algebraic number, exclude its finitely many nonunit primes, as well as those of the two fixed constants in (2). Equations (3) at $t=0$, (4), (3) at $t>0$, and (2), in that order, give
$$
                  v_{\mathfrak P}(b_t)=v_{\mathfrak P}(g_t)=0 .
 \tag{5}
$$
This holds at every algebraic place $\mathfrak P$ over the selected Gaussian place, and also at every place over its conjugate. For the first assertion the ordinary construction and (3) can be run with any extension of the same embedding of $K$ to $\overline{\mathbf Q}\hookrightarrow\mathbf C_p$. This selects the place at which the fixed algebraic numbers are read. Its ordinary Néron period may change, but remains a unit. The excluded primes of the fixed constants are excluded at all their conjugate places at once. For the other Gaussian place use complex conjugation: the series $\partial_w^{2t}G(0)$ is real by the reindexing $z\mapsto\bar z$ and the reality and conjugation invariance of the coefficient. If $\Omega_B$ is not itself real, its ratio to the chosen real period is algebraic; hence after multiplication by the power $2t+1$ of a fixed algebraic scalar, $b_t$ is real. Thus conjugating the Gaussian embedding does not alter the asserted valuation outside finitely many fixed primes.

Thus R176's fixed common multiplier $Y_t=N^{C(2t+1)}g_t$ is a unit at every sufficiently large split study prime on its full weight ray. The original conditional lower bound for the integral common numerator there is $3(1+v_pt)$, and its unconditional bound is $2(1+v_pt)$. The normalization keeps both $S$-depletions and every old label. It gives no nonvanishing or upper bound for that numerator.


## Independent checks of the original normalization

The root and the global reviewer independently read Bannai–Kobayashi, §3.3, Definitions 3.8–3.9 and Theorem 3.11 in the author manuscript, including the displayed formula on printed p.44 and the convention for the trivial local Gauss factor on p.45. The extra omitted Euler factor is the one at $\bar{\mathfrak p}$, so it is $1-\varphi_t(\bar{\mathfrak p})^{-1}$, exactly as in (3). With discriminant $-4$, the factor $(2\pi_{\rm c}/\sqrt{d_K})^{2t}$ is $\pi_{\rm c}^{2t}$; the factorial is $(2t+1)!$. Definitions 3.8–3.9 give the full finite sum of ray-class integrals, not an average divided by a changing group order.

The ordinary period is a unit for each selected embedding, by the formal-group isomorphism in §3.3. No congruence between $\Omega_p^{4t+2}$ and $\Omega_p^2$ is asserted or needed: the congruence is between the characters integrated against one fixed integral measure, and the period is used only as a unit in (3). The comparison (2) uses fixed algebraic constants and retains the two matching undivided factorials. Equation (5) therefore removes the study-place contribution $2v(Y_t)$ in R176 on these rays. It does not remove the archimedean size or the other finite-place costs of the integral determinant, nor does it establish that determinant's nonvanishing.
