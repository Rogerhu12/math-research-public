# The first two resonances of the actual isogeny row are two central CM jets of linear weight

**已证明。** 原曲线、完整标记和平滑保持不动。令 $M=p+1$。在商曲线模点的固定代数框架中，令 $\kappa_n$ 为权一标记截面在 CM 周期坐标中的第 $n$ 个系数。它是中央值 $L(\bar\psi^{2n+1},n+1)$ 的指定周期归一，原标记可以同时取其固定共轭。对每个充分大惰素数，有 $\kappa_M\in p\mathcal O$ 且 $\kappa_{2M}\in\mathcal O$。原 $\omega^p$ 有限特征行除以 $p^2$ 的首位由这两个中央值给出。下文定出两个项间的系数 $3$。首位非零即给整个通常 $\Sha[p^\infty]=0$。

### The source and the canonical marked target

Fix the original full prime-to-$p$ conductor and smoothing marks on a fine level curve, enlarging the level once by a fixed auxiliary prime-to-$p$ level if necessary to remove automorphisms. On this curve let $\mathcal F$ be the modular section of weight one obtained by taking the invariant logarithmic derivative at the origin of the division function of the complete divisor. The divisor and its norm to a prime-to-marked-order isogenous curve have the same marked prescription. This follows by pushing the marked principal divisor through the isogeny: the resulting rational functions on the quotient differ by a constant, irrelevant for the derivative. Take a good prime outside a fixed finite set. The $p+1$ cyclic quotients of $E_{137}$ have the same reduction with transported labels, namely the Frobenius of the marked source. Denote by $x$ the canonical CM lift of this marked point, obtained by applying an unramified Frobenius lift to the original marked CM lift. There are only finitely many choices of the resulting algebraic marked lift. Work in its unramified coefficient field and enlarge it unramified for all fixed tame levels. Choose a good algebraic local parameter $t$ vanishing at $x$ and a good local frame for the differential, making these choices once on this finite list. Write $F(t)$ for the section in that frame. The [fixed transverse derivative](R1082-a-fixed-transverse-derivative-makes-the-original-supersingular-critical-value-of-weight-two-p-minus-one-a-unit.md) proves $F(0)=0$ and $F'(0)$ a unit outside a fixed finite set, also after the indicated Frobenius conjugation.

Write $x_C$ for the actual marked quotient by a line $C\subset E[p]$, $t_C=t(x_C)$, and $\lambda_C$ for the isogeny multiplier from the chosen target frame to the original source differential. The complete isogeny identity says $\lambda_C F(t_C)=\sum_{T\in C} b(T)$ for $b=D\log g$. The same transverse derivative result proves $v_p(\lambda_C)=v_p(F(t_C))=1/M$, hence $v_p(t_C)=1/M$ by the good simple zero. For a generator $P$ of $E[p]$ put $s=w(P)^{p-1}$ in the strict Lubin–Tate coordinate, $s^M=p$. On $C=\mathbf F_p aP$ put $s_C=[a]^{p-1}s$, independent of its generator over $\mathbf F_p$. Define
$$ t_*=\operatorname{red}(t_C/s_C),\qquad
  l_*=\operatorname{red}(\lambda_C/s_C). $$
These are units independent of $C$. In fact the lines are the tame inertia orbit, $s_C$ transforms by exactly the same permutation, and inertia fixes the residue field. For $\theta(a)=[a]^{1-p}$ and a power series $J(t)$ integral in this frame define
$$ \mathcal S(J)=\sum_C\theta(a)\lambda_C J(t_C). $$
For every $k\ge0$, direct reduction term by term gives
$$ \operatorname{red}\frac{\mathcal S(t^{kM})}{M s p^k}
          =l_* t_*^{kM}.                                         \tag{1} $$
The same formula holds after adding any integral series of order $>kM$, since every such term has strictly higher valuation. The resulting residues can be checked in $\mathcal O_{\mathbf C_p}$ modulo its maximal ideal. The equality $\mathcal S(F)=S_1$ for the original full torus sum follows by partition into lines, because $b(0)=0$. Write $N=p^2-1$, $H=S_1/(Ns)$. The [original residual determinant](R1082-the-distinguished-weight-one-central-twist-on-the-original-conjugate-residual-character-is-nonzero-at-density-one-of-the-inert-primes.md) implies $H\in p^2\mathcal O$ for all the primes under consideration, including if $H=0$, since rank over $\mathbf Q$ is two.

### The exact multiplier of a genuine CM correspondence

