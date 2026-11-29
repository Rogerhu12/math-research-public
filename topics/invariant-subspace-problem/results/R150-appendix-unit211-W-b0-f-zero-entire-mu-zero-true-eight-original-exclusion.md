# W / b0 / f0 的整 μ0：真正八原条件的唯一首次返回与全权排除

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

## 1. 结论与准确系数环

本文报告已经完成的唯一首次计算。在 $\mathbb F_{1009}$ 的正确 W/b0 权图中，令 $f=0$、$\mu=2\lambda-3=0$。完整回执的 49 个数学记录已逐条读取，stdout 的字节身份和逐条 JSON 对象也已核对；没有重跑数学源。

令 $\mathcal A_{18}$ 为第 2 节权参数的 $\mathbb F_{1009}$ 系数环，只局部化以下十八个已付纯权单位：

$$
u,e,k,Q,V_b,\delta,\ell,m,M,\Phi,k+2,k+4,Q-2,T_0,A_*,J-Q,2u-1,P_{02}.
\tag{1}
$$

在 $\mathcal A_{18}[\sigma,t]$ 中，取第 3 节明确构造的真正八原误差

$$
\mathbf F=(E_2,E_{3,c},NV,N_1,P_{\rm err},E_1,E_{B,e},E_{B,o}).
\tag{2}
$$

本次实际结果证明

$$
\boxed{1\in(\mathbf F)\subset\mathcal A_{18}[\sigma,t].}
\tag{3}
$$

终端组合没有使用 $t^{-1}$、$\sigma^{-1}$ 或 $D^{-1}$。输入曾保留物理 $t$ 的同点像作为可选正幂支撑，但实际泛域和六个整域全部选择目标 $1$，支撑指数均为零，这个可选支撑未参与排除。

因此正确 W/b0/f0 的整 $\mu=0$ 命名图在 $\mathbb F_{1009}$ 上关闭。本篇不直接声称特征零空性，不支付一般 W 上的 $\mu$，也不宣称整个 f0 或 W 图为空。旧特征零整 W 的 mu 非零已由既刊结果支付；本次模身份与原整性之间的新1009赋值分离另行处理。

## 2. 固定原权图与同点 Gram

源直接使用

$$
e=u-1,\quad Q=ek,\quad V_b=uk+2,\quad N_w=(k+2)^2-2ek,
\quad \ell=\frac{uN_w}{kV_b},
$$

$$
\delta=1-Q,\quad m=u-\ell,\quad M=\delta\ell^2-m^2=4bc\delta,\quad a=1-\ell,
$$

$$
V_2=2u-\ell Q,\quad T_0=V_2-2u^2,\quad
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,
$$

$$
P=P_{02}=(2-3u)V_2-Qu+2u^3,\qquad \Phi=T_0+4u-4+Q.
\tag{4}
$$

W/b0 的原谱线 $T=\kappa\mu$ 在本面给

$$
\lambda=\frac32,\quad T=0,\quad w=\frac12,\quad
D=\frac{5\ell}{2},\quad K_3=\frac{7\ell^2}{2}.
\tag{5}
$$

谱坐标 $T$ 与权函数 $T_0$ 不混用。固定

$$
S=\frac{(1-u)T_0-\frac32P}{Q},\quad W_1=T_0/2,\quad
V=S+bct,\quad \theta=u-\ell Q,
$$

$$
x=\frac{\theta V-mW_1}{M},\qquad
y=\frac{\ell W_1-uV}{M},\qquad A_1=-2S.
\tag{6}
$$

这是原 E0/N0 的恢复，保留自由的同一个 $t$；常数项确为 $1-u$。

在完整二次权代数 $\rho^2=\delta$ 中，令

$$
b=\frac{\ell}{2}+\frac{m\rho}{2\delta},\quad
c=\frac{\ell}{2}-\frac{m\rho}{2\delta},\quad
p=1+\rho,\quad q=1-\rho,\quad X=x+\rho y,\quad Y=x-\rho y,
$$

$$
r_B=X-ap-ct,\quad r_C=Y-aq-bt,
$$

