# R1475 — 原Hamilton除点数首残余与两有理点的精确校准

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-divided-first-residue-on-a-deep-split-auxiliary-ray-of-the-hamilton-and-quartic-tables.md)。以下保留全部证明正文。

# The divided first residue on a deep split auxiliary ray of the Hamilton and quartic tables

Write $K=\mathbf Q(\delta)$, $\delta^2=-3$, $E=E_{225}$, and $E_d:y^2=x^3+d$. Fix a sufficiently large inert study prime $p$. Let $\ell=\lambda\bar\lambda$ be a good split rational prime, taking also $\lambda$ for a generator that is one on the fixed complete old ray of the two toric tables and their CM characters. Increase this fixed ray once to ensure $\chi_{-8}(\ell)=1$. The two actual tables here are the Hamilton form $f_H$ of $\pi_{300}$ for $(E,E_{400})$ and the quartic form $f_B$ for $(E,E_{-1800})$. Put
$$
 n_\ell=\#E(\mathbf F_\ell),\quad h=v_p(n_\ell)/2>0,\quad
 k=v_p(\ell-1),\quad G=(\mathbf F_\ell^\times)_{(p)} .
$$
With the arithmetic CM convention $v_p(\varphi_E(\lambda)-1)=h$. Both reference characters have the same two primitive values as $E$ at the two marked primes over $\ell$, by the choice of ray. Fix a compatible root to identify $G$ with $\mathbf Z/p^k$ and call the resulting index $d(u)$. In particular $u^{(\ell-1)/p^k}=\widetilde\zeta_{p^k}^{d(u)}$ with reduction at $\lambda$.

We prove that the positive-ray first residue, divided by its obligatory factor $p^h$, reads the local Robert quantity of the original rank-two curve at precision $h-O_p(1)$ when $k\ge4h$. For the Hamilton table this first residue is taken directly on the original global element $V_\ell$ at its own marked prime. The two tables have distinct reference values, retained in the normalization below. We also obtain a stronger positive-ray quadratic criterion when $k\ge3h$.

## The genuine finite auxiliary array

For $i=H,B$ and $u\in\mathbf F_\ell^\times$, let $v_u$ be the off-axis neighbour at $\ell$ of marked slope $u$ in its given eigenbasis, and put
$$
 \Theta_i=\sum_u f_i(v_u)[u]\in\mathcal O[G].
$$
Use a fixed integral normalization, including the original fixed rational multiple if clearing denominators for $w_H=(f_H-\bar f_H)/(2\delta)$. On this ray the quartic entries themselves are in $K$ in the original normalization. The Hamilton entries are in $K$ by its Hilbert--90 normalization. Each total mass is exactly zero. Indeed the root value is zero by the factor $L(E,1)=0$, and each of the two axial values is that root value times its actual global toric phase. The full neighbour sum is the spherical Hecke eigenvalue times the root value. In the Hamilton table the normalizer $b$ sends $u$ to $-2/u$ and $R(b^{\rm old})f_H=\bar f_H$. In the quartic table the original normalizer sends $u$ to $\kappa_B/u$ and also conjugates the entries on the positive ray. Thus in both tables
$$
 \Theta_i^\dagger=[\kappa_i]^{-1}\Theta_i,\qquad
 \kappa_H=-2,\quad
 \left(\sum c_g[g]\right)^\dagger=\sum\bar c_g[g^{-1}].             \tag{1}
