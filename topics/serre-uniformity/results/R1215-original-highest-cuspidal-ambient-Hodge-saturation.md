# R1215：原最高纯尖点 Hodge 空间的准确环境饱和格

日期：2026-11-28。会话：Astra-serre-24b8836b-20261126；global_route / root。

**已证明，保持原 $p\equiv11\pmod{12}$ 行。** 在同一个原 Hodge 格内，最高纯尖点正角色的环境饱和交，比最高惯性角色格的 $R$-张成恰多一个 $\pi_0$ 除法。这个方向不是任意选择的补空间：它来自 R1214 的实际返回，首中心为 $A(b)$，除以 $\pi_0$ 后的特殊微分准确是 $db/u$。负角色的相应 $R$-张成本来已经饱和。

这里计算的是原环境 Hodge 格中的饱和交。没有将它认作某个实际阿贝尔子簇的 Néron 微分格、其 Lie 格或其整个 $p$-divisible 群的整分裂。

## 1. 原对象与所求的格

沿用 R1204–1205、R1211、R1214 的
$$
p=12g-1=6n+5>37,\qquad m=3n+2=(p-1)/2,
$$
$$
e_0=m(p+1),\quad R=W[\pi_0],\quad \pi_0^{e_0}=p,
\quad K=\operatorname{Frac}(R),\quad a=m^2,
$$
$$
\Lambda=H^0(\mathscr X,\omega_{\mathscr X/R}),\qquad
E=E_m,\quad U=p e_{V_m}e_N,\quad q=U/p.
\tag{1215.1}
$$
$\Lambda$ 是同一原 compact-type 模型的自由 Hodge 格，具有原特殊纤维 base change。$W=W(k)$ 可先取包含原剩余数据和 tame 角色的有限未分歧底，再作所需未分歧基变换。

惯性与自然曲线 deck 拉回为
$$
\sigma(\pi_0)=\xi\pi_0,\quad \sigma|_W=1,
\qquad \delta^*b=\zeta^2b,\quad\delta^*u=\zeta u.
$$
定义两个最高惯性角色 $W$-格
$$
\Gamma_\pm=
\{\Omega\in E\Lambda:\sigma^*\Omega=\xi^a\Omega,
\ \delta^*\Omega=\zeta^{\pm1}\Omega\}.
\tag{1215.2}
$$
这里正角色是 $\zeta$，负角色是 $\zeta^2$，不改成协变 Lie 作用的名称。

R1211 给 $q$ 在这两个格上的整幂等作用。写
$$
P_\pm=q\Gamma_\pm,\qquad
L_\pm=R\cdot P_\pm,\qquad
L_{\mathrm{sat},\pm}=
\Lambda\cap(K\cdot P_\pm).
\tag{1215.3}
$$
交集在 $\Lambda\otimes_R K$ 中取。最后一个模是 $\Lambda$ 的饱和子模，因而自由；它不依赖给 $P_\pm$ 选哪一组基。所有向量仍在原 $q$ 的同一个纯尖点有理空间内。

原中心及多项式记号仍为
$$
u^m=r^{n+1}A(b),\qquad r=1-b^3,
\qquad A(b)=bQ(b^3),\quad \deg Q=n.
\tag{1215.4}
$$

## 2. 实际首中心为 $A$ 的向量

R1214 (1214.19)–(1214.22) 已通过原高 PS 提升和同一个 $U$ 构造全部正返回，并证明
$$
P_+/pP_+\xrightarrow{\sim}b\,k[b^3]_{\le n},
\qquad
\Omega\longmapsto S_\Omega,
$$
$$
\overline{\pi_0^{-1}\Omega}|_I
=\frac{S_\Omega(b)}{uA(b)}\,db.
\tag{1215.5}
$$
这个式子包括 $S=A$ 的原全纯方向，不只是模 $kA$ 的读数。

准确选一条实际 $\Omega_A\in P_+$，使
$$
S_{\Omega_A}=A.
\tag{1215.6}
$$
例如，先在 $k[B]_{\le n}$ 中解
$-3\gamma^2\mathscr D T_A=A$，取 R1214 的实际高 PS 提升，再作原返回。该三角反解只除该文显示的单位。下面不要求不同提升给相同的整 $\Omega_A$；其已固定的首中心和以下格结论相同。

我们先证明 $\Omega_A$ 在**全部**特殊分量上为零。

