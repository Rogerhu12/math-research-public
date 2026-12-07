# R1222 — 原17度反射空间的全深负权矩单射

状态：**已证明（中间结果）**。会话 Astra-rank2-Sha-405cb21f-20261207，2026-12-07。以下定理只断言指定强射线上原负权矩的单射及真实标记导数的非零；不把参数导数当作原 $J_{S,p}$ 的值，不宣称本课题完成。


Fix $K=\mathbf Q(\delta)$, $\delta=i\sqrt3$, $\omega=(\delta-1)/2$, $E:y^2=x^3+17$, $dz=dx/(2y)$ and the sigma function with first term $z$. Put $X=x^3$ and
$$
  H_5=\sigma^{17}\langle 1,X,X^2\rangle_{\overline{\mathbf Q}}.
$$
Let $p>7$ be an ordinary prime on the strong ray, with $\pi=\psi_E(\mathfrak p)$, $b=\bar\pi$, $v_\mathfrak p(\pi)=1$ and $\pi,b\equiv1\bmod68\mathcal O_K$. Take the same $\beta:\widehat{\mathbf G}_m\to\widehat E$ and $\beta^*dz=\Omega_p\,dZ/(1+Z)$ as in [R295](../results/R295-jzero-original-ordinary-central-square-and-full-selmer-bridge.md). Write $\nu_F$ for the bounded measure with Amice series $F(\Omega_p\log(1+Z))$. Allowing a constant denominator gives this measure for any algebraic $F$ in $H_5$, by integrality of the ordinary sigma and regularity at the origin.

**Claim.** The $\overline{\mathbf Q}$-linear map
$$
  F\longmapsto N_p(F)=\int_{\mathbf Z_p^\times}x^{-1}\,d\nu_F(x)
$$
is injective on $H_5$ for each such $p$, with the chosen embedding of the coefficient field into $\mathbf C_p$. Its three coordinates in the basis constructed below are nonzero algebraic multiples of the three eigen-coordinates of the logarithm of one global point, divided by a common ordinary period. This gives a nonzero inverse unit moment of either $P_1U$ or the regular raising component of the original zero-mass section $U$. The order-one ordinary weight coefficient of the additive product $S=UV$ is still open.

## The three characters and the physical finite Schwartz functions

Use [the character computation](../notes/2026-12-07-the-two-degree-seventeen-hecke-characters-and-the-reflected-weights.md). Set $\gamma=(7+\delta)/2$, $r=\bar\gamma/\gamma\bmod17$. Every norm-one residue is uniquely $(-1)^er^k$, $e\bmod2$, $k\bmod9$. For each $\rho^3=-\omega\gamma^3$ set $d=-\gamma/\rho$. For a generator $a$ of an ideal prime to $17\delta$ write $\bar a/a=(-1)^e r^k\bmod17$ and
$$
 \varepsilon(a)=s_\delta(a)(-1)^e d^k,\qquad
 \lambda_m((a))=\varepsilon(a)a^{2m+1},\qquad
 \xi_m=\lambda_m\mathrm N^{-m}.
$$
Here $s_\delta(a)=a\bmod\delta\in\{\pm1\}$ and $m\equiv5\bmod6$. Compatibility with units gives ideal characters, all of conductor exactly $17\delta$. In particular $\xi_{-1}((a))=\varepsilon(a)\bar a=\Phi_{5,\rho}((a))$. Use the unitary Yang splitting $\chi_m=\lambda_m\mathrm N^{-m-1/2}$ and the trivial torus character. Its archimedean component is $(z/|z|)^{-2m-1}$. The finite additive characters have negative sign.

The Hermitian parameter is $\alpha=34$, in the polarization $\mathbf Q\delta$. At $2$, $\chi_2$ is unramified with $\chi_2(2)=-1$, and the half-trace additive character contributes $-1$ in the dichotomy. At $3$, the unit character is $s_\delta$, and $\chi_3(\delta)=i$ by the principal idèle of $\delta$: the other nontrivial factors are $-1$ at $17$ and $i$ at infinity. The residual quadratic Gauss sum and $\chi_3(\delta)^2=-1$ give $\epsilon(1/2,\chi_3,\psi_K/2)=-i$, so the sign after multiplication by $\chi_3(\delta)$ is $+1$. At $17$ the unit character is the inverse of the $17$-part of $\varepsilon$, $\chi_{17}(17)=-1$ and $\chi_{17}(\delta)=-1$. The finite character is nontrivial and trivial on $\mathbf F_{17}^\times$. The sum of its inverse in the trace-zero nonzero fiber is $-16$. Its sum in every other trace fiber is $1$, by scaling and total sum zero. Thus the quadratic-field Gauss sum is $-17$, the epsilon factor is $+1$, and the sign after multiplication by $\chi_{17}(\delta)$ is $-1$. At infinity it is $+1$. These are the norm signs of $34$ at $2,3,17,\infty$, respectively. Away from these places use the usual spherical vectors.

