# R1390 — 固定权二分裂 Gross 点的原始整数迹与完整普通一阶导数

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-fixed-weight-two-split-gross-point-traces-and-the-full-ordinary-first-derivative.md)。以下保留全部证明正文。

# The fixed weight-two split Gross-point traces and the full ordinary first derivative

Put $K=\mathbf Q(\sqrt{-3})$, $E_d:y^2=x^3+d$, and use the five curves
$$
 D=E_{-648},\quad D'=E_{-200},\quad R=E_{-45000},\quad
 R_0=E_{5625},\quad D_0=E_{81}.
$$
The study primes are the sufficiently large completely split primes of [the entire ordinary square](../notes/2026-12-08-the-entire-ordinary-katz-quotient-as-the-square-of-the-original-quaternionic-period.md), in particular $p\equiv1\bmod24$. Keep its original coefficient place and its generator of the connected anticyclotomic group $\Gamma$. Let $\mathcal R_p(X)$ be its original Hida-period quotient. The integer sums below use a *fixed weight-two* definite quaternionic form on the fixed algebra of discriminant five, and the complete cubic old test. They give the following equivalence:
$$
 \mathcal R'_p(0)\ne0\quad\Longleftrightarrow\quad
 S_n\not\equiv0\pmod {p^n}\quad\text{for at least one }n\ge1.        \tag{1}
$$
Here and below the integers belong to the localized integer ring of a fixed algebraic coefficient field at the specified place. The sums $S_n$ need no ordinary stabilization. Either condition in (1) suffices for finiteness of the **whole usual** $\Sha(D/\mathbf Q)[p^\infty]$. If that group is infinite then all the raw congruences $S_n\equiv0\bmod p^n$ hold. We also identify the exact valuation of the first derivative from its first failed congruence. This gives finite tests at each prime; frequency as $p$ varies remains open.

## The fixed form, finite torus and tree

