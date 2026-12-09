# R1497 — 固定Hamilton壳通过真实同源范数恢复原Robert系统

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-a-fixed-hamilton-shell-whose-isogeny-norm-gives-the-original-robert-function-on-the-curve-with-coefficient-225.md)。以下保留全部证明正文。

# A fixed Hamilton shell whose isogeny norm gives the original Robert function on the curve with coefficient 225

Let $K=\mathbf Q(\delta)$ with $\delta^2=-3$ and let $E:y^2=x^3+225$, with CM acting on $dx/(2y)$ by the marked embedding. Use the full primitive Hamilton shells, the actual integer old weight $W(q)$ of the $\pi_{300}$ vector for the ordered pair $(E_{225},E_{400})$, and all 24 generators per right ideal. In the notation $q=x+by$, $b^2=-2$, put $X=\delta x$, $Y=\delta y$. These belong to $\mathcal O_K$ and $NX+2NY=3N$ on $\mathcal P_N$. Here $N$ alone is the shell index and $Na$ on a CM element or ideal is its quadratic norm. The zero weights, including both axes, are omitted. The tangent value and the original function on the first elliptic coordinate are
$$
 V_N=\prod_{q\in\mathcal P_N}(X/Y)^{W(q)},\qquad
 R_N(Z)=\prod_q\left(\frac{g([X]Z)}{g([Y]Z)}\right)^{W(q)},\qquad
 g=-x_E/y_E,\qquad R_N(O)=V_N .
$$
See [the original division-norm formula](../notes/2026-12-09-the-hamilton-shell-as-a-division-norm-on-the-original-curve-and-its-positive-weight-harmonic-coefficients.md). For $a\ne0$ in $\mathcal O_K$, $\mathcal N_a$ is the function-field norm along $[a]$, so $(\mathcal N_a h)(P)=\prod_{[a]Z=P}h(Z)$ wherever all the evaluations are defined.

Choose one sample from [the private-prime theorem](../notes/2026-12-08-a-private-split-prime-in-the-principal-hamilton-product-on-every-prescribed-progression-of-even-depths.md). It gives $N$ prime to 30 and a split prime $3N/2<s<3N$ with a marked generator $\lambda$ of a prime $\mathfrak l$ above $s$ for which $d=v_{\mathfrak l}V_N=18D_*\ne0$. For every nonzero weight one has $\mathfrak l\nmid Y$ since $0<NY<3N/2$. If $\mathfrak l\mid X$, then $NX=s$ since $0<NX<3N<2s$. Thus $X$ is a unit multiple of $\lambda$ and
$$
          \sum_{q:\,\mathfrak l\mid X} W(q)=d.                         \tag{1}
$$
Choose $s$ outside the old bad primes and the conductor of the CM character of $E$. We impose no full-old-ray condition on $\lambda$. Both this prime and this shell remain fixed as the study prime varies.

Write $\vartheta_{\mathfrak l}={}_{\mathfrak l}\theta_E$ for Kato's normalized CM function with divisor $s[O]-E[\mathfrak l]$, where a kernel in a divisor denotes the sum of all its points. There is an equality of rational functions over $K$ on the original curve:
$$
 \frac{\mathcal N_\lambda R_N}{R_N}=
 \left(\frac{[\delta]^*\vartheta_{\mathfrak l}\cdot\vartheta_{\mathfrak l}}
                   {[2]^*\vartheta_{\mathfrak l}}\right)^d .           \tag{2}
$$
In particular this fixed function recovers the entire $\mathfrak l$-smoothed Robert system for $T_pE$, with coefficient $-d$, after the two displayed old pullbacks are projected at the primitive character. Formula (2) includes the pullbacks before projection.

## The two degree-three divisors on the native axis

Let $\sigma$ be the Weierstrass sigma function normalized by $\sigma'(0)=1$ for the period lattice of the fixed differential. For nonzero $a\in\mathcal O_K$ set
$$
         \psi_a(z)=\frac{\sigma(az)}{\sigma(z)^{Na}} .
