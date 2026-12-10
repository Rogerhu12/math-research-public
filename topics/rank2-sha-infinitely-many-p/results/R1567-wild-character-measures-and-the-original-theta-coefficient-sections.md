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


## 补证：The genuine unary square, its first Mellin derivative, and the full compact projection

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-unary-square-on-the-split-division-grid-and-the-compact-projection-of-a-split-prime-return.md)。以下保留全部证明正文。

# The unary square on the split division grid and the compact projection of a split-prime return

Let $K=\mathbf Q(\sqrt{-3})$, $\delta^2=-3$, and $E:y^2=x^3+225$. Use the definite algebra $B=K+jK$ with $j^2=-1$, the original $\Omega=1$ old vector in the transfer of the CM character of $E$, and the fixed positive Jacobi section $S$ in [the wild-character construction](../notes/2026-12-10-wild-characters-at-the-study-prime-and-all-first-coordinate-logarithms-of-the-original-theta-section.md). Write $\varphi$ for the arithmetic CM character and $\vartheta=\varphi N^{-1/2}$ for its unitary normalization. We use the same CM type in both coordinates. The complete variable-character construction keeps $\varphi$ in the first coordinate. Here we compute the coefficient space left there when the second coordinate is allowed to vary.

Fix a sufficiently large split good $p\equiv7\bmod12$, $u=\alpha$ at the marked ordinary place, $N\alpha=p$, and the original étale division direction $P_n$ of exact order $p^n$. Write $G_n=(\mathbf Z/p^n)^\times$, $\Gamma_n$ for its principal quotient, and $D=\mu_6$. All division evaluations use the symmetric rigidifications of the wild-character construction. We keep fixed nonzero algebraic normalization factors explicitly as scalars. A scalar that comes from a common choice of period occurs on both sides of the same section identity.

## The two equal factors

At each of $2,3,5$ project the old Schwartz input onto the two actual matching toric characters before forming the Jacobi section. These operations commute with every modulation in the study coordinates. Equivariance identifies the projection on the target with its given toric old vector. The matching pairs of similitudes indexed by $(a,a)$ and $(\bar a,a)$ rotate just one of $x,y$ in $x+jy$ by $a/\bar a$, up to inverting the chosen rotation. This gives the full local norm-one group in each coordinate by Hilbert 90. In particular $a=\delta$ at three is included, and the resulting $-1$ rotation there must be retained. Here each of the two one-coordinate tests has effective character $\vartheta$: the matching products are $\vartheta\Omega$ and $\vartheta/\Omega$, both with $\Omega=1$. This is the same splitting of the two compatible similitude actions as in [the original two old slots](../notes/2026-12-09-the-complete-first-hamilton-shell-in-the-connected-theta-group-and-its-reduction-to-a-fixed-space-of-sections.md), now for the equal Hermitian coefficients and the identical pair.

At a nonsplit finite place the occurring character in the one-coordinate Weil representation has multiplicity one, including at two. Thus the image of these two projectors on the direct-sum oscillator is the tensor product of two fixed lines. The unramified data are the two standard ball vacua. At infinity the weight-two Gaussian is the product of the two ground states, with the same scale. The rational action of $j$ sends $(x,y)$ to $(-y,x)$. Its local normalizer action preserves the original toric lines, and the rotation by $-1$ already acts by a scalar on the unary line. This also checks the equality of the axes with the labeled input: there is no conjugate CM character introduced by interchanging $x,y$. In a common choice of the two identical CM charts the projected section therefore satisfies
$$
                         S(P,Q)=C\,U(P)U(Q),\qquad C\ne0.             \tag{1}
$$
The local embedding, Haar volume and Gaussian in this statement belong to the positive definite transfer. The unmarked class table $W(a,b)=f((a+jb)_{\rm old}^{-1})$ evaluates translates of the old vector. Its entries are not the coefficients of $S$ in (1). The local character dimension and the positive scalar criterion used here are [Yang, Lemma 2.3, Corollary 2.4 and Theorem 2.5](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf).

We specify a standard coordinate for the common unary line. This comparison includes the change of splitting and the lattice in the split factors. In the one-coordinate correspondence write $\chi$ for the splitting character, $\eta$ for the angular character in the projector $\int\eta(g)\omega_\chi(g)\,dg$, and $\widetilde\eta(a)=\eta(a/\bar a)$. Thus $\chi\widetilde\eta=\vartheta$. Replacing $\chi$ by $\chi\kappa$, where $\kappa$ is trivial on the rational ideles, put $\kappa^\circ(a/\bar a)=\kappa(a)$. The character $\kappa^\circ(\det h)$ on the doubled unitary group restricts to $\kappa(a)$ on the Siegel Levi $m(a)$, since its determinant is $a/\bar a$. Twisting by this character gives exactly the changed Weil splitting on that factor. Indeed it twists the Siegel inducing character by $\kappa$, and on the split linear action in the doubled model it supplies the same character change; these prescribe the splitting in Yang, Lemma 2.1, or equivalently one can compare on the unipotents and the Levi in its defining intertwining formula. On $i(g,1)$ the multiplier is $\kappa^\circ(g)$, while the new $\eta$ is $\eta/\kappa^\circ$. Their projector on the same Schrödinger space is unchanged. This verifies the direction of the splitting twist.

Use the scalar-five splitting $\chi=\varphi_{25}N^{-1/2}$. For the fixed skew scalar $\delta$ and rational additive character, the local sign selecting the one-coordinate positive Hermitian scalar $a$ is
$$
          \epsilon_{K_v/\mathbf Q_v}(a)
             =\epsilon(1/2,\vartheta_v,\psi_{K_v}/2)\vartheta_v(\delta).
$$
It depends only on $\vartheta_v$. The scalar $5$ with the full old characters is the one computed for this $\vartheta$ in [the scalar-five rows](../notes/2026-12-08-the-same-scalar-five-theta-rows-in-all-angular-weights-divisible-by-six.md). If the previous oscillator was expressed using another common scalar $a$, then $a/5$ is a norm everywhere, hence the norm of an element of $K^\times$, by the norm exact sequence in Yang's Theorem 2.5. Use this rational isometry on *both* axes. At the nonsplit finite places the identified eigenlines are the unique lines just computed. At a good split place an axis-preserving isometry, in the split-coordinate polarization, sends a standard lattice ball to a single scaled ball; its two eigenlines of the split torus are preserved with the given orientation. A change $1_{\mathbf Z_l}\mapsto1_{l^e\mathbf Z_l}$ on this coordinate can be implemented by the split norm-one dilation, with its absolute-value and splitting scalar. Since $K$ has class number one, take its rational representative $(\lambda/\bar\lambda)^{\pm e}$ at $l=\lambda\bar\lambda$. The other old compact norm-one eigenlines acquire their fixed scalars; at all other good places units preserve the ball, and the real Gaussian has its rotation scalar. The effect on the Jacobi parameter is the corresponding fixed CM multiplication. This follows directly by changing variables in the rational theta sum. Only finitely many of these changes are needed. A common CM denominator permits the equality on a common isogeny cover, as in the split-ball formula after (12) in the connected-shell calculation. Consequently the following coefficients are in the **transported scalar-five chart**. Without transporting the chart the line is obtained by these fixed pullbacks and the same scalar on each axis.

On the coordinate curve $E_1:y^2=x^3+1$ put $s=x^{-3}$ and use the frame $(x\sigma^2)^{45}$. The actual spherical-at-seven section, with the high old mark at three and the cubic mark at five, is
$$
 \begin{split}
 U(z)&=(x(z)\sigma(z)^2)^{45}P(s),\qquad P(s)=s^{15}P_{225}(1/s),\\
 P_{225}(X)&=X(X+1)(X-8)^2(X+4)(X^3-96X^2+48X+64)\\
 &\hspace{8mm}\cdot\bigl(32(X+1)^2(X^2+20X-8)-27X(X+4)^3\bigr)
                (7X^2-4X+16).
 \end{split}                                                        \tag{2}
$$
The divisor, differential and normalization in (2) were computed independently of the study prime in [the fixed degree-fourteen polynomial, (2)](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md). We use its characteristic-zero section here. No supersingular specialization at this split $p$ occurs. The symmetric $D$-action fixes this section. Put $c_j=[s^j]P(s)$. In the two standard bases $(x\sigma^2)^{45}s^j$, $0\le j\le15$, the coefficient matrix of the sixfold second-coordinate sum is exactly
$$
                            (6C\,c_jc_k)_{0\le j,k\le15}.             \tag{3}
$$
Here $c_0=c_{15}=0$, $c_1=35$ and $c_{14}=-2^{26}$. Hence its rank is one, whereas the subspace of invariant sections vanishing at $O$ has dimension fifteen. The $D$-invariant linear system has dimension sixteen since dividing by the indicated frame identifies it with polynomials in $s$ of degree at most fifteen. In any common pulled-back frame (3) is the outer product of the correspondingly pulled-back vectors.

## A bounded unary measure up to one sign

The complete two-variable integral measure in (9) of the wild-character construction has level-$n$ expression
$$
 \mathfrak M_n=\alpha^{-2n}\!\sum_{A,B\in G_n}S([A]P_n,[B]P_n)
       [\,\langle A/B\rangle,\ B/u^{2n}\bmod D\,].