$$
g_0=(0,0,p,q),\quad g_1=(0,A_1,r_B,r_C),\quad
g_B=(p,r_B,0,t),\quad g_C=(q,r_C,t,0).
\tag{7}
$$

乘法的 dual 槽始终是 $(vw)_1=v_0w_1+v_1w_0$；并取
$\tau(v)=av_0+v_1+bv_B+cv_C$、$DK(v)=(\tau(g_i v))_i$、$d=DK(1)$、$F_2=\tau(d)$。源直接回返 $F_2=0$、原 E0 和 $N_4(g_0)=3P$。全部原分母都对 (1) 的实际分子逐次精除并乘回。

## 3. 真正 N4、dual 均值及 P-jet

完整 N4 定义是

$$
N_4(v)=2\tau(dv^2)-F_2\tau(v^2)-4\tau(v)\tau(dv)
       +2F_2\tau(v)^2+\tau(vDKv).
\tag{8}
$$

即使当前 $F_2=0$，源也明确保留它的两个正确项。真正 dual 均值为

$$
E_1=2\tau(g_0g_1)-2\tau(dg_1)-4d_0d_1+2F_2d_1.
\tag{9}
$$

它不使用把 $g_1$ 当独立行的平方均值。两个 singleton 均值按其完整普通定义构造，$E_{B,e},E_{B,o}$ 是共轭两式的偶奇系数。

完整一次 N 误差为

$$
N_1=N_4(g_0+g_1)-N_4(g_0)-N_4(g_1)-3P.
\tag{10}
$$

原 P-jet 满足

$$
P_{\rm jet}/3=\tau(g_0^2g_1)-\tau(g_1)\tau(g_0^2)
-2u\tau(g_0g_1)+2u^2\tau(g_1),\qquad
P_{\rm err}=P_{\rm jet}-\frac32P.
$$

直接原迹返回

$$
L_P=P_{\rm err}/3=P\ell+T_0S+bc\Phi t.
\tag{11}
$$

取 $v=(1,\frac12,h_B,h_C)$，其中

$$
h_B=1+\frac{m\sigma}{\ell}-\rho\sigma,\qquad
h_C=1+\frac{m\sigma}{\ell}+\rho\sigma.
$$

$NV=N_4(v)$；另两个原矩误差是

$$
E_2=b(h_B-1)^2+c(h_C-1)^2-\frac52
=\frac{M\sigma^2-D}{\ell},
$$

$$
E_{3,c}=b(h_B-1)^3+c(h_C-1)^3-\frac72.
\tag{12}
$$

最终八标签顺序就是 (2)。中间的 $H_+$ 和 $L_P$ 均实际换回 E2/E3 和真正 P-jet，不留作未解释的新生成元。

## 4. 原 σ/t 双消元与六个同点权值

采用正号的

$$
H_+=\ell^2E_{3,c}-2m\ell\sigma E_2
=5m\ell(\sigma-\sigma_0),\qquad
\sigma_0=\frac{7\ell}{10m}.
\tag{13}
$$

这与旧记号 $K_3-2mD\sigma$ 相反。必要权式

$$
R_\mu=49M\ell-250m^2
=100m^2E_2-\frac{20mM}{\ell^2}(\sigma+\sigma_0)H_+
\tag{14}
$$

有完整的 E2/E3 原标签。

令 $U_2=u^2-\ell^2Q=M+2um$、$Z_\mu=U_2S-m\ell T_0$。完整 N4 实际返回

$$
NV=\frac{2\sigma^2}{\ell^2}(Z_\mu+2mu\,bc\,t)-\frac{M\sigma}{\ell}.
\tag{15}
$$

因此

$$
NV|_{\sigma_0}=c_0(t-t_*),\quad c_0=\frac{49bc\,u}{25m},\quad
t_*=\frac{5mM-7Z_\mu}{14bc\,u\,m},
$$

$$
d_0=\frac{7(7Z_\mu-5mM)}{50m^2},\quad
Q_v=\frac{NV-NV|_{\sigma_0}}{\sigma-\sigma_0}
=\frac{2(\sigma+\sigma_0)}{\ell^2}(Z_\mu+2mu\,bc\,t)-\frac{M}{\ell}.
\tag{16}
$$

