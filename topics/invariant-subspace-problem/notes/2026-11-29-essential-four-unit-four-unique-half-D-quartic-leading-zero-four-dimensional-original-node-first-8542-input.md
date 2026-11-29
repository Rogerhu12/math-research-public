# FIRST 输入：唯一单点半权 D 四次的整退化头四维 QQ 域

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

## 1. 唯一目标、身份与状态

**数学执行次数：0。** 本说明对应唯一新源码：

- basename：2026-11-29-essential-four-unit-four-unique-half-D-quartic-leading-zero-four-dimensional-original-node-first-8542.py；
- Git blob：4015f002868bed5868c886c3eda95e063788cdf4；
- 字节数：10156；
- SHA256：4b09cb3f4aa03446ac0dbc92e03655985ed2b890affba3004bd680d968a8f24e。

它只处理当前四邻唯一单点半权原图中

$$
A_\chi=1-2\chi+2\chi^2=0
\tag{1}
$$

的完整条件商。此前[真 D-node 四次](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-half-original-D-node-quartic-and-entire-leading-fiber.md)
第一次给出了这个明确头面；本源引入完整外围 $P_i,N_i$，
目标与任何已冻 unit211、旧两半权源、两等对源或一般权投影均不同。

固定形成全部三个真外围系数 $A_0,A_1,A_2$，然后在整个四维
QQ 常数域中依索引 $0,1,2$ 取第一个非零值，作完整四坐标逆与
普通回返。三个都为零时保留整个域，不追加一矩、$N(w)$、
另一个 pair、gcd 或其它原值目标。尚未预报任何非零、秩、
常数、空性或运行时间结果。

本源不计算一般两参数 gcd，不分解原三次，也不选择任何原三根。

## 2. 已刊定义与全原范围

采用以下完整纯来源：

- [原 mean 压缩](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-half-original-nilpotent-compression-and-three-parameter-mean-model.md)；
- [加权原节点与全三根两参数恢复](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-half-weighted-node-sextic-and-two-parameter-original-model.md)；
- [三个外围零边整排](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-half-entire-peripheral-zero-edge-exclusion-and-quadratic-coefficient-unit.md)；
- [六个纯参数原节点条件](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-half-six-pure-parameter-original-node-and-zero-moment-model.md)；
- [已刊恢复符号更正](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-half-rho-zero-recovery-sign-correction.md)。

原权为 $(\sigma_1/2,\sigma_2/2,\sigma_3/2,1/2)$，
$\sum\sigma_i=1$；零点邻全部四活动点，所有 $U_i,U_D,m=\tau U$
均非零。所有既有物理支持保留，未知 $G_{iD}$ 不反演。

固定新比值为

$$
d_\chi=1-4\chi,\quad H_\chi=1+\Theta\chi(1-\chi),\quad
\epsilon=\Theta\chi,\quad L=\Theta(1-\chi),
$$

$$
n=1+L,\quad z=\Theta d_\chi,\quad
k=z(1+\epsilon),\quad
c=\Theta^2d_\chi H_\chi/8,\quad
q=(k+n^2-1)/4 .
\tag{2}
$$

$c,z,\Theta,\chi,d_\chi,H_\chi$ 都是已刊原单位像。
正确的三条恢复系数是

$$
r_2=\epsilon,\qquad r_1=(L-n\epsilon)/2,\qquad
r_0=[-L^2+(k+L)\epsilon]/4.
\tag{3}
$$

本源不使用被更正的正号表达式，不恢复任何旧源码。

## 3. 完整四维域及不可约性纸证

真四次 $F_4$ 在 (1) 商中满足普通关系

$$
4F_4=Q_\Theta+A_\chi E,
$$

$$
Q_\Theta=(74\chi-21)\Theta^2
 +24(6\chi+1)\Theta+24(9-4\chi).
\tag{4}
$$

源码只作一次准确普通除法得到 $E$ 并乘回，不把 (4) 当
无来源的新参数约束。

先取 $K_2=\mathbb Q[\chi]/(\chi^2-\chi+1/2)$；
其判别式为 $-1$，故为域。记 $H=74\chi-21$，则

$$
H(53-74\chi)+5476(\chi^2-\chi+1/2)=1625.
\tag{5}
$$

