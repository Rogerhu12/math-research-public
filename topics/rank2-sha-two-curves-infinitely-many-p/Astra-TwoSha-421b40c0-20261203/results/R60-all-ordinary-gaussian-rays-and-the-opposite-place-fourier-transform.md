# R60. All ordinary Gaussian rays and the opposite-place Fourier transform of the original first theta digit

Use R23, R49, R52, R54 and R56 for either row $(d,b,\ell)$. The positive section $s=\Psi$, rational $R$ in $s=\sigma_\Lambda^mR$, fixed degree $m$ and algebraic differential $dZ$ remain those of R54/R56. Here every sufficiently large split $p$ is allowed, including $(137/p)=(30003/p)=-1$. Fix the Gaussian prime $\mathfrak p$ where the differential embedding is nonunit, take $\pi=\psi_1(\mathfrak p)$ primary, and set $p=\pi\bar\pi$. Write $\alpha_t=\bar\psi_t(\mathfrak p)=\chi_t(p)\bar\pi$ for the ordinary unit root of row $t\in\{b,d\}$. These equalities use the original norm twists of #17 R9; the generator-independent unitary formula below also works with any associate.

## Transport of the original marking

The binary theta measure and the full positive formal expansion in R54(9) exist at every good split $p$ away from the fixed tame levels: their construction used the fixed lattice classes, flat tame operator, ordinary Igusa point, and integral $Q$-expansions. These hypotheses make no ray assumption. Denote its active marginal by $\nu$ as there. Label the active lattice coordinate $y(z)$ by the embedding of the Gaussian generator $z$ of ideal $(z)$ in the finite ideal orientation of $\psi_b$, up to its primary unit. The other is $x(z)=y(\bar z)$. This is exactly the active $\theta\rho^{-s}$ branch in R52, since $\rho=\bar\psi_b/|\bar\psi_b|$ and unit factors disappear for $4\mid s$. Thus $y(\pi)=\pi$ and $y(\bar\pi)=\bar\pi$ under the chosen embedding. The original $\vartheta(z)=\theta((z))$ is unchanged.

The canonical connected quotient in the *modular* CM evaluation is $[\pi]$. As in R52, the transported Igusa differential is multiplied by $\bar\pi$, including when its physical input is the R23 twist $E_b$. The transported prime-to-$p$ marking also acts. At $\tau=i$ use the usual ordered analytic period row $(\tau,1)$ (the conventional marking by this period row is taken on the two column coordinates). With the R23 torus embedding $\iota(a+ib)=\left(\begin{smallmatrix}a&-b\\b&a\end{smallmatrix}\right)$ one has identically
$$
                (i,1)\iota(\bar\pi)=\pi(i,1).
$$
Hence the marking pushed by $[\pi]$ on the prime-to-$p$ columns is its right integral torus translate by $\iota(\bar\pi)$, in the convention $R_g f(x)=f(xg)$ used in R52. A basis change conjugates both this matrix and the prescribed projector. All its bounded-degree flat translates have the *same* inverse character $\xi_{0,v}^{-1}$ after the fixed projector, as do all the undepleted classical branch values used in R54, for every $4\mid s$. At the good tame places the torus stabilizes the newvector. Accordingly the additional marking scalar is
$$
 \kappa_\pi=\prod_{v\nmid p\infty}\xi_{0,v}(\bar\pi)^{-1}
           =\prod_{v\nmid p\infty}\xi_{0,v}(\pi)
           =\frac{\bar\pi}{\alpha_b}\theta(\mathfrak p).          \tag{1}
$$
For the second equality the omitted rational scalar is $p$: the product of its tame factors is one since $\xi_0|_{\mathbf A_\mathbf Q^\times}=\eta=\chi_{-4}$, $p>0$, and $\eta_p(p)=1$. For the last equality use the principal idele $\pi$, $\xi_{0,\infty}(\pi)=\pi/\sqrt p$, and the unramified $\xi_{0,p}(\pi)=\alpha_b\,\theta(\mathfrak p)^{-1}/\sqrt p$ in R23's finite ideal convention. As a direction check, changing $\pi$ to $u\pi$ multiplies $\kappa_\pi$ by $u^{-1}$, agreeing with the marking pushed by the source automorphism $[u]$ on a weight congruent to one modulo four. The generator-free Euler combinations below stay fixed.

