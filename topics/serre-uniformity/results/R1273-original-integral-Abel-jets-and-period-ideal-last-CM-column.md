# R1273：原整 Abel 系数、period 理想中的末 CM 列与完整补正图

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；global_route。

**已证明的是同一实际整格中的来源、计算公式和必要充分判据。** 本篇把 R1268 的饱和行格接到原闭 $p^3$ 盘的真实 Abel 系数，说明饱和后应在 $I/pI$ 中读取末列，而不是把它换成 $I$ 在 $\mathcal R/p\mathcal R$ 中的像。原多项式输入另给一个显式末列向量和全部 profile 核的补正图。最后的实际 period–jet 关系尚未排除；本篇不宣称一般 $p$ 的目标已通过。

## 1. 只用原 one-p 模型及其 W 格

固定原
$$
p=12g-1=6n+5>37,\qquad m=3n+2,\qquad
a=m^2,\quad e_0=m(p+1),\quad
R=W[\pi_0],\quad \pi_0^{e_0}=p.
\tag{1273.1}
$$
沿用 R1218–1224 的实际 $\mathcal H$、真实主拟极化、实际 Lie 格
$\Lambda=M_{\mathcal H,a,\mathrm{new}}$ 和完美对称型 $\mathscr B$。R1219 的真实余切比较为
$$
\mathcal D=\pi_0^{-2m}f^*:
H_{-a,\mathrm{new}}\xrightarrow{\sim}P_{\mathrm{new}}.
\tag{1273.2}
$$
这是所选实际模型上的 $W$-同构，不是环境 Hodge 饱和格上的任意同构。

使用 R1268 的同质正则生成元 $e$ 及原整 Hecke 元素 $q=Q$，记
$$
\mathcal R=\mathbb A^{\mathrm{ev}}/\operatorname{Ann}(q),\qquad
\vartheta(rs)=\mathscr B(qre,qse).
$$
$\vartheta$ 给 $\mathcal R$ 的完美关联型。保留同一个完整原点对数
$$
v=v_{\mathcal H}=xe+qye,\qquad
x\in\mathbb A^{\mathrm{ev}},\quad y\in\mathcal R,\quad
x_0=x\bmod\operatorname{Ann}(q),
\tag{1273.3}
$$
以及
$$
I=(x_0,y)\subset\mathcal R,\qquad
\Phi(r,s)=q^2re+qse,\qquad
\mu(r)=(ry,-rx_0),\quad M=\mu(\mathcal R).
\tag{1273.4}
$$
$\Phi:\mathcal R^2\simeq\operatorname{im}Q$ 为实际整同构，其像在 $\Lambda$ 中饱和。全部 even-Hecke whole-MW 行的实际向量为 $-d\Phi(M)$，其中 $d=\zeta-\zeta^{-1}$ 是已定共同单位。以下去掉这一个共同单位；最后的像条件不受影响。

只取原格中的饱和
$$
M^{\mathrm{sat}}=(M\otimes_WF)\cap\mathcal R^2,
\qquad F=\operatorname{Frac}W.
\tag{1273.5}
$$
R1268 已证明它的所有行仍消去原全部 MW。原点在某些特征零块投影为挠性的情形仍允许，未假设 $\operatorname{Ann}_{\mathcal R}I=0$。

## 2. 整 jet 来自原 Abel 积分，不任选剩余域提升

令 $x(w)$ 为 R1184 的原完整解析截面，
$$
a_{\mathrm{coarse}}(x(w))=1+p^3w,\qquad x(0)=c_1.
$$
这正是 R1193、R1197、R1214 和 R1233 使用的同一标记圆盘。

对 $z\in\Lambda$，令 $h(z)$ 为实际余切，其自然评价准确为
$$
\operatorname{ev}(h(z),t)=\mathscr B(z,t).
\tag{1273.6}
$$
这里用的是 R1220 的真实主拟极化和 canonical Lie 商；若以 $\Pi z$ 记录 Hodge 向量，原杯积槽序的那个固定 $\epsilon=\pm1$ 已包含在 $h(z)$ 中。没有再引一个可选单位。

