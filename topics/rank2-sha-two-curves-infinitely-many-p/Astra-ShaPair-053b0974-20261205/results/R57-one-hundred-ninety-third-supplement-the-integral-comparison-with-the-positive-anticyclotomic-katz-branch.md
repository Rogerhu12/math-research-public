# The integral comparison of the Hamilton Fourier moment with its positive anticyclotomic Katz branch

Write $K=\mathbf Q(i)$, $S=\{2,3,73,137\}$ and $d=A,B$ for the two Hamilton rows of $E_{137},E_{219}$. Let $m_A=\chi_{137}\circ N$, $m_B=\chi_{-219}\circ N$, $\eta_A=1$, and $\eta_B=\chi_{-3}\circ N$. These characters are on $K$. Use the old projective compact Gaussian torus $H$, the harmonic coefficient $Z_{d,s,t}=a_1(P_t X_{d,t,s})$ and the rational right Fourier mean
$$
             B_{d,t}=|H|^{-1}\sum_s\eta_d(s) Z_{d,s,t}
$$
of R187 and R189. No rationality of the individual marked coefficient is needed. Take any sufficiently large split rational prime, using the ordinary extension R192 of R176, $p=\pi\bar\pi$, with $\pi$ primary and uniformizing the selected place, $\alpha=\bar\pi$, $\beta=\pi$ and $\ell_p=\log(1+p)$. Use the same ordinary Igusa and algebraic frames as R182 and a common dilation for all the rows introduced below. Let $W$ be the integers of a completed maximal unramified extension of $K_\pi=\mathbf Q_p$, after embedding the fixed coefficient fields there; finitely many ramified primes are omitted. Put $\Lambda=W[[T]]$, $T=(1+p)^z-1$. Remove the common factor $\langle\kappa_*\rangle^z$ from R191's $\widehat N_{d,p}(z)$, where $\kappa_*=4i k_0^2/H_0^4$ in R182–R190. The resulting series in $\Lambda$ is denoted $n_d$. Removing this factor does not change the order at $z=0$ or the first nonzero coefficient there.

Fix an integral ideal $\mathfrak f=(M)$ as in R179 with support exactly over $S$, large enough for the finite conductors below. Take the *same* Bannai–Kobayashi Katz measure at $\mathfrak f$, the same ordinary CM type and the same auxiliary Néron and complex periods for all characters. If $\chi=m_d$ or $\eta_d$, write $K_\chi(T)$ for its evaluation at the $p$-adic avatar of the positive character $\psi_1\chi$, varied by the principal-part anticyclotomic character. More precisely on ideals $(a)$ prime to $\mathfrak f p$ the varying multiplier is
$$
 (1+T)^{\,\log\langle a/\bar a\rangle/\ell_p}.
$$
The exponent belongs to $\mathbf Z_p$ and does not depend on the choice of Gaussian generator, since the principal part removes its unit phase. The local unit ratio defines the same continuous character on the ray group by passage to the inverse limit: on ray-principal ideals with representative $1$ modulo $\mathfrak f p^h$ the exponent is divisible by $p^{h-1}$; changes of representatives by global units have zero logarithm. Thus $K_\chi$ is the integral pushforward of the Katz measure weighted by the indicated integral unit-valued base avatar. In particular no projection with a denominator divisible by $p$ is used. This is the $\psi_d$ branch for $m_d$ and the $\psi_1\eta_d$ branch for the calibration; changing the CM type changes the character being used.

We construct a second integral Hamilton series $r_d(T)$ using the original right vector and one fixed rank-zero left calibration. At every sufficiently large study prime there is an equality of principal ideals
$$
                        (n_d)=(r_d K_{m_d})\quad\hbox{in }\Lambda,          \tag{1}
$$
where $r_d(0)\ne0$. With $p\le X$, outside $O(\sqrt X)$ rational primes, $r_d$ is a unit for both rows and both admissible orientations. In particular at those primes $(n_d)=(K_{m_d})$ on the entire Iwasawa algebra. For every sufficiently large study prime, including those exceptional for the integral constant, one has
$$
        \operatorname{ord}_{T=0}K_{m_d}(T)=\operatorname{ord}_{T=0}n_d(T)
                          =k_d(p).                                        \tag{2}
