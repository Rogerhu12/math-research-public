# R2119 — Exact unsigned neighbor trace and the next factor of two


**原量词与新结论。** 固定同一非CM原曲线 \(E/\mathbf Q\)，\(S\ne\varnothing\) 为它实际出现的互异异常素 \(p>37\) 的集合，\(Y_S\) 为既有复合邻点定理在自己的有理扭曲群 \(C_S(\mathbf Q)\) 上的带号和。本稿确定此前公式中实际无号对应的整数 \(a_p\)，并精确判定已除 \(2^{|S|}\) 后能否再除一次二：
\[
 Y_S\in 2^{|S|+1}C_S(\mathbf Q)
 \quad\Longleftrightarrow\quad
 \exists p\in S:\ p\not\equiv5\pmod{12}.
\]
若所有 \(p\equiv5\pmod{12}\)，原点自由部分饱和指数的二赋值恰为 \(|S|\)，包括 \(J\) 为有理立方与整数的情形。若存在其它余类，本稿只证明这一次额外可除性，不声称所有更高二次幂深度。经典 eta、Hecke 与模四系数计算是本公式的输入；新登记的是它们对原几何无号对应及原带号点的精确消费。

For the [original divided neighbor sums](./R2119-exact-two-power-division-of-the-genuine-neighbors-and-isolated-primes.md), let $a_p$ be the rational integer by which the unsigned order-$p$ correspondence acts on $C_*:y^2=x^3-1728$ when $p=1\bmod6$. For $p=5\bmod6$ the map is zero, and we use $a_p=0$. For all primes $p>3$ these integers are the Frobenius traces of $C_*/\mathbf F_p$. In particular
$$
 \frac{a_p-p-1}{2}\text{ is odd }\quad\Longleftrightarrow\quad p=5\bmod12. \tag{1}
$$
Thus the original squarefree signed sum $Y_S$ is divisible in its own rational group by $2^{|S|+1}$ if and only if $S$ contains a prime outside $5\bmod12$. When all primes of $S$ are $5\bmod12$, the $2$-primary index in the saturation of its rational free line is exactly $2^{|S|}$ for every original $J$. No height hypothesis is used.

## 1. Differential of the unsigned correspondence

Put $Q=e^{2\pi i\tau}$ and take
$$
 \varphi(\tau)=
 \left(\frac{E_4(\tau)}{\eta(\tau)^8},\,
       \frac{E_6(\tau)}{\eta(\tau)^{12}}\right)
 \in C_*(\mathbf C).
$$
The opposite convention for the original $c_6$ changes $\varphi$ everywhere by the same inversion. The Eisenstein identity $E_4^3-E_6^2=1728\eta^{24}$ gives the curve equation. The formulas for $Q\,dE_4/dQ$ and $Q\,d\log\eta/dQ$ give
$$
                    \varphi^*\frac{dx}{2y}
                        =-\frac{\eta(\tau)^4}{6}\frac{dQ}{Q}.                \tag{2}
$$
For $p=1\bmod6$ the unsigned sum applied to $\varphi(\tau)$ consists exactly of $\varphi(p\tau)$ and the $p$ terms $\varphi((\tau+6j)/p)$ for $0\le j<p$. Here the sixth roots are those of the geometric correspondence. At the multiplicative subgroup the factor is $p^2\eta(p\tau)^4/\eta(\tau)^4$. Quotient differential transport multiplies its $c_4,c_6$ by $p^4,p^6$ relative to their usual values at $p\tau$. At the fully étale subgroup obtained by $S:\tau\mapsto-1/\tau$, the eta quotient becomes $\eta(\tau/p)^4/\eta(\tau)^4$. The two multipliers from $\eta(-1/\tau)^4=-\tau^2\eta(\tau)^4$ cancel; the factor $p^2$ cancels the scaling by $p^{-2}$. Translating the source by $6j$ introduces no eta multiplier since $\eta(\tau+6)^4=\eta(\tau)^4$. The $6j$ run over all étale labels modulo $p$. These computations give the stated marked terms on the discriminant-one curve with their original signs.

Pull back (2) through the sum, using additivity of invariant differentials and the integer multiplication already proved. Substitute $\tau=6z$ to obtain the ordinary weight-two Hecke normalization
$$
 a_p f(z)=p f(pz)+\frac1p\sum_{j=0}^{p-1}f((z+j)/p),
 \qquad f(z)=\eta(6z)^4.                                                     \tag{3}
$$
In particular $a_p$ is the coefficient of $q^p$ in $f$, as its coefficient of $q$ is one. For $p=5\bmod6$ this coefficient is zero directly from the product expansion, as required.

## 2. The geometric Frobenius normalization

The character $\xi$ of $\eta^4$ in weight two on $\mathrm{SL}_2(\mathbf Z)$ factors through $\mathrm{SL}_2(\mathbf Z/6)$. Indeed its generator values are $\xi(T)=e^{2\pi i/6}$ and $\xi(S)=-1$. The sign character modulo two sends each of $S,T$ to $-1$. Reduction modulo three followed by $\mathrm{PSL}_2(\mathbf F_3)=A_4\to A_4/V_4=C_3$ sends $S$ to $1$ and $T$ to a generator. Choose its complex embedding to make the product send $T$ to $e^{2\pi i/6}$; this gives $\xi$ on both generators. In particular $\xi$ is trivial on the inverse images of $\pm I\bmod6$.

