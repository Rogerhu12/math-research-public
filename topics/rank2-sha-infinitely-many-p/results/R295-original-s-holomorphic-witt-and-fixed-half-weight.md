# R295 续卷：原 S 的全纯 Witt 读数与固定半权

承 [负射线与整球面卷](R295-original-s-negative-rays-and-integral-sphere-readers.md) §§50–56，固定同一 E₁₇、原 S、物理周期和原通常全 Selmer 输入。本卷登记完整证明；无穷多个素数的实际非零性仍未证明。§57原稿待恢复取回，先登记独立的§58。

## 58. 同一原 S 的固定半权 unary theta、热变换及惰性整除算子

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

### 59.59. 固定半权读数的原物理 Picard–Fuchs 局参及 Hasse 全进位

**已证明。**

### 59.1. 同一个原 CM 矩阵的代数尺度

承 R295 的固定半权热变换，f 权 k=1/2，T 是原物理热变量，D=34，u=2πDT/(Im(τ)Ω²)。在原标号三次CM点选定固定有限扩域，以等边纤维的六次代数变标将族写成
$$
 {\cal E}_t:\quad y^2=P=4x^3-3tx-1,\qquad e=dx/y .
$$
固定 tame 标记、半权根及原初等同构后，f 在 e 的平方根框下是固定代数函数 germ f₀(t)（在这固定族的有限 tame 覆盖上）。排除固定有限素后，其 t 展开的所有系数在当地整：在 t=0 的固定整点 tame 标记为有限étale、归一化的Hodge平方基可逆，整局部环在 t 的完备化为 O[[t]]。原 f 有三次精确零，t 是真正的一阶参数。

族的周期满足 $(1-t^3)Y''-3t^2Y'-7tY/16=0$。一个在特征零可直接求导核对的 de Rham 凭据为
$$
 16\big((1-t^3)\partial_t^2-3t^2\partial_t-7t/16\big)\frac{dx}{y}
 = d_x\left(\frac{56t x^4-30t^2 x^2-20t x-6}{y^3}\right).
$$
令
$$
 A={}_2F_1(1/12,7/12;2/3;t^3),\quad
 B=tV,\quad V={}_2F_1(5/12,11/12;4/3;t^3).
$$
代入微分方程或其递推即见它们为 (1,0)、(0,1) 两组起始条件的解。其 Wronskian $W=AB'-BA'=1/(1-t^3)$。

令 $\omega_1,\omega_2$ 为在固定标记下 e 的两周期，$\omega_2(0)=\tau\omega_1(0)$。原格 $ \Omega(\mathbf Z+\tau\mathbf Z)$ 与本族只差固定代数微分尺度。族同构 $t\mapsto\zeta_3t,(x,y)\mapsto(\zeta_3^{-1}x,y)$ 诱导原标记的 CM 矩阵。它在周期双向量的两条复特征协向量为 $(-\tau,1)$、$(-\bar\tau,1)$，因为第一条杀原特征周期列，第二条为其共轭。故 $L_-=\omega_2-\tau\omega_1,\ L_+=\omega_2-\bar\tau\omega_1$ 各自是 $t\mapsto\zeta_3t$ 特征解。$L_+$ 有非零常数，因而 $L_+=L_+(0)A$；$L_-(0)=0$，且两个周期线性独立（等价于 t 在 0 一阶非平凡、原族 j 有确切三次零及标记局参），所以 $L_-=\ell B,\ell\ne0$。令 $v=B/A$，则热公式中的实际盘参数 $u=L_-/L_+=\kappa v$，并且
$$
 (1-u)^{-1}=\frac{A(t)\omega_1(0)}{\omega_1(t)} .
$$
乘 $f(\omega_2/\omega_1)=(\omega_1(t)/(2\pi i))^k f_0(t)$ 取消整个移动周期。因而存在固定非零常数 K 和 $\beta=\kappa\,\operatorname{Im}(\tau)\Omega^2/(2\pi D)$，使对每个 j 有
$$
 \frac{(2j)!}{j!}s_{2j}=K\beta^{-j}C_j,\qquad
 C_j=[v^j]\,A(t(v))^{1/2} f_0(t(v)).
 \tag{1}
$$
$\kappa$ 未称为代数。$A,B$ 有理、$v=t+\cdots$，故所有 $C_j$ 落在同一固定数域。原 $s_6=1$ 且 $s_{12}=-988\cdot17/105\ne0$（R303）。取 (1) 的 j=6 与 3 的比，证明 $\beta^3\in\overline{\mathbf Q}^{\times}$，故 $\beta,K$ 均为固定非零代数数；扩一次数域、排固定有限素即可使二者在所有相关有限位均为单位。没有按 p 或 j 改标度。

### 59.2. 原惰性首窗与实际 Hasse lift

对 $p\equiv11\bmod12$，$d=p+1,n=d/2$。换局参于 Cauchy 余式给任意 $j\ge0$
$$
 C_j=[t^j] f_0(t)W(t) A(t)^{k+j-1} V(t)^{-j-1}.
$$
取 $j=n$，$k+n-1=p/2$，故
$$
 C_n=[t^n]\ G(t)\big(A(t)/V(t)\big)^{p/2},
 \qquad G=f_0 W V^{-3/2}.
 \tag{2}
$$
在 $0\le3i\le n$ 的窗中，两超几何展开的 $(2/3)_i,(4/3)_i,i!$ 分母均为 p 单位；两解首系数1。所有使用的对数次数小于 p，半次幂以1为首项。于是
$$
 C_n\equiv [t^n]G+\tfrac p2[t^n]G\log(A/V)\pmod{p^2}.
 \tag{3}
$$
(1) 及固定半权稿证明 $v(C_n)\ge1$，除 p 后才与 $s_{p+1}$ 相差单位。此处保留两个固定级数的共同相消。

令 $m=(p-11)/12$，在特征零取真的 Hasse 多项式代表 $[x^{p-1}]P^{(p-1)/2}$。令其线性 t 项为 $h_1t$，直接多项式展开中 $h_1$ 为 p 单位。除 $h_1t$ 后所得 $V_H$ 等于
$$
 {\cal V}(p,t),\qquad
 {\cal V}(w,t)={}_3F_2(2/3-w/3,\,5/12-w/12,\,11/12-w/12;\ 
                         2/3,\,4/3;\ t^3).
$$
确实若选择 $4x^3,-3tx,-1$ 的次数为 $a,b,c$，则
$b=1+3i,\ a=4m+3-i,\ c=2m+1-2i$。相邻系数比为
$$
 \frac{(i-4m-3)(i-m-1/2)(i-m)}
 {(i+2/3)(i+1)(i+4/3)}.
$$
故 $V_H$ 精确次数 $3m=(p-11)/4$；${\cal V}(0,t)=V(t)$。各项关于 w 是有理多项式，低窗的分母 p 可逆。令固定 $L(t)=\partial_w{\cal V}(0,t)$，则 $V_H=V+pL\bmod (p^2,t^{n+1})$。代入 (2) 给
$$
 C_n\equiv[t^n]\frac{f_0 W}{V_H^{3/2}}
 \left(1+p\left(\frac{3L}{2V_H}+\frac12\log(A/V_H)\right)\right)
 \pmod{p^2}.
 \tag{4}
$$
$V_H\bmod p=V\bmod(p,t^{n+1})$ 是原真实 Weierstrass 族归一化的 Hasse，不是任意模拟多项式。V 的高尾从 $3(m+1)=(p+1)/4=n/2$ 起即可能贡献除 p 后的量，(4) 保留了它。固定 $G$ 中仍有非代数的逆半次周期，不能仅由 (2) 或 (4) 称 (3) 为某固定 proper 曲线的 Hasse–Witt 项。

### 60.60. 同一原 J′ 的临界周期覆盖、单一双负特征及第二留数

**已证明。**

### 60.1. 全部整数权与临界覆盖

用固定物理 PF 稿 (1)，$p\equiv11\bmod12$，排其固定有限坏素；$d=p+1,\ n=d/2,\ \pi^d=p$，在含所用常数的一个 p 进有限扩域 L 工作。若 $N=np^r$，则
$$
 D_r=\pi^{N-n}C_N=p^{(p^r-1)/2}C_N,\qquad
 v_p(D_r)=v_p\big(J_p(p^r)\big).
 \tag{1}
$$
事实上 R303(23) 给 $J_p(p^r)=(p^r)!(34c)^{-p^r}\alpha_{dp^r}$，$v(c)=-1$，R303(3) 的 $\alpha_{dp^r}/s_{dp^r}$ 是单位。由 PF(1)，$s_{dp^r}=K\beta^{-N}C_N\,N!/(2N)!$。$n,p^r,dp^r$ 中实际需要的三数 $np^r,p^r,dp^r$ 的 p 进数位和分别 $n,1,2$，Legendre 公式给总阶乘及 $c^{-p^r}$ 的附加估值为 $(p^r-1)/2$。原 $J_p$ 非恒零，$J_p(0)=0$，故 $vD_r\to\infty$，且 $J'_p(0)\ne0$ 当且仅当 $vD_r=r+O_p(1)$。任何单个有限 $D_r$ 非零均不替代这一斜率。

记 $A_\pi(X)=A(\pi X), V_\pi(X)=V(\pi X)$。它们为在单位闭盘的某严格邻域上收敛的整幂级数，以下写作 dagger。在 A,V 的第 $t^{3j}$ 系数中，每一 $p^e$ 层的两个分子 Pochhammer 的可除因子数各至少 $\lfloor j/p^e\rfloor$，分母中的 $j!$ 恰为此数，另一 Pochhammer 至多再多1。分母的有关整数至多 $3j+1$，因而两个系数皆有
$$
 v_p\ \ge-\lfloor\log_p(3j+1)\rfloor .
$$
若 $m=3j>d$，则 $m/d>\lfloor\log_p(m+1)\rfloor$：在 $m+1<p^2$ 直接，在更高范围只需查每级起点 $p^e-1$。当 $0<m\le d$，V 的分母 $3j+1$ 序列尚未遇到 p 的倍数；A 仅 $m=d$ 遇到一个，在分母 $3j-1=p$。此时分子的 $1,7\bmod12$ 两条序列第一次 p 倍数分别为 $11p,5p$，均超 $4d$。于是取 $b=p[t^d]A\in\mathbf Z_p^\times$ 得
$$
 A_\pi(X)\equiv 1+bX^d,\qquad V_\pi(X)\equiv1
$$
模 L 的极大理想。固定 $c_b^2=b$。选择的 $b$ 与 R303 原 sigma 首极 $c$ 不是同一符号。

### 60.2. 保原标号的整个仿射盘 Hensel 同构

以下 $u=v/\pi$ 是 PF 的 $v=B/A$ 经临界缩放；复热稿的 disk 参数已按 PF(1) 付了固定代数尺度。以 X 写精确模型
$$
 y_0^2=1+bX^d,\qquad u=X/(1+bX^d).
$$
在真 PF 临界盘 $t=\pi w$ 中 $u=wV_\pi(w)/A_\pi(w)$。求两者在同一 u 上的真正变元 $\chi(X)\equiv X$，所需方程是
$$
 \chi V_\pi(\chi)(1+bX^d)-X A_\pi(\chi)=0 .
 \tag{2}
$$
在 $\chi=X$ 的剩余解上，左边对 $\chi$ 的导数为 $1+bX^d-dbX^d=1$ 模极大理想。故存在唯一整 dagger 解。具体可选半径 $R>1$ 足够接近1，使初始误差和导数减1的 Gauss 范数仍严格小于1、两被代入级数在稍大半径收敛，并使隐式牛顿法在 $X+\varepsilon L\langle X/R\rangle$ 中收敛。高阶 Taylor 系数范数在 $R\downarrow1$ 时有界，初始严格小误差保证收缩；或先在单位 Gauss 环作有限步牛顿再略放大 R。解的常数为零，写作 $\chi=Xh$，$h\equiv1$。由 (2)
$$
 A_\pi(\chi)=(1+bX^d)hV_\pi(\chi),\qquad
 A_\pi(\chi)^{1/2}=y_0\sqrt{hV_\pi(\chi)} .
$$
平方根取真 $X=0,y_0=1$ 分支；$h(0)=V_\pi(0)=1$。整个右方的额外因子是统一 dagger 单位。在 $y_0=0$ 或 $X=0$ 仍是原仿射盘同构，不使用这两处的未经证实的 meromorphic continuation。

因 $f_0$ 在固定 t 盘整，$\pi^{-n}\sqrt{hV_\pi(\chi)}\,f_0(\pi\chi)$ 是原生成函数的同一变元下的 dagger 幂级数，除了显式 $\pi^{-n}$ 外无额外逐系数分母要求。对 $X\mapsto\zeta X,\ \zeta^d=1$ 作真角 n 投影，得到唯一
$$
 X^n\mathcal B_p(X^d)
  =\frac1d\sum_{\zeta^d=1}\zeta^{-n}\pi^{-n}
     \sqrt{h(\zeta X)V_\pi(\chi(\zeta X))}\,f_0(\pi\chi(\zeta X)).
 \tag{3}
$$
$\mathcal B_p$ dagger。原 $u\mapsto\zeta u$ 与此相同，因 $u=X/(1+bX^d)$。乘 $y_0$ 后，原 $u^{N}$ 系数恰为 $D_r$，因为 $N=np^r\equiv n\bmod d$，在 $u=0,y_0=1$ 真盘上 $w=\chi(X)$。特别 (3) 的 tame 角属于原曲线和该指定参数。

### 60.3. 固定乘法群上的初等微分与有界误差

令 $s=c_b X^n,\ T=s^2,\ y_0^2=1+s^2,\ z=y_0+s$。则 $y_0-s=z^{-1}$，$s=(z-z^{-1})/2,\ y_0=(z+z^{-1})/2$。原角 n 在变换 $s\mapsto-s$ 为负，截面的 $y_0$ 奇性在 $y_0\mapsto-y_0$ 亦为负；在 z 坐标相应的两个变换是 $z\mapsto1/z$ 与 $z\mapsto-1/z$。由
$$
 u^n=s/(c_b y_0^d),\qquad d s/y_0=d z/z
$$
（此行微分 d 与整数 $d=p+1$ 依位置区分）得真实一形式
$$
 \alpha=y_0X^n\mathcal B_p(X^d)\frac{du}{u}
      =P_p(T)\frac{dz}{z},\qquad
 P_p(T)=\frac{1-pT}{n c_b}\mathcal B_p(T/b).
 \tag{4}
