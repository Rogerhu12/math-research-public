> **已撤回的历史正文，仅作源与回执对照；原系统结论以更正为准。**

# W/b0 的 f=0、Bv=0 整个 1009 剩余图：μ 参数首一 ξ³、十四整域与完整原式排除

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**结论：当前 W/b0 原图中，f=0 与 Bv=0 的整个特征 1009 剩余图为空。**
这里

$$
B_v=\ell(3-2\lambda)+2T+2m\sigma,\qquad
\mu=2\lambda-3,\qquad \kappa=\frac{uQ\ell}{A_*},\qquad T=\kappa\mu.
\tag{1}
$$

本结论来自唯一首次实际返回：新 μ 参数、整条首一 ξ³、五个真实原行的完整十五列、一个实际纯 μ 覆盖，以及该覆盖全部十四个整不可约域的普通原式证书。五个域的矩阵秩为 2；它们由旧单位乘积的三次幂实际返回排除，并未被误报为满秩。唯一四重因子的厚度亦完整恢复。

结论只支付 f=0 原剩余支中的 Bv 非零；在已有全部规范坐标整性下，它给该支 Bv 的 1009 单位性。不支付整个 W 的 μ、J、f、A1 或 G36，也不把这里的模原理想排除外推成 QQ 全图空性。

## 1. 原图范围及新参数的反向覆盖

沿用以下已刊原来源：

- [Bv0 的 J 单位、原四式与完整 NV 首一 μ²接口](R150-appendix-unit211-W-b0-Bv-zero-J-unit-and-f-zero-full-NV-monic-mu-two.md)；
- [Bv0 的 μ、Y 与 singleton shift 单位](R150-appendix-unit211-W-b0-Bv-zero-explicit-mu-and-singleton-shift-units.md)；
- [μ 参数首一 ξ³与完整原 NV 接口](R150-appendix-unit211-W-b0-Bv-zero-mu-parameter-monic-xi-cubic-and-original-NV-interface.md)。

这些来源给的是当前附加 Bv0 原理想上的单位与双向参数化，不是从次数或模数值点猜测出的开图。特别，令

$$
\xi=\frac{A_*}{uQ}-2=\frac{\ell}{\kappa}-2,\qquad
c_J=2-\xi,\qquad
B_\mu=2\mu^2+7\mu+7,\qquad Y_\mu=2\mu+3,
$$

$$
n=\mu^3-9\mu-14,\qquad C_\kappa=n-\xi B_\mu.
$$

原 Bv0 关系及已经保留的二、三矩给出

$$
F_3=2\kappa\mu^3-C_\kappa=0,\qquad
R_H=c_JB_\mu-\frac{2\kappa}{u}\mu Y_\mu=0.
\tag{2}
$$

μ、Bμ、Yμ、cJ 均已在此图支付。因此每个原点必落入

$$
\boxed{
\kappa=\frac{C_\kappa}{2\mu^3},\qquad
u=\frac{C_\kappa Y_\mu}{\mu^2c_JB_\mu},\qquad
\ell=\kappa(\xi+2).
}
\tag{3}
$$

Bv0 又给

$$
\sigma=\frac{\kappa\xi\mu}{2m}.
\tag{4}
$$

这一步没有选取二矩平方根；同一个 σ 一直保留到完整 NV 和原均值中。

记

$$
e=u-1,\quad s=2u-1,\quad
B_w=s-\xi,\quad C_w=u\xi-s,\quad N_w=(2-\xi)B_w+C_w.
$$

原权图的逆为

$$
k=\frac{2B_w}{C_w},\qquad Q=ek,\qquad V_b=uk+2.
\tag{5}
$$

其分母由完整原双向等式

$$
B_w=\frac{Q(2u-1)}{V_b},\qquad
C_w=\frac{2e(2u-1)}{V_b}
$$

支付。ξ、ξ+2、u−ξ、Nw 也只是原图旧单位的明确商：