Consequently the actual $V_p$ evaluation on the flat weight $1+j$ undepleted section has multiplier $\kappa_\pi\bar\pi^{-1-j}$. The tame operator commutes with the quotient as a correspondence; applying the projector *after* those tame realizations is essential. In the sublattice $x\in p\mathbf Z_p$ substitute $z=\bar\pi z'$: the extra factors are $\theta(\bar{\mathfrak p})\bar\pi^j$. In the sublattice $y\in p\mathbf Z_p$ use $z=\pi z'$: they are $\theta(\mathfrak p)\pi^j$. Since $\theta(\bar{\mathfrak p})=\theta(\mathfrak p)^{-1}$ and $\theta(\mathfrak p)^2=\chi_\ell(p)$, the two surviving scalars are exactly the two *original* ordinary Euler roots. More explicitly,
$$
 \begin{aligned}
    c_0(\operatorname{pr}_y)_*(\mu|_{x\in p\mathbf Z_p})
             &=\alpha_b^{-1}\nu,\\
        \nu|_{p^n\mathbf Z_p}
             &=\alpha_d^{-n}[(\pi/\bar\pi)^n]_*\nu,\\
        K_\theta'(0)&=(1-\alpha_b^{-1})
                    \int_{\mathbf Z_p^\times}\ell_p(y)\,d\nu(y).
 \end{aligned}                                                     \tag{2}
$$
Here $\mu$ is the binary evaluated measure before the factor $c_0$, and $\ell_p(y)=\log_p y/\log_p(1+p)$. The proof for measures compares every $y^j$ moment, including the zero moments for $4\nmid j$, and uses polynomial density as in R54. Iterated sublattice substitution proves the second identity for every $n$ without substituting a positive power of $\pi$ into a weight-zero interpolant. R52(6) and R54(1),(2) identify the derivative after both coordinates are restricted to units. The Euler factor $1-\alpha_b^{-1}$ is a unit by #17 R9, equivalently by full rational two-torsion and the Hasse bound for $E_b$.

Thus every result of R56(3)–(12) on algebraicity, divisor support, and every finite logarithmic test holds at these primes after replacing **only the scalar** $\bar\pi^{-n}$ in the restriction formula and the projected sections by $\alpha_d^{-n}$, and using $1-\alpha_b^{-1}$ in the slope formula. The two geometric isogenies and the Igusa factors in R56(7),(13) do not change. In particular with $n=1$, $S_a$ the actual section in R56, $\chi:\mathbf F_p^\times\to\mu_{p-1}$ a specified faithful algebraic character, set
$$
                    E(\chi)=\sum_{a=1}^{p-1}\chi(a)^{-1}S'_a(O),
                                                                    \tag{3}
$$
where the prime is the derivative of the reduced local representative in $dZ$. For $\chi=[\cdot]$ under the initially selected $p$-adic embedding this is exactly $E_{p,1}$, with the unchanged factor $\bar\pi c_0$ in R56(13).