$$
This gives a rational function over $K$ with divisor $E[a]-Na[O]$ and leading term $a z^{1-Na}$. Indeed the quasi-period map satisfies $\eta(aL)a=Na\,\eta(L)$ for each period $L$, by its real linearity and its conjugate action under the cubic automorphism of the hexagonal lattice. The linear and constant exponential multipliers in the quotient cancel. The sigma translation sign is $+1$ on twice the lattice and $-1$ on its three other classes. Since 2 is inert, either $a$ permutes the three nonzero classes and $Na$ is odd, or $a$ kills all four and $4\mid Na$. The residual signs thus cancel as well. The divisor and the prescribed leading coefficient in the marked parameter are both defined over $K$, giving descent.

Conjugation by $b$ on the shell takes $(X,Y)$ to $(-\bar X,-\bar Y)$, changes the sign of $W$, and preserves both norms. Thus $\sum_q W(q)(NX-NY)=0$. It follows that
$$
 \Psi_N=\prod_q(\psi_X/\psi_Y)^{W(q)}
       =\prod_q\left(\frac{\sigma(Xz)}{\sigma(Yz)}\right)^{W(q)},
 \quad
 D_N=\operatorname{div}\Psi_N=\sum_q W(q)(E[X]-E[Y]),
 \quad \Psi_N(O)=V_N.                                                \tag{3}
$$
The coefficient of $[O]$ in $D_N$ is zero. The equality $\sigma(uz)=u\sigma(z)$ for $u\in\mu_6$ makes $\Psi_N$ invariant under $[u]$ on the curve. With the signs of the original division norm, $g(z)=(2/\delta)\sigma(\delta z)\sigma(z)/\sigma(2z)$. Consequently
$$
                     R_N=[\delta]^*\Psi_N\cdot\Psi_N/[2]^*\Psi_N.     \tag{4}
$$
The three zeros of $g$ contribute $[\delta]^*\Psi_N$. Its three poles contribute $[2]^*\Psi_N/\Psi_N$ in the denominator. These two rational functions have tangent values $V_N$ and $1$. For an inert $p>5$ dividing a shell index, $[2]$ and $[\delta]$ permute each complete primitive $p$-division layer. The sum of relative logarithms from $O$ to that layer for the pole factor is zero, and the zero factor gives the entire sum for $R_N$. The evaluations are defined because primitivity and the norm equation make both coordinates units at $p$.

For any rational $r>1$ prime to $6\prod_q NX\,NY$ one has
$$
                              \mathcal N_r\Psi_N=\Psi_N .             \tag{5}
$$
Indeed $[r]$ permutes every kernel in (3), so $\mathcal N_r\Psi_N/\Psi_N$ is a constant. Norm commutes with each of the coprime pullbacks $[\delta]^*,[2]^*$ by the bijection on the $r$-division fibers. Thus $\mathcal N_rR_N/R_N$ equals the same constant, with exponent $1+1-1=1$. The original division-norm identity gives $\mathcal N_rR_N=R_N$, proving (5).

## The marked isogeny isolates one Robert divisor and fixes the constant

For a nonzero rational function the divisor of its norm is the pushforward of its divisor. For $\mathfrak l\nmid X$, multiplication by $\lambda$ permutes $E[X]$. The same holds for every $Y$ here. For $X=u\lambda$, $u\in\mu_6$, all $s$ points are sent to $O$. Equation (1) yields
$$
                   [\lambda]_*D_N-D_N=d(s[O]-E[\mathfrak l]).         \tag{6}
$$
Thus $\mathcal N_\lambda\Psi_N/\Psi_N$ has the same divisor as $\vartheta_{\mathfrak l}^{\,d}$. Kato's function has exactly the indicated divisor and satisfies $\mathcal N_r\vartheta_{\mathfrak l}=\vartheta_{\mathfrak l}$ for integers prime to $s$. These are the defining properties in [Kato, §15.4 and Proposition 1.3](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=137).

