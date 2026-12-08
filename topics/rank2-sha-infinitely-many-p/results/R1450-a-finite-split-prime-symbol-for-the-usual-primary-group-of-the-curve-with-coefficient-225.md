# R1450 — 固定E225通常Sha主部的单辅助素数有限域证书

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-a-finite-split-prime-symbol-for-the-ordinary-primary-group-of-the-curve-with-coefficient-225.md)。以下保留全部证明正文。

# A finite split-prime symbol for the ordinary primary group of the curve with coefficient 225

Put $K=\mathbf Q(\delta)$, $\delta^2=-3$, $E:y^2=x^3+225$ and $R:y^2=x^3-1800$. Use the original ordered quartic test of [the corrected transfer](../notes/2026-12-08-the-quartic-dyadic-tests-on-the-algebra-ramified-at-three-and-the-two-ordinary-genus-fields.md). Its algebra $B=K+jK$ has $j^2=-1$ and is ramified at $3,\infty$. Its representation is $\pi=\operatorname{AI}_K(\theta_E\Omega^{-1})$, with $\Omega^2=\chi_{-8}\circ N$. Its two characters in the central formula, in algebraic weight one, are $\varphi_E,\varphi_R=\varphi_E(\chi_{-8}\circ N)$. In particular both are characters of the two original rational curves. Their primitive central values for $E$ and $R$ are respectively zero and nonzero. The full old toric test $f$ has the quartic dyadic character, positive ternary uniformizer and trivial quinary character from that transfer. Use the fixed integral scalar and two simultaneous descent equations of [the angular nonflatness theorem](../notes/2026-12-08-finite-nonflatness-of-the-actual-angular-integral-near-the-original-coefficient-225-row.md).

Let $p$ be a sufficiently large inert rational prime, $O=\mathcal O_{K_p}$ and $h\ge1$. Take a good rational prime $q=\mathfrak l_1\mathfrak l_2$ split in $K$, with the following properties:
$$
 v_p(q-1)=h,\qquad \varphi_E(\mathfrak l_i)\equiv1\bmod p^h,\qquad
 \chi_{-8}(q)=-1,\qquad
 p\bmod q\in(\mathbf F_q^\times)^{p^h}.                              \tag{1}
$$
At $q$ mark the apartment of the split $K$-torus through the original spherical vertex. In the integral eigenbasis label its nonaxial neighbors by
$L(u)=\mathbf Z_q(u,1)+q\mathbf Z_q^2$ for $u\in\mathbf F_q^\times$. Write $f(u)$ for the value with this $q$-component and identity at the other places. With $i^2=-1$ in the fixed old coefficient field, form the single residue
$$
 W_q=\prod_{u\in\mathbf F_q^\times}
            u^{\operatorname{Tr}_{K/\mathbf Q}(f(u)/i)}
            \quad\in\mathbf F_q^\times.                                \tag{2}
$$
The weights in this expression are rational integers. For each fixed $p,h$ the primes (1) have positive lower density. We prove
$$
 p^{\lfloor h/2\rfloor+1}\mid\operatorname{ord}_{\mathbf F_q^\times}(W_q)
 \quad\Longrightarrow\quad
             \Sha(E/\mathbf Q)[p^\infty]\ \text{is finite}.             \tag{3}
$$
When $h=1$ this asks if $W_q$ is a $p$-th power, with the implication applying when it is not. The group on the right is the ordinary Tate–Shafarevich group for the fixed $E$. The test uses values on a finite auxiliary sphere, at the trivial study character, and retains the characters of every original old vector. The implication does not assert that (2) has the required order for any specified $p$.

## Simultaneous choices of the two local primes

Prescribe a deep fixed unit residue for a prime generator $z$ of $\mathfrak l_1$ at $2,3,5$. At $2$ prescribe its norm to be a unit on which $\chi_{-8}$ is negative. This is possible because $K_2$ is unramified quadratic and its norm maps onto $\mathbf Z_2^\times$. At the other old places any unit in a sufficiently small fixed ray will do. On the resulting ray $\varphi_E((z))=\epsilon z$ with $\epsilon\in\mu_6$ fixed (conjugate the convention throughout if necessary). Add the residue $z\equiv\epsilon^{-1}(1+p^h)\bmod p^{h+1}$. Then $q\equiv 1+2p^h\bmod p^{h+1}$ and both Frobenius eigenvalues for $E$ are one modulo $p^h$. These data give a class in a fixed finite abelian ray extension $A/K$, enlarged to contain $K(\mu_{p^h})$. On that subextension the class acts trivially.

