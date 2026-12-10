# R1567 — All finite wild characters and the coefficient sections of the original theta surface

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-wild-characters-at-the-study-prime-and-all-first-coordinate-logarithms-of-the-original-theta-section.md)。以下保留全部证明正文。

# Wild characters at the study prime and all the first-coordinate logarithms of a fixed theta section

Let $E:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$. Write $\varphi$ for its arithmetic Hecke character and $\vartheta=\varphi/|\varphi|$. Use the definite algebra $K+jK$, $j^2=-1$, the two split coordinate axes in the study Godement model, and the positive theta section $S$ of the [integral split grid](../notes/2026-12-10-an-integral-measure-on-the-original-split-division-grid-and-its-six-quadratic-trace-sections.md). The section includes the actual toric projectors of $E$ at $2,3,5$, with the uniformizer at three, and the weight-two Gaussian. The line on $C^2$ is $\mathcal L_1\boxtimes\mathcal L_2$ on the two CM coordinates. Use the fixed old normalization and the symmetric torsion evaluations there. One may take the fixed doubling of that construction, replacing the two division generators by their halves. Then the two rigidified symmetric lines admit the $\mu_6$ actions: the polarization is preserved by every CM unit, and the fixed doubling kills the difference in $\operatorname{Pic}^0[2]$. We choose $p$ outside the fixed exceptional set for this integral model.

Take a split study prime
$$
                              p\equiv7\bmod12.                        \tag{1}
$$
These primes are infinite by Dirichlet's theorem. One may also impose $p\equiv19\bmod36$. The positive-rank cubic prime-value condition in [the tame paired construction](../notes/2026-12-10-a-pair-of-tame-ordinary-mellin-branches-and-a-uniform-two-digit-trace-on-the-original-theta-surface.md) will not be needed. We do not use a shell simplification requiring the principal generator of a study prime to be one on an auxiliary old ray. We use the global old toric vectors themselves. The ordinary bound on the native Katz order holds at every sufficiently large good split prime by [the usual-primary comparison](../notes/2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md).

Mark the embedding of $K$ at which the arithmetic root $\alpha$ of the original $E$ is a unit and put $\beta=p/\alpha$. Set $u=\alpha$ in this copy of $\mathbf Z_p^\times$. Write $D=\mu_6\subset\mathbf Z_p^\times$, $\Gamma=1+p\mathbf Z_p$ and $H=\mathbf Z_p^\times/D$. The physical division points $P_n$ are the same two parallel, dual generators as in the split grid. They satisfy $pP_n=P_{n-1}$ and have exact étale order $p^n$ on the marked reduction. The proof of the latter uses the original nonzero norm-nineteen old translate and its fixed local spherical vacuum, independent of a prime-value representation or a congruence of $\alpha$ on the old ray.

For coordinates $Z_1,Z_2\in C$, define $S_D$ by summing the pullbacks of $S$ under $(Z_1,Z_2)\mapsto(Z_1,[\epsilon]Z_2)$ over $\epsilon\in D$, with the rigidified line isomorphisms. Put $U_n=(\mathbf Z/p^n)^\times$, $d_n(A)=\log_p\langle A\rangle/\log_p(1+p)\bmod p^{n-1}$ with representative in $[0,p^{n-1}-1]$, and form the two sections of the *fixed second-coordinate line*
$$
           V_{j,n}(Z)=\sum_{A\in U_n}\binom{d_n(A)}j
                              S_D([A]P_n,Z),\qquad j=0,1.             \tag{2}
$$
Each first-coordinate fiber has been evaluated in the symmetric Heisenberg frame; thus the coefficients in this sum take values in one and the same space of sections in $Z$. Below, integrality of a section means integrality in the base change of the old model, not just of its value at zero.

For all sufficiently large $p$ in (1) and every $n\ge1$ one has
$$
 V_{0,n}=0\ \text{in characteristic zero};\qquad
 V_{1,n}\in p^{n-1}H^0(C,\mathcal L_2)_{\rm int}
           \quad\text{if }\Sha(E/\mathbf Q)[p^\infty]\text{ is infinite}. \tag{3}