The shell gives an exact sixth root needed to determine the scalar in (6). Right multiplication $q\mapsto qu$ by $u\in\mu_6$ preserves $W$ and sends $(X,Y)$ to $(Xu,Yu)$. The functions satisfy $\psi_{ua}=u\psi_a$. Hence $\psi_{Xu}/\psi_{Yu}=\psi_X/\psi_Y$ on this free action, and the product over one representative of each right orbit, with exponent $W$, defines $H_N\in K(E)^\times$ independent of those representatives with $H_N^6=\Psi_N$. Choose an integer $r>1$ prime to $6s\prod_q NX\,NY$. By (5), $\mathcal N_r H_N/H_N=\zeta$ for a constant $\zeta\in\mu_6$. Since the two norms commute and $s\equiv1\bmod6$,
$$
 \mathcal N_r(\mathcal N_\lambda H_N/H_N)
        =(\mathcal N_\lambda H_N/H_N)\zeta^{s-1}
        =\mathcal N_\lambda H_N/H_N .
$$
By (6) the quotient of the last function by $\vartheta_{\mathfrak l}^{\,d/6}$ is a constant $c\in K^\times$. This quotient is fixed by $\mathcal N_r$, whence $c^{r^2-1}=1$ and $c\in\mu_6$. Its sixth power is one. This proves the exact identity
$$
                  \mathcal N_\lambda\Psi_N/\Psi_N
                              =\vartheta_{\mathfrak l}^{\,d}.        \tag{7}
$$
Finally $\mathfrak l$ is prime to $2\delta$ and the coprime pullbacks in (4) commute with $\mathcal N_\lambda$. This proves (2). In particular the same norm applied to the fixed rational function $R_N/V_N$ introduces a constant $V_N^{1-s}$ on the right of (2). Formula (2) uses the actual tangent value of the unnormalized function.

## Primitive old projection at the two marked levels

Let $\varphi$ be the algebraic CM character of $E/K$, of conductor $\mathfrak f$, and take a sufficiently large inert good prime $p$ excluding $s$, $d$, $6\prod_q NX\,NY$ and the fixed exclusions of [the global derivative calculation](../notes/2026-12-09-the-first-global-derivative-of-the-twisted-elliptic-unit-and-the-two-mordell-weil-division-fields.md). For $n\ge1$ let $P_n$ be the primitive CM point of modulus $\mathfrak f p^{n+1}$ and $L_n=K(\mathfrak f p^{n+1})$. Here the canonical CM pair may be identified with $(E,P_n)$ over an algebraic closure: its lattice differs by homothety since $h_K=1$. The functions $R_N,\Psi_N,\vartheta_{\mathfrak l}$ are invariant under all automorphisms $\mu_6$ of the CM curve. For the first two this follows from (3)–(4), and for Kato's function from functoriality. Their values are thus unambiguous on the classes of pairs. Equivalently, $\mu_6$-invariant functions on this fixed CM curve descend to its Weber quotient. Their values at this marked point belong to $L_n$ by CM reciprocity. This statement does not require the full torsion point with both conductors to be rational over the same field. The points in every fiber used below have a nonzero $p^{n+1}$ component, including after multiplication by $X,Y,2,\delta$ or by a divisor of $\mathfrak l$. Consequently all numerator and denominator values of $g$ occurring there are finite and nonzero.

For clarity define the value
$$
       B_n=\frac{(\mathcal N_\lambda R_N)(P_n)}{R_N(P_n)}
           =\frac{\prod_{[\lambda]Z=P_n}R_N(Z)}{R_N(P_n)}.          \tag{8}
$$
The $s$ factors in the numerator consist of the values on the $s-1$ primitive $\mathfrak l\mathfrak f p^{n+1}$ lifts and on one lift of the original modulus. The latter is $[\lambda]^{-1}P_n$ on the prime-to-$\mathfrak l$ torsion. Kato's arithmetic reciprocity sends $P_n$ to $[\lambda]P_n$ in the Weber quotient, so the exceptional lift contributes $\tau_{\mathfrak l}^{-1}R_N(P_n)$. The remaining factors are the relative norm from $K(\mathfrak l\mathfrak f p^{n+1})$ to $L_n$: class number one and the Chinese remainder theorem give the full $\mathbf F_s^\times$ on the nonzero $\mathfrak l$ components, since $\mu_6$ already injects modulo $\mathfrak f p^{n+1}$. This shows explicitly how to form (8) from the two marked ray levels, with each primitive lift counted once.