Put $D=K(\mu_{p^h},p^{1/p^h})$. The maximal abelian subextension of $D/K$ is $K(\mu_{p^h})$. Indeed the relative Kummer kernel embeds into $\mu_{p^h}$ and conjugation by a lift of cyclotomic exponent two squares each element of this kernel. Such a lift exists because $K$ is disjoint from the rational $p$-power cyclotomic field for $p>3$. Every element of the kernel is consequently a commutator, while the cyclotomic quotient is abelian. Thus $A\cap D=K(\mu_{p^h})$. Chebotarev permits the prescribed class on $A$ and the identity on $D$. Degree-one prime ideals give positive lower density of underlying rational primes; at most two prime ideals contribute the same norm. Complete splitting in $D$ gives the last condition of (1).

Let $F_i/K$ denote the maximal $p$-extension in the ray class field of modulus $\mathfrak l_i$. The class number one and $|\mathcal O_K^\times|=6$ identify its group with the largest $p$-quotient of $\mathbf F_q^\times$, of order $p^h$. The two extensions are disjoint, since their intersection is everywhere unramified. Write $F=F_1F_2$, with $G_1\times G_2$ its group. The local prime $(p)$ splits completely even in $F$: by (1) its rational generator is a $p^h$-th power in both residue fields. Denote by $F^-/K$ the anti-diagonal ray quotient: in multiplicative residue coordinates at $\mathfrak l_1,\mathfrak l_2$ it uses the ratio of the two coordinates. Fix compatible generators of both copies, so the quotient map sends $(a,b)$ to $a-b$. With inverted Artin convention all three labels invert. The condition that will appear below is unchanged.

## The integral local functional

For either original curve $C=E,R$ let $\psi_C$ denote its CM Tate character and put $T_C=O(\chi_{\rm cyc}\psi_C^{-1})$, whose Tate dual is $O(\psi_C)$. Use the fixed dual Néron differential coordinate for the functional
$$
                  D_C=\frac{p}{p+1}\exp^*_{C,p}.
$$
It is $O$-linear and integral. The reduction group has order $(p+1)^2$. The ordinary formal logarithm identifies the pro-$p$ completion of $C(K_p)$ with $pO$ for $p>3$ since $K_p$ is unramified. Adjunction between the Bloch–Kato exponential and its dual identifies pairing against this lattice by the local trace with integral Tate pairing against Kummer classes. The trace dual of $O$ is $O$, so the dual exponential takes integral classes into $p^{-1}O$. Any old Betti or differential denominator is fixed. Kato removes the Euler factor at $(p)$: $\varphi_C((p))=-p$, $N((p))=p^2$, so the imprimitive value contains exactly $1+1/p$. The factor $p/(p+1)$ removes it. All completions at the study prime for every layer under consideration are the original $K_p$.