$$
Project the second coordinate to $\Gamma_n$ and change variables by $(x,y)\mapsto(xy,y)$. In these two principal coordinates the resulting elements are
$$
 C\,D_n\otimes D_n,\qquad
 D_n=\alpha^{-n}\sum_{A\in G_n} U([A]P_n)[\,\langle A/u^{2n}\rangle\,].
                                                                    \tag{4}
$$
A fixed change of CM parameter in (2) is understood also in the division arguments of (4). The two shifts are the same and cancel in the ratio coordinate. All fibers factor with their rigidifications because the theta line on the direct sum is the external product of the two unary lines. The tensors in (4) are projectively compatible as actual coefficients. The $D_n$ are bounded, after a single fixed normalization of $U$, directly from integral rigidified division evaluations and the unit $\alpha$.

This already constructs a bounded unary measure without dividing by any special value. The tensors are nonzero at some finite level. Indeed the specialization of $\mathfrak M$ at the trivial second character is a nonzero multiple of the native toric measure, whose squared interpolation has the two original nonzero Katz series. Nonidentity of the original series also follows from the fixed positive-weight calibration in [the two-variable comparison](R1553-the-full-augmentation-index-and-the-two-variable-native-condition.md). Choose such a level $n_0$. At any later level, the push of $D_n$ to $n_0$ equals $D_{n_0}$ or $-D_{n_0}$, since the squares as tensors agree over a characteristic-zero field. Orient by a single nonzero coefficient there. With this convention all later projections agree with one another, since the signs in a comparison are detected already at $n_0$. At earlier levels use the projection of $D_{n_0}$; it is zero when its square is zero. We obtain a bounded measure $\mathscr U$ on $\Gamma$, unique up to simultaneous sign, with $C\,\mathscr U\otimes\mathscr U$ equal to the transformed measure. This construction allows for the fixed conventions on the individual oscillator phases. It uses no limit of a chosen square root of special values.

Taking the ratio coordinate recovers $C\,\mathscr U\,\iota\mathscr U$, where $\iota$ is inversion in $\Gamma$. If $d_0$ is the augmentation order of the original primitive anticyclotomic Katz series of $E$, the native product formula at the trivial second character gives
$$
                2\operatorname{ord}_0\mathscr U=d_0.                \tag{5}
$$
Indeed its dual has the same order as the native measure, and the two primitive factors in that pairing both have order $d_0$. The nonzero comparison scalar and the conductor-origin translation do not change the order. In the Amice coordinate $T=[1+p]-1$, $\iota(T)=-T/(1+T)$, so the quadratic coefficient of the unshifted ratio measure, in the normalization just used, is $-C\,\mathscr U'(0)^2$. The constant term is zero since $d_0\ge2$. For this fixed prime $\mathscr U'(0)\ne0$ is equivalent to finiteness of the entire usual $p$-primary group by [the ordinary mixed-height comparison](../notes/2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md). The all-character implication of the wild-character construction therefore tests exactly the same first derivative in every first-coordinate coefficient of (3). Allowing nontrivial second tame or wild characters changes the second factor, including its conductor factors, and supplies no further unary first derivative.

## Compact matching on the split returns of norms thirteen and nineteen

There is also a direct computation for a translated old test. At a fixed split prime $l$ write $O=\mathbf Z_l$ in each row coordinate. In the split polarization the determinant-adjusted rational matrix acts on a spherical vacuum by a linear change of its two arguments and a nonzero Weil scalar. Consider first an index-$l$ lattice in $O^2$ whose image line modulo $l$ is neither axis. It has equation $y\equiv c x\bmod l$ for some $c\in\mathbf F_l^\times$. The average of its indicator under independent unit rotations of the two coordinates, with each Haar mass one, is
$$
 1_{lO}\boxtimes1_{lO}
    +\frac{(1_O-1_{lO})\boxtimes(1_O-1_{lO})}{l-1}.                \tag{6}
$$
Both coordinates divisible by $l$ contribute with weight one. Two units satisfy the original relation for exactly $1/(l-1)$ of the unit pairs; when just one coordinate is a unit the relation fails. The axial lines give $1_{lO}\boxtimes1_O$ and $1_O\boxtimes1_{lO}$. The physical unramified characters have no unit factor here. Independent unit rotations follow from the same two *similitude* pairs used at the old places; the local units in the split torus are their full Hilbert-90 images.

For a primitive rational quaternion $q$ of split norm $l$, use a global element $\lambda\in K$ of norm $l$ to make its determinant a square, for instance the rational norm-one return $\lambda^{-1}q$. In the split chart its integral numerator has elementary divisors $1,l$. Inverting it exchanges the index-$l$ lattice with its adjugate lattice followed by a scalar dilation. The compensating element of $K^\times$ gives a diagonal dilation; if on the input side rather than the output side, the resulting lattice is still a compact open lattice in the same two coordinates. The same conclusion applies in either convention: after the two unit averages its indicator is a finite linear combination of products $1_{l^hO}\boxtimes1_{l^kO}$. To check this in general enclose the lattice in $l^{-b}O^2$ and inside it put $l^bO^2$. Its averaged function is constant on the resulting finite pair of valuation partitions, each consisting of the annuli of valuations $-b,\ldots,b-1$ and the last ball $l^bO$. Differences of consecutive balls give the annulus indicators. In particular no discrete apartment translate has been identified with the spherical vector.

Replace each ball by the rational dilation described before (2). At the study prime this changes the torsion index by a fixed $p$-adic unit and hence translates the corresponding unary measure in (4), with the global splitting scalar, the ball's absolute-value scalar and the old eigencharacters retained. The discrete valuation direction is paid for by this transfer. At $2,3,5$ the complete matching projectors each have the one-dimensional images used in (1). They can supply a scalar, including zero. Away from $l,2,3,5$ the compensating rational unit preserves the vacua. Thus the fully matched return in the two independent principal coordinates has the form
$$
                 F_{q,p}\,(\mathscr U\otimes\mathscr U),              \tag{7}
$$
with $F_{q,p}$ a finite sum of scalar multiples of pairs of group elements. A change of reference lattice changes this finite sum by the actual ball dilations above. This computation concerns the return with both matching averages. In particular a fixed operator of this kind cannot reduce the vanishing order of either of the two unary factors. If the opposite mechanism is contemplated, the unaveraged norm-nineteen sum does have the independently nonzero value $-72W(\delta,4)\log_p(\lambda_7/\bar\lambda_7)^2$ on its norm-one kernel. Its contributions retain the unmixed coefficient $W(\delta,4)$ before the matching averages. Formula (6) computes precisely what information its nonaxial lattice loses under those averages. See [the norm-nineteen calculation, (2)](../notes/2026-12-09-the-norm-one-logarithm-in-the-original-ordinary-sphere-and-its-fixed-norm-nineteen-coefficient.md).

Equations (3)–(7) determine the common first-coordinate line, its native unary order and the effect of the two-sided compact split-prime return. They leave open nonvanishing of $\mathscr U'(0)$ as the ordinary study prime varies.


## 补证：Two genuine ordinary Taylor coefficients and a finite-field nonvanishing test

完整补证原稿见 [来源笔记](../notes/2026-12-10-two-ordinary-taylor-coefficients-of-the-native-unary-section-and-a-test-with-denominators-prime-to-the-study-prime.md)。以下保留全部证明正文。

# Two ordinary Taylor coefficients of the native unary section and a test with denominators prime to the study prime

Let $E:y^2=x^3+225$ and use the actual scalar-five spherical section of $E_{225}$ on $E_1:y^2=x^3+1$. Its fixed degree is $90$. In the notation of [the degree-fourteen calculation, (2)–(4)](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md) it is $U=(x\sigma^2)^{45} P(x^{-3})$, where $P(0)=0$, $[t]P=35$, and $P$ includes the original high mark at three, the dyadic low mark and the cubic mark at five. Define fixed rational series in $t=w^6$, $w=x^{-1/2}=z+\cdots$, using the additive Néron parameter $z$ of $E_1$:
$$
 \begin{split}
  D=(1+t)^{-1/2}=\sum_{j\ge0}d_jt^j,\qquad
  V=z/w=\sum_{j\ge0}\frac{d_j}{6j+1}t^j,\\
  H=w\zeta(z)=-\sum_{j\ge0}\frac{d_j}{6j-1}t^j,\qquad
  L=\sigma(z)/w,\qquad 6tL'/L=DH-1,\\
  C=P L^{90}D,\qquad \mathcal F=C-(1+6t\partial_t)(C\log V).
 \end{split}                                                        \tag{1}
$$
In particular $C_0=[t^0]C=0$. All these series, including $\mathcal F$, are independent of the prime. Write $C_i=[t^i]C$. Take any sufficiently large good split prime $p=6k+1$. Put $V_0=V-d_k t^k/p$, and define the following element of the residue field:
$$
 \begin{split}
       l_k&=[t^k]C\log V_0,\\
       y_p&=[t^{2k}]C V_0-d_k l_k\pmod p.                           \tag{2}
 \end{split}
$$
The inputs to (2) have a direct calculation over $\mathbf F_p$. In particular it uses neither a lift of a coefficient modulo $p^2$ nor division by $p$. We prove
$$
 \begin{array}{ll}
 \Sha(E/\mathbf Q)[p^\infty]\text{ infinite}
      &\Longrightarrow\ [t^k]\mathcal F\in p^2\mathbf Z_{(p)}
                           \text{ and }y_p=0,\\[2mm]
 y_p\ne0 &\Longrightarrow\ \Sha(E/\mathbf Q)[p^\infty]\text{ finite}.
 \end{array}                                                       \tag{3}
