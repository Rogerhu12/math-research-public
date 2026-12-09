# One rational quaternionic test vector and integer second moments for the original two twists

**Status: proved intermediate result; neither topic goal is complete.**

Put $K=\mathbf Q(i)$, $A=137$, $B=219$, $C=AB=30003$ and $E_d:y^2=x^3-d^2x$. Write $\psi_d$ for the type-one CM character of $E_d$ with the same CM embedding as in R165. We use the two quadratic characters on $K$
$
 a=\chi_{137}\circ N,\qquad b=\chi_{-219}\circ N.
$
On $K$, $\chi_{-219}\circ N=\chi_{876}\circ N$. The study primes are the sufficiently large $p$ split in $K$ with $\chi_{137}(p)=\chi_{-219}(p)=-1$. This is precisely the ray of [R165, especially (6)–(9)](https://github.com/Rogerhu12/math-research-public/commit/50dc438a5818e909b92e813762ec76558d77f848). For each such $p$ choose its ordinary CM embedding, an anticyclotomic generator and the sign of the variable $W$ as there. R165 gives a scalar $f_1(W)$ on the actual $E_1$ zeta line, normalized by the dual exponential. With $s_d$ the corank of the **usual** $\Sha(E_d/\mathbf Q)[p^\infty]$, it gives
$
 \operatorname{ord}_0 f_1
 =\tfrac12(\operatorname{ord}_0 L_A^-+\operatorname{ord}_0 L_B^-)
 \ \ge 2+(s_A+s_B)/2.                                      \tag{1}
$
The factors enter as $(L_A^-)^\iota L_B^-$ on this slice. We give a single fixed rational elliptic curve and a single fixed rational definite-quaternionic function, independent of $p$, from which to read this second-order test. The local comparison is over characteristic zero. The finite test below uses ordinary rational integers.

**The quartic twist and the old marks.** For $d=-30003$ let $\delta_d$ be the fourth-power residue character, with value $\sigma(\sqrt[4]d)/\sqrt[4]d$ on arithmetic Frobenius over $K$. Choose
$
 m_0=\delta_d^{-1},\qquad m=a m_0,\qquad
 E': y^2=x^3+30003x.
 \tag{2}
$
Then $m_0^2=m^2=ab$, and the type-one character of $E'$ is $\psi'=\psi_1 m_0$. Indeed over $K(\sqrt[4]d)$ the isomorphism from $E_1$ sends $(x,y)$ to $(u^2x,u^3y)$ with $u^4=d$. Relative to $[i](x,y)=(-x,iy)$ its change under $\sigma$ acts by $[\delta_d(\sigma)^{-1}]$. This works on the Tate module at every prime away from the chosen arithmetic Frobenius. Both $m_0,m$ have trivial restriction to the rational ideles. For $m_0$, conjugation takes the fourth roots of unity to their inverses, and its restriction to the rational ideles is trivial by transfer: at split places the factors are inverse; on an idele the global transfer to $K$ of an element outside $G_K$ is its square, on which $\delta_d$ is one (the splitting field has dihedral group and each such element has square one there). The restriction of $a$ is also trivial.

We spell out why (2) uses permissible *actual* orientations of the three forms of R165. Choose a prime above each of $137,73$. A rational quartic character $\kappa_l\bmod l$ has square $\chi_l$ and is even, as $l\equiv1\bmod 8$. Set $\kappa=\kappa_{137}\kappa_{73}$. For the R165 characters one can choose the signs of these two characters and the quartic character at $3$ so that
$
 \lambda_1^c\lambda_2/(\kappa\circ N)=m_0,\qquad
 \lambda_1\lambda_2/(\kappa\circ N)=m,\qquad
 \lambda_0(\kappa\circ N)=\psi'.
 \tag{3}
$
Here $\lambda_1$ has the quadratic character at the selected $137$ prime; $\lambda_2$ has the quadratic character at the selected $73$ prime, a primitive quartic character of $\mathbf F_9^\times$ at $3$, and its unit correction modulo $(1+i)^2$. To see the full identity, for each primary odd Gaussian $z$ prime to $C$ apply quartic reciprocity $(d/z)_4=(z/d)_4$. The reciprocity sign is one because $d=-30003\equiv1\bmod4$ is primary and $N(d)=d^2\equiv1\bmod8$. The two primary split factors at each $l$ give inverse quartic residue characters on the rational residue identifications. At the two primes over $137$, the exponents of $\lambda_1^c/(\kappa_{137}\circ N)$ are $(-1,1)$ in the selected order. At the primes over $73$ those of $\lambda_2/(\kappa_{73}\circ N)$ are $(1,-1)$. Thus in each pair one of the two possible $\kappa_l$ gives the required inverse fourth-power symbol. At $3$ choose the inverse symbol of the inert prime. For the odd part the value on $i$ is $i^{\pm(34+34+18+18+2)}=-1$ (these are the residue-field norm exponents, with a common sign before passage to rational residue identifications). Its value on $-1$ is one. Restoring arbitrary generators from primary ones therefore requires precisely the unit character modulo $(1+i)^2$ nontrivial on $i$. This accounts for the dyadic factor of (3), including its sign. Since $K$ has class number one, its values on primary generators prove the identity of Hecke ideal characters. Finally $\lambda_0=\psi_A/(\lambda_1^c\lambda_2^c)$ and $m_0^2=ab$ imply the last equality in (3), or use the cancellation of the two central characters. In particular $\mathrm{AI}(\lambda_0)\otimes\kappa$ is the primitive form of $E'$. Its conductor is $32(3\cdot73\cdot137)^2$: at $2$ the conductor exponent $3$ of the CM character of $E_1$ exceeds that of $m_0$, which is $2$; at $3$ one has residual conductor one over the unramified quadratic field; at $73,137$ both conjugate components have conductor exponent one.

Let $\pi'$ denote this rational weight-two representation. For every finite anticyclotomic character $\eta$ in the study direction the primitive Rankin factors are, in classical normalization,
$
 L(\pi'/K,m_0,1)=L(E_1,1)L(E_C,1),\qquad
 L(\pi'/K,m\eta,1)=L(\psi_B\eta,1)L(\psi_A\eta^{-1},1).
 \tag{4}
$
In fact the two factors for a character $\chi$ are those of $\psi'\chi$ and $\psi'\chi^{-1}$, after conjugating ideals in the second factor. The first product in (4) is nonzero by the rank-zero certificates in R162. The second vanishes at $\eta=1$. R165 identified the common toric algebra of discriminant $3$; twisting both the representation and toric character as in (3) leaves the integrand unchanged. We use the definite algebra $\mathcal D=K\oplus Kj$ with $jz=\bar z j$, $j^2=-3$. Its Hilbert symbols are $-1$ just at $3,\infty$: at $3$ the valuation of $-3$ is odd and $K_3$ is unramified, and the remaining possible finite place $2$ is split by reciprocity.

**A common rational vector.** Transfer $\pi'$ to $\mathcal D^\times$. Its infinite factor is the trivial representation. It has a rational model as functions on a finite definite double quotient: at a sufficiently fine fixed level the rational Hecke equations defining its good eigenvalues cut out the rational isotypic subspace, and strong multiplicity one identifies its complexification with the desired finite-level subspace. We can choose a vector $v$ in that rational model with all the following properties:
* it is spherical at every prime away from $2,3,73,137$;
* $R(j)v=v$ separately at the four old places;
* both $m_0$ and $m$ have nonzero **local** toric functional on $v$ at each old place.

Here and below the maximal orders away from $6$ can be chosen to contain $\mathcal O_K$ and $j$, with $j$ a unit. At $3$ the depth-zero representation on the two residue-character lines contains the desired quartic characters on $\mathbf F_9^\times$. Their central values at $3$ agree. At $2$ the two characters are identical, and the local toric functional on the split algebra exists by R165. At $73,137$ both characters restrict on either split unit factor to primitive quartic characters; the local representation is a principal series. For a concrete vector before imposing $j$-symmetry, the diagonal Kirillov function of the normalized newform is $\mathbf 1_{\mathbf Z_l^\times}$ because both inducing characters ramify. Translating by $n(1/l)$ multiplies it by the additive character $y\mapsto\psi_l(y/l)$. Integrating against either unit character gives its primitive Gauss sum divided by $l-1$, which is nonzero. Fixed changes of basis putting the torus in this split model are allowed at these two fixed primes.

At *each* old place both local characters are distinct from their own inverses. For $2$ their common value at $i$ is $-1$, and their value at $1+i$ squares to $-1$ since $(1+i)^2=2i$. At $3,73,137$ use their quartic unit restriction. If $\ell_\chi$ is a nonzero toric functional, then $\ell_\chi\circ R(j)$ has toric character $\chi^{-1}$. These are linearly independent. Since $R(j)^2=1$ in the central-trivial representation, $\ell_\chi$ is nonzero on its $+$-eigenspace. At the four old places simultaneously, take a sufficiently fine open compact, intersect it with its $j$-conjugate at each old place, then apply the four commuting rational projectors $(1+R(j_l))/2$. The two products of old local functionals are nonzero linear forms on the resulting tensor product, including if they are proportional. Their kernels cannot cover the rational points of this space, which are Zariski dense in its complexification. This gives the asserted common *single* rational vector; it need not be a pure tensor. The toric product formula and the duality below extend by bilinearity to such vectors. After one fixed integer scaling, all the values of $v$ on its finite quotient are rational integers. This scaling is independent of $p$. For the same reason its value under $R(j)$ at every remaining good prime is unchanged.

Use one ordinary local root $\alpha=\alpha'(p)$ for $E'$ throughout. Thus $\alpha\in\mathbf Z_p^\times$ and $\beta=p/\alpha$ has valuation one. At the split study prime choose integral eigenline coordinates for $K_p$ in which $j$ is
$
 J=\begin{pmatrix}0&-3\\1&0\end{pmatrix}.
$
Such coordinates exist in the chosen good maximal order: $j$ interchanges the two summands in its integral $\mathcal O_{K,p}$-module and its off-diagonal entries are units, with product $-3$. Put $d_0=\operatorname{diag}(-3,1)$, $s_r=\left(\begin{smallmatrix}p^r&1\\0&1\end{smallmatrix}\right)$ for $r\ge1$. Then
$
 s_r^{-1}d_0^{-1}J s_r=
 \begin{pmatrix}-1&0\\p^r&1\end{pmatrix}\in K_0(p).
 \tag{5}
$
The degree-zero reference period at $m_0$ is genuinely nonzero by (4), the selected local test data, and the classical Waldspurger formula. Spherical tests at good places have nonzero local toric integral with the unramified characters in this assertion.

**Comparison with the ordinary diagonal line.** Write $\Theta_\chi$ for the ordinary toric measure formed from $v$ on the anticyclotomic branch through $\chi=m,m_0$. The ordinary quaternionic interpolation and its bilinear product formula are those of [Disegni, *The p-adic Gross–Zagier formula on Shimura curves*, Theorems A and C.3, §10.1–10.2](https://arxiv.org/pdf/1510.02114). The corrected constant in C.3 is $c_K/2$ [part II, Appendix B, items 1–3](https://arxiv.org/abs/1907.13040); the local discriminant correction at a good split study prime is one. The two local Kirillov functions in (10.1.2)–(10.1.3) coincide, both being $\mathbf1_{\mathbf Z_p\setminus\{0\}}(y)|y|\alpha(y)$ since the central character is trivial; the two test translates $s_r,s_r^*=p^{-r}s_r$ also coincide in the representation. Identify the contragredient with the same rational representation via its invariant pairing, taking the scalar normalizations of their two ordinary vectors equal. In the second period use $R(j^{-1})v$ away from $p$, which equals $v$ for our choice. Left multiplication by the rational $j$ and the change $t\mapsto\bar t$ identify the inverse-character period with the original one. At $p$ the remaining factor $J s_r$ is $d_0s_r$ times (5), fixing the ordinary line vector. Thus at a finite-order $\eta$ the only varying factor is $(\chi\eta)_p(d_0)^{-1}=\eta_p(d_0)^{-1}$. This is a group monomial, a unit at the origin. The argument uses actual finite integrals and applies also before summing old translates. In the bilinear formula the away-from-$p$ pairing is nonzero at $\eta=1$ because the two paired local toric functionals on our two vectors are both nonzero, including on the projected old tensor if $v$ is not pure. Indeed the integrated matrix coefficient at each old place has rank one on the two test spaces by multiplicity one; their resulting product is the old functional times its dual on the two global tensors. The finite-order pairing away from $p$ varies by a function regular and nonzero at this point (cf. Disegni, Theorem C.2). After these choices $\Theta_m^2$ is the Rankin $p$-adic $L$-function on this branch times a germ regular and invertible at $W=0$.

We verify the $p$-normalization in comparing with (1). At a primitive ramified $\eta$ of local conductor $p^r$, the two local finite characters on $\mathbf Q_p^\times$ at the split places are inverses. The product of their Gauss sums with opposite multiplicative character and the same conductor-zero additive character is $p^r$ because $\eta(-1)=1$. In Disegni's notation each integral in Theorem A is over $p^{-r}\mathbf Z_p^\times$, with additive measure giving $\mathbf Z_p$ volume one. Its unramified twisting factor is $(\chi_w(p)\alpha)^{-r}$ times the possible unramified part of $\eta_w$ to exponent $-r$. The two $\chi_w(p)$ cancel and so do the two unramified parts of $\eta_w$. The resulting product is $p^r\alpha^{-2r}$. The remaining local Rankin $L$-factor is one for ramified $\eta$ and the remaining normalization is constant in $r$.

For the two primitive Katz factors use [Castella, Theorem 2.1.1](https://arxiv.org/pdf/2204.09608). The input on the two branches is $\psi_d^{-1}\eta^{\pm1}$. At the nonunit CM place put $\pi_d=\psi_d(\mathfrak p)$, $\alpha_d=p/\pi_d$. For a ramified local character the modified factor of that theorem is $\epsilon(0,\psi_d^{-1}\eta^{\pm1})^{-1}$. With the same additive character the local epsilon factor is the unramified value at $p$ to power $r$ times the Gauss sum of the inverse of its unit character. Its reciprocal is therefore $\alpha_d^{-r}$ times the Gauss sum of the unit character, including its reciprocal unramified $\eta$ factor. This gives $p^r(\alpha_A\alpha_B)^{-r}$ on the two branches. On the chosen ray $\alpha_A=\alpha_B=-\bar\pi$, where $\bar\pi$ is the unit root of $E_1$, and $m_0(\bar{\mathfrak p})^2=a(\bar{\mathfrak p})b(\bar{\mathfrak p})=1$, so $\alpha^2=\alpha_A\alpha_B$. If the two additive characters differ by a local unit, their frequency characters produce only a group monomial. In particular the comparison has no residual factor to the power of the conductor exponent $r$.

The fixed periods, adjoint value and unramified constants are independent of $\eta$. The deleted old Euler factors in Katz's interpolation give group-polynomial factors invertible at the origin (for each deleted unramified weight-one CM Euler factor the inverse central root has complex absolute value different from one). Thus (4) and finite-order interpolation identify the Rankin function near the origin up to a nonzero constant and a unit with $(L_A^-)^\iota L_B^-$. One can compare the periods after fixing the complex and $p$-adic embeddings; if a common scalar is taken as a ratio of specializations, R165 supplies nonzero one-variable series on this slice. Bounded one-variable measures are determined by their values at characters of arbitrarily high $p$-power order: after scaling, a nonzero integral series over a discrete valuation ring has only finitely many zeros in the open disc by Weierstrass preparation. The same argument applies after clearing the old Euler polynomials and the denominators of the bounded sections (Disegni, Theorem A and §10.2). The $m_0$ branch has nonzero constant term, including its two ordinary unramified $p$ factors: a root $\alpha$ of complex absolute value $\sqrt p$ cannot equal a root of unity or $p$ times one. Consequently
$
 \operatorname{ord}_0\Theta_m=\operatorname{ord}_0 f_1,\qquad
 \Theta_{m_0}(0)\ne0.                                       \tag{6}
$
The order statement is unchanged by inversion of the chosen topological generator. All fixed nonzero scalar factors in this comparison are over characteristic zero. Integrality for the next computation instead comes directly from the rational quaternionic vector.

**Integer moments without the ordinary stabilizer.** We specify the finite sets and the absolute scaling of the measure used in the integer assertion. Use the finite idelic torus
$
 \mathcal T=K^\times\backslash\widehat K^\times/\widehat{\mathbf Q}^{\,\times}.
$
Take a fixed sufficiently small subgroup of its old local units which fixes $v$ and is in the kernels of the old characters, using the full integral torus at all other good primes away from $p$. At $p$ take the ratio-units equal to $1\bmod p^r$ in $(K_p^\times/\mathbf Q_p^\times)\simeq\mathbf Q_p^\times$. Quotienting by these groups gives a finite abelian group $G_r$. All the functions used below are invariant under them; at the split place this follows also directly by conjugating the ratio-unit by $s_r$. Choose the orientation of the anticyclotomic quotient and project $G_r$ onto $\Gamma_r=\mathbf Z/p^{r-1}\mathbf Z$ for $r\ge1$, written additively, compatibly in $r$. To check this labeling, the torus for $K$ has class number one, and with no old congruences its ring class group of conductor $p^r$ is $(\mathbf Z/p^r)^\times$ modulo the image of the four Gaussian units. Their ratio image has order at most four. The fixed old congruences contribute a group of order bounded by a constant depending only on the old level, and the tame new units have order $p-1$. For sufficiently large $p$ the pro-$p$ part of the quotient is therefore the ratio principal units. Fix any one of its generators. For $r\ge2$ each fibre of $G_r\to G_{r-1}$ has size $p$ and maps bijectively to the corresponding fibre of $\Gamma_r\to\Gamma_{r-1}$. These statements also follow by dividing by the global units first: a global unit whose ratio at $p$ is $1\bmod p$ has rational ratio one for $p>2$. Old index factors are independent of $r$.

Write $v(ts_r)$ for evaluation with the displayed translate only at $p$, and retain the entire old marking of $t$. Define Gaussian integers
$
 A_r(x)=\sum_{\substack{t\in G_r\$t]=x}} m(t)v(ts_r),\quad
 \delta_r=[d_0]\in\Gamma_r,\quad h_r=\delta_r/2\in\Gamma_r .
$
Here $[d_0]$ means the torus idele trivial away from $p$. Let $j_r(x)$ be the centered integer representative of $x-h_r$, in the interval $[-(p^{r-1}-1)/2,(p^{r-1}-1)/2]$. We use the spherical integer
$
 S_r=\sum_{x\in\Gamma_r}j_r(x)^2 A_r(x).                    \tag{7}
$
In particular $S_1=0$. The equality $\overline{A_r(x)}=A_r(\delta_r-x)$ is exact. Indeed if $I_r(\chi)=\sum_{t\in G_r}\chi(t)v(ts_r)$, conjugating the torus by $j$ and using (5) with the spherical vector gives $I_r(\chi^{-1})=\chi_p(d_0)^{-1} I_r(\chi)$. Apply this to $\chi=m\eta^{-1}$ for every character of $\Gamma_r$ and use $m_p(d_0)=1$. The Fourier coefficient of $\overline{A_r}$ at $\eta$ is therefore $\eta(\delta_r) I_r(m\eta^{-1})$. Finite Fourier inversion proves the claimed reflection. It follows that $S_r$ is a rational integer. Also $\sum_xA_r(x)=0$ exactly at every $r$. The entire global $m$-period vanishes on every vector by Waldspurger and (4): use any test and its complex conjugate with the inverse character to get its squared absolute value. This includes the spherical vector translated by $s_r$.

For $r\ge2$, let $\operatorname{inf} A_{r-1}(x)=A_{r-1}(x\bmod p^{r-2})$ (it repeats coefficients, without division). The ordinary compatible measure in the integer normalization is the one with level-$r$ coefficient vector
$
 M_r=\alpha^{-r}\{A_r-\alpha^{-1}\operatorname{inf} A_{r-1}\}.
 \tag{8}
$
To verify this identity, normalize the spherical Kirillov function by its value $1$ at $1$. At $y=p^k u$, $u\in\mathbf Z_p^\times$, it has value $p^{-k}(\alpha^{k+1}-\beta^{k+1})/(\alpha-\beta)$ for $k\ge0$, zero for $k<0$. Thus the local ordinary vector is exactly
$
 v^\circ_\alpha =v_{\rm sph}-\alpha^{-1}R(\operatorname{diag}(p^{-1},1))v_{\rm sph},
$
with Kirillov function $\mathbf 1_{k\ge0}p^{-k}\alpha^k$. Right multiplication of $s_r$ by this diagonal gives $s_{r-1}$. Projecting the second term to $\Gamma_r$ gives precisely the repeated coefficients in (8) by the fibre bijection just proved. Disegni's Lemma 10.1.1(2) uses $\alpha^{-r}s_r v^\circ_\alpha$ with *sum* transition maps. Equivalently, in the probability-measure toric integral the local vector has factor $p^r\alpha^{-r}$ and the volume of a fixed quotient cell is $1/|G_r|$; $p^r/|G_r|$ is a fixed nonzero scalar in $r\ge1$. Hence (8) indeed gives compatible integral group-algebra elements and defines a bounded measure $M$ over $\mathbf Z_p$ after fixing the study embedding of $\mathbf Z[i]$. Its characteristic-zero series is the $\Theta_m$ of (6) up to the stated scalar. No assertion about the valuation of a cohomological period is needed. Its mass and its linear moment are zero by (1) and (6). Set
$
 \mathcal M=\int_{\mathbf Z_p}(x-h)^2\,dM(x)=2[W^2]M(W),
 \qquad h=\lim h_r .
$
The equality follows from $\int1=\int x=0$ and $2\binom{x}{2}=x^2-x$.

The following recovers the full precision of this one joint coefficient from (7):
$
 \boxed{\quad
 \mathcal M\equiv (1-p/\alpha^2)\alpha^{-r}S_r\pmod{p^{\,r-1}},
 \qquad
 \min\{v_p(\mathcal M),r-1\}=\min\{v_p(S_r),r-1\}
 \quad(r\ge2).\quad}                                       \tag{9}
$
Indeed an integral bounded measure can be integrated against $(x-h)^2$ modulo $p^{r-1}$ using $j_r^2$ on each residue class. For a fixed lower centered representative $j$, the upper ones over it are $j+p^{r-2}k$ for $k=-(p-1)/2,\ldots,(p-1)/2$. Their squared sum is $p j^2+p^{2r-4}p(p^2-1)/12$. The constant vanishes upon summing with $A_{r-1}$, by its exact zero mass. Thus (8) gives
$
 S_r\equiv\beta S_{r-1}+\alpha^r\mathcal M\pmod{p^{r-1}}.
$
Iteration loses no digit: every previous error acquires a new factor $\beta$ of valuation one. With $S_1=0$ the resulting coefficient of $\mathcal M$ is $\alpha^r\sum_{j=0}^{r-2}(\beta/\alpha)^j$, congruent to $\alpha^r/(1-\beta/\alpha)$ modulo $p^{r-1}$. The prefactor in (9) is a unit. This proves both assertions, including zero or saturated values.

In particular $\mathcal M$ vanishes in $\mathbf Q_p$ if and only if $p^{r-1}\mid S_r$ for every $r\ge2$. A failure at *any* depth for the chosen study prime gives $\operatorname{ord}_0 f_1=2$ by (1) and (6), hence finiteness of both specified usual primary groups. The reference at $m_0$ gives a nonzero period for the very same $v$, but its constant term uses a different character. We have no proof that the divisibility in (9) fails, at some depth, for infinitely many of these primes.


## Exact source and correction check

The root session read the full comparison passages in Disegni I, Theorems A and C.1–C.3 and §10.1, and [the published part II, Appendix B](https://www.cambridge.org/core/journals/journal-of-the-institute-of-mathematics-of-jussieu/article/padic-grosszagier-formula-on-shimura-curves-ii-nonsplit-primes/5BA1A7801D2D9289ADDDAD475B806D7F). The constant in C.3 is the corrected $c_K/2$; the local discriminant correction is one at the split good study primes used here. The fixed-additive-character interpolation in Theorem A is retained.

The additional [2024 corrigendum, JIMJ 23(6), 2543–2548](https://doi.org/10.1017/S147474802400001X), was read in full on 2026-12-09. Its corrected Theorem B condition concerns places above $p$ nonsplit in $K$; that set is empty here. The present argument uses the positive-sign toric product formula, not the height or vertical-intersection calculation corrected there. The last-page correction to I, Lemma 8.2.1 and Proposition 8.2.2, inserts the global rational factor into a different quotient and does not alter I §10.1 or the finite idelic quotient explicitly defined above. The source comparison is over characteristic zero; no unproved integral period assertion is used in (9).
