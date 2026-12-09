# R1487 — 原普通Hamilton对数的双CM族投影与固定射线上的几何类

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-ordinary-hamilton-logarithm-in-products-of-two-unary-cm-families-and-a-geometric-class-on-a-fixed-ray.md)。以下保留全部证明正文。

# The original ordinary Hamilton logarithm in the ordinary projection of products of two unary CM families

Let $K=\mathbf Q(\delta)$ with $\delta^2=-3$. Use the fixed Hamilton transfer $f$ of the weight-two CM form $f_{300}$ with its complete old toric character $\Omega$ for the two primitive factors of $E_{225}$ and $E_{400}$. As in [the all-split scalar comparison](../notes/2026-12-09-the-ordinary-logarithm-from-the-original-scalar-hamilton-product-at-every-good-split-prime.md), take $w=s(f-\bar f)/(2\delta)$ with integral old table, and $W(q)=w((q^{-1})^{\rm old})$. Its normalization includes the fixed nonzero rational scalar $s$. For $q=x+by$, where $b^2=-2$ and $ba=\bar a b$, the marked matrix and coordinates are
$$
 M(q)=\begin{pmatrix}x&-2\bar y\\ y&\bar x\end{pmatrix},
 \qquad X=\delta x,\quad Y=\delta y,\qquad NX+2NY=3\,\mathrm{Nrd}(q).
$$
The coefficient $W$ at a quaternion on either axis is zero. The norm is prime to $30$, and old functions on all other tuples are extended by zero. The fixed Hurwitz lattice, including its relation at three, and the old weight are functions of the two integral coordinates modulo a single fixed old modulus. Each right ideal has all 24 generators in the sums below. For a CM character a superscript $c$ denotes precomposition by the nontrivial automorphism of $K$.

Fix a sufficiently large good prime $p=\lambda\bar\lambda$ split in $K$, choose a generator $\lambda$, mark the corresponding completion and put $t=\lambda^{\rm old}$. Choose a normal old congruence subgroup small enough to fix the full old tables for $f,\bar f$, and take an exponent $e$ of the resulting finite compact quotient modulo its rational centers, independent of $p$. Put
$$
 W_j(q)=w(t^{-j}(q^{-1})^{\rm old}),\qquad W_{j+e}=W_j.
$$
The expression refers only to the old argument. In particular it is not permissible to identify all of its $p$-tree sums with the original eigentable. At the marked completion use
$$
 L(z)=2\log_p z-\log_p(-2),\qquad L(-2/z)=-L(z).
$$
The centered logarithm allows unprojected translated tables of nonzero total mass. Write $\alpha,\beta$ for the roots of $T^2-a_p(f_{300})T+p$ with $\alpha$ a $p$-adic unit and $\beta=p/\alpha$. We use $N$ also for the field norm on coordinates; the reduced quaternion norm is denoted by $\mathrm{Nrd}$. The original integral is $J_w=\int_{\mathbf Z_p^\times}\log_p z\,d\mu_{w,\alpha}(z)$ in the probability and stabilization conventions of the [ordinary Hamilton comparison](../notes/2026-12-09-the-ordinary-hamilton-logarithm-and-the-usual-primary-group-of-the-curve-with-coefficient-225.md).

## Reading the unit target with the two genuine input columns

Write $N=p^mM$ with $M$ prime to $30p$. Take the whole primitive norm-$N$ shell $\mathcal P_N$. For $m\ge1$ put
$$
 P_m(j)=\sum_{\substack{q\in\mathcal P_N\\x,y\ {\rm units\ at}\ \lambda}}W_j(q)L(q\infty),\qquad
 D_m(j)=\sum_{\substack{q\in\mathcal P_N\\x,y,\bar x,\bar y\ {\rm units\ at}\ \lambda}}W_j(q)L(q\infty).
$$
Write $Y_0$ for the backwards shift $m\mapsto m-1$. The symbol $Y$ without subscript remains the integral coordinate. For $m\ge2$ one has
$$
                    P_m(j)-D_m(j)=P_{m-1}(j-1).                    \tag{1}
