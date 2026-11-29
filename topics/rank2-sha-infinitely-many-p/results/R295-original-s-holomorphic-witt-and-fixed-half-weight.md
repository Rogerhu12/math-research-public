# R295 续卷：原 S 的全纯 Witt 读数与固定半权

承 [负射线与整球面卷](R295-original-s-negative-rays-and-integral-sphere-readers.md) §§50–56，固定同一 E₁₇、原 S、物理周期和原通常全 Selmer 输入。本卷登记完整证明；无穷多个素数的实际非零性仍未证明。§57原稿待恢复取回，先登记独立的§58。

### 58.58. 同一原 S 的固定半权 unary theta、热变换及惰性整除算子

**已证明。**

### 58.1. 原物理线丛与固定代数 Fourier 向量

取 E₁₇ 的原 Néron 微分 dz、σ 和 Ω>0，按 R295§39 的物理周期 Λ=Ω∞ O_K，Ω∞=sΩ，s=(1−ω)⁻¹。设 τ=s，y=Im(τ)。因 (1−ω,1) 是 O_K 的整基，Λ=Ω(Z+τ Z)。令 D=34、γ=πD/(2y)。原 S=σᴰx²P₄(x³) 是 O(DO) 的代数有理函数乘 canonical section 在该解析标架的整个截面。它的最低项 s₆z⁶=z⁶，除 6|m 外 s_m=0；其所对应的代数截面至多有共同的标量，不改变下文的射影坐标。等边格的准周期准确为 η(λ)=π·barλ/area(Λ)，其正则线性分量因三次 CM 旋转而为零。σ 的半字符消于偶次D。于是
$$
 F(x)=e^{-\gamma x^2}S(\Omega x),\quad
 F(x+1)=F(x),\qquad
 F(x+\tau)=e^{-\pi iD\tau-2\pi iD x}F(x).
$$
不将 τ 的格错换为具有不同实尺度的生成元。实周期展开及第二乘子给
$$
 F(x)=\sum_{\mu\bmod D} c_\mu\theta_\mu(\tau,x),\qquad
 \theta_\mu(z,x)=\sum_{r\equiv\mu(D)} e^{\pi izr^2/D+2\pi irx}.
$$
具体地，普通 Fourier 系数满足 a_{r+D}=exp(πiτ(2r+D))a_r，故存在这些常数；偶性给 c_μ=c_{−μ}。

在同一截面空间作用
$$
 T_1F(x)=F(x+1/D),\qquad
 T_2F(x)=e^{\pi i\tau/D+2\pi ix} F(x+\tau/D).
$$
其 D 次幂均为恒等，T₁T₂=ζ_DT₂T₁；T₁θ_μ=ζ_D^μ θ_μ，T₂θ_μ=θ_{μ+1}。这是两个实际 D 挠点的 theta group lift。经 O(DO) 的前述解析识别，选每个挠点的一个代数线丛同构 lift（在有限代数扩张上作），再取一个代数 D 次根，使其 D 次幂恒等。代数与解析 lift 之比是标量，因两个 D 次幂均一，比在 µ_D，故准确的两个解析算子都由代数算子给出。T₁ 的简单 1-特征线有代数基 e₀；置 e_μ=T₂^μe₀。解析 θ₀=c e₀ 给所有 μ 的 θ_μ=c e_μ，用的是同一 c。原代数 S 在 e_μ 基下的坐标均代数，故有 **同一个** C∈C× 和同一数域中的 a_μ 使 c_μ=C a_μ。可固定 C 使一个非零的 a_μ=1。此结论先于 s₆ 的归一。置
$$
 k=\tfrac12,\quad a=\frac1{2D},\qquad
 f(z)=\sum_{r\in\mathbf Z} a_{r\bmod D}\,q^{a r^2}.