$$
The remaining finite split characters consist of the whole $p$-quotient, of order $p^k$. For $C=E,R_i$ use the actual integral Robert classes at $\lambda,\bar\lambda$ in the product of the two full maximal ray $p$-extensions. Define the two-variable array by localizing each conjugate at a fixed place over $p$ and applying $D_C=p\exp^*/(p+1)$. Its pushforward to the anti-diagonal exponent $a-b$ is $Z_C$. The study prime splits completely in this anti-diagonal subfield: the rational generator $p$ has the same residues in the two labeled residue groups. Thus the finite Fourier formula of Kato removes the study factor $1+1/p$ for *every* character there, and $D_C$ supplies the reciprocal. The original two-variable localization can be taken in an unramified extension; the Néron logarithm and trace-dual lattice give the same integrality without division by its degree. Choose the same primitive Betti and Tate bases for the common $E$ in both tables. A single rational smoothing ideal $(c)$ with $c\equiv1$ on every old conductor gives the scalar $c^2-c$ on the anti-diagonal. Before pushforward it is an integral group-ring unit outside finitely many study primes. It can be removed with the same choices on both sides. [Robert construction and twists, §§3.2–3.4](https://arxiv.org/pdf/0804.2828) · [Kato, Proposition 15.9 and (15.9.1)](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=143)

In this finite auxiliary group ring the identity for each table is
$$
       \Theta_i\Theta_i^\dagger=C_i\,\ell\, Z_E Z_{R_i}^{\iota}.    \tag{2}
$$
Here $\iota$ inverts group elements and $C_i$ includes that table's fixed old toric integrals, Betti-period comparison and normalization. Both are units after fixed exclusions on $p$. For $H$ the full compact old character is $\varphi_{225}/\varphi_{300}$, with the two primitive factors $\varphi_{225}$ and $\varphi_{400}$; the nonzero compact lines are those of the [Hamilton construction](../notes/2026-12-08-the-hamilton-quaternionic-model-for-the-original-rank-two-signed-derivative-and-its-four-integral-cm-axes.md). For $B$ use the full quartic old character and the primitive factors of [the split-prime symbol](../notes/2026-12-08-a-finite-split-prime-symbol-for-the-ordinary-primary-group-of-the-curve-with-coefficient-225.md). For either fixed form the Waldspurger formula supplies the fixed nonzero product of the away-$\ell$ normalized local factors and the global period. The algebraic period comparison, with its primitive bases for each pair separately, can equally be fixed using one nonzero anticyclotomic twist from the nonvanishing theorem for the two factors; this choice is made once for each table. At the old inert places an unramified anticyclotomic character is trivial on a rational uniformizer; at the ramified ternary place its value on the uniformizer has square one and its $p$-power order is odd. All those old factors are therefore unchanged for every character of the auxiliary $G$.

To check the local factor in (2), each nontrivial character $\xi$ of $G$ has conductor *one* at both primes of $K$ over $\ell$, even if its order is less than $p^k$. The off-axis translate in the Kirillov calculation is $\operatorname{diag}(\ell,1)n(u/\ell)$. With unit group of mass one, integration on $y=\ell^t a$ against the primitive unit character forces $t=0$ by cancellation of the primitive Gauss sum on all other shells. The spherical Whittaker value there is one. Multiplication by the Hermitian dual gives $\ell/(\ell-1)^2$. The spherical vector's squared Kirillov norm is $\zeta_\ell(1)L(1,\pi_\ell,\mathrm{Ad})/\zeta_\ell(2)$, and cancels with the normalized local Waldspurger factor, as the ramified central local $L$-factor is one. Each raw period has $\ell-1$ terms, leaving exactly $\ell$. The two finite Kato Fourier values are the primitive Betti-normalized $L$-values with the auxiliary factors deleted, with no second Gauss factor. Use conjugate ideal labels simultaneously so the $E$ character is $\xi$ and the reference character is $\xi^{-1}$. At the trivial character both sides vanish by $Z_E(1)=0$ and the zero mass. Fourier uniqueness over characteristic zero proves (2) for the entire finite algebra. Each side is already integral, so this step introduces no $p^k$ denominator. A simultaneous change of origin contributes a group-like factor, of augmentation one and integral coefficients throughout the argument. [Cai–Shu–Tian, Theorem 1.9 and §2](https://arxiv.org/pdf/1408.1733) · [Finite auxiliary local and Betti calculation](../notes/2026-12-08-a-finite-split-prime-symbol-for-the-ordinary-primary-group-of-the-curve-with-coefficient-225.md)

## The low coefficients before and after division

Write $T=[1]-1$ in additive index notation (the class $[1]$ here denotes the chosen generator), and $\mathcal O=\mathcal O_{K_p}$. The ideal of relations in $\mathcal O[T]$ is generated by $(1+T)^{p^k}-1$. Its coefficients through degree four are multiples of $p^k$ since $p>5$. In formulas involving jets take any polynomial lift, with the augmentation fixed exactly. Put $b_j=[T^j]Z_E$, $r_{j,i}=[T^j] Z_{R_i}^\iota$, and $c_{j,i}=[T^j]\Theta_i$. All the low coefficients used below are intrinsic modulo $p^k$. With the primitive scalar $B_i=D_{R_i}(\operatorname{loc}_p z_{R_i,\varnothing})$ in its own chosen basis one has
$$
 b_0=0,\qquad c_{0,i}=0,\qquad
 r_{0,i}=B_i(1-\varphi_E(\lambda)^{-1})(1-\varphi_E(\bar\lambda)^{-1})
        =B_i\,n_\ell/\ell,\qquad r_{1,i}\in p^h\mathcal O.            \tag{3}
$$
Each $B_i$ is a unit for sufficiently large $p$ by the primitive nonzero rank-zero value with the study Euler factor already cancelled. The linear assertion follows by specializing each axis of the two-variable array. The Euler relation writes it as the one-prime array times the Euler factor removed at the other prime. Both the augmentation of that array and the constant of the factor are multiples of $p^h$. Its linear coefficient is therefore a multiple of $p^h$ even if the Frobenius at the other prime acts nontrivially on this ray. The anti-diagonal derivative is the difference of the two axis derivatives, and inversion changes only the sign. This verifies the precision of the reference with both Euler factors retained.

By (1)–(2) write $\Theta_i^2=C_i\ell (1+T)^j Z_E Z_{R_i}^\iota$, allowing the phase from the marked origin in $j$. Suppose first that $k\ge 2h$. The degree-one coefficient gives $r_{0,i} b_1=0\bmod p^k$. The degree-two coefficient is $C_i\ell(r_{0,i}b_2 +r_{1,i}b_1+jr_{0,i}b_1)$. The last term is zero modulo $p^k$, and the middle term is zero modulo $p^{k-h}$. Hence
$$
 b_1\equiv0\pmod {p^{k-2h}},\qquad
          c_{1,i}^2\equiv C_i B_i n_\ell\, b_2\pmod {p^{k-h}} .     \tag{4}
$$
In particular $c_{1,i}\in p^h\mathcal O$ **unconditionally** if $k\ge3h$. For $k>3h$ the genuine divided first residue of either table satisfies
$$
             \frac{c_{1,i}^2}{n_\ell}
                 \equiv C_i B_i\,b_2\pmod {p^{\,k-3h}}.             \tag{5}
$$
The lift ambiguity on the left has valuation at least $k-h$, since $c_{1,i}\in p^h$ before squaring. Equation (5) compares the two tables through the same $b_2$ with their two distinct fixed factors $C_i B_i$. At the level of the whole arrays (2) also gives
$$
 C_B\,\Theta_H\Theta_H^\dagger Z_{R_B}^{\iota}
       = C_H\,\Theta_B\Theta_B^\dagger Z_{R_H}^{\iota},              \tag{6}
$$
with the prescribed common origins, or with the two indicated group-like corrections if origins are changed. This multiplication never cancels $Z_E$ or assumes a nonzero value of any twist of $E$.

If the usual group $\Sha(E/\mathbf Q)[p^\infty]$ is infinite, use the two-auxiliary-prime Fitting inclusion for the fixed $E$ and the actual maximal $p$-extensions at $\lambda,\bar\lambda$. It gives $Z_E\in(p^h,T^3)$, by [the split-prime proof](../notes/2026-12-08-two-indices-at-a-split-prime-for-all-inert-divisors-of-the-point-count-of-the-curve-with-coefficient-225.md). Its hypotheses use that both Frobenius actions on $E[p^h]$ are trivial, and that the auxiliary group orders are divisible by $p^h$. The integral unramified local trace comparison used above allows the full auxiliary groups even if $k>h$. Equation (3) also gives $Z_{R_i}^\iota\in(p^h,T^2)$, so $\Theta_i^2\in(p^h,T^5)$. When $k\ge3h$, (4) has already shown $c_{1,i}=0\bmod p^h$. The fourth coefficient $c_{2,i}^2+2c_{1,i}c_{3,i}$ now forces $v_p(c_{2,i})\ge\lceil h/2\rceil$. When $k\ge4h$, equation (5) additionally forces $v_p(c_{1,i})\ge\lceil3h/2\rceil$.

For clarity the actual quadratic tensor is
$$
 W_{\ell,i}^{(2)}=\sum_{u\in\mathbf F_\ell^\times}\operatorname{Tr}f_i(v_u)
                         (u\otimes u)
 \ \in\ (\mathbf F_\ell^\times)^{\otimes 2}.
$$
Write $I_{\ell,i}^{(2)}$ for the index of the subgroup generated by this tensor. Its $p$-valuation is that of the trace of $2c_{2,i}+c_{1,i}$, truncated at $k$. These estimates give the following tests on the original entries:
$$
 \begin{split}
 k\ge3h,\quad 4v_p(I_{\ell,i}^{(2)})<v_p(n_\ell)
     &\ \Longrightarrow\ \#\Sha(E/\mathbf Q)[p^\infty]<\infty,\\
 k\ge4h,\quad v_p(c_{1,i})<\lceil3h/2\rceil
     &\ \Longrightarrow\ \#\Sha(E/\mathbf Q)[p^\infty]<\infty.      \tag{7}
 \end{split}
$$
Here and below comparisons of valuations of residue classes are understood up to the precision of the class. A change of slope origin adds a first trace moment and a constant to the quadratic moment. Both vanish modulo $p^k$: the constant couples to the zero mass, and (1) with that same zero mass gives $2\sum\operatorname{Tr} f_i(v_u)d(u)=0\bmod p^k$. Thus the displayed tensor criterion is independent of the chosen origin.

## Reduction of the global Hamilton element at its own prime

Retain the original primitive Hamilton shell. In $B=K+bK$, $b^2=-2$, let $\mathcal H$ be the Hurwitz maximal order and put $\mathcal P_N=\{q=x+by\in\mathcal H:\mathrm{Nrd}(q)=N,\ q\ \text{rationally primitive}\}$. Denote by $s$ the fixed common integer clearing the denominators of the imaginary coefficient of $f_H$. The integer $W(q)$ is $s(f_H-\bar f_H)(q_{\mathrm{old}}^{-1})/(2\delta)$. The global element from [the rational Hecke source, (3)–(4)](../notes/2026-12-08-a-fixed-rational-hecke-source-for-the-hamilton-products-and-the-finite-euler-factors-of-their-split-divisors.md) is
$$
 V_N=F_N(\infty)=F_N(0),\qquad
 F_N(t)=\prod_{q\in\mathcal P_N}(qt)^{W(q)},\quad
 qt=\frac{xt-2\bar y}{yt+\bar x}.
$$
The zero and infinite coordinate factors have weight zero. At $N=\ell$ a primitive matrix has rank one on reduction at $\lambda$. Its image line is the actual neighbour. The function at that neighbour equals $f_H(q_{\mathrm{old}}^{-1})$ by rational left invariance, since all other good components are units. All the axis neighbours have evaluation zero as before. There is an additional exceptional condition when reading the reduction by the **first column** $(x,y)^t$. If this column is zero at $\lambda$, then $q\lambda^{-1}\in\mathcal H$: at $\ell$, right multiplication by $\lambda^{-1}$ divides the first column by a uniformizer and the second by a unit in the integral split model; at all other primes it preserves integrality. Its reduced norm is one, so $q=\epsilon\lambda$ with $\epsilon\in\mathcal H^\times$. Now $\lambda$ is one on the full old ray, and replacing the old argument $\lambda_{\rm old}^{-1}\epsilon_{\rm old}^{-1}$ by $\epsilon_{\rm old}^{-1}$ changes no value. The latter value is the root value by rationality of the Hurwitz unit and sphericity away from the old places. Thus the entire exceptional contribution has zero weight. It suffices here that $\lambda$ be trivial on a normal congruence subgroup for the complete old table; the weaker equality of two marginal toric phases by itself would not justify this step.

For every remaining nonzero term $x/y$ is a $\lambda$-unit and reduces to its marked image slope $u$. There are exactly 24 generators at each neighbour, including all the exceptional generators already proved to have zero weight. Using the mass-zero reflection $\sum\bar f_H(v_u)d(u)=-\sum f_H(v_u)d(u)\bmod p^k$, one obtains the actual marked residue
$$
 D_{H,\ell}=d(V_\ell\bmod\lambda)
              =\frac{24s}{\delta}\, c_{1,H}\pmod {p^k}.             \tag{8}
$$
In particular (7) applies directly to the reduction of an element of $K^\times$ at the auxiliary prime which is its own shell index.

## The Weil coordinate and the remaining nonvanishing

Let $P=(-6,3)$ and $Q=(6,21)$ on $E$. With the root used for reduction of the index in (8), define $b_\ell\in\mathbf Z/p^h$ by
$$
 e_{p^h}\left(\left[\frac{\varphi_E(\lambda)-1}{p^h}\right]\widetilde P,\,
               \left[\frac{\varphi_E(\lambda)-1}{p^h}\right]\widetilde Q\right)
       =\widetilde\zeta_{p^h}^{\,b_\ell},\qquad
 \widetilde\zeta_{p^h}=\widetilde\zeta_{p^k}^{\,p^{k-h}} .
$$
The two entries really are $p^h$-torsion over the residue field, since multiplication by $\varphi_E(\lambda)-1$ kills both reductions. The formulas (4), (8) and (9) of [the horizontal Weil pairing calculation](../notes/2026-12-08-the-horizontal-weil-pairing-of-the-two-rational-points-and-the-order-of-the-actual-split-prime-symbol.md) concern this same *target* before use of any rank-zero reference. In the finite-primary case write $l_p$ for the minimum valuation of the two normalized Mordell--Weil logarithms, and $t_0(p)$ for the fixed torsion error there. The one-prime raw first derivative maps to the Mordell--Weil lattice modulo $p^{h-t_0(p)}$, and its local dual exponential vanishes at that precision. On each one-prime axis the constant-zero one-prime $E$-array is multiplied by an Euler factor with constant in $p^h$. Thus both pure quadratic axis coefficients vanish modulo $p^{h-t_0(p)}$. The remaining quadratic coefficient in $Z_E$ is the mixed derivative. The linear term of the inverse variable and the opposite reductions of the common primitive root at $\lambda,\bar\lambda$ each give their fixed coordinate sign. Local Tate reciprocity for the two horizontal Kummer rows gives
$$
 b_2\equiv u_p(c_*/p^{l_p})\,b_\ell^2
         \pmod {p^{h-t_0(p)-l_p}},\qquad
 v_p(c_*/p^{l_p})=v_p\#\Sha(E/\mathbf Q)[p^\infty] .               \tag{9}
$$
Here $u_p$ is a fixed unit, including the determinant normalization from the alternating Weil form, independent of $\ell,h$. The negative $\chi_{-8}$ branch used at the *end* of the cited proof only enters its conversion to a different table's negative-branch integer. Formula (9) uses its preceding two-prime target computation. In the infinite-primary case $b_2=0\bmod p^h$ as in (7).

There exist a fixed $b(p)\ge0$ and $C_{H,p}\in\mathbf Z_p$ such that for $k\ge4h$ on this ray, with the usual Kummer admissibility conditions when applying (9),
$$
 \frac{D_{H,\ell}^{\,2}}{n_\ell}
      \equiv C_{H,p}\, b_\ell^2\pmod {p^{h-b(p)}} .                 \tag{10}
$$
Only $h>b(p)$ is needed for a positive precision. The left side uses any integral lift of $D_{H,\ell}$; its integrality and independence at the indicated precision follow from (4)–(5) and (8). If the usual group is infinite one can take $C_{H,p}=0$, with precision $h$. If it is finite, (5), (8), (9) give $C_{H,p}=(24s/\delta)^2 C_H B_H u_p(c_*/p^{l_p})$, of valuation exactly $v_p\#\Sha(E/\mathbf Q)[p^\infty]$. The quartic table has its own corresponding formula with $C_B B_B$ in place of $C_H B_H$ and its own coordinate factor. Its fixed reference has not been interchanged with $E_{400}$.

For the existence and rationality assertions one may keep the stronger admissibility requiring a $p^h$-th root of the rational number $p$ in the auxiliary residue field. At the study prime take the CM unit $a=(1+p^h\delta v)/(1-p^h\delta v)$ with $v\in\mathbf Z_p^\times$. Its norm is one and $v_p(a-1)=h$. Prescribe it modulo $p^{4h+1}$ (or multiply first by $1+p^{4h}$ to arrange $k=4h$). The inert CM Lubin--Tate character supplies this congruence in inertia acting trivially on the fixed away-$p$ ray. Its norm fixes $\mu_{p^h}$. To impose splitting of $X^{p^h}-p$ as well, the maximal abelian subextension of its splitting field over $K$ lies in $K(\mu_{p^h})$. In fact its Galois group over the cyclotomic field injects into the cyclic $p^h$-th roots of unity by its action on a radical; conjugation by an element of cyclotomic image nontrivial modulo $p$ acts on this subgroup by a power differing from one by a unit. The commutators therefore contain the full radical subgroup. This proves compatibility with the abelian CM and old ray fields. On top of this compositum the joint Kummer image of $P,Q$ is the full $T_pE^2$, by the Sah and inflation--restriction argument of the horizontal calculation. Choose the two Kummer coordinates independent over $\mathbf F_p$ to obtain $b_\ell$ a unit. Chebotarev gives a positive density at each fixed depth within the split degree-one primes, retaining the full choices of $\lambda$ and root. Taking such primes at unbounded depths in (10), with rational left side and rational unit $b_\ell$, proves the indicated constant belongs to $\mathbf Z_p$ and is unique. There is a more precise rational square normalization. Write $x=(u+\bar u-2)/2$ and $y=(u-\bar u)/(2\delta)$ for $u=\varphi_E(\lambda)$. Then $n_\ell=x^2+3y^2$ and $2x=\ell-1-n_\ell$. For $k\ge4h$, $v_p(x)=2h$, $v_p(y)=h$, and $n_\ell/y^2\equiv3\bmod p^{2h}$. Consequently $(D_{H,\ell}/y)^2\equiv3C_{H,p}b_\ell^2\bmod p^{h-b(p)}$. The same unbounded-depth unit choices prove $3C_{H,p}$ is a square in $\mathbf Z_p$, including zero. This normalization uses the actual imaginary Frobenius coordinate, without having to take any square root of $n_\ell$. The existence of these auxiliary primes does not prove that $C_{H,p}$ is nonzero at infinitely many study primes.