Put $\chi=\omega_{\rm cyc}^{-1}\varphi_p=\bar\varphi_p^{-1}$, the twisting character for $T_pE$. The finite old inertia in $\chi$ is primitive at both $2$ and $\delta$. Here are the conductor exponents. At $2$, $225=15^2$ is a sixth power in $\mathbf Q_2^\times$ since the odd unit 15 is a cube. The good model of $E_{16}$ is $y^2+y=x^3$; the change from $E_{16}$ to $E_1$ is a nontrivial tame cubic twist over the unramified quadratic $K_2$. Thus the exponent of the prime $(2)$ in $\mathfrak f$ is one. At $3$, the character of $E_1$ is tame, as is also seen from its conductor 36 and the CM conductor formula. The twist to $E_{225}$ is the cubic Kummer character of 15. The field $F_0=\mathbf Q_3(\sqrt[3]{15})$ is a totally ramified Eisenstein cubic of different exponent five, from the derivative $3(\sqrt[3]{15})^2$. Its compositum with $K_\delta$ is a totally ramified tame quadratic extension of $F_0$. The different exponents of the degree-six compositum over $\mathbf Q_3$ and over $K_\delta$ are respectively $1+2\cdot5=11$ and $11-3=8$. Both nontrivial characters of this cyclic cubic extension of $K_\delta$ have conductor exponent four by the conductor-discriminant formula. Multiplication by the tame character of $E_1$ preserves this exponent. Thus $v_\delta(\mathfrak f)=4$. The cyclotomic character is unramified at both old primes.

For $a=2,\delta$, the value $\vartheta_{\mathfrak l}([a]P_n)$ lies in the lower ray field $K((\mathfrak f/(a))p^{n+1})$. Its CM pair has that exact modulus. The corresponding subgroup $J_a$ of $\operatorname{Gal}(L_n/K)$ is the local top unit quotient at $a$: it has order three in both cases. This follows by CRT, since no nontrivial global unit is $1$ modulo $p^{n+1}$. At $2$ this quotient is $\mathbf F_4^\times$, and at $\delta$ it is $(1+\delta^3\mathcal O)/(1+\delta^4\mathcal O)$. The restriction of $\chi$ to each $J_a$ is nontrivial by the conductor calculation. If $\tau$ generates $J_a$, then $\chi(\tau)-1$ is a $p$-adic unit. Thus the $\chi$-twisted projection of either lower-conductor term vanishes integrally, also modulo $p^n$. More explicitly $J_a$ fixes each anticyclotomic $p$-layer. In the corestriction from $L_n$ to that layer, the terms on a $J_a$-coset differ on the coefficient basis by $\chi(\tau)^i$, whose sum for $0\le i<3$ is zero. This argument works separately for both pullbacks. The three factors in (2) evaluate to global units here: each modulus contains $p$ and at least one of the old primes even after either division, so Kato's unit assertion in §15.5 applies.

Let $u_n=\vartheta_{\mathfrak l}(P_n)^{-1}$ be the standard elliptic unit in the convention of Kato §15.5. Applying the same coefficient twist and ray-to-anticyclotomic corestriction as for $u_n$ to the system $B_n$ in (8) gives
$$
                          z_B=-d\,z_{\mathfrak l}.                    \tag{9}
$$
Indeed (2) gives the three factors with the indicated signs, the two old terms drop out, and the reciprocal defining $u_n$ gives the minus sign. Norm compatibility at successive $p$-layers follows either from the three standard unit terms and Kato's local norm relation, or from (5) and the coprime pullbacks. The prime-to-$p$ torsion coefficient action can equally be checked first modulo each $p^n$ and then in the inverse limit. The class $z_{\mathfrak l}$ is the actual elliptic-unit system in $H^1_{\rm Iw}(K,T_pE)$ for this smoothing. Comparing it with a different fixed smoothing $\mathfrak a$ requires the factor
$$
  \frac{s-\bar\varphi(\mathfrak l)[\tau_{\mathfrak l}]_\Gamma}
       {N\mathfrak a-\bar\varphi(\mathfrak a)[\tau_{\mathfrak a}]_\Gamma}.
$$
This is the ratio for $z_{\mathfrak l}/z_{\mathfrak a}$, from Kato (15.4.4) after the coefficient twist. Both augmentations are nonzero since $|\bar\varphi(\mathfrak b)|=\sqrt{N\mathfrak b}$, and both are units at all but finitely many $p$. Accordingly (9) recovers the primitive module at augmentation without a loss of an anticyclotomic power or a $p$-power for the stated primes.

