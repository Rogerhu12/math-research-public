# R1268：原最高纯格的整 Hecke 正则模与 period 理想的准确饱和

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；global_route / root / o2_gaussian_resume。

**已证明。** R1257 的有限 $a_1$ 检测不只给剩余域代数：它把原最高 one-$p$ 模型中、同一实际 $W$-Lie 格上的完整 good-Hecke 像整地识别为该格的对偶。因此这个实际 Hecke order 已在 End 格中饱和；所有同格整交换子都来自该 order，尤其实际 Hodge 算子 $Q$ 在这个整 Lie realization 中属于它。

随后保留原完整 $v_{\mathcal H}$，把全部 even-Hecke 消去行的饱和准确写成原两条 period 坐标生成的理想。新增模 $p$ 方向的数目与全部饱和指数由该理想给出。没有证明该理想为单位理想，也没有把饱和后的像自动认作所需最后 CM jet。

## 1. 原 W 格，不从任意 R 格下降

固定
$$
p=12g-1=6n+5>37,\qquad m=(p-1)/2,\qquad
a=m^2,\qquad e_0=m(p+1),
$$
以及原有限未分歧整数环 $W=W(k)$ 和
$$
R=W[\pi_0],\qquad \pi_0^{e_0}=p,\qquad F=\operatorname{Frac}(W).
$$
以下只取 R1218 的同一个实际 one-$p$ 模型 $\mathcal H$ 的 new 部分。

R1220 (1220.15)–(1220.17) 已在同一第二 PD 评价中给出
$$
\Lambda=M_{\mathcal H,a,\mathrm{new}},\qquad
\operatorname{Lie}(\mathcal H)_{\mathrm{new}}=R\otimes_W\Lambda.
\tag{1268.1}
$$
这里 $\Lambda$ 本来就是特殊晶体的 tame 角色 $W$-格，不是将一个任选 $R$-基的系数强行降到 $W$。在相同标记中，
$$
T:M_{\mathcal H,-a,\mathrm{new}}\longrightarrow\Lambda,\qquad
Q=T\Pi\in\operatorname{End}_W(\Lambda)
\tag{1268.2}
$$
均为真实 $W$-线性矩阵。原 good local Hecke 的矩阵也是特殊 crystalline 矩阵，按 tame 角色分块并保持实际 Hodge graph；R1257 §3 已将所有 $(N,6p)=1$ 的对应逐个接到这个相同的格。

记原完美对称型为 $\mathscr B$。取 $\zeta\in W$ 为原三次单位根，置
$$
d=\zeta-\zeta^{-1},\qquad D_\delta=\delta-\delta^{-1},
\qquad d^2=-3\in W^\times.
$$
按**自然 cohomology deck** 写
$$
X=\Lambda^{(-)},\qquad Y=\Lambda^{(+)},\qquad
\operatorname{rk}_W X=n+1,\quad \operatorname{rk}_W Y=n.
\tag{1268.3}
$$
则 $D_\delta=-d$ 于 $X$、$D_\delta=d$ 于 $Y$。两格对 $\mathscr B$ 正交，其限制分别完美。R1221–R1222 给
$$
Q:X\twoheadrightarrow Y,\qquad
Q:Y\hookrightarrow X\text{ 为本原整单射},
\tag{1268.4}
$$
其核 $\Lambda_{\mathrm{CM}}\subset X$ 是原实际 CM 饱和线。换言之，$Q$ 的 $2n$ 个非零 Smith 因子全部为单位。

所有本篇使用的 Hecke 都是 R1257 的原本地 good 对应，包括需要 full-six 回返的 inert 对应。它们彼此交换，对 $\mathscr B$ 自伴，保持 $\Lambda$，与 $Q$ 交换，且
$$
D_\delta\mathsf T_ND_\delta^{-1}
=\chi_{-3}(N)\mathsf T_N.
\tag{1268.5}
$$
inert 对应的实际本地来源不被改称为原 cubic twist 上的全局 $\mathbb Q$ 对应。

## 2. 有界整检测与 actual Hecke order