$$
The latter is the finite order of R191. Its equality to two is equivalent to nonvanishing of the original $\mathcal M_d$. The proof retains all the local factors in an identity of squares.

**Two vectors in the same automorphic representation.** Use R189's finite type $\tau_d$, its actual physical vector $v_*$, its isometric maps $i_t$ with $W_t={\rm ev}_1i_t$ and $\xi_0=W_0^*(1)$. Put $u=e_{\eta_d}\xi_0$ where $e_{\eta_d}=|H|^{-1}\sum_s\eta_d(s)\tau_d(s)$. R187 gives $u\ne0$. This vector is fixed by the simultaneous old $\delta=1+i$, since $\xi_0$ is fixed by the extended Hurwitz stabilizer and $\delta$ commutes with $H$. It has the finite compact-torus character $\eta_d$. At the dyadic uniformizer its remaining action follows from simultaneous $\delta$ invariance and the odd unit factors, exactly the principal-idele convention in R189. The old transformation needed in the two-coset Brandt calculation thus holds for this left vector too.

In the calibration replace just the old coefficient $|H|\langle\tau_d(x^{-1})v_*,\xi_0\rangle$ by $|H|\langle\tau_d(x^{-1})u,\xi_0\rangle$ on old units, retaining the original zero extension to the other compact cells and the same right translates. The coefficient is fixed and rational: with $u=e_{\eta_d}\xi_0$ it is a finite rational-character sum of translates of the counting-space autocorrelation of R190. Denote its right $\eta_d$ mean by $B^0_{d,t}$. This mean is rational. For example the projected coefficient has coefficients in $K$: the original finite inputs are rational, the harmonic monomials are in $K$, and the good Hecke projector for the rational CM system acts rationally on Fourier expansions (equivalently use its rational isotypic projector). Complex conjugation of the harmonic $X\bar Y$ is implemented by $x\mapsto jxj^{-1}$, $x=X+Yj$. The Hurwitz unit $j$ fixes $\xi_0$ and $u$ and sends $s$ to $\bar s$; $\eta_d$ is invariant under that operation. Thus the average is real. This also follows by applying the conjugation to the finite good norm sums and their real Hecke projectors. The original $B_{d,t}$ is rational by R189.

R189 (4), with the same compact model for both vectors, gives
$$
 \begin{split}
 B_{d,t}&=c_{d,t}\langle W_t v_*,D_t\rangle\langle H_t,W_tu\rangle,\\
 B^0_{d,t}&=c_{d,t}\langle W_tu,D_t\rangle\langle H_t,W_tu\rangle,\qquad
 c_{d,t}=24|H|/(\dim\tau_d\sqrt{\tbinom{2t}{t}}).
 \end{split}                                                             \tag{3}
$$
The factors in the last inner product are identical in the two equations, including at their possible zeros. R189 proves that this factor is nonzero for every sufficiently large $4\mid t$. At zero the reference is $B^0_{d,0}=24|H|\,\|u\|^4/\dim\tau_d$ since $W_0u=\|u\|^2$. In particular it is strictly positive. The first inner products in (3) are the actual middle-weight toric evaluations for $m_d$ and $\eta_d$. For both, class number one reduces the full quotient to the compact Gaussian units and the same archimedean torus. Integration on the latter projects to the unit vector $D_t$ and compact integration on the former reads the indicated eigenvector. The normalization from probability to Tamagawa Haar measure is common to the two characters. At the finite odd uniformizers this identification still uses the global Hecke characters. In particular the calibration is not obtained by declaring their uniformizer values to be trivial.

Construct the calibration unit moment just as in R190 (5)–(8), now for this fixed finite input with its right average. The construction in that result applies to any such fixed finite congruence function with the same support on good norm indices. One may also get this particular input directly by averaging appropriate **left-vector** torus translates of the R190 autocorrelation; the full fixed residue and its scalar theta expansion are linear in the finite function. Keep all the finitely many coherent norms $d'_j$ of the calibration. Its unprojected center is $g_0 B^0_{d,0}$. R182 gives $\kappa_j=\kappa_*(d'_j)^2$; each $d'_j$ is rational, including when several lines occur. Remove the single factor $\langle\kappa_*\rangle^z$ from this calibration unit moment to define $r_d(T)$. The remaining Amice exponents include $\log\langle(d'_j)^2x_1x_2^2x_3\rangle/\ell_p\in\mathbf Z_p$ on the three unit loci. R182's integral reduced germs and the fixed old coefficients give both $n_d,r_d\in\Lambda$ after the fixed exclusions.