Use the integral Robert Euler system of the primitive character of $C$, at the squarefree products of the two auxiliary primes. Take the Kummer classes of the norm-coherent ray elliptic units over the $p$-power ray tower, tensor with the inverse CM Tate generator, and corestrict to the finite layers. The original norm and twist formulas are in [Johnson-Leung–Kings, §§3.2–3.4](https://arxiv.org/pdf/0804.2828). The smoothing ideal can be a fixed rational $(c)$, with $c>1$ congruent to one at the original conductor; omit its prime divisors. On the full auxiliary layer the smoothing factor is a group-ring unit for large $p$: its augmentation is $c^2-\varphi_C((c))=c^2-c$ and the group is a $p$-group. The compatible smoothing units can be divided out in the integral group rings. On the anti-diagonal they reduce exactly to $c^2-c$ since $(c)$ has a rational generator.

Denote these classes by $z_\emptyset,z_1,z_2,z_{12}$, with the subscripts recording the imposed auxiliary conductor and field. Define $Z_{C,12}$ to have coefficient $D_C(\operatorname{loc}_p(\sigma_1^a\sigma_2^b z_{12}))$ at $(a,b)$ and use the same one-variable definition for $Z_{C,i}$. The pushforward $Z^-_C$ to $a-b$ equals the analogous sum for the corestriction of the original class to $F^-$. Indeed corestriction adds the localizations at the places over a chosen place, and the completions are identical. There is no division by the group orders. By [Kato, Prop. 15.9 and formula (15.9.1)](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=143), finite Fourier evaluation gives the primitive-period-normalized value with both auxiliary Euler factors removed. One can conjugate ideals and invert the Fourier character to pass between Kato's conjugate-Hecke convention and the convention of the toric formula. Choose simultaneous orientations to give twists by $\xi$ on $E$ and by $\xi^{-1}$ on $R$. The old Betti constants are fixed. The augmentation for $E$ is zero. The augmentation for $R$ is a $p$-unit: the two removed $q$ factors are $2\bmod p^h$ by (1), and the fixed nonzero primitive algebraic value for $R$ is a unit at all sufficiently large $p$.

## The three coefficients at the two split primes

Suppose $\Sha(E/\mathbf Q)[p^\infty]$ is infinite. The usual $p$-Selmer corank $s$ is even by the [Dokchitser–Dokchitser parity theorem](https://arxiv.org/abs/math/0610290), and hence is at least four. Let $Y=H^2(G_{K,S},T_E)$, where $S$ contains infinity, the bad primes, $p$ and any fixed smoothing primes. Its $O$-rank is $s-1\ge3$. Indeed restriction and norm over $K/\mathbf Q$ are exact on the $p$-primary components, and $[\delta]$ interchanges the conjugation eigenspaces and is invertible at $p$. The $O$-corank of the usual Selmer over $K$ is therefore $s$. Its localization in the ordinary Kummer subgroup at $p$ has corank one, since the localization of an infinite-order rational point spans that line over the fraction field together with its CM multiples. Poitou–Tate identifies the kernel with the strict dual of $Y$. More precisely the finite canonical dual Selmer group for $T_E/p^h$ has dual $Y/p^hY$. At the original bad primes of the conductor $(90)$ both rank-one characters have a nontrivial finite inertia eigenvalue of order prime to $p$. Their local invariants and $H^2$, hence their $H^1$ by the local Euler characteristic, vanish integrally and at finite coefficients. At $p$ the two residual Lubin–Tate characters are nontrivial and the local $H^2$ is zero. At any added fixed good smoothing prime the two Frobenius eigenvalues have complex absolute value greater than one, giving the same vanishings for large $p$. Now apply Poitou–Tate with canonical full local conditions at $p$, unramified local conditions elsewhere, and use cohomological dimension two. Thus the Fitting ideals of $Y/p^hY$ of indices zero, one and two are zero.

We only need the Fitting inclusion for the actual system. Apply Burns–Sakamoto–Sano, *On the theory of higher rank Euler, Kolyvagin and Stark systems, II*, Theorem 5.4(iii), Proposition 6.13, Theorem 6.15 and Corollary 6.18, with coefficients $O/p^h$ and the full canonical condition. Its corrected entries with zero, one or two of the indicated auxiliary primes vanish. For clarity, the hypotheses here are verified as follows. The residual rank-one character is absolutely irreducible. In their auxiliary condition take $\tau=1$. The torsion and cyclotomic splitting fields are abelian over $K$; for each of the two residual characters there is a scalar differing from one by a unit, giving the required cohomology vanishings by Sah's lemma. The class number is one, the old units have order six, and $p>3$. Use the compositum of the cyclotomic $\mathbf Z_p$-extension with all one-prime ray $p$-extensions outside $S$. No finite prime is totally split in that cyclotomic extension. The weight-one Frobenius at a good prime has complex magnitude $\sqrt{Nv}$ and no power equal to one. Residual invariants vanish also over the finite $p$-extensions under consideration, hence integral $H^1$ there is torsion free. Each prime of (1) is admissible over $K$ because both the rank-one coefficient and $\mu_{p^h}$ split there.

For the core-vertex condition, kill the finite canonical dual Selmer classes by imposing strict localizations at finitely many admissible primes. Every nonzero class restricts nontrivially to the torsion and cyclotomic splitting field by the preceding cohomology vanishing, and a splitting Chebotarev prime detects it. For the resulting enlarged $S'$ with $t$ additional primes, Poitou–Tate gives $H^2(G_{K,S'},T_E/p^h)=(O/p^h)^t$, concentrated in the local contributions at these primes. Cohomological dimension two and the structure theorem over $O$ imply that $H^2(G_{K,S'},T_E)[p^h]$ is free over $O/p^h$. Universal coefficients, the free integral $H^1$ and the global Euler characteristic then give a free finite $H^1$ of rank $t+1$. At the admissible primes finite and transverse local conditions are the free cyclic factors given by Frobenius and ramified generator and commute with reduction. These are the canonical rank-one conditions used in the theorem. This is the core-vertex argument of [the single-prime Robert proof for the Gaussian curves](../../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-4ec5e805-20261203/results/R13-original-robert-one-prime-derivatives-and-the-first-fine-fitting-ideal.md) applied with the units, primitive conductor and Tate character of this Eisenstein curve. For the theorem numbering see [the authors' accepted version](https://kclpure.kcl.ac.uk/portal/files/345599305/bss-acceptedversion.pdf).

Explicitly put $D_i^{\rm Kol}=\sum_{a=1}^{p^h-1}a\sigma_i^a$. In the cited derivative construction the corrected entry of index $I$ is the descent of $(\prod_{i\in I}D_i^{\rm Kol})z_I$ with leading coefficient one, plus determinant multiples of proper-subset derivatives. The tensor of the $\sigma_i-1$ is a generator of a free $O/p^h$ line. Since the corrected entries of indices zero through two vanish, induction gives vanishing of the raw derivatives as actual cohomology classes in the respective fields, modulo $p^h$. Here the Fitting bounds on evaluations give bounds on the entries themselves because linear forms to the self-injective ring $O/p^h$ detect elements of its finite modules.

Use $1+S,1+V$ for the variables of $\sigma_1,\sigma_2$. Coefficients through degree two in their binomial expansion are intrinsic modulo $p^h$ because the two relations $(1+S)^{p^h}-1$, $(1+V)^{p^h}-1$ have these coefficients zero. The $SV$ coefficient of $Z_{E,12}$ is exactly $D_E(\operatorname{loc}_p(D_1^{\rm Kol}D_2^{\rm Kol}z_{12}))$, hence zero. On the first axis the Euler-system norm relation in these physical variables is
$$
 Z_{E,12}(S,0)=(1-a_2(1+S)^{e_2})Z_{E,1}(S),\qquad a_2\equiv1\pmod{p^h}.
$$
Here $e_2$ is the signed index of Frobenius at $\mathfrak l_2$ in $G_1$, and $a_2$ is the inverse dual Frobenius factor of the rank-one Euler polynomial. Taking both reciprocal conventions changes the indices but preserves the congruence. The augmentation of $Z_{E,1}$ is zero modulo $p^h$ by its one-prime Euler relation. Its first coefficient is zero by the raw one-prime derivative. Thus this axis vanishes through degree two; the other axis has the same property by interchanging the two primes. Substituting $S=T,\ V=(1+T)^{-1}-1$ in the full integral group algebra gives
$$
       Z_E^-\in (p^h,T^3)\subset O[\operatorname{Gal}(F^-/K)].         \tag{4}
$$
The mixed derivative alone would leave the two pure terms of total degree two uncontrolled.

## The two local Gauss sums and the integer

In the cyclic group ring write $\Theta=\sum_{u\in\mathbf F_q^\times}f(u)[u]$, using the indicated largest $p$-quotient. This sums over each unit label once, including every prime-to-$p$ fiber. Let $\Theta^\dagger$ conjugate coefficients and invert group elements. The reduction of the sphere to an anticyclotomic period uses no $p$-power averaging: class number one allows idelic representatives by compact torus units, modulo the fixed global units. The old full toric characters cancel against the original weight. At the ramified prime $3$ an unramified $p$-power character is trivial also on $\delta$, whose square is rational, and at the inert old primes it is trivial on the entire torus. Thus for a primitive character of this quotient the probability toric period equals $\Theta(\xi)/(q-1)$ up to the fixed common global Haar scalar. The two axial neighbors are obtained from the spherical vertex by the split torus, so their original values are multiples of $f(o)=0$ (absorb a generator of the corresponding prime of $K$ at the old places). The Hecke sum on the entire sphere is $a_q(\pi) f(o)=0$. Consequently $\Theta(1)=0$ exactly.

Characterwise Waldspurger for the actual ordered row gives the following identity over the characteristic-zero group algebra, with a fixed nonzero algebraic constant $C_0$ independent of $q,p,h$:
$$
              \Theta\Theta^\dagger=C_0 q\, Z_E^-(Z_R^-)^\iota ,
       \qquad \iota[u]=[u^{-1}].                                      \tag{5}
$$
We detail the local scalar because the probability denominator is not a $p$-unit. Normalize $d^\times y$ to give $\mathbf Z_q^\times$ mass one. At a nontrivial Fourier character of this quotient the conductor at both split primes is precisely one. In the Kirillov model the off-axis matrix is $\operatorname{diag}(q,1)n(u/q)$; the torus translate changes the period by a complex scalar of absolute value one. In the Mellin integral on $y=q^k v$ the primitive unit Gauss integral of $\psi(uvq^{k-1})$ vanishes except at $k=0$. The spherical Whittaker function there is normalized to one. The product with its Hermitian dual is therefore $q/(q-1)^2$. Indeed the non-normalized finite Gauss sum has squared norm $q$. The product of the unramified characters at the torus translate has absolute square one even if $\Omega_q(q,1)$ is a nontrivial fourth root. The global normalized local pairing of [Cai–Shu–Tian, §2 and Theorem 1.9](https://arxiv.org/pdf/1408.1733) divides this by the spherical Kirillov norm and multiplies by $L(1,\eta_{K,q})L(1,\pi_q,\mathrm{Ad})/(\zeta_q(2)L(1/2,\pi_{K,q}\otimes\Omega_q\xi_q))$. Here $L(1,\eta_{K,q})=\zeta_q(1)$, the ramified $L$-factor equals one, and the squared norm of the spherical Whittaker function is $\zeta_q(1)L(1,\pi_q,\mathrm{Ad})/\zeta_q(2)$. The last equality follows also by summing the two-Satake geometric series over $k\ge0$. These factors cancel. On multiplying the two global periods by $q-1$ one obtains precisely the $q$ of (5). If the split Haar measures are normalized differently, comparing first to the spherical pair with its local integral one gives the same factor. At $\xi=1$ the left side is zero, and the right side has zero $E$ augmentation. Equality inside the group algebra follows by evaluation at every character over characteristic zero. No denominator from finite Fourier inversion remains: with the fixed constant inverted away from finitely many primes, both sides already belong to the integral group ring.

All good factors other than $q$ have the original spherical normalization; the fixed archimedean integral, old factors and the two primitive Betti periods account for $C_0$. Their independence of $q,p$ follows before passing to the physical embedding from the complex formula and the individual reciprocity formulas. One can see algebraicity of this constant without postulating a transcendental period ratio. Use once a fixed sufficiently large inert good prime $v$ as the varying conductor in this same complex formula, and Fourier-expand the full sphere of radius two there. By the second-sphere result in the angular nonflatness theorem some value of $f$ is nonzero. Every first-direction sum of its children is $-f(o)=0$, so there is a primitive depth-two character with nonzero period. The local normalized integral at this one prime is a finite compact-torus sum of algebraic matrix coefficients times algebraic Euler factors and is nonzero by the complex identity. All original primitive CM values in their fixed Betti coordinates are algebraic by the same reciprocity theorem (or its complex CM algebraicity); if desired take a distinct auxiliary study embedding and keep its explicit algebraic Euler factors. This identifies $C_0$ as a nonzero algebraic number. Removing its finitely many nonunit primes is uniform.

The descent equation for the involution fixing $K$ and sending $i$ to $-i$ reads $f=(\chi_{-8}\circ\operatorname{nrd})\tau f$. At every vertex $L(u)$ the idelic norm has $\chi_{-8}$ equal to $-1$. Thus $F(u)=f(u)/i$ belongs to $\mathcal O_K$. The second descent equation, using rational $j$, says $\overline{f(u)}=f(\kappa/u)$ where $\kappa$ is a fixed $q$-unit in the marked eigenbasis; cast $j$ in the form $\left(\begin{smallmatrix}0&a\\-a^{-1}&0\end{smallmatrix}\right)$ to see this directly. Hence
$$
                 F(\kappa/u)=-\overline{F(u)}.                       \tag{6}
$$
Choose a generator for the cyclic $p$-quotient and let $\operatorname{ind}(u)\in\mathbf Z/p^h$ be its discrete logarithm. The class
$d=\sum_u\operatorname{ind}(u)F(u)\in O/p^h$ is fixed by conjugation: use (6), $\operatorname{ind}(\kappa/u)=\operatorname{ind}(\kappa)-\operatorname{ind}(u)$ and $\sum F(u)=0$. Therefore $2d=\operatorname{ind}(W_q)$. In the augmentation variable $T$ the linear coefficients of $\Theta$ and $\Theta^\dagger$ are $id$ and $-\overline{id}$ respectively, modulo $p^h$. Both constant terms vanish exactly, so the quadratic coefficient of their product is $-d^2$. Equations (4)–(5), and the integrality of the reference factor, imply
$$
             \operatorname{ind}(W_q)^2=0\quad\bmod p^h
                    \quad\hbox{if }\Sha(E/\mathbf Q)[p^\infty]\ 
                    \hbox{is infinite}.                              \tag{7}
$$
Since the reference is a unit, the local comparison has discarded no extra unknown reference divisibility. Formula (7) proves (3). Rescaling a split eigenbasis multiplies the labels by one common unit and switching them also inverts the labels; zero mass and the order in (3) make the criterion independent of these changes.

The trace row in (2) has genuine content even before weighting it by discrete logarithms. If it were identically zero throughout the negative $\chi_{-8}$ component of the original finite class set, then $f/i$ would be purely imaginary there. Right multiplication by an old dyadic torus element with $\Omega(t)=i$ exchanges the two components and multiplies $f$ by a fourth root of unity. On the positive component $f$ would consequently be purely imaginary as an element of $K$. It would follow globally that $\bar f=-(\chi_{-8}\circ\operatorname{nrd})f$. The Hecke system of $\bar f$ is the original real system, but its quadratic twist differs at split primes $q$ with $\chi_{-8}(q)=-1$: the eigenvalue there is a fourth root times $\varphi_E(\mathfrak l_1)-\varphi_E(\mathfrak l_2)\ne0$. This contradiction proves the assertion about the fixed row. A nonzero row, or a nonzero primitive Fourier coefficient of its evaluations, does not by itself control the order of the single residue (2). An unbounded set of study primes having a witness (3) remains to be proved.


## 补证：同一split辅助素点数的全部惯素因子与两种有限域指数

完整补证原稿见 [来源笔记](../notes/2026-12-08-two-indices-at-a-split-prime-for-all-inert-divisors-of-the-point-count-of-the-curve-with-coefficient-225.md)。以下保留全部证明正文。

# Two split-prime indices testing the inert divisors of the point count of a fixed rank-two curve

Let $E:y^2=x^3+225$, $R:y^2=x^3-1800$, and $K=\mathbf Q(\sqrt{-3})$. The two signs of $\chi_{-8}(q)$ lead to tests in the multiplicative residue group or in its tensor square, respectively. First take a good rational prime $q$ split in $K$, with $\chi_{-8}(q)=-1$, and use the full quartic old row, its fixed integral descent normalization, and the nonaxial labels of [the split-prime symbol](../notes/2026-12-08-a-finite-split-prime-symbol-for-the-ordinary-primary-group-of-the-curve-with-coefficient-225.md). Thus $F(u)=f(u)/i\in\mathcal O_K$ at these marked vertices, and
$$
 W_q=\prod_{u\in\mathbf F_q^\times}u^{\operatorname{Tr}_{K/\mathbf Q}F(u)},
 \qquad I_q=[\mathbf F_q^\times:\langle W_q\rangle],\qquad
 n_q=\#E(\mathbf F_q).
$$
The index is independent of a rescaling or reversal of the chosen eigenbasis, by zero mass of the row. All three quantities are attached to $q$ before selecting a study prime.

For each sufficiently large inert prime $p\mid n_q$ we have
$$
     \boxed{\quad v_p(n_q)>4v_p(I_q)
        \ \Longrightarrow\ \Sha(E/\mathbf Q)[p^\infty]\ \text{is finite}.\quad} \tag{1}
$$
The exclusions on $p$ are fixed by the original curves, integral old normalization and reciprocity comparisons. There is no condition on whether the integer $p$ is a power modulo $q$. For instance, if $p\mid n_q$ and $W_q$ is not a $p$-th power, (1) applies irrespective of $v_p(q-1)$. All the tests at a given $q$ use the same $W_q$.

## The full auxiliary fields and the anti-diagonal quotient

Write $q=\mathfrak l_1\mathfrak l_2$. Take an inert large $p$ and integers $k\ge h\ge1$ with
$$
 k=v_p(q-1),\qquad
 \varphi_E(\mathfrak l_i)\equiv1\bmod p^h\quad(i=1,2).                 \tag{2}
$$
Here $\varphi_E$ is the algebraic CM character in the original proof; the two values are conjugate of norm $q$. Keep the *full* one-prime ray $p$-extensions $F_i/K$ of degree $p^k$. Class number one and the prime-to-$p$ units identify their groups with the full $p$-quotients of the two residue groups. Their compositum $F$ has product group. They are unramified at $(p)$, as is $F$. The anti-diagonal quotient $F^-/K$ has group of order $p^k$ obtained by $(a,b)\mapsto a-b$ in compatible residue coordinates. The prime $(p)$ splits completely in $F^-$: its rational generator $p$ has identical residues in the two labeled residue fields. Equivalently the decomposition group of any prime of $F$ over $(p)$ lies in $\operatorname{Gal}(F/F^-)$.

Fix a place $w$ of $F$ over $p$, and use its restrictions at all lower layers $F'$. View all local coefficient rings in the one finite unramified ring $\mathcal O_{F_w}$ over $\mathcal O=\mathcal O_{K_p}$. On these local fields use precisely $D_C=p\,\exp^*_{C,p}/(p+1)$ for each of the two original CM curves $C$. This functional remains integral. Indeed write $f_w=[F'_w:K_p]$. The reduction group has order $(1-(-p)^{f_w})^2$, prime to $p$, because Frobenius on the special fiber over $\mathbf F_{p^2}$ is $[-p]$. The formal logarithm on its pro-$p$ points gives $p\mathcal O_{F'_w}$ in the same Néron coordinate. The trace dual of $\mathcal O_{F'_w}$ is itself since $F'_w/\mathbf Q_p$ is unramified. Duality for the local exponential and integral Tate pairing now yield $\exp_C^*(H^1(F'_w,T_C))\subset p^{-1}\mathcal O_{F'_w}$, exactly as on the base. This argument pays no factor of $f_w$, even when $p\mid f_w$.

For each actual Robert class of the original proof, form its group-ring array by assigning
$D_C(\operatorname{loc}_{w}(\sigma z_{F'}))$ to $\sigma\in\operatorname{Gal}(F'/K)$. The one- and two-variable arrays in this construction may have coefficients in the larger unramified ring. For an intermediate subgroup $H$ the coefficient of a coset in the pushed array is the sum of the corresponding localizations. After embedding the smaller completion into $F_w$ this equals the smaller array of the corestriction. Indeed $\operatorname{res}\operatorname{cor}(z)=\sum_{\tau\in H}\tau z$ for the abelian extensions at hand, and localization, the dual exponential, and the fixed Néron coordinate commute with restriction. The same reasoning applies to the norm relations with group-ring Euler factors. In particular, pushing to the anti-diagonal gives coefficients in $\mathcal O$ itself. There the study prime splits completely, so Kato's removed Euler factor is still $1+1/p$ for every Fourier character. Multiplication by $p/(p+1)$ removes exactly that factor. No assertion that every character on the *two-variable* field has this constant Euler factor is needed.

## Two independent precisions

Run the two-prime Kolyvagin derivative with coefficient ring $\mathcal O/p^h$ under (2). Each auxiliary Frobenius fixes this coefficient representation and $\mu_{p^h}$, each field $F_i$ still has degree $p^k$, and its augmentation variable is subject to $(1+S)^{p^k}-1$. In the derivative use the actual generator and the operator
$$
                  D_i^{\mathrm{Kol}}=\sum_{a=1}^{p^k-1}a\sigma_i^a.
$$
This is the operator before passing to smaller quotients. Its correction formula, with the tensor of the two $\sigma_i-1$, is the same as in the original proof. After tensoring a cyclic group of order $p^k$ with $\mathcal O/p^h$ its generator gives a free rank-one $\mathcal O/p^h$-module. The integral Euler system and the admissibility and core-vertex hypotheses used there apply with this coefficient ring. Burns–Sakamoto–Sano define the full $K(\mathfrak l)$ and require only that $p^h$ divide $|G_{\mathfrak l}|$ in §3.1.2, after Hypothesis 3.3. Their identity (15) uses that actual order. For the Fitting inclusion use Theorems 5.4(iii), 6.15 and Corollary 6.18 of the [accepted version](https://kclpure.kcl.ac.uk/portal/files/345599305/bss-acceptedversion.pdf).

If the full primary for $E$ is infinite, the rank bound on its canonical dual forces the Fitting ideals of indices zero, one and two to vanish over $\mathcal O/p^h$. The two raw one-prime derivatives and the raw mixed derivative consequently vanish modulo $p^h$, by the induction on the correction terms in the split-prime proof. Applying the integral local functionals above gives zero for the mixed $SV$ coefficient in the two-variable array. On the first axis the pushed Euler factor is $1-a_2(1+S)^{e_2}$ with $a_2\equiv1\bmod p^h$; it multiplies a one-prime array whose augmentation and first coefficient vanish modulo $p^h$. This kills the axis through degree two. Interchanging the primes does the same on the other axis. The first two positive coefficients of $(1+S)^{p^k}-1$ vanish modulo $p^h$ since $p>3$, and similarly in $V$. Thus the anti-diagonal substitution still gives $Z_E^-\in(p^h,T^3)$ on the full group of order $p^k$. The reference $Z_R^-$ is a unit there, because its two removed auxiliary Euler factors are $2\bmod p^h$ and its primitive central value is a unit outside the fixed exclusions.

The probability toric integral and its two local Gauss factors use all $q-1$ labels and give the same group-ring identity $\Theta\Theta^\dagger=C_0q Z_E^-(Z_R^-)^\iota$. This identity already holds on the full $p$-quotient: all its nontrivial characters have conductor one at both split primes, irrespective of their exact $p$-power orders. For a generator of the $p$-quotient write $\operatorname{ind}_q:\mathbf F_q^\times\to\mathbf Z/p^k$. The fixed normalizer involution on the row still identifies $2\sum_u\operatorname{ind}_q(u)F(u)$ with the rational class $\operatorname{ind}_q(W_q)$ modulo $p^h$. Taking the quadratic term as in the original proof gives
$$
       \operatorname{ind}_q(W_q)^2=0\bmod p^h,\qquad
                  v_p(I_q)\ge\lceil h/2\rceil .                      \tag{3}
$$
Here the valuation of the index is the valuation of the discrete logarithm truncated at $k$, including $k$ when that logarithm is zero in $\mathbf Z/p^k$.

## Simultaneous consequence for one rational prime

For $u=\varphi_E(\mathfrak l_1)$ the characteristic polynomial of good reduction gives $n_q=(u-1)(\bar u-1)$. At the unique inert place over $p$, conjugation preserves the valuation, so $v_p(n_q)=2v_p(u-1)$. Whenever $p\mid n_q$, both $u$ and $\bar u$ are one modulo $p^{h}$ for $h=v_p(n_q)/2$. Their product is $q$, hence $k=v_p(q-1)\ge h$. Applying (3) proves (1).

In particular, outside the fixed exclusions, if all inert primes dividing $n_q$ have infinite primary then the entire inert part of $n_q$ divides $I_q^4$. More generally every sufficiently large inert prime divisor of $n_q/\gcd(n_q,I_q^4)$ certifies a finite primary for this fixed rank-two curve. To obtain the desired infinitude it would suffice to show that these positive integers, as $q$ varies with the prime and sign conditions above, have infinitely many distinct inert prime divisors. The result here gives the test for each such divisor; it does not establish that variation.


## The other quadratic sign and the tensor square of a residue

There is a separate test at a good split $q$ with $\chi_{-8}(q)=+1$. In this case the original norm descent puts $f(u)\in\mathcal O_K$ itself. The rational normalizer still gives $\overline{f(u)}=f(\kappa/u)$ for a $q$-unit $\kappa$, and the complete mass is still zero because $L(E,1)=0$ and the two axial values vanish. Define the element of a cyclic group of order $q-1$
$$
  W_q^{(2)}=\sum_{u\in\mathbf F_q^\times}
       \operatorname{Tr}_{K/\mathbf Q} f(u)\,(u\otimes u)
       \quad\in G_q^{\otimes_{\mathbf Z}2},\qquad G_q=\mathbf F_q^\times,
 \qquad I_q^{(2)}=[G_q^{\otimes2}:\langle W_q^{(2)}\rangle].
$$
Addition in this formula is the tensor-group operation. For every sufficiently large inert $p\mid n_q$ one has
$$
          v_p(n_q)>6v_p(I_q^{(2)})
             \quad\Longrightarrow\quad
                   \Sha(E/\mathbf Q)[p^\infty]\ \text{is finite}.       \tag{4}
$$

To prove this, take the same $k=v_p(q-1)$ and $h=v_p(n_q)/2$. For $R$ the two auxiliary Frobenius values now agree with those for $E$ modulo $p^h$, since the quadratic twist has positive value. The reference elementary array at one prime has augmentation zero modulo $p^h$ by the one-prime norm relation, even though its unmodified central value is a unit. On each axis of its two-prime array the additional Euler factor has constant term zero modulo $p^h$ and multiplies that one-prime array. Hence the two-variable array has zero constant and both first coefficients modulo $p^h$. We obtain $Z_R^-\in(p^h,T^2)$. For $E$ the proof under (2) still gives $Z_E^-\in(p^h,T^3)$ under the infinite-primary hypothesis. The complex local Gauss calculation is unchanged: the unramified old toric value at the split prime cancels in the absolute square, both full primitive factors have the given auxiliary Euler deletions, and the zero-character identity has both sides zero. Thus $\Theta\Theta^\dagger\in(p^h,T^5)$. The normalizer identity on the complete array is $\Theta^\dagger=[\kappa]^{-1}\Theta$. Since the group element is a unit we obtain $\Theta^2\in(p^h,T^5)$.

Choose a generator of the $p$-quotient, and write $c_j=\sum_u\binom{\operatorname{ind}_q(u)}{j}f(u)$, where the indices are lifted to integers. Then $c_0=0$ exactly, and coefficients through degree four are unambiguous modulo $p^h$ since $p>5$ and $k\ge h$. The quadratic, cubic and quartic coefficients of the square give
$$
   c_1^2=0,\qquad 2c_1c_2=0,\qquad c_2^2+2c_1c_3=0\pmod {p^h}.         \tag{5}
$$
In particular $v_p(c_1)\ge\lceil h/2\rceil$. If $2v_p(c_2)<h$, cancellation in the last relation requires $2v_p(c_2)\ge v_p(c_1)$, while the middle relation requires $v_p(c_1)\ge h-v_p(c_2)$. In every case $v_p(c_2)\ge\lceil h/3\rceil$. This does not treat the quartic term as a square by itself.

In the cyclic tensor-square coordinate the residue is $\sum_u\operatorname{ind}_q(u)^2\operatorname{Tr} f(u)$. Before taking the trace the corresponding sum is $2c_2+c_1$. Its conjugate differs from it by $-2\operatorname{ind}_q(\kappa)c_1$ modulo $p^h$, using the reflection and zero mass. Equation (5) therefore forces $v_p(I_q^{(2)})\ge\lceil h/3\rceil$, proving (4). Changing the generator changes the tensor coordinate by a unit. Rescaling or reversing the affine eigenbasis adds a multiple of the first trace moment and a multiple of the total trace mass. These are zero on the odd primary components: by reflection and zero mass the first trace moment equals its negative. Thus the criterion is intrinsic on each of the study components. Its fixed trace row on the positive norm component has some nonzero value. Otherwise that row would be purely imaginary there; a dyadic torus element with quartic eigenvalue $i$ would make it real on the negative component, giving the excluded relation $\bar f=-(\chi_{-8}\circ\operatorname{nrd})f$ of the split-prime proof.

Both auxiliary Euler factors on the positive-sign reference contribute to this result. Even without infinite primary, the two auxiliary Euler deletions put each anti-diagonal array in $(p^h,T^2)$ by the same two axis arguments. Thus the first trace moment alone would not supply the extra order in (5). The new sufficient condition uses the tensor square. Together (1) and (4) attach a test to every good split $q$. Infinitely many distinct inert prime divisors of $n_q/\gcd(n_q,(I_q^{(2)})^6)$ on the positive-sign primes would also suffice.