Write $e_q(t)=\exp(2\pi it/q)$. The actual finite functions, in the rational coordinate $u$, are
$$
 \phi_2(u)=1_{v_2(u)=-2}\chi_{-8}(4u),\qquad
 \phi_3=1_{3^{-1}\mathbf Z_3},\qquad
 \phi_{17}=\sum_{a\in\mathbf F_{17}} f(a)\,1_{a/17+\mathbf Z_{17}}.
$$
At $3$, $n((34\delta/4)\psi_K)=-2$ and the splitting is trivial in Yang's even-conductor lattice model (1999, Proposition 1.2(1) and Corollary 1.4). At $17$ the conductor parameter is $-1$. Relative to the finite Weil splitting, the unramified base contributes the quadratic torus character $\eta_0((-1)^e r^k)=(-1)^e$ (Proposition 1.2(3) of the same paper). In Hilbert 90 coordinates $g=z/\bar z$ the unit idèle character is $\eta(g)$, where $\eta((-1)^e r^k)=(-1)^e d^k$. The finite vector therefore has character
$$
 \tau((-1)^e r^k)=\eta_0\eta^{-1}((-1)^e r^k)=d^{-k}.
$$
These are three different even order-nine characters. The finite nonsplit Weil representation contains each of these once, the sole missing character being $\eta_0$. More explicitly, on the above $a/17$ lattice the operators at $g=x+y\delta$, $y\ne0$, are
$$
 W(g)_{ac}=-\frac{(y/17)}{\sqrt{17}}\,
  e_{17}\big(3[x(a^2+c^2)-2ac]/y\big),\quad W(-1)e_a=e_{-a}.
$$
The exponent doubles from [R290, (14)](../results/R290-jzero-original-schwartz-local-weil-and-full-weight-square.md) because $\alpha/17=2$, with $(2/17)=1$ in the prefactor. One can take $f$ to be the first nonzero column of $18^{-1}\sum_g\tau(g)^{-1}W(g)$. It is even and real algebraic, since $\overline{W(g)}=W(g^{-1})$ and $\overline{\tau(g)}=\tau(g^{-1})$.

## The dyadic calculation

For $g=x+y\delta$, use Yang's (A3), (A11) with kernel phase
$$
 {-3\alpha\over 2y}\{xv^2-2uv+xu^2\},\qquad
 \mu(g)=\chi_2(\delta(g-1))\gamma_2(\alpha y(1-x)\psi_2)
                   (-3,-2y(1-x))_2 .
$$
Take $\omega$, $g_*=(-11+4\delta)/13$ and $-g_*$. The splitting scalars are $e_8(1),e_8(1),-e_8(1)$. Indeed the Weil index for $2^n u$, $u$ odd, is $(1+i^{-u})/\sqrt2$ for even $n$ and $e_8(-u)$ for odd $n$. The unramified Hilbert symbol is the parity of the valuation in the second argument. Put $\chi(r)=\chi_{-8}(r)$ extended by zero on evens. For $\omega$ the raw kernel has phase $51(u^2+v^2)+204uv$ and prefactor $1/2$. Integrate $v=r/4+2t$ over $t\in\mathbf Z_2$, $r=1,3,5,7$. It vanishes unless $h=8u\in\mathbf Z_2$, and the finite identity that gives the raw eigenvalue $e_8(-1)$ is
$$
 \sum_r\chi(r)e_{64}(-51(h^2+4r^2)-408hr)
  =4 e_8(-1)1_{2\mid h}\chi(h/2).
$$
For $g_*$ the phase is $561(u^2+v^2)/4+663uv/2$, prefactor $\sqrt2$. Integration vanishes unless $a=4u\in\mathbf Z_2$ and $r\equiv a\bmod4$. The remaining identity is
$$
 \sum_{r\equiv a\bmod4}\chi(r)e_{64}(-561(a^2+r^2)-1326ar)
 =(1-i)\chi(a).
