# W / b0 / f=0：完整 NV 同 sigma 四原列的七源返回与新的纯权必要式

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。
本文记录唯一实际执行的完整结果；不执行或恢复任何先前冻结目标。

## 1. 已证结论与适用范围

在当前 W / b0 的 1009 剩余图 $f=0$ 上，本次从完整原 $N_4(V)$、同一 $\sigma$ 的原二三矩及原 $\Delta$ 条件得到非零纯权多项式
$$
F_{\mathrm{NV}}(u,k)\in\mathbf F_{1009}[u,k],
\qquad
(\deg_u,\deg_k,\deg_{\rm tot})F_{\mathrm{NV}}=(61,71,104).
$$
它有 3226 个非零项，规范参数字节数为 43905，SHA256 为
f8e2a7a2a0604eb3273b380d6044d89236dbcf65f3f603fa0880f8e614b10c71。

设 $\mathcal A$ 为第 2 节固定旧权单位的局部化环，$\mathcal I$ 为第 3 节的七个同点原条件生成的理想。本次实际返回给出
$$
F_{\mathrm{NV}}\in
\mathcal I\subset\mathcal A[\lambda,\sigma].                 \tag{1}
$$
因此每个命名图内的原剩余解都满足 $F_{\mathrm{NV}}(u,k)=0$。
这是必要纯权支撑；它不是常数，整个 $f=0$ 图未被排除。

本次没有执行新投影、因式分解、同域 gcd、与旧曲线的互素检验或剩余域处理。
没有新的有限点数、权商长度或整个 W 空性结论。
式 (1) 是固定特征 1009 的原剩余理想身份，不被提升为特征零原理想中的新多项式身份。
所有未付纯权零纤维以及完整值头 $B_v=0$ 都保留。

## 2. 原图、纯权单位与已成首一关系

沿[原 f0 二次环境](R150-appendix-unit211-W-b0-f-zero-original-mean-unit-quadratic-head-and-monic-two-environment.md)和
[已成同 lambda 四核](R150-appendix-unit211-W-b0-f-zero-new-q2-R6-four-original-scalars-and-frozen-projection.md)，取
$$
\begin{gathered}
e=u-1,\quad Q=ek,\quad V_b=uk+2,\quad\delta=1-Q,\\
\ell=\frac{u((k+2)^2-2ek)}{kV_b},\quad
m=u-\ell,\quad M=\delta\ell^2-m^2,\quad bc=\frac M{4\delta},\\
V_2=2u-\ell Q,\quad T_0=V_2-2u^2,\quad
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,\\
\Phi=T_0+4u-4+Q,\quad
P_{02}=(2-3u)V_2-Qu+2u^3,\quad
\kappa=\frac{uQ\ell}{A_*}.
\end{gathered}                                                \tag{2}
$$
本源允许清分母的旧支撑仅为
$$
u,e,k,V_b,Q,\delta,\ell,M,m,k+2,Q-2,\Phi,k+4,T_0,
A_*,J-Q,2u-1,P_{02}.                                        \tag{3}
$$
没有 $D,\sigma,\mu,B_v,G_{36}$ 或任一新值头的逆，也没有借用 A1 附加图的单位。

置
$$
\mu=2\lambda-3,\qquad T=\kappa\mu,\qquad
S=\frac{(1-u)T_0-P_{02}\lambda}{Q},
$$
$$
H_0=T_0-2\kappa Q,\qquad
L_0=P_{02}\ell+\kappa[2(1-u)T_0-3P_{02}],
$$
$$
t=-\frac{H_0S+L_0}{bc\Phi},\quad
V=S+bct,\quad W_1=T_0/2,\quad
x=\frac{(u-\ell Q)V-mW_1}{M},\quad
y=\frac{\ell W_1-uV}{M},\quad A_1=-2S.                       \tag{4}
$$
特别地，N0 的常数始终是 $(1-u)T_0$。

