# Decorated central windings and the two normalized square roots

**会话核验：2026-11-30。** 承接[真整Wp格与三权投影](R1082-integral-fixed-weight-components-before-division-by-p2.md)及[中央零/两p²整除](R1082-central-winding-zero-and-two-separate-p2-contents.md)。根核带Sym^(2r)标签的两端det配对、完整尖点补偿、同一个middle格参考单位，以及Sirolli–Tornaría Theorem 9.2、Proposition 2.3、§6.6–6.7原文的全部type条件、平方指数和系数域。两指定系数的非零仍须另证。

Let $q=137$, $N=32p$, $\chi=\chi_{137}$, $\epsilon=\chi_{-8}$ and let $r=1,2$. Use the normalized higher weight, Hecke localizations, cusp orientations, and full two-term trace in (51)–(57). Write $h_r=h_{p,r}$ for the $p$-new form of weight $2r+2$, $W_p=(-1)^r$, $W_{32}=-1$ in that localization. The completion of its coefficient field at the specified place is $\mathbf Q_p$: both $W_p$ summands have two dimensions in proper cohomology and one in holomorphic forms, including coefficient embeddings. The integral Hecke operators consequently act by elements of $\mathbf Z_p$ on the corresponding rational eigensystem. We exclude the fixed finite set of small primes and period divisors already allowed in the winding construction.

**The intersection identity.** For $s$ of denominator prime to $p$ put $v_s=(s,1)$, $v_\infty=(1,0)$ and $P_s=v_s^rv_\infty^r$ in $L=\operatorname{Sym}^{2r}\mathbf Z_p^2\det^{-r}$. Equip the arc $\{s,\infty\}$ with this coefficient. Write $w_{\chi,r}$ and $w_{-,r}$ for the paths with the same respective weights as the two central windings and $w_{0,r}$ for the single path starting at zero. The upper triangular determinant-normalized matrix $\left(\begin{smallmatrix}a&b\\0&d\end{smallmatrix}\right)$ carries $P_s$ to $P_{(as+b)/d}$, since the two factors scale by $d$ and $a$. Thus the central coordinate change, ordinary Hecke paths and the integer translations of the two winding packets retain all labels and multiplicities. On coefficients normalized in this way the positive homological correspondence acts by $T_\ell/\ell^r$ on the holomorphic eigenform.

Normalize the symmetric-power pairing by the symmetrization of the product of determinants and multiply it by $\binom{2r}{r}$. Take an interior crossing from (51), with source endpoint $s=x_0/y$, target endpoint $t/8$ and returning $\gamma=\left(\begin{smallmatrix}A&B\\C&D\end{smallmatrix}\right)$. Set $u=8A-tC$, $v=Cx_0+Dy$, $x=1-uv/(8y)$. Then
$$
 \det(\gamma v_s,v_{t/8})\det(\gamma v_\infty,v_\infty)=x,\qquad
 \det(\gamma v_s,v_\infty)\det(\gamma v_\infty,v_{t/8})=x-1 .
$$
The determinant-one Plücker relation gives their difference one. The normalized coefficient pairing is consequently
$$
 \sum_{i=0}^r\binom ri^2 x^i(x-1)^{r-i}=P_r(x),
$$
where $P_r$ is exactly the polynomial of (56). At the crossing in either of the two branches $x=4pn/Y$, retaining *both* $Y=q\ell^j$ and $Y=\ell^j$. This proves that the weighted interior intersections of the complete Hecke shell equal $2c_r(\ell^j)/\ell^{jr}$ minus the zero-$n$ contribution. The latter is $2(-1)^r g(0)a(\ell^j)$: only the $V_{4p}g$ zero term occurs and $P_r(0)=(-1)^r$. The exclusion of multiples of $\ell$ in (51) telescopes exactly because $x$ and the complete pairing are invariant on dividing the two variables there by $\ell$.