If $\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\in\Gamma_0(36)$, its action on $6z$ is by $\left(\begin{smallmatrix}a&6b\\c/6&d\end{smallmatrix}\right)$, which is $\pm I\bmod6$. Thus $\varphi(6z)$ gives a nonconstant morphism $X_0(36)\to C_*$ over $\mathbf Q$. Its coordinate functions are meromorphic at cusps by the transformation formulas; they have rational expansions at the rational cusp $\infty$, so the morphism on the canonical model descends to $\mathbf Q$. It sends that cusp to $O$. The genus formula gives genus one: the projective modular index is $72$, there are $12$ cusps and no elliptic points. Equivalently $\sum_{d\mid36}\varphi(\gcd(d,36/d))=12$, with $\varphi$ here Euler's totient. Therefore $\operatorname{Jac}X_0(36)$ is isogenous over $\mathbf Q$ to $C_*$, and (2) is its one-dimensional space of cusp differentials. By the Eichler–Shimura congruence relation at $p\nmid36$, the normalized $q^p$ coefficient is the Frobenius trace of this Jacobian, hence of $C_*$ itself. This applies also for $p=5\bmod6$. All assertions about (1) can alternatively be obtained from the following direct coefficient calculation alone.

## 3. An independent parity calculation without reduction of a modular curve

With $q=e^{2\pi iz}$,
$$
 f(z)=q\prod_{j\ge1}(1-q^{6j})^4
       \equiv q\prod_{j\ge1}(1-q^{12j})^2 \pmod4.
$$
For $p=7\bmod12$ its coefficient is consequently zero modulo four, as is $p+1$. For $p=1\bmod12$, put $n=(p-1)/12$. By Euler's pentagonal number identity, the coefficient at $p$ modulo four is the signed sum over ordered pairs $(k,l)\in\mathbf Z^2$ satisfying
$$
  n=k(3k-1)/2+l(3l-1)/2,\qquad
  (6k-1)^2+(6l-1)^2=2p.
$$
There are exactly eight ordered signed representations of $2p$ by two squares. To see this, factor $2p$ in $\mathbf Z[i]$; $2$ ramifies and $p$ splits into two distinct nonassociate conjugate primes, with either choice and four units. Its two coordinates in each representation are odd and nonzero, are not divisible by three since $2p=2\bmod3$, and cannot have equal absolute values. For either ordering of their absolute values there is exactly one sign choice at each coordinate giving $-1\bmod6$. There are exactly two resulting pairs $(k,l)$, interchanged by permutation and so carrying the same sign $(-1)^{k+l}$. Their sum is $2\bmod4$, again $p+1\bmod4$. The same congruence follows geometrically since all three roots of $x^3-1728$ lie in $\mathbf F_p$ for $p=1\bmod6$ and therefore $4\mid\#C_*(\mathbf F_p)$.

For $p=5\bmod6$, $a_p=0$, so $(a_p-p-1)/2$ is odd precisely for $p=5\bmod12$. This proves (1). For an original $S$, the [torsor identity, §§6–7](./R2119-exact-two-power-division-of-the-genuine-neighbors-and-isolated-primes.md) gives $Y_S=2^{|S|}Z_S$ with $Z_S$ twice rational if one factor in (1) is even. When all the factors are odd, the same proof gives $Z_S$ of odd free index, including at cube $J$. The asserted equivalence for $Y_S$ follows in the free quotient and hence for rational divisibility as stated. The computation only tests this next factor of two.


## References and verification of normalization

The correspondence formula used above is the Eichler–Shimura relation on the Jacobian at a prime not dividing the level: the reduction of \(T_p\) is the sum of Frobenius and its transpose, equivalently Frobenius plus Verschiebung. See J. S. Milne, [*Modular Functions and Modular Forms*, version 1.31](https://www.jmilne.org/math/CourseNotes/MFc.pdf), Theorem 10.3 and §11 (especially the genus-one calculation). The source explicitly records good reduction of \(X_0(N)\) for \(p\nmid N\). It is used here only at \(N=36\), after the explicit morphism and genus computation above. The two rational cusp expansions fix the rational model and the sign of the normalized form; no unspecified quadratic twist of the coefficient system is inserted.

The differential in (2) follows directly from
\[
 Q E_4'=(E_2E_4-E_6)/3,\qquad Q\eta'/\eta=E_2/24:
 \quad Q(E_4\eta^{-8})'=-E_6\eta^{-8}/3 .
\]
Dividing by \(2E_6\eta^{-12}\) gives precisely \(-\eta^4/6\). The source's geometric normalization of the multiplicative and étale subgroups was checked separately before applying \(T_p\). The genus-one quotient, the direct modulo-four pentagonal calculation, and the full rational two-torsion at \(p\equiv1\pmod6\) give independent agreement of the parity. This is not an enlargement of the completed scan of original exceptional primes.

完整源稿：global 的 497245c1092c2bfcb5aad097e3400d2e63324c74，blob 93e33bfe4faeb6dcf1e848b813a5a61b59236a97。root 全文复核 eta 的 S/T 乘子、\(X_0(36)\) 的属、对应的微分归一化及两平方表示计数；原多重二除法依赖已正式证明的 [R2119](./R2119-exact-two-power-division-of-the-genuine-neighbors-and-isolated-primes.md)，不另假设饱和或缺失的有理半点。
