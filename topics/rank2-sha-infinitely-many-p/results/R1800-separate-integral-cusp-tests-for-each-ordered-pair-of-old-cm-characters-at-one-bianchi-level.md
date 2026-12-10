# R1800 — Separate integral cusp tests for every ordered pair of old CM characters at one Bianchi level

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-separate-integral-cusp-tests-for-each-ordered-pair-of-old-cm-characters-at-one-bianchi-level.md)。以下保留全部证明正文。

# Separate integral cusp tests for every ordered pair of old CM characters at one Bianchi level

Let $K=\mathbf Q(\sqrt{-3})$, $f=90$, $U=(\mathcal O_K/f)^\times$, $E=E_{225}$ with period lattice $L=\Omega\mathcal O_K$, and $T_s=s\Omega/f$ for $s\in U$. Let
$$
       M=H_1(\Gamma(f),\mathbf Z),\qquad
       \mathcal X=\{\alpha\in\widehat U:\alpha(v)=v
                                            \quad (v\in\mu_6)\}.
$$
Here $\mu_6\hookrightarrow U$ and its values use the chosen embedding of $K$. A character in $\mathcal X$ may be induced from a smaller old modulus; it is the torsion *index* $s\in U$ which is required to be primitive at $f$.

There are simultaneous, individual period coordinates on this one fixed integral homology group indexed by all **ordered** pairs $(\alpha,\beta)\in\mathcal X^2$. Pairs with the same product character and pairs obtained by exchanging the two slots are distinguished. We give actual cusp classes dual to these coordinates up to fixed nonzero constants. This construction concerns the specified Sczech periods of the CM marking. It makes no assertion that these periods span cuspidal cohomology.

## The individual forms and their constants

Use the same lattice normalization of Sczech's $\Phi$ as in [the fixed-level period formula](../notes/2026-12-10-the-two-marked-moments-as-periods-of-integral-classes-at-one-fixed-bianchi-level.md). Define
$$
  L_{\alpha,\beta}([\gamma])
          =-\sum_{s,t\in U}\alpha(s)\beta(t)
                                          \Phi(\gamma)(T_s,T_t).
                                                                    \tag{1}
$$
The labels are fixed on $\Gamma(f)$, so this is a homomorphism. Its values lie in a fixed number field $F$ containing all these roots of unity and the old torsion coordinates, by the CM algebraicity of Sczech's Theorem 9. Since $M$ is finitely generated, a fixed denominator works for all the forms. All coefficients below can be taken in this same field after a fixed enlargement.

For $x,y\in U$ choose $A\in\mathrm{SL}_2(\mathcal O_K)$ whose first column reduces to $(x,y)$. Such choices exist. Modulo $f$ use the determinant-one matrix with rows $(x,0),(y,x^{-1})$ and lift. Surjectivity of reduction here follows by CRT and elementary row operations over each finite local quotient; diagonal matrices $\operatorname{diag}(s,s^{-1})$ and the Weyl matrix are themselves products of elementary matrices. Lift the elementary entries by CRT. Define
$$
           P_{x,y}=\big[A U_f A^{-1}\big]\in M,\qquad
                     U_f=\begin{pmatrix}1&f\\0&1\end{pmatrix}.
$$
Fix one lift for each pair. The resulting period values are independent of these lifts. From the real parabolic formula in [the explicit cusp-loop calculation](../notes/2026-12-10-two-explicit-cusp-loops-splitting-the-integral-marked-period-at-all-large-study-primes.md) one has
$$
       L_{\alpha,\beta}(P_{x,y})
                       =\kappa_{\alpha\beta}\,\alpha(y)\beta(x),
 \qquad
       \kappa_\chi=f\sum_{s\in U}\chi(s)E_2(T_s)\in F^\times .        \tag{2}
$$
Indeed the transformed first torsion coordinate vanishes exactly at $T=yT_s,S=-xT_s$; the second is $-T_s$. The sign of (1) cancels $\beta(-1)=-1$. The remaining factor is $fE_2(T_s)$. This also describes cusps with a nonunit first or second coefficient: their periods on the indicated real translation are zero by primitivity of the marks.

