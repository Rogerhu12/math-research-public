# The original fixed Cartier coefficient is one mixed critical Hecke value, with its exact supersingular polar term

**2026-12-01 后续结论。** [完整通常局部行的证明](R1082-the-true-finite-local-row-forces-both-low-coefficients-of-the-original-mixed-critical-series-to-vanish.md) 已把本文指定原完整包的单位频率问题解决为恒消失：对所有充分大的惰素数，原 $[z^p]K$ 模 $p$ 为零。本文单个混合临界值及其精确极项公式仍成立，但该阶的最终有限标记和不可能给出无穷多个单位。

**已证明。** 原 $E_{137}$ 的固定 Cartier 系数等于单个混合无穷型 Hecke 临界值，含精确的复周期、面积与平滑因子。逐个挠点的 $p$ 阶系数有一个估价恰为 $-1$ 的通用系数乘上权一值，这项在原完整包中严格抵消。其余部分的 $p$ 次方是曲线上只有一个 $p^2+p-1$ 阶极的有理函数，并有明确非零微分。该指定原有限标记和的剩余值，现已由文首后续结论证明恒为零。

Let $E=E_d:y^2=x^3-d^2x$, $d=137$, $I=\mathbf Q(i)$, $\Gamma=\Omega\mathbf Z[i]$ with $\Omega=\Omega_d^+>0$ the real period generator for $dz=dx/(2y)$. Use the complete original Robert function $G$ and its odd quotient $g=G/(G\circ[-1])$ as in [the two bottom logarithmic coordinates](R1082-two-logarithmic-coordinates-of-the-original-supersingular-unit-and-the-fixed-cartier-coefficient.md). Fix the same conductor generator $f$ and smoothing integer $n_0>1$ congruent to $1$ modulo the conductor. Write $\operatorname{div}(g)=\sum n_T[T]$ and $e_T=E_1^*(T)$. The multiplicities are antisymmetric, $e_{-T}=-e_T$, $\sum n_Te_T=0$ and the logarithmic derivative of $g$ at $O$ is zero. The completed zeta function for this square lattice is $E_1^*(v)=\zeta(v)-c\bar v$, $c=\pi/\Omega^2$. The linear holomorphic completion term is zero by the Gaussian symmetry. Use the fixed series
$$
 K(z)=\sum_{\{T,-T\}}n_Te_T\,\frac{x'(z)}{x(z)-x(T)}
                         -\zeta(z)\frac d{dz}\log g(\exp_E z).
$$

### The mixed critical value with its period

For every odd $k>2$ one has the exact identity
$$
 [z^k]K(z)=-24(n_0^2-n_0^k)\frac{f^{k+1}}{\bar f}
             \frac{\pi}{\Omega^{k+2}}\,
                   L_{\mathfrak f}(\bar\psi^{\,k+2},k+1).
 \tag{1}
$$
The subscript means the same ideals prime to the original conductor used for the elliptic-unit expression. Here $\psi$ is the original CM character, including its $2$ and $137$ components. Complex nonvanishing follows from absolute convergence of its Euler product since the unitary argument is $k/2>1$. Algebraicity of the displayed period normalization follows directly from the left hand side, where the torsion values, curve and differential use the original algebraic frame. We now fix the sign and all factors.

For a lift of $T$ to $\mathbf C$ put $S_T=\zeta(z-T)-\zeta(z)+\zeta(T)$ and $V_T=\zeta(z-T)+\zeta(T)-e_T$. The chord formula gives $S_T=(y(z)+y(T))/(x(z)-x(T))$ and $S_T^2=x(z-T)+x(z)+x(T)$. The logarithmic derivative of $g$ is $\sum n_TS_T$, by its residues and the zero constant at the origin. Indeed $S_T$ has principal part $-1/z$ and constant zero, and $\sum n_T=0$. Combining the terms for $T,-T$ yields
$$
 K=\sum_Tn_T(e_T-\zeta(z))S_T
    =\frac12\sum_Tn_T\{x(z-T)-V_T^2\}.
 \tag{2}
$$
Here $S_T=V_T+e_T-\zeta(z)$. In expanding the square, $\sum n_T(e_T-\zeta(z))^2=0$ follows from $\sum n_Te_T=0$ and antisymmetry. The $x(T)$ and $x(z)$ terms also cancel. Set $\mathcal P(u)=x(u)-E_1^*(u)^2$. In (2), $V_T=E_1^*(z-T)+c\bar z$. Thus its pure holomorphic Taylor coefficient is
$$
 [z^k]K=\frac1{2k!}\sum_Tn_T\,\partial_u^k\mathcal P(-T).
 \tag{3}
$$
For $k>2$ the periodic kernel $\mathcal E_k(u)=\sum_{\gamma\in\Gamma}(\bar u+\bar\gamma)/(u+\gamma)^{k+1}$ converges absolutely off the lattice and
$$
 \partial_u^k\mathcal P(u)=2c(-1)^k k!\,\mathcal E_k(u)+\text{constant}.
$$
Indeed $\partial_{\bar u}\mathcal P=2c E_1^*(u)$, and $\partial_u^k E_1^*(u)=(-1)^k k!\sum_\gamma(u+\gamma)^{-k-1}$. The sole singular part of $\mathcal P$ at $0$ up to a smooth function is $2c\bar u/u$, as follows from the Laurent expansions. Subtracting the differentiated kernel therefore leaves a holomorphic function on the compact torus. Its constant disappears in (3).

For the elliptic unit $\Theta_{(n_0)}$, the divisor is $12(n_0^2[O]-\sum_{S\in E[n_0]}[S])$. At a translate by the complete original ray point $T_b=\Omega\psi(b)/f$ it is the translated divisor at $-T_b$. In (3) it is evaluated at $T_b$ with positive argument. The quotient by $[-1]$ doubles the result since $\mathcal E_k$ is odd. Summing the translates by all $S\in E[n_0]$ gives $n_0^k\mathcal E_k(T_b)$ by scaling the lattice and using $n_0T_b=T_b$. It follows that (3) is $-24c(n_0^2-n_0^k)\sum_b\mathcal E_k(T_b)$. In each ray class the lattice sum uses all primary generators $\alpha\equiv\psi(b)\bmod f$ once, with $\alpha=\psi(\mathfrak b)$ for its corresponding ideal. The factor from scaling is $f^{k+1}/(\bar f\Omega^k)$ and the ideal summand is $\bar\psi(\mathfrak b)/\psi(\mathfrak b)^{k+1}=\bar\psi(\mathfrak b)^{k+2}/N(\mathfrak b)^{k+1}$. This proves (1) with the same ray as in the original logarithmic derivative calculation. For the analytic Eisenstein–Kronecker framework see [Bannai and Kobayashi, §§1–2](https://arxiv.org/pdf/math/0610163).

### Subtraction forced by the original central zero

Fix a sufficiently large $p=4m+3$, put $t=-x/y$, and let $B_p=[z^p]\zeta(z)$. Off $O$ use the rational chord
$$
 s(U,z)=\zeta(U+z)-\zeta(U)-\zeta(z)
        =\frac{y(U)-y(z)}{x(U)-x(z)}.
$$
Define
$$
 S_p(U)=[z^p]s(U,z),\qquad
 R_p(U)=[z^p]\{x(U+z)-(\zeta(z)+s(U,z))^2\}.
$$
These are rational functions of $U$, integral on the good special fiber away from $O$. The chord with formal second argument starts with $-1/z$ and zero constant. Its coefficients are obtained by inverting $x(z)-x(U)$ after factoring $z^{-2}$. The formal parameter $t(z)$ and its inverse are $p$-integral in the degrees used here, including $p+2$, by the strict Lubin–Tate comparison whose first logarithmic denominator occurs at degree $p^2$. The coefficients of $\zeta(z)-1/z$ of degree less than $p$ are integral by $\zeta'=-x$. The constant of $\zeta(z)+s(U,z)$ is zero, so its square in degree $p$ uses no coefficient of degree $p$. The addition law for $x(U+z)$ is integral along the open curve away from $O$. These observations give the claimed integrality. At each original torsion point outside $O$, the pure holomorphic jet is precisely
$$
 \frac1{p!}\partial^p\mathcal P(U)
       = R_p(U)-2 e_U S_p(U)-2B_pe_U .
 \tag{4}
$$
This follows by expanding $E_1^*(U+z)=e_U+\zeta(z)+s(U,z)-c\bar z$.

The coefficient of the last summand itself has an actual denominator:
$$
 pB_p\equiv-\binom{2m+1}{m}(-d^2)^{m+1}\pmod p .
 \tag{5}
$$
To see this, $pB_p=-[z^{p-1}]x(z)$. In this coefficient one can change variables to $t$ in the residue $x(z)\,dz/z^p$. The factor $(t/z(t))^p$ is $1+O(t^{4p})$ in characteristic $p$, while $x$ has a double pole. Thus it gives the same coefficient as $x(t)\omega_E/dt$ in degree $p-1$. More precisely, the change of variables uses coefficients only through $p+2$, for which the integral comparison just noted applies. This coefficient is the $p$th power of the constant of $C(x\omega_E)/dt$ at $O$, with $C$ the absolute Cartier operator. In the polynomial $x(x^3-d^2x)^{2m+1}$ the coefficient of $x^{p-1}$ is $\binom{2m+1}{m}(-d^2)^{m+1}$ and the degree is below $2p-1$. Writing $x\omega_E=x(x^3-d^2x)^{2m+1}dx/(2y^p)$ gives (5). The coefficient in (5) is nonzero. The entire $B_p$ summand of (4) nevertheless contributes exactly zero to (3) because $\sum n_Te_{-T}=0$.

### The remaining actual supersingular function

Use the single-pole rational function $Z$ of [the bottom logarithmic coordinates](R1082-two-logarithmic-coordinates-of-the-original-supersingular-unit-and-the-fixed-cartier-coefficient.md), in the original frame. In the residue field, $dZ=\omega_E$, $Z/a=t^{-p}+t/a+O(t^2)$ with $a=-m!(2m+1)!\,d^{-(p+1)/2}/(4(3m+2)!)$ a unit, and $Z(T)/a=e_T^p$ on the tame torsion. Define on the whole special fiber
$$
 L_p(U)=R_p(U)^p-2\,\frac{Z(U)}a S_p(U)^p .
$$
In particular the actual remaining trace and its differential satisfy
$$
 ([z^p]K(z))^p=\frac12\sum_T n_T L_p(-T)\ \ \text{in the residue field},
 \qquad dL_p=-\frac2a S_p^p\omega_E .
 \tag{6}
$$
The $p$th powers and determinant frames here concern the same original curve, and the sum is over its entire odd Robert divisor.

There is just one pole of $L_p$, at $O$, of exact order $p^2+p-1$. For details use a variable $u$ in the good parameter $t$ at $O$. The top polar terms of $S_p,R_p$ are respectively $(-1)^p u^{-p-1}$ and $2(-1)^p u^{-p-2}$. They can be read before reduction in the complex logarithm coordinate, which has the same leading term as $u$: $[z^p](u+z)^{-2}=(-1)^p(p+1)u^{-p-2}$, and $[z^p]((u+z)^{-1}-u^{-1})^2=(-1)^p(p-1)u^{-p-2}$. Lower Laurent terms cannot give a higher polar order; the leading terms are units after reduction. $S_p$ is even and $R_p$ odd under inversion. Hence $R_p-2u^{-1}S_p$ has pole order at most $p$. In the perfection of the Laurent series field put $e=(Z/a)^{1/p}=u^{-1}+a^{-1/p}u^{1/p}+\cdots$. The term $-2(e-u^{-1})S_p$ now has pole of exact fractional order $p+1-1/p$, strictly bigger than $p$. Raising to the $p$th power proves the assertion. Its differential in (6) also excludes a universal scalar multiple of $Z$ up to a $p$th power, since $S_p$ is nonconstant.

Combining (1) and (6) with the bottom logarithmic formula, failure of whole usual finiteness forces the right hand side of (1) at $k=p$ to lie in $p\mathcal O$ for this original conductor and period. In an individual ideal summand the residue identity $\bar\alpha=\alpha^p$ holds for a $p$-unit Gaussian generator, but the complex infinite sum does not admit termwise reduction by this argument. Equations (4)–(6) measure precisely the rank-one central cancellation and the distinct function still evaluated on the finite original marks. They give integrality of the full normalized coefficient. The later full-local-row theorem shows that its value modulo $p$ on this specified packet is always zero for sufficiently large inert $p$.