$c_0$ 是 (1) 的单位。五式 $F=N_1,L_P,E_1,E_{B,e},E_{B,o}$ 不含 $\sigma$，对 $t$ 至多二次。取 $F^*=F(t_*)$ 和普通差商 $Q_F=(F(t)-F(t_*))/(t-t_*)$。逐条返回

$$
\boxed{F^*=F-\frac{Q_F}{c_0}NV+
\frac{Q_FQ_v}{c_0\,5m\ell}H_+.}
\tag{17}
$$

代入 (13)、(11) 就得到完整八原标签。输入的固定六值顺序是

$$
N_1^*,\ L_P^*,\ E_1^*,\ E_{B,e}^*,\ E_{B,o}^*,\ R_\mu.
\tag{18}
$$

六值共享同一个 $\sigma_0,t_*$，没有独立选取根。

## 5. 六个 seed 的实际普通返回

写 $F_j=n_j/d_j$、第 $i$ 个权值为 $W_i=N_i/c_i$。源把 (17)、(14) 的实际乘子与 $c_i$ 一同清分母，逐项返回

$$
D_iN_i=\sum_{j=1}^8A_{ij}n_j.
\tag{19}
$$

全部 $D_i$ 都由十八旧权单位支付。0.639026041 秒时六条 (19) 已全部完成。实际分子 profile 是：

| 序号 | 权值 | $(\deg_e,\deg_k)$ | 总次数 | 项数 |
|---|---|---:|---:|---:|
| 0 | $N_1^*$ | $(14,14)$ | 21 | 129 |
| 1 | $L_P^*$ | $(8,7)$ | 13 | 46 |
| 2 | $E_1^*$ | $(10,10)$ | 15 | 74 |
| 3 | $E_{B,e}^*$ | $(15,17)$ | 24 | 174 |
| 4 | $E_{B,o}^*$ | $(13,14)$ | 20 | 129 |
| 5 | $R_\mu$ | $(7,6)$ | 10 | 43 |

$D_{\rm all}=\operatorname{lcm}_iD_i$ 的实际次数为 $(10,13)$、总次数 18、96 项，规范 SHA-256：

    882aed59f069fd63ad615690ef18197c8b2570906d5aed93fa1cb369bf82a222

乘 $D_{\rm all}/D_i$ 后，六条有统一左尺度 $D_{\rm all}$ 的普通八原来源。后面的 Bézout 运输到这些已经返回的原身份，没有仅凭一个抽象余式的结果倒推原来源。

## 6. 泛域的原返回与完整新 C40

在 $\mathbb F_{1009}(e)[k]$ 中，第一条的首一分子次数是 14；加入第二条 $L_P^*$ 后，2.573204839 秒得到首一 gcd $1$，六个 seed 乘子完整返回，其余四个乘子实际为零。

源先把它们合并到全部八原，再取最终八个普通乘子的实际纯 $e$ 分母 LCM。该 LCM 次数 62、51 项，规范 SHA：

    2452b1ce6ce78fb607412d474a900a313289d0ad6442797ebc4acb5e5237a5d4

清分母后，目标和八个乘子同时约去共同因子并重新回乘。该共同因子总次数 5、13 项。实际普通返回为

$$
U(e,k)C(e)=\sum_{j=1}^8B_j(e,k,\sigma,t)n_j,
\tag{20}
$$

$U$ 只含精确剥除的旧单位。实际剥除记录只涉及 $u,e,V_b,\delta,\ell,J-Q$ 的完整 gcd 层；没有 $t_*$ 分子或几何头。$C$ 为首一 40 次、41 项，规范 SHA-256：

    5265d0d5cfb22972c86db39f753ec86908ae222a1d828870d367f084789296d4

(20) 左目标总次数 75、549 项。全部八个分子乘子和原有理误差乘子都重新返回，完成于 2.912560183 秒。所有未约消的新纯 $e$ 极点保留在 $C$ 中；泛域 gcd 为 1 本身并不等于全权空性。

## 7. C40 的六个完整因子域全部返回

