# R1 — 惯性素位的 Kronecker 矩 Cartier 消极与整 Newton 插值

2026-12-13。原 E137/E219 的实际临界值的解析整性定理；不是 G1/G2。未完成全部同行先权核对。与 Sha 的接口明确列为待审外部命题。

## 1. 命题

设 n=137,219，D=n²，E:y²=x³−Dx，K=Q(i)，Γ=Ω O_K 为 dx/(2y) 的复周期格，Ω>0 为最小正实周期。f=8n，ψ((α))=χ(α)α，χ 为模 f 的四次单位值特征，χ(ε)=ε⁻¹。取 p≥11、p≡3 mod4、p∤2n，v_p(p)=1，m=(p+1)/4。沿 Jaswal (2026-12-09) §2.1、(6.1)–(6.2) 的实际临界值归一：

$$u=-\frac{D^m(-1)^m}{2(p+1)}\binom{2m}{m}\in\mathbf Z_p^\times,\qquad V_j=(p\pi/u)^j f^{(p-1)j}\frac{L_f(\bar\psi^{(p+1)j+1},pj+1)}{\Omega^{(p+1)j+1}}\quad(j\ge0).$$

V_0 按中心解析延拓解释，为零：两条曲线有理秩二，解析秩零的 CM BSD 秩定理（亦可用 Kolyvagin）排除中心非零。j≥1 的 Euler 乘积绝对收敛且非零。

**定理。** 原 V_j 有唯一闭单位盘解析插值 Φ，甚至在 |J|_p≤p^{3/5} 解析。Newton 展开为

$$\Phi(J)=\sum_{l\ge0}A_l(J)_l,\qquad (J)_l=J(J-1)\cdots(J-l+1),\quad A_l=\frac{1}{l!}\sum_{j=0}^l(-1)^{l-j}\binom lj V_j\in\mathbf Q.$$

$$v_p(A_l)\ge l\quad(0\le l\le p-2),\qquad v_p(A_l)\ge \frac{69}{110}l-\frac{43}{440}\quad(l\ge0).\tag{1}$$

因此 H≥1、p≥max(11,2H+3) 时有逐 Taylor 系数同余

$$\Phi(J)\equiv\sum_{l=0}^{H-1}A_l(J)_l\pmod{p^H\mathbf Z_p[[J]]}.\tag{2}$$

关键是首段斜率 1，而非仅用约 3/4 的粗 Gauss 斜率。以下不用未审外稿的 Selmer 命题。

## 2. 正式对数和全局 Gauss 权

取 x=w⁻²、y=−w⁻³(1−Dw⁴)^{1/2}，则
$$z(w)=\sum_{t\ge0}\frac{\binom{2t}{t}(D/4)^t}{4t+1}w^{4t+1}.$$
若 a=v_p(4t+1)，t 的前 a 个 p 进数字交替为 (3p−1)/4、(p−3)/4（最低位开始），t+t 至少有 ceil(a/2) 次进位。由 Kummer 公式该系数赋值≥−floor(a/2)≥−4t/(p²−1)，末步用 p^a−1≥floor(a/2)(p²−1)。取 v_p(η)=s>1/(p²−1) 有理，z(ηW)/η 整且线性项 W，逆级数亦整。令 s 降至 r₀=1/(p²−1)，得 w(z)/z=1+k(z)，k 仅正 4 倍数次项，第 d 项赋值≥−d/(p²−1)。特别 d<p²−1 时整。