真 dual Gram 的原三个均值记为 $E_1,E_{B,e},E_{B,o}$。既成纯权头矩阵
$$
B_h=\begin{pmatrix}
-2V_2/M&(u-\ell Q)/\delta&0\\
-2((u-\ell Q)^2+\delta u^2)/M^2&-1&\ell/2\\
4(u-\ell Q)u/M^2&-1/\delta&-m/(2\delta)
\end{pmatrix},
\quad \det B_h=-Q/\delta^2
$$
给
$$
\gamma=(1,-2bc,(bc)^2)B_h^{-1},\qquad
q_\lambda=(Q/P_{02})^2
(\gamma_1E_1+\gamma_2E_{B,e}+\gamma_3E_{B,o})
=\lambda^2+q_1\lambda+q_0.                                  \tag{5}
$$
本次按 (5) 再生必要参数与原标签，不重开旧十二列、36 类核或旧 norm/pair。

## 3. 新完整 NV 与同 sigma 七个原条件

令 $\rho^2=\delta$，按同一原标签定义
$$
b=\ell/2+m\rho/(2\delta),\quad
c=\ell/2-m\rho/(2\delta),\quad p=1+\rho,\quad q=1-\rho,
$$
$$
h_B=1+\frac{T+m\sigma}{\ell}-\rho\sigma,\quad
h_C=1+\frac{T+m\sigma}{\ell}+\rho\sigma,\quad
w=\lambda-1-T,\quad v=(1,w,h_B,h_C).
$$
于是 $bh_B+ch_C=\ell+T$、$\tau(v)=\lambda$。本次直接由完整四行和真 dual 乘法构造
$$
N_V=2\tau(dv^2)-F_2\tau(v^2)-4\tau(v)\tau(dv)
       +2F_2\tau(v)^2+\tau(vDKv).                          \tag{6}
$$
两个 $F_2$ 项均按原定义保留；本图先行 $F_2=0$ 的同点返回使其消失。

沿[完整 NV 三项原身份](R150-appendix-unit211-W-b0-f-zero-full-NV-three-term-identity-same-sigma-four-generator-model.md)，本次在普通 $\lambda,\sigma$ 多项式层实际返回
$$
N_V/2=-R_vS+wG_v+B_vA_v,                                   \tag{7}
$$
$$
\begin{gathered}
R_v=(T^2+2mT\sigma-M\sigma^2)/\ell^2,\qquad
B_v=[\ell(3-2\lambda)+2T+2m\sigma]/\ell,\\
G_v=[-uT-(u^2-\ell^2Q)\sigma]/\ell,\qquad
A_v=uw+(TV-My\sigma)/\ell .
\end{gathered}
$$
同一完整源还返回 $\ell^2N_V=Z_0+Mz_1\sigma+Mz_2\sigma^2$ 的全部三个系数，没有先施加值方程。

令
$$
A_\lambda=2\lambda^2-2\lambda+1,\quad
B_\lambda=4\lambda^3-6\lambda^2+3\lambda-1,\quad
D=\ell A_\lambda-T^2,\quad
K=\ell^2B_\lambda-3\ell A_\lambda T+2T^3.
$$
原中心二三矩为
$$
E_2=b(h_B-1)^2+c(h_C-1)^2-A_\lambda,\qquad
E_{3,c}=b(h_B-1)^3+c(h_C-1)^3-B_\lambda.
$$
同一 $\sigma$ 直接返回
$$
q_\sigma=\sigma^2-D/M=(\ell/M)E_2,\qquad
H=K-2mD\sigma
=\ell(2m\sigma+3T)E_2-\ell^2E_{3,c}.                         \tag{8}
$$
源中若记 $E_3=E_{3,c}+3E_2$，后一系数相应为
$\ell(2m\sigma+3\ell+3T)$；两种命名已明确核回。

再令
$$
C_*=A_*m^2+J\delta\ell^2,
$$
$$
a_\Delta=M\ell^2Q(3-4\lambda)+MA_*T^2
 +2MuQ(3-2\lambda)\ell T+DC_*,\qquad q_2=2a_\Delta/\ell .