定义实际像
$$
\mathbb A_W
=W[\mathsf T_N:(N,6p)=1]
\subset\operatorname{End}_W(\Lambda).
\tag{1268.6}
$$
这是一个交换的有限自由 $W$-模：它是有限自由 End 模的子模，$W$ 为 Noetherian 离散赋值环。不先假定
$\mathbb A_W/p\mathbb A_W$ 注入剩余域 End。

R1257 在原同源识别
$$
\bar\Lambda\simeq\mathscr T
=k[B]_{\le n}\oplus b^2k[B]_{\le n-1}
$$
中定义了实际尖点泛函
$$
\bar\ell(T)=a_1\!\left(12(1-B)^{n+1}T\right).
$$
其 full-six 相位保留在 R1257 (1257.14)。同文 (1257.15)–(1257.20) 证明
$$
M=12p,\qquad
\{\bar\ell\,\overline{\mathsf T_N}:
1\le N\le M,\ (N,6p)=1\}
\text{ 张成 }\bar\Lambda^*.
\tag{1268.7}
$$
任取 $\bar\ell$ 的 $W$-线性提升 $\ell\in\Lambda^*$。这里仅提升一个线性泛函；不假设所有高权模形式已经有与实际 $\Lambda$ 相同的整提升。

由 Nakayama 引理，有限多个实际行
$$
\ell\mathsf T_N,\qquad 1\le N\le12p,\quad (N,6p)=1
\tag{1268.8}
$$
整地张成 $\Lambda^*$。于是
$$
\Psi:\mathbb A_W\longrightarrow\Lambda^*,\qquad
c\longmapsto\ell\circ c
\tag{1268.9}
$$
满射。

若 $\ell c=0$，对每个 good $N$，交换性给
$$
\ell\mathsf T_Nc=\ell c\mathsf T_N=0.
$$
(1268.8) 分离 $\Lambda$ 的所有向量，因此 $c=0$。所以
$$
\boxed{\quad
\mathbb A_W\xrightarrow[\ c\mapsto\ell c\ ]{\sim}\Lambda^*,
\qquad \operatorname{rk}_W\mathbb A_W=2n+1.
\quad}
\tag{1268.10}
$$
并且同一个有效集合已整线性生成整个实际 order：
$$
\boxed{\quad
\mathbb A_W
=\sum_{\substack{1\le N\le12p\\(N,6p)=1}}W\,\mathsf T_N.
\quad}
\tag{1268.11}
$$
这里没有预先把剩余域 Hecke 代数与某个整商混同；整单射是由实际行的检测重新证明的。

## 3. 整交换子和 End 中的饱和

设 $z\in\operatorname{End}_W(\Lambda)$ 与 $\mathbb A_W$ 交换。由 (1268.10)，有唯一 $c\in\mathbb A_W$ 使 $\ell z=\ell c$。对全部 good $N$，
$$
\ell\mathsf T_N(z-c)=\ell(z-c)\mathsf T_N=0.
$$
再次用 (1268.8)，得到 $z=c$。故
$$
\boxed{\quad
\operatorname{End}_{\mathbb A_W}(\Lambda)=\mathbb A_W.
\quad}
\tag{1268.12}
$$
若 $pz\in\mathbb A_W$ 而 $z\in\operatorname{End}_W(\Lambda)$，则
$p[z,c]=0$ 对全部 $c\in\mathbb A_W$ 成立。End 模无 $p$-挠，故 $z$ 与 $\mathbb A_W$ 交换，再用 (1268.12) 得 $z\in\mathbb A_W$。迭代可知
$$
\boxed{\quad
\mathbb A_W
=(\mathbb A_W\otimes_WF)
\cap\operatorname{End}_W(\Lambda).
\quad}
\tag{1268.13}
$$
所以这个 actual Hecke order 已在同一 End 格中饱和，且其约化的确注入 End。特别由 (1268.2)、(1268.5)，
$$
Q\in\mathbb A_W.
\tag{1268.14}
$$
这表示实际 Lie 矩阵 $Q$ 是 (1268.11) 中有限实际 Hecke 矩阵的 $W$-线性组合；并不把 $Q$ 称为一个具有同样整系数的 BT 端同态或原全局有理对应。

## 4. 同质的 a1 lift 与正则生成元