置 $\Omega_z=\mathcal D h(z)$。R1233 (1233.21)，连同原全尾及两个 deck 的共同旗标，给
$$
H_z(w):=\pi_0^{-a}\int_{c_1}^{x(w)}\Omega_z
\in W\langle w\rangle,\qquad H_z(0)=0,
\qquad \deg\overline H_z\le n.
\tag{1273.7}
$$
这对全部实际 $\Lambda$ 成立，不只对一条已知法向。

以 $\mathscr B$ 的完美性逐系数取对偶，得到唯一真实归一 Abel 向量
$$
\mathcal V(w)=\sum_{j\ge1}c_jw^j\in\Lambda\langle w\rangle,
\qquad H_z(w)=\mathscr B(z,\mathcal V(w)).
\tag{1273.8}
$$
它在泛纤维正是同一实际映射的局部对数
$$
\mathcal V(w)=\pi_0^{-a-2m}
\log_{\mathcal H}\!\left(f(E_m\operatorname{AJ}_{c_1}(x(w)))\right).
\tag{1273.9}
$$
式中 $E_m$ 在已付的实际形式像上作用；不将一个 $p$-进 idempotent 冒称原曲线上的整数全局映射。恒等式由 $f^*h(z)=\pi_0^{2m}\Omega_z$ 逐实际余切评价得到，故 (1273.8) 的整性不是先假设归一对数坐标整。

特别，真正的 $W$-整系数行是
$$
\boxed{\quad j_j(z)=[w^j]H_z=\mathscr B(z,c_j),
\qquad 1\le j\le n.\quad}
\tag{1273.10}
$$

### 2.1 可计算的有限系数式及原尺度

令 $\mathfrak a(w)=f(E_m\operatorname{AJ}_{c_1}(x(w)))$。对 $1\le j\le n<p$，
$$
\boxed{\quad
j_j(z)=\frac1{j\pi_0^{a+2m}}
[w^{j-1}]\frac{\mathfrak a^*h(z)}{dw}
=\frac1{j\pi_0^a}
[w^{j-1}]\frac{x^*\Omega_z}{dw}.
\quad}
\tag{1273.11}
$$
所以这里只读取原实际微分拉回的有限 jet，积分分母 $j$ 为单位。若在原点的实际形式坐标 $Z_i$ 中写
$h(z)=\sum_i h_{z,i}(Z)\,dZ_i$，则所需输入准确为
$$
\sum_i h_{z,i}(Z(w))Z_i'(w)\pmod{w^n}.
\tag{1273.12}
$$
它只用 $Z_i(w)\bmod w^{n+1}$ 和原 invariant differential 的有限 Taylor 系数。R1184 的同一 Hensel 截面及形式 Néron 延伸给这些实际输入；没有另选一个与原 $c_1$ 无关的好约化点。式 (1273.7) 已支付 (1273.11) 的 $\pi_0$ 整除。

原正方向尤其没有被放大。R1219 (1219.15)–(1219.16) 中
$\Omega_A=\pi_0H_A$，实际 $f^*h_A=\pi_0^{2m+1}H_A$；(1273.11) 用这一个 $\Omega_A$，从不把 $H_A$ 代入作为实际 $W$-余切基。全部非零微分 Smith 指数 $p-1$（$2n$ 次）和 $p$（一次）继续保留。

## 3. 原点 log 与局部 Abel 列的实际 determinant