For an optional formula wholly in the algebraic theta model, let $h_a$ be as in R56(9), $P_a=[\pi]h_a$, $D=\partial/\partial Z$, and $d_{\bar\pi}$ the normalized Gaussian division function in R56(5). For all sufficiently large $p$ and $a\ne0$ one has
$$
 \frac{S'_a(O)}{S_a(O)}
   =\pi\frac{DR}{R}(P_a)-
                    \frac{m}{2\bar\pi}\frac{D^2 d_{\bar\pi}}{D d_{\bar\pi}}(P_a).
                                                                   \tag{4}
$$
Indeed the Chern connection for the metric of R56 has zero one-form at $O$ in the reduced frame. Pullback by $[\pi]$ contributes $\pi$; the descent isometries commute with that connection. Thus its logarithmic coefficient is $\pi(D\log R+mE_1^*)(P_a)$, $E_1^*(Z)=\zeta_\Lambda(Z)-\pi_{\mathbf R}\bar Z/\operatorname{area}(\Lambda)$. By the definition of the division function,
$\bar\pi E_1^*(\bar\pi Z)-pE_1^*(Z)=D\log d_{\bar\pi}(Z)$. At the nonzero simple root $P_a$ use the local $Z$-increment about it. $E_1^*$ is lattice-periodic and has Laurent singular part $1/Z$ with zero constant at the origin; comparison of the regular constants gives $-pE_1^*(P_a)=D^2d_{\bar\pi}(P_a)/(2Dd_{\bar\pi}(P_a))$. This proves (4). The discarded primes ensure $P_a\notin D_s$; also $P_a\ne O$.

## The complementary ordinary prime and the exact Gauss factor

All expressions in (3) are algebraic in a torsion and character field. In each embedding prolonging the same Gaussian place $\mathfrak p$, the label of the torsion character may be multiplied by a fixed unit, and the data and $\Psi$ may acquire one of a fixed finite set of algebraic conjugates. Such scalar relabeling of (3) only multiplies it by a root of unity. Indeed if $v\mapsto\zeta(v)$ in R56's additive Fourier projector is replaced by $v\mapsto\zeta(v)^e$, the component labeled $a$ is the old component labeled $ea$. Conjugation acts this way on the two isomorphic cyclic geometric groups of additive characters. In the formulas below we use the transported labels, avoiding unnecessary root-unit factors.

At a $\mathfrak p$ embedding write $\chi(a)=[a]^j$ with $(j,p-1)=1$, $1\le j\le p-2$. R56(7) gives
$$
       E(\chi)=\bar\pi c_0
                  \int_{\mathbf Z_p^\times}y[y]^{-j}\,d\nu(y).    \tag{5}
$$
Both $\bar\pi$ and $c_0$ are units. At an embedding extending $\bar{\mathfrak p}$, use instead the ordinary Igusa coordinate $q^\circ$, differential multiplier $c^\circ$ and bounded active measure $\nu^\circ$ of the *same algebraic section* in that embedding. Equations (1),(2) apply there with the two primes interchanged. Now $H=A[\bar\pi]$ is connected. In the canonical $H$-linearization of R56, $A_1=[\bar\pi]^*s$ is fixed. The quotient $B_1/A_1$ is rational, giving on this other formal disc
$$
          (T_h B_1)(Q)=\widehat s([\pi]Q+[\pi]h)
                        \qquad(h\in H).
$$
This uses the exact bounded formal translation argument of R56(6), with numerator and denominator interchanged. It does not evaluate the complex Taylor series at the logarithm of a torsion point. Since $h_a=a h_1$, take the **actual primitive root** $\zeta=q^\circ([\pi]h_1)$. By R56(9) with its new scalar in (2), for nontrivial $\chi$ we obtain
$$
 E(\chi)=\frac{\pi c^\circ}{\alpha_d}\,
       g(\chi^{-1},\zeta)\int_{\mathbf Z_p^\times}y[y]^j\,d\nu^\circ(y),
 \qquad g(\chi^{-1},\zeta)=\sum_{a=1}^{p-1}\chi(a)^{-1}\zeta^a. \tag{6}
$$
For $y$ a nonunit the sum over $a$ is zero. For a unit it is $\chi(y)g(\chi^{-1},\zeta)$ by the substitution $a\mapsto ay$. The factor $\pi$ in (6) comes from the **physical first derivative** at $O$. At this place $\pi,c^\circ$ are units and $v_p(\alpha_d)=1$. Moreover $v_p(g)=j/(p-1)$: expand in $t=\zeta-1$ of valuation $1/(p-1)$. The coefficient at $t^k$ is $\sum_a[a]^{-j}\binom ak$, divisible by $p$ for $0\le k<j$, as reduction is a combination of powers of exponents from $-j$ to $k-j$ none divisible by $p-1$. At $k=j$ its reduction is $-1/j!\ne0$. All higher terms have larger valuation. In particular
$$
 v_p E(\chi)=-1+\frac{j}{p-1}+
                v_p\!\left(\int_{\mathbf Z_p^\times}y[y]^j\,d\nu^\circ(y)\right)
                              \quad(\bar{\mathfrak p}\text{ embedding}). \tag{7}
$$

To specify the support, start with $\chi=[\cdot]$ at the selected $\mathfrak p$ embedding, so that the algebraic Gaussian unit $i$ in $\mu_{p-1}$ is included in the field of the character. Embeddings over the same Gaussian place have $j\equiv1\bmod4$. Those over the opposite one have $j\equiv-1\bmod4$. This follows by restricting the transported character to the original order-four residues and observing that complex conjugation inverts the algebraic fourth roots. The corresponding exponents $1-j$ and $1+j$ are thus divisible by four, precisely as required by the rotation symmetry of the fixed theta. Unmatched characters cannot be counted as conjugates of this one algebraic number.

At $j=1$ in (5) and $j=p-2$ in (6), the integral is the same marked central test $y/[y]$ in its respective ordinary embedding. Its valuation is at least one because the unit mass is zero. If the original usual $p$-primary group is infinite, it is at least two in each case by (2), R49 and the congruence $\log y\equiv y/[y]-1\bmod p^2$. This applies also to the original marked data transported with a field embedding: the same algebraic interpolation identity for the central ratios and the same ordinary CM hypotheses hold after embedding, and rationality of the central squares preserves the usual criterion. In particular at the complex-conjugate place one has the unconditional lower bound $1-1/(p-1)$, strengthened to $2-1/(p-1)$ in the infinite case, including the Gauss valuation in (7).

For the other indices the test need not be central. In (5) its reduction is the full moment of degree $p-j>0$ and hence $c_0^{-(p-j)}u_{p-j}$, where $u_k$ are R54(8) in the transported algebraic embedding. This uses $p-j\equiv1-j\bmod p-1$ and the nonunit contribution is zero modulo $p$. In (6) its reduction is likewise $(c^\circ)^{-(j+1)}u_{j+1}$. Thus using the original central bad assumption at all embeddings would give a false estimate.

## An actual nonzero conjugate and sharp accounting of the prime phases

Let $k$ be a fixed finite normal number field containing the curve, its Gaussian action, rigidified line and section, its differential and the original tame data. One may choose a fixed $r>0$, divisible by four, by the conductors of $k\cap\mathbf Q^{\rm ab}$ and by all primes in any further fixed Gaussian/quadratic ray conditions under consideration, such that $u_r\ne0$. In R54's proof use weights $8B(p_0-1)p_0^t$ for a positive fixed multiple $B$ of the stated integers and one good auxiliary split $p_0$. The split tame local function is still regular and nonzero at the limit of its parameters, the compact local types at $2,3$ are fixed, and the same Greenberg and period formulas apply. Take one sufficiently large such $t$ once and for all.

Impose, in addition to splitting in the Gaussian field, that $p\equiv2\bmod\operatorname{rad}(r-1)$, with $p>r$ sufficiently large. All prime divisors of $r-1$ are odd, so this is a reduced residue condition, compatible with the above fixed abelian/quadratic conditions because their conductors divide a power of primes in $r$. Thus, by Dirichlet, it gives a positive-density subfamily also together with the two prescribed Legendre symbols in #16 R28 when desired. Exclude the fixed prime divisors of $u_r$. Now $j=p-r\equiv1-r\bmod(p-1)$ is a unit modulo $p-1$, and its automorphism of $\mathbf Q(\mu_{p-1})$ is trivial on $k\cap\mathbf Q(\mu_{p-1})$: the latter lies in the intersection of $\mathbf Q(\mu_B)$ and $\mathbf Q(\mu_{p-1})$, hence in $\mathbf Q(\mu_{\gcd(B,p-1)})$ for a fixed conductor $B\mid r$. The cyclotomic intersection equality follows for example by comparing prime-power components or the cyclotomic degree formula. Extend the automorphism to the compositum fixing $k$ and then to the torsion field. It takes the selected $\chi$ to $\chi^j$ without changing $s,dZ,\pi$, and can relabel $S_a$ only by $a\mapsto ea$. Formula (5) and reduction give a unit since $p-j=r$ and $u_r$ is a unit. Thus the actual $E(\chi)$ in (3) is nonzero on this subfamily, even though its valuation at the original selected place remains unknown.

For $M=p-1$, set
$$
 D_M=\prod_{\substack{l\mid M\\l\ {\rm odd\ prime}}}(1-\chi_{-4}(l)).
$$
In an average over **all** embeddings of any common normal number field containing (3), each unit $j\bmod M$ occurs with the same multiplicity by restriction to $\mathbf Q(\mu_M)$. The field contains $i$ through this cyclotomic field. Hence exactly the $j\equiv3\bmod4$ contribute to the opposite-place correction in (7), and each class mod four has size $\varphi(M)/2$. In fact
$$
 \underset{\substack{(j,M)=1\\j\equiv3\ (4)}}{\operatorname{mean}}\frac jM
       =\frac12+\frac{D_M}{2\varphi(M)}.
$$
The sum of $j/M$ over all units is $\varphi(M)/2$. Its signed sum against $\chi_{-4}(j)$ is $-D_M/2$ by Möbius inversion over odd divisors of $M$: for any $4\mid M'$, $\sum_{1\le b\le M'}\chi_{-4}(b)b/M'=-1/2$. This proves the mean formula. All moment valuations outside the displayed Gauss corrections are nonnegative after excluding a fixed set of denominator primes. The unconditional contribution of the two central characters $j=1,M-1$ to these nonnegative moment valuations is at least $2/\varphi(M)$ after averaging over **both** Gaussian places. If the usual group is infinite the guaranteed central contribution is at least $4/\varphi(M)$. The additional lower bound furnished just by badness is thus $2\log p/\varphi(M)$ in logarithmic norm units. The bare opposite-place Gauss contribution over both places is $-1/4+D_M/(4\varphi(M))$. Unknown positive contributions at other indices cannot be inferred from this central argument.