$$
In particular a violation at *any* second-coordinate coefficient, at any one depth, suffices for ordinary finiteness at that prime. We prove (3) using all finite wild characters of $H$, without dividing an integral measure by the order of a growing character group.

## The moving characters and their actual unramified scalar

Let $\theta$ be any finite-order continuous character of $\mathbf Z_p^\times$ trivial on $D$. The square map on the finite character group at **each level** of $H$ is bijective, because its order is $(p-1)p^{n-1}/6$, odd in (1). Thus the $\theta^2$ run over all finite characters of $H$. For $\theta\ne1$ let $p^c$, $c\ge1$, be the conductor of $\theta$. Its square and inverse square have the same conductor.

There is a unique weight-zero anticyclotomic character $\nu_\theta$ unramified off $p$ with split unit characters $(\theta,\theta^{-1})$. Indeed apply the ray class exact sequence at $p^c$ and the class number one of $K$. The prescribed local characters kill rational units and the global units, since the unit ratios for the latter lie in $\mu_3$. Equivalently for a principal ideal prime to $p$ evaluate inversely the prescribed unit character of its generator. Conjugation exchanges the two components, giving the anticyclotomic property. At each of the two inert old primes $2,5$, the unramified uniformizer value is one by principality of the rational prime. At three the same reasoning on $\delta=\sqrt{-3}$ gives the factor $\theta(-1)=1$. The old character there is therefore trivial including its uniformizer. Denote by $\eta$ the rational Dirichlet idelic character with local unit character $\theta^{-1}$, conductor $p^c$ and $\eta_p(p)=1$. It is even. Let $\eta_K=\eta\circ N_{K/\mathbf Q}$.

Keep the order at $p$ in which $\sqrt p\,\mu_1(p)=\alpha$ in the inducing data for $E$, and the coordinates of a global $x\in K$ are its marked embedding and its conjugate. Then
$$
                    \nu_{\theta,1}(p)=\theta(u^2),\qquad
                    \alpha_\theta=\alpha\,\theta(u^2).              \tag{4}
$$
Indeed $\alpha$ is the arithmetic CM root itself, is integral of norm $p$, and is supported at the opposite prime of $K$. The local pair of this very principal element is $(u,p/u)$. Off $p$ it is a unit for the globally unramified character, including at the old primes. Its full character value is one. At $p$ its value is $\theta(u)^2\nu_{\theta,2}(p)$, and the two uniformizer values are inverse because the rational restriction is trivial. This proves (4), retaining the actual unit in the Euler root; there is no need to select another generator with only a congruence condition. In particular an arbitrary finite $\theta$ generally changes the unramified inducing scalar at $p$.

## Primitive characters relative to an arbitrary study conductor

Use the representation and toric character
$$
          \sigma_\theta=\mathrm{AI}_K(\vartheta\nu_\theta)^B
                                      \otimes(\eta\circ\mathrm{nrd}),
          \qquad \Omega_\theta=\nu_\theta^{-1}\eta_K^{-1}.           \tag{5}
$$
Their two primitive arithmetic factors are $\varphi$ and $\varphi\nu_\theta^2$. Both have the same self-dual normalization; the rational restriction of $\nu_\theta$ is trivial. The local representation at the ramified quaternion place three is unchanged up to the unramified norm twist just displayed. On the projected lines at all three bad places transport the original vector by this twist. Their local toric characters and this twist compensate in (5); in particular the unramified norm twist at $\delta$ is retained. At the other good places use the unramified test. On the norm-one compact source representatives all extra away-from-$p$ unit characters are trivial, and the circle type, the Gaussian, the quotient by the global units and the volume are the same as in the tame paired formula.

For $\theta\ne1$ the first $p$-inducer is unramified with arithmetic value $\alpha_\theta$. The second has unit character $\theta^{-2}$. In the Godement convention of the paired formula the quotient of the inducers has unit character $\theta^2$. The actual Schwartz input is
$$
                  C_\theta(X,Y)=1_{p^c\mathbf Z_p}(X)
                              1_{\mathbf Z_p^\times}(Y)\theta^{-2}(Y).