在同一个正则 Hecke 模中唯一写
$$
c_j=X_je+qY_je,\qquad
X_j\in\mathbb A^{\mathrm{ev}},\quad Y_j\in\mathcal R,
\qquad X_{j,0}=X_j\bmod\operatorname{Ann}(q).
\tag{1273.13}
$$
两个 natural deck 对 $\mathscr B$ 正交，$q$ 自伴。因此
$$
\begin{aligned}
j_j(\Phi(r,s))
&=\mathscr B(q^2re+qse,X_je+qY_je)\\
&=\vartheta(rX_{j,0}+sY_j).
\end{aligned}
\tag{1273.14}
$$
于是定义完全同源的元素
$$
\boxed{\quad z_j=yX_{j,0}-x_0Y_j\in I.\quad}
\tag{1273.15}
$$
对每个真实 even-Hecke 输入 $r$，准确有
$$
j_j(\Phi\mu(r))=\vartheta(rz_j).
\tag{1273.16}
$$
所以 $z_j$ 是原完整点对数 (1273.3) 与原局部 Abel 第 $j$ 列的 determinant，而不是任取的有限 jet 对偶向量。所有 even-Hecke period 测试同时由同一个 $z_j$ 记录。

## 4. 饱和后的准确对偶是 I，约化是 I/pI

R1268 的证明给限制单射
$$
(M^{\mathrm{sat}})^*\hookrightarrow M^*,
$$
其像在 $\mathcal R^*$ 的原关联型识别中准确是 $I$。因此有实际同构
$$
\boxed{\quad (M^{\mathrm{sat}})^*\simeq I.\quad}
\tag{1273.17}
$$
也可直接看出：$M^{\mathrm{sat}}$ 是 $\mathcal R^2$ 的 $W$-直和因子，故其所有泛函都从 $\mathcal R^2$ 延伸；限制的公式是
$$
(a,b)\longmapsto ya-x_0b,
$$
像正是 $I$。$M$ 在 $M^{\mathrm{sat}}$ 中有限指数，使限制仍单射。

所以饱和族的真实剩余域有限 jet 对偶为
$$
k^n\longrightarrow I/pI,\qquad
(t_1,\ldots,t_n)\longmapsto\sum_{j=1}^nt_jz_j\pmod{pI}.
\tag{1273.18}
$$
这里 $I$ 本来是自由 $W$-模，但其在 $\mathcal R$ 中未必饱和。须区别
$$
I/pI\longrightarrow I_k\subset\mathcal R/p\mathcal R,
\qquad
\ker=\frac{I\cap p\mathcal R}{pI}.
\tag{1273.19}
$$
只有右边的像会被未饱和原行格直接看到；不能把这个箭头默认为单射。

因此，存在一条饱和 whole-MW 行，其原归一 Abel 级数约化为单位乘 $w$，当且仅当
$$
\boxed{\quad
z_1\notin\sum_{j=2}^nWz_j+pI.
\quad}
\tag{1273.20}
$$
这是有限域中最后一行不在此前各行 span 的标准对偶判据，适用于不满秩和 inactive 块；没有假设 $\operatorname{rk}M=n$。它只要求高次系数**模 $p$**为零，不要求整高次系数严格为零。

若 (1273.20) 成立，用对应 $M^{\mathrm{sat}}/pM^{\mathrm{sat}}$ 向量的任一实际整提升，由 (1273.7) 得
$H(w)/w\in W\langle w\rangle^\times$。该行仍消去全部 MW，故原完整 $p^3$ 盘只有 $c_1$。本篇尚未证明 (1273.20)。

## 5. 计算 z 的残类无需未知的高阶 Abel 提升

先说明一个严格的提升不变性。若两个 $W$-整行在整个实际
$\mathcal R^2$ 上同余模 $p$，则其差属于 $p(\mathcal R^2)^*$。经 (1273.17) 限制到 $M^{\mathrm{sat}}$，差准确落在 $pI$。因此
$$
\boxed{\quad
\text{正确的整个 ambient 残行的任意整提升，给同一个 }z\bmod pI.
\quad}
\tag{1273.21}
$$
“整个 ambient”不可改成仅在 $M$ 的像或某个投影上同余。前者使差为 $p(\mathcal R^2)^*$，才支付除回后的精度；更弱的同余没有这个结论。

