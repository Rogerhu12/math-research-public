# The two logarithmic coordinates of the original supersingular unit and a fixed lower-degree coefficient for the next critical value

**2026-12-01 后续结论。** [完整通常局部行的证明](R1082-the-true-finite-local-row-forces-both-low-coefficients-of-the-original-mixed-critical-series-to-vanish.md) 已证明：本原曲线秩至少为二所强迫的消失，实际上对每个充分大的惰素数都给出 $[z^p]K\equiv[z^{2p-1}]K\equiv0\pmod p$，无需假设通常 Sha 无限。本文的整格与 Cartier 比较保持有效；文末曾提出的第 $p$ 项单位路线已关闭。下一项须使用带整极项修正的完整组合，不能忽略 $[z^p]K/p$。

**已证明。** 在原曲线的超奇异一次分裂域中，完整 $\omega^p$ 单位格的两个对数坐标满足一个模 $p^2$ 的合同，其指数在下面明确算出。原全部 Selmer 过大时，两个新的真实高权临界数受整除约束。它们的首位由同一个合同联系。其中权 $p^2+p-1$ 的剩余值可降为一个固定的 Weierstrass 函数表达式的第 $p$ 项，全程保留原 $2,137$ 除子。不假设此固定表达式的相应项在无穷多个 $p$ 处非零。

Let $E=E_d:y^2=x^3-d^2x$, $d=137$, $I=\mathbf Q(i)$, and take a sufficiently large good $p\equiv3\bmod4$. Write $q=p^2$, $N=q-1$, $\mathcal O=\mathbf Z_{p^2}$ and $k=\mathbf F_q$. Use $t=-x/y$ and $\omega_E=dx/(2y)$, with $\omega_E/dt$ equal to $1$ at $O$. The complex variable $z$ is defined by $\omega_E=dz$, so $t=t(z)=z+O(z^5)$. Use the complete odd Robert function $g=G/G\circ[-1]$ with the conductor of $E$ and the fixed smoothing ideal $(n_0)$, $n_0>1$ congruent to $1$ modulo the tame modulus and $6$. Write
$$
 h_j=j[z^j]\log g(\exp_E z)
     =24 f^j(n_0^2-n_0^j)(\Omega_d^+)^{-j}L(\bar\psi^j,j)
       \qquad(j>1\text{ odd}).
 \tag{1}
