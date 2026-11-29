# 原固定 P 下一 p 层的二项 Picard 读取与一次变形项

日期：2026-11-29。global_route；原会话 Astra-serre-24b8836b-20261126。

**已证明的范围。** 本札记把 R1196 的同一个实际点
$P=(p-1)D_0$ 的原相对 Picard 输入推进到下一 $p$ 层。先对真实线丛取第 $p$ 次张量幂，再在较深的相对核内取只有两项的整对数，可以读出最高权固定点周期模 $p^2$。全部 transitions、twisters、CM/node frames 仍来自原线丛。所得是一个有限、无局部 $1/p$ 操作的实际读取式；本篇没有求出其全部低位系数，也没有将它们选为零。

## 1. 同一个实际线丛与两个精度

保持
$$
p=12g-1=6n+5>37,\qquad m=(p-1)/2,\qquad
a=m^2,\qquad e_0=m(p+1),\qquad \pi_0^{e_0}=p.
\tag{FP.1}
$$
底为 R1196 的 $R=W(k)[\pi_0]$，原 compact-type 模型为
$\mathcal X/R$，其好 Jacobian 为 $\mathcal J/R$。
$D_0=2[c_1]-[c_\zeta]-[c_{\zeta^2}]$，
$\mathscr L_P$ 是 $O_X((p-1)D_0)$ 经同一树形 vertical twister 调整后的零多度线丛。
R1018/R1196 已付
$$
P\in F^m\mathcal J(R).
$$