$$
Moreover on a fixed completely split Chebotarev set of rational primes,
$$
       y_p\ne0\quad\Longleftrightarrow\quad
                    v_p([t^k]\mathcal F)=1.                         \tag{4}
$$
This latter equivalence compares two finite tests. It leaves open the primes at which the ordinary derivative is nonzero and both tests vanish.

## Marked central values and the two integral orders

Write $r=p-1$ and $h_m=m![z^m]U$. The [absolute primitive central-value formula, (1)](../notes/2026-12-08-the-absolute-primitive-central-values-in-the-supersingular-newton-formula.md) gives fixed nonzero algebraic $a,b$ such that the primitive diagonal central value of the original curve is $H_E(m)=a b^m h_m^2$ for all $6\mid m$. The original degree-$360$ chart in that formula differs by a fixed rescaling and $z\mapsto2z$ from (1); these change $a,b$ by fixed factors only. This identity includes the entire positive Hermite factorial and the two weights modulo twelve. We omit primes of the fixed denominators and numerators of these factors.

Let $A(T)$ be the bounded integral anticyclotomic Katz series of $E$ in the Néron marking. With the notation of [the ordinary primitive interpolation, (4)–(5)](../notes/2026-12-08-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md), for $m=hr$, $h>0$, it gives
$$
 A(v^h-1)=\frac{\Omega_p^{2m+1}N(f)^m}{6} E_p(m) \,a b^m h_m^2,
 \qquad v_p(v-1)=1.                                                \tag{5}
$$
Here $f=(90)$ in the fixed generator convention, $\Omega_p$ is the unit formal CM period, and $E_p(m)=(1-\psi_m(\mathfrak p)/p)(1-\psi_m^{-1}(\bar{\mathfrak p}))$ for $\psi_m=\varphi(\varphi/\bar\varphi)^m$, with the chosen ordinary embedding. Both terms subtracted from one have valuation $m$ at that embedding. Application of this ordinary comparison to the positive pair with target $225$ is made explicitly in [the two positive binary axes](../notes/2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md). The lower bound on $\operatorname{ord}_0 A$ is two for this rank-two curve. If the entire usual primary group is infinite, that order is at least four, by ordinary control and parity. The [mixed-height calculation, (10)](../notes/2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md) also identifies order exactly two with a finite usual primary group on this curve.

All factors other than $h_m$ on the right of (5) are units here. Hence $h_r,h_{2r}\in p\mathbf Z_{(p)}$ always, and both are in $p^2\mathbf Z_{(p)}$ if the usual primary group is infinite. This gives the two distinct Taylor scales
$$
 \frac{[z^r]U}{p},\qquad [z^{2r}]U \quad\text{integral, and zero modulo $p$
 under the infinite-primary hypothesis}.                          \tag{6}
$$
Indeed $r!$ is a unit and $(2r)!$ has valuation one. It is precisely the extra factorial at the second weight that permits the second test without a divided characteristic-zero coefficient.

## Removing the one singular term in the elliptic logarithm

The formal coefficient residue for $z=wV$ and $dz=D\,dw$ gives
$$
              [z^{6i}]U=[t^i]C V^{-(6i+1)}.                         \tag{7}
$$
Through degree $2k<p$, the series $D,H$ are integral at $p$: no $6j-1$, $1\le j\le2k$, is a positive multiple of $p$. The differential equation in (1), with $L(0)=1$, constructs $L$ in these degrees by divisions by $6j$, all units. Thus $C$ is also integral there. Exactly one coefficient of $V$ in this range can have a $p$ in its denominator, and $V_0$ with that coefficient deleted is integral through degree $2k$. Its logarithm in these degrees involves only integers smaller than $p$ as denominators.

At $i=k$ the factor $C_0=0$ removes the singular term even before reducing. Expanding $V_0^{-p}$ gives
$$
 [z^r]U\equiv C_k-p l_k=[t^k]\mathcal F\pmod {p^2}.                \tag{8}
$$
In particular $C_k\in p\mathbf Z_{(p)}$ by (6); write $x_p=C_k/p-l_k\bmod p$. Notice that the term $l_k$ has survived. Discarding it would replace the physical additive coordinate with $w$ in the divided coefficient.

At $i=2k$ the exponent in (7) is $1-2p$. The square of the deleted monomial is again killed by $C_0=0$. There is an exact identity
$$
 [z^{2r}]U=[t^{2k}]C V_0^{1-2p}
             +(1-2p)\frac{d_k}{p}[t^k]C V_0^{-2p}.                 \tag{9}
$$
The first term reduces to $[t^{2k}]C V_0$. In the second retain $V_0^{-2p}\equiv1-2p\log V_0\bmod p^2$. Since $C_k\equiv0\bmod p$ the result is
$$
          [z^{2r}]U\equiv [t^{2k}]C V_0+d_k(C_k/p-2l_k)
                      = y_p+d_k x_p\pmod p.                         \tag{10}
$$
Equations (6), (8) and (10) prove (3). Pair the indices $i$ and $2k-i$ in the first term of (2). The exceptional middle term has already been removed; $6(2k-i)+1\equiv-(6i+1)\pmod p$, and $d_j\equiv\binom{3k}{j}\pmod p$ for $0\le j\le2k$. The resulting finite formula, preserving the actual old polynomial, is
$$
 y_p=\sum_{i=0}^{k-1}
     \frac{d_i C_{2k-i}-d_{2k-i}C_i}{6i+1}
       -d_k[t^k]C\log\!\left(\sum_{i=0}^{k-1}\frac{d_i}{6i+1}t^i\right)
       \quad\text{in }\mathbf F_p.                                 \tag{11}
$$
The series inside the logarithm has constant one and its omitted degree $k$ term could not affect the product because $C_0=0$.

## The two nonzero directions on a fixed splitting set

Let $M$ be a fixed finite Galois field containing $K$, $a,b$ from (5), and a sixth root of $225$. Use good primes splitting completely in this field outside the preceding fixed exclusions. In particular $b^{p-1}\equiv N(f)^{p-1}\equiv1$ at the chosen reduction. Let $\mathrm{Ha}_E$ be the ordinary Hasse invariant for the Néron differential of $y^2=x^3+225$, as a scalar in $\mathbf F_p^\times$. In the strict local coordinate $w=x^{-1/2}$ at $O$ its value is the coefficient of degree $p$ of the reduced $[p]$ law. It is
$$
         \mathrm{Ha}_E=\binom{(p-1)/2}{k}\,225^k=d_k\,225^k=d_k
                   \quad\bmod p.                                   \tag{12}
$$
The binomial follows either by extracting $x^{p-1}$ in $(x^3+225)^{(p-1)/2}$ or by taking the coefficient of $w^{p-1}$ in the invariant differential. The last equality uses the sixth root in $M$. It follows in particular that $d_k\ne0$. The inverse ordinary formal-group isomorphism from the multiplicative formal group to the marked curve has derivative $\Omega_p$ in the interpolation convention (5). Compare the degree-$p$ terms in $[p]_E(\iota(T))=\iota([p]_{\mathbb G_m}(T))$ modulo $p$: this gives $\mathrm{Ha}_E\bar\Omega_p^p=\bar\Omega_p$, with $\bar\Omega_p$ the residue in the unramified coefficient field. Thus $\bar\Omega_p^{p-1}=\mathrm{Ha}_E^{-1}$. The period convention is explicit in [Bannai–Kobayashi, §3.1, before (36)](https://arxiv.org/pdf/math/0610163), where the isomorphism in the other direction is $\exp(\Omega_p^{-1}\lambda(t))-1$. This determines the relative period at the two weights without setting the individual Igusa period equal to a rational number.

Integrality and $A(T)\in (T)^2$ imply $A(v^2-1)/p^2\equiv4A(v-1)/p^2\bmod p$, since $v^2-1\equiv2(v-1)\bmod p^2$. In (5) each Euler factor is one modulo $p$ at both positive weights. Wilson's congruences in the two factorials here are $r!\equiv-1$ and $(2r)!/p\equiv(p-1)!(p-2)!\equiv-1$. On substituting (8), (10) and (12) in (5), all common factors cancel and one obtains
$$
                     (y_p+d_k x_p)^2=4d_k^2 x_p^2
                          \qquad\text{in }\mathbf F_p.               \tag{13}
$$
Thus $y_p=d_k x_p$ or $y_p=-3d_k x_p$. Both slopes are nonzero for $p>3$, which proves (4). The calculation does not choose a sign of a complex Hermite square as the weight changes. Formula (11) uses only fixed series and residue arithmetic while testing the native ordinary curve. Establishing $y_p\ne0$ for infinitely many study primes is still required.


## 补证：The third native weight fixes the sign of the ordinary residue test

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-third-ordinary-weight-and-the-exact-sign-of-the-original-residue-test.md)。以下保留全部证明正文。

# The third ordinary weight and the exact sign of the original residue test