Let $\Phi=\phi_{D'}$. On $B=(-3,-5)_{\mathbf Q}$ use the definite transfer of the single weight-two representation $\operatorname{AI}_{K/\mathbf Q}(\Phi/N^{1/2})$. Take the two actual complete homogeneous vectors $f_i$, $i=\xi,\lambda$, from the [original arithmetic normalization](../notes/2026-12-08-the-normalizer-phase-of-the-two-original-split-toric-periods-and-the-ordinary-reference.md) at weight two. Their old toric characters, in the convention in which the integrand is $f(t)\Omega(t)$, are $\eta_\xi=\xi^{-1}$ and $\eta_\lambda=\lambda$. The chosen local vectors include all the old translates and the full $K_3^\times/\mathbf Q_3^\times$ test. These are weight-two functions on finite double class sets of fixed tame level, algebraic in the fixed old eigenbasis. Scale both by a fixed common denominator if necessary and enlarge one fixed coefficient field to contain the old character values. They then take values in a fixed integral lattice away from finitely many primes. The local vector at every study prime is the spherical vector. We use the relations
$$
 \Phi\eta_\xi=\phi_D,\quad \Phi\eta_\xi^{-1}=\phi_R,\quad
 \Phi\eta_\lambda=\phi_{R_0},\quad \Phi\eta_\lambda^{-1}=\phi_{D_0}.
$$

In a split basis $K_p=\mathbf Q_p\oplus\mathbf Q_p$ the compact torus acts by the ratio $x/y$. The origin of its apartment is the lattice $L_*=\mathbf Z_p^2$. Write
$$
 L_{a,m}=\{(x,y)\in\mathbf Z_p^2:x\equiv ay\bmod p^m\},\qquad
 a\in(\mathbf Z/p^m)^\times,\ m\ge1,\qquad L_{a,0}=L_* .
$$
These are precisely the vertices at depth $m$ which leave the apartment at $L_*$. The first shell has $p-1$ such vertices and two horizontal neighbors. Every positive-depth vertex has $p$ children, labeled by the lifts of $a$, and one parent. Fix a unit $\gamma$ generating $1+p\mathbf Z_p$ whose local Artin class corresponds to the chosen generator of $\Gamma$. If the opposite Artin convention is used, invert $\gamma$ and the labels throughout. The unit coordinate at depth $n+1$ is uniquely $\omega\gamma^l$ with $\omega\in\mu_{p-1}$ and $0\le l<p^n$.

We spell out the old averaging. For $v=2,3,5$ write $U_v=\mathcal O_{K,v}^\times/\mathbf Z_v^\times$, including both factors if split. Choose finite quotients large enough that all old actions on both vectors and both characters factor on these compact groups. Let $b$ run over their product, with $b$ represented by the pure old unit idele. Put
$$
 B_i(L)=\frac1{\#U}\sum_{b\in U}\eta_i(b) f_i(b,L) .              \tag{2}
$$
Here $f_i(b,L)$ takes the corresponding old components and the indicated lattice at $p$; all other finite components are spherical. All fixed class-set multipliers used in the common toric normalization may equivalently be included. The denominator in (2) is fixed and a $p$-unit. Since $K$ has class number one, every global torus class modulo the real torus can be represented by a unit idele at all finite primes. The kernel of the product of the local compact unit ratios is the image of the global units $\mu_6/\{\pm1\}$: equality of the fractional ideals with a rational ideal at all primes leaves a global unit after division by a rational generator. Averaging over the full old and $p$-unit representatives therefore counts all fibers equally. A diagonal global unit acts by a permutation of the tame $\omega$-sum, and the full character on the rational torus point is trivial. In particular no splitting of the diagonal finite group into unrelated character projections is required. The pure local uniformizer $\delta=\sqrt{-3}$ at 3 represents, on multiplying by the rational torus point $\delta^{-1}\in K^\times/\mathbf Q^\times$, an idele of local units elsewhere. Its $p$-unit ratio is $-1$ and permutes the tame sum. Thus this use of unit representatives retains the uniformizer component of the actual old test. All connected anticyclotomic characters at study $p$ are trivial at $2,3,5$: they are unramified there, inert uniformizers are rational and the ramified uniformizer has square rational. This argument applies to the combined finite sum with its tame orbit.

Define the raw sums
$$
 G_{i,n}(l)=\sum_{\omega\in\mu_{p-1}} B_i(L_{\omega\gamma^l,n+1}),
 \qquad S_n=\sum_{l=0}^{p^n-1}l\,G_{\xi,n}(l),\quad S_0=0.        \tag{3}
$$
The numerator and denominator use exactly the same split basis, spheres and tame sum. Choosing Haar probability instead of counting the tame orbit divides all these coefficients by $p-1$, a unit; we retain the counting convention of (3).

## Ordinary distribution and its mass

Let $\alpha$ be the unit root of $Z^2-a_p(D')Z+p$, and $\beta=p/\alpha$. Write $[\gamma^l]$ for the class in $\mathcal O[\Gamma/\Gamma^{p^n}]$, with $T=\gamma-1$. The finite ordinary measures are
$$
 \Theta_{i,n}=\alpha^{-(n+1)}
 \sum_{l=0}^{p^n-1}\sum_{\omega\in\mu_{p-1}}
 \bigl(B_i(L_{\omega\gamma^l,n+1})-\alpha^{-1}B_i(L_{\omega\gamma^l,n})\bigr)
 [\gamma^l] .                                                       \tag{4}
$$
For $n\ge1$ the inner parent sum is $G_{i,n-1}(l\bmod p^{n-1})$. For index zero its parent sum is $(p-1)B_i(L_*)$. The unweighted adjacency operator on weight-two functions is the arithmetic $T_p$ with eigenvalue $a_p(D')$. Summing over the $p$ children at positive depth, the resulting ordinary difference therefore equals
$$
 (a_p-p/\alpha)\,B_i(L)-B_i(L_{\rm parent})
       =\alpha\bigl(B_i(L)-\alpha^{-1}B_i(L_{\rm parent})\bigr).
$$
This proves exact compatibility under group-ring pushforward, so (4) defines a bounded $\Theta_i(T)\in\mathcal O[[T]]$. At depth one the two removed horizontal vertices contribute $2B_i(L_*)$ after (2). Indeed the two toric uniformizer translates are inverse to each other, and each spherical base period is multiplied by $\eta_i(\mathfrak q)^{\pm1}=1$ since $p$ splits in the old character fields. Equivalently use translation in the full global compact toric integral; its $p$-unit orbit of $L_*$ is a single point. Consequently
$$
 \Theta_i(0)=\alpha^{-1}\big(a_p-2-(p-1)\alpha^{-1}\big)B_i(L_*)
            =(1-\alpha^{-1})^2 B_i(L_*).                            \tag{5}
$$
The base mass for $\xi$ is zero, that for $\lambda$ is a fixed nonzero algebraic number in this common normalization. The rank-zero reference and evenness of $a_p(D')$ are proved in the cited normalizer comparison ($p$ splits in $D'[2]$). Hence $\Theta_\lambda$ is a unit for every sufficiently large indicated $p$.

## The four primitive Katz factors

For clarity we give the finite-character comparison, including why it persists at a split place. Put $T^\iota=(1+T)^{-1}-1$, and keep the bounded ordinary Katz measures $A_C$ attached to the same $\mathfrak q$-avatar of the four CM curves as in [the split ordinary Selmer estimate](../notes/2026-12-08-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md). There is a unit $V_p(T)$ such that
$$
 \left(\frac{\Theta_\xi(T)}{\Theta_\lambda(T)}\right)^2
  =V_p(T)\frac{A_D(T) A_R(T^\iota)}
                 {A_{R_0}(T) A_{D_0}(T^\iota)} .                  \tag{6}
$$
A common primitive generator for each local additive system makes $V_p$ a constant; changes of compatible generators multiply it by a group-like unit. Only the unit assertion is used below.

Let $\chi$ be a nontrivial finite-order character of $\Gamma/\Gamma^{p^n}$ of exact order $p^n$, $n\ge1$. Its ring-class conductor is $p^{n+1}$, since it is trivial on $\mu_{p-1}$ and primitive on the connected group. Evaluation of (4) is, up to the common orbit volume and $\alpha^{-(n+1)}$, the toric period of the complete old vector and the actual translated sphere against $\eta_i\chi$. The parent term vanishes at this primitive character. The translated test is nonzero in the local split Hom space. Indeed $g_m=\left(\begin{smallmatrix}p^m&1\\0&1\end{smallmatrix}\right)$ has lattice $L_{1,m}$ for $m=n+1$. On the split diagonal the spherical Whittaker function of its translate is $\psi(t)W_{\rm sph}(\operatorname{diag}(p^mt,1))$, taking $\psi$ of conductor $\mathbf Z_p$. Only $v_p(t)=-m$ survives the primitive unit-character integral: shells $v_p(t)>-m$ have smaller additive conductor and $v_p(t)<-m$ have zero spherical value. The remaining Gauss sum times $W_{\rm sph}(1)=1$ is nonzero. This agrees with the local split regularized Gross-point construction of [Chida and Hsieh, §§3.2, 3.6 and 4](https://arxiv.org/abs/1204.2427); the explicit verification applies with our own bad old places.

Apply the same-representation Waldspurger formula [Cai, Shu and Tian, §2, equation (2-1)](https://arxiv.org/abs/1408.1733) with the two old tests. Equivalently use the same local normalization as in [the complete two-period comparison](../notes/2026-12-08-the-exact-valuation-of-one-rank-two-central-value-in-the-original-first-toric-moment.md). The tests at infinity are weight-two and identical. At $p$ both whole toric characters equal $\chi_p$ and we just checked the nonzero common local test. At unmarked places the unramified normalized integrals are one. At $2,3,5$ all character components and both test vectors are fixed as $\chi$ and $n$ vary. Thus the ratio of the complete local factors and their norms is fixed and nonzero, while the global adjoint norm cancels. The base-change constituents for numerator and denominator are exactly
$$
 \frac{L_K(\phi_D\chi,1)L_K(\phi_R\chi^{-1},1)}
      {L_K(\phi_{R_0}\chi,1)L_K(\phi_{D_0}\chi^{-1},1)}.           \tag{7}
$$
The inverse in the second factor follows by conjugating ideals in the constituent with $\bar\Phi$. All four are primitive at $p$; the fixed bad local Euler factors are the actual ones in this base change.

The comparison of the complex absolute square with the square of the algebraic ratio uses the rational normalizer $j$ with $j^2=-5$. As in the normalizer proof, $C_j f(g)=\overline{f(gj^{-1})}$ preserves each **toric functional** up to its local antilinear comparison, using $\Omega(\bar t)=\Omega(t)^{-1}$. In the quotient the $p$ factor cancels since both the character and translated spherical vector coincide, and the infinity factors coincide. At good unmarked places $j$ fixes the spherical line. The quotient of the two old comparison factors is the same fixed $c_{\rm old}$ at all $\chi$. The global automorphic scalar is common since both old vectors are produced from a single algebraic embedding. Thus at these finite characters the Hermitian norm is $c_{\rm old}$ times the *square* of the evaluated toric quotient. Its scalar is fixed algebraic after choosing the fixed tame models. This is an identity for a quotient of simultaneous period evaluations; no character-inversion parity for $\Theta_\xi(T)$ alone has been used.

Finally [Bannai and Kobayashi, Definitions 3.8–3.9 and Theorem 3.11](https://arxiv.org/pdf/math/0610163), in type $(1,0)$, compares each primitive $L_K(\phi_C\chi,1)$ with $A_C(\chi(\gamma)-1)$. Its imprimitive $p$ Euler factors at a ramified $\chi$ are one. Its other local normalization is the Gauss sum at $\mathfrak q$ times the $m$-th power of the de-ramified character at $\mathfrak q$ divided by $p^m$, with $m=n+1$. Within each equal-sign pair $(D,R_0;\chi)$ and $(R,D_0;\chi^{-1})$ the ratio of the de-ramified characters is $\phi_C/\phi_{C'}$, trivial on $\mathfrak q$ by complete splitting in the old fields. Thus the two $m$-th powers cancel exactly, even for arbitrarily large conductors. The Gauss sums agree for compatible additive generators. Rescaling a generator by a fixed $p$-unit contributes only the value of the corresponding finite character on this unit (or its inverse), hence a group-like factor on $\Gamma$ under the fixed local Artin map. The remaining factors are the old primitive lattice generator and $\Omega_{C,p}/\Omega_C$ at exponent one. As in the ordinary square comparison the complex and ordinary periods can be transported by the same fixed algebraic sextic homothety, retaining the positive-short-model lattice direction; thus their ratios and the fixed old conductor factors are units away from finitely many primes. The reference $A_{R_0}$ is a unit, and the same reasoning gives units for $A_R$ and $A_{D_0}$. Indeed the latter two primitive central values at weight two are fixed nonzero algebraic multiples of their real periods, and their ordinary Euler factors at zero are units because all four ordinary Frobenius roots coincide by old splitting and $a_p(D')\not\equiv1\bmod p$ for large $p$. These nonzero fixed values are recorded in [the complete weight-two packet](../notes/2026-12-08-two-rank-two-curves-in-one-fourth-order-toric-quotient-of-a-fixed-rank-zero-newform.md).

This proves equality (6) on the indicated finite-character evaluations, taking the old fixed factors with the chosen normalization. The scalar in that comparison is algebraic and a unit away from finitely many $p$: the remaining quaternionic norm ratios and local data are fixed algebraic, and the ratios of type $(1,0)$ Néron frames just computed are fixed algebraic after cancellation. The reference in (7) never vanishes on these evaluations by the two Katz units and the nonzero local Gauss factors. Cross multiplication would also suffice. The bounded integral power series agree identically, since a nonzero integral power series in one variable over a complete discrete valuation ring has only finitely many distinct roots of unity minus one in the open disk (Weierstrass preparation after removing the coefficient content). Here one can extend scalars to the completed unramified coefficient ring, still discretely valued. This argument uses finite-character determination and does not claim these points tend to the augmentation.

By (6) and the entire ordinary square, the ideals of $\Theta_\xi(T)$ and $\mathcal R_p((1+T)^{1/b}-1)$ agree in this integral ring, where $b$ is the coordinate unit in that square. For instance their squares differ by a unit, so each height-one valuation agrees; the regular local coefficient power-series ring is factorial. In particular their first derivatives differ by a unit factor since their constant terms vanish. At this stage the fixed weight-two numerator is the only numerator needed in (1).

## Removing stabilization at every finite depth

Regard (4) as the reduction of $\Theta_\xi(T)$ by $(1+T)^{p^n}-1$. Replacing any lift of a class by another changes the derivative at zero by a multiple of $p^n$. The representative of (4) obtained using $(1+T)^l$ therefore gives
$$
 \Theta_\xi'(0)\equiv\alpha^{-(n+1)}
       \big(S_n-(p/\alpha)S_{n-1}\big)\pmod{p^n}.                  \tag{8}
$$
Indeed the contribution of the parent is the sum over $l=r+s p^{n-1}$, $0\le s<p$. For each $r$ the sum of these labels is $pr+p^n(p-1)/2$. Modulo $p^n$ it leaves $p$ times the previous weighted sum. This proves (8) also at $n=1$ with the convention $S_0=0$. The formula holds in the original coefficient place and does not replace the $\alpha$-stabilization of the measure with a spherical interpolation.

If $\Theta_\xi'(0)=0$, induction in (8) gives $S_n\equiv0\bmod p^n$ for all $n$. If all these raw congruences hold then (8) gives $\Theta_\xi'(0)\equiv0\bmod p^n$ at every depth, hence it is zero. More precisely, let $n$ be the *first* failed raw congruence. The parent contribution vanishes modulo $p^n$, and all earlier congruences imply $\Theta_\xi'(0)\equiv0\bmod p^{n-1}$. Thus
$$
       v_p\Theta_\xi'(0)=v_p\mathcal R'_p(0)=n-1 .
$$
We may omit the finitely many primes ramified in the fixed old coefficient field. This proves (1), including the case of a derivative of positive valuation. The usual-primary conclusion follows from the proven bound $s_p\le2\operatorname{ord}_0\mathcal R_p$ and the two known independent Mordell–Weil points.

In particular the first raw congruence is computed from the $p(p-1)$ unit lines of determinant $p^2$. With $\gamma$ as above set $c_\gamma=(\gamma^{p-1}-1)/p\bmod p\ne0$. Equations (2)–(3) give
$$
 S_1\equiv c_\gamma^{-1}
 \sum_{a\in(\mathbf Z/p^2)^\times}
        \frac{a^{p-1}-1}{p}\,B_\xi(L_{a,2})\pmod p .               \tag{9}
$$
In fact $a=\omega\gamma^l$ implies $(a^{p-1}-1)/p\equiv c_\gamma l\bmod p$, independently of the chosen representative. A nonzero (9) is sufficient at that prime. A zero (9) permits a later first failure in (8). Both tests involve a fixed old algebraic class function. Their congruence moduli and their evaluated split-tree spheres still vary with the study prime.