R1233 (1233.22) 给两组实际残行间的同一个单位三角变换：按 $w^n,w^{n-1},\ldots,w$ 排序的 Abel 系数行，与
$$
\mathfrak j_h(T)=\partial_b^h\mathscr DT(1),\qquad 0\le h<n,
\quad
\mathscr D=r\partial_b^2-4b^2\partial_b-\tfrac94b
\tag{1273.22}
$$
具有相同的过滤及单位对角。可提升这一个三角矩阵作真实整行组合。最后目标条件保持；(1273.21) 说明所取高 $p$ 提升不改变对应的 $I/pI$ 类。

具体取 $\mathcal R$ 的 $W$-基 $r_i$ 及原 $\vartheta$-对偶基 $r_i^\vee$。令实际负多项式 $U_i\in b^2k[B]_{\le n-1}$ 由
$$
v_{U_i}=q\bar r_i\bar e
\tag{1273.23}
$$
唯一确定。R1223 / R1233 给这个同构及其 SS 评价；绝不以任意同权向量代替它。定义整个 $\mathcal R_k^2$ 上的行
$$
\bar a_h=\sum_i\mathfrak j_h(C_{\sigma_{\rm coeff}U_i})\,\bar r_i^\vee,
\qquad
\bar b_h=\sum_i\mathfrak j_h(U_i)\,\bar r_i^\vee.
\tag{1273.24}
$$
这里 $C\circ\sigma_{\rm coeff}$ 正是原实际线性 $Q$。它可用 R1233 (1233.10) 的有限系数矩阵，或 R1242 的同一 SS 平方 Cauchy 矩阵计算。外部系数不再另施 Frobenius。

任取 (1273.24) 在 $\mathcal R$ 中的提升 $a_h,b_h$，置
$$
\widehat z_h=ya_h-x_0b_h\in I.
\tag{1273.25}
$$
这是按 CM derivatives 排序的 (1273.15) 的同一单位三角变换。因此准确判据亦为
$$
\boxed{\quad
\widehat z_{n-1}\notin
\sum_{h=0}^{n-2}W\widehat z_h+pI.
\quad}
\tag{1273.26}
$$
公式 (1273.24) 给所有几何行的实际有限来源；剩下的整数据准确只有原 $x_0,y$ 及其同源理想 $I$。不能仅以 $x_0,y$ 在 $\mathcal R_k$ 中的像重建一个可能非饱和的 $I/pI$。

## 6. 完整 profile 核的显式图

以下全在原剩余域，$X=1-B$、$b=(1-X)^{1/3}$。仍用 R1264 的原 Gauss 级数 $F,G$ 和完整周期 $L$。置
$$
h=[X^{n+1}]G(X)\in k^\times,\qquad
g_0(X)=[G(X)]_{\le n},\qquad P_*(B)=g_0(1-B).
\tag{1273.27}
$$
$h$ 为单位，因为其实际超几何系数
$(1/2)_{n+1}^2/((4/3)_{n+1}(n+1)!)$ 中没有 $p$ 因子。

R1264 (1264.2) 的同一有限源是
$$
A(b)\equiv A_1G(X)\pmod{X^{n+2}}.
\tag{1273.28}
$$
故 $P_*/A=A_1^{-1}(1-hX^{n+1})+O(X^{n+2})$。原二阶 primitive
$-(tT/A)''$ 与共同旗标给 $P_*$ 的全部 $n$ 个 CM jets 为零，而
$$
L(P_*)=-h/A_1.
\tag{1273.29}
$$