所以二次 $\Theta$ 头在整个 $K_2$ 中是单位。

$Q_\Theta$ 在 $K_2[\Theta]$ 也不可约。一个完整纸面证据是取
$17$ 的素点 $\bar\chi=7$。原 $\chi$ 二次在此为简单根，
$H$ 的像为 $4$，故其首一化系数在对应 DVR 上整。
原二次在剩余域为

$$
4\Theta^2+12\Theta+3
$$

，判别式为 $11$。模 $17$ 的平方集合为
$\{0,1,2,4,8,9,13,15,16\}$，其中不含 $11$。
若该首一二次在 $K_2$ 中有根，根在此 DVR 中整，约化便给
剩余根，矛盾。因此

$$
K_4=K_2[\Theta]/(Q_\Theta)
\tag{6}
$$

是整个四维 QQ 域。这里模素数仅证明一个固定 QQ 二次的
不可约性，不用来把模原图空性提升到特征零；源码也不执行
额外模试验。

所有 $\chi$、$\Theta$ 共轭嵌入同时保留。本源只用基
$(1,\chi,\Theta,\chi\Theta)$，不指定哪一个根。

## 4. 真 P、N 的完整有限构造

取 $f_3(X)=X^3-nX^2+qX-c$，全部普通短除保商。
记 $\langle f\rangle$ 为模 $f_3$ 余式的常数系数；
它是同三根原 $\sigma$，不是矩阵迹或抽样。

源码用对称核

$$
g(X,Y)=4c-2q(X+Y)+L(X^2+Y^2)
 +2(n+1)XY-2XY(X+Y)
$$

及 $R(Y)=r_0+r_1Y+\epsilon Y^2$。完整普通身份

$$
g(X,Y)=(X-Y)^2(2X+2Y-n-1)-2f_3(X)-2f_3(Y)
\tag{7}
$$

同时给真实对角零和全部外围边。按 $s_G=2\varphi/c$，
原 $i$ 行是 $s_G(g(w_i,Y),R(w_i))$，
原 $D$ 行是 $s_G(R(Y),0)$。

$\mathcal B,h,\bar F$ 及完整 $\bar P,\bar N$ 直接采用六式稿
(12)–(16)，包括全部 $\tau(XDX)$ 项：

$$
\mathcal Bx=\tfrac12\langle g(X,Y)x(Y)\rangle_Y,\quad
h=2c-qY+LY^2/2,\quad \bar F=c/2+r_0/4.
$$

源码在普通 $\mathbb Q[X,Y,\Theta,\chi]$ 中形成
$P_{\rm raw}(X),N_{\rm raw}(X),p_D,n_D,t_N$；
每次迹短除均返回普通商与余式，没有先在四维域中重定义真原值。

令 $P_{\rm raw}=f_3Q_P+\mathsf P$，
$N_{\rm raw}=f_3Q_N+\mathsf N$。其真正外围同点条件为

$$
2\mathsf N^3-t_N\mathsf P^2
=f_3Q_A+(A_0+A_1X+A_2X^2).
\tag{8}
$$

未短除的完整原值与 (8) 的 ordinary 差商是

$$
Q_A+2Q_N(N_{\rm raw}^2+N_{\rm raw}\mathsf N+\mathsf N^2)
-t_NQ_P(P_{\rm raw}+\mathsf P).
\tag{9}
$$

源码直接乘回 (7)、两个原 $P/N$ 短除与 (8)。
(9) 是固定的差平方/立方乘法 DAG；不冒称额外展开了所有
物理有序根变量的巨大终端乘子。所有原根的恢复仍由原
Vandermonde 的完整 Lagrange 公式给出。

## 5. 固定执行顺序及允许结果

唯一顺序为：

1. 从 (2)(3) 和真实核构造完整原 $P,N,D$ 值及加权 $t_N$；
   保全部原短除商。
2. 一次形成真 D-node 四次、(4) 的普通系数及
   $A_D=2n_D^3-t_Np_D^2$，核其原正倍数返回。
3. **先完整形成三个** (8) 的系数 $A_0,A_1,A_2$，
   再将三个都送入整个 $K_4$。不得只形成一个以后按结果换目标。