$$
右侧是 **同一固定乘法群** 的 dagger 一形式，连 $z=\pm1,\pm i$ 也正则。其常数 Laurent 系数泛函为
$$
 {\cal C}(P)=[z^0]P\!\left((z-z^{-1})^2/4\right)
   =\sum_{j\ge0}(-1)^j\binom{2j}{j}P_j/4^j .
 \tag{5}
$$
dagger 衰减保证收敛。对于 $P(T)dz/z$，减去 ${\cal C}(P)dz/z$ 后逐项除非零 Laurent 指数即得 dagger 原函数，因为指数分母损失仅对数级。可选其常数为零，在 $z\mapsto1/z$ 反对称且在 $z\mapsto-z$ 对称。

基准形式 $\eta=dz/z=n c_b X^{n-1}dX/y_0$。在**原** $u=0,X=0,y_0=1$ 的 $u^{N}du/u$ 系数，由换参数取留数得
$$
 \eta_N=n c_b b^{l_r}\binom{N-1/2}{l_r},
 \qquad l_r=(p^r-1)/2 .
 \tag{6}
$$
因为 $N-1/2=l_r+p^{r+1}/2$，二项数为 $\prod_{i=1}^{l_r}(1+p^{r+1}/(2i))\in1+p^2\mathbf Z_p$。所以每个 r 的此具体槽是单位。原盘上 $X=X(u)\in u\mathcal O_L[[u]]$ 由 $X=u(1+bX^d)$ 得，$z^{\pm1}=y_0\pm c_bX^n$ 均有整系数。任一给定 dagger Laurent 函数在该盘的 Taylor 系数统一有下界：其各 Laurent 单项式有整系数，而前系数趋零并有统一下界。于是写 $\alpha={\cal C}(P_p)\eta+dG$ 后
$$
 D_r={\cal C}(P_p)\eta_N+N[u^N]G,\qquad
 v([u^N]G)\ge-O_p(1).
$$
由 (1)、(6)，必 ${\cal C}(P_p)=0$。这与原中央值零相符，不涉及尚待证的导数。确定的 G 是奇偶性如上的真正有界原函数。将其写成 $\sum_{j\ge1} g_{2j}(z^{2j}-z^{-2j})$，除以 $z^2-z^{-2}=4s y_0$ 后各项为在 $1+2T$ 的整 Chebyshev 多项式 $U_{j-1}$，系数仍指数衰减。因此
$$
 G=s y_0 Q_p(T),\qquad
 (1+2T)Q_p+2T(1+T)Q'_p=P_p,\qquad Q_p\text{ dagger}.
 \tag{7}
$$
$G$ 和 $Q_p$ 因所定的奇偶性唯一。再次用同一个 $du/u$，得
$$
 G\,du/u = \frac{1-pT}{n}Q_p(T)\frac{dz}{z}=c'_p\eta+dH,\qquad
 c'_p=\frac1n{\cal C}((1-pT)Q_p).
 \tag{8}
$$
同理 H 是有界 dagger 原函数。结合两次原盘系数关系，准确有
$$
 D_r=N\big(c'_p\eta_N+N[u^N]H\big),\qquad
 v([u^N]H)\ge-O_p(1).
 \tag{9}
$$
若 $c'_p\ne0$，对充分大 r 第一项有界且支配，$vD_r=r+v(c'_p)$；若 $c'_p=0$，则 $vD_r\ge2r-O_p(1)$。由 (1)，
$$
  J'_p(0)\ne0\quad\Longleftrightarrow\quad
 {\cal C}((1-pT)Q_p)\ne0 .
 \tag{10}
$$
此判据读原整数权、原固定 theta、实际 CM 周期矩阵及原标号的一条具体线，(6) 付清其读数。它没有把同一曲线另一处非零或整个空间非零当作所需结论。由 R303(26)–(27)，(10) 的非零足以保证通常 full Sha 初级有限。是否有无穷多个 p 使此**同一个**第二留数不为零仍待证。

### 61.61. 同一临界角的全正权整性、真半周期及真 Jacobi 配对

**已证明。**

沿固定半权 PF 与临界环面稿，$p=12l-1,\ d=p+1,\ n=6l,\ M=n-1,\ \pi^d=p$，本篇的 D=34 沿用原截面次数。

### 61.1. 全部原正权强迫整条角投影的内容

写 $k=2i+1$，$e(k)$ 为以 p 为基底相加 k 与 pk 的进位次数，$f(k)$ 为相加 $nk$ 与 $nk$ 的进位次数。R303(3),(23) 及 §59(1)，结合 Legendre 的数位和公式，直接给
$$
 v_p(p^i C_{nk})=v_p(J_p(k))+\frac{e(k)+f(k)-1}{2}.
 \tag{1}
$$
因为 $2s_p(k)-s_p(dk)=(p-1)e,\ 2s_p(nk)-s_p(dk)=(p-1)f$，而 $M=(p-1)/2$ 为奇数，$e+f=(s_p(k)+s_p(nk)-s_p(dk))/M\equiv-k\equiv1\pmod2$，故两者之和为正奇数。对 $C_{nk}=0$ 直接按同时零解释。真实解析形式的中心式为
$$
 {\cal B}_p(T/b)=(1+T)^{-(n+1/2)}
 \sum_{i\ge0}(p/b)^i C_{n(2i+1)}
             \left(\frac{T}{(1+T)^d}\right)^i .
 \tag{2}
$$
它在 T=0 是正式恒等，系数逐项有限；两边由原临界坐标 $u=X/(1+bX^d),T=bX^d$ 得出。结合 R301(21)、(1) 及整半负二项式系数，整个 ${\cal B}_p$ 具有 p 因子。若原 usual full Sha 在 p 失败，R303(6),(25),(27) 给同一 $\mathcal A\in T^4O[[T]]$ 及所有整数 $k\ge1$ 的 $vJ_p(k)\ge2(1+v_p(k))$。所以 (2) 整条系数和整个单位闭盘上的值均在 $p^2$，特别含 $T=-1$。前稿已证 ${\cal B}_p$ dagger，因此可在该点求值，不是把右边在 $-1$ 逐项相加。

### 61.2. 任意低角的边界首值

对 $0\le a<d$ 令
$$
 X^a{\cal B}_{p,a}(X^d)=P_a[\pi^{-a}
       \sqrt{h(X)V_\pi(\chi(X))}\, f_0(\pi\chi(X))].
$$
这里 $P_a$ 仍是原 $u\mapsto\zeta u$ 角投影。$h=\chi/X\equiv1\bmod\pi^3$，因为 §60(2) 的 Hensel 起步误差除首块 $bX^d$ 外，所有非恒系数的 $\pi$ 阶为正的 3 倍数。固定系数域可先取在当前 p 未分歧；下文除以 $\pi^a$ 并投影后各系数回到未分歧域：$\pi\mapsto\zeta\pi$ 与 $X\mapsto\zeta X$ 的相容性由 §60(2) 的唯一解给出。

记 $A_{<d},V_{<d}$ 为 t 次数小于 d 的截断。单位闭盘上
$$
 V_\pi(w)\equiv V_{<d}(\pi w),\qquad
 A_\pi(w)\equiv A_{<d}(\pi w)+b w^d V_{<d}(\pi w)\pmod{\pi^d}.
 \tag{3}
$$
既有全 j 估计排除 $m\ge2d$。V 在 $d\le m<2d$ 如分母遇 $2p$，分子 $11/12$ 序列早已遇 p，故仍整。A 的 $d+3j$ 块除以 $A_d$，相邻超几何系数比把原参数 i 移 $d/3\equiv1/3\bmod p$，于是恰为 V 的递推；V 的低窗递推分母可逆。这给 (3)。又 $h^p\equiv1\bmod\pi^d$，由 $h-1\in\pi^3$ 与 $3p>d$。因此在真 Hensel 式中 $\chi^d\equiv X^p\chi$，两边 $bX^d\chi V$ 消去，得
$$
 \chi V_{<d}(\pi\chi)\equiv X A_{<d}(\pi\chi)\pmod{\pi^d}.
$$
低阶段 $\pi\chi$ 是真 $\pi X=B/A$ 逆参至 $t^{d-1}$，平方单位取 $A_{<d}(\pi\chi)^{1/2}$；这里对应的是 $A(\pi\chi)$ 去掉的 $t^pB$ 块。故对所有 a<d，
$$
 {\cal B}_{p,a}(T/b)\equiv C_a\pmod p
 \tag{4}
$$
在整个 T 盘成立；模 $\pi^d$ 的误差除 $\pi^a$ 后阶数至少 $d-a>0$，又全部投影系数落在固定未分歧域，故误差被 p 整除。此式不把未经额外标号的 CM 编号乘入 $\mathcal B$。

### 61.3. 半周期及两个固定真实尺度的消去

为付清 PF 的标度，设 $\lambda^6=-68$。在固定物理六次变标下 $\omega_1(0)=\lambda\Omega$：确实取 $X=a x,\ Y=2a^{3/2}y$，$a^3=-1/68,\lambda=a^{-1/2}$，则 $dX/Y=\lambda\,dx/(2y)$。在 $t=0$，
$$
 \partial_t(dx/y)=\tfrac12 x\,dx/y-d_x(x^2/y).
$$
因 $x=\wp$，e 的导周期为等边格第二类准周期的负半，得
$\omega'_i(0)=-\pi\bar\omega_i(0)/(2\operatorname{Im}(\tau)|\omega_1(0)|^2)$（本行 π 为圆周率）。故 $L_-'(0)=\pi i/\omega_1(0)$，$L_+(0)=2i\operatorname{Im}(\tau)\omega_1(0)$，以及
$$
 \beta=\frac1{4D\lambda^2}.
 \tag{5}
$$
固定 $\beta^3$ 的先前低权论证无需 Legendre 符号；(5) 是本处比较两个实际单位的加强。

$b=p[t^d]A$ 在 $\mathbf F_p$ 中可直接化为
$$
 b\equiv-9\left(\frac{(5l-1)!}{(4l-1)!(l-1)!}\right)^2
 \equiv-9l^2 4^{-2l}\binom{4l}{2l}^2.
 \tag{6}
$$
第一步在 $(2/3)_{4l}$ 末项 $p/3$ 取出 p，以 $1/12,7/12,2/3\equiv l,7l,8l$ 展开；互补阶乘 $(p-1-m)!m!\equiv(-1)^{m+1}$ 给
$-3((5l-1)!/((4l-1)!(l-1)!))^2/(4l)$，而 $4l\equiv1/3$。第二步用
$(M-j)!/M!\equiv(-1)^j4^j j!/(2j)!$ 分别在 $j=l,2l$。R301(5) 付 $pc\equiv-4^{-2l}\binom{4l}{2l}$。故若 $X_*^d=-1/b$，有 $(X_*^n pc)^2\equiv16\,4^{-2l}$。

对 $0\le a<M$，R301(16)–(18) 的真 $G=e^{-34cz^d}A_{\mathrm{section}}$ 给 $\alpha_{2a+d}-34c\alpha_{2a}$ 整，因 $2a+d\le2d-4$、起阶6及 $R=p^{-1/(2p)}$ 余项界。由 §59(1)、R303(3)，
$$
 C_{a+n}\equiv
 \frac{-2D\,pc\,17^{d/6}\beta^n}{M!}
 \frac{(-1)^a C_a}{\binom M a}\pmod p .
 \tag{7}
$$
所用 $(d+2a)!/(p(2a)!)\equiv-(2a+1)$，及
$(2a+1)a!/(a+n)!\equiv2(-1)^a/(M!\binom M a)$ 在此明确的 $a<M$ 范围成立。端点 $a=M$ 有 $(a+n)!=p!$，不能施用后一单位式，但实际 $C_M=C_{M+n}=0$，因为 $3\nmid M,M+n$。乘上实际边界的 $X_*^n$，令
$$
 W=-2D(X_*^n pc)17^{d/6}\beta^n/M! \pmod p.
$$
Wilson 给 $M!^2\equiv1$。由 (5),(6)，
$$
 W^2=64D^2\big[\beta\,17^{1/3}4^{-1/6}\big]^d
    =64D^2(8D)^{-d}\equiv1 .
 \tag{8}
$$
括号在选择所需根后与 $(8D)^{-1}$ 差六次根单位，$12\mid d$。这不是把随 p 变化的一般 Hodge 单位误当成小高度数。

### 61.4. 有限域 Jacobi 权和边界

取 $\omega_2:\mathbf F_{p^2}^{\times}\to\mu_{p^2-1}$ 为同一 Teich 标记。对奇 $j=2a+1\bmod2d$，设 $\chi_j=\omega_2^{-(p-1)j/2}$，其在 $\mathbf F_p^\times$ 上为 Legendre 字符 $\eta$，置 $K_j=\sum_{\mathrm{Tr}(x)=1}\chi_j(x)$。迹零非零线的和为零，分迹求和给 $K_j=\tau_{\mathbf F_{p^2}}(\chi_j)/\tau_{\mathbf F_p}(\eta)$，所以 K 是代数整数，各复共轭绝对值均 $\sqrt p$，且 $K_jK_{j+d}=p$：这里 $pj\equiv d-j$ 且 $x\mapsto x^p$ 保迹一集合，故 $K_{j+d}=\overline K_j$。

在低半 $a\le M$，有 $K_j\equiv\binom M a\bmod p$。可直接令 $Y=1/x$，则 $Y^p-Y^{p-1}-1=0$ 的 p 个简单根对应迹一；幂指数 $N=(p-1)j/2=pa+M-a$。其正幂和母式是 $z/(1-z-z^p)$，所以
$[z^N]=\sum_{r\le(N-1)/p}\binom{N-1-(p-1)r}{r}$。
$a<M$ 时 Lucas 化为 $\sum_{r=0}^a\binom{M-a-1+r}{r}=\binom{M}{a}$；$a=M$ 时上限 $M-1$、仅 $r=0$ 非零。高半由精确乘积得估值1。因而 (7) 局部配对的逆二项系数正是 $K_j^{-1}$。此配对目前支付真临界半角盘上的整首剩余。把它做成同时适用于所有数域共轭的**古典同源**迹，仍需同一 metaplectic p-line 向量的 Galois 符号；不可只将真实 $\sqrt{\alpha_C/(\pi X_C)}$ 的分支逐 C 自选。且 (7),(8) 本身不证明原第二留数非零。

