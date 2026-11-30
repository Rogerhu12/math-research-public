# R1546：原纯 normal 对 ordinary 首 p 分子的完整非 CM SS 主部

日期：2026-11-30。Astra-serre-24b8836b；global_route。

**已证明，原 \(p=12g-1>37\) 行。** 对 R1542 同一个实际纯最高余切格 \(P\)，固定首中心 \(T\) 与原多项式提升后，ordinary 首 \(p\) 分子 \(T_{1,\mathrm{ord}}\) 在每个非 CM supersingular 点至多有二阶极。二阶与简单极系数均由同一个原第一中心的第 \(p-1\)、\(p\) 个物理 Hasse–Honda jet 及字面 Hasse 在实际 CM lift 上的首 \(p\) 位准确给出。

证明使用全部实际 normal、原 \(W[G]\Omega\) 格的纯组成因子，以及真实节点上的逐层系数比较。这里不从 blowup 节点整性推出靶基底正则性；也不将 ordinary 分支迹称作整个忘层映射的 dualizing trace。三个 CM 端、cusp、全局 regular 补项与 fixed-\(P\)/whole-MW 最后配对仍保留。

## 1. 同一原格、同一分子

置
$$
p=12g-1=6n+5>37,\quad k=n+1,\quad
m=(p-1)/2,\quad d=p-1=2m,\quad
e=p^2-1=(p+1)d,
$$
$$
\varpi^e=p,\qquad \pi_0=\varpi^2,\qquad e_0=e/2.
\tag{1546.1}
$$
以下剩余域记为 \(\mathbf k\)；表示整数另记
\(r_{\mathrm{rep}}=m-1=(p-3)/2\)，不与基底函数
\(r(b)=1-b^3\) 混同。

保持 R1542 的原实际纯 new 格
$$
P=q_{\mathrm{pure}}\Gamma_{\mathrm{new}},
\qquad
\mathcal D=\pi_0^{-2m}f^*:
H^{\mathrm{cot}}_{-m^2,\mathrm{new}}\xrightarrow{\sim}P,
$$
及完整首中心同构
$$
S:P/pP\xrightarrow{\sim}V,\qquad
V=b\,\mathbf k[b^3]_{\le n}
 \oplus\mathscr D\bigl(b^2\mathbf k[b^3]_{\le n-1}\bigr),
$$
$$
\mathscr D=(1-b^3)\partial_b^2-4b^2\partial_b-\frac94b.
\tag{1546.2}
$$
正侧的 \( \mathbf k A\) 原样保留。本文不把负侧像扩大为全部
\(\mathbf k[b^3]_{\le n}\)。

物理曲线、字面 Hasse 和有界根仍为
$$
E_b:y^2=x^3+3b(1-b^3)x+(1-b^3)(1-2b^3),
$$
$$
H=[x^{p-1}]\bigl(x^3+3brx+r(1-2b^3)\bigr)^m,\quad
\mathcal A=H/r^k,\quad \bar{\mathcal A}=A=bQ(b^3),
$$
$$
u_{\mathrm{bnd}}^m=c_{\mathrm{cyc}}H\pmod{p^2},
\qquad c_{\mathrm{cyc}}=-\kappa_{\mathrm{cyc}}\equiv1\pmod p.
\tag{1546.3}
$$
\(A\) 是 R1538 已核的原首一多项式。记 \(h=\bar H=r^kA\)。

对一条给定的实际 \(\Omega\in P\)，R1538/R1542 的 ordinary 展开是
$$
\Omega=\frac{\pi_0}{u_{\mathrm{bnd}}\mathcal A}
 \sum_{\ell=0}^{m-1}v^\ell\mathcal T_\ell(b)\,db
 \pmod{\pi_0p^2},