4. 三个像全零：输出整个 $K_4$ 保留，结束。
5. 否则只取既定索引顺序第一个非零值，建立其完整四阶乘法
   矩阵。QQ Gaussian 仅作这个固定矩阵逆，全部四坐标乘回，
   再按两原二次 ordinary 短除返回 (10)(11)。

不做三次因式、root selection、generic gcd、结果后选 pair、
追加目标、预算增长、排序重启或续算未返尾。

## 6. 整个域的普通返回及原单位目标

对选中的 $A_i$，源码须实际得到

$$
1=V_iA_i+V_QQ_\Theta+V_\chi A_\chi
\quad\text{in }\mathbb Q[\Theta,\chi].
\tag{10}
$$

它先由整四维矩阵的四个坐标回返，再用准确普通二次除法，
保全部余商。首一化 $Q_\Theta$ 的桥由 (5) 明确送回原
$Q_\Theta$ 和 $A_\chi$，不是只报告模域等式。

真 D-node 已刊普通恒等式为

$$
c^3\Theta^{10}\chi^2F_4=2^{17}A_D .
$$

将 (4) 代 (10)，源码实际乘回 literal 目标

$$
\boxed{\ 
c^3\Theta^{10}\chi^2
=c^3\Theta^{10}\chi^2V_iA_i
 +2^{19}V_Q A_D
 +c^3\Theta^{10}\chi^2(V_\chi-V_QE)A_\chi .
\ }
\tag{11}
$$

左边是原已付单位的真正正乘积，绝非某个模域代表。
所有计算出的标量乘子仅含非零有理常数分母。

$A_i,A_D$ 回完整原条件的必要来源为六式稿 (28)：
对各真实节点，

$$
\begin{aligned}
2n_i^3-t_Np_i^2
={}&2h_i(n_i^2-\lambda_Gu_i^2n_i+\lambda_G^2u_i^4)\\
&+2\lambda_G^3c_i(p_i-u_i^3)
 -(t_N+2\lambda_G^3)p_i^2,
\end{aligned}
$$

$$
s_G^3(t_N+2\lambda_G^3)=\tau H-mE_w,\qquad m=\tau U .
\tag{12}
$$

外围三系数通过同三根 Vandermonde 普通恢复；所有分母为
旧根差和旧尺度。完整 mean/$j$ 的差商由原恢复和 weighted
trace 给出。故 (11) 加这些已显示的 ordinary 标签给

$$
1\in I_{\rm original}+(A_\chi)
$$

，仅在本条件图及原旧单位范围成立。该最后合成是明确有限的
普通原来源；机器直接回返的是 (11)，不伪称已打印全物理根
变量中的展开乘子。

若运行不返回 (11)，不得从非零 profile、尚未完成的 Gaussian、
部分列或剩余域进度宣称本支已闭。

## 7. 参数、资源和一次执行边界

唯一建议运行资源：

- CPython 3.12，python-flint 0.9.0；
- source 从首时钟固定 30 秒，地址空间 256 MiB；
- 外层固定 35 秒，只执行一次；
- PYTHONPATH 由 root 指向实际已装 flint 的目录，不将路径
  当作数学来源或请求联网安装依赖。

源从最早时钟安装真实 SIGALRM 和 RLIMIT_AS；
无嵌套执行、旧数学文件导入、系数缓存、预试或计时重置。
源码、输入只保存文本；公开登记保源码/参数/实际 run 或
native UTC/小 metadata/hash，不提交可再生完整系数 stdout。

若超时、资源失败、断言、其它异常或全部三像零，则按唯一
actual 登记准确已返范围并冻结全部未返目标；不修后重跑，
不换素数、目标、方法或预算续算。

## 8. 结论权限

只有完整 (11) 返回，才能宣布当前唯一单点半权原图的整
$A_\chi=0$ 商为零，并由此支付该分支中的 $A_\chi$。
这时真 D-node 四次头才能在整个当前原图中成为单位。
不把条件域中的逆提前外推到一般两参数环。

无论返回为何，本文不预报整个唯一单点半权图空性，
不把原三次根模型代替完整物理十一 $H$、最高系数及 rank，
也不恢复任何旧失败或冻结计算。
