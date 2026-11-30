# R150：唯一 2+2 半权图的奇异直线、真 N 两截点与原简单极根的三阶接触

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29 UTC。  
性质：完整纯证明；没有数学程序执行。只对原完整 H/P 恒等式及实际物理曲线取 jet，不对自由 Gram 参数任意求偏导。

## 1. 原坐标与真实物理来源

在[唯一 2+2 半权一般图的完整原模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-general-weighted-trace-and-reciprocal-quadratic-model.md)中，仍取

$$
a+b=c+d_{\rm wt}=\frac12,\quad A=ab,\quad B=cd_{\rm wt},
\quad h=b-a,\quad k=d_{\rm wt}-c.
$$

$\widehat G=G/g$，$g=(\alpha-\beta)/2$，
$t=(\alpha+\beta)/(\alpha-\beta)$。$g,A,B,t$ 都是原单位。
内部两边为 $(t+1)/A$ 与 $(t-1)/B$；cross 块仍完整保留。

令

$$
{\bf1}=(1,1,1,1),\quad q=(1,1,-1,-1),
$$

$$
e_A=(b,-a,0,0),\qquad e_B=(0,0,d_{\rm wt},-c).
\tag{1}
$$

在原迹 $\tau=(a,b,c,d_{\rm wt})$ 下，这四向量正交且

$$
\tau{\bf1}^2=\tau q^2=1,\qquad
\tau e_A^2=A/2,\qquad \tau e_B^2=B/2.
\tag{2}
$$

所以它们是真正已付单位的坐标变换。写

$$
Z=\lambda{\bf1}+\mu q+\xi e_A+\upsilon e_B.
\tag{3}
$$

其反向坐标为
$\lambda=\tau Z$、$\mu=\tau(qZ)$、
$\xi=2\tau(e_AZ)/A$、$\upsilon=2\tau(e_BZ)/B$。

完整原型取

$$
\widehat P(Z)=\frac{\tau Z^3}{2}
-\frac32\tau Z\,\tau Z^2+(\tau Z)^3,
$$

$$
\widehat N(Z)=
\frac{\tau[(\widehat{\boldsymbol d}-f)Z^2]}2
-\tau Z\,\tau(\widehat{\boldsymbol d}Z)
+f(\tau Z)^2+\frac{\tau(Z\widehat DZ)}4,
\tag{4}
$$

其中 $\widehat D=\widehat G\operatorname{diag}(a_i)$、
$\widehat{\boldsymbol d}=\widehat D{\bf1}$、
$f=\tau\widehat{\boldsymbol d}/2$。

原实际物理曲线记为 $(\Gamma(s),R(s))$，与 (3) 作同一个单位坐标变换。原完整最高三次式和完整 H 二次式给

$$
\widehat P(\Gamma(s))+R(s)^3=0,\qquad
\widehat N(\Gamma(s))+M R(s)^2=0,
\qquad M=m/g.
\tag{5}
$$

这里 (5) 指原全部系数条件，不是只检验五个节点的值。下文在实际物理参数的局部坐标上取 (5) 的系数；没有把自由参数偏导附加为原条件。

## 2. 完整三次式与两截点的普通计算

两块第三矩是 $\tau e_A^3=Ah/2$、
$\tau e_B^3=Bk/2$。因此由 (4) 直接得到

$$
\boxed{
\widehat P(Z)=
\frac{3\mu}{4}(A\xi^2-B\upsilon^2)
+\frac14(Ah\xi^3+Bk\upsilon^3).
}
\tag{6}
$$

$\lambda$ 完全消去，这是原三次式的共同平移不变性。

定义 $B_N$ 为 $\widehat N$ 的对称极化，约定
$B_N(Z,Z)=\widehat N(Z)$。直接极化 (4) 给

$$
\widehat N({\bf1})=0,\qquad
B_N({\bf1},Z)=\frac14\tau[(\widehat{\boldsymbol d}-2f{\bf1})Z].
\tag{7}
$$

令完整 cross 的常数系数为 $\mathcal P$。不需要先施 mean，就有

$$
f=2t+\mathcal P/4,\qquad
\tau(q\widehat Dq)=4t-\mathcal P/2,
$$

$$
\tau[(\widehat{\boldsymbol d}-2f{\bf1})q]=4.
\tag{8}
$$

确实两块内部加权度数分别为 $4(t+1)$、
$4(t-1)$，两块 cross 平均同为 $\mathcal P/2$；
故 (8) 不漏任一零 cross 边。

由 $\tau q=0,q^2={\bf1}$，(4)、(7)–(8) 遂给

$$
\widehat N(q)=2t,\qquad B_N({\bf1},q)=1,
$$

$$
\boxed{
\widehat N(\lambda{\bf1}+\mu q)=2\mu(\lambda+t\mu).
}
\tag{9}
$$

这些均为真实原二次型的普通身份，不是只在某个抽象中心三次上定义的新二次式。

在射影坐标 $[Z:R]$ 中，直线