For clarity all the constants in (2) are nonzero, including for old imprimitive product characters. The product $\chi=\alpha\beta$ has $\chi(v)=v^2$. Define on old-coprime ideals
$$
          \Psi_\chi((z))=\chi(z)\bar z^2,\qquad
                          \nu_\chi=\Psi_\chi/N .
$$
It is well-defined on associated generators and its unitary infinity weight is $-2$. Grouping by residue classes in the defining Eisenstein series gives
$$
        \kappa_\chi=6f(f/\Omega)^2 L^{(f)}(\Psi_\chi,2)
                   =6f(f/\Omega)^2 L^{(f)}(\nu_\chi,1).
$$
All Euler factors over $f$ stay omitted. At a unit residue the completed series equals $\wp(T_s)$ since $E_2(0)=0$ on this lattice, giving algebraicity directly. Both $\nu_\chi$ and its square are holomorphic at $1$ in their Hecke $L$-functions by their nonzero infinity weights. The positive Euler product $\zeta_K^{(f)}(s)^3 |L^{(f)}(\nu_\chi,s)|^4 |L^{(f)}(\nu_\chi^2,s)|\ge1$ for real $s>1$ then proves nonvanishing at $1$, as the pole from zeta has order three.

## An integral section for all the ordered coordinates

Form the explicit element of $M\otimes F$
$$
         D_{\alpha,\beta}={1\over |U|^2}\sum_{x,y\in U}
                        \alpha(y)^{-1}\beta(x)^{-1}\,P_{x,y}.
$$
Two independent orthogonality sums in (2) give
$$
       L_{\alpha',\beta'}(D_{\alpha,\beta})
        = \begin{cases}\kappa_{\alpha\beta},
                     &(\alpha',\beta')=(\alpha,\beta),\\
                     0,&\text{otherwise}.
          \end{cases}                                                \tag{3}
$$
All cusp loops are integral. Thus after inverting a single rational integer $D$ which clears $|U|$, the denominators of the finitely many forms and the norms of the finitely many denominators and nonzero $\kappa_\chi$, the map
$$
     M\otimes\mathcal O_F[1/D]\longrightarrow
                         \big(\mathcal O_F[1/D]\big)^{\mathcal X^2},
       \qquad m\longmapsto
                  \big(\kappa_{\alpha\beta}^{-1}L_{\alpha,\beta}(m)\big)
                                      _{(\alpha,\beta)\in\mathcal X^2}
$$
has a section sending each standard basis vector to $D_{\alpha,\beta}$. The operators $D_{\alpha,\beta}\kappa_{\alpha\beta}^{-1} L_{\alpha,\beta}$ are pairwise orthogonal idempotents on this module. These are explicit endomorphisms built from periods and cusp loops; no claim that they are Hecke operators is needed. They remain projections after tensoring with every local coefficient ring away from $D$. Extending coefficient scalars or taking the sum over a specified coefficient orbit can be done *after* the individual tests. Formula (3) distinguishes the individual forms already over the fixed splitting field.

## Descent of the normalized individual periods

The full old torsion field is unnecessary for the normalized coordinates. Indeed on the marked curve $E_C$ the torsion evaluations in Sczech's generators $S=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$ and $U_z$ are Galois-equivariant over $K$. For a nonzero $f$-division point $T$ choose a rational integer $a>1$ with $a\equiv1\bmod f$. With the normalized division function $\psi_a(z)=\sigma(az)/\sigma(z)^{a^2}$, zeta differentiation gives
$$
             (a-a^2)E_1(T)=D\log\psi_a(T),\qquad D=d/dz .
$$
The function on the right and the differential operator are defined over $K$, and $T$ is no zero or pole of $\psi_a$. The nonholomorphic correction cancels in the multiplication identity. Also $E_2(T)=x(T)$; at zero the regularized values $E_1(0)=E_2(0)=0$ follow from unit symmetry. The other terms $E_0$ and $E$ in Sczech's formulas are equivariant as well. Euclidean generation and the cocycle rule now imply equivariance for every group element.