Choose a Gaussian integer $\alpha\equiv1$ modulo the full fixed marking level, prime to $p$, with the residue of $\gamma=\bar\alpha/\alpha$ a generator of the order-$M$ norm-one group, and with $v_p(\langle\gamma\rangle-1)=1$. Both choices are possible by CRT: first lift a generator in $\mathbf F_{p^2}^\times$, then multiply the lift modulo $p^2$ by $1+pu$, which shifts the linear digit of $\gamma$ by $\bar u-u$ and allows a nonzero digit. Let $\beta$ be the Teichmüller lift of the reduction of $\gamma$, so $\beta=\gamma/\langle\gamma\rangle$.

The prime-to-$p$ endomorphism $[\bar\alpha]$ at $x$ specifies an étale branch of the isogeny correspondence on the complete local deformation. Its kernel lifts uniquely on finite étale torsion on a strictly henselian neighborhood. Taking that quotient with transported level gives a map $t\mapsto A(t)$ over the integral local ring, $A(0)=0$. Write $a(t)$ for its differential multiplier, and put $T J(t)=a(t)J(A(t))$. Then $a(0)=\bar\alpha$ and the Kodaira–Spencer differential gives $A'(0)=\bar\alpha^2/N\alpha=\gamma$. Equivalently, on the upper half plane, if a map on the period lattice is given by the matrix with columns $(r,s),(u,v)$, the new modulus is $(r\tau-u)/(v-s\tau)$ and its derivative at the fixed point is the square of the complex isogeny multiplier divided by its degree. In particular the graded action on degree $n$ is
$$ \eta_n=\bar\alpha\gamma^n. $$
On the actual first quotients the branch is the quotient map induced by $[\alpha]:E\to E$ from $E/C$ to $E/\alpha C$: reduction under the first isogeny conjugates the residual Gaussian action by Frobenius, giving $[\bar\alpha]$ at $x$. Equality of the prime-to-$p$ kernels follows by étaleness, and the marking convention gives the stated same branch. The commutative square gives $\lambda_C a(t_C)=\alpha\lambda_{\alpha C}$. Consequently
$$ \mathcal S(TJ)=\rho\,\mathcal S(J),\qquad \rho=\alpha\beta . \tag{2} $$
This is an equality of actual local values without a small-parameter extension of a period coordinate to $x_C$.

### The fixed algebraic central coefficients

In characteristic zero let $X(t)=t+O(t^2)$ and $q(t)=1+O(t)$ be the formal solutions to $X(A)=\gamma X$, $a(t)q(A)=\bar\alpha q(t)$. These solutions are unique: $\gamma$ has infinite order (our choice of its principal-unit digit ensures this), so the triangular coefficient recursions have distinct diagonal eigenvalues. Define
$$ F(t)=\sum_{n\ge0}\kappa_n E_n(t),\qquad E_n(t)=q(t)X(t)^n.   \tag{3} $$
Thus $T E_n=\eta_n E_n$, $E_n(t)=t^n+O(t^{n+1})$, and $\kappa_0=0$. This is a formal characteristic-zero expansion; it is not evaluated termwise at any division point.

