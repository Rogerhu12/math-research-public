

# R1077：双二次域的真实余循环与整反圆分矩

本卷承 [七同源与同处派生类](R1077-e63-seven-isogenies-and-same-place-derived-pairings.md) §§27–42，沿原编号。固定E63的通常全Sha主目标仍未完成。

## 43. 全双二次迹格、两七图与完整Gauss相位

**状态：本节显示的实际恒等、整性和比较已证明；原指定低阶矩的独立非零仍未证明。**

采用 D17–D18 的所有规范。$d=(\delta+b)/2$、$d^2=\delta d-1$，$\bar d$ 表示绝对复共轭时等于 $-d$。以下另记 $d'=d^{-1}=(\delta-b)/2$ 以表示相对 $F/K$ 共轭。令
$$
g(z)=(U,V)=(\operatorname{Tr}_{F/K}(z),\operatorname{Tr}_{F/K}(dz)).
$$
这是 Colmez–Schneps III 公式 (31) 对有序基 $B=(1,d)$ 所取的真实变量。若其有向基取反序，就同时交换两迹和行列式的符号。

### 43.1. 驯导子格正好是两份 $252\mathcal O_K$

将 $z=x+dy$ 直接代入，得
$$
U=2x+\delta y,\quad V=\delta x-5y,\quad
7x=5U+\delta V,\quad 7y=\delta U-2V .
$$
因而 $g(\mathcal O_F)$ 是满足 $V\equiv4\delta U\bmod 7\mathcal O_K$ 的全部整对。一个方向由 $2V-\delta U=-7y$，另一个方向用上述逆式，特别是 $5+4\delta^2=-7$。由 $b=2d-\delta$，
$$
g(bz)=-7(y,x+\delta y),\qquad
g(36b\mathcal O_F)=252\,\mathcal O_K^2 .
$$
故 (31) 在每个驯平移类上只需单个笛卡尔格，不引入任何额外的陪集代表。相对范数同样有整解释
$$
7N_{F/K}(z)=U^2-\delta UV+V^2.
$$
这是 $4N(z)=U^2+7y^2$ 代入逆变换所给。设 $\eta_{36}$ 为 $\varepsilon_{63}$ 在 $4\delta^4\mathcal O_K=36\mathcal O_K$ 的完整局部因子，非单位处延零。在 $\mathcal O_K/(252)$ 两份中，广义物理标记的权恰为
$$
\mathbf1_{\,V\equiv4\delta U\pmod7}\,
\eta_{36}\!\left(7^{-1}(U^2-\delta UV+V^2)\right)
\chi^2(U_\kappa)\chi^{-2}(U_{\bar\kappa}).
$$
七部一旦有任一坐标为零就延零。因为在 $\kappa,\bar\kappa$ 的每个相对分歧标记上 $U\equiv2z$，故两处的因子 $2$ 相消。乘子 $4\delta$ 分别剩余 $+1,-1$，所以两个一维 Kronecker 核的七处第一轴标记严格为同一 $E[7]$ 上的 $(S,[4\delta]S)$，只有 $36$ 个双本原 $S$ 留下。两个独立的 $\mathcal O_K/(36)$ 标记仍必须各自求遍。

在 $2$ 处，$d$ 的两根模 $4$ 是 $\omega+2,\omega+3$，故该处的因子还可严格写为 $\varepsilon_2(V-(\omega+2)U)\varepsilon_2(V-(\omega+3)U)$，因为 $\varepsilon_2(7)=1$。在 $\delta$ 处，上式给真正的未分歧二次范数，任何一项非单位即该处为零。这一表达保留 $U,V$ 在 $2,\delta$ 的非本原坐标，只要求相对范数为单位。

每个局部 $p$ 坐标中的相同格替换以首行列式 $-7$ 作用，所得 $U,V$ 的特征零线性变换为整可逆。实际 $p$ 进测度须在 Colmez–Schneps III (32) 的平滑平移与相位后读取。以上有限式固定的是未平滑的广义驯试函数及其 (31) 的两条 Kronecker 格。若项目取 (32) 的每一双平移，亦须保留平移后的全标记和相位。