写 λ(z)=log(σ(z)/w(z))=Σ_{4|d,d≥4}g_d z^d。由 (log σ)''=−℘=−w⁻²，
$$z^2\lambda''=1-(1+k)^{-2}-\frac{z^2k''}{1+k}+\frac{(zk')^2}{(1+k)^2}.$$
Gauss 权 r₀ 下右边整（微分乘整数指数、整幂反演皆保权），故
$$v_p(g_d)\ge-\lfloor d/(p^2-1)\rfloor-v_p(d(d-1)).\tag{3}$$
d≠p+1 时右边≥−(d−4)/(4(p−1))。详证：a=v_p(d(d−1)), ν=floor(d/(p²−1))。a=ν=0 显然；a=0,ν≥1 用 d(p−3)≥4(p+1)；a=1,ν=0 时因 4|d，除 d=p+1 外 d≥4p；a=1,ν≥1 用 ν(p²−1)≥4(p−1)(ν+1)+4。a=2 时 d≥3p²+1，故 d(p−3)≥8(p²−1)+4(p+1)；a≥3 时 d≥p^a≥a(p²−1)+p+1（由 a=3 归纳），p−3≥4，故 d(p−3)≥4a(p²−1)+4(p+1)。最后两种以 ν≤d/(p²−1) 即得。下节证 g_{p+1}−u/p 整。

非零 p' 阶点 Q，z_Q 为复坐标，设
$$K_Q(z_1,z_2)=\exp(-\pi\bar z_Q z_2/\Omega^2)\frac{\sigma(z_1+z_Q+z_2)}{\sigma(z_1+z_Q)\sigma(z_2)},\quad
K_Q^\circ=z_2K_Q\exp[-(u/p)(z_1^pz_2+z_1z_2^p)].$$
F_Q(z)=K_Q(0,z)，N=ord(Q)。由 i 对称及 Legendre 关系，ζ 的准周期 η(γ)=π\barγ/Ω²，F_Q^N 是椭圆函数，除子 N(−Q)−N(O)，首 Laurent 系数 1；这些条件确定它，故定义在 K(Q)。在 p 良约化整模型上 −Q 与 O 不相交，可能的垂直除子是整条特殊纤维，首 Laurent 系数 1 排除其重数。于是 w^NF_Q(z(w))^N 是常数项 1 的整单位级数。N 是 p 单位，唯一常数项 1 的 N 次根 U_Q(w)=wF_Q(z(w)) 整（逐阶求根只除 N）。p' 阶 torsion 所在局部域未分歧。

代数恒等式
$$K_Q^\circ=\frac{U_Q(w(z_1+z_2))}{U_Q(w(z_1))}\frac{z_2}{w(z_2)}\exp(\Delta),$$
$$\Delta=\lambda(z_1+z_2)-\lambda(z_1)-\lambda(z_2)-(u/p)(z_1^pz_2+z_1z_2^p).\tag{4}$$
在 Gauss 权 r=1/(4(p−1))≥r₀ 下前两单位因子整。Δ 只含混合项，d=a+b≠p+1 的项由(3)改进有赋值+dr≥4r。d=p+1 时 b=1,p 的项减 u/p 后整（(p+1)g_{p+1}−u/p 整），1<b<p 时二项式系数被 p 整除。因此 Δ 最小权≥1/(p−1)，v_p(t!)≤(t−1)/(p−1) 保证 exp Δ 整权。故
$$v_p(K^\circ_{a,b}(Q))\ge-(a+b)/(4(p-1)),\qquad K^\circ_{a,b}=[z_1^az_2^b]K_Q^\circ.\tag{5}$$

## 3. Cartier 消去首 p² 阶内的额外极点

关键引理：
$$[z^{tp-1}]\wp(z)\equiv0\bmod p\quad(2\le t\le p-1),\qquad [z^{p-1}]\wp(z)\equiv\binom{2m}{m}(D/4)^m\bmod p.\tag{6}$$
在特殊纤维上取 Z 为 z(w) 截断至次数<p² 后的约化（整，线性项 w）。dz/dw=(1−Dw⁴)^{-1/2}，所以 ω=(1+O(Z^{p²−1}))dZ。逆参数与 w(z) 的整截断在次数<p² 一致；倒数平方的误差最早 p²−3 次。因此 xω=(℘(Z)_{<p²−3}+O(Z^{p²−3}))dZ（负次数保留）。Cartier 作用于 xω，唯一二阶极点在 O，无留数。局部公式 C(Σa_sZ^sdZ)=Σa_{pk−1}^{1/p}Z^{k−1}dZ 显示不产生任何负次项，其余点也正则。因此 C(xω)=cω。在 w 参数算常数 c=[w^{p−1}]w⁻²(1−Dw⁴)^−1/2=binom(2m,m)(D/4)^m（F_p 完美）。在 Z 参数中 ω/dZ 的 1 至 p²−2 次项全零，故上述 t≥2 的系数全零，tp−1<p²−3，t=1 给 c。证(6)。

令 s_d=[z^d]log(σ(z)/z)，则 d(d−1)s_d=−[z^{d−2}]℘。由(6)，d≡1 modp、d<p²−1 且 d≠p+1 时 s_d 整。相同范围 log(w/z) 的 d 项整（d 是单位，乘 d 后由 zk'/(1+k) 读出）。所以 g_d 整。d=p+1 时 2^{(p−1)/2}≡(2/p)=(−1)^m，故 c≡−(p+1)u，推出 s_{p+1}−u/p 整，g_{p+1}−u/p 亦整。

对 1≤l≤p−2 考察 a≤lp、b≤l+1 矩形。总次≤(p+1)l+1≤p²−p−1，所以(4)前两单位因子皆整。Δ 的混合项 d=a+b：p∤d(d−1) 时(3)给整；p|d 时 g_d 至多一阶分母且 1≤b≤p−1，p|binom(d,b)，相乘整；p|d−1 时用上段，唯一极点项 d=p+1 已扣除。整个矩形整。exp Δ 中贡献到矩形的 Δ^t/t! 只可能 t≤l+1≤p−1，故整，得到
$$K^\circ_{lp,l+1}(Q)\in\mathcal O_{K(Q),p}\quad(1\le l\le p-2).\tag{7}$$
l=0 同理。这里是新增斜率来源，不从粗(5)自动推出。

## 4. 原 torsion 和及 Newton 系数

定义 R_j(Q)=j!(p/u)^j[z_1^{pj}z_2^{j+1}](z_2K_Q)。把(4)扣除的两个指数乘回，第一指数取次数 j−l，第二取 h，系数抽取得
$$R_j(Q)=\sum_{l\ge0}(j)_lB_l(Q),\quad B_l(Q)=\sum_{h\ge0,\;pl\ge h,\;l+1\ge ph}\frac{(p/u)^{l-h}}{h!}K^\circ_{pl-h,l-ph+1}(Q).\tag{8}$$
整数 j 时 l>j 消失。l≤p−2 只有 h=0，(7)给 v_p(B_l)≥l。一般由(5)及 v_p(h!)≤h/(p−1) 得每项赋值≥a_p(l−h)−1/[4(p−1)]−h/(p−1)，a_p=(3p−5)/[4(p−1)]。h≤(l+1)/p 给下界
$$\left(\frac{3p-5}{4p}-\frac1{p(p-1)}\right)l-\frac{4p-1}{4p(p-1)}\ \ge\ \frac{69}{110}l-\frac{43}{440}.$$
两系数在 p=11 达最坏值。|J|_p≤p^{3/5} 时 v_p((J)_l)≥−3l/5，故收敛且解析。

Q_c 的坐标 Ωc/f，c∈(O_K/f)^×，置 A_l=(4f)⁻¹Σ_c χ(c)B_l(Q_c)，Φ=Σ_l A_l(J)_l。p∤4f，估值保留。验证是实际临界值而非模型：Bannai–Kobayashi Theorem 1.17 的 Kronecker 展开给 j≥1 时
$$R_j(Q)=(p\pi/(u\Omega^2))^j\sum_{\gamma\in\Gamma}\frac{(\bar z_Q+\bar\gamma)^j}{(z_Q+\gamma)^{pj+1}}.$$
符号 (−1)^{(p+1)j}=1，(p−1)j+1>2 保证绝对收敛。令 α=c+fβ、β∈O_K，z_Q+γ=Ωα/f。p+1 为4倍数且 χ 为四次单位值，χ(α)\barα^j/α^{pj+1}=\barψ((α))^{(p+1)j+1}N(α)^{-pj-1}。每个互素理想有四个生成元，权相同；合并 f 幂和 4f 因子，得 Φ(j)=V_j。j=0 同一生成式的 e^*_{0,1}，先在绝对收敛域重排再解析延拓，给 V_0。

R_j(Q) 的代数性与 Galois 相容性由 F_Q^N 的唯一下降及(4)得到；经典 CM reciprocity 对 torsion 的作用为 Q_c↦Q_{ψ(b)c}（或逆，视 Artin 约定），且 χ(ψ(b))=1，因为 ψ((α))=χ(α)α，χ(ε)=ε⁻¹。故加权总和固定于 Gal(K(E[f])/K)；复共轭给实数（Hecke 值实），V_j∈Q。有限差分在 0,…,l 提取 Newton 系数，Δ^l(J)_k|_0 为 l! 若 k=l，其余为0，给 A_l 公式和有理性。解析恒等定理给唯一性。H≥1、p≥max(11,2H+3) 时 l≥H 若≤p−2 用首段斜率，若≥p−1≥2H+2 用全局界，均 v≥H；(J)_l 系数整，得到(2)。证毕。

## 5. 明确条件性的原 Sha 接口（未用于上述证明）

若 Jaswal 2026-12-09 定理1.2(i) 成立（未完成其 Proposition 6.4、Lemma 3.3 及 Coleman/Kato/Fitting 的独立证明），则
$$2a+\log_p\#\Sha(E/\mathbf Q)[p^a]\le v_p(V_{p^{a-1}}).$$
V_1≠0 故 r=ord_0Φ 有限。大 a 时右边=r(a−1)+v_p([J^r]Φ)，左边=(2+δ)a+O(1)，δ 为 usual Sha 主部可除余秩。于是 2+δ≤r；由 p-parity δ 偶，r≤3 充分保证 δ=0。H=4 时
$$\Phi(J)\equiv V_1J+\frac{V_2-2V_1}{2}J(J-1)+\frac{V_3-3V_2+3V_1}{6}J(J-1)(J-2)\pmod{p^4}.$$
若 usual 主部无限，则 r≥4，故 V_1,V_2,V_3 均被 p⁴ 整除。此为条件接口，不登记任何新成功 p。仍缺原无限非零，不能将此整性改进当 G1。

## 6. 来源与范围

- Manvir Jaswal，https://hexagonmath.org/2612.00903v1 ，2026-12-09，原 PDF §6.1–6.3，pp.36–48。使用临界值定义，重建 Gauss/系数公式，加入 Cartier 消极；未以未审算术上界作黑盒。
- Bannai–Kobayashi, Algebraic theta functions and the p-adic interpolation of Eisenstein–Kronecker numbers, 2010，https://arxiv.org/abs/math/0610163v4 ，Theorem 1.17（PDF p.17）。
- 本结论同时覆盖原两条曲线与所有规定惯性 p，不需要换旧点或测试权。与同行旧惰性曲率、Newton polygon 结果的完整先权比较尚待核查；无跨 p 非零下界。
