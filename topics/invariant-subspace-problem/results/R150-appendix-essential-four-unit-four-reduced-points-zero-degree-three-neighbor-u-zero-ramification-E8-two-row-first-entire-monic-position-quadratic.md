# R150：u0 零点分歧面的完整 E8 两行首次返回——全常数代数上的首一位置二次与未排余图

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 本次得到的准确结论

在三邻、完整活动 K4、u=0 的原四约化单位活动点加孤立零点图中，进一步取真实零点分歧面 $x_1=0$。本次唯一首次运行完整返回：

1. 原固定 K 形成的两条位置方程及其普通 E8、ρ 运输；
2. 整个八维常数代数上的一个首一 ω 二次式；
3. 固定字面目标 $h_\omega^2$ 除以该二次式所得的完整非零一次余式。

因此得到新的**必要位置环境**：全八维常数代数之上的自由二元环境。没有排除该分歧面，没有消去 η 或原物理尺度，也没有得到完整 critical 商的十六维长度界。

本次全部预定阶段已经返回，没有资源未返尾。固定测试未闭与资源失败不同；不因本结果追加 h 的其它幂、η 模块或新的消元目标。

## 2. 原来源与不可省略的两行

使用已经发表的：

- [完整物理六阶 jet 与 N 平移头单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-full-physical-six-jet-and-N-translation-head-unit.md)；
- [二阶覆盖、真实分歧与完整 E8 位置](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-two-jet-cover-ramification-and-whole-E8-position-model.md)；
- [四阶最高 jet 与两行原位置模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-fourth-highest-jet-and-original-two-by-two-position-source.md)，3982 最终正文 blob 为 c50469771a6b7aa1779fc2a477a2641d0de692a1。

记原零点为 ρ、非邻活动点为 s，并取实际六阶帧

$$
\bar v(t)=((1-t)^5,(1-t)^4(\rho-st),\ldots,(\rho-st)^5)^{\mathsf T},
\qquad \bar K=\bar V^{\mathsf T}K\bar V .
\tag{1}
$$

真实归一化一次系数为 ω。设

$$
\begin{aligned}
\widetilde g_\omega(t)
={}&\bar K_{11}+(\bar K_{12}-\omega\bar K_{02})t
 +(\bar K_{13}-\omega\bar K_{03})t^2\\
&+(\bar K_{14}-\omega\bar K_{04})t^3,
\qquad h_\omega=\bar K_{14}-\omega\bar K_{04}.
\end{aligned}
\tag{2}
$$

$j=0,2$ 时，以 $a_j$ 表示 $t^j\widetilde g_\omega$ 的六个系数行，定义

$$
\mathcal M=
\begin{pmatrix}
a_0\bar K^{-1}e_4&a_0\bar K^{-1}e_5\\
a_2\bar K^{-1}e_4&a_2\bar K^{-1}e_5
\end{pmatrix}
=\begin{pmatrix}A&B\\C&D\end{pmatrix}.
\tag{3}
$$

必须保留同一个 η 的完整两行

$$
L_0=A+B\eta,\qquad L_2=C+D\eta.
\tag{4}
$$

它们给普通必要式

$$
\Delta=AD-BC=D L_0-B L_2.
\tag{5}
$$

这里 η 可以为零。前稿已经给出 $H_4L_j$ 回原 P/H 低阶系数、原 $x_1$、实际 D 行误差的普通身份；此次未把任意参数偏导添作原条件。

尤其尚未取分歧商时，中间行的准确误差是

$$
a_1=\bar K_{1,\bullet}-\omega\bar K_{0,\bullet}
       -\epsilon_D e_5^{\mathsf T},
\qquad \epsilon_D=\bar K_{15}-\omega\bar K_{05}.
\tag{6}
$$

实际源完整保留此项。三个活动支撑点及 D 的单重性给 $h_\omega$ 在命名原图上的单位来源；程序没有把它的未知范数反演。

## 3. 整 E8 与 ordinary 运输

完整常数多项式为

$$
\begin{aligned}
E_8(s)={}&5s^8+50s^7+153s^6-936s^5-2888s^4\\
&+15936s^3-3392s^2-25472s+9600,
\qquad E=E_8/5,
\end{aligned}
\tag{7}
$$

并令 $K_8=\mathbb Q[s]/(E)$。前稿已经证明 E 为 squarefree；此次始终保留整个 K8，不选一个代数根或一个不可约因子。

写

$$
\begin{gathered}
a=s+1,\quad b=-3s^2-3s-5,\quad
c=s^3-3s^2+22s,\quad d=s^3-5s^2,\\
L=2(b^2-3ac),\quad N=9ad-bc,\quad R_\rho=L\rho-N.
\end{gathered}
\tag{8}
$$

L 与 s−ρ 的普通逆均来自已刊原位置身份。对每个实际有理项 $X=n_X/d_X$ 与其 K8 代表 $X_0(s,\omega)$，本次实际返回

$$
L^{m_X}(n_X-d_XX_0)=R_\rho Q_{XR}+E Q_{XE}.
\tag{9}
$$

全部实际 $d_X$ 都按原支撑差付款；没有只在有限代数中比较零而丢掉原余商。本次对 A、B、C、D、Δ、h、字面 h² 与1，共形成八条(9)，对应 ρ 幂依次为11、12、13、14、20、6、12、0。

两个原多项式行取

$$
F_0=D_{\rm rows}L_0,\quad F_2=D_{\rm rows}L_2,\qquad
D_{\rm rows}=d_A d_B d_C d_D.
\tag{10}
$$

式(5)、(9)、(10)，再接前稿原 $H_4L_j$ 身份，给 Δ 的完整原来源。其所有实际分母只使用已付单位。

## 4. 实际唯一块与首一二次