$$
On the maximal compact its Godement vector has support $K_0(p^c)$ and value $\theta^{-2}(d)$ on that subgroup with bottom-right entry $d$. For a compact matrix, row scaling can have a unit last entry and a first entry in $p^c$ only when its second-row last entry is a unit and first entry already in $p^c$. On that set the Haar integral over unit row scalings has probability one and the characters cancel. This is the usual newvector for a principal series with one unramified and one conductor-$c$ inducing character. The counting $U$ acts on its one-dimensional newvector line by $\alpha_\theta$ (evaluation of the $p$ right translates at the identity gives this value with the determinant square root). This also follows from the degree-one newform local Euler factor with the same arithmetic normalization. Define its principal cylinder measure $B_\theta$ with masses $\alpha_\theta^{-n} f_\theta(t(A)g_n)$, summing over the tame part of $A$. As in the tame formula take $t(A)=\mathrm{diag}(A,1)$ and $g_n=\left(\begin{smallmatrix}p^n&1\\0&1\end{smallmatrix}\right)$. This definition applies from level $n\ge c$ and defines a bounded measure. Indeed right multiplication of the translates by $\mathrm{diag}(w,1)$ with $w$ a unit preserves their newvector value, and the $U$ relation gives the children. The dual input uses the same $f_\theta$ twisted by $\eta^{-2}\circ\mathrm{nrd}$, so its corresponding character of the first unit entry is $\theta^2$.

Write $B'_\theta$ for the branch of $f_\theta$ with this extra $\theta^2(A)$. Against primitive principal $\chi$ and $\chi^{-1}$ the two stable toric evaluations are paired in the bilinear formula. For conductor $p^n,\ n>2c$, the nonzero Kirillov shell has valuation $-n$ in both factors: the higher primitive additive Gauss enforces this shell, where the translated Whittaker argument is a unit. The two unit Gauss sums are $G_n(\chi)$ and $G_n(\theta^2\chi^{-1})$, with arithmetic multiplier $\alpha_\theta^{-2n}$. The inverse-unit rule in the two epsilon factors of [Burungale–Disegni, proof of Lemma 2.4, (2.13)](https://www.numdam.org/item/10.5802/aif.3381.pdf) gives just these two Gauss sums for $\psi=\varphi\nu_\theta\eta_K$, $\chi_0=\Omega_\theta^{-1}$ and variable $\chi^{-1}$. The product of the two unramified arithmetic factors is $\alpha\cdot(\alpha\nu_{\theta,1}(p)^2)=\alpha_\theta^2$. Hence the product formula is the product of the two primitive Katz branches for $E$ and $\varphi\nu_\theta^2$, up to a nonzero scalar and a fixed group-like unit, with the same old factors as in the paired formula. Its comparison of orders uses no estimate on the second central value.

For clarity, the explicit primitive calculation also checks which dual branch has this order. Let $n=2m>2c$. The row of $C_\theta$ after the central rescaling is $(p^m A X,p^{-m}(A X+Y))$. The center has value one on $p$. The last digit of $A$ kills all $v(X)>c-m$ since changing it preserves the second-coordinate test modulo $p^c$. On the surviving stratum $v(X)=v(Y)=c-m$ write $(X_0,Y_0)=p^{m-c}(X,Y)$, $A_*=-Y_0/X_0$, and $A=A_*+p^{n-c}v$, $v\in(\mathbf Z/p^c)^\times$. Write $\chi(1+p^{n-c}z)=e(c_\chi z/p^c)$ there. This restriction is linear as $n>2c$ and $c_\chi$ is a unit modulo $p^c$. The surviving sum from $C_\theta$ is
$$
    G_c(\theta^{-2})\,\theta^2(c_\chi)\,
           1_{U^2}(X_0,Y_0)\theta^{-2}(Y_0)\chi(Y_0/X_0).          \tag{6}
$$
Here $U=\mathbf Z_p^\times$. Interchanging the variables by $j$ gives the primitive sum for $B'_\theta$ at $\chi^{-1}$, since $\theta^2(-1)=1$ and $c_{\chi^{-1}}=-c_\chi$. The same original product of the old $j$ signs is $+1$; every finite norm twist has value one on $\mathrm{nrd}(j)=1$. Thus $B_\theta=\iota B'_\theta$ by bounded uniqueness. These paired calculations prove
$$
       2\operatorname{ord}_0 B_\theta
         =\operatorname{ord}_0 A_E+
                  \operatorname{ord}_0 A_{\varphi\nu_\theta^2}.      \tag{7}