唯一完整 $\mathbb F_{1009}$ 因式分解及乘回给

$$
C=\varphi_0^2\varphi_1\varphi_2\varphi_3\varphi_4\varphi_5,\qquad
(\deg\varphi_0,\ldots,\deg\varphi_5)=(1,1,3,6,9,19).
\tag{21}
$$

常数因子为 1。第一条线性因子的原重数是 2，没有删厚度。

对每个完整 $K_i=\mathbb F_{1009}[e]/(\varphi_i)$，源保留所有同 $k$ 值，按固定顺序做完整多项式 Bézout，不选单个嵌入，也不反演 $k$ 多项式。实际为：

| 域 | 次数 | 原重数 | 固定顺序的 gcd 次数 | 首次返回 1 的 seed | 普通终端秒数 |
|---|---:|---:|---|---|---:|
| 0 | 1 | 2 | $14,1,1,1,1,0$ | $R_\mu$ | 2.951755099 |
| 1 | 1 | 1 | $14,1,1,1,1,0$ | $R_\mu$ | 2.990631550 |
| 2 | 3 | 1 | $14,1,0$ | 真 $E_1^*$ | 3.054362203 |
| 3 | 6 | 1 | $14,1,0$ | 真 $E_1^*$ | 3.158540828 |
| 4 | 9 | 1 | $14,1,0$ | 真 $E_1^*$ | 3.294219675 |
| 5 | 19 | 1 | $14,1,0$ | 真 $E_1^*$ | 3.622415880 |

两个线性域都到 $R_\mu$ 才清掉最后的一次因子。其余四域需要真正 dual $E_1$，不能换用错误平方均值。

每域的原目标实际为同一个 $D_{\rm all}$。将完整 $K_i$ 系数提升为 $e$ 多项式后，余差由 $\varphi_i$ 精除并乘回，得到

$$
\boxed{D_{\rm all}=\sum_{j=1}^8\widetilde B_{ij}n_j+\varphi_i\Theta_i}
\quad\hbox{于 }\mathbb F_{1009}[e,k,\sigma,t].
\tag{22}
$$

所有原有理误差分母也再次返回。六个 $\Theta_i$ 的规范 SHA 依次为：

| 域 | $\Theta_i$ SHA-256 |
|---|---|
| 0 | 28a1b87941df6ff4d36ddcf3ef6adfd81b8e549c49182a0b451738f78cb9003d |
| 1 | f9bccafdaaf55984b7deee51b3cad019b6dc490f3f12e2f230767aac20d0da7a |
| 2 | cf64b3b7427700733e43150ce2247036ba6742585484f2578f1c2f36362fb256 |
| 3 | 095e8749936957d7604a378e29cfd89f905fe6a72a658b18483c6b27de3a96cd |
| 4 | eb10cd110e685c694bc1b8a5fd88d7897b24d074476d2646047f79cd231d497f |
| 5 | c23f10f86fd31d4c6285e494b46eac03c8be635e9ed7fc097d1702928efbdf3a |

没有禁域，没有 paid-primary 删除，也没有使用可选正幂。最终 absentWholeFields=[]、closedWholeFields=[0,1,2,3,4,5]、retainedWholeFields=[]。六域的 targetKind 都是 one、oldSupportPower 都是 0。这是全部域的原返回，不是若干样本点检查。

## 8. 整个非约化原商的拼接及实际更宽范围

令 $\mathcal B=\mathcal A_{18}[\sigma,t]/(\mathbf F)$。每个 $d_j$ 与 $D_{\rm all}$ 都是 (1) 支付的单位，故 (22) 在 $\mathcal B$ 中给

$$
1=\varphi_i\,(\Theta_i/D_{\rm all}).
\tag{23}
$$

每个完整 $\varphi_i$ 都在同一个原商中为单位，$\varphi_0^2$ 也为单位。因此 (21) 的完整 $C$ 为单位；另一方面，(20) 和 $U$ 的旧单位来源给 $C=0$ 于 $\mathcal B$，从而 $\mathcal B=0$，证明 (3)。