Here are details of the cusps when using this identity for the actual cuspidal projector. Work on the surface with small cusp disks removed. Its circle at a cusp has coefficients with monodromy conjugate over $\mathbf Q$ to $T^w$, $T=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$. A path ending at the cusp has a coefficient with the cusp-line factor to exponent $r$, so after transport to infinity it is in the span of $e_i=X^{2r-i}Y^i$ with $0\le i\le r$. This space lies in the image of $T^w-1$ over $\mathbf Q$ for $r>0$ because $r<2r$. Hence the complete two paths can be capped absolutely over $\mathbf Q$. Choices of caps differ by boundary invariants, which are in the radical of absolute intersection. The two sets of initial cusp disks (odd and 8 denominators) are disjoint from each other and from infinity. At the shared infinity, take the source caps on the boundary circle at larger height and count their crossings with the terminal arms of the target. The labels $P_s$ have middle coordinate one and no coefficient at indices $>r$. The total of the source degrees at infinity is zero, so its total cap obstruction has indices $<r$. One can choose an initial compensator in indices $\le r$ by the same triangular $T-1$ calculation at width one. Transport in that subspace leaves the middle coordinate fixed, and the only contribution to its pairing with $P_t$ is $(-1)^r$ times its middle coordinate. A whole-circle integration constant pairs against the sum of all target weights, zero. Thus the cusp correction equals $(-1)^r$ times the ordinary signed prefix-sum correction of (59), independent of each Hecke denominator when $\ell\equiv1\bmod 8q$. Over the whole shell it is a fixed multiple of $j+1$. No $p$-integrality of an unlocalized cap at the other cusps is needed. After the non-Eisenstein integral projection the maps between relative, proper and absolute classes are isomorphisms onto the physical parts, by the boundary computation for $L$ in (57). The canonical localized class of a relative path is used also for the single reference path $w_{0,r}$.

Apply the simultaneous approximation of (57) to these identities, now to any desired precision. For fixed $p$ the rational comparison of the cap with the full local lattices costs at most a fixed power of $p$, which is included before choosing the approximating prime. The $j+1$ corrections lie in the degree character to this precision and are removed by the root at 2. On the physical block the component with the opposite Fricke sign contributes zero: pairing $w_{\chi,r}$ with its holomorphic form gives the central positively twisted $L$-value, whose sign is $-1$ there, since $\chi(-N)=1$. The antiholomorphic coefficient also vanishes. Equivalently keep both signs until after applying the first identity. For the remaining sign write $e_r^+$ for the physical projector followed by $W_p=(-1)^r$. In the common orientation the resulting exact formula is
$$
 d_r=\tfrac12\binom{2r}{r}\langle e_r^+ w_{\chi,r},e_r^+ w_{-,r}\rangle .
$$
Every pairing here uses the normalized determinant twist and the actual transport at both ends.

**The units at the untwisted winding.** Define
$$
 c_r^\circ=\tfrac12\binom{2r}{r}\langle e_r^+ w_{0,r},e_r^+ w_{-,r}\rangle .
$$
All three windings are integral as relative paths for $L_\cap$ from (57), since their labels involve only $e_i$ for $i\le r$ and all indicated denominators are $p$-units. The localized middle-coordinate map identifies their mod-$p$ classes with the corresponding undecorated projected windings. On $L_\cap$ modulo $p$ the normalized pairing $\binom{2r}{r}\langle-,-\rangle$ is exactly $(-1)^r$ times the product of the middle coordinates: opposite indices pair, and the positive-side indices $i>r$ have an extra factor of $p$. Boundary localization and surface intersection retain this identity. The indicated choice of $W_p$ reduces to the geometric plus edge for both values of $r$. Thus
$$
                   c_r^\circ\equiv(-1)^r C_p\pmod p,
$$
with the *same* $C_p$, namely half the undecorated projected central intersection of $w_0$ and $w_-$. This is a unit for all sufficiently large study primes. Indeed the two pushforwards to level 32 coincide for $w_0$ and for $w_-$ (use $\epsilon(p)=1$). The old plus edge pulls back their classes from $E_1$ with polarization $2(p+1)$, since $a_p(E_1)=0$. The two fixed classes are in the distinct complex-conjugation signs and are nonzero by the real winding of $E_1$ and the odd $\chi_{-8}$ winding for $E_1$, whose twist is $E_2$. Both fixed central $L$-values are nonzero. Any indices of the fixed paths and their fixed modular parametrization contribute only finitely many primes. In particular the $W_p$-specified untwisted positive period is nonzero.