**The two middle periods in Waldspurger's formula.** Use Cai–Shu–Tian, *Explicit Gross–Zagier and Waldspurger formulae*, Algebra Number Theory 8 (2014), §2, (2-1) and the definition of $\beta$ immediately below it, pp. 2542–2543. For a pure tensor, multiply the formula by its global Petersson norm. The normalized local $\beta$ at $v$ is its raw torus matrix-coefficient integral divided by the local vector norm and multiplied by
$$
 \frac{L(1,\chi_{K/\mathbf Q,v})L(1,\Pi_{t,v},{\rm ad})}
      {L(2,1_v)L(1/2,\Pi_{t,K_v}\otimes\chi_v)} .
$$
Take the invariant inner product at every compact realization, and the unit $D_t$ at infinity. For general vectors use polarization and tensor multilinearity for the numerator before division by local vector norms. This is legitimate also if a local cross inner product vanishes: multiply the identity by the inner product first and extend the resulting sesquilinear forms linearly. The ratio of the global Petersson product to the restricted product of component products is common for this fixed $\Pi_t$. The two vectors in (3) are in the very same isometric finite type. Multiplicity one there leaves a single simultaneous scalar when that type is realized in the restricted tensor product, so its norm conversion is common too.

Outside $S$ the vectors are spherical and both characters unramified, with normalized local integrals one. At the places in $S$ the local central Euler factors in the denominator of $\beta$ remove exactly those places of the global central $L$-value. All the other local $L$-factors in the displayed quotient and the global factor $L(2,1)/(2L(1,\Pi_t,{\rm ad}))$ are common to the pair. The archimedean characters and the unit toric line $D_t$ are the same. Thus all archimedean, adjoint and Petersson factors cancel at the given weight, without comparison between two different weights. At the old places it remains to evaluate the actual *raw* matrix forms. We specify them to fix the normalization even on a non-pure $u$.

At 2 and 3 integrate $\chi_v(x)\Pi_{t,v}(x)$ over the compact projective torus with probability measure. It is the orthogonal projector $P_{\chi,v}$ for the corresponding torus character in the old compact model, including the dyadic uniformizer. Using actual Haar volumes instead multiplies both sides by the same positive constants. The $2$-adic representation is unchanged at $4\mid t$, including the action of $1+i$. At 3 the unramified-inducing twists on the compact nonsplit projective torus do not vary. Thus the two compact projectors, for each specified character, are fixed on the old finite spaces. Where the vectors have the matching character they act as identity on the corresponding eigenspace.

At each of $l=73,137$ choose one of the two split directions, put $r_l=\lambda_l/\bar\lambda_l$ for the chosen Gaussian prime generator, and realize $\Pi_{t,l}$ in the compact model of the normalized induction $(\mu_t,\mu_t^{-1})$ with $\mu_t(l)=\mu_0(l) r_l^t$. Either direction is permissible if used consistently. In this fixed model the restrictions to the old type are the space of constants or the specified finite Steinberg summand of the functions on $\mathbf P^1(\mathbf F_l)$. The isometric embeddings of each such irreducible finite type into the compact induction agree up to one phase; that phase cancels in its Hermitian form. Choose the same embeddings for the two vectors. The compact norm is probability measure on $\mathbf P^1(\mathbf Q_l)$. For a finite profile $\phi$ with induced section $f_\phi$ put
$$
 J_\phi(y)= f_\phi\left(\begin{pmatrix}1&0\\1&1\end{pmatrix}
                                  \begin{pmatrix}y&0\\0&1\end{pmatrix}\right),
 \qquad I_{\chi,l}(\phi)=\int_{\mathbf Q_l^\times}J_\phi(y)\chi_l(y)\,d^\times y.