For $\tau\in\operatorname{Gal}(\overline{\mathbf Q}/K)$ let $w\in U$ be its scalar action on $E_C[f]$. Changing $s,t$ to $ws,wt$ in (1) multiplies $L_{\tau\alpha,\tau\beta}$ by $(\tau\alpha)(w)^{-1}(\tau\beta)(w)^{-1}$ when computing $\tau L_{\alpha,\beta}$. The same scalar multiplies $\kappa_{(\tau\alpha)(\tau\beta)}$ when computing $\tau\kappa_{\alpha\beta}$. It cancels in the normalized form. Consequently
$$
        \tau\big(L_{\alpha,\beta}/\kappa_{\alpha\beta}\big)
            =L_{\tau\alpha,\tau\beta}/\kappa_{(\tau\alpha)(\tau\beta)} .
$$
Each normalized individual form and its idempotent are defined over $K(\alpha(U),\beta(U))$. Their Galois orbit sum descends to $K$. In particular if the two characters are the sextic characters of the two original elliptic-curve slots, each individual idempotent already descends to $K$ without a sum over any further pair. All possible character fields here are contained in $\mathbf Q(\zeta_{24})$. Indeed the unit groups at $(2),(5)$ have orders $3,24$, while every unit modulo $9$ is a sixth root of unity times $1+3z$, of order dividing $6$ in that quotient. The latter uses the bijection $\mu_6\to(\mathcal O_K/3)^\times$ and $(1+3z)^3\equiv1\bmod9$.

## Return to the geometric marked rows

For any weight pair use the actual two functions
$F_\alpha(P)=\sum_s\alpha(s)E_1(P+T_s)$ and $F_\beta(P)=\sum_t\beta(t)E_1(P+T_t)$.
They are elliptic by the zero sum of each old weight. They are $\mu_6$-invariant, precisely because the weight on the units is $v$. The $1/\lambda$ times the full-kernel sum of their product $F_\alpha(P)F_\beta([h]P)$ is given by the same Sczech formula (2) of the fixed-level construction for each separate pair. If the ray orbit deletes $P=0$, this subtracts $F_\alpha(0)F_\beta(0)/\lambda$ independently of $h$. Its contribution to either moment is this constant times $\binom m{i+1}$ and hence vanishes at the stated precision for $i=2,3$, $p>3$, away from fixed denominators. For the original target the second factor vanishes already at zero by $L(E_{225},1)=0$.

On a general old residue $l=\lambda\bmod f$ the marked CRT in each slot supplies $\alpha(l)$ and $\beta(l)$, respectively. The input in the homomorphism after the fixed coset lift is $(lT_s,T_t)$. Replacing $s$ by $l^{-1}s$ leaves the common homomorphism (1) multiplied by $\beta(l)$, apart from the fixed geometric period scalings of the two input curves. Thus the *same* family of split coordinates serves every old residue, although the lift defining $[\gamma_h]$ and the characteristic-zero constant in its period can depend on $l$.

An original CM slot with conductor dividing $f$ may be expressed here using its old character on $U$ and primitive $f$-torsion. The result then has all the Euler factors over $f$ removed. Relative to the primitive Hecke conductor, each newly removed good factor in the actual ray group ring is $1-\bar\psi(\mathfrak l)[\operatorname{Art}(\mathfrak l)]/N\mathfrak l$, with the inverse group convention in an inverted slot. Its augmentation is a *fixed* nonzero number since the nontrivial term has complex absolute value $(N\mathfrak l)^{-1/2}$. Hence outside a fixed finite set these extra factors are units on every study $p$-group quotient and preserve the marked local ideal. With $\alpha=\bar\epsilon_{5625}$ and $\beta=\bar\epsilon_{225}$ both conductors already equal $(f)$, and the previous fixed-ray comparison has no such extra factor. In particular (3) extracts this individual original coordinate even in the presence of every other ordered old CM pair. Showing that the classes $B_i(q)$ built from the full logarithm weights have nonzero projection to this particular summand for infinitely many study primes remains open.