## 62. 真实有限平坦 Heisenberg 饱和格与非零 Wronskian

**状态。** 本节证明原次数 $D=34$ 的饱和 $p$ 维截面空间具有本原整 Wronskian，并给出真实特殊纤维下降及统一 jet 界。它不把 $p+1$ 条分歧同源向量当成整基，也不声称原两个坏角已经迫使这些 jets 退化；该比较仍须另证。

取原 $E_{17}$ 的惰性好素 $p>D$，在其整数 DVR $R$ 上工作，必要时作未分歧扩张以标记素于 $p$ 的实际 $D$ 挠结构和相应驯框。记
$$
 L_j=\mathcal O_E(j[O]),\qquad H=H^0(E,L_{Dp}).
$$
正次数线丛的 $H^1$ 为零，所以 $H$ 是秩 $Dp$ 的自由整格且与特殊纤维基变换相容。下面的 theta lifts 均取原实际线丛的提升。

### 62.1. 真 D-theta 矩阵代数与饱和 p 格

两个实际 $D$ 阶提升的交换子为本原根 $\zeta_D^p$。第一个提升的 $D$ 个谱幂等元与第二个提升的循环作用给出全部矩阵单位，故整 $D$-theta 代数等于 $M_D(R)$。若与固定标准 $D$ 模型比较，须在第一个生成元中纳入 $p\bmod D$ 的重标；只有有限种重标，不将它遗漏。

以实际驯向量定义秩一整幂等元 $e$，令
$$
 W=eH.
$$
于是 $W$ 是秩 $p$ 的自由直和项，特别是饱和的。$p$ 挠与 $D$ 挠之间的 Weil 交换子恒为一，故完整有限平坦 $p$-theta 群保持 $W$。这一定义使用整矩阵单位，不使用分歧同源向量生成格的未知指标。

选 $R$ 上的不变微分及其对偶向量场，局部平凡化 $L_{Dp}$，对 $W$ 的任意整基取 $0,\ldots,p-1$ 阶导数的行列式。改变局部帧时，第 $i$ 行只增加低阶行并乘同一过渡函数，故得到全局截面
$$
 \operatorname{Wr}(W)\in H^0(E,L_{Dp}^{\otimes p}).
$$
改变整基只乘 $R^\times$，而前 $p$ 个阶乘均为单位。下面将证明此截面在模 $p$ 后仍非零，故确实本原。

### 62.2. Frobenius 水平线与特殊纤维的反对角行列式

在几何特殊纤维上写
$$
 F:\bar E\longrightarrow\bar E^{(p)},\qquad
 V:\bar E^{(p)}\longrightarrow\bar E,\qquad [p]=V\circ F.
$$
有 $L_{Dp}=F^*L_D^{(p)}$，使用其规范 Frobenius 联络，或等价地使用 $\ker F=\alpha_p$ 的线性化。同一线丛上的这两个线性化若有差，其差为 $\alpha_p\to\mathbf G_m$ 的几何点角色，而该角色必平凡。因此这一水平结构确与真 $p$-theta 作用相符。

$D$ 挠平移在 $F$ 后下降，故其实际提升与水平导数 $\partial$ 对易。超奇异性给出 $\partial^p=0$；整个 $H$ 的水平空间正是
$$
 F^*H^0(\bar E^{(p)},L_D^{(p)}),
$$
维数 $D$，在上述真实乘子下是 $D$-Heisenberg 的单重不可约模。秩一幂等元因此取出一条线：
$$
 \ker(\partial\mid\bar W)=k g_0,\qquad g_0=F^*s
$$
其中 $s$ 为目标 $D$ 次线丛的非零截面。这里尚未比较实际 CM 标记，所以本节不直接把 $s$ 写成原 $S$。

因 $\bar W$ 维数 $p$、$\partial^p=0$ 且核一维，$\partial$ 只有一个大小为 $p$ 的 Jordan 块。取 $\partial^{p-1}g=g_0$，则
$$
 g,\partial g,\ldots,\partial^{p-1}g
$$
为 $\bar W$ 的基。在 Frobenius 水平局部帧中，Wronskian 矩阵是 $(\partial^{i+j}g)_{0\le i,j<p}$；反对角线的一侧全为零，反对角线上全是 $g_0$。所以
$$
 \overline{\operatorname{Wr}(W)}=\pm g_0^p\ne0.
$$
任意从整基约化来的基与此基相差可逆矩阵，故这严格证明原整 Wronskian 的本原性，而非仅证明特征零线性无关。

### 62.3. 真 [p] 下降、特殊除子与统一 jet 界

通用纤维上，$E[p]$ 的平移保持 $W$ 与不变微分，因而保持 Wronskian 的零除子。每个平移轨有 $p^2$ 个点。其总次数为 $Dp^2$，故存在次数 $D$ 的有效除子 $Z$，使
$$
 \operatorname{div}(\operatorname{Wr}(W))=[p]^*Z.
$$
也可直接用有限平坦 $E[p]$ 的平移不变性沿 $[p]$ 作 Cartier 除子下降。上一段的本原性排除了整个特殊纤维的竖直分量，因而此下降与特殊纤维相容。

特别地，若某点处 $W$ 的 vanishing sequence 为
$a_0<\cdots<a_{p-1}$，则其 Wronskian 重数是
$$
 \sum_{i=0}^{p-1}(a_i-i)\le D.
$$
因此 $a_{p-1}\le p-1+D$，即每点截取至阶 $p-1+D$ 的通用纤维 jet 映射满秩。

特殊下降除子必须用真实 Verschiebung 写为
$$
 \bar Z=V_*\operatorname{div}(s).
$$
确实，在几何域上 $V$ 纯不可分、次数为 $p$，所以
$V^*V_*\operatorname{div}(s)=p\operatorname{div}(s)$，从而
$$
 [p]^*\bar Z=p F^*\operatorname{div}(s)
 =\operatorname{div}(g_0^p).
$$
这与上段算出的 Wronskian 完全一致；没有把 $[p]=V\circ F$ 默换成 $F^2$。

另外，$\bar W$ 无共同基点。若其基概形包含某几何点 $Q$，有限平坦 $E[p]$ 的不变性便迫使它包含整个 $Q+E[p]$，长度为 $p^2$。但任意非零截面的零除子次数仅为 $Dp<p^2$，矛盾。

**对原主问题的准确边界。** 以上给出真实饱和格、模 $p$ 非零的整行列式和统一 jet 界。仍须把原坏 $\Sha$ 给出的指定一个或两个角，连同实际同源向量和全部物理相位，送到足够多独立 jets，并核其到该饱和整格的指标。仅有坏角的 $p^2$ 内容，或 $p+1$ 条同源向量的形式关系，均不自行完成这一比较。

## 63. 真 Weyl–Cartan 整作用、原六阶 jet 与指定特征零矩阵元

**状态。** 对下面明确给出的无穷惰性素数，原饱和空间的指定有限 Cartan 矩阵元在特征零非零。这里没有证明它在指定 $p$ 位为单位，也没有把它与§60的第二留数或原 $J'_p(0)$ 等同；二者的实际比较仍开放。

沿§62取 $D=34$，并取临界相对逆 Frobenius 的实际标记源 $E^\star$，使特殊纤维的 $F:E^\star\to A$ 落在原 $S$ 所在的带标记目标。源上的两个 $D$ 阶 theta lifts 按真实 $\phi_C:E^\star\to E^\star/C$ 的标记运输；所有商在特殊纤维上成为同一带标记的 $A$。若同一基点的两个 $D$ 阶提升约化相同，其比在 $\mu_D$ 中又约化为一，因 $p\nmid D$ 故本来相同。这付清不同 $C$ 之间的规范一致性。以这些矩阵单位和原射影 theta 向量 $(a_j)$ 定义§62的饱和 $W$，于是其水平线是
$$
 g_0=F^*\bar S,\qquad \operatorname{ord}_O\bar S=6,
$$
首系数为单位。这里使用实际标记比较，而非从无标记曲线同构猜得该等式。

### 63.1. 规范 Weyl lifts 与严格的有限 Cartan 表示

令 $B$ 为 $L_{Dp}$ 在 $E[p]$ 上的交替完美 theta 交换子。对 $P$ 取覆盖 $P/2$ 的任意 theta lift $h$，利用对称刚性化定义
$$
 W_P=h([-1]h)^{-1}.
$$
标量在此相消；fpqc 地拼接得到整 Weyl lift，且
$$
 W_PW_Q=B(P,Q)^{1/2}W_{P+Q}.
$$
$1/2,1/4$ 均指在 $\mu_p$ 中唯一的相应幂根。

令 $T=\operatorname{Norm}^1(\mathbf F_{p^2}^{\times})$，$d=p+1$。其元素是原 CM $\mathcal O_K/p$ 的实际端同态，逐个定义于 $K$。对 $u\ne1$ 令
$$
 K_u=\frac{u+1}{u-1},\qquad
 A_u=\frac1p\sum_{P\in E[p]}B(K_uP,P)^{1/4}W_P,\qquad
 U_u=-A_u,\quad U_1=1.
$$
所有 $P$ 的完整和及群概形态射 $B$ 均 Galois 等变，故此构造对模型共轭自然；没有假定各个 $P$ 已经 $K$ 有理。

写 $c_u(X)=B(K_uX,X)^{1/4}$、$Y=(u-1)Q$，双线性与 $K_u$ 的反 Hermitian 性直接给
$$
 \frac{c_u(X+Y)}{c_u(X)}
 =B((u+1)Q,X+uQ)^{1/2}.
$$
代入 Weyl 乘法便得 $A_uW_Q=W_{uQ}A_u$。非零 $W_P$ 由非平凡交换子共轭而迹为零，所以 $\operatorname{Tr}A_u=1$。通用几何纤维的 $W$ 是不可约的秩 $p$ Schrödinger 模，因此两个这样的交织子只差标量。若 $u,v,uv\ne1$，
$$
 \operatorname{Tr}(A_uA_v)
 =p^{-1}\sum_PB((K_u+K_v)P,P)^{1/4}=-1.
$$
最后一步是完整二维范数 Gauss 和：$K_u+K_v$ 非零且反 Hermitian，指数为非零标量乘 $\operatorname{Norm}(P)$，每个非零范数的纤维有 $p+1$ 个点，故整个和为 $-p$。若 $v=u^{-1}$，该和为 $p^2$，迹为 $p$，于是 $A_uA_{u^{-1}}=1$。故 $U$ 是严格的 $T$ 表示，其角色在单位元为 $p$、其余为 $-1$，即 $T$ 的正则表示删去平凡角色。若使用经典 Weil 规范，需统一再作二次扭；下文始终用上面的 $U$ 规范。

### 63.2. 分布代数证明整性，不从形式分母判断

考虑整 Weyl 分布在 $W$ 上生成的代数 $\mathscr A\subset\operatorname{End}_R(W)$。特殊纤维的 $E[p]$ 是长度 $p^2$ 的局部群概形，可取 $T$ 线性参数
$x(uP)=ux(P)$（用 $p\nmid d$ 的平均线性化），写
$$
 W_x=\sum_{i=0}^{p^2-1}x^iD_i.
$$
$D_1$ 是 $\alpha_p$ 的水平导数，至多相差非零固定尺度。$\alpha_p$ 对 $B$ 为极大各向同性；$B$ 诱导
$\alpha_p\times(E[p]/\alpha_p)$ 的完美配对，而商的参数首项为 $x^p$。所以 $B$ 的 $xy^p$ 项非零，较低的 $xy^i$ 项为零。从
$W_xW_y=B(x,y)W_yW_x$ 取该系数得
$$
 [D_1,D_p]=c\,1,\qquad c\ne0.
$$
于是 $g_j=D_p^jg_0$ 满足
$D_1g_j=jc\,g_{j-1}$，$0\le j<p$，构成基。任何非零公共稳定子空间先含 $g_0$，再含所有 $g_j$，因此这些分布在几何特殊纤维生成完整矩阵代数。由矩阵元的等价描述，或先用 Burnside 再用 Nakayama，得
$$
 \mathscr A=\operatorname{End}_R(W).
$$
$U_u$ 将 $W_P$ 送至 $W_{uP}$，故正规化该完整整矩阵环。这样的正规化子必属于
$\operatorname{Frac}(R)^\times\operatorname{GL}_p(R)$，可由矩阵单位对稳定格的分类直接证明。又 $U_u$ 有有限阶，行列式赋值为零，因而标量的赋值也为零，最终
$$
 U_u\in\operatorname{GL}_p(R).
$$
定义式中的 $1/p$ 因此没有造成未核的整格损失。

### 63.3. 原六阶项给相邻 Cartan 特征的本位单位

在含 $\mu_d$ 的未分歧整环上，以切空间 Teichmüller 标号写
$$
 e_j=d^{-1}\sum_{u\in T}u^{-j}U_u.
$$
$U_uD_iU_u^{-1}=u^iD_i$，所以 $D_p$ 权为 $-1$。设 $g_0$ 权为 $g$，则上述基的权为
$g,g-1,\ldots,g-p+1$，恰缺 $g+1$。§63.1已证明只缺平凡角色，故 $g=-1$；经典二次扭规范下相应为 $g=d/2-1$。

取真实评价 $\ell=\operatorname{ev}_O$。$\ell(W_xg_0)$ 等于 $g_0(x)$ 乘一个在 $O$ 可逆的局部框，所以其首项为次数 $6p<p^2$ 的单位。故
$$
 \ell(D_{6p}g_0)\ne0.
$$
该向量的权为 $-1+6p\equiv-7\pmod d$。因此 $\ell e_{-7}\bar W$ 非零，准确地说原整评价在该特征线有本位单位值。

### 63.4. 用实际 tame 标记的 Galois 回返得到指定矩阵元非零

取充分大的素数
$$
 p\equiv23\pmod{144},\qquad p\equiv1\pmod{7\cdot17}.
$$
两模数互素且剩余类均与模数互素，CRT 与 Dirichlet 给无穷多个；它们惰于 $K=\mathbf Q(\sqrt{-3})$。此时
$v_2(d)=3$、$v_3(d)=1$，且 $7,17\nmid d$，所以 $-1,-7$ 都是本原 $T$ 特征。

置 $\delta=1+2\omega$。选择 $b\in\mathcal O_K$ 满足
$$
 b\equiv1\pmod{34\delta},\qquad
 b\equiv\delta\pmod4,\qquad b\equiv1\pmod p,\qquad
 \operatorname{Norm}(b)\equiv7\pmod d.
