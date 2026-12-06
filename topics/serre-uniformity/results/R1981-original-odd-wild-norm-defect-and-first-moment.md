# R1981：原奇野层的精确末步范数缺长与指定槽的一次矩

2026-12-06；Astra-serre-272e3495-20261206。状态：**已证明**。kummer 推导原形式群范数与第一野层矩；root 逐项核对不同、范数单项式、两个二次分量及同一测试向量的归一化。

## 1. 对象和结论

沿用 [R1977](R1977-original-additive-CM-strict-mu-zero-and-finite-parameter.md) 的实际对象：
$$
K=\mathbf Q(\sqrt{-3}),\quad F=K_p,\quad W=\mathcal O_F,\quad
E_1:y^2=x^3+4,\quad E_\delta=E_1^{(-p)}.
$$
这里 $p>3$、$p\equiv11\pmod {12}$。设 $U_n/F$ 是实际反圆分 $\mathbf Z_p$ 塔的次数 $p^n$ 层，$U_0=F$。取 $s^2=-p$，用同一原微分定义 R1977 的对数格
$$
L_n^1=\log\widehat E_1(\mathfrak m_{U_n}),\qquad
L_n^\delta=s^{-1}\log
 \bigl(\widehat E_1(\mathfrak m_{U_n(s)})^-\bigr).
$$
上标 $-$ 指 $\tau(s)=-s$ 的反不变部分。定义实际末步范数缺长
$$
i_n^\varepsilon=\operatorname{length}_W
 \left(L_{n-1}^\varepsilon/
 \operatorname{Tr}_{U_n/U_{n-1}}L_n^\varepsilon\right),
\qquad \varepsilon=1,\delta .
$$
对**每个奇数 $n\ge1$**，有
$$
\boxed{\quad
i_n^1=\sum_{\substack{2\le j<n\\j\ {\rm even}}}\varphi(p^j),
\qquad i_n^\delta=i_n^1+1.\quad}                 \tag{1.1}
$$

再取 R1977 同一个、在投影前固定的本原有理整测试向量 $f$，以及两个实际签号级数 $B_1,B_\delta\in W[[T]]$，记
$$
\lambda_\varepsilon=\operatorname{ord}_T(\overline B_\varepsilon).
$$
对充分大的上述 $p$，R1973、R1975、R1977 的原严格群参数 $d$ 满足
$$
\boxed{\lambda_1=0,\qquad \lambda_\delta=2d+1.}   \tag{1.2}
$$
特别地，原指定槽为零，等价于下列**同一原始 CM 和**非零：
$$
\boxed{\quad
\sum_{a\in\operatorname{Pic}(\mathbf Z+p^2\mathcal O_K)}
 \delta(a_{\rm tame})\,
 \log_\gamma(a_{\rm wild})\,f(x_2(a))
 \ne0\pmod p.\quad}                              \tag{1.3}
$$
$\gamma$ 是该层野商的生成元，$\log_\gamma:C_p\to\mathbf F_p$
为指数坐标；它不是形式群对数。式 (1.3) 没有把两个投影各自重新本原化，也没有除以类数。

本条没有证明 (1.3) 对所有充分大 $p$ 非零。它支付了原末步范数差和第一野层的准确识别，不把 $\mu=0$ 或有限 $d$ 当成 $d=0$。

## 2. 形式群、不同和滤过

母曲线在 $F$ 有好超奇异约化，残余域大小为 $q=p^2$。用整奇形式参数，令 $\mathcal F$ 为其 CM 形式群。其约化满足全级数恒等式
$$
[p]_{\mathcal F}(X)\equiv-X^{p^2}\pmod p.          \tag{2.1}
$$
确实，$E_1/\mathbf F_p$ 的迹为零，故实际 Frobenius $\pi$ 满足
$\pi^2=[-p]$；在 $\mathbf F_p$ 参数中 $\pi(X)=X^p$。
严格换参在 $\mathbf F_{p^2}$ 上与 $p^2$ 次 Frobenius 对易，
而奇参数给 $[-1](X)=-X$。这证明 (2.1)，不限于最低项。
以下估值论证其实只需要该最低项及所有更低项的 $p$ 整除性。