$$
The coset measure is $1/2$, so the same raw eigenvalue results. For $-g_*$ the cross term changes sign and reflection multiplies the raw result by $-1$. Each full action fixes $\phi_2$. The [exact integer certificate](../scripts/certify_degree17_reflected_unary_vectors.mjs) verifies these two identities, the CRT chirp below, the finite torus multiplication table at $17$ and its noncentral character traces. It reduces powers of $e_{64}(1)$ with $e_{64}(1)^{32}=-1$, for $h\bmod32$ and $a\bmod16$. The generators suffice: $g_*=(1+2\delta)/(1-2\delta)$ has logarithm in $4\delta\mathbf Z_2^\times$, and the finite quotient is generated by $\omega,-1$.

## The three actual sections span the original algebraic space

The rational lattice is $u=l/204$ with odd $l$. Its weight is $\chi_{-8}(l) f(l/12\bmod17)$, since $4u=l/51$ and $\chi_{-8}(51)=1$. Put $\kappa=102\sqrt3$, $s=(1+\delta/3)/2$ and $\Lambda=\mathbf Z+s\mathbf Z$, so that $\operatorname{Per}(E,dz)=\Omega\Lambda$ with $\Omega>0$. Define $h=\sqrt\kappa/(204\pi i)$. If $H_m$ is generated by $\exp(xT-T^2/(8\pi))$, the entire Hermite mother of the above real finite weights is given by
$$
 \sum_{m\ge0} b_m T^m/m!=F^{\rm raw}(\Omega hT),\quad
 F^{\rm raw}(\Omega v)=e^{17\sqrt3\pi v^2}
 \sum_{l\ {\rm odd}}c_l\,e^{\pi i s l^2/68+\pi ilv}.
$$
Indeed $e_{272}(l^2)=e_{16}(1)(2/l)e_{17}(-l^2)$ for odd $l$, so
$$
 c_l=e_{16}(-1)\chi_{-4}(l)e_{17}(l^2) f(l/12\bmod17).
$$
This is injective in $f$ and $c_{l+34}=-c_l$. The usual shifts $1,s$ give the two automorphy laws of $\sigma_{\Omega\Lambda}^{17}$. In particular this is a section of $\mathcal O(17O)$ on the given curve. The Gaussian cancels because $17\sqrt3\pi h^2=-1/(8\pi)$. Fixing the finite splitting for $m=5$, invariance of the rational theta sum under the global unit $\omega$ makes $b_j=0$ unless $j\equiv5\bmod3$, by the Hermite character at infinity. The weights are odd, giving $j\equiv5\bmod6$. Thus every mother is in the complex span of $H_5$: dividing by $\sigma^{17}$ leaves an even elliptic polynomial in $x$ of degree at most eight, whose allowed exponents are $0,3,6$. The three mothers are independent by the injectivity in $f$.

The algebraic form of this last statement matters. The full $17$-dimensional coefficient model $c_{l+34}=-c_l$ has algebraic shift and clock matrices. With the common Gaussian omitted, order-$17$ lifts of $1/17,s/17$ act by $A(v)\mapsto-A(v+1/17)$ and $A(v)\mapsto-e^{\pi i s/17+2\pi iv}A(v+s/17)$, respectively. Their actions on coefficients are multiplication by $-e^{\pi il/17}$ and the signed shift $l\mapsto l+2$. Each analytic lift agrees with an algebraic lift up to a seventeenth root of unity: over $\overline{\mathbf Q}$ the translation of $\mathcal O(17O)$ by an algebraic $17$-torsion point admits a line-bundle isomorphism, which can be scaled algebraically to have order $17$. Two such lifts differ by a scalar whose seventeenth power is $1$. These matrices act irreducibly, since one is diagonal with distinct eigenvalues and the other cycles the eigenlines. Linear intertwining equations over $\overline{\mathbf Q}$ and Schur's lemma show that, up to a single complex scalar, the coefficient model gives the algebraic theta section space. The reduced frame divided by $\sigma^{17}$ is exactly the rational-function model of $\mathcal O(17O)$.

Normalize each mother by dividing by its first nonzero derivative in the $z$ variable, obtaining $F_\rho$ in $H_5$ over $\overline{\mathbf Q}$. These normalized sections are real: $b_j$ is real, $h$ is purely imaginary and all nonzero $j$ are odd. Consequently they have real algebraic Taylor coefficients, and form a basis of $H_5$. This argument does not require identifying a finite Heisenberg isomorphism up to different undetermined scalars on the three rays.

## The diagonal square at classical weights and its specialization