$$
兼容性可逐处核：$\delta\equiv1\pmod2$；$\operatorname{Norm}(\delta)=3$，在 $\delta+4z$ 中用模二满迹可将范数升为 $7\bmod8$；三处取 $b\equiv1\bmod3$，因 $7\equiv1\bmod3$。其余除 $d$ 的局部均未分歧，模素数幂单位范数由剩余域范数及逐级迹的满射给出。$p$ 条件与这些条件互素，最后由 CRT 同时取得。

取与原 CM Artin 约定相容的 $(b)$ 的 Galois 提升 $\sigma\in G_K$。原有限导子上的条件使 $\psi_{17}((b))=b$；因此 $\sigma$ 在 $E[68]$ 上按 $b$ 作用，在 $E[p]$ 上恒等，在 $\mu_d$ 上按七次作用。这里没有声称固定完整的 $68$ 标记域：其内含 $\mu_4$，而七次作用确倒转 $i$。

必须比较 $\sigma$ 与反线性特殊 Frobenius 的次序。两次序在 tame 标记上的差为 $\bar b/b$ 或其逆；它在模四为 $-I$、在模十七为 $I$，且行列式为一。在真实 $D=34$ 的有限 theta 分解中，十七块恒等；二块的 $-I$ 作用是二次 Fourier 后的 parity，送 $\theta_{2,j}$ 到同一标量乘 $\theta_{2,-j}$，而 $-j=j\bmod2$，故为射影恒等。这里保留完整 $2D=68$ 层：有限 Fourier 与对角二次生成元给出的同余核仅为中心标量，不能只凭 $D$ 层省略签名。

所以在原射影向量 $(a_j)$ 上，两次序相同。原物理 $S$ 及全部 theta 坐标同时共轭后，$O$ 处仍有六阶单位首项；于固定研究位上，对 $\sigma W$ 可重新应用§63.3，得到
$\ell^\sigma e_{-7}(\sigma W)$ 的本位非零值。再用 $\sigma^{-1}$，其 $\mu_d$ 上七次作用把该特征送回 $-1$，于是原实际矩阵元
$$
 \ell e_{-1}W\ne0
$$
在特征零成立。此处跨位传递的只是非零性；没有把另一位的单位误判为指定研究位的单位。

**尚未闭合的主门。** 原坏 $\Sha$ 的整 $p^2$ 内容本身不迫使该特征零矩阵元为零。§60的第二留数涉及完整实际横向 jets；必须给出它与该有限芯的精确比较，或沿原权射线给足够的统一赋值上界。单个有限 toric 矩阵元非零不替代 $J'_p(0)\ne0$。

## 64. 原有限 Cartan 线的半窗指标、两次原函数与同一负端全部高 jet

以下 q=p²,d=p+1,n=d/2，沿用§§58–63的原A、E★、D=34、射线、U_u及e_j。整DVR的估值估p为1。所有公式用原J、原热半权与实际CM临界盘；把相邻角或一项非零替换成J′均不合法。

### 64.1. 循环核线在饱和格的准确指标

在原CM形式群的LT整参数 x 选定生成元 P₀，写 ξ=x(P₀)、π=ξ^(p−1)，vξ=1/(q−1)，R(π)/R 全分歧次数d，可把严格LT框取为 π^d=p（换统一单位不改下证）。μ_(q−1) 的Teich作用在x上是真正标量。C=⟨P₀⟩在整模型由 x(x^(p−1)−π) 切出：x(vP₀)=[v]ξ，v∈F_p，右边为通用纤维全部简单点的精确Weierstrass首一多项式，次数p、quotient R(π)-自由；故是其有限平坦闭包，不从几何点替代非约化子群。对称Weyl lift在C上的B限制恒1，是忠实平坦的真正线性化；和原pullback的对称线性化相同（两者差为C-character且也保逆对称，故2-torsion的差在奇p核上平凡）。C-invariant线取一个primitive R(π)生成元v。其约化为ker D₁的g₀，可予以固定单位定首。写v=Σ_{j<d}π^j v^(j) modp；在R未分歧上模p的所有矩阵D_i系数因此固定，不从p个分歧向量取基。

沿本卷前文g_l=D_p^l g₀，次数以l排序。有限E[p]的参数环k[x]/x^q，W_x=Σx^iD_i。W_y W_x=B(y,x)W_x W_y对y在0求导，得 [D₁,W_x]=λ(x)W_x。λ经E[p]/α_p下降；这个α_p商的参数为x^p，T权p。λ同权，在x^p的1,…,p−1幂中只有首幂具有该权，且完美alpha-p配对给其系数c非零。因此 [D₁,D_i]=c D_(i−p)，负指数为0。由D₁g_l=lc g_(l−1)按(i,l)归纳，有 deg(D_i g_l)≤l+⌊i/p⌋：D₁施其上所得两项各低一，ker D₁仅g₀。由 (W_x−1)v=0 在 x^p=πx 中取x¹系数，再取π^j得
D₁ v^(j)+∑_{h=1}^j D_(1+h(p−1)) v^(j−h)=0。
对于1≤j≤(p−1)/2，归纳得deg v^(j)≤2j；h≥2的下标除p取整为h−1，故其项至多2j−h−1<2j−1。h=1项为D_p v^(j−1)。于是v^(j)的g_(2j)系数为(−1)^j/(2^j j!c^j)。这些均单位。e_(−1−2j)的特殊线为g_(2j)，准确的π阶为j；原式用整e_j时其modp固定，因j<d无污染。这给两个平方轨的各个rank-one Fourier指标，并不要求通用向量已饱和。

### 64.2. 源端两次 log Euler 原函数

R301(20),(24)给α_d∈p已足以使J(k)∈p²各k；因此原整B_n、B_0∈p²单独仅读首层。若J′=0，则J∈p²u²Zp⟨u⟩，因为Mahler h≥2项已都p²、h=1由导数零也p²。对a=n,0，将原角投影Φ_a=yX^a B_a(T/b)的 u 展开每一正幂系数除以其指数平方，常数选0。§61的奇偶carry给归一后对应B_a^(−2)的全部正式T系数p²整（u=X/(1+T),T=bX^d；a=0的常数由S(O)=0为零）。角n的两真留数均零，§60双次积分可取H=s yQ₂(T)，故B_n^(−2)是dagger，formal整性扩至整个闭盘。

角0须付另一点。取 y²=1+T,u^d=T/(b y^(2d))，Φ_0=yB_0，B_0(0)=0。Φ_0 dlog u是P¹_y的偶dagger函数乘dy（T因子消y=±1极），取奇dagger原函数G°；原u盘的G=G°−c,c=G°(1)。G dlog u在y=1无极，在y=−1,0的残数分别−2c/d、2c。若c≠0，减去相应dlog与dagger原函数，在y−1处的第二原函数含非零对数对。它的系数本应全p²有界，由原u盘除指数平方再代T=2(y−1)+(y−1)²得到。乘第N系数以N，令N=t p^(2r)，t=1,2；dagger部分趋零，两个极的单位(−2)^−N、(−1)^−N沿此列趋各自Teich的t次幂。两单位剩余不同，Vandermonde迫两残数均0。因此c=0；G dlog u亦为偶dagger函数乘dy，取奇dagger原函数H°。H°(1+V)−H°(1)全p²有界，且现在于V=−1收敛，给H°(1)∈p²。因此H°=y B_0^(−2)在全盘为p²dagger，可按此改原函数常数而不影响二次Euler读数。

### 64.3. 同一负端所有整数阶

在真CM边界令σ=(1+T)/X=1/u，X=X_*L(σ)，L(0)=1、L^d=1−σX_*L。各局部Taylor系数整，因d单位。若F_a(σ)=X^(a+1/2)B_a(T/b)，则 Φ_a=σ^(1/2)F_a。在原坏条件下，源端的两次原函数给
F_a=(σ∂_σ+1/2)^2 F_a^(−2)，    [σ^r]F_a∈p²(2r+1)² O  对每个r≥0。
只用J∈pu的一次源原函数时，同一证明给一次因子与下界p·(2r+1)（a=0只需一次奇原函数，常数不影响）。

为校准实际取样，记真C目标 t_C 的标记Hodge拉回为 α_C A_s=b_F B_t；反向两水平比 v_s v_t=γ，v_pγ=1。这两式来自同一个good reduction Frobenius的两项off-diagonal矩阵：在源与靶CM的两个水平de Rham基中，以一项读 A_sα_C，另一项读 B_sα_C，行列式有p因子。取边界 X_*, 带标生成元P，ζ=X_C/X∈μ_d，ζ̃²=ζ，以真实LT a=x(P)/ξ 的 ζ̃=a^{(p−1)/2} 标半根。ξ^{(p−1)/2}ζ̃√(b_F X_*)√(hV)(X_C) 是α_C的有标根，源常数可取未分歧公共扩张，Teich标随惯性等变，vP升标为(v/p)。置H_P(v_s)=√(A_sα_C) f₀(t_C)，则 α_C A_s=b_F πζ X hV 给
F_a(σ)=π^(−a)(b_Fπ)^(−1/2) d⁻¹∑_ζ ζ̃^(−2a−1) H_P((γ/π)σ/ζ)。
这是在每个边界盘的真解析恒等；有标取平方根后两边正是同一恒等，非对不同C独任符号。真源degree-Dp热β_(Dp)=β_D/p；故第r项是统一非零标量乘 (unit/π)^r (2r)!/r! 的第2r个物理椭圆系数，其中Cartan标为ζ̃^(−2a−1−2r)。

### 64.4. 负端单位与完整有号有限向量

取N=q^m，r=(N−1)/2，r≡0 mod d。对a=n，有t_-=√σ=y/(√X_*(1−y²)^(1/(2d)))，s²=y²−1，s_*²=−1。在该点η=dy/s原式给
η_N^−=Res t_-^(−N)η=X_*^(N/2)(−1)^r/s_* ·binom(N/(2d)−1/2,r)。
二项数等于∏_(i=1)^r(1−pN/(2di))∈1+p²。u=t_-^(−2)，故从原α=dG、G dlog u=c′η+dH得 D_N^−=[t_-^N]Φ=N(c′η_N^−+N H_N)/4。H_N一致有下界，因真dagger H在所选t_-盘系数有界；这一重标的逆以单位线性系数在整环中进行。因此若c′非零则vD_N^−=2m+O_p(1)，若c′=0则≥4m−O_p(1)。

精确有标q向量可在两端算。C_i斜线选i的CRT代表≡0 mod2D，商格θ_D((τ+i)/p,z)在θ_Dp的索引l为原a_(l mod D)乘ψ(i′l²)，i′为一次固定非零重标。竖线是√p θ_D(pτ,pz)，p因子为实际differential pullback。两种D标记对齐差的固定tame幺正单位、对角置换由2D的theta基付；在互素张量分解中p因子恰为 chirp（x∈F_p）或√p δ₀，最多乘p′根单位。平方的Hodge因子就是上述α_C，选同一有标根只再引进±。U_u是前篇由完整Weyl和定的严格规范；它将C线送至uC线，二次有限Gauss和给该二向量比例为p′根单位：在取和不退化时是 Gauss_ψ/√p 的符号倍，退化时是δ/常向量的对应式，两真Gauss绝对规范相同，且G_ψ²=(−1/p)p；与有标/tame根单位相乘仍p′。真实局部归一 w_P / (ξ a)^((p−1)/2) 约化为同一非零g₀，因为α_C/(b_FπX_C)=hV≡1，而 pullback靶线都是同一F*S。U_u g₀=u⁻¹g₀，故上述比例 U_u w_P/w_(uP) 的约化是 u^(−1−(p−1)/2)，p′根约化单射给恰为T二次。由此带权 ζ̃^(−d−1) 的全和落在 e_(−1)W，且两平方轨各自亦然；不将√p当作G_ψ。

完整有号向量本身非零。p+1个源有标线组成的(F_p^×,Legendre)-诱导函数空间，以有限chirp图 I_ψ 映到even Schr。改加性角色为ψ^v，v非平方，同时在源保原标。两图合核0：若斜线系数c_i、竖线c_∞同时入核，x≠0读遍这组c_i有限Fourier展开全部非零频，故c_i同常数c。x=0两式为pc+c_∞G=0与pc−c_∞G=0，G为固定tame p′根乘√p皆非零。源各标固定的±、有限tame根可同吸入c_i。选择固μ_(2d)与固定tame根而送μ_p至v次的Galois（p素于前导子），√p随之反号，因为i固定且G_ψ为√p的四次根单位倍。因此系数为ζ̃^(−d−1)的原非零向量若入一核即入两核，矛盾。记其真固定Dp节为h_g；它是e_(−1)上的非零向量，其O值非零由§63已证。因为r≡0 mod d，负端所有m恰读这个同一h_g。由数位和 r/d+(2r)/(q−1)−v((2r)!/r!)=m，取vρ=1/(q−1)得
c′≠0 ⇒ v(ρ^(q^m−1)[z^(q^m−1)]h_g(z))=3m+O_p(1)，
c′=0 ⇒ 此值≥5m−O_p(1)。
因此也是充要的两种增长情形。此处并非只用h_g(0)猜高阶jet。


## 65. 真实 Hermitian 临界覆盖与原 J′ 的第二个 compact 类

本文中的 compact class 是具有正确仿射光滑约化的 Hermitian 曲线在删去无穷点以后的普通 rigid/de Rham 上同调类，称 compact 因特殊完整曲线只删一个点，两种普通 H¹ 相同；并未断言 p³ 个自同构共有一条特征零完整光滑曲线好提升。

### 65.1. sigma 的唯一首壳