$$
A zero series is permitted. The original order is always at least two and at least four under the hypothesis in (3). Therefore **every** $B_\theta$ has zero mass, and under that hypothesis also zero first moment. No rank assertion for the reference curves or CM factors is used.

Fourier expansion of (6), in the same fixed old theta realization as the paired formula, now gives
$$
 B_\theta(\chi)=
    \frac{G_c(\theta^{-2})}{p^{2c}}\alpha_\theta^{\,2c-2n}
         \sum_{A,B\in U_n}\theta^2(B)\chi(A/B)
                                  S([A]P_n,[B]P_n).                  \tag{8}
$$
Indeed in the two unit Fourier transforms the primitive Gauss product gives $p^{-n}\theta^{-2}(c_\chi)$: summation on $1+p^{n-c}\mathbf Z_p$ restricts the stationarity residue modulo $p^c$, and $G_n(\chi)G_n(\chi^{-1})=p^n$. Simultaneous dilation of (6) contributes $(p/\alpha_\theta)^{n-2c}$. This proves the stated factor including the full conductor cost. Compact source integration applies to the complete matching test before its expansion into the individual additive modulations. Its old Schwartz data and archimedean normalization are the fixed $S$.

For the trivial character use the original Godement vacuum $1_{\mathbf Z_p^2}$ and spherical ordinary stabilization. On primitive characters the parent contribution is zero. For the rescaled row the first condition is $v(X)\ge-m$. The second forces $A X+Y\in p^m\mathbf Z_p$; the primitive last digit leaves only $v(X)=v(Y)=-m$ and the one class $A=-Y/X\bmod p^{2m}$. Hence the test on the scaled unit rectangle is just $\chi(Y_0/X_0)$, with $(X_0,Y_0)=p^m(X,Y)$. The ordinary, dilation and two additive Fourier factors are now $\alpha^{-n}$, $\beta^n$ and $p^{-n}$. This gives $\alpha^{-2n}$ times the unweighted sum in (8), up to a fixed nonzero spherical normalization. The full toric character is trivial at the old places. Its squared Katz product has both primitive factors equal to the original $E$, giving the same mass and first-moment consequences. This treats the missing trivial character without assigning it the conductor-one newvector.

## The bounded two-variable distribution

For $H_n=U_n/D$ and $\Gamma_n=\Gamma/(1+p^n\mathbf Z_p)$, in the algebraic normalization put
$$
 \mathfrak M_n=\alpha^{-2n}
        \sum_{A,B\in U_n} S([A]P_n,[B]P_n)
                [\,\langle A/B\rangle,\ B/u^{2n}\bmod D\,]
       \ \in\mathcal O_{\mathbf C_p}[\Gamma_n\times H_n].           \tag{9}
$$
These integral group-ring elements are projectively compatible for every $n\ge1$. To check a push from $n$ to $n-1$, evaluate on any finite character $\theta^2$ of $H_{n-1}$ and any function of $\Gamma_{n-1}$. Use the square root trivial on $D$ fixed above. In the second coordinate the explicit shift contributes $\theta(u^2)^{-2n}$. By (4) the resulting normalization is $\alpha_\theta^{-2n}$. For the complete matching Schwartz sum at the study place, summation over the $p$ lifts of each of the two indices forces $X,Y\in p\mathbf Z_p$ in the dual vacuum and supplies $p^2$. The inverse simultaneous dilation in the Godement integral with local root $\alpha_\theta$ multiplies it by $(p/\alpha_\theta)^{-2}$. Thus the raw push supplies $\alpha_\theta^2$, exactly the ratio of the two normalizations. For the trivial character use the same homogeneity on the spherical vacuum. This argument applies also when $n$ is close to the conductor of the character being tested: only its being constant on the lifts is needed. Finite Fourier inversion over a characteristic-zero field proves the exact compatibility. Integrality comes directly from each term in (9) and the unit $\alpha$, without denominators from this inversion.