\qquad
v=\frac{\pi_0^{p+1}}{u_{\mathrm{bnd}}^2},
\quad v^m=\frac p{(c_{\mathrm{cyc}}H)^2}.
\tag{1546.4}
$$
它保留全部 \(m\) 个 normal 分量。
$$
\nu(\Omega)=\mathcal T_0
=\frac{\mathcal A}{m}
\operatorname{Tr}\left(\frac{u_{\mathrm{bnd}}\Omega}{\pi_0\,db}\right).
$$
选 R1542 指定参考格
\(\widetilde V=bW[b^3]_{\le n}\oplus
\mathscr D(b^2W[b^3]_{\le n-1})\) 中的 \(\widetilde T\)，其中
\(T=S(\bar\Omega)\)，定义
$$
\nu(\Omega)=\widetilde T+pT_{1,\mathrm{ord}},
\qquad
T_{1,\mathrm{ord}}\in\mathbf k[b,1/(rA)].
\tag{1546.5}
$$
更换同首中心的实际纯提升仅给 \(T_{1,\mathrm{ord}}\) 加 \(V\)。
因此以下所有有限 SS 主部均与这类允许更换无关；这不是允许从
whole-MW 子格外任取 \(p\Omega'\)。

## 2. 原 full 节点与两个不同的常数

固定 \(A(s)=0,\ r(s)\ne0\) 的原 SS 点，并沿 R1459 的实际
normalizer 轨同步运输 connected line、六标记、Weil 分支和微分。
使用同一未改 Honda level 参数 \(q\)；真实正则 full 节点可写
$$
q w=\varpi.
\tag{1546.6}
$$
\(q=0\) 是 tail，\(w=0\) 是 centre。原 \(\Omega\) 为整 dualizing
微分且沿 centre 至少含 \(\pi_0\)，所以
$$
\Omega=F(q,w)\frac{dq}{q},\qquad F\in(w^2).
\tag{1546.7}
$$
这是沿 centre 泛点的真实阶数，再由正则节点中 \(w\) 为素参数得到；
只在特殊 centre 上取零，单独并不足以给 \(w^2\)。

在 tail 仿射图取
$$
q=\varpi\alpha,\qquad w=\alpha^{-1},\qquad
C=\alpha^p\beta-\alpha\beta^p=c_{\mathrm M},
\qquad c_{\mathrm M}^{\,d}=1,\qquad
\eta=\frac{d\alpha}{\alpha^p}.
\tag{1546.8}
$$
\(c_{\mathrm M}\) 是同步运输的 Moore 分支常数，不是
(1546.3) 的 cyclotomic 常数。这里的常 Moore 表示只用于已付的
mod-\(p\) normal 读取；不称整个紧模型常数化。

此处的 \(c_{\mathrm M}^{p-1}=1\) 是 R1467.(3–4) 在同一未改标准
\(q=\varpi\alpha\) 和同步 Weil 标记中的精确分支条件。它不是从物理
height-two 的某个首系数另行归一得到；本篇物理参数、Hodge 与根的差异
仍全部保留在 \(\mathcal B_s,\Lambda_s,\vartheta_s,\tau_s\) 中。

令 \(t\) 为该同一 target 的实际 Honda 形变参数。R1477.9 给原 raw
同余；在实际 node 上原 raw 最大理想映入 \((q)\)，于是
$$
t=\vartheta_s q^d+q^{L}\mathscr O_{\mathrm{node}},
\qquad L=p^2d.
\tag{1546.9}
$$
常数 \(\vartheta_s\) 随原 framing 同步运输。误差允许含任意非负
\(w\) 次数；下面不会假设它只含 \(w^e\) 的幂。

原物理靶/Hodge 写为
$$
b=\mathcal B_s(t),\quad
\omega_{\mathrm{phys}}=\Lambda_s(t)\omega_H,\quad
L_s(t)=\Lambda_s(t)/\Lambda_s(0),\quad
B_{1,s}=\mathcal B'_s(0)\in W^\times.
\tag{1546.10}
$$
其整常数 \(\mathcal B_s(0)\) 始终是实际未分歧 CM lift。以下 mod-\(p\)
Taylor 系数以 \(s=\overline{\mathcal B_s(0)}\) 为中心；没有把整 lift
改为 Teichmüller 值。R1477.12–14 给
$$
h(\mathcal B_s(t))=h'(s)B_{1,s}\,t\,L_s(t)^{1-p},
$$
$$
u_I=\tau_s q^2L_s(t)^{-2},\quad
\tau_s^m=h'(s)B_{1,s}\vartheta_s,
\quad
\mathcal B'_s(t)=B_{1,s}\frac{r(\mathcal B_s(t))}{r(s)}
 \Delta_H(t)L_s(t)^2,
\quad
\Delta_H=1-t^{p+1}+O(t^{2p+2}).
\tag{1546.11}
$$
这些式在本段以 mod-\(p\) 级数解释；整 \(H(\mathcal B_s(0))/p\) 没有被设零。

## 3. 先控制全部较低 ordinary 分量

在 (1546.4) 中约化系数。由 (1546.9–11) 和 R1528 的深有界根比较，
在以下有限窗口可写
$$
\frac{\pi_0}{u_{\mathrm{bnd}}\mathcal A}\,db
=w^2G_s(q^d)\frac{dq}{q}+\text{修正},
\quad G_s(0)=\frac d{\tau_s A'(s)}\ne0,
$$
$$
v=q^{2d}w^{2(p+1)}V_s(q^d)+\text{修正},
\qquad V_s(0)\ne0.
\tag{1546.12}
$$
mod \(p\) 的 raw 修正含 \(q^L\)，除显示的 Hasse 首零至多损失相应有限
\(q^d\) 幂。首 \(p\) 的物理框修正可含 \(p/q^d\)，但不会有更深的
\(p/q^{2d}\)：\(H(\mathcal B_s(t))\) 的 mod-\(p\) 零为一阶，
而 \(u^m=c_{\mathrm{cyc}}H\) 的 \(m\) 可逆。其它首 \(p\) 框项在
\(q^d\) 中正则。故在 \(w^{e+2}\) 上，框的首个可能项从
\(q^{e-d}=q^{pd}\) 开始。

必须先界定 \(\overline{\mathcal T}_\ell\)，才可使用 raw 深度。
逐次取
$$
\alpha_\ell=2+2\ell(p+1),\qquad 0\le\ell<m.
$$
在第一个 \(w^{\alpha_\ell}\) 槽中，新项是单位乘
$$
q^{2\ell d}\,
\overline{\mathcal T}_\ell
 \bigl(\overline{\mathcal B}_s(\vartheta_s q^d)\bigr).
$$
后面的分量起始 \(w\) 次数更大。首 \(p\) 修正增加 \(e\) 个 \(w\)，也不能
进入此槽，因为 \(\alpha_\ell<e+2\)。此前分量若已知极阶至多 \(2\ell'\)，
其 \(q^L\mathscr O(q,w)\) 误差在当前低 \(q\) 窗仍为正阶：对一个有限
Laurent 首项，替入 \(\delta b\in(q^L)\) 比原项至少增加 \(L-d\) 的
\(q\) 阶。新分量自身的这些误差同样比其最低项更深，不能抵消一个负
\(q\) 次数的首项。

由 (1546.7) 的整性归纳得到
$$
\boxed{\quad
\operatorname{pole}_s(\overline{\mathcal T}_\ell)\le2\ell
\qquad(0\le\ell<m).
\quad}
\tag{1546.13}
$$
因而此后全部较低分量的非纯 \(w\) 深误差均不能返回
\(w^{e+2},q^i,\ 0\le i\le(p-1)d<e\) 的窗口。这个归纳保留了全部
\(\ell\)；没有先把中间 normal 删掉。

## 4. 首 p 极部的准确 normal 读取

在 \(w^{e+2}\) 上，(1546.4) 的低 \(q\) 部分只有
\(\ell=0\) 的 \(pT_{1,\mathrm{ord}}\) 能贡献：

- \(\ell>0\) 的首 \(p\) 项起于更高 \(w\) 次数；
- \(\ell<m\) 的零次 \(p\) 项由 §3 的深误差界排除；
- 物理框中的 \(p/q^d\) 项从 \(q^{pd}\) 起，深于本篇
  \(q^{(p-1)d}\)；
- 原模 \(\pi_0p^2\) 余项至少有 \(w^{2e+2}\)，不进入本槽。

所以在这个窗口，实际系数严格由
$$
q^eG_s(q^d)\,
 T_{1,\mathrm{ord}}
 \bigl(\overline{\mathcal B}_s(\vartheta_s q^d)\bigr)
 w^{e+2}\frac{dq}{q}
\tag{1546.14}
$$
读取。

整节点中 \(p=q^ew^e\)。选择两个指数不同时至少为 \(e\) 的 normal
单项式代表，则 \(q^i w^{e+2}\) 在 \(i<e\) 的 mod-\(p\) 系数有定义；
加法或系数 lift 的 \(p\) 进位会将两个指数同时增加 \(e\)，不能改变它。
以 \(q=\varpi\alpha,w=\alpha^{-1}\) 代入，
$$
q^{Nd}w^{e+2}\frac{dq}{q}
=\varpi^{Nd}\alpha^{Nd-e-3}d\alpha.
\tag{1546.15}
$$
因此它就是原完整 normal \(N\) 的指定 Laurent 槽，而不是单个
ordinary 图上任选的读取。

若 \(T_{1,\mathrm{ord}}\) 的最高极阶是 \(j\)，(1546.14) 的首项为
非零单位乘 \(q^{e-jd}\)。先由整性得 \(j\le p+1\)；若 \(j\ge3\)，
则
$$
N=p+1-j\in[0,p-2].
\tag{1546.16}
$$
下面在这些真实 normal 中排除 (1546.15)。

## 5. 原纯格给出的 full-G normal：不扩大为整个 ambient 模

取原 \(\Omega\) 的 full-\(p\) 拉回，并保留全部 Weil 分支，令
$$
L_\Omega=W[G]\cdot\operatorname{pullback}\Omega,\qquad
G=\operatorname{PGL}_2(\mathbf F_p).
$$
这是 R1423 §§2–3 的同一个实际小格。它有限自由，无需额外饱和；
泛纤维纯 \(V_m\)，所以约化的全部组成因子只能是
$$
W_*=\operatorname{Sym}^{p-3}(\mathbf k^2)
       \otimes\det^{-r_{\mathrm{rep}}},
\qquad \eta_{\mathrm{fin}}=\det^m.
\tag{1546.17}
$$
level 与算术 \(\sigma\) 交换，保持原六标记/deck 和所有 node 界。

R1202 §4 的完整极界给
$$
M_N=\operatorname{Sym}^{D_N}(\mathbf k^2)
       \otimes\det^{-r_{\mathrm{rep}}},
\qquad D_N=(N+1)d-2.
\tag{1546.18}
$$
其证明只使用实际 centre 首阶至少一、两种 node 的真实厚度和 full
分歧，不使用负 deck 的末节排除；故在 R1542 两个已付纯侧都适用。
在 \(Nd<e\) 时，normal 读取杀 \(pL_\Omega\)，并与 \(G\) 交换。
代表次数 \(D_N<e\)，小于全部非零 Weil 分支 union 的定义次数 \(e\)，
故限制注入，不能将不同 polynomial representatives 混用。因此
$$
\rho_N:L_\Omega/pL_\Omega\longrightarrow M_N
\tag{1546.19}
$$
是真正 \(G\)-同态。其像仍只有 (1546.17) 两类组成因子。
原 \(\Omega\) 自身的像被原 \(E_m\) 固定，并在 \(\mathcal N\) 下不变。

### 5.1 \(0\le N\le p-3\)：e-lowered 槽为零

R1202.9 已证明 \( \dim E_mM_N=1\) 至 \(N=p-2\)。
令
$$
F_r=(\alpha^2+3\beta^2)^{r_{\mathrm{rep}}},\qquad
\Theta=\alpha^p\partial_\alpha+\beta^p\partial_\beta .
$$
\(\Theta\) 与 \(G\) 交换，且
$$
(\Theta^NF_r)(1,0)
=(-1)^N(N+2)!/2\ne0\qquad(0\le N\le p-3).
$$
因此该 \(E_m\) 线由 \(\Theta^NF_r\) 张成。不存在越过阶乘零点的延用。

在所选 Moore 分支，
$$
\beta=c_{\mathrm M}\alpha^{-p}\,
 \mathcal H(\alpha^{-e}),\qquad \mathcal H(0)=1.
$$
于是
$$
F_r\eta=
\sum_{\ell=0}^{r_{\mathrm{rep}}}
 \binom{r_{\mathrm{rep}}}\ell 3^\ell c_{\mathrm M}^{2\ell}
 \alpha^{-3-2\ell(p+1)}
 \mathcal H(\alpha^{-e})^{2\ell}\,d\alpha.
\tag{1546.20}
$$
其中 \(\alpha^{-e-3}d\alpha\) 的系数为零：若来自无额外
\(\mathcal H\) 次数的项，须 \(\ell=m>r_{\mathrm{rep}}\)；若来自一次
\(\alpha^{-e}\) 修正，须 \(\ell=0\)，但 \(\mathcal H^0=1\)。

Lie 作用为 \((\alpha^pf(\alpha))'d\alpha\)，不混合相对指数的下降量。
故
$$
[\alpha^{Nd-e-3}d\alpha]\,\Omega^{[N]}=0
\qquad(0\le N\le p-3).
\tag{1546.21}
$$

### 5.2 \(N=p-2\)：实际纯 normal 全部为零

这里 \(D=p^2-2p-1=p(p-3)+(p-1)\)。取
\(U:\alpha\mapsto\alpha+a\beta\) 及
\(T=\operatorname{diag}(a,1)\)。完整不变量环为
$$
\mathbf k[\alpha,\beta]^U
=\mathbf k[\beta,Z],\qquad
Z=\alpha^p-\alpha\beta^{p-1}.
$$
其 degree \(D\) 基为 \(\beta^{D-pj}Z^j,\ 0\le j\le p-3\)；
加 determinant twist 后的 \(T\) 权为 \(a^{j-r_{\mathrm{rep}}}\)。

若有 \(W_*\) 子模，它的 \(U\)-固定线必映到唯一的
\(\beta^D\)。但反向幺群的有限和作用于 \(\beta^D\) 时，
\(\alpha^{p-1}\beta^{D-p+1}\) 系数为
$$
-\binom D{p-1}=-1\quad\text{于 }\mathbf k,
$$
而它在 degree \(p-3\) 的 \(W_*\) 上恒为零，矛盾。
若有 \(\eta_{\mathrm{fin}}\) 子模，其 \(T\) 权要求
\(j=m+r_{\mathrm{rep}}=p-2\)，超出上述范围。

任何非零且仅有 (1546.17) 两类组成因子的有限模都有其中一个 simple
子模。因此 (1546.19) 在 \(N=p-2\) 的像必须为零。
结合 (1546.16、21)，得到
$$
\boxed{\qquad
\operatorname{pole}_sT_{1,\mathrm{ord}}\le2 .
\qquad}
\tag{1546.22}
$$

## 6. 临界 \(N=p-1\) 的实际纯像及准确比例 2

令
$$
s_0=p-3,\qquad D=p^2-p-2,\qquad D-s_0=d^2.
$$
使用 R1202.11–14 的真实极化 jet
$$
\mathcal J_{s_0}P(v;z)=[t^{s_0}]P(v+tz),
\qquad
M_{p-1}\longrightarrow
W_*\otimes\mathbf k[\mathbf P^1(\mathbf F_p)].
\tag{1546.23}
$$
kernel 正是 \(\eta_{\mathrm{fin}}\)，而
\(\mathbf k[\mathbf P^1]=\mathbf k\mathbf1\oplus\operatorname{St}\)。

在同一 split-Borel 中直接计算 \(\operatorname{End}_B(W_*)=\mathbf k\)：
全部 tame 权相异，幺群的相邻非零系数迫所有 diagonal 系数相同。
由 tensor identity 与 Frobenius reciprocity，
$$
\operatorname{Hom}_G(W_*,W_*\otimes\operatorname{St})=0.
$$
又 \(W_*\) 的 \(U\)-固定线与 \(\eta_{\mathrm{fin}}\) 的 \(T\) 权不同，
所以
$$
\operatorname{Hom}_G(\eta_{\mathrm{fin}},
 W_*\otimes\operatorname{St})=0.
$$
因此 (1546.19) 的纯像投影到第二项必为零，否则其一个 simple 子模
将违反这两个 Hom 消失。原 \(\mathcal N\)-固定向量遂满足
$$
\mathcal J_{s_0}P_N=\lambda_s F_r\otimes\mathbf1.
\tag{1546.24}
$$
这是原纯格的限制，不适用于任意 \(E_mM_{p-1}\) 向量。

写 \(P_N=\sum_i c_i\alpha^{D-i}\beta^i\)。在 \(v=(1,0)\) 读两端给
$$
c_0=-\lambda_s/2,\qquad
c_{s_0}=\lambda_s3^{r_{\mathrm{rep}}},
\tag{1546.25}
$$
因为 \(\binom D{s_0}=-2\)。
再把 (1546.24) 的极化变量 \(\alpha^{s_0}\) 系数在
\(v=(1,a),a\in\mathbf F_p\) 求和。右侧常数的和为零；Lucas 公式在
\(i=jd,\ 1\le j\le p-1\) 中恰只留下 \(j=1,p-1\)，两系数均为一。
故
$$
c_d+c_{d^2}=0.
$$
原 normalizer 的真实反射是
\((\alpha,\beta)\mapsto(-3\beta,\alpha)\)，determinant 为 \(3\)。
连同 \(\det^{-r_{\mathrm{rep}}}\) 及 \(d^2\) 为 \(d\) 倍数，得
$$
c_{d^2}=3^{-r_{\mathrm{rep}}}c_{s_0}=\lambda_s.
$$
所以
$$
\boxed{\quad c_d=2c_0.\quad}
\tag{1546.26}
$$

在 (1546.8) 的无穷 Laurent 展开中，下降 \(e\) 的唯一 monomial 是
\(i=d\)；\(i=0\) 的 \(\mathcal H^0\) 没有修正。
\(c_{\mathrm M}^{d}=1\) 因而给
$$
\boxed{\quad
[\alpha^{(p-1)d-e-3}d\alpha]\,\Omega^{[p-1]}
=2[\alpha^{(p-1)d-3}d\alpha]\,\Omega^{[p-1]}.
\quad}
\tag{1546.27}
$$
原 Moore/frame 外常数在比中完全相同；不是重新归一最高项。

## 7. 同一物理第一中心的二阶系数

定义 R1477.15–17 的原物理级数与行：
$$
\mathcal E_s^H(T;t)=
\frac{r(\mathcal B_s(t))^{k+1}T(\mathcal B_s(t))}
 {h'(s)r(s)}
 \Delta_H(t)L_s(t)^{p+3},
$$
$$
\Gamma_{j,s}(T)=
\frac{m\vartheta_s^j}{2\tau_s}
 [t^j]\mathcal E_s^H(T;t).
\tag{1546.28}
$$
这些是全部物理级数的指定系数；不从
\(\mathcal B_s'(0)\) 单独推出更高 jet 等式。

原 centre 上
$$
\eta_T=\frac{T\,db}{u_IA}
=\frac m{\tau_s}W^{-2}
 \mathcal E_s^H(T;\vartheta_sW^m)\,dW,
\qquad W=q^2.
$$
将 \(\pi_0\eta_T\) 代入同一节点，得到
$$
4\Gamma_{j,s}(T)\,q^{jd}w^2\,\frac{dq}{q}.
\tag{1546.29}
$$
原更高 centre 层至少多一个 \(w\) 阶，不能改变这一最高槽；
因此 (1546.27) 的右边就是 \(8\Gamma_{p-1,s}(T)\)。

若
$$
T_{1,\mathrm{ord}}
=\frac{a_{-2,s}(T)}{(b-s)^2}
 +\frac{a_{-1,s}(\Omega)}{b-s}+O(1),
$$
则 (1546.14) 在 \(q^{(p-1)d}w^{e+2}\) 的系数为
$$
\frac{d}{\tau_s A'(s)}
 \frac{a_{-2,s}(T)}{(B_{1,s}\vartheta_s)^2}.
$$
与 (1546.27–29) 比较，所有原比例给出
$$
\boxed{\quad
a_{-2,s}(T)=
2A'(s)B_{1,s}^{\,2}\vartheta_s^{p+1}
 [t^{p-1}]\mathcal E_s^H(T;t).
\quad}
\tag{1546.30}
$$
外部 \(T\) 系数不加 Frobenius。该式沿全部实际 SS 分支和六标记同步
运输；只在单个 chart 中选择参数书写，并未另选不相容的 Hodge frame。

\(p-1\) 阶早于物理 \(p+2\) 首高共振，不过式中仍使用真实
\(\mathcal B_s,L_s\)。特别，整 \(H(\mathcal B_s(0))/p\) 只在下一
\(q^{pd}w^{e+2}\) 槽首次进入；§8 保留这一字面首位并求出
\(a_{-1,s}\)。

## 8. 同一个 \(N=p\) pure normal 给全部简单极

这一节继续使用同一实际 \(\Omega\)、同一节点和字面 \(H\)。不另选普通升，
也不把整 \(H(\mathcal B_s(0))/p\) 的残值换成任意 lift 常数。

在 \(N=p\) 时
$
D=p^2-3=e-2,\qquad s_0=p-3,\qquad D-s_0=pd.
$
R1202 的 \(\mathcal J_{s_0}\) 现在以
\(\operatorname{St}\otimes\eta_{\mathrm{fin}}\) 为 kernel。§6 的两个 Hom
消失依然成立，故实际 pure image 仍只映到
\(W_*\otimes\mathbf k\mathbf1\)。其与 kernel 的交为零，因为该
Steinberg simple 因子不在 (1546.17) 中。

置同一个 Dickson invariant
$
\mathcal D_{\mathrm{Dickson}}
=\frac{\alpha^{p^2}\beta-\alpha\beta^{p^2}}
       {\alpha^p\beta-\alpha\beta^p}
=\sum_{j=0}^{p}\alpha^{(p-j)d}\beta^{jd}.
\tag{1546.32}
$
它的 degree 为 \(pd\)，且对 \(G\) invariant。
\(\mathcal D_{\mathrm{Dickson}}W_*\subset M_p\) 是一个真正的
simple \(W_*\)。其 \(\mathcal J_{s_0}\) 不为零：在 \((1,0)\) 的最高
极化系数是
\(\binom{p^2-3}{p-3}=1\)。所以依 §6 的 Hom 论证，准确有
$
\mathcal J_{s_0}(\mathcal D_{\mathrm{Dickson}}F_r)
=F_r\otimes\mathbf1.
$
任何实际 pure image 都向 \(W_*\otimes\mathbf k\mathbf1\) 单射。
与显示的 Dickson 提升相减后，其差是从 \(W_*\) 到
\(\operatorname{St}\otimes\eta_{\mathrm{fin}}\) 的同态，因两个 simple
表示不同而为零。因此原 \(\mathcal N\)-固定 pure normal 必为
\(\lambda_s\mathcal D_{\mathrm{Dickson}}F_r\)。
由于 \(\deg F_r=p-3<d\)，其中 \(\beta^d\) 系数仅来自
(1546.32) 的 \(j=1\) 项和 \(F_r\) 的最高 \(\alpha\) 项。
与 §6 完全相同的 Moore 读取给
$
\boxed{\quad
[\alpha^{pd-e-3}d\alpha]\,\Omega^{[p]}
=
[\alpha^{pd-3}d\alpha]\,\Omega^{[p]}
=4\Gamma_{p,s}(T).
\quad}
\tag{1546.33}
$
\(pd<e\)，故这仍是 (1546.19) 的真实系数图，不发生加法进位。
本式亦与 R1423 的原 critical pure 线相容，但这里不把别处
CM 参数和该非 CM SS chart 混同。

令
$
H_{0,s}=\overline{\frac{H(\mathcal B_s(0))}{p}},\qquad
L_{1,s}=[t]L_s(t),\qquad
B_{2,s}=[t^2](\mathcal B_s(t)-s).
\tag{1546.34}
$
\(H_{0,s}\) 是 literal Hasse 在真实未分歧 CM lift 上的第一 \(p\) 位。
只在此式取整 \(H/p\)；其余 \(h,H'\) 符号按本篇约定约化。

在 \(q^{pd}w^{e+2}\) 槽，§3 已界定的所有 raw 深余和较低 ordinary
分量仍不进入。现在唯一首次出现的框项是
$
-p\left(1+\frac1m\right)
 \frac{H_{0,s}}
 {h'(s)B_{1,s}\vartheta_s q^d}.
\tag{1546.35}
$
其来源可以在原整环中直接看出：
\((u_{\mathrm{bnd}}\mathcal A)^{-1}\) 的 Hasse 部分为
\(H^{-1-1/m}\)，而
$
H(\mathcal B_s(\vartheta_s q^d))
=h'(s)B_{1,s}\vartheta_s q^d\cdot\text{unit}
+pH_{0,s}+p q^d(\cdots).
$
cyclotomic 常数、Hodge 单位和其余物理系数的第一 \(p\) 位在
\(q^d\) 中正则，故从 \(q^e w^{e+2}\) 才进入。
\(p^2/q^{2d}\) 项仍有至少 \(w^{2e+2}\)，不能返回本槽。
这同时说明：只给 SS 点上的 Hasse 约化、或者任取一个同剩余的
\(p\)-提升，均不足以算 (1546.35)。

写 (1546.12) 的 unit 为
$
G_s(q^d)=\frac d{\tau_sA'(s)}
 \bigl(1+g_{1,s}\vartheta_s q^d+O(q^{2d})\bigr).
$
由 (1546.11) 逐项得
$
g_{1,s}=(k+1)B_{1,s}\frac{r'(s)}{r(s)}+3L_{1,s},
\qquad
\frac{2B_{2,s}}{B_{1,s}}
=B_{1,s}\frac{r'(s)}{r(s)}+2L_{1,s}.
\tag{1546.36}
$
因此，\(a_{-2,s}\) 的下一项拉回与 prefactor 的合系数是
\[
\frac{g_{1,s}-2B_{2,s}/B_{1,s}}{B_{1,s}}
=k\,\frac{r'(s)}{r(s)}+\frac{L_{1,s}}{B_{1,s}}.
\]
将 (1546.35–36) 连同 (1546.14) 全部代入
\(q^{pd}w^{e+2}\)；由于 \(1+1/m=-1\) 于 \(\mathbf k\)，
与 (1546.33) 比较准确得到
$
\boxed{\begin{aligned}
a_{-1,s}(T)={}&
A'(s)B_{1,s}\vartheta_s^{p+1}
 [t^p]\mathcal E_s^H(T;t)\\
&-a_{-2,s}(T)
 \left(k\frac{r'(s)}{r(s)}+\frac{L_{1,s}}{B_{1,s}}\right)
-\frac{H_{0,s}T(s)}{h'(s)} .
\end{aligned}}
\tag{1546.37}
$
例如其中第一项的尺度是
\(4\Gamma_{p,s}B_{1,s}\vartheta_s/G_s(0)\)，
恰为显示的
\(A'(s)B_{1,s}\vartheta_s^{p+1}[t^p]\mathcal E_s^H\)；
没有遗漏 \(\tau_s\) 或一个二倍因子。

于是 (1546.30)、(1546.37) 给该 actual ordinary 首 \(p\) 类的完整 SS 主部
$
\boxed{\quad
\operatorname{PP}_s T_{1,\mathrm{ord}}
=\frac{a_{-2,s}(T)}{(b-s)^2}
 +\frac{a_{-1,s}(T)}{b-s}.
\quad}
\tag{1546.38}
$
两系数均由原第一中心与同一真实物理 lift 决定；不存在逐 SS 可以任意
选择的剩余 Hodge 参数。这里的 Laurent 坐标是特殊纤维的 \(b-s\)，
而 (1546.34) 始终使用该参数之上原实际 \(\mathcal B_s(0)\)。

将所有实际 SS chart 按既有算术/六标记运输后，这些主部是
\(T_{1,\mathrm{ord}}\) 本身的主部，故自动满足同一下降。可在分裂 SS
的未分歧系数扩张中先形成
\[
R_{\mathrm{SS}}(T;b)=
\sum_{A(s)=0}\left\{
\frac{a_{-2,s}(T)}{(b-s)^2}
+\frac{a_{-1,s}(T)}{b-s}\right\};
\]
差 \(T_{1,\mathrm{ord}}-R_{\mathrm{SS}}(T)\) 在全部这些 SS 点正则。
它仍可在 \(r=0\) 和无穷有极，并含尚未读取的全局 regular 部分；
不从这个相减过程构造一个任意新的实际 \(\Omega\)。

## 9. 对同一个高权截面和 whole-MW 的真实结论

由 R1542
$$
\widehat{\mathcal F}(\Omega)
=2c_{\mathrm{cyc}}r^{2k+1}\mathcal A
 \bigl(\widetilde T+pT_{1,\mathrm{ord}}\bigr)\pmod{p^2}.
$$
因为 \(A\) 在上述 SS 点简单，(1546.22) 说明这个真实
weight-\(2p+2\) ordinary 截面在该点至多有一个含 \(p\) 的简单极；
其 principal coefficient 为
$$
2r(s)^{2k+1}A'(s)\,a_{-2,s}(T).
\tag{1546.31}
$$
乘字面 \(H\) 后在这些非 CM SS 点模 \(p^2\) 正则。这只是从显示分母
与实际极界得出的局部结论，不声称原
\(\widehat{\mathcal F}\) 已全纯，不把 \(H\) 乘子当作保留原 Hecke 权的
同一操作，也不对整个紧化套全纯 Sturm 界。

限制到 R1542 的实际饱和 whole-MW 子格
$$
\mathcal M=\mathcal D h(-d_\zeta\Phi(M^{\rm sat}))\subset P,
\qquad V_{\mathcal M}=S(\mathcal M/p\mathcal M),
$$
上述所有公式直接用于同一 \(\Omega\in\mathcal M\)。
允许的首 \(p\) 改动仍准确为 \(V_{\mathcal M}\)，所以 (1546.30)、(1546.37) 是原
首 \(p\) 仿射类的真正固定完整非 CM SS 主部。对偶仍是 \(I/pI\)，没有嵌入
ambient \(\mathcal R/p\mathcal R\)，没有删除 inactive 因子。

本篇尚未把各 SS 主部相加后识别为 fixed-\(P\) 的最后配对，也没有
证明某条指定二阶系数非零。三个 CM 支撑、cusp、node 的完整
共链以及原 regular 补项仍须共同运输。R1473 的
\(u_N+9v_N/4\) 和原末行非包含仍然 OPEN。

## 来源和独立核验范围

- R1538、R1542：同一真实 ordinary 靶/根、算术下降、全部 \(m\) 个 normal、
  原纯格和 whole-MW 饱和子格，含正侧 \(\mathbf kA\)。
- R1202 §§2–4：完整 \(M_N\)、真实极化 \(\mathcal J_{s_0}\)、所有极界与
  同一非约化 full-tail normal；本篇不引用其仅用于负 deck 的 §5 来扩大格。
- R1423 §§2–3：实际 \(W[G]\Omega\) 格、pure-JH、全部 Weil 分支注入和
  \(Nd<e\) 时的真实 \(G\)-系数图。
- R1467 §§1–2、§7：同一 Moore 分支的 \(c_{\mathrm M}^{p-1}=1\) 与原
  substitution/normalizer convention；本篇的 Borel endomorphism 及两条
  Hom 消失在 §6 直接证明。
- R1477 §§4–6：真实 raw target 深度、完整 Hasse–Hodge–KS、\(\Gamma_j\)
  与原第一 centre 的唯一最高槽。
- R1528 §§5–8 及 raw/node 来源：物理有界根的深比较、原正常节点与
  dualizing；所有深余先在同一节点运输后再读系数。
- O2 独核：\(N\le p-3\) 的实际范围、\(N=p-2\) 两 simple 子模排除、
  \(N=p-1\) 的 Hom/极化/Lucas/反射及比例 \(2\)；另核逐层 ordinary
  pole 归纳所需非纯 \(w\) 误差的范围。物理常数仍按 (1546.28–30)
  的显示同一 frame 比较，不从有限表示部分单独推出该几何箭头。

- root 独立逐式核对：完整较低 ordinary 分量归纳、两临界 pure normal、
  比例 \(2\) 与 \(1\)、同一 Moore 尺度、两物理系数及字面
  \(H_{0,s}\) 的符号；对照 R1202/R1423/R1467/R1477 的实际来源。

全文纸证；未执行数学程序，未重复旧数值窗口。本文提供原实际首 \(p\)
分子的 SS 约束，不宣称 Serre 主目标或 \(I/pI\) 末门已经完成。