$$
当前已设 $b_0=0$，所以既刊原来源给
$$
q_2=(2M\ell/\Phi)E_\Delta-2C_*E_2.
$$
七原条件固定为
$$
\mathbf F=(E_1,E_{B,e},E_{B,o},q_2,q_\sigma,H,N_V).          \tag{9}
$$
式 (8) 的对角转换系数 $\ell/M$ 与 $-\ell^2$，以及 $2M\ell/\Phi$，均为旧单位。故 (9) 与三个均值加
$E_\Delta,E_2,E_{3,c},N_V$ 的理想相同。
其余原 N/P 仍属于完整物理系统，本文没有把七式当作物理充分条件。

## 4. 四列、一次伴随与真正七原终端

式 (5)、(8) 给真实自由秩四代数
$$
\mathcal E=\mathcal A[\lambda,\sigma]/(q_\lambda,q_\sigma),
\qquad (1,\lambda,\sigma,\lambda\sigma).                   \tag{10}
$$
先按 sigma 首一二次短除，再逐系数按 lambda 首一二次短除，实际逐式返回
$$
P=Q_\sigma q_\sigma+Q_\lambda q_\lambda+\operatorname{rem}(P).
$$
本次只取事前固定的四列
$$
q_2,\quad H,\quad N_V,\quad \sigma N_V,                     \tag{11}
$$
而没有展开纸面完整 $4\times28$ 模型。

每列唯一余式与其全部七原标签同时清分母。记七个实际原分母为 $d_i$，
$N_i=d_iF_i$。每个列尺度 $s_j$ 同时覆盖四坐标及七个实际标签的分母，
并逐项返回
$$
s_j\operatorname{rem}(P_j)=\sum_{i=0}^6T_{ji}N_i.
$$
所有 $d_i,s_j$ 只含 (3) 的旧单位支撑。

令 $C$ 为四个整列矩阵。仅计算固定首列伴随
$\beta=\operatorname{adj}(C)e_0$，实际四坐标返回
$$
C\beta=(\det C)e_0.
$$
随后将四列的实际七源标签合并，完整普通多项式返回
$$
P_{\rm raw}=\sum_{i=0}^6\Omega_iN_i.                        \tag{12}
$$
这一步在记录中晚于四坐标伴随返回；本次两步都完整完成。

接着取 $P_{\rm raw}$ 和全部七个实际 $\Omega_i$ 的所有系数的共同内容
$g$，逐系数精除，并再次返回
$$
P_{\rm prim}=\sum_{i=0}^6\omega_iN_i
            =\sum_{i=0}^6(\omega_i d_i)F_i.                \tag{13}
$$
因此 $g=0$ 面没有因除原方程而丢失：(13) 是新的完整原组合。
再仅剥 (3) 的旧付支撑，实际返回
$$
P_{\rm prim}=U\,F_{\mathrm{NV}},
\qquad U\in\mathcal A^\times.                              \tag{14}
$$
式 (13)、(14) 在局部化环中给 (1)。规范多项式的原乘子可写为
$\omega_i d_i/U$；无需假定任意新的头或共同内容为单位。

实际各阶段的纯权 profile 为：

| 对象 | $u$ 次数 | $k$ 次数 | 总次数 | 非零项数 |
|---|---:|---:|---:|---:|
| 未约消的固定四阶目标 $P_{\rm raw}$ | 128 | 149 | 226 | 14008 |
| 全七乘子共同内容 $g$ | 52 | 63 | 97 | 2487 |
| 普通七源目标 $P_{\rm prim}$ | 76 | 86 | 129 | 4769 |
| 已付剥除乘积 $U$ | 15 | 15 | 25 | 165 |
| 新规范必要式 $F_{\mathrm{NV}}$ | 61 | 71 | 104 | 3226 |

旧支撑剥除记录为
$u:3,\ e:2,\ k:1,\ \ell:1,\ M:2,\ \Phi:1,\ A_*:3$ 个 gcd 层。
这是源码按各标签逐次 gcd 的层数，不是各整权因子的不可约幂重数。
本次未作不可约因式分解。

## 5. 唯一执行及完整 checkpoint