对 $U=b^2R(B)$、$\deg R<n$，写
$H_R(X)=(1-X)^{2/3}R(1-X)$。定义明确的正输入
$$
\boxed{\quad
\Gamma(U)(1-X)
=-[H_R(X)]_{\le n}
 +\frac{[X^{n+1}]H_R}{h}\,g_0(X).
\quad}
\tag{1273.30}
$$
于是
$$
\boxed{\quad
\ker L\cap\ker(\mathfrak j_0,\ldots,\mathfrak j_{n-1})
=\{\Gamma(U)+U:U\in\mathscr T_-\}.
\quad}
\tag{1273.31}
$$
证明不靠维数猜测：所有 jets 为零等价于
$T/A=c+eX^{n+1}+O(X^{n+2})$；再用 $L(T)=0$，恰得 $e=0$。
写 $T=P+U$，其 $X^{n+1}$ 系数给
$cA_1h=[X^{n+1}]H_R$；其 $0,\ldots,n$ 次系数遂逐项唯一给出 (1273.30)。反向代回也立即成立。两个 deck 仍在同一个 $b=1$ 标记中相加。

## 7. 原 r^n 给一个完成 period 补正的末列

原正输入 $P_0=r^n$ 直接满足
$$
\mathscr D(r^n)
=b r^{n-1}\left(-(6n+9/4)r+3n(3n+1)B\right).
\tag{1273.32}
$$
因 $n=-5/6$ 于 $k$，最高剩余项在 $r=0$ 的系数为 $15/4$。故前 $n-1$ 行为零，而
$$
\mathfrak j_{n-1}(r^n)
=\tfrac{15}4(-3)^{n-1}(n-1)!\in k^\times.
\tag{1273.33}
$$
R1264 同源周期为 $L(r^n)=17/(96A_1)$。把 (1273.29) 的完整 profile 核项加入，定义
$$
\boxed{\quad
P^\circ(B)=r^n+\frac{17}{96h}g_0(1-B).
\quad}
\tag{1273.34}
$$
则 $L(P^\circ)=0$，并保留 (1273.33) 的同一个单位末列。它的接触精确为
$$
\frac{P^\circ}{A}
=c+\frac1{A_1}X^n-\frac{35}{96A_1}X^{n+1}
 +O(X^{n+2}),
\tag{1273.35}
$$
与原 $L=0$ 所迫的 $e=7nd/16$ 一致。

因此所有 $L=0$ 且前 $n-1$ CM jets 为零的输入，准确为
$$
\boxed{\quad
cP^\circ+\Gamma(U)+U,
\qquad c\in k,\quad U\in\mathscr T_-.
\quad}
\tag{1273.36}
$$
所需末 jet 非零恰为 $c\ne0$。这给了完整补正，而不是只在一个向量上令 $L=0$；仍不能从 (1273.34) 独自宣布 $P^\circ$ 是 whole-MW 输入。

## 8. 同一 even-Hecke 族的明确有限算子

对 $r\in\mathcal R_k$，令 $U_r\in\mathscr T_-$ 由
$v_{U_r}=q r e$ 确定。R1268 的真实未饱和行，在去掉共同固定单位后，其完整多项式正是
$$
T(r)=C_{\sigma_{\rm coeff}U_{ry}}-U_{rx_0}.
\tag{1273.37}
$$
它消去原点的完整对数，故 $L(T(r))=0$；这不是额外假设。

减去 (1273.31) 中具有相同负分量的唯一核向量，得到显式算子
$$
\boxed{\quad
\mathcal O(r)=C_{\sigma_{\rm coeff}U_{ry}}
                  +\Gamma(U_{rx_0})
\in\mathscr T_+\cap\ker L.
\quad}
\tag{1273.38}
$$
它与 $T(r)$ 有完全相同的实际混合 CM profile。正空间中的
$\ker L\cap\ker\mathfrak j$ 为零，因 (1273.29) 的 $L(P_*)$ 非零；故 profile 在 $\mathscr T_+\cap\ker L$ 上为同构。于是原未饱和完整 even-Hecke 族的准确末列条件是
$$
\boxed{\quad P^\circ\in\operatorname{im}\mathcal O.\quad}
\tag{1273.39}
$$
这里是同一个 $\mathcal R_k$ 的同一参数 $r$，不能把两项当成两个独立 Hecke 轨道后混系数。式 (1273.38) 不假设 $Q^2$ 可逆或残 Hecke 半单。