[Colmez–Schneps III §3，公式 (31)–(33)](https://www.numdam.org/item/CM_1992__82_2_143_0/)。

### 43.2. 全部驯标的精确 Fourier 相位

记 $w(U,V)$ 为 D19 中在 $(\mathcal O_K/(252))^2$ 上延零的完整权，$\mathrm e(t)=\exp(2\pi i t)$。取
$$
\widehat w(P,Q)=\sum_{U,V}w(U,V)\,
\mathrm e\!\left(\operatorname{Tr}_{K/\mathbf Q}
 \frac{PU+QV}{252\delta}\right).
$$
由于绝对不同理想 $\mathfrak D_F=(\delta b)$，有 $\mathfrak D_F\mathfrak f_0=(-252\delta)$。D19 给 $z\mapsto g(z)$ 在完整标记之间的单射。频率配对等于 $\mathrm e(\operatorname{Tr}_{F/\mathbf Q}((P+dQ)z/(252\delta)))$，在 $\mathcal O_F/\mathfrak f_0$ 上是本原的加性傅里叶变换。若 $P+dQ$ 是模 $\mathfrak f_0$ 的单位，用它乘标；若不是单位，则在失去本原性的某素处被一个最后非平凡的主单位固定该加性字符，而本原乘法角色在该群非平凡。故
$$
\widehat w(P,Q)=9072\,\eta(P+dQ)^{-1},
$$
非单位处延零。特别是双七权为
$$
\chi^{-2}(P_\kappa+Q_\kappa)
\chi^2(P_{\bar\kappa}-Q_{\bar\kappa}),
$$
其余全部父权为 $\varepsilon_{36}^{-1}(P^2+\delta PQ+Q^2)$。

以下核单一相位。频点 $(1,0)$ 的和是 $G_F=\sum_z\eta(z)\mathrm e(\operatorname{Tr}_{F/\mathbf Q}(z/(252\delta)))$。相对于模 $4,9,b$ 的三个 CRT 幂等元可取 $189,28,36$，合计 $253\equiv1\bmod36b$。在七部，$z\bmod b$ 可取在 $\mathcal O_K$，故绝对迹实为 $\operatorname{Tr}_{K/\mathbf Q}(2z/(7\delta))$。$2/\delta$ 在 $\kappa,\bar\kappa$ 分别为 $+1,-1$。两个 Gauss 和互为复共轭，乘积 $7$。在二部，$F/K$ 分裂，因此因子严格等于
$$
\left\{\sum_{t\bmod4}\varepsilon_2(t)\,
\mathrm e\!\left(\operatorname{Tr}_{K/\mathbf Q}
\frac{3t}{4\delta}\right)\right\}^{\!2}=16.
$$
括号是实数，因为 $t\mapsto\bar t$ 使乘法与加性两角色同取共轭；因本原性其绝对值为 $4$。

三部的扩张未分歧二次。对 $t\in\delta^2\mathcal O_K/\delta^4$，存在唯一 $c\bmod\delta^2$ 使 $\varepsilon_\delta(1+t)=\mathrm e(-\operatorname{Tr}_{K/\mathbf Q}(ct/(9\delta)))$，因为 $1+t$ 上的乘法化为加法且迹对偶完美。最后一层非平凡迫 $c$ 为单位。取 $c$ 的整代表。对 $t\in\delta^2\mathcal O_F/\delta^4$，因 $N(1+t)\equiv1+\operatorname{Tr}_{F/K}t\bmod\delta^4$，上述同一公式适用于 $F$ 的绝对迹和提升的乘法角色。将三部的 $z=z_0(1+t)$ 先对 $t$ 求和，内和仅在 $z_0\equiv c\bmod\delta^2$ 时留下该群阶。在 $F$ 与 $K$ 同取代表 $z_0=c\in K$，故 $F$ 的三因子严格等于
$$
\left\{\sum_{v\bmod9}\varepsilon_\delta(v)\,
\mathrm e\!\left(\operatorname{Tr}_{K/\mathbf Q}
\frac{v}{9\delta}\right)\right\}^{\!2}=81.
$$
具体地，剩余群阶在 $F$ 是 $K$ 的平方，$\eta_\delta(c)=\varepsilon_\delta(c)^2$，$\operatorname{Tr}_{F/K}(c)=2c$。括号同样为实且本原，绝对值为 $9$。于是 $G_F=7\cdot16\cdot81=9072$。这个有符号常数同时适用于所有指定的普通 $p$。

### 43.3. 两个单极的固定重量三边界

将 $w$ 分别对 $V$ 和 $U$ 求和，得 $m_1$ 和 $m_2$，均以余下的坐标作自变量。D20 给出
$$
\widehat m_1(P)=\widehat m_2(P)=9072\,\varepsilon_{63}^{-2}(P).
$$
第二式用 $N(d)=1$，两个式子均保原延零。$\varepsilon_{63}^2$ 的准确导子为 $126=2\cdot9\cdot7$。在 $2$ 处，原角色的符号二次因子平方消去，模 $2$ 的三次角色仍本原；在 $\delta$ 处，最后的非平凡层阶三，两七处的角色为本原三次。因此模 $252$ 上的延零亦仅依赖模 $126$。

可在模 $126$ 的完整 Fourier 中严格定号。令
$$
g_{126}=\sum_{c\bmod126}\varepsilon_{63}^{-2}(c)
       \mathrm e\!\left(\operatorname{Tr}_{K/\mathbf Q}\frac{c}{126\delta}\right).
$$
在模 $2,9,7$ 分别取 CRT 幂等元 $63,28,36$。二部的加性字符是 $\mathbf F_4$ 的绝对迹，非平凡三次角色在 $1,\omega,\omega^2$ 给出的 Gauss 和为 $1-\omega-\omega^2=2$。七部的共同加性尺度 $2/\delta$ 在两剩余域相反，乘法两角亦互逆，故为 $7$。三部的核为 $\mathrm e(\operatorname{Tr}_{K/\mathbf Q}(2c/(9\delta)))$；D20 的偶导子驻相表明其 Gauss 和为 $9$ 乘一个 $9$ 次单位根（乘法角色阶 $3$，绝对迹分母至多为 $9$）。绝对共轭使该和为实数，故为 $+9$。于是 $g_{126}=126$。对 $P\bmod252$ 取一维逆 Fourier，如果 $2\nmid U$，四个模 $126$ 的提升相消。如果 $U=2u$，共同负号因 $\varepsilon_{63}^2(-1)=1$ 不生相位。得
$$
m_1(U)=m_2(U)=
\begin{cases}
72\,\varepsilon_{63}^2(u),& U=2u,\quad u\bmod126,\\
0,& U\notin2\mathcal O_K/(252).
\end{cases}
$$
此处 $9072\cdot4\cdot126/252^2=72$。总质量为零。

选择物理 $K$-CM 格 $L=\Omega\mathcal O_K$，令 $T_u=\Omega u/126\bmod L$。未施加 (32) 的双 Kronecker 核的双极系数即总质量，为零。若用标准平移核
$$
\Theta_{T,0}(z,t)=
 e^{-t\overline T/A}\frac{\theta(z+T+t)}{\theta(z+T)\theta(t)}
$$
（精确的酉平移指数随标准的 $\theta$ 规范同步，留数为 $1$），其 $t_1=0$ 的单极系数是对另一核以 $m_2$ 加权的和，$t_2=0$ 同理。对于 $t=0$ 的有限部，$z$ 的导数是 $-\wp(T)+c_L$；$c_L$ 与 $T$ 无关，故总质量使其消失。两个单极在对方的 $z$ 方向都给同一代数读数
$$
-72\sum_{u\bmod126}\varepsilon_{63}^2(u)\wp(T_u)
=-\frac{72\cdot6\cdot126^2}{\Omega^2}\,
  \overline{L(\psi_{63}^2,2)}\ne0 .
$$
格和等式可从按每个剩余类的 $\wp$ 求和得到：减去 $0$ 类的 Eisenstein 公共项因总质量消失，单位轨的 $\varepsilon^2$ 同 $u^{-2}$ 抵消，每个理想有六个代表。严格的边值可先按 $|a|^{-2s}$ 正则化再取 $s=0$；在每个完整模 $126$ 格单元用有限权减去一个公共项，剩余为 $O(|a|^{-3})$，且正则化的相应上界在 $0\le s\le1/4$ 一致可和。因此不依赖条件求和的次序。

为核非零，将 $\psi_{63}^2$ 以 $N^{-1}$ 酉化，记为 $\vartheta$，其平方仍因无穷型而非平凡。Hecke 的解析延拓给 $L(s,\vartheta)$ 和 $L(s,\vartheta^2)$ 在 $s=1$ 全纯。在所有坏素同删 Euler，$3+4\cos t+\cos(2t)\ge0$ 表明对 $s>1$，
$$
\zeta_{K,S}(s)^3 |L_S(s,\vartheta)|^4 |L_S(s,\vartheta^2)|\ge1.
$$
因为 $\zeta_{K,S}$ 在 $1$ 只有单极，这排除 $L_S(1,\vartheta)=0$。被删因子在 $1$ 处有限非零，从而 $L(\psi_{63}^2,2)\ne0$。物理坐标下这是一个固定非零代数数，仅有限多个素处不是单位。上述两个单极属于真实全驯试函数，尚须另计算 (32) 的平滑、四个 $p$ 位单位条件和正规剩余才能读出横向矩。