尖点 $q_6\mapsto\zeta q_6$ 使 $\bar\ell=a_1$ 是一个自然 deck 本征泛函。由于两个 new 角色不同且 $3\in W^\times$，可用原整 deck 投影选择同质的提升 $\ell$。

该泛函不能杀 $\bar\Lambda_{\mathrm{CM}}$。否则 $\bar\ell\overline{\mathsf T_N}$ 全杀它，因为 Hecke 与 $Q$ 交换，而 $\ker\bar Q=\bar\Lambda_{\mathrm{CM}}$；这与 (1268.7) 矛盾。实际 CM 线在 $X$，所以 $\ell$ 的同质角色正是 $X$ 的对偶角色，且 $\ell|Y=0$。

用原完美型定义唯一
$$
e\in X,\qquad \ell(v)=\mathscr B(e,v)\quad(v\in\Lambda).
\tag{1268.15}
$$
每个 $\mathsf T_N$ 自伴，交换的 Hecke 多项式亦自伴，故
$$
\ell(cv)=\mathscr B(ce,v).
$$
由 (1268.10) 和 $\mathscr B$ 的完美性，
$$
\boxed{\quad
\mathbb A_W\xrightarrow[\ c\mapsto ce\ ]{\sim}\Lambda.
\quad}
\tag{1268.16}
$$
这一步使用真实自伴性；仅从一个抽象同构 $\mathbb A_W\simeq\Lambda^*$ 并不能省去它。

共轭 $c\mapsto D_\delta cD_\delta^{-1}$ 给
$$
\mathbb A_W=\mathbb A^{\mathrm{ev}}\oplus\mathbb A^{\mathrm{odd}}.
$$
$e\in X$ 使 (1268.16) 精确给
$$
X=\mathbb A^{\mathrm{ev}}e,\qquad
Y=\mathbb A^{\mathrm{odd}}e.
\tag{1268.17}
$$
式 (1268.11) 可逐分次投影；因 $2$ 为单位，even、odd 部分别由其中 $\chi_{-3}(N)=+1,-1$ 的实际 $\mathsf T_N$ 整张成。记 $q=Q$ 为 (1268.14) 中的 odd 元素。

若另选同质提升 $\ell'$，其对应 $e'$ 仍是正则生成元，故 $e'=ue$，其中
$u\in(\mathbb A^{\mathrm{ev}})^\times$。若二者提升同一 $\bar\ell$，则 $u\equiv1\pmod p$。以下理想与饱和只会按这个实际单位更换坐标；对应的余切子格不变。

## 5. 较小 deck 块上的实际 Frobenius order

由 (1268.4)、(1268.17)，
$$
q\mathbb A^{\mathrm{ev}}=\mathbb A^{\mathrm{odd}},\qquad
q:\mathbb A^{\mathrm{odd}}\hookrightarrow\mathbb A^{\mathrm{ev}}.
$$
令
$$
\mathbb K=\operatorname{Ann}_{\mathbb A_W}(q)
\subset\mathbb A^{\mathrm{ev}},\qquad
\mathcal R=\mathbb A^{\mathrm{ev}}/\mathbb K.
\tag{1268.18}
$$
$\mathbb K e=\Lambda_{\mathrm{CM}}$，且 $\mathbb K$ 是饱和秩一理想。因而 $\mathcal R$ 为有限自由、秩 $n$ 的交换 $W$-代数，并有准确整同构
$$
\mathcal R\xrightarrow[\ r\mapsto qre\ ]{\sim}Y.
\tag{1268.19}
$$
这里 $qre$ 与 $q^2re$ 都与 $r$ 的提升无关。

特别 $q^2:\mathcal R\to\mathbb A^{\mathrm{ev}}$ 是本原单射：其在 (1268.16) 下的像恰为 $Q(Y)$，而后者是 (1268.4) 已付的本原像。这里不使用“一个本原算子的平方仍本原”这一一般不成立的推理。于是
$$
\Phi:\mathcal R^2\xrightarrow{\sim}\operatorname{im}Q,\qquad
\Phi(r,s)=q^2re+qse
\tag{1268.20}
$$
是同一个实际整像的分解，两个分量分别在 $X,Y$；$\operatorname{im}Q$ 在 $\Lambda$ 中饱和。