Write $F^{\rm raw}=C_\rho F_\rho$ and $h_m(F)=F^{(m)}(0)$. Yang 1997, Theorems 1.11, 2.6 and 2.15, now applies at *every* $m\ge0$ with $m\equiv5\bmod6$. The good split spherical functions are those of Corollary 2.14, the nonsplit vectors above are actual invariant vectors, and the order-$m$ Hermite vector is the invariant archimedean type. The norms at $2,3,17$ are $2,3,\sum|f(a)|^2$ (squared norms). In the factor $c(0)$ only the inert ramified-character prime $17$ occurs, giving $c(0)=17/18$. The norm-one torus has compact-volume-to-quotient ratio $6$ as $h_K=1$ and its global compact stabilizer is $\mu_6$. The squared Archimedean norm is $m!/( (4\pi)^m\sqrt{2\kappa})$. Thus
$$
 L(\lambda_m,m+1)=D_\rho\,{(4\pi)^m\over m!}\,|b_m|^2,\qquad
 D_\rho={L(1,\varepsilon_K)\sqrt{2\kappa}\over18 c(0)\sum_a |f(a)|^2}.
$$
In lattice periods $\Omega_\infty=s\Omega$ put
$$
 k_\rho={D_\rho |C_\rho|^2\over s\Omega}.
$$
Using $|h|^2=\sqrt3/(408\pi^2)$ and $s^2=-\omega^2/3$, the preceding identity is exactly
$$
 {(2\pi/\sqrt3)^m L(\lambda_m,m+1)\over m!\Omega_\infty^{2m+1}}
  = k_\rho(-\omega/17)^m\big(h_m(F_\rho)/m!\big)^2.
$$
The absolute value in Yang's square accounts for the imaginary scale $h$ at odd $m$. The nonzero constant $k_\rho$ is algebraic: use the CM algebraicity of the left side at the first nonzero coefficient of $F_\rho$ and the algebraicity proved above.

For definiteness use the lattice-period version of Katz interpolation as in [R295, §§3–4](../results/R295-jzero-original-ordinary-central-square-and-full-selmer-bridge.md), $\Omega_\infty=2\pi i\Omega_K$ in the differential-period convention. No factor of $2\pi i$ is absorbed into $k_\rho$. At $m>0$ with $p-1\mid m+1$, the two Euler factors of $\xi_m$ both equal $1-\pi^m/b^{m+1}$, since the finite angle of $\pi,b$ is trivial on the strong ray. The finite conductor is exactly $17\delta$, so no further factors are removed. The critical value is $L(\xi_m^{-1},0)=L(\lambda_m,m+1)$ by complex-conjugating ideals. Substitution gives
$$
 \mathcal L_{\mathfrak p}(\xi_m)=k_\rho\Omega_p(-\omega/17)^m
 \big((1-\pi^m/b^{m+1})\,\Omega_p^m h_m(F_\rho)\big)^2 .
$$
Let $m=(p-1)p^t-1$ tend to $-1$ $p$-adically. Then $m\to\infty$ as an ordinary integer. For the bounded measure $\nu_{F_\rho}$ its nonunit $m$-th moment tends to zero and its unit moment tends to $N_p(F_\rho)$. The Euler correction tends to one and the characters $\xi_m$ tend to $\Phi_{5,\rho}$ on the same branch. In particular this proof uses neither a conjectural functional equation between unary measures nor a change of ordinary place. Continuity gives
$$
 \boxed{\mathcal L_{\mathfrak p}(\Phi_{5,\rho})
       =17(-\omega)^{-1} k_\rho\,\Omega_p\,N_p(F_\rho)^2.}
$$

## The common point and the remaining derivative

[The three central-zero certificates and reflected Katz values](../notes/2026-12-07-three-simple-central-zeros-and-the-reflected-katz-values.md) verify the hypotheses of Bertolini–Darmon–Prasanna, Theorem 2, for each $\nu_\rho=\Phi_{5,\rho}^c$. They are mutually conjugate under $\operatorname{Gal}(\mathbf Q(\zeta_9)/K)$. By their Theorem 2.5(2) a single underlying $K$-abelian variety $B$ realizes them all by relabeling the $E_\nu$-action. The three algebraic eigendifferentials $\omega_j$ for the three $K$-embeddings of $E_\nu$ form a basis. The common $B(K)\otimes\mathbf Q$ has dimension one over $E_\nu$; transporting the three nontorsion points amounts to nonzero algebraic scalar factors in the corresponding eigen-coordinates of one fixed $P$. Proposition 2.15(1) and Lemma 2.14 of the same paper give $\Omega_p(\nu_\rho^c)/\Omega_p\in\overline{\mathbf Q}^\times$ for this common ordinary frame. Combining their formula with the last displayed square and taking square roots in the algebraically closed coefficient field yields
$$
   \Omega_p N_p(F_{\rho_j})=a_{j,p}\log_{\omega_j}(P),
              \qquad a_{j,p}\in\overline{\mathbf Q}^\times .