Keep the fixed degree-ninety section \(U\) for \(E_{225}:y^2=x^3+225\), the series \(D,V,H,L,C\), and all markings in [the two-weight test](../notes/2026-12-10-two-ordinary-taylor-coefficients-of-the-native-unary-section-and-a-test-with-denominators-prime-to-the-study-prime.md). In particular
\[
 p=6k+1,\quad r=p-1,\quad
 D=(1+t)^{-1/2}=\sum d_jt^j,\quad
 V=\sum_{j\ge0}\frac{d_j}{6j+1}t^j,\quad
 C=P L^{90}D,\quad C_0=0.
\]
We exclude the same fixed finite set of primes as that source. Put \(d=d_k\), \(V_0=V-dt^k/p\), and
\[
 \ell=[t^k]C\log V_0,\qquad
 A_2=[t^{2k}]CV_0,\qquad
 x=C_k/p-\ell\pmod p,\qquad y=A_2-d\ell\pmod p.                 \tag{1}
\]
Here \(C_k\in p\mathbf Z_{(p)}\), as already proved by the original first positive-weight interpolation. All quantities other than the displayed divided coefficient are calculated in the residue field. The two-weight result proved that \(y\ne0\) is sufficient for the finiteness of the entire usual \(p\)-primary group. On its fixed completely split Chebotarev set, it obtained
\[
                         (y+dx)^2=4d^2x^2.                        \tag{2}
\]
The third positive weight removes the two possible signs in that calculation:
\[
                             y=dx.                              \tag{3}
\]
This is an exact refinement of that finite test. It does not establish that the test is nonzero at infinitely many primes.

## The third coefficient, with its actual exponent

Define the integral coefficient
\[
                         g_3=p[z^{3r}]U.
\]
The factorial \((3r)!\) has valuation two. The rank-two lower bound for the bounded primitive Katz series therefore gives this integrality, just as in (6) of the two-weight source.

The series \(C\) and \(V_0\) are integral through degree \(3k<p\). For \(H=-\sum d_jt^j/(6j-1)\), none of the denominators \(6j-1\), \(1\le j\le3k\), is divisible by \(p\): a possible multiple would have coefficient \(5\bmod6\), and \(5p>18k-1\). The differential equation \(6tL'/L=DH-1\) gives the integrality of \(L\) in these degrees by recursion, with divisors \(6j\) that are units. For \(V\), the only singular term in this range is the one removed from \(V_0\).

The residue change from the physical additive coordinate is
\[
 [z^{6i}]U=[t^i]CV^{-(6i+1)}.
\]
At \(i=3k\) its exponent is \(2-3p\). The resulting exact expansion, using \(C_0=0\), is
\[
\begin{split}
g_3={}&p[t^{3k}]CV_0^{\,2-3p}
 +(2-3p)d[t^{2k}]CV_0^{\,1-3p}\\
 &+\frac{d^2}{p}\binom{2-3p}{2}[t^k]CV_0^{-3p}.                   \tag{4}
\end{split}
\]
The term using three deleted monomials has coefficient \(C_0\) and is zero. The first term in (4) is zero modulo \(p\). Since \(2k<p\), the second term reduces to \(2dA_2\). In the last term one must retain one more digit:
\[
 \binom{2-3p}{2}=1-\frac92p+\frac92p^2,\qquad
 [t^k]CV_0^{-3p}\equiv C_k-3p\ell\pmod {p^2}.
\]
The factor \(C_k\in p\mathbf Z_{(p)}\) makes the term \(-9C_k/2\) disappear modulo \(p\). Thus
\[
             g_3=d^2(C_k/p-3\ell)+2dA_2
                         =d(dx+2y)\pmod p.                       \tag{5}
\]

For clarity, at a general weight \(hr\) the residue exponent is \(h-1-hp\). It is \(1-hp\) only when \(h=2\). This distinction is essential: replacing it by \(1-hp\) at the fourth weight would incorrectly produce an independent coefficient of \(C/V^2\). No such fourth-weight identification is used here.

## Comparison with the first marked weight

Use the fixed splitting set from the two-weight source, containing the field of its fixed primitive normalization constants and a sixth root of \(225\). In its marked convention
\[
 \overline{\Omega}_p^{\,p-1}=d^{-1},\qquad d\ne0.
\]
This identity is obtained from the degree-\(p\) term of the strict formal-group isomorphism; the individual Igusa period is not set equal to a rational number. All original Euler factors at the first and third positive weights are one modulo \(p\).

Let \(\mathcal A(T)\) be the bounded integral Katz series in that source, and \(v\) its marked positive-weight argument, with \(v_p(v-1)=1\). Since \(\mathcal A(T)\in (T)^2\),
\[
 \mathcal A(v^3-1)/p^2\equiv
                   9\mathcal A(v-1)/p^2\pmod p.                  \tag{6}
\]
No nonzero leading coefficient is assumed in this congruence.

The normalized factorials in the interpolation satisfy
\[
                 r!\equiv-1,\qquad (3r)!/p^2\equiv-1\pmod p.
\]
For the second identity, the multiples \(p,2p\) contribute \(2\) after division by \(p^2\). The other factors consist of two complete nonzero residue blocks and a block ending at \(p-3\). Wilson's theorem gives \(2(p-3)!\equiv-1\pmod p\).

Consequently the first normalized Hermite coefficient is \(-x\), the third is \(-g_3\), and the period ratio is \(d^{-4}\). The fixed remaining constants in the primitive formula have ratio one on this splitting set. Applying the complete interpolation to (6) gives
\[
                              g_3^2=9d^4x^2.                    \tag{7}
\]
Together with (5), this is
\[
                           (dx+2y)^2=9d^2x^2.                   \tag{8}
\]

Equations (2) and (8) prove (3) without choosing square roots. If \(x=0\), (2) gives \(y=0\). Otherwise (2) gives \(y=dx\) or \(y=-3dx\). The latter would change (8) into \(25=9\) in the residue field, which is impossible for \(p>3\). Equivalently one can subtract the two quadratic equations to obtain \(dx(y-dx)=0\).

One further consequence, still on the same fixed splitting set, is the concrete two-block congruence
\[
                       [t^{2k}]CV_0
                                 \equiv d_k C_k/p\pmod p.        \tag{9}
\]
It follows from (1) and (3), since the logarithmic terms cancel. The native first derivative is still tested by \(x=C_k/p-\ell=y/d_k\); equation (9) does not permit discarding \(\ell\) from that derivative. In particular the third weight supplies sign coherence for the original test, not a new independent first-coordinate section or an infinite-prime nonvanishing theorem.


## 补证：The native sigma germ on the actual Verschiebung cover and its marked residue

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-etale-cover-for-the-native-sigma-germ-and-one-marked-residue-for-the-ordinary-test.md)。以下保留全部证明正文。

# The étale cover for the native sigma germ and one marked residue for the ordinary test

Work at a sufficiently large ordinary $p=6k+1$, with $r=p-1$, on $E_1:y^2=x^3+1$ with $\omega=dx/(2y)$ and $D_E=d/\omega$. The arithmetic target remains $E_{225}$. Keep the fixed degree $d=90$, the polynomial $P_{225}$, $P(t)=t^{15}P_{225}(1/t)$, and all the old marks of [the two ordinary Taylor coefficients](../notes/2026-12-10-two-ordinary-taylor-coefficients-of-the-native-unary-section-and-a-test-with-denominators-prime-to-the-study-prime.md). Set $t=w^6$, where $w=x^{-1/2}$ is the parameter with leading term $z$ for the additive Néron coordinate $z$. Use $D(t)=(1+t)^{-1/2}=\sum d_i t^i$, $V(t)=z/w$, $L(t)=\sigma(z)/w$ and $C(t)=P(t)L(t)^dD(t)$. Put $H=d_k\in\mathbf F_p^\times$. This is the Hasse invariant on the **coordinate** curve $E_1$.

The original ordinary test is the following residue-field element. Write $V_0=V-d_k t^k/p$. Then
$$
 l_k=[t^k]C\log V_0,\qquad
 y_p=[t^{2k}]CV_0-Hl_k\pmod p.                                    \tag{1}
$$
All entries used on the right are integral. Rank two implies $C_k=[t^k]C=0\bmod p$ at every prime under consideration. A nonzero $y_p$ implies finiteness of the entire usual $p$-primary group. On the fixed splitting set of [the third-weight comparison](../notes/2026-12-10-the-third-ordinary-weight-and-the-exact-sign-of-the-original-residue-test.md), $y_p=d_k(C_k/p-l_k)\bmod p$. We give a geometric formula for (1) at one of the fixed points above $E_1[2]\setminus\{O\}$, including the entire trace of the division section. We also compute the Cartier image obstructing direct global integration of the differential for $l_k$.

## The Artin–Schreier equation and its normalized division function

In this section all curves and differentials are reduced modulo $p$. The restricted Lie algebra of the ordinary elliptic curve satisfies $D_E^p=H D_E$. Indeed the $p$th iterate is invariant and its scalar is the Hasse invariant, equivalently the Cartier coefficient of $\omega$. Expanding $\omega=D(w^6)\,dw$ gives that coefficient $d_k$. On $E_1$ one has
$$
                            D_E^{p-1}x=Hx.                           \tag{2}
$$
The difference is killed by $D_E$ and hence is a $p$th power over the perfect constant field. Its only possible pole is $O$ and has order at most $p+1$. Its $p$th root can consequently have at most a single simple pole, hence is constant. Under a sixth-root rotation the difference has weight $-2$ since $p\equiv1\bmod6$, so the constant is zero.

Define a cover of $E_1$ by
$$
                    h^p-Hh=D_E^{p-2}x.                              \tag{3}