源仍为 j=0 的E★（允许固定单位缩放写成E₁₇），t=x^−1/2，dz=Σ c_k t^(6k)dt，c_k=17^k binom(−1/2,k)。记F(t)=log(σ(z(t))/t)。由 ζ'(z)=−x、ζ∼t^−1 得
[t^(6j)]F=(c_j−Σ_{k=1}^j c_k c_(j−k)/(6k−1))/(6j)。
令P₀为一条primitive p点的生成元，ρ=t(P₀)，vρ=1/(q−1)。ϖ^(p−1)=−p，vϖ=1/(p−1)。在闭单位X盘，p F(ρX)=βϖ X^d+ε(X)，β=(p[t^d]F)ρ^d/ϖ为单位，ε在某严格邻域收敛且其Gauss赋值严格大于vϖ。证明在m=6j<5q时，6j与6k−1均不可能中p²（最早各为6q、5q），且若二者都中p，则j≡0,k≡(p+1)/6 modp，j−k的首位>p/2，中央二项c_(j−k)带p。故所有系数v≥−1，m<d时整。m=d的唯一共振k=j给 p[t^d]F≡−c_(d/6)/d 不零。m>d时ρ^m已强于ϖ；m≥5q则用 1+m/(q−1)−2⌊log_p m⌋>1/(p−1)，在5q至p³及每个p幂起点核，且余量线性增长。故严格Gauss界可略放大半径，exp(ε)为整dagger单位。

真正的U=z(ρX)/ρ约化为X−X^q。R301(6)–(9)对高度二对数逐项给只有次数1,q可存留，q系数单位；t(P₀)=ρ正规化及z(P₀)=0使其为−1。改用ξ标记的LT参数，可令真Teich u在参数上严格线性：它与t之间为整互逆变换，固定线性单位；在临界缩放后≡同一X。此变换对F添log(t/t_LT)，在p倍后Gauss误差>vϖ，对唯一首壳也无影响。因U′≡1，有唯一整dagger Hensel换元≡X，把真U精确化为U=X−X^q；相应F的非首项照旧严格。可选Hensel等变，因为真CM Teich在LT参数使U(uX)=uU(X)，而规范X−X^q也如此。令Z^p=exp(p²F(ρX))，用Z=1+ϖY，除ϖ^p后约化
Y^p−Y=c X^(p+1)，c=(p²[t^d]F)ρ^d/ϖ^p 非零。
在有单位的统一标号下c^p=−c：p-Frob²在原Fp模型为[−p]，所以在原物理参数[p]的t^q首系数为−1，结合[p]t=p t+…和t(P₀)=ρ给ρ^(q−1)/p≡1（也可从实际q次log项p[t^q]z≡−1得出），(ρ^d/ϖ)^(p−1)≡−1而p[t^d]F∈F_p^×；若用统一线性单位，按同一标号重标。模型是y方向有限 étale 的光滑dagger曲线。U方向另外度q。含物理基点的局部支恰Z=exp(pF(ρX))，在U=0,X=0,Z=1的真小盘选取；在整闭盘只用有限覆盖，不把临界指数当作处处收敛。


**严格邻域上的真 Teich 作用与唯一标架。** 可将任一整形式局参按
\((q-1)^{-1}\sum_{a\in\mu_{q-1}}a^{-1}[a]^*t\)
平均，取得线性项一的整 LT 坐标 \(x\)，令 \(\xi=x(P_0)\)。真实 \(\mathcal O_{K_p}\) 形式自同态和坐标逆变换在 \(|x|<1\) 收敛；因 \(v(\xi)>0\)，可选共同 \(1<R<|\xi|^{-1}\)，使有限个 Teich 自同态都在 \(|X|\le R\) 严格收敛。物理 \(\rho=t(P_0)\) 与 \(\xi\) 同首项，真实 Néron 对数给 \(U(uX)=uU(X)\)。Hensel 唯一的 \(\chi\equiv X\) 满足 \(U(\chi(X))=X-X^q\)；\(u^{-1}\chi(uX)\) 满足同一方程，故 \(\chi(uX)=u\chi(X)\)，在略缩而仍大于一的邻域上成立。把坐标变换引入的 \(\log(t/x)\) 一并保留，写
\[
 E(X)=pF(t(\xi\chi(X)))-\beta\varpi X^d .
\]
此误差为 even、\(E(0)=0\)，Gauss 赋值严格大于 \(v(\varpi)\)。取 \(W=Z\exp(-E)\)，则精确 \(W^p=\exp(p\beta\varpi X^d)\)，物理 \(O\) 支的 \(W(0)=1\)。现在 \(t_u:(X,W)\mapsto(u^{-1}X,W)\) 字面保持方程和原 \(O\)；回到原 \(Z\) 框自动乘 \(\exp(E(u^{-1}X)-E(X))\)。额外乘非平凡 \(\mu_p\) 会改变原 \(O\) 支，故不存在自由常数。even 性保反演，midpoint 唯一性再给完整的 \(W_P\mapsto W_{uP}\)。中央 \(D\) 基是这个同一 \(W^D\)，不是只从特殊纤维臆定的 Teich 表示。

### 65.2. 完整Heisenberg与真正的正则微分

以真实 odd-p division polynomial ψ_p=σ(pz)/σ(z)^q（其固定首单位不影响比例）。若Q∈E[p]，Kummer方程及[p](P+Q)=[p]P给
Z(P+Q)^p/Z(P)^p=ψ_p(P)/ψ_p(P+Q)·(t(P)/t(P+Q))^q，
因为 exp(qF(t))=exp(F([p]t)) [p]t/(ψ_p(P)t^q)。ψ_p(P)/ψ_p(P+Q)的除子为q([−Q]−[O])，p([−Q]−[O])为主除子。所以可取一个真正Miller函数M_Q及常数，使此比为 [M_Q(P)(t(P)/t(P+Q))^p]^p。局部t的零极与M_Q相消，因子/逆在这个闭盘均dagger；乘之给Q在覆盖上的lift，p种选择差中心μ_p。它保持Y的整模型（任何选的Z′满足(Z′)^p=1+ϖ^p·整，Newton多边形给Z′−1∈ϖ），底层t→t⊕Q在X上约化X+a。全部p³个行动在几何特殊纤维仍彼此区分，中心Y↦Y+常数∈Fp。反演P↦−P，Z↦Z给canonical midpoint lift，从半点的lift作§§63–64对称差；中心固定及逆对称使所得lift的p次幂为1。对L_Dp的原截面w=σ(z)^(Dp)f_w(P)，覆盖上的真实函数是
h_w=Z^D t^(Dp) f_w(P)，
在原盘即w(ρU)。其平移为同式乘M_Q^D f_w(P+Q)/f_w(P)，所以正是原有限平坦Weyl群的实际表示，中心为D字符；对称规范唯一，不另许每Q独选标量。w→h_w dU为同一Heisenberg的等变映射。

定标 e^{D p F}= e^{η X^d}·dagger单位，η=Dβϖ（Hensel换元后的低壳差也在指数严格收敛区内）。故中央D部分的de Rham就是在X直线上的Dwork算子 ∇=∂_X+dηX^(d−1)。写Z₀表示中央D的formal指数部门，其规范dZ₀/Z₀=dηX^(d−1)dX。H¹有基Z₀X^j dX, 0≤j<p=d−1：关系 X^(j+hd)∼(−dη)^−h∏_{a=0}^{h−1}(j+1+ad)X^j，及X^(d−1)∼0。在任何这类递推的有限连段，分子AP的p阶和≥h/(p−1)−O_p(log(h+j+2))，因为d为单位，故约分和相应primitive只损对数、保留dagger。独立性亦由∇G中从次数d−1起的高项递推得出：如低次非零目标有dagger原函数，则其某余类的无限非零尾比有估值仅O_p(log h)，违背dagger。唯一可能的一次常数G产生X^(d−1)，不在基内。故中央D有维p，在有限Heisenberg下是一次不可约（中心非平凡，标准Schrödinger维p）。

几何teich作用 t_u:X↦u⁻¹X，Z₀固定，保规范U↦u⁻¹U。它与even逆对称作用相容，故严格共轭W_P→W_(uP)（注意pullback方向）；可从LT参数精确施[u⁻¹]与上述even gauge得到，也可直接从模型的U-cover全部deck及midpoint唯一性得。它在H¹与内U_u相差标量，基上权是u^(−j−1)，j=0,…,p−1，迹为−1，因此二者相同。于是指定−1类正是Z₀dX。其原U盘系数 N=q^m 的留数是
[U^(N−1)dU] Z₀ dX =
Σ_(h=0)^L binom(N+h−1,h) η^((p−1)(L−h))/((p−1)(L−h))!，
L=(q^m−1)/(q−1)，因为U=X−X^q。h=0的赋值为m（(p−1)L数位交替p−1与0）。h>0时e=v_p h≤2m−2，二项精确估值2m−e，另项至少ceil(e/2)（(p−1)(L−h)低e位仍如前），总≥m+1。由此指定基的每个读数都恰v=m。整dagger函数的原U盘系数有统一下界，因X(U)∈UO[[U]]、Y(U)由整隐式式及单位导数给整系数；所以任何exact dH对应此槽≥2m−O_p(1)。

### 65.3. 第二compact类的原负端精确比较

第一个等变映射w↦[h_w dU]在全W为零。事实上§64h_g在U_u权−1的全m系数至少3m−O_p(1)（未假设J′=0），若有非零compact分量其系数将是m+O(1)，exact不能抵消。h_g为W内非零，Heisenberg不可约即给全W结论。故可选唯一中央D字符的dagger F_w 满足 dF_w=h_w dU，w↦F_w 严格Heisenberg等变；唯一性因中心非平凡而常数无此字符。

F_w dU/U 可以在U=0全部p³点有simple极，不能舍去非原盘。对中央D的dagger函数及形式定义
Π=d⁻¹Σ_(u∈T) U_u⁻¹ t_u^*。
内U为§§63–64完整Weyl和的算子，在高重数表示上如U⊗Id定义；几何t_u共轭同一有限Heisenberg，故U_u⁻¹t_u^*是与其对易的真T表示，Π为投平凡幂等元。U=0纤维为刚才H的正则torsor，选物理O支为标记，t_u固定标记。其中央D函数/留数为W⊗W^∨，t_u^*同时作U_u⊗U_u^∨，内U_u仅第一因子。因W^∨无平凡，Π在整纤维均零，而在compact H¹上是恒等。因此
ω_(2,w)=Π(F_w dU/U)=(ΠF_w)dU/U
无任何极，确为整条仿射曲线上的dagger正则微分，在w上仍Heisenberg等变。对应h_g取原O支，(ΠF_w)(O)=0而其一阶导正是h_g(O)：t_u^*使dU乘u^−1，内U_u⁻¹因w权−1给u，原O不动。故ω_(2,h_g)/dU在O的值为§§63–64真的非零矩阵元。

对同一槽N=q^m，几何t_u^*施系数乘u^(−N)=u^−1，恰抵内U_u⁻¹。因此Π在该槽保留完整读数，等于F_w的第N系数，亦即h_w的第N−1系数除N。若第二compact类不零，它在同一权−1基Z₀dX的比例非零，给 h_w 第N−1项恰3m+O_p(1)。若该类为零，则此项≥4m−O_p(1)，与§64的真两端分离共用便知c′=0，且实际≥5m−O_p(1)。所以
[ω_(2,h_g)]≠0 ⇔ c′≠0 ⇔ J′_p(0)≠0，
而ω_(2,h_g)(O)≠0是无条件已付的独立事实。正则微分的一个非零值仍不保证其上同调类非零。这里不使用特征零proper good lift或‘所有超奇异斜率相同’替代原单槽。

在标准特殊标记上 q个X各有p个Fq点（c^p=−c），加无穷一点正给p³+1。亦可在上同调用(q−Frob_q^*)/(q+p)实现同一compact投影：紧H¹由Weil界等号特征值均为−p，且此中央D上Frob与全Fq定义的H对易、由不可约为标量；全U=0的puncture留数为q（对数微分的Frob乘q）。两投影相同，因为该几何Frob与H,T都交换，而residue multiplicity无平凡、compact multiplicity平凡。此式在一个真实C商中也成立。对于k=a^(p−1)、C残基a∈Fq×，实际对称平移为 X→X+va, Y→Y−c(va)^pX−c(va)^(p+1)/2。于是
V=X^p−kX，Y′=Y+(ck/2)X²，
(Y′)^p−Y′=−cV²/(2k)，U=−V^p−k^pV。
由此可在真C商读二次Gaussian及全部p个极。真实even degree34目标的有理截面在t_C=x_C^−1/2刚性帧下有 t_C^34 f_C=Σ_(j=0)^17 a_(C,j)t_C^(2j)；这是有理部分的固定有限次数，并非已除去共同theta/同源标架和高阶参数尾。当前仍须证明上述第二compact类在这条原物理线对无穷多个p非零。

## 66. 真实循环商 Gaussian 芯的全部有限极与紧投影

沿 R295 §§64–65，p 取充分大的原指定射线素数，q=p²、M=(p−1)/2。实际特殊 Hermitian 的一个非零循环标记 C 给二次商 y′^p−y′=c_g V²，U=−V^p−k^p V。此篇固定此商的规范 Dwork 芯，只计算在该芯中的实际 Frobenius 紧投影对指定低多项式的完整数值。原标记 theta 截面的非 Gaussian 尾及真 U 与此 lift 的差尚须独立支付。记 ϖ^(p−1)=−p，η=ϖ µ，µ 是相应非平凡中央角色的 Teich 系数，E 表示 dE/E=2ηVdV 的 Dwork 符号。取 β^(p−1)=−k^p 的 Teich 提升，A={0}∪β µ_(p−1)，并取 U₀ 常数倍于 ∏_(a∈A)(V−a) 的多项式 lift。由 c_g=−c/(2k), c^p=−c 以及中心 D∈Fp×，θ=µβ² 满足 θ^p=−θ。η/ϖ 选 Teich 对原 Dwork 芯的严格指数修正是一个 dagger 单位。本文不以在整个较大加权盘上该单位仍小为既成条件。

### 66.1. 同一 q-Frobenius 紧投影及簇内比较

商的未去极中央 H¹ 一维，以 E dV 为基底。定义矩 Iη(V^(2h))=(−2η)^−h (2h−1)!!，奇矩零；这是 d(EV^j) 的直接归约。加去 A 所有纤维以后，q-Frob 于 compact 为−p、于各 puncture residue 为 q；前篇的规范投影即 (q−F*)/(q+p)。点 a 管中的 γ(a) 定义为该投影作用于 E dV/(V−a) 的基坐标；可在同一管内移动 a，这些 dagger 去管的上同调、投影均保持固定。当地参数同管 Taylor 展开合法（在删管 strict annulus 以几何级数一致收敛）。于是 ∂ₐγ(a) 是 E dV/(V−a)^2 的紧投影，分部积分 d(E/(V−a)) 给 γ′=2η(1+aγ)。对 |x−a|<1 解此一阶式得
 γ(x)=exp(η(x²−a²))γ(a)+2η∫ₐˣ exp(η(x²−s²)) ds.