1. 在每条 generic SS 尾，原首中心公式给
   $$
   L_s=\frac{mS_{\Omega_A}(s)}{2\tau_sA'(s)}=0
   \qquad(A(s)=0).
   $$
   原最高角色特殊 Hodge 底只有这条已固定的最高微分线，故整条特殊微分为零。
2. 中心的特殊 Hodge 角色都是 $p+1$ 的倍数，而
   $a=m^2\equiv1\pmod{p+1}$，所以中心第零层为零。
3. CM 尾允许的特殊 Hodge 角色是 $3m$ 的倍数。最高权 $a$ 的实际 CM normal 从 $2m>0$ 开始，见 R1197 与 R1214 §2；故其第零层为零。这也保持了全部三个 CM 支，而不是只检查 $b=1$。
4. 原 dual graph 为树，节点残数由末端递推全为零。于是有理链上的全局 dualizing 微分无节点极部，亦为零。

因此 $\Omega_A\bmod\pi_0$ 在原整个特殊曲线上为零。由原自由 Hodge 格的特殊纤维 base change，
$$
\boxed{\quad
\Omega_A\in\pi_0\Lambda,\qquad
\widetilde\Omega_A:=\pi_0^{-1}\Omega_A\in\Lambda.
\quad}
\tag{1215.7}
$$
这是真正环境格内的除法，不是在一个尾的仿射图上除法后猜测全局整性。

由 (1215.5)–(1215.6)，
$$
\overline{\widetilde\Omega_A}|_I=\frac{db}{u}\ne0.
\tag{1215.8}
$$
其惯性权是 $a-1=m^2-1$，自然 deck 为正角色。R1211 §3 的原全部特殊角色表说明，在此权上整个特殊 Hodge 空间就是中心的 $k\,db/u$；generic 尾和 CM 尾均没有该权。因此 (1215.8) 是其完整特殊约化，其他分量为零。

## 3. 正方向的准确饱和基与指标

在 $b\,k[B]_{\le n}$ 中选择 $S_1,\ldots,S_n$，其模 $kA$ 构成一组基。可取 $b,bB,\ldots,bB^{n-1}$；$Q$ 的最高系数是单位，故它们与 $A$ 构成全部空间的一组基。

由 (1215.5) 取实际 $\Omega_1,\ldots,\Omega_n\in P_+$ 具有这些首中心。Nakayama 与 R1214 的秩给
$$
P_+=W\Omega_1\oplus\cdots\oplus W\Omega_n
                         \oplus W\Omega_A.
\tag{1215.9}
$$
$\bar\Omega_1,\ldots,\bar\Omega_n$ 在 generic 正 Hodge 底中线性独立：其 SS 取值若全为零，相应多项式就是 $A$ 的倍数，而所选模 $kA$ 的基排除此事。它们的中心特殊约化均为零。

另一方面，$\overline{\widetilde\Omega_A}$ 在中心非零、在所有尾为零。因此
$$
\bar\Omega_1,\ldots,\bar\Omega_n,
\overline{\widetilde\Omega_A}
\quad\text{在 }\Lambda/\pi_0\Lambda\text{ 中线性独立。}
\tag{1215.10}
$$
这些向量本来都属于 $L_{\mathrm{sat},+}$，并张成其分式域空间。为说明它们确给整个饱和格，而不是一个未知有限指数子格，注意饱和性给单射
$$
L_{\mathrm{sat},+}/\pi_0 L_{\mathrm{sat},+}
\hookrightarrow\Lambda/\pi_0\Lambda.
$$
左端的维数是 $n+1$；(1215.10) 已给 $n+1$ 个独立向量。再用 Nakayama，得到准确等式
$$
\boxed{\quad
L_{\mathrm{sat},+}
=\bigoplus_{j=1}^nR\Omega_j\ \oplus\ R\widetilde\Omega_A,
\qquad
L_+=\bigoplus_{j=1}^nR\Omega_j\ \oplus\ R\pi_0\widetilde\Omega_A.
\quad}
\tag{1215.11}
$$
从而
$$
\boxed{\quad
L_{\mathrm{sat},+}/L_+\simeq R/(\pi_0).
\quad}
\tag{1215.12}
$$
这是长度恰为一的 $R$-商，不是一个可能为零的上界。其惯性角色为 $a-1$，自然 deck 为正；特殊饱和基的惯性角色为
$$
\underbrace{a,\ldots,a}_{n\text{ 份}},\qquad a-1.
\tag{1215.13}
$$
式 (1215.11) 也不与 $P_+$ 的最高角色定义矛盾：
$\widetilde\Omega_A$ 的角色是 $a-1$，必须乘 $\pi_0$ 才进入角色 $a$。事实上
$$
\{x\in L_{\mathrm{sat},+}:\sigma^*x=\xi^a x\}=P_+.
\tag{1215.14}
$$
可由 (1215.11) 直接逐角色读出；也可注意左边在 $\Gamma_+$ 中且被 $q$ 固定，所以恰为 $q\Gamma_+$。

## 4. 负方向本来已经饱和

R1205 的实际返回与原重数给
$$
\operatorname{rank}_W P_-=n,
\qquad
P_-/pP_-\xrightarrow{\sim}\ker\mathfrak c
\subset k[B]_{\le n}.
\tag{1215.15}
$$
其真实 generic 底映射是单射。因而任一 $W$-基
$\Omega_1^-,\ldots,\Omega_n^-$ 在 $\Lambda/\pi_0\Lambda$ 中线性独立。
对 $L_{\mathrm{sat},-}$ 重复 §3 的饱和约化单射与 Nakayama 证明，即得
$$
\boxed{\quad
L_{\mathrm{sat},-}=L_-=R\cdot P_-.
\quad}
\tag{1215.16}
$$
这里的全部特殊基仍在 generic 尾、惯性权均为 $a$，自然 deck 为负。没有用一个可能退化的双线性型限制代替这个实际底单射。

两个非平凡 deck 的阶三投影是单位整投影，所以可合并为
$$
\frac{L_{\mathrm{sat},+}\oplus L_{\mathrm{sat},-}}
{R\cdot(P_+\oplus P_-)}\simeq R/(\pi_0).
\tag{1215.17}
$$
其分子特殊惯性角色是 $a$ 共 $2n$ 份，再加中心的 $a-1$ 一份。

## 5. 对实际 Lie 比较的准确输入与界限

(1215.11) 把此前正方向的额外平面化成了一个真正的格证书：
首中心 $A$ 的向量在原 $\Lambda$ 中可且仅需除一次 $\pi_0$，
其第一次非零约化是已指定的 $db/u$。选择不同实际提升或不同模 $kA$ 的基，不改变饱和交与 (1215.12) 的长度和角色。

纯整对偶也可立即读取。对包含 $L_+\subset L_{\mathrm{sat},+}$ 取 $\operatorname{Hom}_R(-,R)$，其唯一非单位 Smith 因子是 $\pi_0$；对偶包含的商同样为 $R/(\pi_0)$。这是上述两个显示自由模的代数对偶，不将它擅称某个实际群方案的 Lie 格。

原 Néron 微分格、Lie 格和完整晶体仍须由实际子簇映射或相应 BT/display 比较来识别。特别：

- $q$ 保持最高角色 $W$-格，并不等于它保持整个 $R$-Hodge 格或整个 BT 群；
- 环境饱和格中的这一精确 $\pi_0$ 指标，不代替 R1190 对真实 Néron 映射的格比较；
- $db/u$ 的特殊几何来源不单独识别一个特征零 CM 算术线；
- R1212 的 generic 完美 Gram 不因此在 $\ker\mathfrak c$ 或整个实际纯 Lie 格上自动完美。

主目标仍 OPEN；后继必须使用同一原 $P=(p-1)D_0$、实际 Hecke/极化及完整 MW。

## 来源与核验

- R1205：负纯尖点真实重数、返回整基及 $\ker\mathfrak c$ 的 generic 底单射。
- R1211：最高角色全 deck 的整 $q$、全部特殊角色与中心 $db/u$ 方向。
- R1214 (1214.19)–(1214.22)：原正 PS 完整返回、首中心同构和实际整基；其 §2 给 CM 最低 normal $2m$。
- R1197、R1208、R1213：原各尾、中心与全部节点的 Hodge/normal 来源及角色约定。

本篇为纸面格证明；未执行数学程序，未重跑旧窗口。root独立复核全部特殊组件的消失、除π后的唯一中心角色、真实基的独立性和饱和约化/Nakayama；只确认原环境饱和格，不外推实际Néron或BT。