$$
\xi=\frac{2m\sigma}{\kappa\mu},\qquad
\xi+2=\frac{\ell}{\kappa},\qquad
u-\xi=\frac{mB_w}{u\xi},\qquad N_w=\frac{\ell B_w}{u}.
\tag{6}
$$

最后一个等式在下述原权关系商中使用。不存在因这次参数化而丢失的 μ=0、cJ=0 或 Bw/Cw=0 原点；它们各自已有当前图的普通原单位来源。反之，未在旧单位清单中的新纯 μ 零面全部进入整域阶段。

## 2. W3 是必须保留的普通原关系

定义

$$
\mathcal W=(\ell/u-2+\xi)B_w-C_w.
$$

完整新三次是

$$
\begin{aligned}
W_3={}&2Y_\mu C_\kappa[(\xi+2)B_\mu-\mu Y_\mu]\\
&-\mu^2(\xi+1)(4-\xi^2)B_\mu^2
-2\mu^3B_\mu Y_\mu(\xi^2-\xi-1).
\end{aligned}
\tag{7}
$$

唯一首次实际返回了

$$
W_3=2\mu^3B_\mu Y_\mu\mathcal W,\qquad
[\xi^3]W_3=\mu^2B_\mu^2.
\tag{8}
$$

W3 的双次数为 (6,3)、总次数 9、24 项。于是

$$
q_\xi=W_3/(\mu^2B_\mu^2)
$$

在

$$
R_0=\mathbb F_{1009}[\mu,\mu^{-1},B_\mu^{-1},Y_\mu^{-1}]
$$

上首一三次，R0[ξ]/(qξ) 真正以 1、ξ、ξ² 为自由基。所有 ξ 重根、非约化分量和头零边界都保留。

关键是，裸有理参数式并不满足所有原权恒等式。例如

$$
\frac{J}{uQ}-c_J=\frac{\mathcal W}{B_w},\qquad
\frac{A_*}{uQ}-(\xi+2)=-\frac{\mathcal W}{B_w}.
\tag{9}
$$

故 κA*=uQell 以及原 W 权式必须带 W3 乘子返回。源码先完整约消每个实际误差的候选乘子，再检查其所有分母只含旧单位；未付 W3 因子不能成为分母。三次普通误差乘子、五行全部原桥和此后每次 qξ 短除的商，最终都保留在原式证书中。

## 3. 同一点的七原值和五个新行

完整权量是

$$
\delta=1-Q,\quad m=u-\ell,\quad M=\delta\ell^2-m^2,\quad bc=M/(4\delta),
$$

$$
V_2=2u-\ell Q,\quad T_0=V_2-2u^2,\quad
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,
$$

$$
\Phi=T_0+4u-4+Q,\quad
P_{02}=(2-3u)V_2-Qu+2u^3,\quad \theta=u-\ell Q.
$$

令 λ=(μ+3)/2、T=κμ。f=0 的准确原恢复为

$$
S=\frac{(1-u)T_0-\lambda P_{02}}Q,\quad
H_0=T_0-2\kappa Q,\quad
L_0=P_{02}\ell+\kappa[2(1-u)T_0-3P_{02}],
$$

$$
t=-\frac{H_0S+L_0}{bc\Phi},\quad V=S+bct,\quad W_1=T_0/2,
$$

$$
x=\frac{\theta V-mW_1}{M},\quad
y=\frac{\ell W_1-uV}{M},\quad A_1=-2S.
\tag{10}
$$

源码从 ρ²=δ 的整二次代数、真实四行 Gram 和真实 dual 乘法重建 E1、EB 的偶奇部及完整 N4。特别保留第一个 jet 的两项 v0w1+v1w0，以及 N4 中两个 F2 项；没有承继错误 compact 平方。

记

