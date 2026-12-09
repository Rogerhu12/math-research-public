# The critical-slope Kato derivative and two quadratic-twist paths on the original level-32 eigensymbol

**Status: proved intermediate result with the original curves and usual Kummer conditions.** The two specified full critical-symbol readings have not been proved nonzero for infinitely many study primes.

Let $E_d:y^2=x^3-d^2x$, $d=1,137,219$, and take a sufficiently large good split prime $p=\pi\bar\pi$ of $K=\mathbb Q(i)$, with the primary $\pi$ connected at the chosen embedding. Let $\chi_D$ be the primitive quadratic Dirichlet character of discriminant $D=1,137,876$, respectively. Write $\delta_d=\chi_D(p)$, $\alpha_d=\delta_d\bar\pi$, $\beta_d=\delta_d\pi$, and $c=1+p$. The $p$-stabilization under consideration is $f_{d,\beta_d}(z)=f_d(z)-\alpha_d f_d(pz)$ for the rational newform of $E_d$. Set $D_0=\{0\}-\{\infty\}$.

There is a unique plus critical eigensymbol $\Phi$ of $f_{1,\beta_1}$ over $\mathbb Q_p$, with the following normalization. Put $J(w)={\bf1}_{\mathbb Z_p^\times}(w)\log_p^2\langle w\rangle$, with value zero on the nonunits, and put
$
 m_p(D)=\sum_{a\bmod D}\chi_D(a)\,
 \Phi(\{a/D\}-\{\infty\})
                   \bigl(z\longmapsto J(z+a/D)\bigr).
 \tag{1}
$
For $D=1$ take $a=0$ with weight one. The normalization is $m_p(1)=1$. For $d=137,219$ these two actual numbers satisfy
$
 m_p(D)=0\quad\Longleftrightarrow\quad B'_d(1)=0,\qquad
 B_d(s)=\mathcal K_d\bigl(\psi_d^*\langle\psi_d^*\rangle^{s-1}\bigr).
 \tag{2}
$
Here $\mathcal K_d$ is the connected Katz measure at the original modulus $d(1-i)^3$ in the Néron frame. In particular $m_p(D)\ne0$ implies finiteness of the corresponding usual $\operatorname{Sha}(E_d/\mathbb Q)[p^\infty]$ without a nondegeneracy hypothesis on a height. This assertion uses the full $\mathbb Q_p$ value. For a nonzero value there is no prescribed bound on its valuation. We prove below both the critical analytic comparison and the assertion that the indicated translated symbols are nonzero generators in the minimal levels.

## From the two-variable measure to the critical derivative