当地指数和积分均收敛至所需点，可先在略大于 |x−a| 的真开管闭盘逐项积分。γ(0)=0 由 V→−V：E dV/(V−0) 偶、compact 基反号。

取 F*:V→V^q，E→EΘ(V)，Θ=exp(η(V^(2q)−V²)) 为真过收敛 Dwork splitting。可由 Artin–Hasse 指数的 p 整 Euler 乘积直接验证系数界：θ₁(x)=exp(ϖ(x−x^p)) 及其逆各有第 n 系数赋值≥n(p−1)/p²。确实从 AH(ϖx) 分离第 a≥2 单项指数，系数斜率≥1/(p−1)−(a+1/(p−1))/p^a≥(p−1)/p²；首 AH 因子整系数在 ϖx 取值。Θ 是 θ₁(µV²)^−1 θ₁((µV²)^p)^−1，因此 [V^n]Θ 的赋值≥n(p−1)/(2p³)。F*是同一特殊纤维 q-Frob lift：中心乘子由此 Dwork 微分并在 O 取1确定。a∈A 时 (µa²)^p=−µa²，所以 θ₁(−x)θ₁(x)=1 给 Θ(a)=1，包括全部非零管，此处并非一般点自动为1。

当 ζ^q=1，ζa 和 a 在同一管。由 Θ 的对数导数或同管指数比较，Θ(ζa)=exp(η(a²−(ζa)²))。对 a≠0 使用 q V^(q−1)/(V^q−a)=Σ_ζ1/(V−ζa)，在紧投影取−pγ(a)。每项分出 Θ(V)−Θ(ζa) 差商和 Θ(ζa)γ(ζa)，以上簇内比较给准确等式
 (q+p)γ(a)=−Σ_ζ Iη((Θ(V)−Θ(ζa))/(V−ζa))−2η Σ_ζ∫ₐ^(ζa) exp(η(a²−s²)) ds.   (66.1)
这直接从有限极的 q-Frob 作用得到，没有用任何未证全盘 Coleman 原函数或以 Teich 点代发散级数。

### 66.2. 全部非零根和的首位

令 h=2j+1，j=0,1,2，r=j+1，Γ_h=Σ_(a∈A\{0}) a^h γ(a)。式 (66.1) 第一项两重求和时，V^n 差商第 i 个根幂只有 q|i、(p−1)|(i+h) 才能存留，故 n>q(p−1−h)。Iη 在次数 ≤n 的单矩最多损 ⌈log_p(n+1)⌉ （以奇双阶乘的数位和式）。结合 Θ 的界及 ζ 和的 q 因子再除 q+p，可知对本 j 和充分大 p，这部分的 η^jΓ_h/p 属于极大理想。指数衰减随 n 增长，不仅是首项估计。

在第二项设 s=aw，展开 exp(−ηa²(w²−1))。对全部 ζ 求和得到
 B_l=Σ_(0≤i≤l, q∤2i+1)(−1)^(l−i) binom(l,i)/(2i+1).
于是模严格高阶项，
 η^j Γ_h/p = 2(p−1)/(p+1) Σ_(M|(l+r)) (−1)^l(ϖθ)^(l+r) B_l/l!.
上式级数收敛：−q B_l 为 Σζ∫₁^ζ (w²−1)^l dw，统一 v(w−1)≥1/[p(p−1)]，逐项积分仅损对数。又 v B_l≥−1。除去 p 的分母后，pB_l 模 p 只来自第零位 i₀=M、第1位 i₁≠M 的 i，并带单位分母 1+2i₁。以 Lucas 按所有更高位求和，pB_l 能非零须 l<p²（若 l_s>0,s≥2，有因子(1−1)^l_s），且 l₀≥M。记 s(l) 为 p 数位和。v((ϖθ)^(l+r)/l!)=(r+s(l))/(p−1)；由于 M|(l+r)，正值至少1/2。若为1/2则 s(l)=M−r<M，故 vB_l≥0，无贡献。若大于1亦无贡献。只剩 l=A+pB，A+B=p−1−r，M≤A、0≤B≤M−r。此时
 (ϖθ)^(l+r)/l! ≡ (−1)^B p/(A!B!) mod p²,
 pB_l ≡ (−1)^(r−M) binom(A,M) 2^B B!/(2B+1)!! mod p,
第二式来自 Σ_v (−1)^v binom(B,v)/(2v+1)=∫₀¹(1−x²)^B dx。第一式用 l+r=(p−1)(1+B)、θ^(p−1)=−1 及 l!/p^B≡(−1)^B A!B!。故
 η^jΓ_(2j+1)/p ≡ −2(−1)^M/M! Σ_(B=0)^(M−r) (−2)^B/[(M−r−B)!(2B+1)!!].
置 L=M−r，同一实变量有理多项式积分给单和=1/[L!(2L+1)]，因为以 B!(2^B)/(2B+1)!! 作 ∫₀¹(1−x²)^B dx 后取二项展开。Wilson (M!)²≡(−1)^(M+1) 给
 η^jΓ_(2j+1)/p ≡ (−1)^j(2j+1)!!/(2^(j+1)(j+1)).      (66.2)
同余在相应整数环极大理想中成立。

### 66.3. 低单项与完整六阶 Hermite 窗

对任意奇多项式 G，deg G<p，有
 G U₀′/U₀=p G/V+Σ_(a≠0)G(a)/(V−a).
这是所有根的差商恒等；Σ_a a^i=0 对 1≤i<p−1。令 L(G)=pr_comp[E G dlog U₀]/[E dV]。于是 (66.2) 给
 L(V)/p≡3/2，ηL(V³)/p≡−7/8，η²L(V⁵)/p≡11/8.
写 H_j=E^−1 ∂_V^j E，则 G=H₅/(2η)^3=15V+20ηV³+4η²V⁵。差商部分/p=8，真正全部非零管贡献/p=15/2−60/8+20/8=5/2。因此
 L(H₅/(2η)^3)/p ≡21/2.                                  (66.3)
在所取充分大的 p 上，此纯 Gaussian 窗的紧类确非零。亦有未约分恒等 [EH₅ dlog U₀]=5![EΣ_(a∈A)(V−a)^−6 dV]，由五次分部积分得。这同时检查所有极；原点单支并不产生式 (66.3)。要作用到 R295 §65 原 h_g，必须核同一目标的有限17次有理项与真实 sigma、Hodge、积分变量、完整 Cartan 相位及全部余项。下节支付低齐次与相位；本节的纯 Gaussian 首值不承担这些尚缺条件。单在原单位 V 盘指数余项严格高于ϖ，不给予这项控制，因矩归约对第2j次可损 j/(p−1)。原 J′ 的非零仍是研究目标。


## 67. 物理六阶齐次壳与原 Cartan 相位的严格比较

记靶模参数 t、靶椭圆参 T、V=T/ρ^p，固定变标 λ⁶=−68 将物理微分变为 e=λ dz。PF 族 e=dx/y、P=4x³−3tx−1 满足
 ∂ₜe=(t²e/4+xe/2)/(1−t³)+d_x((t+t²x−2x²)/(2(1−t³)y)).
负端的真实 CM 靶点有 A(t_C)=0。与反 Hodge 线互补且非零的水平周期为 B=tV_PF(t)。定义物理 e₂* 使 (x+e₂*)e 在反 Hodge 线，此水平泛函杀 (x+e₂*)e，故 e₂*=t²/2−2(1−t³)B′/B。由 §60，V_PF(πw)≡1，其非恒系数在极大理想，tV_PF′ 亦在极大理想，得到 t_C e₂*≡−2。在选定 σ_red=σ exp(−e₂*z²/2) 的物理靶框中，Gaussian 低二次系数 η∼−D e₂*ρ^(2p)/2。t_C∼const·kρ^(p−1)，η/ϖ∝k⁻¹，此处相同比例用于全部有标 C。

热齐次用 §58(1) 同一 theta 的移动 x 版。每个 exp(γx²+2πirx) 直接做 Gaussian heat，得到统一解析标量 1+O(t)、椭圆参替换 z→z(1+O(t))，以及共同的可逆二次指数帧。这些正则因子不改变赋 deg(z)=1、deg(t)=2 的最小齐次度六。初 CM 有 s₆=1，无低阶。§61(5) 给热时间在靶 e 尺度为 λ²βt=t/(4D)，其余时间 O(t²)。真椭圆参 T=z+高总次数及正则代数 sigma 刚性帧 1+高总次数，故 a_j(t) 的最低齐次项对 j≤3 均正比于
   6! t^(3−j)/((2j)!(3−j)!(4D)^(3−j)).
共同常数由变标的 s₆、O 值与水平 tame 标号确定。须先在正则代数 theta 帧中取 a_j，再抽出真实 sigma 因子；在 CM reduced 框中 e₂* 有极，不能把它当作 O(t)。于 T=ρ^pV，t_C/(4Dρ^(2p))·4η≡1，所以该物理低齐次的 Gaussian 芯为 a₃ρ^(6p) H₆/(2η)^6。此等式比较有限关联分次，并未删去临界上的真高尾。

原有标 w_P 另带 √α_C，其首部除共同 ξ^((p−1)/2) 正比于 a^((p−1)/2)，k=a^(p−1)。真源 U′_C 首线性系数为 −k⁻¹。用此线性项乘 H₆E 作一次原函数，第二次用 §66 式 (66.3) 后，E_C dV_C 框内首部除全部 C 共同标量正比于 a^((p−1)/2) k²。当 P→uP，u∈T，k′=u⁻²k，此系数乘 χ(u)u⁻⁵，χ(u)=u^(d/2)。另一方面 §64 的原 U_u w_P=χ(u)w_(uP)。Teich Gaussian 模型在同轨选相容框，t_u^*V_C=u^(−p)V_(uC)，η_(uC)=u²η_C，使 E_C→E_(uC)（原 O 标取1）。故在 compact 基乘 u，真实等变读数于 P→uP 必须乘 χ(u)u。六阶单壳相差 u^−6，对完整 T 轨的相应平均为零，因为 d 不整除 6。比较的是相容模型低壳的关联分次和原严格 T 作用，毋须声称任意各自选择的 lift 在严格邻域逐点交换。§66 式 (66.3) 为单 C 真 Gaussian 窗口的完整非零，其自身不能给原目标。


## 68. 首个相位相容的 Hermite 次数与完整半阶芯

一般物理偶齐次 m 的同一比较可定标无歧义。P→uP，k′=u^(p−1)k=u⁻²k，b′=−(k′)^p=u²b，其中 b=β^(p−1)。以 β′=u^p β=u⁻¹β，η′=u²η，故 η′(β′)²=ηβ²。几何拉回 t_u^*V_C=u^(−p)V_(uC)=uV_(uC)，于是 t_u^*(V_C/β_C)=V_(uC)/β_(uC)。以 V=βv 归一，第一次积分给 β，第二 compact 基换回 dV 除 β，因此相位的净因子为 √α_C(−k⁻¹)β^m，其变化严格是 χ(u)u^(1−m)。相对原 χ(u)u 差 u^(−m)。因为有标线用 a 作为生成元，替换 a→−a 时也要保原 Legendre 标；可以 β 随有标 P 变化，此式在 u=−1 同样成立。首个正相容齐次为 d=p+1。

U₀ 是 V^p−bV 的常数倍。字面 V^p U₀′/U₀=(V^p−bV)′+bV U₀′/U₀，故 L(V^p)=p Iη(V^(p−1))−b+bL(V)。η^M Iη(V^(p−1))=(−1)^M(2M−1)!!/2^M 是 p 单位，L(V)∈pO，所以 η^M L(V^p) 的唯一恰为半阶的项是 −bη^M。

对 0≤j<M 统一取 h=2j+1≤p−2。Γ_h 的 §66 式 (66.1) 差商只见 n>q(p−1−h)≥q，重根和给 q，除 q+p 后涨一阶。当 q<n<p³，偶矩次数 2H≤n 满足 v Iη(V^(2H))=(s(H)−s(2H))/(p−1)≥−s(2H)/(2(p−1))≥−3/2，因 s(2H)≤2s(H)；奇矩零。Θ_n 的赋值 ≥n(p−1)/(2p³)>(p−1)/(2p)，故差商除 q+p 后的赋值 >−1/(2p)。当 n≥p³，在 p^e≤n<p^(e+1) 用损失 ≤(e+1)/2 和 Θ 赋值 ≥p^(e−3)(p−1)/2，再加一得到正阶。η^j 只再增加。积分部分的双正交式与 §66.2 相同，vB_l≥−1 及 r+s(l)>0 使 η^jΓ_h 的这部分估值≥0（外部有 p）。多项式部分 pη^j Iη(V^(2j)) 整。因此统一 v(η^j L(V^(2j+1)))>−1/2。
   
现在
 H_p/(2η)^(M+1)=Σ_(j=0)^M (2η)^j p! V^(2j+1)/((2j+1)!(M−j)!2^(M−j)).
当 j<M 额外的 p 因子加上述统一严格界，使贡献 >1/2；j=M 项为 (2η)^M L(V^p)。故
 L(H_p/(2η)^(M+1))=−b(2η)^M + 估值严格高于 1/2 的余项。
这一半阶的芯非零，并保全部 p 个纤维。此窗所乘源系数是 s_d=[z^(p+1)]S；R303(3),(23) 给其与 α_d、J_p(1) 的确切已知倍率，§58(6) 的 s_d 单位充分门是已登记的同一旧门。J_p(1) 非零并不推出 J′(0) 非零。真实原截面还含同源 U、sigma gauge、全部相位相容的较高壳和临界尾。单位盘上有正的严格误差不保证紧化后的矩误差足够；至少第 2j 矩的自然归约会损 j/(p−1)。本文未证明这些剩项之和具有所需的支配界，也未宣称原 J′ 或 usual full Sha 主目标已经完成。
## 69. 同一固定权的精确全角色乘子

沿 R303(9)–(16) 与 R295 §49 的原 E₁₇ 和参考 E₁。在此前 Γ-射线中取充分大的良惰性 p；需要用 §49 的非零负一锚核单位时仍保留 §46,49 的原进展。写 O=Z_(p²)，σ 为非平凡未分歧系数自同构，延到野角色系数时固定 µ_(p∞)。ψ_j、ε_j、共同 F=34δ、ϖ_j=sΩ_j 为 §49 的实际 Hecke 角色、tame 权、共同模与复格。Π_s 在本文只作全有限群 Fourier 投影，不是 §65 的 H¹ compact 投影。所称 bad 是原 usual full Sha 在此 p 失败，所用方向只使用 R303(7) 的逆否命题：bad 蕴含 T⁴|A_p(T)，A_p 由 R303(16) 定义。