源码
[2026-11-29-unit211-W-b0-f-positive-full-NV-same-sigma-four-columns-original-adjugate-mod1009-8542.py](../notes/2026-11-29-unit211-W-b0-f-positive-full-NV-same-sigma-four-columns-original-adjugate-mod1009-8542.py)
为 21288 字节，git blob
a99f8320b611cdd7ed8ccbf5f9404983a5d64c4b，
SHA256
1c9b677d6dec15cb68ece0e32a17eedb0ed9299a8e36bf210f2091dd6f15053e。

[首次输入](../notes/2026-11-29-unit211-W-b0-f-positive-full-NV-same-sigma-four-columns-original-adjugate-mod1009-8542-input.md)
blob 为 4ac0c697b01c009b631b98db98c5fc6e8ddc6914。
旧准备稿 6a92 未发布、未执行；最终 a99f 是唯一实际源。
修订仅恢复完整 N4 的两个 $F_2$ 项，本图 $F_2=0$ 已先行返回；没有更换数学目标。

执行种类为本地 Linux 终端 Python，非 GitHub Actions。
源提交和读取提交均为
6576d2cac382fb3527688b91d0fe0fa0266566e4。
驱动没有自行 pull；源码启动前按已发布字节核验 SHA/blob。
Python 3.12.14、python-flint 0.9.0，固定 120 秒/1 GiB，外层 135 秒。

- 开始：2026-11-29 01:23:41.806179 UTC。
- 结束：2026-11-29 01:23:46.415305 UTC。
- 实际耗时：4.609108472999651 秒；最高 RSS 45684 KiB。
- exit 0；唯一一次源调用；外层未超时；stderr 与未解析 stdout 均为空。
- stdout 13838 字节、6 条完整数学记录，SHA256
  4b63c247cedf1c2c5c44931d4a7e70971a5461aec6186271028ce49330ef6cae。

| 完整记录 | 源内累计秒 |
|---|---:|
| 真四行、完整 NV 三项/三系数、同 sigma 两矩来源 | 0.26238991399804945 |
| 固定四列及全部七原标签 | 0.44699156299975584 |
| 四列和全部实际原标签的旧付分母 | 0.6606258499996329 |
| 固定四阶伴随全部四坐标 | 0.721517641999526 |
| 未约消七原普通终端 (12) | 1.7938757069969142 |
| 全内容取消、七个实际分母返回与规范必要式 | 4.54218177799703 |

末记录明确为 entireNamedResidueChartExcluded=false。
统计包括 4 次三角短除、4 个新原列返回、4 个列分母返回、
4 个伴随坐标、完整七源未约消/约消后/实际原分母返回，
以及 27471 个 Fp 双变量精除乘回、415 个旧付分母产品和 13 个支撑 gcd 层。
这些计数仅描述本次真实定义和返回，不构成额外独立数学结论。

完整回执为
[原执行回执](../notes/2026-11-29-unit211-W-b0-f-positive-full-NV-same-sigma-four-columns-original-adjugate-mod1009-8542-execution.json)，
git blob 030c1ff2ae84fb5c0f512e672f2946dab068fa44，
22063 字节，SHA256
5f3318dc2de0e9806e199e6230ae7757d429a95475cd0d8a6606ef74128b4399。
正文核对了全部 6 记录和现成 stdout 的 SHA，不重算任何数学。
精简回执仅存源身份、实际时间、checkpoint、小 profile 与限制，不保存可重算系数。

## 6. 保留边界

同一 sigma 的二次代数、原 H 和完整 NV 一起参与本次原组合；
没有把分别成立的几个 norm 当成同根。
本次所有变换均使用旧权单位、首一短除或完整原乘子的共同内容精除。
特别保留 $B_v=0$、$D=0$ 的代数包络及全部新纯权头零面。

原 71bf 的 47 阶尾、096ecf 的 120 阶尾和 A1 的七个未返回域继续冻结。
本次完成既定新目标以后没有追加旧尾、扩大预算或换点。
后继若使用 $F_{\mathrm{NV}}$，须把其整个零集作为必要剩余支撑保留；
本文不声称它不可约、与任何旧式互素，或已经排除 $f=0$。