Let $\mathfrak M=\lim_n\mathfrak M_n$. At a fixed finite second character $\theta^2\ne1$, its first-variable measure is
$$
         \mathfrak M(\,\cdot\,,\theta^2)
                 =\frac{p^{2c}}{G_c(\theta^{-2})\alpha_\theta^{2c}}\,
                            B_\theta.                                \tag{10}
$$
This follows from (8) and equality at the infinitely many primitive even conductors in the first variable. For fixed $\theta$ the coherent first-variable coefficients lie in a finite extension after one scalar: the raw angular sums transform by the fixed character $\theta^{-2}(\rho_{\mathfrak d})$ of the common Galois action, and $\alpha_\theta$ also lies in a finite extension. Bounded preparation applies after a fixed denominator at that character. The spherical computation gives the analogous fixed nonzero multiple when $\theta=1$. No lower bound for the $p$-adic norm of the factor in (10) as $c$ grows enters the argument.

Let $I_x$ denote the augmentation ideal of the **first principal coordinate** in (9). Integrating the constant or the continuous function $\log_p\langle x\rangle/\log_p(1+p)$ against $\mathfrak M$ in that coordinate gives bounded measures on $H$. Equation (7) and (10) kill the former at every finite character of $H$, and under the bad-primary hypothesis they kill the latter as well. Every coefficient of every finite quotient of each vanishing measure is zero, by exact characteristic-zero Fourier inversion at that finite quotient. Thus
$$
         \mathfrak M\in I_x\quad\text{always},\qquad
         \mathfrak M\in I_x^2
                    \quad\text{under the hypothesis of (3)}.        \tag{11}
$$
The statement about bounded measures, or equivalently their partial Amice expansion at $x=1$, is made before extracting the geometric coefficients. It does not interchange ordinary limits with varying reference conductors.

## Extraction of all coefficients of the fixed line

The zeroth assertion in (11), tested on one second-coordinate cylinder at level $n$, gives
$$
                V_{0,n}([b]P_n)=0\qquad(b\in U_n).                 \tag{12}
$$
All cylinders occur because $u^{2n}$ is a unit. The six lifts of the second-coordinate class give exactly the six rigidified automorphisms in $S_D$. The first coordinate is unrestricted on taking its mass. At each large $p$ these points are distinct even on the special curve; in characteristic zero their number exceeds $\deg\mathcal L_2$. Thus (12) gives exact vanishing of the entire first section of (2).

For the first moment at the same cylinder replace the continuous group exponent by its residue modulo $p^{n-1}$. Integrality of (9) bounds the error by $p^{n-1}$, independently of the conductor of any Fourier character. The exponent of the ratio is $d_n(A)-d_n(b)$ modulo $p^{n-1}$, unchanged by a unit in $D$. The second term times the complete zero mass is zero by (12). Consequently
$$
           V_{1,n}([b]P_n)\in p^{n-1}\mathcal O_{\mathbf C_p}
                           \qquad(b\in U_n)                           \tag{13}
$$
under the same hypothesis. For this fixed $n$ work over a finite valuation ring containing the torsion frames and all the coefficients. If a coefficient of $V_{1,n}$ had valuation less than $n-1$, divide the whole section by one of minimum valuation and reduce to the special fiber. At every marked point the division-fiber scalar is a unit trivialization: its $p^{2n}$th power is the integral rigidified trivialization. Hence (13) would give a nonzero section with at least $\varphi(p^n)$ distinct zeros on the special curve. This exceeds its fixed degree for all the primes being considered. This proves the second assertion of (3).

In particular, writing $S_D=\sum_\ell s_\ell\boxtimes t_\ell$ with an integral basis in the second coordinate gives the order-one congruence in (3) for **each actual first-coordinate coefficient section** $s_\ell$. One may take a common fixed scalar to clear the basis denominators. Identifying one of their resulting moments with an independently nonzero period is a further arithmetic requirement. The implication (3) works at a fixed prime and does not itself establish finiteness of the usual primary groups for infinitely many primes.