$$
Here $\chi_l$ is the ratio character on the diagonal modulo center and the unit group has volume one. In the affine coordinate $y$ the compact probability measure is $dy/((1+l^{-1})\max(1,|y|)^2)$, $dy(\mathbf Z_l)=1$. This follows by invariance under unit translations, inversion and multiplication by units, and by normalizing the two resulting charts. Normalized induction gives $|J_\phi(y)|^2=|y|\max(1,|y|)^{-2} |\phi({\rm prim}(y:1))|^2$, where the last argument is reduced at level $l$. Hence the compact inner product is $(l-1)/(l+1)$ times the multiplicative $L^2$ inner product of the two $J$ functions. The torus acts on them by $y\mapsto ya$. For every old test the integrals of $|J_\phi|$ on the two tails converge, by the decay $l^{-|v_l(y)|/2}$. Fubini with the character on $a$ now gives exactly
$$
 \int_{T_l}\langle\Pi_{t,l}(a)\phi,\phi'\rangle\chi_l(a)\,da
 =\frac{l-1}{l+1} I_{\chi,l}(\phi)\overline{I_{\chi,l}(\phi')}.            \tag{4}
$$
The constant is independent of the inducing parameter and the character. If a different local torus Haar measure is used, the ratio is again common.

For explicit computation replace $r_l^t$ by a variable $X_l$ and set $b_l=l^{-1/2}\mu_0(l)X_l$. The exact finite functional has the following rational entries in the old basis:
$$
 \begin{split}
 I_{\chi,l}(\phi;X_l)={}&
     \int_{\mathbf Z_l^\times}\phi(\bar y:1)\chi_l(y)\,d^\times y\\
 &+{\bf1}_{\chi_l|_{\mathbf Z_l^\times}=1}
 \left(\phi(0:1)\frac{b_l\chi_l(l)}{1-b_l\chi_l(l)}
      +\phi(1:0)\frac{b_l\chi_l(l)^{-1}}{1-b_l\chi_l(l)^{-1}}\right).
 \end{split}                                                              \tag{5}
$$
The direct Iwasawa factorizations on the two tails are those in R189 (5). This includes the spherical cases. For a ramified left test in the active split Steinberg factor, the two closed flags are zero and the product on the open units is its Legendre symbol squared. Its integral is one in the primitive profile. No extra uniformizer phase is inserted.

On the tensor of the four fixed local types apply the two finite linear functionals in (5) to the actual vector $v_\chi$, with $v_{m_d}=v_*$ and $v_{\eta_d}=u$. Apply the two compact projectors at $2,3$ to the remaining factors. Let $J_\chi(X_{73},X_{137})$ be the squared norm of this result, interpreted algebraically by conjugating the coefficients and replacing the two $X_l$ in the conjugated expression by $X_l^{-1}$. Its specialization for $X_l=r_l^t$ is the complex squared norm since $|r_l|=1$. This prescription is multilinear on tensors and then uses the full inner product, including cross terms for a vector which is a sum of pure tensors. A common algebraic normalization of the finite inner products may be used, for instance the compact counting models with their rational covolumes; any change of the common scale cancels. The two factors $(l-1)/(l+1)$ of (4) cancel in the ratio and are omitted from both $J$'s. The expressions have fixed algebraic coefficients. At $(1,1)$ all denominators are nonzero since $|l^{-1/2}\mu_0(l)|=l^{-1/2}<1$. Moreover
$$
                         J_{m_d}(1,1)J_{\eta_d}(1,1)\ne0.                 \tag{6}
$$
For $m_d$ the local physical vector is the product of the R176 vectors: the matching dyadic line and compact test at 3, the Legendre open-orbit vector at the active split prime and the unramified spherical vector at the other. Its spherical split integral at weight zero is $(1-b_l^2)/((1-b_l\chi_l(l))(1-b_l\chi_l(l)^{-1}))\ne0$. This checks the local product directly; the global $m_d$-period at weight zero vanishes. For $\eta_d$ the global toric evaluation at zero on $u$ is $\|u\|^2>0$, its actual period under the class-number-one identification. Hence its raw compact contraction cannot vanish at zero, by the same Waldspurger formula; the rank-zero central value is that of $E_1$ or $E_3$ squared. This reasoning avoids a purity assumption on $u$.

Write $L_{\mathfrak f}(\varphi_{\chi,t}^{-1},0)$ for the finite imprimitive Hecke value, where on ideals $(a)$ prime to $\mathfrak f$ one has
$$
 \varphi_{\chi,t}((a))=\varepsilon_1(a)\chi((a))\, a^{t+1}\bar a^{-t}
 \qquad(4\mid t).
$$
Its unitary version is $\psi_1^u\chi u^{2t}$ and the displayed exponent of the norm is $1/2$. The pair of characters in the base-change central value are conjugate. Conjugating the ideal indexing the Hecke series interchanges them, also after deleting the conjugation-stable set $S$, so the product is precisely $L_{\mathfrak f}(\varphi_{\chi,t}^{-1},0)^2$. Combining (3), (4) and (2-1) therefore gives for these classical weights
$$
 B_{d,t}^2\,J_{\eta_d}(\mathbf r^t)\,
           L_{\mathfrak f}(\varphi_{\eta_d,t}^{-1},0)^2
  =(B^0_{d,t})^2\,J_{m_d}(\mathbf r^t)\,
           L_{\mathfrak f}(\varphi_{m_d,t}^{-1},0)^2 .                    \tag{7}
$$
This equality also follows by cross multiplying when a toric factor is zero; for the interpolation it suffices to use the large weights. Turning absolute squares into ordinary squares on the left and right of (7) is justified by the reality of the two indicated *means* in (3). The unchanged highest-weight right period, including its own local tails, has canceled. In particular (7) does not use analogous reality of an unsymmetrized marked column.

**Ordinary interpolation.** Bannai–Kobayashi, Duke Math. J. 153 (2010), §3.3, Theorem 3.11, uses the character itself for the Katz specialization and its inverse at zero for the complex $L$-value. Here $(k,l)=(t+1,t)$. The conductor at $p$ is trivial in the classical specializations and the finite Gauss factor is one. Outside $\mathfrak f$ a primary generator has $\varepsilon_1(\pi)=\varepsilon_1(\bar\pi)=1$. For both quadratic norm characters $\chi(\mathfrak p)=\chi(\bar{\mathfrak p})$, denoted by $\epsilon_{\chi,p}\in\{1,-1\}$. Restoring to $L_{\mathfrak f}$ the Euler factor omitted at $\bar{\mathfrak p}$ gives, together with the other interpolation factor,
$$
 E_{\chi,t}=\left(1-\frac{\varphi_{\chi,t}(\mathfrak p)}p\right)
            \left(1-\frac1{\varphi_{\chi,t}(\bar{\mathfrak p})}\right)
       =\left(1-\frac{\epsilon_{\chi,p}}{\bar\pi}
                            (\pi/\bar\pi)^t\right)^2.
$$
At every positive multiple of $p-1$, the interpolation formula on our branch is
$$
 K_\chi((1+p)^t-1)
    = U_t^{\rm BK} E_{\chi,t} L_{\mathfrak f}(\varphi_{\chi,t}^{-1},0),
 \qquad
 U_t^{\rm BK}
    =\Omega_{B,p}^{2t+1}\frac{t!\,\pi_{\rm c}^{\,t}}{\Omega_B^{2t+1}}.      \tag{8}
$$
The expression means the ordinary embedding of the algebraic period-normalized complex value followed by multiplication by the $p$-adic period. The sign is $(-1)^{2t}=1$, and $2\pi_{\rm c}/\sqrt{|D_K|}=\pi_{\rm c}$. The normalized algebraic equality obtained from (7) is legitimate: the same complex period, power of $\pi_{\rm c}$ and factorial occur at the two characters, and the same $\Omega_{B,p}$ is used. In particular there is no assertion comparing a complex period to a $p$-adic one by a field embedding. Inserting (8) in (7) puts the factor $E_{m_d,t}^2$ on the $B_{d,t}^2 K_{\eta_d}^2 J_{\eta_d}$ side and $E_{\eta_d,t}^2$ on the other. All other factors of (8) cancel.

At $t=0$ formula (8) itself holds with the original factor $(1-\epsilon_{\eta_d,p}/\bar\pi)^2$. The period-normalized $L_{\mathfrak f}(\varphi_{\eta_d,0}^{-1},0)$ is fixed, algebraic and nonzero by the actual rank-zero value of $E_1$ or $E_3$; the fixed deleted Euler factors have absolute eigenvalue less than one in the unitary normalization. Algebraicity uses the same critical Hecke value normalization of Bannai–Kobayashi. The ordinary period is a unit. For all sufficiently large split primes also $1-\epsilon_{\eta_d,p}/\bar\pi$ is a unit. Indeed $\bar\pi\bmod\pi=2\Re\pi\bmod p$, an even integer of absolute value at most $2\sqrt p<p-1$ for $p$ sufficiently large, so it cannot be either sign of one modulo $p$. We have proved
$$
                             K_{\eta_d}(0)\in W^\times.                    \tag{9}
$$

Set $e_l=\log\langle r_l\rangle/\ell_p\in\mathbf Z_p$ because the selected Gaussian completion is $\mathbf Q_p$, and put $\mathcal J_\chi(T)=J_\chi((1+T)^{e_{73}},(1+T)^{e_{137}})$. After dropping finitely many primes, the fixed denominator polynomials in (5) and their conjugate inverses have unit value at $X_l=1$, so they are invertible in $W[[T]]$ after this substitution. Equation (6) gives
$$
                         \mathcal J_{m_d},\mathcal J_{\eta_d}\in\Lambda^\times.
$$
On every classical $t$ on this branch this puts $X_l=r_l^t$ exactly. In particular no finite Hecke uniformizer character has been erased when passing to the weight variable.

To pass from (7) and (8) to the Hamilton series, multiply *both* classical Hamilton entries at the same $t$ by
$$
               U_{p,t}=\Omega_{E,p}^{4t}g_t\,\kappa_*^{-t}.
$$
It is a $p$-adic unit by R179. R182 (3) and (8), or the unit-locus construction in R185/R190, show
$$
 U_{p,t} B_{d,t}=n_d((1+p)^t-1)+O_\pi(\pi^t),\qquad
 U_{p,t} B^0_{d,t}=r_d((1+p)^t-1)+O_\pi(\pi^t).                         \tag{10}
$$
For the chosen normalization $\kappa_*^{-t}$ removes the entire shared factor, and the unit-locus powers of the rational $d'_j$ are unchanged when $p-1\mid t$. On a complementary cell at least one $p$-adic coordinate is a nonunit, with exponent $t$ or $2t$. Its full tensor measure is integral outside a fixed set, so the error has valuation at least $t$. This applies to the calibration with potentially several coherent lines. It retains the same $\Omega_{E,p}$, $g_t$ and $\kappa_*$ in both equations. In particular the two error estimates cost no quotient by a potentially small original or calibration value. Formula (10) could instead be sharpened on the physical row by R191.

Fix any $z\in\mathbf Z_p$ and choose positive multiples of $p-1$ tending to $z$ $p$-adically and to infinity in $\mathbf R$. Both $E_{\chi,t}$ then tend to one at $\pi$. The products $U_{p,t} B_{d,t}$ and $U_{p,t}B^0_{d,t}$ tend to the respective integral series values in (10); no limit of $g_t$ or of either Igusa period separately is required. All other factors of the cross-multiplied (7) are bounded interpolating functions by (8) and the fixed old calculation. Passing to this limit gives equality at each $T=(1+p)^z-1$. The power-series identity theorem at zero now yields
$$
       n_d(T)^2\, K_{\eta_d}(T)^2\,\mathcal J_{\eta_d}(T)
        =r_d(T)^2\, K_{m_d}(T)^2\,\mathcal J_{m_d}(T)
                        \qquad\text{in }W[[T]].                            \tag{11}
$$
The factor in (9) is kept when evaluating the resulting Katz series at its base point; the two Euler factors in the limiting cross multiplication have already tended to one.

**The calibration and the leading coefficients.** From the center formula of R182 and the common finite list $M_\pi=\bar\pi Q_\pi$ one has
$$
  r_d(0)=P_{d,\mathfrak t}(1/\bar\pi),\qquad
  P_{d,\mathfrak t}(V)=\sum_j u_j\,
       {\rm ev}_0\!\left(\bigotimes_{\nu=1}^3(1-VM_{\mathfrak t,j,\nu})
                                T_j\right).
$$
The sum includes the right average and all the fixed coefficients of the calibration. This is a finite list of polynomials over a fixed number field, of degree at most three, and $P_{d,\mathfrak t}(0)= g_0 B^0_{d,0}\ne0$ for every table. Hence $r_d(0)\ne0$ for all sufficiently large $p$, since $|1/\bar\pi|_\infty=p^{-1/2}$. After clearing fixed denominators, its valuation is nonnegative and bounded by a constant independent of $p$; the nonzero integer norm of the cleared $\bar\pi^3P(1/\bar\pi)$ is $O(p^{3[L:\mathbf Q]/2})$ in one common coefficient field $L$. For the unit assertion apply the R190 finite-polynomial argument: take the product over the tables and the conjugates of the reversed denominator-cleared polynomials, holding the variable fixed, to obtain a nonzero $Q\in\mathbf Z[X]$. Failure to be a unit implies $p\mid Q(2\Re\pi)$. For $X/2<p\le X$ each nonzero value $Q(2a)$, $|a|\le\sqrt X$, contributes $O_Q(1)$ such primes by its size. For the finitely many integral roots one allows $O(\sqrt X)$ candidates from $p=a^2+b^2$. Dyadic summation gives the asserted $O(\sqrt X)$ for both fixed rows and orientations.

The selected $n_d$ is nonzero by R191; (11) and (9) show $K_{m_d}\ne0$. As $W$ is a complete discrete valuation ring, $\Lambda$ is normal. In its fraction field the square of $n_d/(r_d K_{m_d})$ is a unit by (9) and (11). Both this quotient and its inverse are integral over $\Lambda$, hence themselves in $\Lambda$, proving (1). In particular this is an equality on the full weight algebra, including its finite-order specializations. Formula (2) follows from $r_d(0)\ne0$. Outside the $O(\sqrt X)$ exceptional set $r_d$ is a unit in $\Lambda$ and the two integral series have the same principal ideal. At every sufficiently large study prime the valuation difference between their leading $T$-coefficients is exactly $v_\pi(r_d(0))$, as all the other factors in (11) are units. It is zero outside the indicated set and uniformly bounded inside it.

Finally R182 (11) and R187 (6) say that the original $\mathcal M_d$ is a nonzero multiple of $\widehat N_{d,p}''(0)$; the multiplier is a unit times $\ell_p^{-2}$ at all sufficiently large study primes. In passing from $z$ to $T$ the quadratic derivative contributes $2\ell_p^2$, since $n_d(0)=n_d'(0)=0$. The analytic unit removed in defining $n_d$ has value one at zero. Consequently, allowing $+\infty$ on both sides when the quadratic coefficient vanishes,
$$
             v_\pi(\mathcal M_d)
              =v_\pi([T^2]K_{m_d})+v_\pi(r_d(0)).                         \tag{12}
$$
This uses both real toric tests, the actual positive anticyclotomic direction and the character at every old place. Equations (1) and (12) do not supply unbounded primes with nonzero quadratic coefficient. A fixed-prime nonvanishing theorem for the whole Katz series, or a statement about its $\mu$-invariant, alone does not determine this coefficient.


**Full ordinary scope and independent review.** Here a study prime means any sufficiently large rational prime split in \(K\), as in [R192](R57-one-hundred-ninety-second-supplement-the-two-hamilton-tests-and-the-joint-integer-test-at-all-ordinary-primes.md). All the classical comparisons (3)–(7) are in the fixed representations at weights \(4\mid t\), independently of the study prime. The local sign in (8) may be either \(\epsilon_{\chi,p}=1\) or \(-1\); both displayed factors have the given form, and both tend to one along the positive integer limits used above. The rank-zero value (9) remains a unit for either sign. The common Hamilton denominator still comes from \(E_1\), so its unit assertion is precisely R179/R192, not a claim about a different quartic reference. Primary \(\pi\) has \(\pi/\bar\pi\equiv1\bmod4\mathcal O_{K,2}\), and \(4\mid p-1\), which are the dyadic and weight conditions in the full-jet comparison. Finally R192 retains the original second-derivative comparison and its unit root separation for each Frobenius-sign coset, so (12) has the same scope. No weight-one refinement theorem is used.

Root read the whole frozen proof, recomputed the compact-to-multiplicative Haar factor in (4), checked the two geometric tails including the cross terms for a non-pure calibration vector, and checked that the complete common complex and ordinary periods are canceled before the limiting step. The normal-ring argument uses both the quotient and its inverse; it therefore proves the stated integral ideal equality, not merely equality of orders. R190's thin exceptional set concerns the calibration constants only. Neither that set nor (1) is asserted to be the exceptional set for the original usual primary group.