## Two finite radical readings

Retain the generator $\gamma$ of the anticyclotomic group, $t=\gamma-1$, the marked $\mathcal O_{K,p}$-basis of $\operatorname{Hom}_{\mathbf Z_p}(\mathbf Z_p(1),T_pE)$, and the finite group $G_n=\operatorname{Gal}(L_n/K)$ of the global derivative formula. For $g'\in G_n$ put $j(g')\in[0,p^n-1]$ for its exponent of $\gamma$ on the degree-$p^n$ layer, and lift the coefficients
$\chi(g')\equiv c_0(g')+\delta c_1(g')\bmod p^n$ to integers. Use the original shell rather than individual theta values to form
$$
        \widetilde U_{i,n}=\prod_{g'\in G_n}
                 (g'B_n)^{j(g')c_i(g')},\qquad i=0,1 .              \tag{10}
$$
Then $\widetilde U_{i,n}=U_{i,n}^{\,d}$ modulo $(L_n^\times)^{p^n}$, where $U_{i,n}$ are the two Robert products of the global derivative theorem for $\mathfrak l$. Indeed each $j(g')$ is unchanged on the two old inertia groups and both coordinates of the sum of $\chi$ over each such coset are zero modulo $p^n$. Thus the two extra factors in (2) each give a $p^n$-th power in (10), while the middle contributes $(g'u_n)^{-d j(g')c_i(g')}$. Since $p\nmid d$ and $\mu_{p^n}\subset L_n$, adjoining the roots of (10) gives precisely the same joint field at each $n$. Equivalently the augmentation of $z_B/t$ in global cohomology is $-d$ times the actual first derivative of $z_{\mathfrak l}$. Therefore (10) also carries its strict Mordell–Weil coefficient, the exact division-field degree and the horizontal Frobenius formula of the global derivative theorem. When that class vanishes, both entries (10) are $p^n$-th powers for every $n$. The nontrivial divisor in (6) and the unit coefficient in (9) do not alone decide that question.

## A direct syntomic reading of the tangent mark

For this last calculation one can again vary the shell index, denoted by $M$ here. Let $p>5$ be inert and suppose that every nonzero-weight $X,Y$ is a $p$-unit. This includes $M=p^{2m}$ for every $m\ge1$. The divisor $D_M$ in (3) is a sum $\sum_T d_T[T]$ supported on nonzero prime-to-$p$ torsion points. It is stable under $\mu_6$ and under multiplication by $-p$ as a divisor with its multiplicities. The points lie over an unramified extension of $K_p$ by good reduction.

Use $E_{a,b}^{\rm col}$ for the Coleman Eisenstein–Kronecker functions of [Bannai–Furusho–Kobayashi, Theorem 1.2 and Definition 4.10, (17)](https://www.math.nagoya-u.ac.jp/~furusho/paper/BFK.pdf). Their second limit formula gives $E_{1,1}^{\rm col}=-\log_p\theta-\log_p\Delta/12$ with the normalized reduced theta. On the origin germ its sigma correction of weight two is zero by the cubic CM automorphism. Combining their distribution law at $X,Y$ with (3) shows that
$$
   \log_p\Psi_M(P)=-\sum_T d_T E_{1,1}^{\rm col}(P+T),\qquad
   I_M(P)=\sum_T d_T E_{2,1}^{\rm col}(P+T),\qquad
   dI_M=\log_p\Psi_M\,\omega_E .                                    \tag{11}
$$
Indeed distribution at each $a$ gives $E_{1,1}^{\rm col}([a]P)$ for the translate sum of $E_{1,1}^{\rm col}$. The two discriminant constants in its difference cancel in each ratio. The equality on the origin germ then continues by Coleman uniqueness; the signed translate sums are regular at $O$. The distribution at $-1$ shows $E_{2,1}^{\rm col}$ is odd. Thus $I_M(O)=0$, and the primitive in (11) uses the same marked path as the relative logarithm. Its first derivative in the additive coordinate at $O$ is $\log_p V_M$.

There is an exact degree-one syntomic specialization on this torsion divisor. Write $e^{(p)}_{a,b}(T)$ and $\Omega_p$ in the conventions of [Bannai–Kobayashi–Tsuji, Definitions 2.18–2.19, Proposition 2.23, and Theorem 5.7](https://www.numdam.org/item/10.24033/asens.2119.pdf). In particular their Fourier kernel $P(x,z)$ has additive derivative $(x/\Omega_p)P(x,z)$ and $e^{(p)}_{-1,1}(T)=\Omega_p\int_{\mathcal O_{K,p}^{\times}}x^{-1}d\mu_{T,1}$. At our inert $p$, the lift of residue-degree-two Frobenius is $[\pi]=[-p]$. The Amice transform restricted to units is the full transform minus its average over the $p^2$ translations by $E[p]$. On the residue disc of $T$ the unit transform is therefore
$$
 F^{\rm col}_1(T+z)-(\pi/p^2) F^{\rm col}_1([\pi](T+z)).
$$
This follows also by differentiating the Coleman distribution at $\pi$. Its primitive
$\Omega_p\int_{\mathcal O_{K,p}^{\times}} x^{-1}P(x,z)d\mu_{T,1}$ has zero trace over these $p^2$ translations: the kernel for a unit $x$ restricts to a nontrivial character of $E[p]$. The function
$$
                -E^{\rm col}_{1,1}(T+z)
                     +p^{-2}E^{\rm col}_{1,1}([\pi](T+z))
$$
has the same derivative and the same zero trace, by (17). Both are analytic on this disc, since $T\ne O$ is prime to $p$, so the two conditions fix their additive constant. At $z=0$ this identifies the actual unit moment. Summing over $D_M$ and using (11) gives
$$
               \sum_T d_T e^{(p)}_{-1,1}(T)
                         =(1-p^{-2})\log_p V_M .                     \tag{12}
$$
One can also verify the sign from $E_{0,1}^{\rm col}=F_1^{\rm col}$ and $dE_{1,1}^{\rm col}=-F_1^{\rm col}\omega_E$. In particular no unit-period factor is suppressed in (12).

Upon specializing the class of the filtered overconvergent elliptic polylogarithm of Bannai–Kobayashi–Tsuji to $D_M$, Theorem 5.7, with (5.6), gives the degree-one component
$$
            -(1-p^{-2})\log_p V_M\ \operatorname{Id}_{\mathcal H}(1)
$$
in their Frobenius-coordinate description. Indeed the terms at $(m,k)=(1,0)$ and $(0,1)$ have the same coefficient $-e^{(p)}_{-1,1}$, and their basis tensors sum to the identity of $\mathcal H$. This Tate component can also be identified directly with the negative local Kummer class of $V_M$ times the identity: in the exponential coordinate it is $-\log_p V_M$, and passing to the $(1-\Phi)$ coordinate on the Tate twist multiplies by $1-p^{-2}$ over the unramified quadratic base. This is the degree-one unit comparison for $\mathbf G_m$; see [Nekovář–Nizioł, Propositions 1.1 and 4.13 on syntomic regulators and the Bloch–Kato exponential](https://msp.org/ant/2016/10-8/ant-v10-n8-p04-p.pdf). It uses no comparison of the entire polylogarithm with its étale realization. In fact all even symmetric degrees of this signed torsion specialization vanish: the inversion $[-1]$ fixes the divisor while it acts by $(-1)^{j+1}$ on $\mathcal H^\vee\otimes\operatorname{Sym}^j\mathcal H(1)$. This also follows on the displayed terms of Theorem 5.7 by inversion in its unit-moment distribution.

On the pure tower the original full signed congruence $2\delta\log_p V_{p^{2m}}\equiv-24(-p)^m A_p\bmod p^{2m}$ applies with these same weights. Thus the normalized limit of (12) reads the original $A_p$ on $E_{225}$ itself. At the fixed shell (2)–(10) use a different operation, retaining the genuine old conductor and the $T_pE$ twist in the integral Robert group. The finiteness criterion for the original group at an inert $p$ uses nonvanishing of the strict first derivative. Detecting that nonvanishing for infinitely many $p$ still requires arithmetic information about (10).