$$
\mathscr L=\{[\,\lambda{\bf1}+\mu q:0\,]\}
$$

位于 $\widehat P(Z)+R^3=0$ 的几何奇异集合中。我们只使用这条原直线；不把整个梯度理想约化为直线理想。

完整二次式在 $\mathscr L$ 上由 (9) 恰有两个互异约化截点

$$
p=[{\bf1}:0],\qquad
p_t=[q-t{\bf1}:0].
\tag{10}
$$

这是整个相对射影直线上的准确二次除子：
$2\mu(\lambda+t\mu)$。两一次因子在射影两图上互素，所以没有把重截点或未知根暗删。由于 $t$ 已是原单位，$[q:0]$ 本身不在二次式上。

## 3. 非平移截点 p_t 附近的精确原模型

在 $p_t$ 的 $\mu=1$ 图上，写

$$
Z=\lambda{\bf1}+q+\xi e_A+\upsilon e_B.
$$

置

$$
u=B_N({\bf1},e_A),\qquad v=B_N({\bf1},e_B).
$$

则二次式对 $\lambda$ 的准确一次头为

$$
2(1+u\xi+v\upsilon),
$$

而其余部分为
$\widehat N(q+\xi e_A+\upsilon e_B)+MR^2$。
这个头在 $p_t$ 取值 2，故在该点的原局部环中为单位；没有要求 $u$ 或 $v$ 非零。完整二次式以普通一次差商消去 $\lambda$：

$$
\lambda=
-\frac{\widehat N(q+\xi e_A+\upsilon e_B)+MR^2}
       {2(1+u\xi+v\upsilon)}.
\tag{11}
$$

(6) 不含 $\lambda$，所以两完整最高式在这个局部图中的精确剩余方程是

$$
\boxed{
\frac34(A\xi^2-B\upsilon^2)
+\frac14(Ah\xi^3+Bk\upsilon^3)+R^3=0.
}
\tag{12}
$$

(11)–(12) 是普通原式消元的双向局部模型，非仅切锥必要式。

在保持已付单位的二次 étale 扩张中取 $s_0^2=B/A$。
再在局部环中使用在原点值为 1 的两个 étale 平方根，令

$$
X_1=\xi\sqrt{1+h\xi/3},\qquad
Y_1=\upsilon\sqrt{1-k\upsilon/3}.
$$

这两个变化的线性头是 1，保留全部局部厚度。于是 (12) 精确变成

$$
\frac{3A}{4}(X_1-s_0Y_1)(X_1+s_0Y_1)+R^3=0.
\tag{13}
$$

(13) 只说明明确的局部方程；没有把平方根选择外推全权环，也没有删去原 H/P 的其他物理约束。

## 4. 真简单 R 根的两条原 jet

现在仅对一个实际物理点作条件断言：该点的射影像是 $p_t$，且原 $R$ 在此有简单零。选实际物理局部参数 $s$，并在 $\mu=1$ 图中写

$$
\xi=\xi_1s+\xi_2s^2+\cdots,\quad
\upsilon=\upsilon_1s+\upsilon_2s^2+\cdots,\quad
R=R_1s+R_2s^2+\cdots,
\qquad R_1\in R^\times.
\tag{14}
$$

系数采用普通幂级数系数，不含阶乘。把这些真实原曲线系数代入 (12)，二、三阶项准确为

$$
E_2=A\xi_1^2-B\upsilon_1^2=0,
\tag{15}
$$

$$
E_3=
\frac32(A\xi_1\xi_2-B\upsilon_1\upsilon_2)
+\frac14(Ah\xi_1^3+Bk\upsilon_1^3)+R_1^3=0.
\tag{16}
$$

$E_2$ 是完整原最高式的二阶系数乘 $4/3$；$E_3$ 是其三阶系数本身。若从未规范的物理曲线开始，除以局部 $\mu(s)^3$ 是单位变换，其前三个普通系数由有限幂差回原；因此 (15)–(16) 不是任意方向的附加偏导。

令

$$
\mathcal U=\frac32A\xi_2+\frac14Ah\xi_1^2,\qquad
\mathcal V=\frac32B\upsilon_2-\frac14Bk\upsilon_1^2,\qquad
R_*=R_1^3.
$$

则 $E_3=R_*+\xi_1\mathcal U-\upsilon_1\mathcal V$。平方并用 (15)，给两条完整普通身份

$$
\begin{aligned}
R_*^2={}&
\xi_1\left[
\frac AB\xi_1\mathcal V^2
-2R_*\mathcal U-\xi_1\mathcal U^2\right]
-\frac{\mathcal V^2}{B}E_2\\
&+(2R_*+2\xi_1\mathcal U-E_3)E_3 ,
\end{aligned}
\tag{17}
$$

$$
\begin{aligned}
R_*^2={}&
\upsilon_1\left[
2R_*\mathcal V+\frac BA\upsilon_1\mathcal U^2
-\upsilon_1\mathcal V^2\right]
+\frac{\mathcal U^2}{A}E_2\\
&+(2R_*-2\upsilon_1\mathcal V-E_3)E_3 .
\end{aligned}
\tag{18}
$$