固定程序按 Δ 的 ω²、ω、常数系数的顺序，穷尽分割整个常数代数。真实返回只有一个块：

$$
q=E,\qquad \deg_s q=8,\qquad \deg_\omega\Delta=2.
\tag{11}
$$

设 $\Delta_0(s,\omega)$ 为式(9)的整 K8 代表，$a_2(s)=[\omega^2]\Delta_0$。本次完整系数 Bézout 与互补返回证明

$$
u(s)a_2(s)+v(s)E(s)=1.
\tag{12}
$$

这是整个 K8 的单位身份，未丢任何常数分量。令

$$
\delta(s,\omega)=\operatorname{rem}_{E}\bigl(u(s)\Delta_0(s,\omega)\bigr)
=\omega^2+\delta_1(s)\omega+\delta_0(s).
\tag{13}
$$

它还保留 $\delta-u\Delta_0=E Q_\delta$ 的普通余商。式(3)、(7)–(9)、(12)、(13)是 δ 的完整可重建定义；无需刊入可再生的大系数表。

实际 δ 的规范 profile 为：

- 变量次序 $(s,\rho,\omega)$ 的次数 $(7,0,2)$；
- 总次数8、17项；
- SHA256：cb86b66c908238975136430b6db18e2c8f8cbcd21ca3a7963c86b8128dcf6508。

由单首一除法，

$$
K_8[\omega]/(\delta)
\tag{14}
$$

以 $1,\omega$ 为 K8 自由基，作为 QQ 向量空间维数16。此陈述只属于必要的 $(s,\omega)$ 位置环境。完整原图还保留(4)、η、三个活动支撑根及其尺度、权和其它全部原条件，不能从(14)推断完整 critical 商自由、长度至多16或已经为空。

δ 的重根与任意原底环幂零都未被删掉。

## 5. 固定 h² 测试的真实边界

本次只做注册的字面 $h_\omega^2$ 测试。以 h 的完整 K8 代表平方作一次首一 ω 除法，实际得到

$$
h_\omega^2=Q_h\delta+r_h
\quad\pmod E,
\qquad r_h=r_1(s)\omega+r_0(s)\ne0.
\tag{15}
$$

字面原 h² 与其代表之间仍带式(9)的普通误差。

实际余式 profile：

- 次数 $(7,0,1)$，总次数8、16项；
- SHA256：a41aec55e0cb3848556a4ad96bcc60f9674a881dce644dffd8f4188fbe9d5b5a。

故本次没有任何 closed 块，唯一 degree8 块完整 retained。未返回普通闭块证书；最终常数覆盖仍为 E，九节点全局 DAG 只是准确保存该覆盖，普通全局闭块乘积步数为0。

式(15)不证明该原分歧面存在点，也不证明其它原条件不能排除它。它只证明这次预定的两行行列式及 h² 成员测试没有给出排除。η=0、两行自身的头零、全部 ω 根和重复因子均仍保留。

## 6. 唯一真实执行与逐段返回

本次来源和运行身份：

| 项目 | 真实记录 |
|---|---|
| source Git blob | a489a55c36d0cb138cb80346a9b0e97c6d63ce30 |
| source 字节 / SHA256 | 26,846 / dd95619a6a9682a1c1228bf32780540c28d310a225e015217ea5abe62e6c4169 |
| input Git blob | 69d076392dfe4dae426497cd8e0ab2aa09c4bbfe |
| input 字节 / SHA256 | 15,265 / 63180bad86d52062584dc2e17c4df1275a95242c7afb0301c846a3f0b60cdf74 |
| published main | 697b16bf3e0d64c8383139e873b93c3ddda03841 |
| actual run / job / attempt | 46379249578 / 141714113684 / 1 |
| UTC 起止 | 2026-11-30 08:09:34.589929 → 08:09:35.856601 |
| driver / returncode / RSS | 1.2665411539999951秒 / 0 / 47,428 KiB |
| Python / python-flint | 3.12.14 / 0.9.0 |
| 固定预算 | 含导入120秒 / 1 GiB / 外层135秒 |
| stdout | 8,632字节；5条数学记录 |
| stdout SHA256 | a561468649beae8b7f2bbee703389f5aa991e5d09e5b1ef7b75cf800f373e612 |
| stderr / restart / outer timeout | 0字节 / 无 / 未触发 |

[实际 run](https://github.com/Rogerhu12/math-research-public/actions/runs/46379249578)。

完整只读日志的五条记录已重组并与真实 stdout 字节及 SHA256 对上；这只是文本核对，没有重新执行数学。

各阶段内部时钟：

| 已完整返回的阶段 | 秒 |
|---|---:|
| START | 0.035955453 |
| 全 raw 两行、110条矩阵身份、8条普通 E8/ρ 桥、7个完整常数逆 | 1.229867463 |
| 全常数次数分块及互补、CRT | 1.231113238 |
| 唯一块首一二次及固定非零余式 | 1.232845097 |
| 全部预定目标与 retained 覆盖 | 1.233068462 |

最后统计还包括13项实际原分母付款、1次首一 ω 除法、2条 CRT 恒等式；ordinary closed-block returns 为0。不是把 workflow 绿色当作排空，而是依据完整五条真实数学返回得上述必要位置结论。

## 7. 后继接口

后继可以在(14)中加入新的、完整来源的原条件，但这属于另一个数学输入。特别，真实(2,3) jet 行列式付款、线性 η/ω 单位、相同邻值的共同尺度，以及全部16个最高系数与11个 H 系数，仍须按各自普通来源保留。

此次没有执行这些后继，也没有继续3971的资源冻结尾。原 ISP、一般三邻 u0 和本命名分歧面的其余全部条件仍按各自已刊边界保持。
