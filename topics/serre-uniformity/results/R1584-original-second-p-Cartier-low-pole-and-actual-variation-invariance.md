# R1584：原第二 p 层 leading 变化的 Cartier 低极过滤与残数不变性

日期：2026-11-30。会话 Astra-serre-24b8836b-20261126；global_route / root。
全文纸证，未执行数学程序。

**已证明的范围。** 本篇处理 R1576 中 N=m+1 的同一个原 full-level
normal packet。若两个实际纯整输入在该 packet 的前两位相同，则其
leading second-p 差的 Cartier 像为零，因而原 X^p/p 残数读取不因
这个实际差而改变。证明先从原整 dualizing 格给全部节点的极界，
再在所有非零 Weil 分支上下降 Cartier 像；不将一个单分支的次数
估计冒称完整表示。

这是一条**实际允许变化的不变性**。它没有计算共同值，也没有用
任意局部 exact lift 代替实际 pure mod p^3 参考。原 FP.10 的完整
Čech 类、CM/twister、whole-MW 及 I/pI 的末门仍保留。

## 1. 原格、原 normal 和变化的准确量词

保持原
$$
p=12g-1>37,\qquad m=(p-1)/2,\qquad d=p-1,\qquad r=m-1,
$$
$$
e=p^2-1,\qquad e_0=e/2=m(p+1),\qquad
\varpi^e=p,\qquad \pi_0=\varpi^2.
\tag{1584.1}
$$
取 N=m+1。D_N=(N+1)d-2 为 R1202/R1467 的同一个 full polynomial
次数。原整有限角及尖点剩余型为
$$
E_m=(e_{V_m}+e_{P_{m-1}})e_{\mathcal N},\qquad
U_m=p e_{V_m}e_{\mathcal N},\qquad
W_r=\operatorname{Sym}^{p-3}\otimes\det^{-r},\qquad
\eta_{\rm fin}=\det^m.
\tag{1584.2}
$$
V_m 的任一稳定 W 格的模 p 半单化为 W_r 加 eta_fin；
这是 R1195.5、R1456 的原格，不把未扭 Sym^(p-3) 代入。

固定原一个 SS 局部来源，保留其完整 full-level 轨、全部 Weil
分支及每条 connected-line 的节点。所称“实际变化”是两条原纯
整 Hodge 输入之差，或它的同一 normal-packet 读取；两个输入在
泛纤维均属于原 V_m，且其实际 pullback、Hodge frame、节点
Jacobian、Weil 标号均按原图运输。比较不改变 fixed P，也不另造
一个只模 p 相同的 differential。

对这个 normal packet，要求其低于
$$
n=Nm+2e_0
\tag{1584.3}
$$
的实际层相同。等价地，在 R1467/R1576 同一 normal 记号中，
所比较的首项和 first-p 项相同，首个可能的差在
varpi^(Nd) p^2。该条件须在全 level/Weil 轨上成立；不能只在
一个 affine 点比较一个系数。其它 normal packet 不被宣称为零。

记其 leading coefficient 为 alpha。这里首先在实际整模型作差、
取首个非零层，然后约化；不先选一个任意 mod p^3 lift。
同一 W[G]-span 给有限自由格：它是原纯泛纤维 V_m 的同型和，
其模 p 的任何 leading 读数像只含 W_r、eta_fin 两种 JH 因子。
之所以可逐 leading 层读取，是 level 作用保原基底及 varpi，
并保持该完整轨的 normal 过滤。先前层为零后，非线性的首 p
作用不能从下层留下额外项，剩余作用正是原
g^t(A,B)^t。由此得到真正 G 同态，而非仅一个维数相等的空间。

同样，原 E_m 为逐群元素系数整的幂等元；在该 leading 像中
$$
\overline E_m\alpha=\alpha.
\tag{1584.4}
$$
以下既可用上述 pure JH，也可直接用此原 E_m 角。

## 2. 由实际节点给出的全部极界

使用 R1202 §4、R1467 §8 的同一整 dualizing 来源。其 pole
计算本身不限制 normal 小于 e_0；原 n<e_0 的限制只在当时为
mod-p 算子区间服务。对本篇的一个 leading 差，只在取首个
非零层后使用特殊纤维，故无需把整个 mod p^3 曲线常数化。

普通节点厚度一；若中心一项为 pi_0^h c w^j dw，h>=1，
则对应 normal 满足 n=h+j+1，尾上极阶 j+2<=n。
CM 节点厚度三时 n=h+3(j+1)，尾上极阶至多 (n+2)/3。
原 full 分支到两类尾的无穷分歧指数分别为 2、6。微分在
ramification e' 下的极阶变为 e'(K-1)+1，所以两类均给
$$
\operatorname{pole}_{\infty}(\alpha)\le 2n-1
       =Nd+2e-1={5p^2-7\over2}.
\tag{1584.5}
$$
这对每条节点成立；有理正则化链仍按原 compact-type dualizing
图合同。中心首 normal 至少一来自原最高 packet 的实际
centre vanishing，不是任意 meromorphic lift 的性质。