$$
A=2\lambda^2-2\lambda+1,\quad
B=4\lambda^3-6\lambda^2+3\lambda-1,\quad
D=\ell A-T^2,\quad K_3=\ell^2B-3\ell TA+2T^3.
$$

七原式的固定顺序是

$$
(F_0,\ldots,F_6)=(q_2,E_2,H,NV,E_1,E_{B,e},E_{B,o}),
\tag{11}
$$

其中

$$
E_2=(M\sigma^2-D)/\ell,\qquad H=K_3-2mD\sigma,
$$

$$
NV=N_4(1,\lambda-1-T,\,
1+(T+m\sigma)/\ell-\rho\sigma,\,
1+(T+m\sigma)/\ell+\rho\sigma),
$$

$$
C_*=A_*m^2+J\delta\ell^2,
$$

$$
q_2=\frac2\ell\left[
M\ell^2Q(3-4\lambda)+MA_*T^2
+2MuQ(3-2\lambda)\ell T+DC_*
\right].
\tag{12}
$$

H 在新参数中已经由完整 F3 解出并实际恒零；仍保留它作为原标签，不能把这一事实误说成独立新检验。

五个新行固定为

$$
(E_*,\widehat N,E_1,E_{B,e},E_{B,o}),
$$

$$
E_*=\kappa^2\mu^2(4m^2+M\xi^2)-4m^2\ell A=4m^2\ell E_2,
$$

$$
R_v=\frac{T^2+2mT\sigma-M\sigma^2}{\ell^2},\qquad
G_v=\frac{-uT-(u^2-\ell^2Q)\sigma}{\ell},\qquad
w=\lambda-1-T,
$$

$$
NV=2(-R_vS+wG_v),\qquad \widehat N=Y_\mu S+u c_JwG_v.
\tag{13}
$$

设 QB=−q2/(uQM)−8m²E2/M。完整原运输为

$$
\widehat N=\frac{u c_J}{2}NV
+\frac{uS}{2\ell}QB-\frac{u c_JS}{\ell}E_2
\pmod{W_3}.
\tag{14}
$$

实际源为 (14) 返回了普通 W3 商项。写 Fj=Nj/Dj，五行分别同时清其值、七原乘子及 W3 乘子的真实旧单位分母，得到

$$
P_i=\sum_{j=0}^6 B_{ij}N_j+W_iW_3.
\tag{15}
$$

五次完整普通桥全部返回。后续每个乘子先回到 (15)，再把 Dj 乘回真实原 Fj；不会只停在清分母分子理想。

## 4. 泛参数真实返回与完整 C124

十五列固定为五个 Pi 各乘 1、ξ、ξ²，按这三个基幂分组。全部普通短除及三坐标返回之后，Fp1009(μ) 上的实际秩为 3，预定第一个目标 1 已返回。

原始终端完整保留七原与 W3：

$$
1=\sum_{j=0}^6 a_j(\mu,\xi)N_j+a_W(\mu,\xi)W_3.
$$

只取这些最终乘子的全部实际纯 μ 分母，连同左端一起清分母并约除共同纯 μ 内容，得到真实普通身份

$$
d(\mu)=\sum_{j=0}^6 A_jN_j+A_WW_3
=\sum_{j=0}^6(A_jD_j)F_j+A_WW_3.
\tag{16}
$$

共同内容为非零常数，d 的次数实际为 156。仅沿旧单位 μ 支持删除 26 个 gcd 层、沿 Yμ 支持删除 6 个 gcd 层，剥除总次数 32。Bμ 没有额外删除层。余下 C124 的次数为 124、124 个非零系数。

该必要覆盖的两种规范编码均在实际记录中：

- 二元指数编码 SHA256：13c69db5c6cd25995d991f09c9a6cef768a14f92549a07039068269da08c2829；
- 一元系数列表编码 SHA256：60ac2d79ff5affb741faaf1ecdb26b4e397b2343f25fbd796c570f60eb7451e0。