置
$$
M=a+e_0+1,\qquad M'=a+2e_0+1,\qquad
A'=R/\pi_0^{M'}.
\tag{FP.2}
$$
在原实际有限仿射覆盖上提升同一模 $\pi_0^m$ 平凡化，取真实 transitions
$$
g_{ij}=1+x_{ij},\qquad x_{ij}\in\pi_0^m O_{\mathcal X_{A'}},
\qquad g_{ij}g_{jk}=g_{ik}.
\tag{FP.3}
$$
它们是原 $\mathscr L_P$ 的一个代表，不是逐个节点另造的函数。
改变模 $\pi_0^m$ 平凡化的全局单位可以提升，因为原 proper 几何连通族的
$H^0(O)=A'$；换局部 frame 的影响仍在同一个相对 Picard 复形内。

## 2. 真实 pP 进入平方截断的整核

令
$$
y_{ij}=g_{ij}^{\,p}-1,\qquad J=\pi_0^{mp}A'.
$$
由 $p\mid\binom pj$ 对 $1\le j<p$，
$$
v_{\pi_0}(y_{ij})
 \ge\min\{pm,e_0+m\}=mp.
\tag{FP.4}
$$
而
$$
3mp-M'=m^2-m-1>0.
\tag{FP.5}
$$
所以 $J^3=0$，且原 $\mathscr L_P^{\otimes p}$ 在 $A'/J$ 上平凡。
由于 $2$ 为单位，以下为互逆的 sheaf 群同构：
$$
\ell_2(1+y)=y-\frac12y^2,\qquad
\exp_2(z)=1+z+\frac12z^2.
\tag{FP.6}
$$
$y^3=0$ 是理想幂消失；没有借用单个元素的特殊恒等式。

按 R1196 §§3–4 的同一单位长正合列、自由 $H^1(O)$ 和基变，得到原相对 Picard 的规范读取
$$
\log(pP)\equiv
\left[
y_{ij}-\frac12y_{ij}^{\,2}
\right]
\pmod{\pi_0^{M'}\operatorname{Lie}\mathcal J}.
\tag{FP.7}
$$
这里右侧先取完整 Čech 类。它的加法性和 frame 独立性直接来自 (FP.6)。
与真正 $p$-进对数相容，也可用次数 $d$ 项估值
$dmp-e_0v_p(d)$ 检查：$d=3$ 已高于 $M'$；$p$ 的倍数从
$pmp-e_0$ 起更高，随后严格增加。

任一原实际整 Picard 自同态在这个二次有限对数下等于其 Lie 作用。
可以在平方、立方截断的通用测试环中核准：次数二的 additive polynomial 在 $2$ 可逆时为零。
对真正 finite-flat norm，亦是同一有限恒等式
$\ell_2\operatorname{Nm}=\operatorname{Tr}\ell_2$；
不反除 norm 的次数，也不要求每个正则化箭头仍逐个 finite-flat。

## 3. 投影和除 p 的准确次序

保持 R1196 的同一个整 packet 幂等元 $E_m$。
因为 $\log(pP)=p\log P$，
$$
\boxed{
E_m\log P\equiv
\frac1p\,dE_m
\left[
g_{ij}^{\,p}-1-\frac12(g_{ij}^{\,p}-1)^2
\right]
\pmod{\pi_0^{M}\operatorname{Lie}\mathcal J}.
}
\tag{FP.8}
$$
式中的除 $p$ 是在实际整上同调类投影之后进行：分子是
$p\,E_m\log P$ 的相应整近似。不能对各个局部有理项先除 $p$，
不能把 $E_m$ 当作逐 transition 的普通函数算子。

若 $\Omega$ 是实际最高 $\sigma$ 权 $a$ 的整微分、$E_m\Omega=\Omega$，
则
$$
\pi_0^{-a}\langle E_m\log P,\Omega\rangle\in W.
$$
(FP.8) 的误差在配对并除 $\pi_0^a$ 后属于
$\pi_0^{e_0+1}R$；与同一个 $W$ 相交为 $p^2W$。
故 (FP.8) 精确读取该原规范周期的 $W/p^2$ 值。
这一步使用实际同权与未分歧点，不能将任意 $R$ 系数的误差自动改称 $p^2$。

## 4. 完整整 cochain 的固定有限多项式

定义整数多项式
$$
B_p(X)=\frac{(1+X)^p-1-X^p}{p}\in\mathbf Z[X].
$$
(FP.7) 的代表在 $A'$ 中准确为
$$
X^p-\frac12X^{2p}
+pB_p(X)-pX^pB_p(X)-\frac{p^2}{2}B_p(X)^2.
\tag{FP.9}
$$
只有下列截断会进入 $M'$：
$$
\boxed{
\mathscr L_p(X)=X^p-\frac12X^{2p}
+pB_p(X)
-pX^p[B_p(X)]_{\le m+1}
-\frac{p^2}{2}[B_p(X)^2]_{\le m}.
}
\tag{FP.10}
$$
确实，$pX^{p+j}$ 的阶为 $e_0+m(p+j)$，故只能有
$j\le m+1$；$p^2X^d$ 的阶为 $2e_0+md$，故只能有
$d\le m$。$B_p$ 本身次数 $p-1$，所有项已经在显示范围内。
所有公式在真正 transitions $x_{ij}$ 上取值；各个独立求和项通常不是 cocycle，只有完整和具有所述类。

该整数多项式不是另一个形式对数规范。它就是
$\ell_2((1+X)^p)$ 在已付精度的逐项展开。
也可在分式环中核对成原 $\log(1+X)$ 的有限字面截断，但 (FP.8)–(FP.10) 的定义不依赖先写那些含 $1/p$ 的局部项。

## 5. 原一次 p 变形确实不能删除

设两个实际相对线丛代表在所考虑的重叠上相差
$$
g'_{ij}/g_{ij}=1+p h_{ij},\qquad h_{ij}\in\mathcal O\text{ 于所用整重叠}.
$$
这是比较两个来源或 frame 时的公式；不声明可任意选择原点的 $h_{ij}$。
由于 $M'<3e_0$，有
$$
(1+p h_{ij})^p=1+p^2h_{ij}\pmod{\pi_0^{M'}}.
$$
在相同二项 log 中，
$$
\ell_2((g'_{ij})^p)-\ell_2(g_{ij}^p)
=p^2h_{ij}\pmod{\pi_0^{M'}}.
\tag{FP.11}
$$
因此先取类、投影再除 $p$ 后，差恰为
$p\,dE_m[h_{ij}]$，按相应精度解释。
若这是同一个线丛的 frame 变化，其总类是 coboundary；
若比较的是只在模 $p$ 相同的不同实际提升，则不能擅自删去该类。
这正是下一 $p$ 位对原实际提升的敏感性。

R1021/R1023 的真实 quotient 参数为
$$
u'=\varepsilon(c_s\psi_s+p\mathcal R_s),
\qquad \varepsilon=\pi_0^m.
\tag{FP.12}
$$
$\mathcal R_s$ 仅已知在 affine 尾正则；R1023 §3.1 明确不允许预设其在 node 无极。
在 $G$ 可逆的 ordinary 重叠上，保持实际六标记的参数变换
$b=B_s(u')$，只比较 (FP.12) 中这一项的贡献，得到
$$
\frac{G(B_s(u'))^2}
     {G(B_s(\varepsilon c_s\psi_s))^2}
=1+p h_s\pmod{p^2},
$$
$$
h_s=
2\varepsilon B_s'(\varepsilon c_s\psi_s)\mathcal R_s\,
 \frac{G'}G\bigl(B_s(\varepsilon c_s\psi_s)\bigr)
\pmod p.
\tag{FP.13}
$$
这是同一个 ordinary quotient 的真实 Taylor 读法。
$B_s(0)$ 仍是原整常数，不能未经证明改为 Teichmüller 提升。
在三个支持 CM 图上，$G$ 有零或极，必须连同
$t^{6a_\xi}$、原 static node unit 和 twister 使用实际单位 transition，
而不能将 (FP.13) 当作全域 regular 公式。
(FP.11) 表明该整 first-$p$ 变形恰能进入所求层。
R1209 首层因为 $p=0$ 删除它是合法的；本层不能沿用该删除。

### 5.1. 用同一实际 norm 参数将仿射首 p 源限定为两项

这一步更换真实形式参数并同步运输函数、微分与 frames；不更换椭圆曲线、核线或六标记。

R1021 (1021.1) 已明确：原 framing 平均可先在通用形式群参数 $T$ 上作，再在 $P,Q$ 处评价。
令 $\mu_{p-1}\subset\mathbf Z_p^\times$ 通过该形式群的实际 $\mathbf Z_p$ 乘法作用，取严格整参数
$$
T^\sharp(P)=\frac1{p-1}\sum_{\alpha\in\mu_{p-1}}
 \alpha^{-1}T([\alpha]P).
\tag{FP.13a}
$$
其线性项仍为一，且
$T^\sharp([\alpha]P)=\alpha T^\sharp(P)$ 精确成立。
framing 是原形式群的同构，故与 $\mathbf Z_p$ 乘法交换；
若原 $g_\zeta T=\zeta T$，则仍有
$g_\zeta T^\sharp=\zeta T^\sharp$。
这不是仅对 cotangent 作平均。

在有生成元的原有限平坦覆盖上，对同一核 $C=\langle Q\rangle$ 置
$$
S(T^\sharp)=\prod_{a\in\mathbf F_p}
 \mathcal F^\sharp(T^\sharp,[-a]Q).
\tag{FP.13b}
$$
平移 $T^\sharp\mapsto\mathcal F^\sharp(T^\sharp,Q)$ 排列因子；
换 $Q$ 的生成元也排列因子，故 $S$ 下降到同一个商形式群。
闭 SS 纤维上 $S=(T^\sharp)^p$，商同源就是原 relative Frobenius。
所以 $S$ 作为商形式群的坐标，其线性项相对于一个靶整参数为单位；
形式逆函数定理说明它确是靶的整参数，而非只有一个不变函数。

以源 $T^\sharp$、靶 $S$ 各自首项为一的实际不变微分为 frames，
同源微分乘子为
$$
v=S'(0)=\prod_{a\ne0}T^\sharp([-a]Q)
=-(T^\sharp(Q))^{p-1}.
\tag{FP.13c}
$$
最后使用 $\mathbf F_p^\times$ 的 Teichmüller 代表全积精确等于 $-1$；
整数代表与相应 $\mathbf Z_p$ 乘法在该 $p$ 挠点上相同。
这些 frames 都是原同源上的整单位 frame，因此 $v$ 与 R1023 §3.1
的微分参数只差整单位。令 $w=p/v$，它是相反微分乘子，亦整。
单位重标 $v\mapsto u v,\ w\mapsto u^{-1}w$ 保持真实关系 $vw=p$，
并仍给同一个完整节点环 $W[[v,w]]/(vw-p)$。

framing 将源参数乘 $\zeta$，将 norm 参数乘 $\zeta^p$，
所以 $v$ 的准确权为 $\zeta^{p-1}$，$w$ 为相反权。
原 target eigenparameter $u'$ 仍有 $v$ 的权。
把节点环中每个混合单项式用 $vw=p$ 约去；
其余 $v^i$ 必须 $i\equiv1\pmod{p+1}$，
$w^j$ 必须 $j\equiv p\pmod{p+1}$，常数项不允许。
因此有完整整式
$$
u'=vA(v^{p+1})+w^pB(w^{p+1}),\qquad
A,B\in W[[Z]],\quad A(0)\in W^\times.
\tag{FP.13d}
$$
这里 $W$ 系数包含其真实全部 $p$ 位；
等价于 R1023 (1023.12) 的 $A(p,Z),B(p,Z)$ 写法。

在 full-$p$ 仿射图上定义
$\beta^\sharp=T^\sharp(Q)/\varpi$、
$\psi^\sharp=(\beta^\sharp)^{p-1}$。
于是
$$
v=-\varepsilon\psi^\sharp,\qquad v^{p+1}=p(\psi^\sharp)^{p+1}.
$$
$\beta^\sharp$ 在该仿射图为单位，$w$ 的 $\pi_0$ 阶为 $mp$，
而
$$
mp^2-(2e_0+m)=m(p-3)(p+1)>0.
$$
故 (FP.13d) 在该原仿射图给出准确有限形状
$$
\boxed{
u'=\varepsilon\left(c_s\psi^\sharp+
 p\,d_s(\psi^\sharp)^{p+2}\right)
 \pmod{p^2\varepsilon\mathscr R^\sharp},
\qquad
c_s=-A(0)\in W^\times,\quad d_s=-[Z]A.
}
\tag{FP.13e}
$$
若仍使用 R1021 中事先选定的单位提升 $c_Q$，则写成
$$
u'=\varepsilon\left(c_Q\psi^\sharp+
 p\{c_{0,s}\psi^\sharp+d_s(\psi^\sharp)^{p+2}\}\right)
 \pmod{p^2\varepsilon\mathscr R^\sharp},
\quad c_{0,s}=(c_s-c_Q)/p .
\tag{FP.13f}
$$
R1021 的整个模 $p$ affine level 作用已是线性的，
故该严格平均给 $\beta^\sharp\equiv\beta\pmod p$，
原全部首层规范与相位保持。
但其首 $p$ 位并不被默认相同。

(FP.13e)–(FP.13f) 把实际仿射 $\mathcal R_s$ 的来源限定为这两个真实标量；
尚未求出它们。这个 normal form 也没有把实际模 $p^2$ 曲线改成常数族。
原 $\Omega$、$b=B_s(u')$ 和两接口必须同时按 $T\mapsto T^\sharp$ 运输。
在 node 使用 (FP.13d) 的完整式，不仅凭仿射估值删去 $w^p$ 或其它 Laurent 主部。
尤其不能据此声称下一 $p$ 的低位已确定或仅剩一个可以任意调整的单位。


## 6. 对原 R1209 模 p 消去的两项精确检查

本节只检查原有限微分算子在整数层的亏项，**不将它们单独称为原整个下一层修正**。
设原 Rankin–Cohen 规范为
$$
\operatorname{RC}^{r,s}_N(K,E)
=\sum_{i+j=N}(-1)^j
 \binom{N+r-1}{j}\binom{N+s-1}{i}K^{(i)}E^{(j)}.
$$
对原 $r=2,s=3,N=m-2$，逐系数给整数有理恒等式
$$
\partial\operatorname{RC}^{2,3}_{m-2}(K,E)
=\frac{m-1}{m+1}\operatorname{RC}^{2,3}_{m-1}(K,E)
+\frac{p}{m+1}\operatorname{RC}^{2,4}_{m-2}(K,E').
\tag{FP.14}
$$
分母全为 $p$-单位。故 R1209 的同一个低阶 primitive
$\mathcal T=2\operatorname{RC}^{2,3}_{m-2}/(m(m-1)m!)$ 满足
$$
\mathcal T'
=\mathfrak C_m(K,E)
+\frac{2p}{m(m-1)(m+1)m!}
 \operatorname{RC}^{2,4}_{m-2}(K,E').
\tag{FP.15}
$$
另外，R1209 的两个 regular 收缩系数在整数层相加准确为
$$
2m!+3m(m-2)!=p\,m(m-2)!.
\tag{FP.16}
$$
它们只在模 $p$ 时相消。
真正提升原全图时还必须保留 $q^p$ 的导数、
实际 good-parameter/Frobenius 修正、(FP.12)–(FP.13)、
CM/node 两接口以及实际微分的首 $p$ 位。
本节没有把未提升的特征 $p$ 参考函数当成原特征零几何。

## 7. 当前准确边界

(FP.8)、(FP.10) 是原固定点的完整有限读取。
它们不提供把任意低列设为零的自由，也不将相同 mod-$p$ 底向量的不同提升认作同一个原 whole-MW 向量。
R1423、R1425 已付的临界列和 ambient 接触核单位保持原范围；
原 $\Gamma\cap\operatorname{im}Q$ 限制、同一饱和 $I/pI$ 的共同根和下一 $p$ 低列仍须实际求值。
若最终通过原 $I$ 读取，只能在同一整 ambient 两簇基上取完整行再限制；不能把 $I/pI$ 嵌入 $\mathcal R/p\mathcal R$。

## 来源及窄核

- R1018 §§3–6：同一个 $P$、actual ordinary quotient、$G(b_{\rm lift})^2$、全部 CM/twister/frame。
- R1023 §§2–3：整个非约化底的 formal-log/Frobenius；原 $p\mathcal R_s$、真实 node、整常数不必为 Teichmüller 的边界。
- R1196 §§1–5：原 relative Picard、真实 $g_{ij}$、同一整 $E_m$、自然性与完整 classes。
- R1209 §§4、6–8，R1213：只在首层成立的原 RC 与 CM 消去。
- O2 另独立核 (FP.13b)–(FP.13d) 的真实 norm 坐标、节点 unit 重标及 framing 比值；原靶和微分须同步运输。
- O2 独立核 (FP.4)–(FP.5)、(FP.10) 的全部截断界与“先取总类、后除 $p$”的次序；未替未知变形求值。
- 全文为纸证与原文读取，没有执行数学程序，也没有重复任何有限探针。


**root 核验。** 回读 [R1018 §§3–6](../results/R1018-original-CM-divisor-exact-first-formal-layer.md)、[R1021 全文](../results/R1021-actual-full-p-affine-tail-rigidity-and-quotient-parameter.md)、[R1023 §§1–3](../results/R1023-original-CM-divisor-complete-first-log-vector.md)、[R1196 §§1–4.1](../results/R1196-original-highest-packet-Picard-log-and-finite-Cech-source.md) 和 [R1209](../results/R1209-original-complete-RC-CM-contraction-and-endpoint-readout.md)。独核 $J^3=0$、全部二次 cochain 及两截断界、相对 Picard 正合列、整投影后除 $p$ 与权交 $W$ 的 $p^2$ 精度。对新增参数，核 $\mathbf Z_p$ 乘法与 framing 交换、norm 因子真下降、闭 SS 纤维给目标整参数、精确导数和两端微分乘积；逐单项 character 给完整节点形状，仿射估值只在其合法开集内删高项。严格平均前后只已付模 $p$ 同一，全部首 $p$ 运输仍需保留。原 RC 的两个端系数及 Pascal 递推、regular 收缩的整数亏项也核过。未替原 $\Omega$、两节点或未知变形求值。