这个拼接保原重数和所有幂零，不以约化点集代替原商。各个 ordinary 恒等式已在唯一首次实际返回，最终理想拼接是它们的纯代数推论，不需要另跑大乘子展开。

还可直接读取一个来源收紧：泛域和六域的全部终端 $E_{B,e},E_{B,o}$ 两个乘子实际都是零。因此本次单位理想事实上已经由 (2) 前六个真实原误差生成。保留八原命名便于与冻结输入及实际记录对应；这个观察没有添加任何计算。

实际所有目标均为 1，$t$ 单位的像虽正确运输，最终未使用；$D,\sigma$ 的单位也未参与。因此 (3) 仅需十八个纯权单位，比输入预留的物理支撑更宽。这个范围来自实际目标、Dall 和终端剥除记录，不是先验放宽。

## 9. 唯一执行身份

源和读取提交均为：

    71095b8570023d0ed322dc6c5f5c39519e115c45

- 开始：2026-11-29T05:29:48.928327+00:00。
- 结束：2026-11-29T05:29:52.622272+00:00。
- driver：3.693898823999916 秒。
- 最后数学记录：3.6225842549974914 秒。
- 峰值 RSS：38,876 KiB；exit 0；outerTimeout false。
- Python 3.12.14、python-flint 0.9.0。
- 唯一源调用；120 秒 / 1 GiB，外层 135 秒。

原 stdout 为 111,924 B、49 条数学记录，SHA-256：

    571f60da9bbfd3a4713f1b4b963e36de3d809c5b9821a6c085b77f4d8790562b

完整本地回执 176,876 B，SHA-256：

    27f1c804db4d60dc7360e5ca20dd5aa0d795e5ce3c7b4afbbadbe80f7d505d62

stderr 为空，无未解析 stdout。只读字节检查确认全部 49 个 stdout 对象与回执数组相同。公开小元数据只保留执行身份、少量 profile 和准确范围；不提交可再生完整记录或大系数载荷。

最终计数为：六条 seed 八原返回、26 次完整 same-k 原返回、80 次 k 多项式除法、六次整域八原返回、六次 $\varphi$ 普通提升。positiveSupportReturns、completePaidPrimaryDivisions、wholeFieldForbiddenReturns 均为 0；47 次旧分母检查已回乘。最终记录明确 namedFp1009Wb0FzeroMuZeroExcluded=true、wholeGeneralWExcluded=false、noQQEmptyClaim=true。

## 10. 固定来源与后续范围

- [原 μ0 八到六权模型](R150-appendix-unit211-W-b0-f-zero-mu-zero-entire-original-eight-to-six-weight-model.md)，纯稿 blob 058412a2e0d3f7997f9f4e18aa3f8aa0dfb5abb4。
- [唯一首次输入](../notes/2026-11-29-unit211-W-b0-f-zero-mu-zero-eight-original-six-weight-complete-fibers-8542-input.md)，blob caa7fb411ad362be73c45d697fab1a3398211f48，12,883 B，SHA-256 95fbffefd7573c53260e873e952b197649fd7d80c3ec0d8a99985527ed4488c0。
- [实际自含源](../notes/2026-11-29-unit211-W-b0-f-zero-mu-zero-eight-original-six-weight-complete-fibers-8542.py)，blob d27458c58d0818dabab1097d9ec920783d5a8e44，29,203 B，SHA-256 5c5f0d484ad131a412d2df63f783b279f595b108d0ecba88418ba8663637c51a。
- [实际小元数据](../notes/2026-11-29-unit211-W-b0-f-zero-mu-zero-eight-original-six-weight-complete-fibers-8542-execution-metadata.json)。

源零旧数学脚本依赖，没有重生旧 free-f μ0 的 $F_R/F_W/N_5$ 输入、旧 u/y 投影或任何冻结尾，也没有换序重放失败目标。新增的是完整 N1、P-jet、真 dual 均值在原 $\sigma_0,t_*$ 同点上的六值，以及原八式终端。

本次整 μ0 已关闭后，不再为该空图启动新增 singleton NP 计算。下一输入转到一般 $\mu\ne0$ 或其它未处理原面；有限特征结果与后续严格提升继续分开表述。