由于 $R_1,A,B$ 已付，(17)–(18) 在整个原 jet 商中分别支付
$\xi_1,\upsilon_1$。这保非约化参数厚度；不是只说两个一阶系数在几何点非零。

## 5. 两个切向分支的精确 CRT 与曲率单位

在同一个 $s_0^2=B/A$ 的 étale 扩张内，

$$
E_2=A(\xi_1-s_0\upsilon_1)(\xi_1+s_0\upsilon_1).
\tag{19}
$$

两个一次因子之和为 $2\xi_1$，由 (17) 为单位。所以 (19) 给原 jet 商的准确两因子 CRT，包含全部厚度。这里没有挑一个根后丢另一个切向。

在第一分支 $\xi_1=s_0\upsilon_1$，定义带完整三次曲率修正的二阶量

$$
J_2=
\xi_2-s_0\upsilon_2+
\frac{\xi_1^2}{6}\left(h+\frac{k}{s_0}\right).
\tag{20}
$$

未取该一次商时，准确误差为

$$
\begin{aligned}
E_3-\frac32A\xi_1J_2-R_*={}&
(\xi_1-s_0\upsilon_1)
\left[
\frac32As_0\upsilon_2
-\frac{Ak}{4s_0}
(\xi_1^2+s_0\xi_1\upsilon_1+s_0^2\upsilon_1^2)
\right].
\end{aligned}
\tag{21}
$$

因此在此原分支上

$$
\frac32A\xi_1J_2=-R_1^3.
\tag{22}
$$

故 $J_2$ 也是原 jet 单位，且 (21)–(22) 明确给其普通证书。
另一分支用 $s_0\mapsto-s_0$，全部同样成立。

在 (13) 的准确局部坐标中，
$X_1-s_0Y_1$ 的二阶系数恰为 (20)，而
$X_1+s_0Y_1$ 的一阶系数为 $2\xi_1$。
于是实际简单 $R$ 根处的两接触阶恰为

$$
(2,1)\quad\text{或}\quad(1,2).
\tag{23}
$$

若只保未经曲率修正的 $\xi-s_0\upsilon$，不能从 (23) 自动声称它恰二阶；(20) 中两项原三次贡献必须保留。

## 6. 平移截点 p 的例外不能删除

$p=[{\bf1}:0]$ 是 (10) 的另一个真实截点，不能只研究 $p_t$。
在 $\lambda=1$ 图上，取同一实际物理曲线的简单 $R$ 根，写
$\mu,\xi,\upsilon,R$ 从一阶起。

由 (7)，完整 H 式的一阶系数为

$$
\mu_1=-u\xi_1-v\upsilon_1.
\tag{24}
$$

若把完整度数写成

$$
\widehat{\boldsymbol d}-2f{\bf1}
=4q+\Xi_Ae_A+\Xi_Be_B,
$$

则

$$
u=A\Xi_A/8,\qquad v=B\Xi_B/8.
$$

这里 $\Xi_A,\Xi_B$ 是完整原度数系数，均未要求为单位。

完整最高 P 式三阶系数为

$$
\frac34\mu_1(A\xi_1^2-B\upsilon_1^2)
+\frac14(Ah\xi_1^3+Bk\upsilon_1^3)+R_1^3=0.
\tag{25}
$$

(24)–(25) 说明 $(\xi_1,\upsilon_1)$ 生成单位理想：$R_1^3$ 普通属于该理想。故此真实物理分支在活动坐标的投影不能分歧为零一阶方向。

这个结论不支付每一个 $\xi_1,\upsilon_1$；也不把 $p$ 的局部方程误同于 $p_t$ 的 (12)。若两一阶方向同时为零，则 (24) 还给 $\mu_1=0$，原 $P$ 至少六阶，而 $R^3$ 恰三阶，直接矛盾。普通理想论证 (25) 保留了比此几何说法更完整的厚度。

## 7. 有限点、无穷远与范围

所有 jet 都取自同一个原物理参数曲线。有限点使用其局部参数；无穷远改用倒数局部参数并使用原齐次 polars 的正确平凡化。只要声明的 $R_1$ 是单位，上述公式由齐次次数 2、3 的单位缩放原样运输，没有排除无穷远。

本篇没有假设全部 $R$ 根简单。原孤立零点的双根、其他重根、实际五坐标映射的基点，以及不落在 $\mathscr L$ 的点都保留在其原范围；对它们不能套 (14) 的 $R_1$ 单位。本篇也没有从节点值零推出完整 (5)。

新增实质条件为：原奇异直线与真 H 二次式有两个准确截点；在非平移截点处，完整原式给 (12)，实际简单极根的两个一阶方向和曲率量均有 (17)–(22) 的普通单位证书；在平移截点处仍保 (24)–(25) 的不同必要条件。没有程序执行或任何泛型消元，也没有据此声称完整唯一 2+2 图已排空。