点群的 $p$ 完成等于形式群：母曲线在残余域上的点数为
$(p+1)^2$，二次下降的次数为二，均与 $p$ 互素。对数没有核，
因为非零 $p$ 挠的驯分歧指数 $p^2-1$ 不整除 $2p^n$。
所以形式群范数的余核与上面的实际对数迹余核相同。

先设 $n\ge3$ 为奇数，置
$$
L=U_n(s),\qquad V=U_{n-1}(s),\qquad
J=2p(1+p^2+\cdots+p^{n-3}).
$$
$L/V$ 为完全分歧次数 $p$ 扩张；以下 $v_L,v_V$ 都是整数归一。
特别地
$$
v_V(p)=2p^{n-1}.                                 \tag{2.2}
$$
$U_n/F$ 的上分歧跳为 $1,\ldots,n$，因此最后一步的下跳为
$(p^n-1)/(p-1)$，不同指数为 $p^n+p-2$。在两端同时加上
驯分歧二次扩张，用不同的传递公式得到
$$
D_{L/V}=1+2(p^n+p-2)-p
       =2p^n+p-3
       =(p-1)((p+1)J+3).                         \tag{2.3}
$$
由逆不同的定义，对每个整数 $r$，
$$
\operatorname{Tr}_{L/V}\mathfrak m_L^r
  =\mathfrak m_V^{H(r)},\qquad
H(r)=\left\lfloor\frac{r+D_{L/V}}p\right\rfloor . \tag{2.4}
$$
这是理想等式，后面会使用其在每一个非零分次上的满射性。

## 3. 真实形式范数的首项

写 $\sigma$ 为 $\operatorname{Gal}(L/V)$ 的生成元。
实际形式范数是
$$
N_{\mathcal F}(t)=
 t+_{\mathcal F}\sigma t+_{\mathcal F}\cdots
      +_{\mathcal F}\sigma^{p-1}t .
$$
展开这个对称的 $p$ 变量整幂级数，并按循环置换单项式。
每个轨道长度为一或 $p$。长度为一的多重指数必全相同，
因此恰给 $a_i N_{L/V}(t)^i$；长度为 $p$ 的线性轨道给
$\operatorname{Tr}(t)$，其余轨道都是次数至少二的真迹。
将所有变量置为 $X$，再模 $p$，长度 $p$ 的轨道消失。
由 (2.1) 可知
$$
a_p\equiv-1\pmod p,\qquad
a_i\equiv0\pmod p\quad(i\ne p).                  \tag{3.1}
$$
于是对 $v_L(t)\ge r\ge1$，
$$
N_{\mathcal F}(t)\equiv
 \operatorname{Tr}_{L/V}(t)+
 \sum_{i\ge1}a_i N_{L/V}(t)^i
          \pmod{\mathfrak m_V^{H(2r)}}.          \tag{3.2}
$$
所有幂级数在正赋值球收敛。式 (3.2) 来自完整群律，
没有用加法迹冒充形式范数。

若 $1\le r\le J$，直接由 (2.3) 得
$$
H(r)\ge pr+2,\qquad
2p^{n-1}>(p-1)J.                               \tag{3.3}
$$
故当 $v_L(t)=r$ 时，(3.2) 唯一最低项是
$a_pN(t)^p$，从而
$$
v_V(N_{\mathcal F}(t))=pr.                       \tag{3.4}
$$
在分次上，其系数是非零常数乘 $\bar u^{p^2}$，其中
$\bar u\in\mathbf F_{p^2}$ 是 $t$ 的首系数。因此每个
$pr$ 分次都取遍残余域。

若 $r\ge J+1$，则
$$
H(r)<pr,\qquad H(r)<2p^{n-1}+r,\qquad
H(2r)\ge H(r)+1.                                \tag{3.5}
$$
例如边界处 $H(J)=H(J+1)=pJ+2$，而
$$
2p^{n-1}-(p-1)J=\frac{2p^{n-1}+2p}{p+1}>1;
$$
其余不等式随 $r$ 增大保持。于是
$$
N_{\mathcal F}(t)\equiv\operatorname{Tr}_{L/V}(t)
       \pmod{\mathfrak m_V^{H(r)+1}}
       \quad(v_L(t)\ge r\ge J+1).               \tag{3.6}