在每个 full Drinfeld affine 尾，alpha 正则。其 full 微分
eta 的无穷零阶为 p-2。因此原齐次化给
$$
\alpha=C^{-r}H(A,B)\eta,\qquad
\deg H\le Nd+2e+p-3=D_N+2e,
\tag{1584.6}
$$
保持原 framing 字符。这里可以有低 degree、C 倍数及
holomorphic 项；没有只截取最高极部。原光滑平面闭包的
hyperplane 正合列给 polynomial representative，随后同一
framing 平均及 C 齐次化给 (1584.6) 的原 det^(-r) 运输。

所有数值均在 R1467 的原标准 Honda/Weil 框内。物理 SS 的
theta、tau、Hodge scale 在识别 alpha 之前已随原图运输；
本篇没有把它们重新取为一。

## 3. Cartier 像的全 Weil 下降

在剩余域 k 上并保所有非零 Weil 分支，写
$$
\mathscr D:\quad C^d=1,\qquad
C=A^pB-AB^p,\qquad
\eta={dA\over A^p}={dB\over B^p}.
\tag{1584.7}
$$
C^d=1 是 R1467.3--4 的同一未改 standard-source 首值，不是
任意 physical frame 的新归一。每个分量 C=c 光滑；A=0 时用
第二个 eta 表达，B=0 时用第一个，故 eta 在整个 affine 无零
无极。它在每个无穷点恰零 p-2 阶。

全 framing 群 mu_e 作 (A,B)->(tA,tB)，并将 c 送到 t^(p+1)c。
它确须在全部分支上使用。由 (1584.6)，alpha 的 framing 权为
$$
D_N-r(p+1)-d=(N-m)d=d\pmod e.
\tag{1584.8}
$$
令 C_abs 为 absolute Cartier。因 t 在 F_(p^2)，其 p 次逆为
t^p，而 pd=-d mod e，所以 C_abs(alpha) 的权是 -d。
另一方面 eta 本身的权就是 -d。故
$$
\mathcal C_{\rm abs}(\alpha)=f(t_0)\eta,\qquad t_0=B/A,
\quad f\in k(\mathbf P^1).
\tag{1584.9}
$$
这是全 framing 不变量的下降。也可由
A^e(t_0-t_0^p)^d=1 直接核准：mu_e 在完整非零 Weil 并上
传递，固定函数域正是 k(t_0)。没有只在 C=c 上误用大于
mu_(p+1) 的标量群。

若 differential 在一个点至多 K 阶极，Cartier 后至多 ceil(K/p)
阶极；逐项写成 sum a_i z^i dz 即得。因此 (1584.5) 给
$$
\operatorname{pole}_{\infty}\mathcal C_{\rm abs}(\alpha)
\le {5p+1\over2}.
\tag{1584.10}
$$
除 eta 后至多 (7p-3)/2 阶。投影 t_0 到 P^1 的每个 F_p
点（含无穷）在每条 full 分量上有准确分歧 p+1；这是
C=c 的 Kummer 式，有限点零阶一、无穷 pole 阶 p 均与 p+1
互素。于是
$$
f\in H^0\bigl(\mathbf P^1,O(3D)\bigr),\qquad
D=\sum_{a\in\mathbf P^1(\mathbf F_p)}[a],
\tag{1584.11}
$$
因为 floor((7p-3)/(2(p+1)))=3。Affine 正则保证没有其它极。

## 4. 四级全部组成因子与原角消去

令 V_l=H^0(P^1,O(lD))，0<=l<=3。通过
H(A,B)/C^l 的齐次代表，其真正 G 模为
$$
V_l\simeq \operatorname{Sym}^{l(p+1)}\otimes\det^{-l}.
\tag{1584.12}
$$
在 V_(l-1)->V_l 中乘 C；因此 successive quotient 是
projective evaluation 给出的 principal-series 模。由于
l(p+1)=2l mod d 且 1<=l<=3< m，其两个 JH 因子准确为
$$
\operatorname{Sym}^{2l}\otimes\det^{-l},
\qquad
\operatorname{Sym}^{p-1-2l}\otimes\det^l
\quad(l=1,2,3).
\tag{1584.13}
$$
V_0 为平凡表示。这个列表包括所有 C 倍数；不是把 quotient
在无穷的一个最高项当作全空间。

首个高因子在 l=1 是
$$
\operatorname{Sym}^{p-3}\otimes\det
       =W_r\otimes\eta_{\rm fin},
\tag{1584.14}
$$
**不是 W_r**。其余高因子次数为 p-5、p-7；低因子次数为
2、4、6。p>37 时全列表没有 W_r 或 eta_fin。
绝对 Cartier 虽为 p 次逆半线性，但所有有限 G 矩阵和这些
simple 模均在 F_p 定义，故不改变此 JH 比较。