在 $\mathcal R$ 上置
$$
\beta_{\mathcal R}(r,s)
=\mathscr B(qre,qse).
\tag{1268.21}
$$
(1268.19) 和 $\mathscr B|Y$ 的完美性使它完美。所有 Hecke 自伴且交换，又给
$\beta_{\mathcal R}(cr,s)=\beta_{\mathcal R}(r,cs)$。令
$\vartheta(t)=\beta_{\mathcal R}(t,1)$，则
$$
\beta_{\mathcal R}(r,s)=\vartheta(rs),\qquad
\mathcal R\xrightarrow[\ r\mapsto(s\mapsto\vartheta(rs))\ ]{\sim}
\operatorname{Hom}_W(\mathcal R,W).
\tag{1268.22}
$$
这证明 $\mathcal R$ 是此实际格上的 Frobenius order；此术语只指 (1268.22) 的完美关联型，不另引一个 arithmetic Frobenius 作用。其模 $p$ 代数可以不半单，亦不要求 CM 自配对为单位。

## 6. 原完整 log 给两条确定的 period 坐标

保留 R1224 (1224.3) 的同一个原点和完整对数
$$
v=v_{\mathcal H}
=\pi_0^{-(a+2m)}e_{\mathrm{new}}
\log_{\mathcal H}(f(E_m(p-1)D_0))\in\Lambda.
\tag{1268.23}
$$
在正则模 (1268.16) 中，唯一写成
$$
v=xe+qye,\qquad
x\in\mathbb A^{\mathrm{ev}},\quad y\in\mathcal R,
\qquad \bar x=x\bmod\mathbb K\in\mathcal R.
\tag{1268.24}
$$
此处 $\bar x$ 表示模 $\mathbb K$，不是模 $p$。以下将模 $p$ 的约化另以添下标 $k$ 表示。

原较小自然正 deck 分量本原，故 $y\notin p\mathcal R$。这不等于 $y\in\mathcal R^\times$；在非半单或多因子代数中，$W$-本原性不能替代单位性。

对 $c\in\mathbb A^{\mathrm{ev}}$，记 $r=c\bmod\mathbb K$。同一实际 whole-MW 法向为
$$
\lambda_c(z)=\mathscr B(D_\delta Qcv,z).
$$
由 $D_\delta|X=-d$、$D_\delta|Y=d$，
$$
D_\delta Qcv
=-d\,\Phi(ry,-r\bar x).
\tag{1268.25}
$$
所以除去已显示的共同单位 $-d$，全部 even-Hecke 行在
$\operatorname{im}Q\simeq\mathcal R^2$ 中的准确输入为
$$
\mu:\mathcal R\longrightarrow\mathcal R^2,\qquad
\mu(r)=(ry,-r\bar x).
\tag{1268.26}
$$
没有另换 $v$，也没有以它的首 residue 代替完整对数。

置
$$
I=(\bar x,y)\subset\mathcal R,\qquad
K_0=\operatorname{Ann}_{\mathcal R}(I),\qquad
M=\mu(\mathcal R)\subset\mathcal R^2.
\tag{1268.27}
$$
则 $K_0=\ker\mu$，且 $M\simeq\mathcal R/K_0$ 为有限自由 $W$-模。这一理想是原完整 log 在实际 regular Hecke 坐标中的 period 理想。

## 7. 准确饱和与 period 理想的对偶商

只在同一个实际格中取
$$
M^{\mathrm{sat}}=(M\otimes_WF)\cap\mathcal R^2,
\qquad
I^{\mathrm{sat}}=(I\otimes_WF)\cap\mathcal R.
\tag{1268.28}
$$
因 $\Phi$ 的像在 $\Lambda$ 中饱和，前者经 (1268.20)、(1268.25) 与 $\mathscr B$ 的整对偶后，正是全部 even-Hecke whole-MW 行在实际余切格中的饱和，不是一个较大环境 Hodge 格的交。