$$
Here $P_{\mathfrak f}$ is represented by $\Omega_d^+/f$ and the chosen good invariant differential gives the real lattice generator $\Omega_d^+$. This is the classical logarithmic derivative formula in [Rubin, §7, Theorem 7.22](https://swc-math.github.io/aws/1999/99RubinCM.pdf) or [Dee, Theorem 4.3.1](https://arxiv.org/pdf/math/9901155) for $G$, doubled by the odd quotient. The derivative $h_1=0$ is the rank-two central vanishing. All the factors relating $h_j$ to the original critical number are $p$-units for $j=p,q,q+p-1$: modulo $p$, $n_0^j\equiv n_0$, and the excluded primes are fixed.

### The complete local lattice

The Frobenius endomorphism on the good $\mathbf F_p$-fiber satisfies $\mathrm{Fr}_p^2=[-p]$. Thus on the formal curve $[-p]t\equiv t^q\bmod p$. The strict Lubin–Tate comparison for uniformizer $-p$ gives a coordinate $w=t+O(t^2)$ over $\mathcal O$ in which $[-p]w=-pw+w^q$ and $[\delta]w=\delta w$ for $\delta\in\mu_N$. Here strict means derivative $1$; the logarithms consequently have the same frame. Take $w_0^N=p$ and $F=I_p(w_0)$. This is the actual completion of the first division field and $P$ is the point corresponding to $w_0$. Let $\sigma$ act on $I_p$ by unramified Frobenius and fix $w_0$. For a principal unit $u$ of $F$ set
$$
 A(u)=p w_0^{-1} e_\omega\log u,\qquad
 B(u)=p w_0^{-p} e_{\omega^p}\log u.
$$
The two idempotents in this formula use the actual scalar action on $F$, with $e_{\omega^i}=N^{-1}\sum_{\delta\in\mu_N}\delta^{-i}\delta_{\rm Gal}$. Thus $A,B\in I_p$. The two coordinates on the scalar-extended $\omega^p$ branch are $(A(u)^\sigma,B(u))$, extended $\mathcal O$-linearly on the tensor factor. Both transform by $\delta^p$. The principal-unit logarithm is injective on this branch since its possible $p$-power torsion has cyclotomic character $\omega^{p+1}$.

The exact image of this coordinate map is
$$
 \{(a,b)\in\mathcal O^2:a\equiv(1+p)b\bmod p^2\}.
 \tag{2}
$$
To verify it, the units $1+c w_0^j$, $j\ge1$, $c\in\mu_N$, topologically generate the principal units by successive removal of their residues. In the logarithm their monomial of index $l$ has valuation contribution in coordinate $i=1,p$ equal to $1+s-v_p(l)$ if $jl=i+sN$ (and it contributes zero for the other exponents). For $i=1$, modulo $p^2$ only $jl=1$ and $jl=p^2$ can contribute; for $i=p$ only $jl=p$ can contribute. Indeed $v_p(l)\le v_p(i+sN)$, and for $s\ge p$ it is bounded by $\log_p(i+sN)<s-1$ when $p\ge11$. For $2\le s<p$ the indices $1+sN,p+sN$ are prime to $p$. At $s=1$ the second index $p+N$ is prime to $p$. In the term $jl=q$ only $j=1,p$ give nonzero contributions modulo $p^2$. Hence $j=1$ gives $((1+p)c^p,c^p)$, $j=p$ gives $(pc,pc)$, and other $j$ give $(0,0)$ modulo $p^2$. For $j=N+1$ and $N+p$ with $c=1$, the actual units are $1+p w_0$ and $1+p w_0^p$; their vectors are respectively $(p^2,0)$ and $(0,p^2)$ modulo $p^3$. This follows from the same logarithm (each power $l$ now carries an additional $p^l$). These last two vectors span $p^2\mathcal O^2$ by the unit determinant after division. Together the vectors give (2). It follows that the two integral coordinates are $b$ and $(a-(1+p)b)/p^2$.

### Three critical weights on the same row

Let $a_j=j[w^j]\log g(U(w))$, where $U(w)$ is the original point with parameter $w$. Then $a_j\in\mathcal O$ since these are coefficients of the logarithmic derivative of an integral unit series. For $u=g(P)$ the two coordinates before applying $\sigma$ are
$$
 A=p\sum_{s\ge0}\frac{p^s a_{1+sN}}{1+sN},\qquad
 B=p\sum_{s\ge0}\frac{p^s a_{p+sN}}{p+sN}.
 \tag{3}
$$
These series converge. Put $r=q+p-1$. The Lubin–Tate logarithm is
$w+\lambda_qw^q+O(w^{2q-1})$, with $\lambda_q=((-p)-(-p)^q)^{-1}$, as follows from applying it to $[-p]w$ and using equivariance under $\mu_N$. Composition with the characteristic-zero $z$ series and $h_1=0$ give
$$
 a_1=0,\qquad a_p=h_p,\qquad a_q=h_q,\qquad
 a_r=h_r+r\lambda_q h_p .
$$
In particular $h_r$ is integral, since $h_p\in p^2\mathcal O$ by [the whole residual Selmer bound](R1082-one-highest-critical-value-bounds-the-whole-residual-selmer-group-at-a-supersingular-gaussian-prime.md). Formula (3) becomes
$$
 A\equiv h_q,\qquad B\equiv h_p+p^2h_r/r\pmod{p^3}.
$$
Indeed terms of index $s\ge2$ have valuation at least $3$, and the correction $p^2\lambda_q h_p$ also does. [The actual first-division global-unit calculation](R1082-the-two-elementary-divisors-of-the-actual-first-supersingular-isogeny-transfer.md) gives $e_{\omega^p}g(P)\in p^{d_p-1}U$, where $d_p=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$ and $U$ is the scalar-extended true unit module. Norm and localization give the same containment in the local lattice (2). Since $d_p\ge2$, it follows that
$$
 h_q\in p^2\mathcal O,\qquad
 \frac{h_q^\sigma-h_p}{p^2}\equiv h_r/r\pmod p .
 \tag{4}
$$
If $d_p\ge4$, then $h_q\in p^3\mathcal O$ and $h_r\in p\mathcal O$, since in this case $A,B\in p^3\mathcal O$ and $h_p\in p^4\mathcal O$. In particular a unit $h_r$ excludes this case. The two added tests have the exact common coordinate (4).

### A Cartier calculation with the fixed rational divisor

Let $\operatorname{div}(g)=\sum n_T[T]$, supported on nonzero tame torsion. Oddness gives $n_{-T}=-n_T$ and order-two points have coefficient zero. Put $e_T=E_1^*(T)$, the algebraic completed zeta value in the original lattice, and let $\zeta(z)$ be the holomorphic Weierstrass zeta Laurent series for this lattice. The two have distinct meanings: the numbers at torsion use the completed function, whereas the Laurent series has leading term $1/z$, derivative $-x(z)$ and Gaussian transformation law $\zeta(iz)=-i\zeta(z)$. Define the fixed series
$$
 K(z)=\sum_{\{T,-T\}}n_T e_T\,\frac{x'(z)}{x(z)-x(T)}
                 -\zeta(z)\frac{d}{dz}\log g(\exp_E z).
 \tag{5}
$$
The first sum is independent of the representatives. With $p=4m+3$, $h=2m+1$, put
$$
 a=-\,\frac{m!h!}{4(3m+2)!}\,d^{-(p+1)/2}.
$$
This is a $p$-unit. Then for all sufficiently large primes under consideration
$$
                      h_r\equiv a\,([z^p]K(z))^p\pmod p.               \tag{6}
$$

Here are the details of the two local changes of variables. The single-pole calculation on $E_1$ gives an odd rational function $Z_1$ in characteristic $p$ with sole polar term $a_1t_1^{-p}$, differential $\omega_1$, addition error $a_1s_1^p$ for the chord slope, and $Z_1(T)=a_1E_{1,E_1}^*(T)^p$ on the tame torsion away from $O$. Here $a_1=-m!h!/(4(3m+2)!)$ denotes a scale, not the previously indexed derivative coefficient. Transport by $\varphi(x,y)=(x/d,y/d^{3/2})$ and put $Z=Z_1\circ\varphi/\sqrt d$. The scaling of the differential, chord and zeta values gives, in the original frame,
$$
 dZ=\omega_E,\quad Z=at^{-p}+O(t),\quad
 \Delta Z=a s^p,\quad Z(T)=a e_T^p,\quad Z(iU)=iZ(U).
$$
No other negative Laurent term occurs since $dZ$ is regular and all other negative orders are less than $p$; oddness removes the constant. These assertions are independent of the choice of the square root of $d$.

Write $C$ for the absolute Cartier operator with $C(\sum b_jt^jdt)=\sum b_{pj+p-1}^{1/p}t^jdt$. The fixed log differential $\eta=d\log g$ is Cartier invariant. It is regular at $O$ and its coefficient starts at degree at least two because $h_1=0$ and $g$ is multiplicatively odd. Thus $C(Z\eta)$ is regular at $O$. Its only possible pole there would be simple, with residue $a[t^{p-1}](\eta/dt)=0$ before taking the $p$th root, since $C\eta=\eta$ and $\eta/dt$ has zero constant. Elsewhere it has only simple poles and its residue at $T$ is $a^{1/p}n_T e_T$. Consequently $\sum_{\{T,-T\}}n_T e_T=0$ in the residue field. This is also an exact identity in the fixed coefficient field, by reduction at infinitely many good inert primes. The two differentials in
$$
 C(Z\eta)=a^{1/p}\sum_{\{T,-T\}}n_Te_T\,d\log(x-x(T))
 \tag{7}
$$
have the same residues and are both invariant under $[-1]$. Their difference is a holomorphic invariant differential under $[-1]$, hence zero in odd characteristic. This removes the possible holomorphic scalar on the entire curve.

In the reduction of the completed local ring $dw=\omega_E$. Indeed writing the invariant differential of the Lubin–Tate group as $c(w)dw$ with $c(0)=1$, the equation $c(-pw+w^q)(1-pw^{q-1})=c(w)$ reduces to $c(w^q)=c(w)$, whence $c=1$. Thus $H=(w-Z)^{1/p}$ exists in the Laurent series field with leading term $-a^{1/p}t^{-1}$. Through degree strictly less than $p$ one has
$$
                           H=-a^{1/p}\zeta(z(t))+O(t^p).
 \tag{8}
$$
The truncated Laurent series on the right is integral: its differential is $-x(t)\omega_E$, and integration of its regular part at exponents strictly less than $p$ introduces no $p$ denominator. Its characteristic-zero addition law has error the chord $s$. To check (8), take the formal addition difference. The reduction of the Lubin–Tate group law has no nonlinear terms of total degree less than $q$, by its logarithm in characteristic zero. Hence $\Delta H+a^{1/p}s$ has total order at least $p$. Upon adding the zeta addition law the proposed difference is a regular series, additive up to total order $p$. Its type under $i$ is $-i$, because $w,Z$ have type $i$ and $i^{1/p}=-i$. Its linear coefficient vanishes since $t$ has type $i$. A regular series with no constant or linear term additive up to degree $p-1$ vanishes through that degree: its first nonzero term $c t^j$ for $2\le j<p$ would contribute a mixed binomial with nonzero coefficient in degree $j$. To use the truncated zeta addition law, take the characteristic-zero identity through homogeneous degree $p-1$ before reduction; the regular tails past that bound do not enter and the possible simple Laurent poles cancel. This proves (8) with the indicated precision.

Finally the residue formula for the coefficient $a_r$ gives
$$
 a_r=[t^{r-1}](\eta/dt)(t/w)^r.
$$
Modulo $p$, $(t/w)^q$ is $1$ in the range needed, since $t/w=1+O(t^4)$ by $i$-equivariance. Since $r=q+p-1$, Cartier and the identity $r=p(p+1)-1$ give
$$
 a_r^{1/p}=[t^p]\, (t/w)\,C(w\eta)/dt.
$$
Here $C(w\eta)=C(Z\eta)+H\eta$. By (7) and (8) the differential on the right hand side is exactly $a^{1/p}K(z)dz$ to the required order: the discarded $O(t^p)$ in $H$ is multiplied by an $O(t^2)$ log differential. Also $w=z(t)+O(t^q)$ at these low degrees, by the strict logarithm comparison. In the resulting coefficient residue $K(z)dz/(z(t)t^p)$ change to $z$. The factor $(z/t(z))^p$ is $1$ through the required range after reduction. The expansions $t(z)$ and $z(t)$ needed through degree $p+1$ are integral, either from the strict Lubin–Tate comparison below degree $q$ or by integrating the Gaussian differential. The simple principal parts of (5) cancel, by the sum of residues above and the order of $\eta$. This proves (6), as $a_r-h_r=r\lambda_q h_p$ vanishes modulo $p$.

In particular failure of finiteness on the original supersingular branch forces $[z^p]K(z)$ to vanish modulo $p$ (using the same parity implication $d_p\ge4$ as in the supersingular bound). Formula (5) contains only one fixed zeta function and the complete original rational divisor. The later full-local-row theorem proves that this particular coefficient always vanishes for sufficiently large inert primes; the proposed unit test at this index is therefore closed.