把 p 处单位 u 的类记作由 (b)、b≡1 mod F 且 p 分量为 u 所定之算术 Artin 方向；它在物理除点上作 [u]。取 Γ 的生成元 γ，对应 u∈1+pO，可按 Q_p× 重标使 Nu=1，q_ac=u/ū，v(q_ac−1)=1。置 Λ_p=(ψ_j/ψ̄_j)_pr^−1，Θ_j=[ψ_j/ψ̄_j]，有 ψ̄_j Θ_j=ψ_jΛ_p。给任一有限野角色 χ:Γ→µ_(p∞)，对原 Kato §15.9 用有限角色 Θ_jχ。因此在 Kato Betti/étale 约定下最终角色为 ψ̄_jΘ_jχ；仅在其系数张量因子作 σ，得到 ψ_jΘ_j^−1χ=ψ̄_jΛ_p^−1χ。原 Kummer class 的 Galois 自变量不改变。后者正是 R303 的反圆分特化 Λ_pχ^−1，因为其约定是 tensor 评价角色的逆。故把 R303(16) 送回未作 σ 的物理 Kato 读数，真正的 Fourier 乘子为
 A_p^σ(q_ac χ(γ)^−1−1),
其中 q_ac 的 σ 也必须一起取。野单位值在本系数扩张由 σ 固定。若把整个 Artin 编号反转，群平移和 q_ac 必须同时倒向。

具体规范如下。在共同 L_s=K(p^sF) 内不先将不同 χ 的 norm resolvent 归成某个单位；直接对两个实际椭圆单位的原 Kummer 类作相同有限角色投影，取 exp*，在同一完成中比较 Kato §15.9 (15.9.1–2) 的 period sum。投影因子 1/|Gal(L_s/K)| 在 s≥2 一般有 p 分母，但它在两个源相同而在读数恒等两边准确抵消；局部有限角色相同，由 F_θ 在 K_p 上识别两椭圆角色，故局部 character generator、Gauss/resolvent 也可取完全相同，或直接保留相同的不下降有限和。两曲线 Betti/étale 基从一开始按 R303(9),(10) 取相容，ϖ₁₇=ϖ₁/θ，Néron 因子 θ^±1 是单位。使用同一 compatible system P_s=ϖ_j/p^s 对齐 Kato 的 Betti 除点。改变整塔基若给 χ([b])，只会产生固定 b（与 s、χ 无关）的 group-like 单位；现用前述物理基将其对齐。Tate 来源的 coefficient transport、corestriction、specialization 与 F_θ 的兼容逐项是 R303 §§3,4.1 的张量/限制自然性，Kato 此处固定 r=1、同一零次额外 Tate twist，无随 χ 或层而变的阶乘与权幂。真 [5] 的平滑因子 25+5=30 共用；参考升到 F 删 17 的因子固定 18/17，因为 χ((17))=1。升固定 tame ray 与 descended Betti 线的其余固定指数仅有 U(2δ),U(34δ) 的有限比以及固定单位群，均与 s 无关且 p 不整除。物理有限角色和可在除上述公共数、两个固定 Betti/de Rham generator scalar 后，得到同一数 C_p 乘上述 A_p^σ。这里不由逐 χ 的赋值相等推一个共同标量：是在同一原 Galois 等式 (16) 后应用同一 χ-特化、同一局部线性泛函和 Kato 原有限和，再将固定 weight-one 的两个源基作一次比较。若保不同但固定塔基，以下的右边整体再作相应固定有界群平移即可。

还有一个不依赖高除性或 s_(p+1) 的整内容校验。用原 §46,49 射线在 s=1,χ=1；§49.2,49.4 给两个 L 的非零及准确相对赋值 (49.A)，并有参考 R_(1,p) 单位。(49.B,C) 两侧的群大小、共同 pF 及 s_j^(p−1) 估值相同。把本段已知独立 χ,s 的 C_p 放回此等式便得 v C_p=0。σ 是等距，q_ac^{-1} 的 σ 是 q_ac。因而下文的 bad 四次差确为整有界像，并未由已除 p 的原单位门先设一个新单位。


## 70. 真实循环核迹与全层 Fourier 反演

沿 §69 的同一原对象、全部物理标与记号。

在源 E_j 置 g₅=25ζ(z)−5ζ(5z)，它是有 5 挠极的真实有理对数微分系数。令 T_s 为实际 ϖ_j/(p^s F) 的 CRT tame 分量，记 P_s 为其 p^s 分量。可按同一兼容生成元选它们；tame 分量随层给真实 p^−s 标号，p 分量中固定 F^−1 的改变在两源相同。Kato 的 Eisenstein 和同 §49.3 的 Kronecker 分解，对 χ 的最小层 r 给
 Σ_(v∈(O/p^r)×) [v]^(1−p) χ(v) Σ_(a∈(O_K/F)×) ε_j(a)g₅([v]P_r+[a]T_r).
此和是相应 L_(pF)/ϖ_j 乘同一 180 p^r F，直接按模 p^r F 的可逆剩余类分解即可。χ 只加到 ideal 的 p 主单位标记，[v]^(1−p) 和 ε_j 是 §49(B) 同一个物理权。较低 r 拉到 s 时，每类 u≡v mod p^r 正给整个 E[p^(s−r)] 平移，乘法迹使和成为 p^(s−r) 倍的同一低层和（兼容的 tame 重标保留）。故在同一 s 对所有 χ 均可作 Fourier，未把非primitive 的 p-power 当单位；两源使用同一乘法与同一 Artin 编号。Θ_j 有既有的 p-tame 导子，野 χ 导升不产生新的相对 p-Euler 项。

按有标 cyclic C_s=⟨[v]P_s⟩ 合并 rational x∈(Z/p^s)×。这里 χ 和 [v]^(1−p) 在 rational units 上平凡。记 φ_C:E_j→E_j/C 的真 quotient，α_C 为相容 Néron 拉回因子。对任一 Q，
 Σ_(R∈C) g₅(Q+R)=α_C g_(5,E_j/C)(φ_C Q).
可直接对 ζ 的同源式求和：ζ 的准周期差线性，25ζ−5ζ(5·) 消去该项，5 在 C 上为置换，剩下的常数由奇性消去。等价地这是同一个平滑 division 函数的对数导数。于是令 H_(j,s)(C_s)=α_C Σ_a ε_j(a)g_(5,E_j/C)(φ_C[a]T_s)。取 primitive rational x 是整个 C_s 减唯一阶 p^(s−1) 子群，得到 H_(j,s)(C_s)−e H_(j,s−1)(p C_s)，e 由 T_s/T_(s−1)=p^−1 重标为 ε_j(p)^±1。两条源的 ε_j(p)=−1，故 e 完全相同。

记 Δ=O×/(Z_p×(1+pO))，|Δ|=d=p+1；其 Teich 提升可按全部 µ_(p²−1) 模 rational units 取得，并不只取 norm-one 的平方子群。按 [v]^(1−p) 作原 tame 满足的正 Fourier 投影 e_Λ。右平移 L_γ 的 Fourier 值为 χ(γ)^−1。在当前 s 的全部野 χ 上，§69 的物理差的 Fourier 等式成立；于特征零反演，给差函数的同一群环卷积。归纳消去拉自 s−1 的项，因群作用与层投影交换；s=0 的标量项被非平凡 e_Λ 杀。由此得到单个 full-cyclic H 的等式
 e_Λ H_(17,s) = C_p A_p^σ(q_ac L_γ−1)e_Λ H_(1,s)    (s≥1).
分支即使在某些导子全零，该线性等式仍有效；没有除任何可能为零的高层 period。


## 71. 带实际 tame 标与微分的有界 Serre–Tate 作用

沿 §§69–70 的同一原对象、全部物理标与记号。

在余特征 p 的固定 E★ 的 supersingular 点取带足够 fine prime-to-p 水平的完整形式盘 R=O_L[[t]]，L/K_p 可取一个固定有限未分歧扩张，以容纳所给曲线、F 与 5 的标记、ε 和所有固定框；F_θ 是真整 CM 同构。沿一个 s 的奇偶及所有 tame Frobenius,p^−s 标号周期相同的无限等差类，两个 G_j(t)=Σ_a ε_j(a)g₅(T_{j,a}(t)) 是同一盘内固定有界的权一代数 Eisenstein 截面（以选的整 Néron 框评值）。prime-to-p 5-极与 primitive F 标记不交，故整。固定 tame 标记是 φ_C[a]T_s 的特殊纤维 Frob_p^s([a]T_s)，依 s 的有限上述周期，且有限 étale torsion 在任何幂零形变的提升唯一；两源用 R303(9) 对齐，固定微分尺度可包含在 C_p。

Serre–Tate 的带 mark 对象等价把 (E★,G,ι:G_k≃E★[p∞]) 送到该盘。对 u∈O_(K_p)× 预复合其特征 p mark u^(σ^s)，在对象的形变函子上给 g_u(t)。并不宣称任意 p 进 u 是两个全局椭圆对象之间的代数同源。对真实 E_j/C_s，源的形式 [u] 给 p 群 E_j/C_s→E_j/uC_s 的实际形式同构，特殊端是 Frob^s u Frob^(−s)=u^(σ^s)，故变 mark 后确与后一个特定椭圆形变对象（及前述全部 tame 标签）相同。记 j(u,t) 为普适形式同构拉回不变微分的可逆标量。真同源方块给
 j(u,t_C) α_C=u α_(uC).
若保极化，乘子 Nu∈Z_p×；以该固定 similitude 比较极化，canonical 主极化及 de Rham 配对的条件相容。一个真实 prime-to-p 外验是取 a_n∈O_K，a_n≡1 mod F（亦可 mod 5F），a_n≡u mod p^n。其源全局 [a_n] 对 s≤n 确送 C_s 到 uC_s。特殊 [a_n^(σ^s)] 固定所用 tame 标，有限 étale 核唯一提升给相应真实 Hecke 局部分支，其物理导数 a_n α_(uC)/α_C 趋 u α_(uC)/α_C。一般 u 的 formal action 只依上述 Serre–Tate 对象与 p 群。

定义整可逆作用 (u⋆G)(t)=u^−1 j(u,t)G(g_u(t))。rational scalars 的 scalar/微分相抵。于是 H_(j,s)(uC)/α_C=(u⋆G_j)(t_C)。γ 的标记保 t=0，切向模 p 为1，j(γ,0)/u 模 p 为1，故 D=q_ac⋆γ−1 将 (p,t)^l 送入 (p,t)^(l+1)（在固定未分歧底，或取相应极大理想）。从而 A_p^σ(D) 在 R 上收敛并保持 R。将 §70 两侧除同一个 α_C，得有界函数的点值恒等；其有界性是通过 j 与 G 直接取得，而非将水平 PF 误称有界。实有 vα_C=Σ_(i=1)^s(p−1)p^(i−1)/(p^(2i−2)(p²−1))=p(1−p^−s)/(p²−1)，因真实cyclic核中各阶点数量和 Weierstrass 乘积。靶水平 PF 在奇/偶层的非零分量另带 (−p)^⌊s/2⌋，不能作为同一有界框。

对每个保定的层进展得整个形式盘上的真正等式
                 e_Λ^⋆G_17 = C_p A_p^σ(D) e_Λ^⋆G_1.            (I)
事实上两侧之差在 O_L[[t]][1/p]，且在每层所有 t_C 为零；真 quasi-canonical 参数 v(t_C)=1/[(p+1)p^(s−1)]，由 Gross Prop.5.3 或 Yu《On the moduli of quasi-canonical liftings》§6, p.302 的二次不分歧情形。该阶也由高度二形式群的首 Newton 斜率 1/(p+1) 与非回返 cyclic 后继的 Hasse 斜率逐次除 p 得出；结合局部环类 ramification degree (p+1)p^(s−1)，t_C 确为该层的 uniformizer。任一非零有界级数在离散有限底上系数有最小估值 µ，首达到它的 i₀ 有限；v(t_C)→0 时最终其值恰 µ+i₀ v(t_C)，不可能全零。也可用整层 e_s 个根的总估值为1、无限层之和发散的 Newton polygon 论证，后者不要求底 Cp 的离散性。故 bad 时 (I) 左边属于 D⁴ R 的算子像，乘子为真正整的有界算子 C_p (A_p^σ/T⁴)(D)。奇层 t=0 处 j(u,0)=ū 而 q_ac ū/u=1，独立核对了 (I) 的 q 及 σ 方向。


## 72. 同一 Igusa 微分和准确的 Cartier 轨

沿 §§69–71 的同一原对象、全部物理标与记号。

在固定 tame 模曲线的 Igusa 分支用 a 表示 Hasse 的 (p−1) 次根，使 a e 为 canonical Igusa 微分；β=KS((a e)^2)，在 Tate cusp 为实际 dlog q，在 supersingular 点对 Igusa 局参有阶 p。对不同 tame 标 v=(r,s) mod N，用 D_v=(E_(1,v)/a)β 表示相应权一 Eisenstein 的一形式；此处的 N 是一个固定整 tame level 容纳 F、5，v≠0，p∤N。记 V_I(fβ)=f^pβ。由于 g_u^*(a)=a/j(u,t)，KS 在 similitude Nu 下给 g_u^*β=(Nu)^−1β（可对真实外验 prime-to-p 同源用 de Rham cup product 后代归约）。所以 ⋆ 在这条一形式上为 ū·g_u^*，包括完整 Teich 角；rational scalars 与 Igusa deck 因子相抵。野 γ 用 Nu=1 代表，Igusa 根按此规范提升，β 严格不变；q_ac mod p=1，不能在特征零先删 q_ac。

准确的 Cartier 公式为
                 C D_v=D_v+D_(p^−1v)−V_I D_(p^−1v).              (II)