For perspective, for each of the fixed finitely many complex conjugates of the algebraic data, $\sum_{a=1}^{p-1}|S_a'(O)|^2=O_s(p)$ by the fixed metric in R56. Multiplicative character Parseval gives $\sum_{\beta}|\sum_a\beta(a)^{-1}S_a'(O)|^2=O_s(p^2)$. The allowed character orbit over fixed tame data has at least $\varphi(M)/[k:\mathbf Q]$ members, and torsion relabeling only multiplies its sum by a scalar of absolute value one. Therefore the geometric mean on nonzero conjugates is $O_s(\sqrt{p\,M/\varphi(M)})$. A normalization by a faithful ordinary Gauss sum $g(\chi^{-1},\zeta')$, for any fixed primitive $p$-th root, reduces this complex mean by exactly $\sqrt p$. It simultaneously subtracts $j/M$ at each $p$-adic embedding (its mean over all of them is $1/2$). Including $\alpha_d$ in that normalization restores the original complex scale and merely exchanges which Gaussian half has the negative slope. Thus this normalization does not improve the product formula. The accompanying fixed-model norm calculation supplies the uniform non-$p$ denominator bound; the present discussion gives the exact complementary-prime terms. Neither the positive-density nonzero conjugate nor the bounded archimedean average identifies the valuation of the selected original $E_{p,1}$.

The all-split transfer makes the original theta quantity available on the same prime sets as #16 R34. That cofactor theorem concerns a *multiplicative* Kummer product of the actual Robert units, twisted by $\bar v^{-1}$ in the single $\bar{\mathfrak p}$ variable. Equations (2)–(7) concern additive theta cylinder values and their multiplicative-character Fourier transforms. They give no equality of the individual Kummer classes, whose comparison needs its own integral map.