若要直接描述可除回的标量，令
$$
\mathcal R_F'=(\mathcal R\otimes_WF)/
\operatorname{Ann}_{\mathcal R\otimes F}(I\otimes F),
$$
$$
\mathcal J
=\{\,r\in\mathcal R_F':\ r\bar x,\ ry\in\mathcal R\,\}.
\tag{1268.29}
$$
乘积与代表无关，且 $\mu$ 诱导 $\mathcal J\simeq M^{\mathrm{sat}}$。
这里用 quotient 就足够，不选未证明整的 active idempotent，也不需要先假设任何剩余域半单性。

更精确地，存在自然有限 $W$-模同构
$$
\boxed{\quad
\operatorname{Hom}_W(M^{\mathrm{sat}}/M,F/W)
\simeq I^{\mathrm{sat}}/I.
\quad}
\tag{1268.30}
$$

**证明。** 用 (1268.22) 识别 $\mathcal R^*\simeq\mathcal R$，并在 $\mathcal R^2$ 上用两个关联型之和。于是
$$
\mu^*:\mathcal R^2\longrightarrow\mathcal R,\qquad
\mu^*(u,v)=yu-\bar xv,
$$
其像正是 $I$。又因 $I$ 为理想，关联型的完美性给
$$
I^\perp=\operatorname{Ann}_{\mathcal R}(I)=K_0,\qquad
K_0^\perp=I^{\mathrm{sat}}.
$$
因此 $M^*\simeq(\mathcal R/K_0)^*$ 在 $\mathcal R^*$ 内的像是
$I^{\mathrm{sat}}$。

另一方面，$M^{\mathrm{sat}}$ 在自由 $W$-模 $\mathcal R^2$ 中饱和，故是一个 $W$-直和因子，所有其上的 $W$-线性泛函都可延到 $\mathcal R^2$。所以
$(M^{\mathrm{sat}})^*\to M^*$ 的像准确为 $I$。对
$0\to M\to M^{\mathrm{sat}}\to M^{\mathrm{sat}}/M\to0$
取对偶，便得
$$
I^{\mathrm{sat}}/I
\simeq\operatorname{Ext}^1_W(M^{\mathrm{sat}}/M,W)
\simeq\operatorname{Hom}_W(M^{\mathrm{sat}}/M,F/W).
$$
这给 (1268.30)，也确定了对偶商的方向。$\square$

所以这条实际 even-Hecke 行格的全部非单位 Smith 指数，恰是原 period 理想的饱和指数。Hecke order 自身的 End 指数已由 (1268.13) 清除；两种不同的指数不再混用。

## 8. 模 p 可新增多少方向

记 $I_k\subset\mathcal R_k=\mathcal R/p\mathcal R$ 为原理想的约化像。由 (1268.22)，$\mathcal R_k$ 仍是完美关联型的 Frobenius 代数，故
$$
\dim_k\operatorname{Ann}_{\mathcal R_k}(I_k)
=\dim_k(\mathcal R_k/I_k).
$$
若
$$
r=\operatorname{rk}_W M=n-\operatorname{rk}_W K_0,
$$
则 $\mu_k$ 的秩为 $n-\dim_k(\mathcal R_k/I_k)$。因此
$$
\boxed{\quad
\dim_k(M^{\mathrm{sat}}/pM^{\mathrm{sat}})
-\dim_k\operatorname{im}(M\to\mathcal R_k^2)
=\dim_k(\mathcal R_k/I_k)-\operatorname{rk}_WK_0.
\quad}
\tag{1268.31}
$$
右边为非负整数，正是 $\mu$ 的非零 Smith 因子中被 $p$ 整除的个数。它不等于这些指数的总和；总长度由 (1268.30) 给出。

特别，若原完整 log 在相关特征零 quotient 上没有共同 annihilator，即 $K_0=0$，则 $M^{\mathrm{sat}}$ 秩恰为 $n$。此时原行格无需饱和，当且仅当 $I_k=\mathcal R_k$。在一般情形中，不能把 $K_0=0$ 默认为已付：原点投影挠性的真实块仍须保留。

即使 (1268.31) 为正，新增方向的实际 CM 位置还取决于
$\mathcal J$ 中的原 period 商。维数增加不能自动推出 R1257 的最后目标列属于 profile 像。

## 9. 全部 MW、原跳跃与同盘 CM 判据

R1257 §8 已付每条 $\lambda_c$ 对原全部 MW 的消失。若 $\lambda$ 属于这些行在实际余切格中的饱和，则某个 $p^h\lambda$ 是其整线性组合。对任意原 MW 对数 $w$，
$$
p^h\lambda(w)=0
$$
发生在特征零域，故 $\lambda(w)=0$。所以 (1268.28) 的全部新行仍是真正的 whole-MW 行。这里没有把另一个任意 Serre 对偶向量添进族。

这种饱和发生在 $\Lambda^*$。用 R1220 的实际主拟极化和 canonical Lie 商转成真实余切后，再沿 R1219 的同一个单位同构
$$
\mathcal D=\pi_0^{-2m}f^*
$$
运输，所得仍在原 $P_{\mathrm{all}}=q\Gamma_{\mathrm{all}}$。未缩拉回仍为
$$
f^*\lambda=\pi_0^{2m}\mathcal D\lambda.
\tag{1268.32}
$$
正方向相对环境饱和格多出的一个 $\pi_0$，以及 R1219 的实际 Smith 指数，均未被删除。只有当除回后的行本来就在实际余切格中，(1268.28) 才准许该除法。

取 $M^{\mathrm{sat}}$ 的任意 $W$-基，按上述真实余切运输及 R1223 的同一 first-PD 字典取得其剩余域多项式 $T_j\in\mathscr T$。对同一个原 $c_1$，仍用 R1233 / R1257 的混合旗标
$$
\left(\partial_b^h\mathscr D T_j(1)\right)_{0\le h<n}.
\tag{1268.33}
$$
若最后标准向量属于这些列的 $k$-span，原整尾论证就给相同 $p^3$ 盘内只有中心 CM 点。本文既不证明这一包含，也不将 $\dim M^{\mathrm{sat}}=n$ 单独当作其证明。

真正的新归约是：当前完整 good-Hecke order 已整地读清，继续对算子格本身抽象饱和不能增加输入；even-Hecke 行的额外饱和准确等价于 (1268.30) 的原 period 理想商。接下来要比较这个实际商与 (1268.33)，而不是以有理非零替代单位首项。

## 10. 来源和核验范围

- [R1220](R1220-original-pure-BT-polarization-and-integral-Lie-Frobenius-form.md) §§4–7：实际 $W$-角色格、第二 PD 的常数矩阵、真实 Lie 商、主拟极化与完美对称型。
- [R1221](R1221-original-pure-Hodge-graph-and-saturated-CM-centre.md)、[R1222](R1222-original-pure-integral-alternating-form-and-primitive-normal.md) §§1–4：原 $Q=T\Pi$、两个矩形块的全部单位 Smith、CM 饱和核与自然 deck。
- [R1224](R1224-original-pure-model-complete-MW-annihilation.md)：原完整 $v_{\mathcal H}$、真实全部 MW、同一 one-$p$ image 和固定系数槽；原点投影挠性的块不能删除。
- [R1257](R1257-original-highest-Hecke-source-and-finite-CM-reachability.md) §§3–8：实际 good local Hecke、full-six 相位、$M=12p$ 检测、剩余域正则模及同盘 even-Hecke whole-MW 族。
- [R1063](R1063-original-Hecke-and-Hodge-graph-annihilator-family.md) §9.5、[R1047](R1047-original-MW-saturated-profile-and-common-zero-bound.md)：此前已登记的整交换子解格和完整 MW-annihilator 饱和。本篇不把一般饱和原理重复称为新结果；新处是当前最高模型的 actual order 整正则性及 period 理想的准确对偶商。
- [R1219](R1219-original-actual-pure-cotangent-lattice-and-Lie-Smith.md)、[R1223](R1223-original-high-PS-first-PD-and-explicit-pure-Lie-operator.md)、[R1233](R1233-actual-whole-MW-Cartier-period-and-paired-CM-criterion.md)：实际余切比较、原 first-PD 多项式和同一个混合 CM 旗标。

全文为纸面证明，未执行数学程序。root 独核实际整 $a_1$ 双向检测及 End 饱和；o2_gaussian_resume 窄核正则生成元所需真实自伴性、分次中 $q^2$ 本原的正确来源、(1268.30) 对偶商方向和 (1268.31) 的 Smith 计数。原最后 CM jet 的一般 $p$ 可达性仍开放。