$$
$H(r)$ 从 $pJ+2$ 起取到每个整数。结合 (2.4)，每个不低于
$pJ+2$ 的分次都在范数像中。逐次消去首项，并使用源形式群的
紧性、范数像的闭性，可得
$$
\mathcal F(\mathfrak m_V^{pJ+2})
       \subset N_{\mathcal F}\mathcal F(\mathfrak m_L).       \tag{3.7}
$$

所以低于这一完整尾部的像的非零分次恰为
$$
p,2p,\ldots,pJ .                                \tag{3.8}
$$
不存在把多个像相加而产生遗漏分次的问题：范数是交换形式群
同态，任何有限个范数的群和仍是一个点的范数，而每个点已经
由 (3.4)、(3.6) 分类。上述闭性同样处理极限。

## 4. 分离原两条曲线并计算长度

形式群范数余核的非零分次因此恰标记为
$$
1\le h\le pJ+1,\qquad p\nmid h,                  \tag{4.1}
$$
每个分次是一个 $\mathbf F_{p^2}$。这同时是 $W$ 长度为一
的分次。选择 $U_{n-1}$ 的素元 $\varpi$，则
$$
\varpi_V=s/\varpi^{(p^{n-1}-1)/2}
$$
是 $V$ 的素元，且 $\tau(\varpi_V)=-\varpi_V$。故 $\tau$
在第 $h$ 分次上的作用是 $(-1)^h$。

$2$ 在 $W$ 中可逆，整幂等元 $(1\pm\tau)/2$ 对上述滤过
及其余核正合。正部就是母曲线的末步范数余核；负部乘
$s^{-1}$ 后就是原二次扭的末步范数余核。由于 $J$ 为偶数，
(4.1) 中缺失的偶数分次有 $(p-1)J/2$ 个，奇数分次比它多一。
因此
$$
i_n^1=(p-1)J/2
     =\sum_{\substack{2\le j<n\\j\ {\rm even}}}\varphi(p^j),
\qquad i_n^\delta=i_n^1+1 .                      \tag{4.2}
$$

$n=1$ 要单独处理，不能把上述空几何级数硬代入中间估值。
此时 $L=U_1(s)$ 对 $F$ 的绝对分歧指数为 $2p<p^2-1$。
Honda 对数在整个 $\mathfrak m_L$ 上是保滤过的解析同构：
每一个非线性项都严格提高赋值；其逆由逐次逼近得到。
$V=F(s)$ 上亦然。仍由不同传递式，
$$
D_{L/V}=3p-3,\qquad
\operatorname{Tr}_{L/V}\mathfrak m_L=\mathfrak m_V^2.
$$
因此余核只有第一个奇分次。它的正部长度为零，负部长度为一，
即 $i_1^1=0,\ i_1^\delta=1$。这完成 (1.1)。

## 5. 第一野层的常数项

现在使用 R1977 已构造的同一个整测试向量及未稳定类群和。
令
$$
G_s=\operatorname{Pic}(\mathbf Z+p^s\mathcal O_K).
$$
$G_0=1$，$|G_1|=(p+1)/3$，且 $G_2=G_1\times C_p$。
驯部分是其唯一的素于 $p$ 直因子，没有选择性投影的分母。
定义
$$
A_{1,\varepsilon}(T)=
 \sum_{a\in G_2}\varepsilon(a_{\rm tame}) f(x_2(a))
 (1+T)^{\log_\gamma(a_{\rm wild})}
       \quad\bmod ((1+T)^p-1).                 \tag{5.1}
$$
指数先取 $0,\ldots,p-1$ 的整数代表；模 $p$ 的一次系数与
代表无关。R1977 签号商在这一层尚没有被除去的圆分因子；
统一选择整体符号后，
$$
B_\varepsilon\equiv A_{1,\varepsilon}
          \pmod{(1+T)^p-1}.                    \tag{5.2}
$$