这里只保存次数与 SHA，不保存可重算的大系数载荷。泛参数返回发生在 4.339828613999998 秒；它本身尚不允许删除 C124=0。

## 5. 十四个整 μ 域的实际结果

C124 的完整 Fp1009 因式分解逐项乘回。七个因子为一次，其中编号 0 的一次因子重数为 4，其余六个一次因子均单重；另外七个因子的次数为 2、5、7、10、15、26、49，均单重。

每个 Kφ=Fp1009[μ]/φ 都完整保留全部嵌入。各域内仍是整条首一 ξ³，不选 ξ 根、不删 ξ 重数。每域均重建全部十五个原列，仅按事前固定顺序测试 1，然后测试 Sred³。

| 因子编号 | deg φ | 原重数 | 十五列在 Kφ 上的秩 | 实际原返回目标 |
|---:|---:|---:|---:|---|
| 0 | 1 | 4 | 2 | Sred³ |
| 1 | 1 | 1 | 2 | Sred³ |
| 2 | 1 | 1 | 3 | 1 |
| 3 | 1 | 1 | 3 | 1 |
| 4 | 1 | 1 | 2 | Sred³ |
| 5 | 1 | 1 | 3 | 1 |
| 6 | 1 | 1 | 2 | Sred³ |
| 7 | 2 | 1 | 2 | Sred³ |
| 8 | 5 | 1 | 3 | 1 |
| 9 | 7 | 1 | 3 | 1 |
| 10 | 10 | 1 | 3 | 1 |
| 11 | 15 | 1 | 3 | 1 |
| 12 | 26 | 1 | 3 | 1 |
| 13 | 49 | 1 | 3 | 1 |

无整个域被前置的“旧单位普通恒零”检查跳过：absent=[]。十四个域全部完成普通原返回：closed=[0,…,13]，retained=[]。

每个成功域先在普通 Kφ[ξ] 中返回目标，然后把全部域系数提升为次数小于 degφ 的 μ 多项式，精确保留 φ 误差：

$$
T_\phi=\sum_{j=0}^6 A_{j,\phi}N_j
+A_{W,\phi}W_3+A_\phi\phi
\quad\text{in }\mathbb F_{1009}[\mu,\xi].
\tag{17}
$$

源还逐域把所有 Dj 乘回原 Fj，返回同一个普通有理原式身份。十四次 numerator 返回、十四次普通 φ 提升、十四次实际原分母返回均已完成。不存在只返回矩阵秩而未回原值的域。

## 6. 五个秩二域为何仍整域排除

Sold 是旧已付原子分子的固定乘积。包含的权原子由完整 W 单位及 (3)–(6) 支付；D、σ、K3、λ、t 只作为正目标支持，不作新分母。原子依次与前一步余式相乘，并作首一 qξ 普通短除；每一步都保留商并实际乘回。因此

$$
S_{\rm red}\equiv S_{\rm old}\pmod{q_\xi},\qquad
S_{\rm red}^3\equiv S_{\rm old}^3\pmod{q_\xi}.
\tag{18}
$$

五个秩二域各实际返回 Sred³，合计 165 次 old-atom/短除 DAG 回返。Sold 是当前原局部化环中的单位，故 (17) 与 (18) 严格给出

$$
(I,W_3,\phi)=A_{\rm old}.
\tag{19}
$$

这里 I 由七个真实原式生成。此证明没有反演 Sold 的范数，也没有先把一个 ξ 三次分解后挑选有利根。秩为 2 的裸三元商可以非零；真正排除它的是已返回的旧单位正幂，而不是“秩等于 3”的误述。

## 7. 保留 C124 的四重厚度与全部原图

由 (16) 和仅剥旧单位可知 C124∈(I,W3)。先对实际互素因子幂作 CRT 分解。在某个 φ^a 分量中才有 φ^a=0；由 (19) 写