The coefficients $\kappa_n$ are fixed algebraic numbers for the chosen marked lift, parameter and frame. In particular their normalization does not depend on the auxiliary $\alpha$. Indeed in a complex period-one chart at the square CM point let $Z=(\tau-i)/(\tau+i)$. The Hecke branch acts by $Z\mapsto\gamma Z$. If the chosen differential is $k(t)\,dz$ in the period-one frame, its multiplier is $\bar\alpha(1-Z)/(1-\gamma Z)$ times $k(A)/k(t)$, by the same fractional linear formula. Therefore $X=Z/Z'(0)$, $q=(1-Z)k(0)/k(t)$. This also proves independence of $\alpha$ by uniqueness and algebraicity by applying the triangular recursions for one fixed $\alpha$ of infinite angular order over the field of definition of the fixed data. In the period-one frame let $F^{\rm per}(\tau)$ denote the actual complete section; then
$$ \kappa_n=\frac{Z'(0)^n}{k(0)}
    [Z^n]\frac{F^{\rm per}(\tau(Z))}{1-Z}.                       \tag{4} $$
Here $Z'(0)$ is the derivative with respect to the chosen algebraic parameter $t$. This specifies the period without introducing a separately chosen $p$-adic or complex unit.

In the original CM labeling, $[Z^n](1-Z)^{-1}F^{\rm per}(\tau(Z))$ is the same nonzero fixed smoothing multiple as for $n=0$, times
$$ \frac{f^{n+1}}{\bar f^{\,n}}L(\bar\psi^{2n+1},n+1),          \tag{5} $$
and use the conjugated data for the conjugate CM labeling. To see this, mark each primary summand $z_\eta=\eta/f=u+iv$ as $u+v\tau$. Holding the antiholomorphic coordinate at $-i$ for holomorphic Taylor differentiation gives $u+v\tau(Z)=(z_\eta-\bar z_\eta Z)/(1-Z)$. In the absolutely convergent half-plane start with $\bar z|z|^{-2s}$ and then continue each Taylor coefficient to $s=1$. This is legitimate by the Gaussian Mellin and Poisson argument of the transverse derivative result: for any fixed derivative order the differentiated nonzero Fourier frequencies retain exponential decay, and the zero frequency of the linear-numerator Gaussian is identically zero before differentiation. At $s=1$ expansion gives $\bar z_\eta^n/z_\eta^{n+1}$. Multiplying by the original quadratic $\gamma_\eta$ yields exactly (5), including the original conductor (odd powers prime to the order of the finite character retain this conductor). The odd projection and fixed smoothing give the fixed multiplier from the same transverse derivative result. In the event one uses $b(0)$ with the opposite divisor sign to $F_D$ there, all $\kappa_n$ in (3)–(4) change together; the formulas here always take the actual section whose row is $\mathcal S(F)=S_1$.

### First resonance

All subsequent polynomial operators preserve integral Taylor series. With $P(Y)=\prod_{j=1}^{M-1}(Y-\eta_j)$, the values $P(\rho)$ and $P(\eta_M)$ are units because the residue of $\gamma$ has order $M$. Triangularity in (3) shows $P(T)F$ starts with $\kappa_M P(\eta_M)t^M$, so $\kappa_M$ is integral. If this leading coefficient were a unit then (1) would give $v_p(\mathcal S(P(T)F))=1+1/M$. But $\mathcal S(P(T)F)=P(\rho)S_1$ has valuation at least $2+1/M$. Therefore
$$ \kappa_M\ \in p\mathcal O .                                  \tag{6} $$

### The possible pole in the second resonance

Let $Q(Y)=\prod_{1\le j<2M,\ M\nmid j}(Y-\eta_j)$. It takes unit values at $\rho,\eta_M,\eta_{2M}$, all with the same reduction. Write $E_M=V+v\,t^{2M}+O(t^{2M+1})$ with $V$ the truncation through degree $2M-1$. Its coefficients are integral: starting with the monic $t^M$, all eigenfunction equations from degree $M+1$ up to $2M-1$ divide by a unit $\eta_j-\eta_M$. Put
$$ (T-\eta_M)V=u t^{2M}+O(t^{2M+1}),\qquad
     v=-u/(\eta_{2M}-\eta_M).                                    \tag{7} $$
Here $u$ is integral, the Taylor tail on the left is integral, and $v_p(\eta_{2M}-\eta_M)=1$ because $\gamma^M=\langle\gamma\rangle^M$ and $M$ is prime to $p$. Also $v_p(\rho-\eta_M)=1$ for $p>2$, since $\rho/\bar\alpha=\langle\gamma\rangle^{-1}$ and $M+1\equiv2\bmod p$. Evaluating (7) on the original line row and using (1)–(2) gives
$$ \bar u\,t_*^M=\operatorname{red}\frac{\rho-\eta_M}{p}.        \tag{8} $$
Indeed $\mathcal S(V)/(M s p)$ reduces to $l_*t_*^M$, and division of the right side of the first equation (7) by $Msp^2$ gives $\bar u l_* t_*^{2M}$.

Set $a_M=\kappa_M Q(\eta_M)\in p\mathcal O$. Then $Q(T)F-a_M V$ is an integral function vanishing to order at least $2M$, with coefficient at degree $2M$
$$ B=a_M v+\kappa_{2M}Q(\eta_{2M}). $$
Since $p v$ is integral by (7), this proves $\kappa_{2M}\in\mathcal O$. Now apply (1) separately to $a_M V$ and to the integral remainder. Modulo the maximal ideal this gives
$$ \frac{Q(\rho)\mathcal S(F)}{M s p^2}
   \equiv l_*\left\{\frac{a_M}{p}t_*^M+
       (a_M v+\kappa_{2M}Q(\eta_{2M}))t_*^{2M}\right\}. $$
Substitute (7)–(8). The first term and the $v$ term combine with multiplier
$$ 1-\frac{\rho-\eta_M}{\eta_{2M}-\eta_M}\equiv3\bmod p. $$
In fact, on writing $h=\langle\gamma\rangle$, the subtracted ratio is $(h^{-1}-h^M)/(h^{2M}-h^M)\equiv -(M+1)/M\equiv-2$. The three values of $Q$ have the same nonzero residue. Hence the first digit in the actual integral normalization is
$$
 \operatorname{red}\frac{H}{p^2}
 =\frac{l_*}{p-1}\left(
        3t_*^M\operatorname{red}(\kappa_M/p)
             +t_*^{2M}\operatorname{red}(\kappa_{2M})\right).    \tag{9}
$$
Only residues on the right are used. In particular the lowest possible valuation of the original weight-one finite twist is attained exactly when the indicated combination of the two genuine central jets is nonzero. By the whole residual determinant this implies $\dim_{\mathbf F_p}\operatorname{Sel}_p(E_{137}/\mathbf Q)=2$ and $\Sha(E_{137}/\mathbf Q)[p^\infty]=0$. The two individual integrality statements (6) and $\kappa_{2M}\in\mathcal O$ hold for all sufficiently large inert $p$. A frequency statement for the digit (9) is still missing.

### Removing the two local units in an explicit rational frame

There is a convenient simultaneous choice of the above data. Put $A=-137^2$. Near every marked canonical target use the family $E_t:y^2=x^3+Ax+t$ with the differential $dx/(2y)$, transporting all tame marks étale locally from their genuine Frobenius images at $t=0$. This is a good formal deformation parameter and a good frame at every sufficiently large prime. Indeed, from a short Weierstrass family, the unit fourth-root scaling which agrees with the chosen identification at the origin sets $a_4=A$ uniquely in the complete local ring; the remaining $a_6$ is the deformation parameter. Automorphisms at $1728$ do not identify parameters on the marked fine chart.

With $p=4h+3$ set
$$ D_p=(2h+1)\binom{2h}{h+1} A^{h-1}\in\mathbf F_p^\times. $$
In this frame the Hasse invariant is $H_p(t)=[x^{p-1}](x^3+Ax+t)^{(p-1)/2}$. Thus $H_p(0)=0$ and $H_p'(0)=D_p$ by extracting the displayed binomial coefficient. We claim that $l_*=-1$ and $D_p t_*=1$.

Use a formal parameter on the target with tangent $\omega_C=dx/(2y)$, and the strict source parameter with tangent the original primitive differential. In reduction the first isogeny is the relative Frobenius with the chosen identification of the target and its labels. Its coefficient at degree $p$ is $1$ in these tangent frames. By Weierstrass preparation its power series in the source parameter is a unit times $w(w^{p-1}-s_C)$; these are exactly its roots and its reduction has order $p$. The residue of the unit's constant coefficient is the reduced degree-$p$ coefficient $1$. Thus $\lambda_C/s_C$ reduces to $-1$. The dual isogeny reduces to minus Frobenius on the original rational supersingular model: the square of Frobenius is $[-p]$ there, while the composite with its dual is $[p]$. Its degree-$p$ coefficient therefore reduces to $-1$.

On the target compose the first isogeny after its dual and take the coefficient of the $p$th power of its formal parameter modulo $s_C^2$. This quotient has characteristic $p$. The coefficient from the outer linear term is $\lambda_C(-1)\bmod s_C^2$. Each outer term of order at least two contributing to degree $p$ uses at least two coefficients of the inner map of index below $p$, each divisible by $s_C$. Such terms vanish. On the other hand the degree-$p$ coefficient of multiplication by $p$ in a parameter tangent to the chosen primitive differential is the Hasse invariant $H_p(t_C)$ in characteristic $p$, by the Frobenius–Verschiebung factorization. It equals $D_p t_C\bmod s_C^2$. Using $\lambda_C/s_C\equiv-1$ gives the claim.

Since $D_p\in\mathbf F_p^\times$, $t_*^M=D_p^{-2}$. Also $l_* /(p-1)=1$ in the residue field. Equation (9) becomes
$$ D_p^4\,\operatorname{red}(H/p^2)=
   3D_p^2\,\operatorname{red}(\kappa_M/p)+\operatorname{red}(\kappa_{2M}). \tag{10} $$
There is no first-division unit left to determine in this formula.

For clarity, in this family (4) itself has $k(0)=\Omega$, where $\Omega$ is the least positive real generator of the fixed lattice for $dx/(2y)$, and
$$ Z'(0)=-\frac{3\pi}{4A^2\Omega^2}. $$
Indeed with $\omega=dx/(2y)$, $\eta=x\omega$ one has at $t=0$
$$ \partial_t\omega=-\frac{3}{4A^2}\eta+
             d\!\left(\frac{1/(2A)+3x^2/(4A^2)}{y}\right).
$$
This is the primitive lattice period throughout, rather than an integral over both real components. This identity follows by clearing $y^3$ and using $y^2=x^3+Ax$. On the period lattice $\Omega\mathbf Z[i]$ the periods of $\eta$ are minus the corresponding zeta quasiperiods. Their Legendre relation gives $\tau'(0)=(-3/(4A^2))\,2\pi i/\Omega^2$ and $Z'(0)=\tau'(0)/(2i)$. The smoothing multiplicity and conjugation convention are precisely those of the actual period-one section in (4); simultaneous scaling of both central jets scales the row by the same factor.