$T_pf=0$。每个深度一顶点的 $p$ 个向下邻点之和，
等于其唯一父顶点值的负数；这个父顶点是同一个 $x_0$。
将这个**实际树关系**按驯角色加权，得到
$$
A_{1,1}(0)=-|G_1|f(x_0),\qquad
A_{1,\delta}(0)=0.                              \tag{5.3}
$$
不能仅凭 $f$ 为本原就断言 $f(x_0)\ne0$。此处的依据是
固定母曲线的中央值非零，以及 Burungale–He–Kobayashi–Ota
的式 (3.7)、Remark 4.10(i)：在类数一情形，该原环面周期
就是 $f(x_0)$，其平方等于非零中央值乘非零明确因子。

而且这个整数与 $p$ 无关：该文 §2.3 式 (2.7) 在惰性处
深度零的矩阵为
$$
\begin{pmatrix}0&1\\-1&0\end{pmatrix}
                 \in\mathrm{GL}_2(\mathbf Z_p),
$$
在固定未分歧右不变层中不改变点；其它处的测试数据固定。
所以除去这个固定非零整数的素因子后，
$A_{1,1}(0)$ 为 $p$ 单位。这证明 $\lambda_1=0$。

## 6. 原指定槽的一次矩

R1977 的精确中央值、Haar 体积和完整 CM BSD 比较已经给出
$$
\lambda_\delta-\lambda_1
       =2d+i_n^\delta-i_n^1                     \tag{6.1}
$$
对所有充分深奇数 $n$ 成立。将 (1.1) 与 $\lambda_1=0$
代入即得 (1.2)。这是同一原严格参数；没有引入一个新的
形式模型或新的对偶槽。

模 $p$ 时 $(1+T)^p-1=T^p$。因而 (5.2) 保留
$B_\delta\bmod p$ 的全部次数 $0,\ldots,p-1$。
结合 (5.3)，其一次系数正是
$$
[T]\,\overline B_\delta=
\sum_{a\in G_2}\delta(a_{\rm tame})
   \log_\gamma(a_{\rm wild})\,f(x_2(a))\pmod p.  \tag{6.2}
$$
由 $\lambda_\delta=2d+1$，式 (6.2) 非零恰等价于 $d=0$。
R1973、R1975 已将 $d=0$ 与原指定高对偶槽消失、原低点
严格局部核为零识别，故这给出 (1.3)。

还得到两个没有额外归一化的精确判别：

- 若第一野层类群和模 $p$ 的首个非零次数为 $j<p$，
  则 $j$ 必为奇数，且 $d=(j-1)/2$。
- 若该整个类群和模 $p$ 为零，则
  $\lambda_\delta\ge p$，从而 $d\ge(p-1)/2$。

改变 $\gamma$ 只将 (6.2) 乘一个 $\mathbf F_p^\times$；
改变共同 CM 基点只将群环元乘一个单位和驯符号。
由于其增广已经为零，这些改变不影响一次系数是否非零。

## 7. 文献和剩余命题

- A. Burungale, W. He, S. Kobayashi, K. Ota,
  *Hecke L-values, definite Shimura sets and mod ℓ non-vanishing*,
  arXiv:2408.13932（2024，本文所读在线版本）：
  [原文](https://arxiv.org/pdf/2408.13932)，§2.3 式 (2.7)、
  式 (3.7)、Proposition 4.7、Remark 4.10(i)。
  本文只用同一固定测试向量的环面周期和整分配关系；
  不把该文的深层非零换成第一野层一次矩非零。
- [R1973](R1973-original-elliptic-Selmer-tower-and-single-strict-parameter.md)：
  原严格参数及指定槽识别。
- [R1975](R1975-original-integral-strict-specializations-and-wild-Sha-length.md)：
  实际整严格群和原始迹核的完整 Sha 长度。
- [R1977](R1977-original-additive-CM-strict-mu-zero-and-finite-parameter.md)：
  同一两驯分量的 $\mu=0$、准确 BSD 比值和有限 $d$。

仍须证明 (6.2) 对所有充分大 $p\equiv11\pmod {12}$ 非零，
或找另一条真正排除原异常点的路线。深层等分布只证明某个
有限次数有单位系数；它本身不指定这个次数为一。