The ratio of the two intersections is determined by the classes of $w_{\chi,r}$ and $w_{0,r}$ in their same one-dimensional Betti sign. Their pairing with the normalized differential of $h_r$ is the integral of $(z-s)^r h_r(z)\,dz$ from $s$ to infinity with the same nonzero scalar. Mellin integration of the full $\chi$-weighted arcs therefore gives
$$
             d_r/c_r^\circ=\sqrt q\,
                L(h_r\otimes\chi,r+1)/L(h_r,r+1).
$$
The Gauss sum here is the standard positive $\sqrt{137}$, using $e^{2\pi i s}$ and summing every nonzero residue. This also proves $L(h_r,r+1)\ne0$ without a general expectation for central values.

**The two signed squares.** Use Sirolli–Tornaría, *Effective construction of Hilbert modular forms of half-integral weight*, Theorem 9.2, Proposition 2.3, §§4.1–4.3 and 6, [arXiv:2107.04483](https://arxiv.org/pdf/2107.04483). The nonsquare level is $32p$. The same type for positive $D=1,137$ is $\gamma(\infty)=\gamma(2)=\gamma(p)=+1$ because $137\equiv1\bmod8$ and $(137/p)=1$. The required sign relation (9.1) reads $W_{32}W_p=(-1)^{r+1}$. Both discriminants are fundamental with $\omega(D,N)=0$. Choose the definite algebra ramified at $2,\infty$ and the order of §9 with discriminant $32p$. At $2$ the type-II character is the odd quadratic of conductor four. At $p$ the additional type-II character for $r=1$ is the Legendre character, genuinely odd since $p\equiv3\bmod4$. It is omitted for $r=2$ where the type agrees with the local sign. The half-integral levels are $128p^2$ and $128p$ respectively. The auxiliary parameter of §6, the full type-I weights and both type-II weights are used in the same vector for both discriminants. The positive-discriminant skew-holomorphic form is transferred to the holomorphic form with positive indices by Proposition 2.3 as in §9.

The quaternionic coefficient space uses rational harmonic polynomials of degree $r$ for the ternary rational norm and its rational Brandt matrices. The order-fixed line for $h_r$ is one-dimensional as recalled immediately before Lemma 6.7, and the simultaneous linear equations define it over the Hecke field of $h_r$. It has a real basis there. The type-I and chosen type-II finite weights take values $0,\pm1$. Transported coefficients (4.11)–(4.14), the finite stabilizer masses, and polynomial evaluations are real in this field up to the same nonzero scalar. Hence the ratio of the two coefficients is real in the Hecke field, including at the physical embedding into $\mathbf Q_p$. A common phase under Proposition 2.3 has no effect on this ratio. Theorem 9.2 gives a nonzero coefficient at $D=1$ by the preceding period result. For the ratio $u_r$ of its $D=q$ coefficient to its $D=1$ coefficient the theorem gives exactly
$$
                    u_r^2=q^r\, d_r/c_r^\circ .
$$
In particular $u_r\in p\mathbf Z_p$ by the two separate contents, also when $d_r=0$.

Restrict to $p\equiv67\bmod168$ and $(137/p)=1$. This ray lies in the study ray and has $(3/p)=-1$. With $z_r=u_r/p$, the complete criterion becomes
$$
 (d_2+3d_1)/p^2\equiv C_p(q^{-2}z_2^2-3q^{-1}z_1^2)\pmod p .
$$
Since $(3q/p)=-1$, the form on the right is anisotropic. Consequently there is no cancellation between nonzero leading digits: $B_{p-4}\ne0$ if and only if at least one of the two *specified* coefficients has $v_p(u_r)=1$. This equivalence does not establish the existence of such a coefficient for infinitely many primes.