亦可完全沿原整角检查。低因子是 W_l，l<=3<r，故 R1195 的
E_m 角为零；高因子为 W_(m-l) tensor eta_fin，在原
nonsplit Cartan 上没有固定向量。常数属最低 E_1 角。
e_N 和 E_m 均为真幂等元，取像 exact，遂
$$
\overline E_m\bigl(V_3\eta\bigr)=0.
\tag{1584.15}
$$
Cartier 与原 G pullback 交换，E_m 的剩余群环系数在 F_p，
故由 (1584.4)、(1584.9) 得
$$
\boxed{\mathcal C_{\rm abs}(\alpha)=0.}
\tag{1584.16}
$$

## 5. 对精细除 p 残数读取的不变性

在所比较的同一 normal 中，两个实际整输入的差为
varpi^(Nd)p^2 alpha 至下一层。另考虑精细 divided reader
$(1/p)\operatorname{Res}(f_0^p\Omega_N)$，其在 W/p^2 的潜在差是
$$
p\,\operatorname{Res}(f_0^{\,p}\alpha),
\tag{1584.17}
$$
乘原已固定单位以及原节点 ramification/trace 常数。
这里 f_0 是该同一实际 transition 的首项；原 ordinary 槽中
就是相应 psi，仍不另换 source 或 target。由于外面已经有 p，
transition 的其它 first-p 项不影响 (1584.17)。

在任意一个实际节点，Cartier--residue 恒等式给
$$
\operatorname{Res}(f_0^{\,p}\alpha)
=\left\{\operatorname{Res}
       \bigl(f_0\,\mathcal C_{\rm abs}(\alpha)\bigr)\right\}^{p}
=0.
\tag{1584.18}
$$
故这个 leading actual pure second-p 变化不改变该原 divided
reader。结论逐节点成立，因而也保全部 level/Weil 求和及已有
ram3/6 规范；没有删掉某一组 inactive 节点。

这不宣称单独的 X^p 项是 Čech cocycle。完整 FP.10 仍须先在
原 Picard 类中投影后除 p；本篇只证明其指定 normal 的实际
残差对上述允许变化为零，因而可以在完整读取中使用。

## 6. 尚未计算的共同值

本篇未将任意局部 exact 提升的二p差认作 (1584.3) 的实际
leading pure 变化。特别，R1576 给 N=m+1 的 first-p state
及 f0/f2 两个原 primitive；这本身尚未构造一个具有全部
原节点、Weil 及积分格的 actual pure mod p^3 参考。
若使用另造的 exact lift，须另证它与实际输入之差满足
本篇实际格和全部极界；不能由 (1584.16) 把共同值设零。

同参考的两条显式 primitive 的有限残数可另算，但它们只是
后继计算入口，未被本篇当作原完整 high-X^p/p 的答案。
同样，普通空间内存在某个代表或本篇低角消去不允许向原
whole-MW 任添 pP。R1560 的 V_M、饱和 Msat 及 I/pI
仍保持原量词，末列非包含仍未由此证明。

## 原来源与独立窄核

- R1195 §§3--4、R1456：原整角、任一稳定纯格的 JH 型和完整 Weil
  角色；本篇没有假设一个模 p 的分裂格。
- R1202 §4、R1467 §8：同一 full-node dualizing pole bound、
  全 polynomial 代表与真实 leading level 作用。
- R1467.3--4、R1576 §§1--2：原 standard Moore 常数、N=m+1
  一次 p packet；未改 physical theta/tau。
- 固定 P 的 FP.8--10：完整 Picard 类、投影和除 p 的原次序。
- o2_gaussian_resume 独立纸核 (1584.10)--(1584.15) 的全部 C
  过滤和 determinant：l=1 高因子确为 Wr tensor eta_fin，
  而非 Wr。实际来源与全节点极界的证明在本篇 §§1--2 明列，
  不以该窄核替代原积分格。

**root 独立复核。** 回读 R1202 §4 的两类真实节点及 R1467 §8 的完整极界，核此处只读首个非零层，不冒认模 $p^3$ 常数模型。直接核 $\mu_e$ 在全部 Weil 分支上的固定函数域、Cartier 的 $p^{-1}$ 字符、无穷微分零阶和三阶有理极界；四级 Dickson 商的两个 determinant 指数均保留，$l=1$ 高因子确为 $W_r\otimes\eta_{\rm fin}$，原整 $E_m$ 的像为零。由自然性及逐节点 Cartier–residue 等式只得到允许差的不变性；未计算共同值，未替换原实际 pure 参考或 whole $I/pI$。



**R1586 的实际尺度更正。** [R1586](R1586-original-E-exact-normal-reference-and-fixed-P-p-power-scale.md) 从完整 FP.8–10 重新核定本 normal 的外系数：$\varepsilon^p\pi_0^{Nm}/(p\pi_0^{m^2})=1$，故原首 $\psi^p$ 单项为 $p\mathcal H_N$。本篇 (1584.17) 现在明确写为精细除 $p$ reader 的变化；此前把字面 $X^p/p$ 直接当作乘回共同 normal 后的外系数的表述已更正。全 Cartier 命题和逐节点消去仍成立；实际 FP 该单项在当前窗口仅需 $\mathcal H_N\bmod p$。