$$
正定偶格的标准一维 theta 变换（Poisson 求和）使固定分量组在 metaplectic Weil 表示上变换。取一个固定充分深、含实际 metaplectic 乘子的 tame level，各分量都是权 k、同一乘子的全纯形式。其 q 展开参数可取 q 的一个固定根，θ=q d/dq 对它仍用实际有理指数；其它尖点为固定有限 Weil 线性组合。取一个平方 Hodge 纤维的代数基，其平方是原微分。扩数域及排有限素，可令曲线、此模型、cusp、原 CM 标记、半 Hodge 基及所有 a_μ 整，所用帧可逆。亦可在所有幂次均消去半权乘子的固定有限覆盖上使用同一论证。

### 58.2. 热变换、所有阶乘与唯一公共周期

对小复 T，普通热算子作用于每个 exp(γ x²+2πirx)。令 u=4γT/Ω²；准确结果为
$$
 \left.e^{(T/\Omega^2)\partial_x^2}e^{\gamma x^2+2\pi irx}\right|_{x=0}
 =(1-u)^{-1/2} \exp\left(-\frac{4\pi^2 r^2T}{\Omega^2(1-u)}\right).
$$
起初对小正实 T 用标准实 Gaussian 卷积并完成平方（可由直接积分推出），再解析延拓；在充分小复邻域中原 r 和每阶导数的局部一致收敛由原 exp(−πyr²/D) 控制。因而
$$
 \sum_{n\ge0}\frac{(2n)!}{n!}s_{2n}T^n
 =C(1-u)^{-k} f\left(\frac{\tau-\bar\tau u}{1-u}\right).
 \tag{1}
$$
设 δ_l=(2πi)⁻¹∂_z−l/(4π Im z)，迭代每次升权2，记 δ_k^[n]。将右侧按 u 展开，系数是 C (τ−barτ)^n(2πi)^n δ_k^[n]f(τ)/n!。这可由将 Taylor 展开代入 Δz=(τ−barτ)u/(1−u) 后用二项式系数逐项核算。因 $(\tau-\bar\tau)(2\pi i)=-4\pi y$，这里保留负号。故
$$
 (2n)!s_{2n}
 =\mathsf A (2D)^n
 \left(\frac{2\pi i}{\Omega}\right)^{k+2n}
 \delta_k^{[n]}f(\tau),
 \qquad \mathsf A=C\left(\frac{\Omega}{2\pi i}\right)^k .
 \tag{2}
$$
所有平方根固定一次，换平方 Hodge 基只改一个固定代数单位/标量；不随 n 个别选。这里 n! 在等式两边抵消，(2n)! 保留。

用 e=E₂/12、Y=(4π Im z)⁻¹。E₂*=E₂−12Y 是几乎全纯的真 weight2，原 τ 等价于三次椭圆点，故 E₂*(τ)=0。令 (v)_{\underline j}=v(v−1)…(v−j+1)。
$$
 F_n(f)=\sum_{j=0}^n (-e)^j {n\choose j}
        (k+n-1)_{\underline j}\,\theta^{n-j}f.
 \tag{3}
$$
θY=Y²给 δ^[n] 的同一展开但以 Y 代 e。将 Y=e−(e−Y) 代入后，这是关于真weight2形式 e−Y 的多项式，各项系数全纯。比较变换律，因 1/(Im z) 的多项式展开唯一（逐次取反全纯导数），每个系数各自是相应权的真全纯形式。另一 cusp 对 f 的斜线变换同算，得全纯尖点展开。常数项是 (3)，权 k+2n；该论证不假定它是简单 Serre 导数迭代，例如 F₂=∂_{k+2}∂_k f−k E₄f/144。又 F_n(τ)=δ^[n]f(τ)。其 Fourier 系数全部代数。同一 (2πi/Ω)^{k+2n}F_n(τ) 是这个全纯代数形式在原标记 (E₁₇,dz) 和选定平方 Hodge 基的代数值：Tate 微分为 dζ/ζ=2πi dx，而 dz=Ω dx。由 n=3 且 6!s₆≠0 可知 (2) 的公共 $\mathsf A$ 是固定非零代数数。于是排除有限个额外素后，它在所有选择的有限位为单位。此处只用同一原截面和固定数域。特别 (1) 给 f 在 τ 恰零三阶，故 θf(τ)=0。