$$
Individual scalars need not be computed or held fixed across $p$ for injectivity. The multiples of $P$ are Zariski dense in $B$ since $P\in B(K)$ is nontorsion and $B$ is $K$-simple. The $p$-adic analytic subgroup theorem excludes any nonzero algebraic differential annihilating $\log_B(P)$. Thus its three coordinates, and hence these three moments, are linearly independent over $\overline{\mathbf Q}$.

In [the original raising calculation](../notes/2026-12-07-degree-seventeen-raising-and-five-torsion-measures.md) the nonzero regular section $\mathcal R_*U=-6\sigma^{17}(X+17)(X-272)$ belongs to this exact $H_5$; the equal and opposite singular-connection contribution to the zero-order unit mass is consequently also nonzero, in that decomposition. This is a statement about an actual unary inverse moment. The principal-weight derivative of $S=UV$ pairs its *additive* convolution with $\log_p\langle x+y\rangle/\log_p(1+p)$ on $x+y\in\mathbf Z_p^\times$. The present calculation gives no equality of that coefficient with a nonzero algebraic linear combination of the three inverse moments.

Primary references: [T. Yang, *Theta liftings and Hecke L-functions*, Thms. 1.11, 2.6, 2.15](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf), [Yang, *Eigenfunctions of the Weil representation of unitary group of one variable*](https://people.math.wisc.edu/~tonghaiyang/lattice.pdf), [Yang, *Nonvanishing of central Hecke L-values*, esp. Prop. 1.2 and Appendix A](https://people.math.wisc.edu/~tonghaiyang/rank.pdf), [Castella–Wan, Remark 2.2 and Theorem 2.4, lattice periods](https://web.math.ucsb.edu/~castella/Perrin-Riou-print.pdf), [Bertolini–Darmon–Prasanna, Theorem 2 and §§2B–3A](https://sites.lsa.umich.edu/kartikp/wp-content/uploads/sites/1326/2024/07/BDP2.pdf), [H. A. Pham, Theorem 3, analytic subgroup theorem](https://comptes-rendus.academie-sciences.fr/mathematique/item/10.5802/crmath.325.pdf).


## Corollary: the actual marked derivative through the original zero-mass plane

Let $t=-x/y$, $X=x^3$, and $A\in\overline{\mathbf Q}[X]$ have degree at most one. Put $F_A=-\sigma^{17}(X+17)A(X)$ and $H_A=tF_A=\sigma^{17}xyA(X)$. Both $F_A$ and $F_A Dt=-\sigma^{17}(X-34)A(X)$ belong to the exact space $H_5$ above. The parameter $t(\beta(Z))$ defines a bounded measure $\nu_t$. The genuine additive integral
$$
 \mathcal A_A(a)=\int_{u+av\in\mathbf Z_p^\times}
 \frac{\log_p\langle u+av\rangle}{\log_p(1+p)}\,
 d\nu_{F_A}(u)d\nu_t(v)
$$
is analytic on $1+p\mathbf Z_p$, because its unit domain is constant on that ball and the logarithm expansion converges uniformly. Differentiating gives the inverse-unit moment of the convolution with $v\,d\nu_t(v)$; the latter has Amice series $\Omega_p(Dt)(z)$. Thus, without discarding any depth or changing the unit domain,
$$
 \mathcal A_A(1)=J_G(H_A),\qquad
 \mathcal A_A'(1)=\frac{\Omega_p}{\log_p(1+p)}
 N_p\big(-\sigma^{17}(X-34)A(X)\big).
$$
The theorem makes the second map injective on the two-dimensional algebraic space of $A$. If $J_G$ vanishes on the original zero-mass plane, $1$ is therefore an exact simple zero of every nonzero such marked function. A simple zero is compatible with the original value being zero. The original degree-34 section $S=UV$ still requires a separate nonvanishing statement. The two actual CM returns and the degree bound for globally regular returns are in the [marked-derivative note](../notes/2026-12-07-a-nonzero-marked-derivative-through-the-original-zero-mass-plane.md).