$$
1=i+b\phi,\qquad i\in(I,W_3).
$$

于是普通有限几何级数给

$$
1=\left(\sum_{j=0}^{a-1}(b\phi)^j\right)i+(b\phi)^a.
\tag{20}
$$

这使整个 φ^a 分量为零。特别，编号 0 的 a=4 完整保留，不把它缩成一个约化点。十四个分量合成后得到

$$
A_{\rm old}/(I,W_3)=0.
\tag{21}
$$

原参数图的反向覆盖由 (1)–(6)、原 W 关系和 (10) 保证；所有除数都是当前图已经支付的原单位。因此 (21) 排除的是整个原 W/b0/f=0/Bv=0 剩余图。不是仅 μ 参数投影的空性，也不是裸模 D 幂零提升。

若从赋值问题读取本结论：全部规范 Gram 坐标已整，假设 f 的剩余值为 0 且 Bv 的剩余值也为 0，即得到 (21) 的原剩余点，矛盾。因此 f 正阶的当前剩余支上 Bv 必为 1009 单位。该条件推论不对 f 单位的补图作任何支付。

## 8. 唯一实际执行与审计元数据

首次源为

[2026-11-29-unit211-W-b0-f-positive-Bv-zero-mu-parameter-three-by-fifteen-true-means-whole-fields-mod1009-8542.py](../notes/2026-11-29-unit211-W-b0-f-positive-Bv-zero-mu-parameter-three-by-fifteen-true-means-whole-fields-mod1009-8542.py)。

源 Git blob e207f66feecb80956918149eb05418ffc2cdbde7，27,565 B，SHA256：

2366552ac1f5cebb27f5bea724a980c90c20a08ed31c0a59c5e7c09ada050ce9。

实际刊入并读取的提交均为 2a137d55a5910b4423733e44b6fce851b9eb7649。最终[输入](../notes/2026-11-29-unit211-W-b0-f-positive-Bv-zero-mu-parameter-three-by-fifteen-true-means-whole-fields-mod1009-8542-input.md) blob 为 454e0ef24fe6ecddcf5516ffaa857b8bb763bdfc；它只修正显示公式排版，源字节与数学没有改变。

这是原生 Linux Python 唯一执行，不是 Actions 数学运行：

- UTC：2026-11-29 02:44:46.406477 至 02:44:56.460237。
- Python 3.12.14，python-flint 0.9.0。
- 外驱动实耗 10.053735940993647 秒，最大子进程 RSS 31,884 KiB。
- 源退出 0，无外层超时；既定 120 秒 / 1 GiB、外层 135 秒未改。
- 33 条数学记录，stdout 64,787 B。
- stdout SHA256：d37c6e4bb8dfcf8b92caabd080cb0dd2dc15905a81dec97b3ef018b5dcf69b72。
- stderr 0 B。全部既有记录已分段亲读，并仅用 JSON 重组原 stdout 核得同一字节数和 SHA；没有导入或重新执行数学源。

最后数学记录在 9.926820497996232 秒返回。关键累计回返为：225 个真实基倍列、425 次 ξ 普通短除、795 个 Gaussian 原坐标、45 个目标原坐标、165 个旧单位乘积 DAG、14 个完整整域普通目标及各自 φ/实际原分母返回。另有 80,772 次二元精除乘回、34,411 次 Fp 一元除法乘回、374 次 Bézout 与 6,033 次完整域逆返回。

仅保留[紧凑实际元数据](../notes/2026-11-29-unit211-W-b0-f-positive-Bv-zero-mu-parameter-three-by-fifteen-true-means-whole-fields-mod1009-8542-execution-summary.json)。全文可重算 stdout、系数或大证书 JSON 不另存入仓库。

本次已完成整个预定输入，无未返回域。后继工作应从 f=0、Bv 非零的真实原补图出发；不会重生本次十五列、十四域或旧冻结投影作为新门。