$$
Indeed on a unit target, if the first column has two units the second column either also does or vanishes modulo $\lambda$. In the latter case division on the right by $\bar\lambda$ is integral and removes one determinant factor. The first column of the resulting quaternion still has two units. Conversely from any such quaternion at depth $m-1$ multiplication on the right by $\bar\lambda$ preserves primitivity and gives precisely this exceptional subset. These are bijections of full generators, including at every prime divisor of $M$. The slope at infinity is unchanged, and the old argument acquires the left factor $\bar t^{-1}=t$ modulo rational center, which is the subscript in (1).

Define $C_m$ on the original nonaxial target rows for $W_0$ by choosing the slope of the first column if that column has two units, and otherwise the slope of the second column. Sum $W_0 L$ of the selected slope over these rows. Each chosen unit column represents the true image line modulo $p^m$, including when the other column vanishes modulo $p$. In the second case divide on the right by $\lambda$ instead. The remaining quaternion $q$ has a second column of units and its contribution is $W_1(q)L(q0)$. Now $q'=bqb^{-1}$ interchanges the two input columns, $q0=-2/(q'\infty)$ and $W_1(q)=-W_{-1}(q')$. This latter identity uses the original $b$-conjugacy and $\bar t=t^{-1}$ modulo center. Hence
$$
 C_m=P_m(0)+P_{m-1}(-1)=2P_m(0)-D_m(0).
$$
Iterating (1) through the whole old period gives the exact formula
$$
 (1-Y_0^e)C_m=(1+Y_0^e)D_m(0)
                   +2\sum_{i=1}^{e-1}Y_0^iD_m(-i) .                \tag{2}
$$
For example $m\ge e+2$ suffices throughout. Thus the zeroth layer, where a column can have mixed valuations and the determinant is a unit, has not been substituted into any of the positive-depth calculations. On a full old ray one may take $e=1$.

Let $c(M)$ be the eigenvalue of the complete product of cyclic spheres at the prime powers in $M$. Each fixed nonaxial target vertex at depth $m$ has sum of weights $24c(M)w(v)$ over all remaining shapes and all generators. Its lifts above give the same value of $L$ modulo $p^m$. Moreover the total weight on all nonaxial target vertices at depth $m$ is zero. The full sphere has weight $c(p^m)w(o)=0$, and each axial cap has weight zero because on its axial vertex and predecessor the true old line vanishes. The same applies at every depth to the parent term of the stabilized measure. This proves that the centered integral of $L$ on the unit annulus is $2J_w$. On each unit parent of depth $m-1$, the $p$ logarithms of its child slopes sum to $p$ times the parent logarithm modulo $p^m$ by $\sum_{u=0}^{p-1}u\equiv0\bmod p$. Consequently the [ordinary parent calculation](../notes/2026-12-09-the-ordinary-logarithm-from-the-original-scalar-hamilton-product-at-every-good-split-prime.md) gives
$$
 (1-\beta Y_0)C_m\equiv 48c(M)\alpha^m J_w\pmod{p^m},\qquad m\ge2.  \tag{3}
$$
It applies with the chosen unit columns because it only uses their reductions on each line. Neither a first column of positive depth nor a replaced logarithmic constant has been included in the error.

## The modular forms with all local Euler omissions

Let $\mathcal D_j$ be the $q$-expansion formed with the same four-unit condition and $W_j L(x/y)$, now taking the entire norm shell before rational content is removed. The response below includes the full old-prime depletion, denoted by the superscript $(30)$. For arbitrary $j$, the weight is a finite function of the residues $(X,Y)$. Stratify as in [the marked Hecke source](../notes/2026-12-08-a-fixed-rational-hecke-source-for-the-hamilton-products-and-the-finite-euler-factors-of-their-split-divisors.md) by $((X,\mathfrak m),(Y,\mathfrak m))$ for a sufficiently divisible old modulus $\mathfrak m$. Write $X=d_1A$, $Y=d_2B$ with the chosen integral generators of these fixed ideals. Expand the finite old function in unit characters of the two reduced moduli. The sums over $A,B$ then range over two entire unit residue groups. A character nontrivial on $\mu_6$ contributes zero, including at each weight in the component $s\equiv0\bmod p-1$, since the analytic weight kills these roots. We use ideal characters $\chi((a))=\chi_{\rm res}(a)$ and the same convention for $\psi$. Missing tame Euler factors are maintained even when a character is imprimitive. Passing from elements to ideals supplies the two factors of six or, equivalently, one can keep the unary series summed over elements throughout.

For an old finite character let
$$
 g_\chi(s)=\sum_{(A,\mathfrak m_\chi\lambda)=1}
              \chi_{\rm res}(A)\langle A\rangle_\lambda^s\,q^{NA},
       \quad
 h_\chi(s)=(1-u_\chi(s)V_p)g_\chi(s),\qquad
 u_\chi(s)=\chi((\bar\lambda))\langle\bar\lambda\rangle_\lambda^s .
$$
Here the reduced old modulus, not only the primitive conductor, is used in the summation. The terms with zero coordinate are omitted. The first series is the ordinary CM Hida family with its specified old Euler omissions, and the second deletes the other prime above $p$. At an arithmetic $s>0$ divisible by $p-1$ the summand has weight $1+s$ and uses the holomorphic coefficient $A^s$. Its $U_p$ eigenvalue is the displayed unit because only powers of $\bar\lambda$ remain. At $s=0$ this does not divide by the difference of the two roots, including on full old rays where both are one. The primitive weight-one specialization is the classical unary form with its indicated stabilization. No constant at infinity can be introduced into this family, whose constant coefficient is identically zero at positive arithmetic weights. Moreover the proof below excludes a self-conjugate character from either slot of any actual nonzero old sector. Thus no constant of an undepleted Eisenstein series has been discarded in (4). The local degeneracy maps at all cusps are kept.

Put $h_\chi=h_\chi(0)$, and use primes to denote derivatives in $s$ at zero. A finite old sector of $\mathcal D_j$ is the $U_3$ transform of the product at dilations $Nd_1,2Nd_2$ of
$$
 2(h_\chi' h_\psi-h_\chi h_\psi')
       +\{2\log_p(d_1/d_2)-\log_p(-2)\}\,h_\chi h_\psi .           \tag{4}
$$
Each symbol refers to its own dilation. The $U_3$ reading is because the undilated norm equation has right side $3N$. Apply the fixed old filter on $N$ after this operation. The old finite coefficients multiply (4) throughout. For a coefficient with $p\mid N$, deletion of both primes in just one of the two norms already forces their deletion in the other one, by $NX+2NY=3N$. Hence the ordinary projection is identical if, in the $f$-dominant product construction, the standard full $[p]$-depletion is applied to one unary factor and only its ordinary stabilization to the other. Indeed the difference of the two products is killed by $U_p$; the same statement holds before differentiation and with the fixed old dilations. To see that the difference of derivatives is a modular form, take the two products $h_\chi(s)h_\psi(0)$ and $h_\chi(0)h_\psi(s)$ at the indicated dilations. Both have the *same* weight $2+s$ and the same fixed character, and are equal at $s=0$. Their difference divided by a uniformizer of this weight disk is a family of the same weight and specializes to the difference in (4), up to the derivative of the chosen weight parameter. This argument also applies to the factors $\langle d_i\rangle^s$. All these are overconvergent families on a common strict neighborhood after the weight disk is shrunk. One may take the ordinary finite-slope summand of the algebraic family of overconvergent sheaves, which on the ordinary locus gives Hida's ordinary module; apply the fixed finite degeneracies, including $V_p$, shrinking the strict neighborhood once more. Divisibility by the weight coordinate follows on this neighborhood from the zero specialization and the $q$-expansion principle. This argument uses no inverse of the difference of the weight-one Frobenius roots. See [Andreatta–Iovita–Pilloni, Le halo spectral](https://www.numdam.org/articles/10.24033/asens.2362/), and [Vonk, §1.5, Theorem 1.1 and the ordinary-module argument of Proposition 2.1](https://pub.math.leidenuniv.nl/~vonkjb/publications/V3.pdf).

At a full old ray, conjugate old terms may also be combined before differentiating. Here $W_0(\bar X,\bar Y)=-W_0(X,Y)$ with the same coordinate ideals; conjugate choices of $d_i$ differ by units for the old primes $2,3,5$. The undepleted weight-one ordinary forms satisfy $g_\chi(0)=g_{\chi^c}(0)$, since the two roots at $p$ are equal. Thus the varying factors can be written as differences of the two congruent CM branches. Dividing $g_\chi-g_{\chi^c}$ by the weight coordinate still gives an ordinary family, by the integral $q$-expansion pairing with the ordinary Hecke algebra. Its weight-one specialization, multiplied by the derivative of the parameter, is the actual generalized eigenform $\Delta_\chi=g'_\chi(0)-g'_{\chi^c}(0)$. All the finitely many such forms lie on one strict neighborhood, and $U_p\Delta_\chi=\Delta_\chi$. For a split good prime $r=\rho\bar\rho$ the equation in the generalized eigenspace is
$$
 (T_r-a_r)\Delta_\chi
 =(\chi(\rho)-\chi(\bar\rho))\log_p(\rho/\bar\rho)\, g_\chi(0).
$$
For $r$ inert the right side is zero. This is the CM tangent of [Betina–Dimitrov, §§3.6–3.7, formula (3.10)](https://numdam.org/item/10.5802/jtnb.1176.pdf#page=27). The omitted $\bar\lambda$ factor and its derivative are retained by using $h_\chi(s)$ in (4). At an arbitrary split prime the fully depleted weight-one values always satisfy $h_\chi=h_{\chi^c}$, since both primes over $p$ are then omitted. Individual ordinary refinements in this case can have different $U_p$ eigenvalues.

## Ordinary projection with the actual original test

For an integer $u$ prime to $30p$ a rational content $d$ with $d^2\mid u$ is a central unit at every old place, and it cancels in $L(x/y)$. No content divisible by $p$ passes the four-unit condition. For $n=p^\nu u$ the coefficient of $\mathcal D_j$ at $p^m n$ is consequently
$$
 [q^{p^m n}]\mathcal D_j
       =\sum_{d^2\mid u}D_{m+\nu}(j;u/d^2).
$$
This holds also for repeated factors away from $p$. Restoring the contents gives $\sum_{d^2\mid u}c(u/d^2)=a_u(f_{300})$, by the spherically normalized Hecke relations at every such prime. The ordinary $p$-stabilization $f_\alpha^{(30)}=(1-\beta V_p)f_{300}^{(30)}$ has coefficient $\alpha^\nu a_u(f_{300})$. Equations (2),(3) therefore give a uniform coefficient limit. Explicitly put
$$
 \mathcal K=(U_p^e+1)\mathcal D_0+2\sum_{i=1}^{e-1}U_p^{e-i}\mathcal D_{-i}.
$$
Then
$$
 \lim_{m\to\infty}\alpha^{-m}U_p^{m-e-1}(U_p-\beta)\mathcal K
           =48(1-\alpha^{-e})J_w f_\alpha^{(30)} .               \tag{5}
$$
Indeed on the coefficient $n=p^\nu u$, the left side is (3) minus the same expression at depth $m+\nu-e$, summed over the rational contents and multiplied by $\alpha^{-m}$. Its error is in $p^{m-e}$ up to a fixed denominator independent of $n$. Factors of $2,3,5$ of $n$ have zero coefficients on both sides. Taking $m-e-1=j!$ and using Hida's ordinary projector gives the identity of weight-two forms
$$
    (U_p-\beta)e_{\rm ord}\mathcal K
       =48\alpha^{e+1}(1-\alpha^{-e})J_w f_\alpha^{(30)} .        \tag{6}
$$
The right side is on the original marked eigenspace, with full old depletions. All factors multiplying $J_w$ are nonzero, since a complex embedding of $\alpha$ has absolute value $\sqrt p$. In particular (6) also determines the original moment at a split prime at which the unary forms have different refinements. The creation of extraneous old-tame eigenchannels inside an individual $\mathcal D_j$ need not be excluded to use (6). Equation (6) itself evaluates the indicated combination and retains all the tables.

For a single fixed full old ray one can also start with the sum $\mathcal F$ having only $x,y$ units at the marked place and the uncentered test $\log_p(x/y)$. In this case the two conjugations of the full-ray scalar comparison cancel the exceptional logarithmic change exactly. The centered correction $\log_p(-2)$ has no effect on the ordinary $f_\alpha$-coefficient of this source. To see this directly for the first-column mass, put $P_m^\circ$ for the mass of those rows. Their second-column mass is $-P_m^\circ$ by $b$-conjugation. The total mass on the unit target is zero, so $P_m^\circ-P_{m-1}^\circ=0$ for $m\ge2$. The possible constant sequence has zero response on the $f_\alpha$ unit-root line because $\alpha\ne1$. On the all-four-unit subset the centered term is identically zero by the same conjugacy. Thus (6) has the following normalized $f_\alpha$-coefficients, using a linear functional normalized by $f_\alpha^{(30)}\mapsto1$ in the fixed old table:
$$
 \ell_\alpha(\mathcal F)
    =\frac{24\alpha^2}{(\alpha+1)(\alpha-\beta)}\,J_w,\qquad
 \ell_\alpha(\mathcal D_0/2)
    =(1-\alpha^{-1})\,\ell_\alpha(\mathcal F).                    \tag{7}
$$
The division takes place only on the stated $f_\alpha$ line. A translated table in (6) can have nonzero mass, in which case the explicit $\log_p(-2)$ in (4) is necessary. Equivalently at positive weights the second-column omission on either varying slot removes the factor $\langle\bar\lambda\rangle^s$ of the previous shell. For the ordinary family of $f_{300}$ the corresponding ratio to the unit root $\alpha(s)=\alpha\langle\bar\lambda\rangle^s$ is constant. This accounts on the full ray for the ordinary Euler factor in (7).

## A fixed pair visible in the original finite table

Separate first the complex coefficient $F(q)=f((q^{-1})^{\rm old})$ and its conjugate. The two left torus characters are $\Omega,\Omega^{-1}$; they already differ on the dyadic units. Extend $F$ by zero off the prescribed Hurwitz local unit locus, including its additive lattice congruence at three. This table is nonzero somewhere on the compact locus: the Hurwitz order has class number one, so every adelic class can be represented by an old compact tuple after rational left multiplication and removal of the good spherical and archimedean components. Right multiplication of $q$ by any of the $24$ Hurwitz units preserves $F$. Left multiplication by a global sixth root also preserves it, since the product of the old toric characters on a principal unit is one.

The resulting actions on $X,Y$ give $(u,u)$ and $(u,\bar u)$ for $u\in\mu_6$. These generate an index-two subgroup of $\mu_6^2$. The full independent sixth-root average is therefore $(F(X,Y)+F(X,-Y))/2$, whose second tuple is obtained by conjugation by $\delta$. At three put $H_3=\mathcal H_3^\times$ and $I_3=H_3\cap\delta^{-1}H_3\delta$. Since $N\delta=3$, the latter fixes one edge incident to the maximal-order vertex. The projective Hurwitz units reduce onto $\mathrm{PSL}_2(\mathbf F_3)$: their order is $12$, their norms are one, and the scalar kernel of projective reduction is trivial since $1+3M_2(\mathbf Z_3)$ is torsion-free and the central reductions can be removed by $\pm1$. The group is transitive on the four incident edges. Starting with $F(q)\ne0$, choose a Hurwitz unit $v$ with $(qv)_3\notin I_3$. Then $F(qv)=F(q)$ while $F(\delta qv\delta^{-1})=0$ by the zero extension. The conditions are open, so we can require that neither coordinate vanish at an old place and fix their exact valuations there. The independent sixth-root average is nonzero on this fixed stratum. Finite Fourier inversion now gives a nonzero pair whose characters both kill global units; dividing by the fixed valuation factors gives actual finite ideal characters because $h_K=1$. This selection precedes any study-prime nonvanishing assumption. Its conjugate lies in the other row of the antisymmetric table.

## The two old torus characters and the surviving weight direction

For the following description first take the component coming from $f$, and use the ideal convention in which $\varphi_{300}\Omega=\varphi_{225}$ and $\varphi_{300}/\Omega=\varphi_{400}$, up to the indicated choice of conjugate marked factors. For $u$ in the product of local old torus unit groups one has
$$
                  uq=(ux,\bar u y),\qquad qu=(xu,yu).
$$
In the $f$ component the first action on its finite coefficient is its specified old toric character. With right toric convention $R(u)f=\Omega_{\rm old}^{-1}(u)f$, the first character in the finite residue expansion is $\chi_{\rm res}\psi_{\rm res}^c=\Omega_{\rm old}$. Hence the associated ideal characters satisfy $\chi\psi^c=\Omega^{-1}$ and $\chi^c\psi=\Omega$. The conjugate component interchanges the two.

In any nonzero sector the complementary ideal character $\Lambda=\chi\psi$ has nonzero complete toric period in the original representation. Indeed a nonzero Fourier coefficient already implies that for at least one old tuple the average along $(X,Y)\mapsto(Xu,Yu)$ with its inverse Fourier weight is nonzero. This average evaluates $f$ at $u_{\rm old}^{-1}q_{\rm old}^{-1}$. Put $g=(q_{\rm old}^{-1},1_{\rm good},1_\infty)$ in the adelic argument of $f$. Class number one gives $\mathbf A_K^\times=K^\times K_\infty^\times\widehat{\mathcal O}_K^\times$. The good unit components act trivially on the spherical vectors at this $g$ and the infinite torus acts trivially. Thus this very average gives the full toric period of the actual vector at $g$, with an overall fixed nonzero Haar scalar. Rational center acts trivially in the period, and the character on all uniformizers is the one determined by the ideal character. In particular a single $\delta$ uniformizer at three is moved by the global $\delta^{-1}$ to its prescribed unit factors away from three. An additional free unramified ternary sign cannot be attached. The nonzero period implies by Waldspurger that the primitive central values for $\varphi_{300}\Lambda$ and $\varphi_{300}\Lambda^c$ are both nonzero. This discussion applies also after a fixed $W_j$ shift, since it is the change of old residues $q\mapsto qt^j$, which multiplies this sector by $(\chi\psi)_{\rm res}(t)^j$. If either $\chi$ or $\psi$ were invariant under conjugation, $\Lambda$ or $\Lambda^c$ would be $\Omega$ or $\Omega^{-1}$. The central zero on $E_{225}$ excludes that case. Thus these two unary characters are genuinely cuspidal.

There is a precise fixed-factor distinction at the arithmetic weights of (4). In the ordinary $f_{300}$-family deform $\varphi_{300}$ to $\varphi_{300}\nu^k$ and in the first unary factor deform $\chi$ to $\chi\nu^k$, with $\nu$ the marked type-$(1,0)$ character on the branch and positive $k$ divisible by $p-1$. Class number one allows the avatar on principal old units used in (4); equivalently choose a type-$(1,0)$ character with finite multiplier and take a dense set of such $k$ also divisible by that fixed multiplier order. The complex central point is $1+k$. The factors for the conjugate first unary character become
$$
             L(\varphi_{300}\chi^c\psi,1),\qquad
             L(\varphi_{300}\chi^c\psi^c,1),
$$
since $\nu^k(\nu^c)^k=N^k$ there. The first of these is the zero central value of $E_{225}$. With the second unary factor varying instead, the two fixed factors are $L(\varphi_{300}\chi\psi^c,1)$ and the same $L(\varphi_{300}\chi^c\psi^c,1)$. They are the nonzero values for $E_{400}$ and for the complementary old character. These conclusions concern the primitive complex factors and survive fixed old translations. In particular the Petersson projection of the first family along the stated arithmetic weights is zero for every choice of the true local tests: this follows from the triple product formula, since one of the global factors is zero. For the conjugate old component the zero direction is reversed. The opposite weight direction contains the moving $E_{225}$-branch and its first derivative is involved in (6). When one pairs along an analytic family of ordinary functionals, its derivative acts on the same weight-zero specialization of the two products in (4) and cancels in their difference. Vanishing of a single varying Petersson pairing should not be replaced by vanishing of the derivative of its modular form against a frozen functional. The vanishing of the first entire branch does not evaluate this derivative.

The projection in (6) is on the weight-two form, as in the $f$-dominant product construction, and (4) includes the actual old dilations, filters and finite phases. It is not the projection onto a weight-one form of an iterated integral taken in the other dominant direction. The general construction on ordinary families is explained in [Marannino, Proposition 1.1 and §3](https://ems.press/content/serial-article-files/52014). For CM triples see also the four-character decomposition in [Castella, §1.1, formulas (1.1)–(1.5)](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf).

## An ordinary geometric class on a positive-density set of split primes

Fix one pair supplied by the preceding finite-table argument. On rational ideles $\psi$ and $\psi^c$ have the same restriction. Thus $\Lambda=\chi\psi$ is trivial there, so $\Lambda^c=\Lambda^{-1}$; neither individual character has been assumed anticyclotomic. Take $\lambda_0=\varphi_{300}$, $\lambda_1=\chi$, $\lambda_2=\psi^c$ in Castella's normalization, equivalently the matching contragredients in the Galois convention. Then $\lambda_0\lambda_1^c\lambda_2^c=\varphi_{225}$, and the other three inducing characters are exactly $\varphi_{400},\varphi_{300}\Lambda,\varphi_{300}\Lambda^c$. All three have nonzero primitive central values. The four individual signs are positive, the target sign being the known sign of $E_{225}$. These are the self-duality condition (1.1), the conditions (1.5) and Theorem A(ii) of [Castella, Generalised Kato classes on CM elliptic curves of rank 2](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf). The central character of $\varphi_{300}$ contributes $\eta_K$ in this convention, and the other two on rational ideles have product one.

Put $A=\chi/\chi^c,\ B=\psi/\psi^c$ on a common conjugation-stable ray class group. They are nontrivial, and $A/B=\Omega^{-2}$ has order three. If their orders are both at least three, the proportion outside $\ker A\cup\ker B$ is at least $(1-1/3)^2=4/9$, since the proportion in the intersection is at least the product of the two proportions. If one order is two, the other character differs by a character of order three and has kernel contained in that of the order-two character. The complementary proportion is then $1/2$. This set is conjugation-stable. Chebotarev gives a set of good primes of lower natural density at least $2/9$ among rational primes, or $4/9$ among split primes, on which these two fixed weight-one forms have distinct Frobenius roots. After finitely many exclusions those roots remain distinct modulo $p$. The two parameters for $\lambda_0$ have valuations zero and one. Thus Theorem A(i) holds for the three slots; $h_K=1$. This statement does not require a single prime to be regular for all the Fourier pairs.

For each such prime Castella's Theorem A gives a nontorsion two-variable diagonal class. The construction before Theorem B projects its indicated summand and specializes $W_1=0$ to a definite class $\kappa_p\in\mathrm{Sel}(\mathbf Q,V_pE_{225})$. Localization of the rational Selmer group at $p$ is nonzero: the Kummer class of a rational point of infinite order is nonzero locally because the rational point remains nontorsion in $E_{225}(\mathbf Q_p)$. Theorem B therefore gives $\kappa_p\ne0$ if and only if the usual rational Selmer dimension equals two. The rank-two Mordell–Weil group and the Kummer exact sequence make this equivalent to finiteness of $\Sha(E_{225}/\mathbf Q)[p^\infty]$. Finally [the ordinary Hamilton comparison](../notes/2026-12-09-the-ordinary-hamilton-logarithm-and-the-usual-primary-group-of-the-curve-with-coefficient-225.md) together with [the mixed-height computation](../notes/2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md) gives on this set
$$
 \kappa_p\ne0\quad\Longleftrightarrow\quad J_w\ne0
       \quad\Longleftrightarrow\quad
          (U_p-\beta)e_{\rm ord}\mathcal K\ne0 .
$$
This compares nonvanishing of the actual geometric specialization and the original modular projection in (6). The proof does not identify a period relating these two objects. The density counts primes admitting the comparison; nontorsion of the family allows the indicated specialization to vanish.