Use arithmetic Frobenius for the Gaussian ideal character $\psi_d$ of $E_d$, and $\psi_d^*=\psi_d^c$, so that $\psi_d\psi_d^*=\mathcal N$, the norm character. With the coordinates of [the reverse-centre multiplicity theorem](https://github.com/Rogerhu12/math-research-public/commit/05728fa20eefca1edbd0ddfa22c17d38b1d3480d), the connected measure on the branch $\omega(\psi_d^*)$ is
$
 F_d(c^k-1,c^{k+b-1}-1)=
 \mathcal K_d\bigl(\omega(\psi_d^*)\langle\psi_d\rangle^k
                              \langle\psi_d^*\rangle^b\bigr).
$
In particular $F_d=ZG_d$ with coordinates $X,Z$ in this order. For $d=1$ the same factor follows by exactly the anticyclotomic assertion used there: $W(E_1/\mathbb Q)=+1$ (its central value is nonzero), so [Agboola–Howard, Corollary 2.1.5](https://aif.centre-mersenne.org/item/10.5802/aif.2206.pdf) kills the full projection of the $\psi_1^*$ twist to the anticyclotomic line $b=1-k$, with the finite component held fixed. A series vanishing on that entire formal line belongs to $(Z)$. Set $\eta_h=\langle\mathcal N\rangle^h$, the restriction to $K$ of the even cyclotomic character of $\mathbb Z_p^\times$. Then the two evaluations actually used are
$
 B_d(1+h)=F_d(0,c^h-1),\qquad
 \mathcal K_d(\psi_d^*\eta_h)=F_d(c^h-1,c^{2h}-1).
$
Their derivatives at zero have ratio $2$ in the sense of the identity
$
 \left.\frac{d}{dh}\mathcal K_d(\psi_d^*\eta_h)\right|_0
       =2\log_p(c)\,G_d(0,0)=2B_d'(1).
 \tag{3}
$
Both sides may vanish.

[Lei–Loeffler–Zerbes, *Critical slope $p$-adic $L$-functions of CM modular forms*, §§1.3, 2.3, Proposition 2.22, Theorem 3.2, Definition 3.3 and Theorem 3.4](https://arxiv.org/pdf/1112.5579) identify the critical Kato distribution. Their ideal character and its Galois avatar have reciprocal values at arithmetic Frobenius, so $(\psi_\lambda^\iota)^{-1}=\psi_d^*$ here. Their proof of Theorem 3.2 separates the logarithmic factor evaluated at $\eta$ from the Katz factor evaluated at the twisted character. In weight two, $(-1)^{k-2}\eta_h(\delta_{\rm cc})=1$, since $\delta_{\rm cc}$ induces complex conjugation on the cyclotomic field, and $\ell_0(\eta_h)=h$. Their form with conjugated Fourier coefficients equals $f_d$. With their measure $\mathbb L$ and their matched differential $\omega_d$, the scalar critical distribution is consequently
$
 L^{\rm Kato}_{p,\beta_d}(\eta_h)=
 \Omega_{p,d}^{\iota}\,h\,\mathbb L_{fp^\infty}(\psi_d^*\eta_h),
 \qquad \Omega_{p,d}^{\iota}=(\iota\gamma_d)/(\iota\omega_d).
 \tag{4}
$
Take the Betti comparison vector with both signs nonzero. Proposition 2.22 identifies $\mathbb L$ with de Shalit's measure, and Note 2.23 records the Artin sign convention. Passing to the connected normalization of [the marked reverse formula](https://github.com/Rogerhu12/math-research-public/commit/deed8f565c5cc304ad237e692ba9e5a02e41bc9a) introduces a nonvanishing analytic frame factor $u_d(h)$ with $\mathbb L(\psi_d^*\eta_h)=u_d(h)\mathcal K_d(\psi_d^*\eta_h)$. Indeed the ray character on arithmetic Frobenius is already as in (3), the conductor deletes just the old primes where $\psi_d^*$ ramifies, and both $p$ factors are those of the same primitive connected measure. Compare in the original Katz interpolation range using the same Néron periods: changes of generators of the old ray and changes of integral formal-group coordinate give evaluations of units to the varying weights, and the overall sign and first local translation of the marked formula give a fixed sign and a group-like unit. Equivalently use the common measure in Proposition 2.22 throughout and perform the fixed Néron change once. The branch at $d=1$ is obtained at the primitive dyadic conductor $(1-i)^3$. If an auxiliary coprime ideal is used in constructing the comparison CM-pair at this small modulus, push down by its norm relation; choosing one at which the reverse Euler factor is nonzero leaves a nonvanishing germ. No derivative of a frame factor enters the final calculation since the Katz value itself is zero at the centre. Equations (3) and (4) give
$
 \left.\frac{d^2}{dh^2}L^{\rm Kato}_{p,\beta_d}(\eta_h)\right|_0
       =4\Omega_{p,d}^{\iota}u_d(0)\,B'_d(1).
 \tag{5}
$
The unramified crystalline period belongs with the Katz value. After choosing the rational critical basis, the two rational Kato and symbol distributions on the plus sign differ by an element of $\mathbb Q_p^\times$. This last assertion uses their rational definitions and the signwise proportionality of LLZ Theorem 3.4, and does not assign a unit valuation or a rational value to the bare crystalline period. If the plus distribution were zero, one can still take its rational proportionality scalar to be one.

For $d=1$ the interpolation formula for $\mathcal K_1(\psi_1)$ has nonzero Euler factors and is proportional to $L(E_1,1)\ne0$, the rank-zero value used in [the common ordinary denominator](https://github.com/Rogerhu12/math-research-public/commit/382b307b205769d80b34e5b1f016e1137a90057b). In particular the unit root cannot equal one. [Agboola, *On Rubin's variant of the $p$-adic Birch and Swinnerton-Dyer conjecture II*, Theorem A(a)](https://doi.org/10.1007/s00208-010-0533-3) gives a simple reverse zero for this curve without any assumption on a height. Together with (3)–(5) this proves that the plus critical symbol of $E_1$ has a nonzero second cyclotomic derivative. Choosing the path orientation $D_0$ once, this derivative is its value on $D_0$ tested against $J$. [Bellaïche, *Critical $p$-adic $L$-functions*, Theorem 1, Proposition 2.15(iv) and §§3.1–3.2](https://arxiv.org/pdf/0912.2925) gives a one-dimensional simultaneous eigenspace on each sign for these CM refinements. The required decency holds by Proposition 2.15(iv), since all three newforms have CM. It is defined over $\mathbb Q_p$: all eigenvalues lie there, and finite-slope generalized eigenspaces commute with scalar extension; the joint kernel of the eigen-equations on a finite-dimensional rational slope space commutes with extension as well. Therefore the normalization $m_p(1)=1$ exists and is unique over $\mathbb Q_p$.

## The two primitive twist operators at minimal level

Use the symbol right action $(\Phi|A)(D)=\Phi(AD)|A$. On distributions of weight zero the matrix $u(t)=\left(\begin{smallmatrix}1&t\\0&1\end{smallmatrix}\right)$ shifts a test function by $z\mapsto z+t$. Write $R_\chi=\sum_{a\bmod D}\chi(a)|u(a/D)$ on the integral-translation-invariant input. The expression (1) is literally $(R_{\chi_D}\Phi)(D_0)(J)$. The unit restriction is part of the shifted test separately for each $a$. The translation construction appears in [Pollack–Stevens, *Overconvergent modular symbols and $p$-adic $L$-functions*, §9.3](https://smf.emath.fr/system/files/2017-08/ens_ann-sc_44_1-42.pdf). Their §9.4 also studies twists of the level-32 CM symbol at $5$.

For conductor $D'$ coprime to $32p$ the usual twist action on a form of trivial character gives a symbol of level $32p(D')^2$ and character $\chi^2$. In the present quadratic case this is trivial. Conjugating a level matrix through $u(a/D')$ permutes the residues by a square modulo $D'$ (the diagonal entries are mutual inverses); integral translations have no effect. At a good $\ell\nmid D'$ the Hecke double cosets reindex the residues by $\ell^{\pm1}$, both of which give the multiplier $\chi(\ell)$. This holds for the selected $U_p$ with its upper triangular cosets. At each odd prime $\ell\mid D'$ the terms of $U_\ell$ sum to zero: multiplying $u(a/D')$ by $\left(\begin{smallmatrix}1&j\\0&\ell\end{smallmatrix}\right)$ groups the residues $a+jD'/\ell$ before a common $\mathrm{diag}(1,\ell)$. The nontrivial local character sums to zero in every such group. The involution for the sign sends $a$ to $-a$, thus changing the sign by $\chi(-1)$.

For clarity, nonvanishing is a statement about the *whole translated symbol*. On the finite translation module generated by $\Phi$, translation by one acts trivially. Fourier transform on the translations modulo $D'$ gives for primitive quadratic $\chi$
$
 R_\chi^2\Phi=\tau(\chi)^2\prod_{\ell\mid D'}(1-e_\ell)\Phi,\qquad
 e_\ell=\frac1\ell\sum_{a\bmod\ell}|u(a/\ell).
 \tag{6}
$
In fact the Fourier transform of the character vanishes at every nonprimitive frequency and is $\overline\chi(b)\tau(\chi)$ at each primitive frequency. We use (6) only in characteristic zero. At an odd good $\ell$, take normalized trace back to spherical level, equivalently average over $K_\ell=\mathrm{GL}_2(\mathbb Z_\ell)$ in the tame-level tower. For $a\not\equiv0\bmod\ell$ the local double coset of $u(a/\ell)$ is the distance-two sphere of the tree, modulo its centre. Weight zero and trivial central character let the centre act trivially here. The distance-two sphere contains $\ell(\ell+1)$ vertices; composing the distance-one adjacency operator with itself counts each of them once and the original vertex $\ell+1$ times. Thus the trace of $1-e_\ell$ on our spherical vector equals the nonzero scalar
$
 \frac{\ell-1}{\ell}\left(1-
    \frac{a_\ell(E_1)^2-(\ell+1)}{\ell(\ell+1)}\right)
 =\frac{(\ell-1)((\ell+1)^2-a_\ell(E_1)^2)}{\ell^2(\ell+1)} .
 \tag{7}
$
Nonvanishing follows from the Hasse bound. These traces can be performed successively: in the expansion of the product of the commuting $e_\ell$, each rational upper translation is integral at the other good primes and its local denominator records exactly the indicated distance-two correspondences. Equivalently take their product spherical double coset by the Chinese remainder theorem in the tame tower; the test at $p$ is transported by the original symbol action. The simultaneous trace is the product of (7). This proves nonvanishing in (6), including after a tame translate at $2$. It proves the assertion at $137$ outright.

The conductor $876=4\cdot219$ requires the ramified old place. For coprime discriminant factors the Chinese remainder theorem on $u(a/D)$ gives
$
 R_{\chi_{876}}\Phi
  =-R_{\chi_{-219}}R_{\chi_{-4}}\Phi
  =-2 R_{\chi_{-219}}\bigl(\Phi|u(1/4)\bigr).
 \tag{8}
$
Indeed $\chi_{-4}(219)=-1$, $\chi_{-219}(4)=1$. Also $U_2\Phi=0$ at level $32$, and its two cosets factor the common invertible $\mathrm{diag}(1,2)$ on the right. Consequently $\Phi|u(1/2)=-\Phi$, and the two terms of $R_{\chi_{-4}}$ give the last equality. The matrix $u(1/4)$ normalizes $\Gamma_0(32p)$: for a level matrix with entries $a,b,c',d'$, we have $32p\mid c'$ and $a\equiv d'\pmod8$, as odd residues square to one modulo $8$. Thus the conjugated upper-right entry $b+(d'-a)/4-c'/16$ is integral and the lower-left entry is still $c'$; the inverse conjugation has the same properties. Its sign is the opposite sign by (8)'s odd dyadic character. Its odd Hecke system is the $\chi_{-4}$ twist of $E_1$, hence the same CM packet ($a_\ell=0$ at inert good primes). Its $U_p$ is unchanged for split $p$, and $U_2=0$ still follows by the two cosets. The nonzero vector $\Phi|u(1/4)$ is spherical at $3,73$ and (7) applies at each. Now $\chi_{-219}$ has odd conductor $219$ prime to $32p$, so its twist returns the plus sign and has level $32\cdot219^2p$. Both the $3$ and the $73$ coefficients at the ramified primes are zero. This is the minimal tame level of the specified newform: the new quadratic character raises each previously unramified two-dimensional local parameter to conductor exponent two, and twisting by $\chi_{-219}$ at $2$ is unramified. Equivalently its modular form is the twist by $\chi_{876}$ since $E_1$ admits the $\chi_{-4}$ self-twist. The corresponding argument at $137$ gives $32\cdot137^2p$. Thus for both original curves the translated plus symbol is a genuine nonzero vector on the single critical eigenline at minimal tame level, with $U_p$-eigenvalue $\chi_D(p)\beta_1$. Applying LLZ Theorem 3.4 on that sign now gives (2). Finiteness in (2) follows from the original strict reverse-branch control in the marked reverse formula, or from (2) of the reverse-centre multiplicity theorem.

## The one-logarithm test on the companion

There is also an explicit first-derivative version of exactly the same weighted paths. Since the slope-one CM refinement is theta-critical, its true critical eigensymbol specializes to zero. The distribution exact sequence in [Bellaïche, §3.2.3](https://arxiv.org/pdf/0912.2925) gives a unique preimage $\Psi$ with $\Phi=\Theta_0^*\Psi$, where $\Theta_0$ is normalized as the transpose of differentiation of the test function. Its source carries the weight $-2$ distribution action times determinant. Before the determinant twist $\Psi$ has the opposite sign and has $U_p$ eigenvalue $\beta_1/p$; the determinant is $p$ on the $U_p$-cosets and $-1$ on the sign involution. This is the symbol with the weight-zero companion eigensystem. On $q$-expansions the differential $q\,d/dq$ takes the companion with zero constant term in its positive Fourier part to $f_{1,\beta_1}$, with positive coefficients $(a_n(E_1)-\alpha_1 a_{n/p}(E_1))/n$, where $a_{n/p}=0$ if $p\nmid n$.

All translations in (1) have determinant one. On the unit discs the derivative of $J(w)$ is $2\log_p\langle w\rangle/w$, and on nonunit discs it is zero. Hence
$
 m_p(D)=2\sum_{a\bmod D}\chi_D(a)\,
 \Psi(\{a/D\}-\{\infty\})
 \left(z\longmapsto {\bf1}_{\mathbb Z_p^\times}(z+a/D)
            \frac{\log_p\langle z+a/D\rangle}{z+a/D}\right).
 \tag{9}
$
The bracket is defined to be zero off the displayed unit domain. These are locally analytic tests on residue discs and are available on the finite-slope eigensymbols. With the normalization already imposed, the right side for $D=1$ is exactly one. For $d=137,219$, the [fixed Robert evaluation](https://github.com/Rogerhu12/math-research-public/commit/deed8f565c5cc304ad237e692ba9e5a02e41bc9a) reads the corresponding Katz derivative with its full dyadic divisor, Néron frame and local factor:
$
 B'_d(1)=-\frac{1-\delta_d/\pi}{4\bar f}
   \int_{\mathbb Z_p^\times}\frac{\log_p y}{y}\,d\mathcal U_d(y),
 \qquad \mathcal U_d(a+p^n\mathbb Z_p)
       =\delta_d^n\log_p g_d(a\Omega/\bar\pi^n).
$
Equations (1), (5) and (9) specify the symbol path, both changes of tangent, and the period ambiguity in comparing this integral to a rational modular-symbol value. The rank-zero value fixes the scale of the one level-32 symbol common to the three tests. Simultaneous vanishing of its two indicated quadratic-twist readings is still possible in the argument; a nonzero value for at least one of them for infinitely many split primes remains to be proved.