$$
Its degree is $p$ and it is geometrically connected and étale. Here are the local details. The only possible pole on the right is $O$. Its leading coefficient in degree $-p$ is $1$, from differentiating $w^{-2}$ $p-2$ times, since $dz/dw$ has constant one. By (2) its differential is $Hx\omega$. The whole polar part is thus $w^{-p}-H w^{-1}$; differentiating detects every negative degree in this range except $-p$. Replacing $h$ locally by $h-1/w$ removes the pole and the polynomial has nonzero derivative $-H$. Its constant term in the reduced right side is zero by the nontrivial rotation weight $-1$. Take the point $O'$ above $O$ with residual value $h-1/w=0$. Over an algebraic closure the groups of translations of (3) have prime order. A disconnected cover would admit a rational root on the base, with a single simple pole at $O$, which cannot occur. The smooth pointed cover is an elliptic curve $E'$ and the covering map is an isogeny. The unique connected pointed étale cover of this degree in characteristic $p$ is the separable Verschiebung $V_E:E^{(p)}_1\to E_1$: the dual of an étale isogeny of degree $p$ has connected kernel and factors through the relative Frobenius. The pointed identification descends from the algebraic closure. The automorphism $[\epsilon]$, $\epsilon\in\mu_6$, lifts by $h\mapsto\epsilon^{-1}h$ and fixes $O'$.

Let $\psi$ be a rational function on $E'$ of divisor $\ker V_E-p[O']$, normalized by its leading coefficient at $O'$. Such a function exists because the sum of the points of the odd cyclic kernel is zero. It is the division function for this isogeny. Its logarithmic differential satisfies
$$
                        d\log\psi=h\,V_E^*\omega.                    \tag{4}
$$
Both sides have only simple poles at the kernel points with residue one, including $O'$ where the order $1-p$ reduces to one. The right side has this residue since the local principal part of $h$ is $1/w$. The difference is holomorphic and invariant under $\mu_6$, whereas the invariant differential on $E'$ has rotation weight one. This proves (4). Differentiating (3) also gives $dh=-V_E^*(x\omega)$.

Put $\tau=-x/y$ on the base, so $\tau=w/\sqrt{1+w^6}$ at the marked positive branch. In a local inverse of $V_E$ above $O$ put $s_*=c\,\tau^p\psi$, with $c$ fixed by $s_*/w=1$ at $O'$. A pullback notation on $\tau$ is suppressed. Then
$$
                \sigma(z(w))/w\ \equiv\ s_*/w
                         \pmod {w^{2p-1}}                            \tag{5}
$$
as a comparison of integral Taylor coefficients reduced in characteristic $p$. To see this, $w\zeta(z(w))=-\sum_{j\ge0} d_jw^{6j}/(6j-1)$ is integral through this range and several further terms; its first possible bad denominator has $6j-1=5p$. Its reduced derivative satisfies $d\zeta=-x\omega$. The difference from the germ $h$ has derivative zero through the needed range and rotation weight $-1$. Once the polar terms have canceled it could first contain a positive $p$-multiple exponent only at $5p$. Similarly the original $L=\sigma/w$ is integral through the required range by its logarithmic differential in the local variable $w^6$, in degrees strictly less than $p$ in that variable. By (4) the logarithmic derivatives of $\sigma$ and $s_*$ agree in the indicated window. Their quotient has constant one and rotation weight zero. A positive $p$-multiple exponent of that weight first occurs at $6p$. These facts prove (5) with the stated precision; no comparison of an infinite characteristic-$p$ sigma series is required.

## A rational replacement for the logarithm and the six fixed points

Use the smooth projective curve $Y^2=1+w^6$ and its map to $E_1$ given by $x=w^{-2},\,y=-Yw^{-3}$. On the positive branch $\omega=dw/Y$. On this genus-two curve define
$$
 B=Y^{-p}\sum_{\substack{0\le j\le3k\\j\ne k}}
                   \binom{3k}{j}\frac{w^{6j}}{6j+1},\qquad Z_*=wB.
                                                                         \tag{6}
$$
All displayed denominators are nonzero in the residue field. Direct differentiation gives
$$
                 d Z_*=\omega-HY^{-p}w^{p-1}dw .
$$
Indeed $Y^{p-1}=(1+w^6)^{3k}$. At $w=0,Y=1$, the factor $Y^{-p}$ is $1+O(w^{6p})$. It follows that $B$ agrees with the required part of $V_0$ through degree $2k$ in $w^6$. In particular $B=1+O(w^6)$ there. Put
$$
 J(B)=\sum_{i=1}^k\frac{(-1)^{i-1}}i(B-1)^i,\qquad
       e_+=(1+Y^p)/2 .
$$
These are global rational functions. Pull them back to the fiber product of the genus-two curve with $V_E:E'\to E_1$. This fiber product is connected since the two cover degrees $2,p$ are coprime and the second is geometrically Galois. Write
$$
 C_*=\frac{P(w^6)}{Y}\left(\frac{c\tau^p\psi}{w}\right)^d,\qquad
 \Xi=e_+ C_*\left(Bw^{-2r}-H J(B)w^{-r}\right)\frac{dw}{w}.        \tag{7}
$$
At $(O',Y=1)$ the residue of (7) is exactly $y_p$ by (1), (5) and (6). The factor $e_+$ equals $1+O(w^{6p})$ there. Over $(O',Y=-1)$ it vanishes to order at least $6p$; $B,J(B),C_*$ are regular there. At all other points above $w=0$, $\psi$ has a simple zero, so $(c\tau^p\psi)/w$ has order $p$. They have zero residue as well.

There are no poles above the points at infinity of the genus-two curve. There $w$ has a simple pole, $Y$ has a pole of order three, $\tau=-x/y$ a zero of order two, and $\psi$ is regular. The function $P(w^6)$ has pole order at most $84$; its pole and the possible order $3p$ of $e_+$ are absorbed by $(\tau^p/w)^d$. The function $B$ is regular there by (6). At finite points with $wY\ne0$ all factors are regular. The remaining possible poles therefore lie only above the six points $Y=0,\ w^6=-1$. Rotation of $w$ by $\mu_6$ with $Y$ fixed permutes them transitively. The differential (7) is invariant, using the lifted action on $E'$ and the scalar action on the normalized $\psi$ (of weight $1-p$). After taking the whole trace to the genus-two curve the six residues are equal. For any one of the six geometric points $W$, the residue theorem gives
$$
                      y_p=-6\,\operatorname{res}_{W}
                                  \operatorname{Tr}_{V_E}\Xi.        \tag{8}
$$
The trace in (8) is the trace after the separable base change. All its factors except $\psi^d$ come from the genus-two base. Thus it is given by replacing $\psi^d$ by $\operatorname{Tr}_{V_E}(\psi^d)$. This last function is a polynomial in $x^3$ of exact degree $15(p-1)$: its only pole is $O$, at which just the $O'$ summand has a pole of order $90(p-1)$, and it is $\mu_6$-invariant. This preserves the contributions of all $p$ sheets at the marked point. The location of the residue is fixed even though the degree of this polynomial grows.

For a local simplification at the six points one may use $Z_*-\xi(w/Y)^p$ in place of $Z_*$, replacing $B$ accordingly. The scalar that removes the highest $Y^{-p}$ pole is
$$
                      \xi=\frac H6\sum_{i=1}^{3k}i^{-1}.
$$
At $w^6=-1$ the numerator of $B Y^p$ is $(-1)^kH(H_k-H_{2k})/6$, with $H_j=\sum_{i=1}^j1/i$. This follows by taking the finite part of $(3k)!/\prod_{j=0}^{3k}(X+j)$ at $X=-k$. Pairing odd denominators below $2k$ with their even complements modulo $p=6k+1$ gives $H_k-H_{2k}=H_{3k}$. Since $w^{p-1}=(-1)^k$ at each mark, the stated replacement removes the leading term. At $w=0,Y=1$ it changes $B$ first by $-\xi w^r$. Its change in the first residue of (1) is $-\xi C_k=0$ and the logarithmic change at degree $k$ is killed by $C_0=0$. Thus (8) holds with this choice too.

## The full Cartier image of the local logarithmic obstruction