对于饱和族，应使用 (1273.26)，不能把 (1273.38) 中的 $x_0,y$ 只模 $p$ 后重新定义一个较大的族。原高 $p$ 关系只通过 $I/pI$ 进入；几何 residual 行则已由 (1273.24) 完整给出。

## 9. 等价的真实 syzygy 与局部量词

定义整 syzygy 模
$$
\Sigma=\{(a,b)\in\mathcal R^2:ya-x_0b=0\}.
\tag{1273.40}
$$
$I$ 为自由 $W$-模，所以
$0\to\Sigma\to\mathcal R^2\to I\to0$ 在 $W$-模范畴分裂，约化仍精确。因而
$$
I/pI\simeq\mathcal R_k^2/\bar\Sigma.
\tag{1273.41}
$$
令 $v_h=(\bar a_h,\bar b_h)$ 为 (1273.24) 的明确向量，(1273.26) 等价于
$$
\boxed{\quad
v_{n-1}\notin
\sum_{h<n-1}k v_h+\bar\Sigma.
\quad}
\tag{1273.42}
$$
$\bar\Sigma$ 是**原整关系的约化**，不一定等于仅解
$y_k a-x_{0,k}b=0$ 得到的全部残关系；后者会把 (1273.19) 的精度抹掉。

若在足够有限未分歧扩张后分解
$\mathcal R=\prod_i\mathcal R_i$、$I=\prod_iI_i$，则末列失败准确等价于存在同一个
$(c_0,\ldots,c_{n-2})\in k^{n-1}$，使对每个 $i$ 同时成立
$$
\widehat z_{n-1,i}-\sum_{h<n-1}c_h\widehat z_{h,i}
\in pI_i.
\tag{1273.43}
$$
不能允许不同局部因子分别选择不同 $c_h$ 后再称全局失败。这与 R1270 的整条 residue-field socle 量词相容；也没有删除 inactive 因子。

## 10. 此后真正剩下的比较

本篇新增的原输入是：同一 $p^3$ 截面的实际整 Abel 系数 (1273.11)，原完整点 log 与该列的 determinant (1273.15)，可由原 Cartier/first-PD 字典直接计算的整行残类 (1273.24)，以及完整 profile 核图和补正后的明确目标 (1273.30)、(1273.34)。

因此最后问题已成为 (1273.26) 或 (1273.42) 的一条具体关系排除。单独知道 $L(r^n)$ 为单位、$y$ 为 $W$-本原、某个 socle 测试非零、或饱和族秩为 $n$，都没有代替这条关系。本文没有证明该排除；Serre 主目标仍 OPEN。全文为纸面证明，未执行任何数学程序，也未重跑旧探针。

## 来源与窄核验

- R1184 §§5–6：原 $c_1$ 的完整 $p^3$ 截面及实际形式 Néron 延伸。
- R1193 §7、R1197 §§4–6、R1214 §8、R1233 §6：同一最高角色的完整 Abel 尾、共同混合 CM 旗标及其原单位。
- R1219 (1219.11)、(1219.15)–(1219.18)：真实 $\mathcal D$、正方向额外 $\pi_0$ 与实际 Smith 指数。
- R1220 §§3–6、R1223、R1233 §§1–4：实际主拟极化、完整 Lie/余切字典、same-source Cartier 与自然评价。
- R1264 (1264.2)、(1264.4)–(1264.5) 及 §4：原有限 Gauss 源、完整周期和额外一阶接触；本篇使用它们给显式补正图。
- R1268 §§5–9：原整 Hecke 正则模、真实 $\Phi,\mu$、period 理想及实际行格饱和。R1270 只作局部 residue-field 量词的比较，不借其测试宣称非零。
- o2_gaussian_resume 窄核 (1273.17)–(1273.21)：$M^\mathrm{sat}$ 对偶的准确像为 $I$；末列判据只要求模 $p$ 高行消失；只有在整个 ambient $\mathcal R^2$ 上同余的整提升才保证改变属于 $pI$。