### 58.3. 惰性全局模 p² 的单行读数

取 R303 原惰性范围 p≡11 mod12（尤其 p≡23 mod144），排除前两节固定坏素，n=(p+1)/2。用同一 tame level 的 H=E_{p−1}，q(H)=1+p h，h 是 p 整 q 展开。令
$$
 {\cal T}=H\theta f-\frac{k}{p-1}(\theta H)f,\qquad
 U_p=\frac{F_n(f)-a^{n-1}{\cal T}}p .
 \tag{4}
$$
T 是 Rankin–Cohen 一阶算子，权 k+p+1=k+2n，两个非模部分严格抵消。T(τ)=0 因 f 与 θf 均零。n<p，k+n−1=p/2，(3) 每个 j≥1 项都有因子 p。又 (ar²)^n≡a^{n−1} a r² mod p，含 r=0 和 p|r。因此 U_p(q) 整，由固定好水平几何连通分量的 q 展开原则，U_p 是全局整截面。可取 √ω 的固定代数模型／根栈，p 奇且所有 Tate cusp 宽度可逆；或张量乘固定同乘子逆形式后在不消失的局部标架应用同一原则。所有判断使用同一标记 CM 点，未在超奇异处把 q 级数当数代入。

设 q_p(r)=(r^{p−1}−1)/p 对 p 单位 r。化 (4) 模 p 的准确 q 式为
$$
 \begin{split}
 \overline{U_p}(q)={}&a^n\sum_{p\nmid r}a_{r\bmod D}r^2 q_p(r)q^{a r^2}
 -a^{n-1}\left(h\theta f-\frac{k}{p-1}(\theta h)f\right)\\
 &-\frac12\sum_{j=1}^n{n\choose j}(j-1)!\,e^j\theta^{n-j}f\pmod p.
 \end{split}
 \tag{5}
$$
对非单位 r，(r^{p+1}−r²)/p≡0，且 r=0 在此差为零；第二行 j=n 的 θ⁰f 必保留所有 r 包括 r=0 和非单位。(p/2)_{\underline j}/p ≡(−1)^{j−1}(j−1)!/2 给第二行符号。

以 U_p(A) 表示 (2) 同一代数框中的真正求值，则在特征零即有
$$
 s_{p+1}=\mathsf A\,(2D)^n \frac{p}{(p+1)!}\,U_p(A).
 \tag{6}
$$
所有乘子均为 p 单位，故原 s_{p+1} 的单位性等价于指定 $\overline{U_p}(A)\ne0$。这是 **已除 p** 的读数。R303(28)–(29)给 J′_p(0)/p≡α_{p+1}/(34pc) modp、s_{p+1} 单位直接保证 usual full Sha(E₁₇/Q)[p∞] 有限。R295§40 (I14) 后的原手证给 p=23 时 s₂₄≡14 mod23，校准它没有因 rank2 自动消失。原 (p+1)!s_{p+1} 的首 p 因子则确实自动。这里未证明 (5) 在指定点对无穷多 p 非零；真实 J′ 的有理非零亦可发生于非单位层。式 (6) 允许在同一原来源上继续这两个不同精度的问题。

已用原来源：R301(1)–(2)，R303(28)–(29)，R295 §§39–41。本稿一维 Poisson、heat 与 CM 导数明确按物理尺度重推。可比较 F. Rodriguez Villegas, On the Taylor coefficients of theta functions of CM elliptic curves（1993-11-24 作者稿），§§2.2–2.3，https://frvillegas.github.io/pdf/frv-cm-theta.pdf 。该文的五条 Gross 曲线乘积公式及 ordinary 插补不用于这里的 E₁₇ 惰性非消失。