Consider the global rational differential $\Lambda=C_*dw/w^p$ on the fiber product. Its residue at $(O',Y=1)$ is $C_k=0$. Its full Cartier image is nonzero. To prove this, use the good CM lift of $E_1$ at the chosen split place. Take the generator $\pi$ of the connected CM prime inducing relative Frobenius on reduction, so $[\bar\pi]$ induces the dual isogeny. Use $L_d=\mathcal O(d[O])$ with its symmetric rigidification. Both pullbacks have the common line $L_d^p$. Form
$$
 A_\pi=\operatorname{Tr}_{[\pi]}\,[\bar\pi]^*,\qquad
 A_{\bar\pi}=\operatorname{Tr}_{[\bar\pi]}\,[\pi]^*
                 \quad\text{on }H^0(E_1,L_d).
$$
The rational-section conventions in the pullbacks use the division function to the $d$th power. These are the rigidified line identifications. In characteristic zero
$$
                       A_\pi A_{\bar\pi}=p\,\mathrm{Id}.              \tag{9}
$$
After pullback by $[\pi]$ the expression is the double sum of translations $T_aT_b[\pi]^*s$ with $a\in E[\pi]$, $b\in E[\bar\pi]$ in $L_d^p$. The descent lift of $a$ fixes $[\pi]^*s$. Commuting the lifts gives the commutator pairing on the two complementary cyclic groups of order $p$. It is perfect since $p\nmid d$. Thus the sum on $a$ kills each $b\ne0$ and gives $p[\pi]^*s$ for $b=0$, proving (9). The two line identifications here are the same in composing the traces and in commuting the lifts; the unique symmetric rigidifications fix their common scale.

The operator $A_\pi/\pi$ is integral. Under the invariant differentials its trace is the finite-flat trace on relative dualizing differentials, since $[\pi]^*\omega=\pi\omega$; the assertion also holds for the line twist by the projection formula. $A_{\bar\pi}$ is integral as an ordinary section trace. Hence the composite after division by $\pi$ is the unit $\bar\pi$ times the identity. The reduction of $A_\pi/\pi$ is an isomorphism, and its connected trace on differentials is Frobenius trace, or Cartier in the perfect residue-field convention.

More explicitly,
$$
       \Lambda=c^d\left(\frac{\tau^d}{w}\right)^p
              \psi^d\,V_E^*\big(P_{225}(x^3)\omega\big).            \tag{10}
$$
On the base-change curve the absolute Cartier commutes with separable differential pullback. The Cartier image of the last factors in (10), regarded with the line $L_d$, is the image of the nonzero section $P_{225}(x^3)$ under the just established isomorphism, up to the nonzero constant from the normalization of $\psi$ and the two invariant differentials. The extra factor lifts out of Cartier as $c^{d/p}\tau^d/w$. Thus $\operatorname{Cart}(\Lambda)\ne0$. A global primitive of $\Lambda$ itself does not exist on this cover.

There is an exact compensated version that gives a genuine $d\log$ calculation of $l_k$. Use $w$ as a separating variable in the function field of the fiber product over the perfect residue field. Write uniquely
$$
    \Lambda=\sum_{j=0}^{p-1} a_j^p w^j\,dw,\quad
    R=\sum_{j=0}^{p-2}a_j^p\,w^{j+1}/(j+1),\quad
    \Lambda=dR+a_{p-1}^p w^{p-1}dw .
$$
Here $a_{p-1}dw=\operatorname{Cart}(\Lambda)$ is the actual nonzero correction of (10). At the positive marked origin the exponents of $\Lambda$ are $6i-p$ in the critical window. The $-1$ coefficient is zero and there are no earlier terms with exponent $-1\bmod p$. It follows that the correction term is regular there. The chosen $R$ has pole order at most $p-1$ there: its local expansion integrates each unblocked exponent separately without adding any exponent divisible by $p$. The polynomial $J(B)$ agrees with the logarithmic primitive to the required order, since $(B-1)^k$ has order at least $p-1$. Multiplying its differential by $R$ therefore has the same residue as multiplying $dB/B$ by $R$: explicitly $dJ(B)-dB/B$ has order at least $(p-1)+5$. Integration by parts in the local parameter gives the exact equality
$$
                  l_k=-\operatorname{res}_{(O',Y=1)} R\,dB/B.
                                                                        \tag{11}
$$
A global residue evaluation with (11) must include zeros and poles of $B$ as well as poles of $R$. In contrast (8) keeps a polynomial $J(B)$ and locates the whole native test at one complete trace above a nonzero two-torsion mark. Neither the nonzero Cartier image nor the leading pole of its division trace determines this remaining residue as $p$ varies. Nonvanishing for infinitely many primes remains open.


## 补证：The complete second Cartier image of the native ordinary residue

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-complete-second-cartier-image-on-the-rational-quotient-of-the-native-ordinary-residue.md)。以下保留全部证明正文。

# The complete second Cartier image on the rational quotient of the native ordinary residue

Let $p=6k+1$ be a sufficiently large good ordinary prime for the coefficient-$225$ curve, and retain all the old factors of its spherical unary section on $E_1$. Write $r=p-1$, $d=90$, $H=d_k$ and $t=w^6$. We use the ordinary residue $y_p$ of [the two Taylor coefficients, (1)–(3)](../notes/2026-12-10-two-ordinary-taylor-coefficients-of-the-native-unary-section-and-a-test-with-denominators-prime-to-the-study-prime.md). We compute the entire Cartier image after two iterations on the rational quotient of [the étale-cover calculation, (6)–(8)](../notes/2026-12-10-the-etale-cover-for-the-native-sigma-germ-and-one-marked-residue-for-the-ordinary-test.md).

Use the coordinate $Y$ on $\mathbf P^1$, so $t=Y^2-1$. Define
$$
 Q_p(t)=\sum_{\substack{0\le i\le3k\\i\ne k}}
             \binom{3k}{i}\frac{t^i}{6i+1},\qquad
 B=Y^{-p}Q_p(t),\qquad J(B)=\sum_{i=1}^k(-1)^{i-1}\frac{(B-1)^i}{i}.
$$
Let $\psi$ denote the original rational Verschiebung division function with divisor $\ker V_E-p[O']$ and let $c$ be its leading normalization from the étale-cover calculation. Define $T_p(X)=\operatorname{Tr}_{V_E}(\psi^{90})$, where $X=x^3$, and
$$
                 T_p^*(t)=c^{90}t^{15r}T_p(1/t).
$$
This is a polynomial by the exact degree $15r$ of $T_p$. The polynomial $P(t)=t^{15}P_{225}(1/t)$ is the fixed original rank-two polynomial of degree fourteen. Consider the following rational differential on the projective line:
$$
 \eta_p=\frac{(1+Y^p)P(t)T_p^*(t)}{6tY^{90p}}
               \left\{B\,t^{-2k}-H J(B)\,t^{-k}\right\}\,dY .       \tag{1}
$$
Write $\mathcal C_p$ for absolute Cartier. Then, over $\mathbf F_p$,
$$
                \mathcal C_p^2\eta_p
                        =\frac{y_p}{6}\,d\log\frac{Y-1}{Y}.         \tag{2}
$$
In particular $y_p=0$ is equivalent to the vanishing of this whole second Cartier image.

Indeed $\eta_p$ pulls back to the trace of the differential (7) in the étale-cover calculation. Substitute $\tau=w/Y$, $dw/w=Y\,dY/(3t)$, and $\operatorname{Tr}_{V_E}(\psi^{90})=T_p(1/t)$ there. All powers of $w$ have disappeared since $w^{90r}=t^{15r}$ and $w^r=t^k$. This is the quotient by the six rotations of the genus-two curve $Y^2=1+w^6$. The quotient is ramified of index six at $w=0,Y=1$. Thus $\operatorname{res}_{Y=1}\eta_p=y_p/6$. At each point with $Y=0$ the quotient is unramified, giving $\operatorname{res}_{Y=0}\eta_p=-y_p/6$ also directly from the single-mark formula.

There are no other poles. At $Y=-1$ the numerator factor $(1+Y)^p$ kills the possible pole in $t$; at $Y=1$ its order is at most $2k+1$. At infinity $Q_p(t)/Y^p$ is regular, and the bound on $\deg T_p^*$, together with the denominator $Y^{90p}$, makes the differential regular even after multiplication by $1+Y^p$. More explicitly $\deg_Y(P T_p^*)\le28+30r$, and this bound is sufficient. At $Y=0$ the pole order is at most $(90+k)p$, which is strictly less than $p^2$ for $p>110$. Under Cartier a polar term survives only when its exponent on the local parameter is $-1\bmod p$. After two applications a pole of order at most $p^2$ can leave at most a simple pole. Cartier preserves residues up to inverse Frobenius, which acts trivially on $y_p\in\mathbf F_p$. The indicated two residues determine the result because the projective line has no holomorphic differentials. This proves (2).

## A smaller representative from the fixed sigma germ

The genuinely traced polynomial in (1) can also be removed from the computation of this entire second image. Work in the original $w$ chart and let
$$
                 A_{p}(t)=\sum_{i=0}^{2k}[t^i]L(t)^{90}\,t^i
                                   \pmod p,\qquad L(t)=\sigma(z)/w.
$$
The coefficients needed for this truncation are integral at $p$ by the differential equation in the two-weight calculation. They come from one rational characteristic-zero power series. Then
$$
 \eta_p^{\,\mathrm{short}}=
       \frac{(1+Y^p)P(t)A_{p}(t)}{6tY^{2p}}
           \left\{B\,t^{-2k}-H J(B)\,t^{-k}\right\}\,dY,\qquad
 \mathcal C_p^2\eta_p^{\,\mathrm{short}}=\mathcal C_p^2\eta_p .
                                                                    \tag{3}
$$
For the residue at $Y=1$, $\operatorname{Tr}_{V_E} C_*=P(t)T_p^*(t)/Y^{90p+1}$ has the same coefficients as $P(t)L(t)^{90}/Y$ through degree $2k$. On the distinguished sheet this is the normalized sigma comparison. On the other sheets the factor $(c\tau^p\psi/w)^{90}$ has order $90p$ in $w$, beyond these coefficients. Also $Y^{90p}\equiv Y^{2p}\equiv1\bmod t^p$ at $Y=1$, so the replacement in (3) preserves the residue. At $Y=-1$ the same cutoff applies, and at zero the pole order is now at most $(2+k)p$. At infinity the polynomial $P A_p$ has degree at most $14+2k$ in $t$. The worse of the two terms has $t^{-k-1}$, with $B,J(B)$ both bounded and $(1+Y^p)/Y^{2p}$ of order $p$ at infinity. Including $dY$, the resulting order is at least $p-26-2k-2$, positive at all the primes in question. The residue theorem and the same Cartier argument now give (3). In particular the denominators of the fixed sigma coefficients above $2k$ are irrelevant to (3).

Both (2) and (3) concern a Cartier calculation on the full rational quotient. The input differentials still depend on $p$ through the ordinary primitive $Q_p$, the polynomial $J$ and either the Verschiebung trace or the truncation of the actual sigma germ. Vanishing of (2) at a collection of primes therefore does not on its own assert vanishing of the $p$-curvature of a fixed connection on a characteristic-zero variety. Its nonzero value is sufficient for finiteness of the usual primary group at the prime in question, by the two-weight criterion.


## 补证：The genuine divided CM Frobenius behind the native ordinary primitive

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-divided-cm-frobenius-of-the-fixed-square-root-coordinate-in-the-ordinary-residue.md)。以下保留全部证明正文。

# The divided CM Frobenius of the fixed square-root coordinate in the ordinary residue

Let $p=6k+1>5$ be a good split prime. The fixed oscillator curve here is $E_1:y^2=x^3+1$, with $w=x^{-1/2}=z+\cdots$ at its origin and $\omega=dz=dw/Y$ on $Y^2=1+w^6$, $Y(0)=1$. Write $t=w^6$, $d_i=\binom{-1/2}{i}$ and $H=\bar d_k\in\mathbf F_p^\times$. The original coefficient-$225$ residue in [the rational quotient, (1)–(3)](../notes/2026-12-10-the-complete-second-cartier-image-on-the-rational-quotient-of-the-native-ordinary-residue.md) uses
$$
 Q_p(t)=\sum_{\substack{0\le j\le3k\\j\ne k}}\binom{3k}{j}\frac{t^j}{6j+1},
 \qquad B=Y^{-p}Q_p(t).
$$
There is an exact description of this **whole polynomial** by the canonical CM Frobenius on $E_1$. Choose the CM generator $\pi$ inducing the $p$-power Frobenius on the reduction of $E_1$ in the marked ordinary place; $\pi\bar\pi=p$. The generator belongs to this coordinate curve. The usual primary group tested by the residue still belongs to $E_{225}$.

On the generic point of the good reduction of the double cover, take the lift $w_\pi$ modulo $\pi^2$ satisfying $w_\pi^2=x([\pi]P)^{-1}$ and $w_\pi\equiv w^p\bmod\pi$. This is unique there by étaleness of extracting this unit square root. Its divided difference is a rational function in characteristic $p$. We prove
$$
 \frac{w_\pi-w^p}{\pi}\ \bmod\pi
      =wQ_p(w^6)+\kappa_p w^p,\qquad
       \kappa_p=\frac{d_k-\bar\pi}{p}\bmod\pi .                     \tag{1}
$$
In the definition of $\kappa_p$, $d_k$ is the original rational binomial coefficient, before reduction. In particular $B$ in the native test is $Y^{-p}/w$ times the divided CM Frobenius after subtracting the one displayed term.

## Global degree and the differential

Work over the valuation ring of the marked split completion. The isogeny $[\pi]$ on the good elliptic model induces a degree-$p$ morphism on its quotient by $[-1]$, the projective line with coordinate $x$. Choose integral homogeneous degree-$p$ polynomials representing this morphism, whose resultant is a unit; this follows from the morphism on the good projective line and its degree-$p$ special fiber. After dehomogenizing they give $x([\pi]P)=A(x)/D(x)$. The reduced map is $x\mapsto x^p$, so after constant scaling $\bar A=x^p$ and $\bar D=1$. One may normalize $D(0)=1$. The poles at finite $x$ in characteristic zero are exactly the nonzero kernel pairs modulo sign, each with multiplicity two, and $x=0$ is not among them since it corresponds to nonzero three-torsion. Therefore $D=S(x)^2$, where $\deg S=(p-1)/2$, $S(0)=1$. The set of pairs is Galois invariant, so the polynomial with this normalization belongs to the base field. It is integral by multiplicativity of Gauss valuation applied to its square. Its reduction is identically one. It follows that
$$
 \Delta x=\frac{x([\pi]P)-x^p}{\pi}\bmod\pi
       =\overline{\frac{A-x^p}{\pi}}
                -2x^p\overline{\frac{S-1}{\pi}}
$$
is a polynomial of degree at most $(3p-1)/2$. Its constant term is zero: the two points with $x=0$ are permuted by $[\pi]$ and the scalar reduction has the same property. Linearizing the inverse square root on the double cover gives
$$
              \Delta w=\frac{w_\pi-w^p}{\pi}\bmod\pi
                         =-\tfrac12 w^{3p}\Delta x .
$$
Consequently $\Delta w\in\mathbf F_p[w]$, with exponents between $1$ and $3p-2$. It has rotation weight one: $[\pi]$ commutes with each sixth-root rotation, and $p\equiv1\bmod6$.

The identity $[\pi]^*\omega=\pi\omega$ gives $dw_\pi/\pi=(Y_\pi/Y)dw$, where $Y_\pi$ reduces to $Y^p$. Hence
$$
         d\Delta w=\big(Y^{p-1}-\overline{\bar\pi}\,w^{p-1}\big)\,dw
                   =\big((1+w^6)^{3k}-H w^{p-1}\big)\,dw .
$$
Here $\overline{\bar\pi}=H$: the Verschiebung on the invariant differential is the ordinary Hasse invariant, which is $d_k$ for this Néron frame. It also follows by taking the $w^{p-1}$ coefficient in this polynomial derivative. The right side is precisely $d(wQ_p(w^6))$. A polynomial of degree at most $3p-2$ that has derivative zero and rotation weight one must be a scalar multiple of $w^p$, since its only other possible exponents divisible by $p$ have the wrong rotation weight. This already determines the difference in (1) up to the one scalar.

## The coefficient at the missing degree

Use the origin branch of the characteristic-zero formal map; it reduces to the same $w^p$ and has $z(w_\pi)=\pi z(w)$, where $z(w)=\sum_{i\ge0}d_iw^{6i+1}/(6i+1)$. The coefficients of $z$ and its inverse below degree $p$ are integral, from invertibility of its linear term. Their degree-$p$ coefficients have valuation at least $-1$. In $w_\pi=z^{-1}(\pi z(w))$, only the linear term of the inverse contributes to the degree-$p$ coefficient modulo $\pi^2$. In a higher power $(\pi z)^j$, $2\le j<p$, the coefficient of degree $p$ cannot use the nonintegral degree-$p$ coefficient of $z$ since each remaining factor has positive degree. The term $j=p$ is divisible by $\pi^{p-1}$ even after the possible inverse-series denominator. Therefore
$$
               [w^p]w_\pi\equiv \pi d_k/p \pmod{\pi^2}.
$$
This comparison uses the formal coordinate of the actual good morphism at $O$. Its reduction is the Frobenius on the formal disk. It agrees with the generic inverse-square-root calculation on the punctured disk, where the sign is determined by $w_\pi\equiv w^p$. Subtracting $1$ from the last displayed coefficient and dividing by $\pi$ gives the stated integral $\kappa_p$, proving (1).

This identifies the ordinary primitive in the native trace as a canonical divided operation on fixed elliptic coordinates, including the constant needed to impose the missing angular coefficient. It does not remove the second, logarithmic operation in that trace, or prove nonvanishing of its complete residue at infinitely many primes.


## 补证：Both canonical Frobenius coordinates and the complete two-pole Cartier residue

完整补证原稿见 [来源笔记](../notes/2026-12-10-both-coordinates-of-the-canonical-cm-frobenius-and-the-native-ordinary-residue.md)。以下保留全部证明正文。

# Both coordinates of the canonical CM Frobenius and the native ordinary residue

Take the fixed oscillator curve $E_1:y^2=x^3+1$, its Néron differential $dz=dx/(2y)$ and the germ $w=x^{-1/2}=z+\cdots$. Put $t=w^6=x^{-3}$, $Y^2=1+t$ and $Y(0)=1$, so $dz=dw/Y$. For a good ordinary $p=6k+1$ choose the CM generator $\pi$ inducing the actual $p$-power Frobenius on $E_1$ at the marked split place. In its valuation ring $R$ we have $\pi\bar\pi=p$. Set $d_i=\binom{-1/2}{i}$, $H=d_k\bmod p$, and let $q_p(2)=(2^{p-1}-1)/p$. We retain the degree-fourteen polynomial $P(t)=t^{15}P_{225}(1/t)$ of the native coefficient-$225$ section, including $P(0)=0$. Define
$$
 Q(t)=\sum_{\substack{0\le i\le 3k\\ i\ne k}}
             \binom{3k}{i}\frac{t^i}{6i+1}\quad\text{in }\mathbf F_p[t].
$$
The [divided Frobenius formula](../notes/2026-12-10-the-divided-cm-frobenius-of-the-fixed-square-root-coordinate-in-the-ordinary-residue.md) gives, with the actual formal branch and $w_\pi\equiv w^p\bmod\pi$,
$$
 \Delta w=\frac{w_\pi-w^p}{\pi}\bmod\pi
       =wQ(t)+\kappa w^p,\qquad
 \kappa=(d_k-\bar\pi)/p\bmod\pi,\qquad \bar\pi\bmod\pi=H.            \tag{1}
$$
The conjugate generator throughout (1) is for $E_1$. The ordinary residue $y_p$ whose nonzero values test the usual primary group belongs to $E_{225}$.

## The complete reciprocal numerator

Let $\sigma'(0)=1$ be the equianharmonic sigma function and define
$$
 \psi_\pi(x)=\frac{\sigma(\pi z)}{\sigma(z)^p},\qquad
 A_\pi(x)=x([\pi]P_E)\psi_\pi(x)^2,\qquad F_\pi(t)=x^{-p}A_\pi(x),
                                                                    \tag{2}
$$
where $P_E$ denotes the elliptic argument. The divisor of $\psi_\pi$ is $\ker[\pi]-p[O]$; its leading term at the origin is $\pi w^{1-p}$. For rationality, the sigma exponential multipliers cancel by CM and the vanishing of the weight-two correction. Translation signs cancel because $\pi$ acts invertibly on $E[2]$ and $p$ is odd. The divisor and the indicated leading term give descent to $K=\mathbf Q(\sqrt{-3})$. The function is even, regular off $O$, hence a polynomial in $x$ of degree $(p-1)/2$ with leading coefficient $\pi$. Equivalently this is the normalized division polynomial construction of [the fixed-shell division-norm calculation](../notes/2026-12-09-a-fixed-hamilton-shell-whose-isogeny-norm-gives-the-original-robert-function-on-the-curve-with-coefficient-225.md).

The numerator $A_\pi$ is monic of degree $p$, by the tangent of $[\pi]$. The good $x$-line isogeny lifts the degree-$p$ special-fiber map $x\mapsto x^p$, so its integral coprime-set presentation has unit resultant and unit leading numerator coefficient. After making the numerator monic this presentation is exactly $(A_\pi,\psi_\pi^2)$: both present the same map with coprime numerator and denominator and the same monic numerator convention. Thus $\bar A_\pi=x^p$, $\overline{\psi_\pi^2}=1$, and $\psi_\pi$ itself is integral by the multiplicative Gauss norm. Rotation by $\mu_6$ makes the exponents of $A_\pi$ congruent to $p$ modulo three. Consequently $F_\pi(t)\in 1+tR[t]$ has degree at most $2k$, and $F_\pi\equiv1\bmod\pi$. Here $\pi$ and $p$ generate the same ideal of $R$.

Let $L(t)=\sigma(z)/w$. Its logarithm and $L$ have integral coefficients through degree $2k$. For example, use $6t(\log L)'=(1+t)^{-1/2}(w\zeta(z))-1$ and
$$
      w\zeta(z)=-\sum_{i\ge0}\frac{d_i t^i}{6i-1}.
$$
For $1\le i\le2k$ none of $6i-1$, $6i$ and $i!$ is divisible by $p$. From (2) one has exactly
$$
                  F_\pi(t)=\frac{L(w_\pi^6)^2}{L(t)^{2p}}.           \tag{3}
$$
Through $w$-degree $2p-2$, every positive term of $L(w_\pi^6)$ is zero modulo $p^2$. Only the coefficients of $L$ through $2k$ occur. Each positive power $w_\pi^{6i}$ contributing in this range uses at most one factor of degree at least $p$. Every remaining factor has coefficient divisible by $\pi$, since $w_\pi$ is an integral formal coordinate map with reduction $w^p$. There are at least five such remaining factors. Thus (3) may be compared modulo $p^2$ through this entire range independently of the denominators of higher sigma coefficients. Expanding $L^{-2p}=\exp(-2p\log L)$ in these degrees gives a complete polynomial identity
$$
 N_\pi(t):=\frac{1-F_\pi(t)}{2p}\bmod p
        =\sum_{i=1}^{2k}[t^i]\log L(t)\,t^i\pmod p.                  \tag{4}
$$
In particular the finite part of the actual native sigma factor comes from the reciprocal numerator of the same homomorphism as (1). The denominator in (4) is $2p$, including its unit $\bar\pi$ relative to $2\pi$.

## The constant at the rational three-torsion point

The formal square root of $F_\pi$ with constant one satisfies $w_\pi/w^p=\psi_\pi/\sqrt{F_\pi}$. This follows either from (2) and the leading coefficient $\pi$ of $\psi_\pi$, or directly from its sigma expression. Squaring and comparing to first order at the generic point gives
$$
 \frac{\psi_\pi(x)^2-1}{2\pi}\bmod\pi
       =t^{-k}Q(t)+\kappa-HN_\pi(t).                               \tag{5}
$$
The left side is a polynomial in $x^3=t^{-1}$, since $\psi_\pi$ has rotation weight $1-p$. Its positive $t$ coefficients vanish. Equation (5) therefore gives every nonconstant coefficient in (4) directly:
$$
 [t^i]N_\pi(t)=\frac{\binom{3k}{k+i}}{6iH},
                  \qquad 1\le i\le2k.                               \tag{6}
$$
One check on (6) is the characteristic-zero Euler transformation
$$
 (1+t)^{-1/2}w\zeta(z)
 ={}_2F_1(1,1/3;5/6;-t).
$$
Indeed the ratio $\binom{3k}{k+i}/\binom{3k}{k}$ reduces to $(-1)^i(1/3)_i/(5/6)_i$ in this range. The recurrence in (6) is for the coefficients of the actual sigma logarithm, not an auxiliary hypergeometric solution chosen modulo $p$.

At $A=(0,1)\in E_1[3](\mathbf Q)$ we have $[\pi]A=A$. Its reduction is rational, Frobenius fixes it, and specialization is injective on three-torsion. Let $s=\psi_\pi(0)$. The exact multiplication identity for the normalized division functions is
$$
 \psi_\pi(2A)\psi_2(A)^p=\psi_2([\pi]A)\psi_\pi(A)^4.
$$
Here $2A=-A$, $\psi_\pi$ is even, and $\psi_2=-2y$ for the given additive parameter. It follows that $s^3=2^{p-1}$. Since $s^2\equiv1\bmod p$, this implies $s^2\equiv1+\tfrac23p q_p(2)\bmod p^2$. Taking the constant coefficient in (5) now identifies the previously omitted term:
$$
 \boxed{\ \kappa=\frac H3q_p(2)\ ,\qquad
         d_k\equiv\bar\pi\big(1+\tfrac p3 q_p(2)\big)\pmod{p^2}.\ }  \tag{7}
$$
The normalization of $s$ matters here. A twist or a generator inducing Frobenius followed by a rotation would require its own calculation on $A$.

In the [single-mark residue calculation](../notes/2026-12-10-the-etale-cover-for-the-native-sigma-germ-and-one-marked-residue-for-the-ordinary-test.md) one may remove the leading polar term of $B=Y^{-p}Q(t)$ at the six points $Y=0$ by subtracting $\xi w^{p-1}/Y^p$, where $\xi=(H/6)\sum_{i=1}^{3k}1/i$. For $3k=(p-1)/2$ the elementary binomial identity $2q_p(2)\equiv\sum_{i=1}^{p-1}(-1)^{i-1}/i\equiv-\sum_{i=1}^{3k}1/i\bmod p$ gives $\xi=-\kappa$. Consequently the primitive with its leading pole removed is precisely $Y^{-p}\Delta w/w$. In the residue the replacement preserves the answer because $C_k=0\bmod p$ and $C_0=0$ for the native section.

## One rational differential with the two poles fixed

Use the integral Witt addition polynomial and the finite exponential
$$
 W_p(Z)=\frac{Z^p-(Z-1)^p-1}{p},\qquad
 E_p(X)=\sum_{i=0}^{p-1}\frac{X^i}{i!}\pmod p .
$$
Around $Z=1$ the reduction of $W_p$ is $\sum_{i=1}^{p-1}(-1)^{i-1}(Z-1)^i/i$. On the fixed projective $t$-line set
$$
 \Psi_p=P(t)(1+t)^{3k}E_p(90N_\pi(t))
      \left(Q(t)t^{-2k-1}-H W_p(Q(t))t^{-k-1}\right)\,dt .         \tag{8}
$$
The original two-weight test is
$$
 y_p=[t^{2k}]C V_0-H[t^k]C\log V_0,\qquad
 C=P(t)L(t)^{90}(1+t)^{-1/2},\quad
 V_0=\sum_{i\ge0}\frac{d_i}{6i+1}t^i-\frac{d_k}{p}t^k .
$$
Through degree $2k$, the reduction of $V_0$ is $Q$ and the reduction of $(1+t)^{-1/2}$ is $(1+t)^{3k}$. Equations (4) and (6) give $E_p(90N_\pi)\equiv L^{90}\bmod(p,t^{2k+1})$. These facts prove $\operatorname{res}_0\Psi_p=y_p$, with the original $P$ and both terms of the test. One can also use $Q+\kappa t^k$ in both occurrences in (8): the two changes in the residue vanish by $C_k=C_0=0\bmod p$.

The only possible poles of (8) are at $0,\infty$. At zero the order is at most $2k+1$. At infinity a bound for the order is $16+3k+2k(p-1)+3k(p-1)$, strictly below $p^2$ for $p>110$. Thus two absolute Cartier operators leave at most a simple pole at each point. Residues lie in $\mathbf F_p$ and Cartier preserves them. Since the projective line has no holomorphic differentials,
$$
                 \mathcal C_p^2(\Psi_p)=y_p\,dt/t.                  \tag{9}
$$
This realizes both coefficients entering the native second Cartier image by the canonical Frobenius of one fixed CM curve and universal polynomial operations. The coordinate curve for (2)–(7) is $E_1$; (8) retains the specified $E_{225}$ section. The characteristic-$p$ input differential still varies with $p$, and (9) gives no lower bound for the number of primes at which the primary group is finite.