可在 fine Tate cusp 用 x=q^(1/N) 核：E_(1,r,s) 非常数第 n 系数是共同有理规范下的 Σ_(de=n)(1_(d≡r mod N)ζ_N^(es)−1_(d≡−r mod N)ζ_N^(−es))（同时交换 v 的两坐标或共同符号不变）。分解 p|d 或 p|e 并扣交，再对每个系数取 1/p Frob，就得到 (II) 的三个 q 项。r≠0 的恒项有理 Bernoulli 型，仅依 r；r=0 的恒项为 ζ^s 的有理 cotangent 式，按同一 1/p Frob 从 s 到 p^−1s。两种都满足 (II)。a(q)=1，Cβ=β、C V_I=1，由实际 q 展开原则证明全 Igusa 上的微分恒等。对
 W_j=Σ_b ε_j(b)(25 D_(bT)−5 D_(5bT))
（标记的共轭改变也按相同式），因为 ε_j(p)=−1，施 C 后前两项按 i=p^−1b 重标正好相消；末项取出 V_I 时再对 barε_j(b) 取 1/p Frob，恢复 ε_j(b)，再重标给 −ε_j(p)V_I W_j=V_I W_j。故
                       C W_j=V_I W_j，  C²W_j=W_j.               (III)
这是原 Eisenstein 源的真实 Cartier 轨；其偶次并不产生新的不同模形式。特别可用 F_(p²) 的定基把 W_j 拆为两个 C-fixed 对数型分量。bad 的四次差是物理算子在原一个 Λ 部分的整像，不等于 W_j 在整个未投影 Igusa 曲线上处处有高零。


## 73. 第一野分歧跳、准确 λ 读数及其界限

沿 §§69–72 的同一原对象、全部物理标与记号。

取奇层同一 tame 标，让 t 为选定 Néron 框中的 Hasse 系数在 supersingular 点的形式参数（特征零取任一有整线性单位的提升并把原 CM 中心定为0）。在所有 s≥2 的真实环类局部群 O×/(Z_p×(1+p^sO))，γ 的上编号第一跳为1，由局部类域论的主单位过滤；tame 商大小 p+1=d，中间无跳，故 γ 的 lower break 为 d，对 uniformizer t_C 有 v_(L_s)(g_γ(t_C)−t_C)=d+1。这也可用上引 Gross/Yu 参数作为 uniformizer，再作有整线性单位的物理变参。使 s→∞，同一有界 g_γ(t)−t 的首 mod p 次数便恰为 d+1，于是 g_γ(t)=t+c t^(d+1)+更高项 mod p，c≠0。真 j(γ,t)^(p−1)=t/g_γ(t)，其首常数为1，故
       (⋆γ−1)t^n = c(n+1)t^(n+d)+更高项 mod p.
奇 s 的 e_Λ^⋆G₁(0) 是单位，因为同一 tame 角的 [u]^(1−p) 抵消 j(u,0)/u=ū/u，参考的原 L(E₁,1) 经固定 17 删除、平滑及 p^−s tame 重标仍是单位。在归一 Fourier 平均中群阶 d 为单位。于是对 n<p，Dⁿe_Λ^⋆G₁ 模 p 的首项是 G₁(0)c^n n! t^(nd)。任一 D-adic 单位乘子保这个首项非零；D 使 t 阶至少多 d。记 λ 为 A_p 除去 µ 后的 Iwasawa λ。在本情形 BHKO《Hecke L-values, definite Shimura sets and mod ℓ non-vanishing》Thm1.5 对 Q-curve、p∤6h_K 良惰性给 Rubin µ=0；本节也可仅在目标投影 mod p 非零时用 (I) 自身排 µ>0。故对于 λ<p，
               ord_t( e_Λ^⋆ G_17 mod p)=d λ.
若 λ≥p，左边至少 pd。这个公式给真正固定权一 source 的有限 jet/原 λ 读数。仅用其 <4d 的结论，强度仍等价原 s_(p+1) 单位门：λ=3 不可能；否则 R303(6) 强迫 ord_(T=0)A_p=2 且 v A₂ 为正偶数，A₃ 单位，在 v(x_d)=1 处使 v A_p(x_d)=3，与 R303(25) 的偶数矛盾。λ=2 正是 A₂ 单位、§49.4 的原单位条件。整个特征零有界恒等 (I) 保留全部更深精度，允许研究 s_(p+1) 非单位而 J′ 仍非零的情况；本文未排除原完整 D⁴ 像，也未据有限阶读数宣布无穷多 p。

原来源为 R303 (3),(6)–(16),(23),(25)，R295 §§46,49；K. Kato, Astérisque 295 (2004) §15.8, Prop.15.9, pp.257–260，https://archive.numdam.org/item/AST_2004__295__117_0.pdf ；J.-K. Yu, Compositio Math. 96 (1995) §6, pp.301–302，https://www.numdam.org/article/CM_1995__96_3_293_0.pdf ；A. Burungale, W. He, S. Kobayashi, K. Ota, Theorem 1.5，https://arxiv.org/abs/2408.13932 。
## 74. 同导本原参考谱全部非零及完整 Galois 相位

固定已核全野权一恒等的进展、两条物理曲线、theta 和共同基。q=u/ū，γ 由 norm-one v=u 的 arithmetic Artin 给出，D=q⋆γ−1。记 b_i=C_p [T^i]A_p^σ(T)，b₀=b₁=0。取奇 s≥3 使两条源的 fine tame 标号与已核奇层参考单位盘相同；可沿 s=1 mod M 单一等差类，M 偶数，在此序列取可用的 M。固定有限未分歧底 L/K_p 包含物理两组全部 prime-to-p 5F 除点、CM标、局部同构θ和 tame Δ 的所有根单位。

### 74.1. 精确符号迹和参考最大导子

对任一选定相容 cyclic C_s，写 Z_(j,s)(C)=(e_ΛH_(j,s))(C)。它是源 E_j 上原有理函数的加权挠点和，几何 Fourier 平均不除任何野次数。令 N=p^(s−1)，取 h_(j,s)(X)=Σ_(i=0)^(N−1) Z_(j,s)(γ^i C_s)X^i。两曲线下 C_s 对同一局部 F_θ 取共同标号。Tr_(s/s−1)指把 s−1 的每一循环核的 p 个 cyclic 延伸求和。真实 primitive 迹为 H_(j,s)−eH_(j,s−1)，e=ε_j(p)=−1。按 [p] 把这些延伸的全部 primitive generators 送到低层，每个低 primitive 点取得其全部 p² 个逆像，且 T_(s−1)=pT_s。g₅ 的全 [p] 迹是 p g₅，故
 Tr_(s/s−1)(H_(j,s)−eH_(j,s−1))=p(H_(j,s−1)−eH_(j,s−2))，
 Tr_(s/s−1) Z_(j,s)=p Z_(j,s−2)（拉回）。
因此 conductor s−1 的 primitive 野读数在高一层的 Z_s 中为零，对任意不相容的较低非平凡层由迭代同理。以下只用同导各奇 s 自身的 primitive 读取。

对参考在奇盘取 H=e_Λ^⋆G₁，有 H(0) 单位。令 v=u^(N/p)；这是末野子群的生成元，v 仍是 1 mod p 的 norm-one 单位。真环类局部群 O×/(Z_p×(1+p^sO)) 的上编号 1,…,s−1，在 i≥1 后的每个开区间指数 d p^(i−1)，d=p+1。所以末 lower break b=d(1+p+⋯+p^(s−2))，全分歧度 e_s=d p^(s−1)，b/e_s=(1−p^(1−s))/(p−1)<1。Gross–Yu 物理 t_C 是 uniformizer，g_v(t_C) 是来自同一局部 Galois Artin 的 t_(vC)，于是 v_p(g_v(t_C)−t_C)=(b+1)/e_s。Hasse 模 p 同源自然性给 j(v,t)^(p−1)·g_v(t)≡t mod p。若特征零 t 仅任取 Hasse 的中心化提升，则两边误差属于 p t·O_L[[t]]：g_v(0)=0，故各自都可被 t 除；一般 pO[[t]] 误差亦足，因为 1−1/e_s>b/e_s。代入 t_C 并除 g_v(t_C)，得 v_p(j(v,t_C)^(p−1)−1)=b/e_s。在 R 的极大理想上 j≡1、p−1单位，且 v−1∈pO，所以 v_p(j(v,t_C)/v−1)=b/e_s。H(t_C) 单位，H(g_v(t_C))−H(t_C) 的阶至少 (b+1)/e_s。由真实 α 拉回同源方块，
 v_p(Z_(1,s)(vC)−Z_(1,s)(C))=v_p(α_C)+b/e_s。
特别 h_(1,s) 并非由长度 N/p 的周期序列给出，所以至少有一个 ord ζ=N 的 h_(1,s)(ζ) 非零。此处真正的有限群 Fourier 论证是：所有本原 Fourier 系数若为零，系数函数在平移 N/p 下不变，与上式相矛盾。

### 74.2. 全共轭与完整相位

现在证明每个 ord ζ=N 都非零，不假设 L_s 与 L(µ_N) 不交。L 有限未分歧，L(µ_N)/L 的 Galois 群为全 (Z/N)×。任一 k∈(Z/N)× 可取 σ∈G_L 使 σζ=ζ^k。因 E_j 在这里有完整未分歧 CM 标，σ 在 E_j[p^s] 按相同的 a∈(O/p^s)× 标量作用（两曲线经定义在 L 上的 F_θ 识别）。其 cyclic 类在 Δ×Γ_N 写成 δ_a γ^l，余下 rational unit 固定子群 C。σ 同时固定 L 中的 µ_(p²−1)、ε_j(a) 的根单位、5F 标记、ζ 函数的代数平滑 g₅、两组 Néron 框及 θ；无需通过 σ 搬运任何 PF/超越周期。故逐项的物理式给
 σ Z_(j,s)(γ^iC)=Z_(j,s)(δ_aγ^(i+l)C)=χ_Λ(δ_a)^−1 Z_(j,s)(γ^(i+l)C)，
这里 χ_Λ(δ) 是平均 Σδ χ_Λ(δ)H(δ C)/d 的权，逆号由直接换元确定，两源一律相同。在指数为 N 的根上取值便得
 σ h_(j,s)(ζ)=χ_Λ(δ_a)^−1 ζ^(−kl) h_(j,s)(ζ^k)。
二次 tame 交至多改变 δ_a，绝不声称 σ 可以固定 L_s 逐点。所得相位非零，两源相同，因此参考的所有 primitive 读数都非零。相位在 h17/h1 中恰消。q∈K_p 被每个 σ 固定，Kato coefficient Frobenius 已单独吸收进 A_p^σ，并未同时改 Galois 自变量。若需字面复代数标量可选 u=(1+pδ)/(1−pδ)，其 principal norm-one 模 p² 非零，故给 Γ 生成元，q=u²；所有有限和此时都用真代数标签与权。

## 75. 原二阶系数的全谱等式、任意精度

在 X=1 的有界 Tate 形式盘写 B(X)=C_p A_p^σ(q/X−1)∈O_L[[X−1]]。q−1∈pO_L，X 在盘内可逆。h 的 Fourier 指数按上式取正，右平移 L_γ 的 Fourier 值 ζ^−1，于是原全层恒等给 B(ζ)=h_(17,s)(ζ)/h_(1,s)(ζ) 对上述每个 primitive ζ 都成立。

取任意 n 个不同可用的 k=s−1>0，组 P_n(X)=∏_k Φ_(p^k)(X)，可按 k 递增逐层加入。P_n 在变量 X−1 是首一 distinguished 多项式。用实际全部 h 值作 Lagrange 插值
 R_n(X)=Σ_(k,ordζ=p^k) [h_(17,k+1)(ζ)/h_(1,k+1)(ζ)] P_n(X)/((X−ζ)P'_n(ζ))。
除法及全部根上等值说明它是 B 除 P_n 的唯一整余式：B−R_n=P_nW_n，W_n∈O_L[[X−1]]。个别 Fourier 权及 Gauss 分母不声称是单位。因为 Φ_(p^k)(q+Z) mod p=Z^φ(p^k)，φ(p^k)>2，前 3 个 Z 系数均在 pO。P_n(q+Z) 的前三项因而均在 p^n O。利用 A(0)=A′(0)=0，(q²/2)B″(q)=b₂。逐 n 有精确逼近
   b₂ ≡ q²R_n″(q)/2   mod p^n，
特别 b₂ 为右边 n→∞ 之极限。若展开，R_n″(q) 的每个原 L 比权为
 [P_n″(q)/(q−ζ)−2P_n′(q)/(q−ζ)²+2P_n(q)/(q−ζ)³]/P'_n(ζ)。
这是原系数本身的特征零全谱二阶和，既容许 b₂ 非单位也容许 b₂=0；只要某层整体不被 p^n 除尽即由 R303(6),(8) 回 usual full Sha。各 primitive 参考非零、各真实源和代数性及整余式精度并未给出在无穷不同 p 的总和非零。

此节沿 §§69–74 的全部原源、共同 C_p、q 和参考规范。任意可用层之间的 tame 标号周期已固定；没有将单条射线的 Gauss 比值任意重归一。

## 76. 保留更深的原物理射流校验

在同一奇层盘赋 wt(p)=d, wt(t)=1。真实 g_γ−t∈(pt,t^(d+1))、qj/u−1∈(p,t^d)，直接作用于任一单项得到 D 提升此整权至少 d，故 [t^h]D^iH∈p^max(0,ceil((id−h)/d))O。i<p 时 c_i=[t^(id)]D^iH 是单位。令 Y=e_Λ^⋆G₁₇。若原 s_d 非单位，R303(6)给 b₂∈p²O；由 R303(25)的偶估值排 λ=3 得 b₃∈pO（若 b₂=0 亦成立）。真实四倍窗逐次读取
 b₄ mod p=[t^(4d)]Y/c₄，
 b₃/p mod p=[t^(3d)](Y−b̃₄D⁴H)/(pc₃)，
 b₂/p² mod p=[t^(2d)](Y−b̃₄D⁴H−p b̃₃′D³H)/(p²c₂)。
波浪号分别是前一余数的任一提升。b₄ 提升误差到 2d 至少 p³，b₃/p 提升误差亦至少 p³，所有 i≥5 同样；在 3d 行所有 i≥5 至少 p²。前一结论不由 s_d 取单位得到。跨无穷 p 的原系数算术非零仍待证。

本节的 H=e_Λ^⋆G₁、Y=e_Λ^⋆G₁₇、D=q⋆γ−1 和 b_i=C_p[T^i]A_p^σ(T) 均为 §§69–75 的同一实际对象。所有 i≥5 的无穷尾由整权过滤在模 p³ 的各指定系数中一次控制，不是截去原高尾。
