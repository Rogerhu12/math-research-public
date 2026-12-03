# 原肩终端六个物理 jet 的直接读回

本入口使用 R250 的完整六体和 R288 的 Cartesian 帧，把 R286 的微分恒等式用于同一原场的终端读回。保留原材料圆、共同 raw、准确物理 cut 和全部 Fourier 模；旧 core.audit 的定义、历史数据和预测验收都单独保留。

## 1. 完整恒等式

原角图退出后 $\xi=u$。设 $F=[A,T,n]$，$e=(a,b,c)$，$v=(P,Q,S)$，$W=r+Q$，$L=(M^2-rr'')/N$。R250/R286 给出
$$
X_u=PA+WT+Sn,\quad X_{\ell\ell}=Ln,\quad X_{\ell u}=(r'+c)T+(M-b)n.
$$
直接微分并代入完整帧角方程，得到
$$
\begin{aligned}
X_{uu}={}&[P_u-(r'+c)W-(M-b)S]A\\
&+[P(r'+c)+Q_u-(N/r+a)S]T\\
&+[P(M-b)+W(N/r+a)+S_u]n.
\end{aligned}
$$
因此六 jet $(X,X_\ell,X_u,X_{\ell\ell},X_{\ell u},X_{uu})$ 只需 Cartesian 帧的值和小量体变量的一次角导。无需对世界位置作 Fourier 微分。它消除一个可能放大浮点误差的步骤；在真实回包前，不声称已解释或改善原实验的角二导差。

入口沿用 read_signed_shoulder_body.cjs 的原字段、控制词、raw、输入 SHA、自由赤道均值、节点及 Lobatto dense 字守卫。两个有限积分器读同一原场，不重求原非线性方程。全部步数、诊断和非正交误差保留，不作帧正交投影。

## 2. 有限重构的范围

Cartesian 十二分量只做全谱插值取值，$P,Q,S$ 做全谱插值及一次角导。全部 $0,\ldots,n/2$ 模都保留，包括 Nyquist 余弦；不按大小、频率或奇偶删尾。端点用原 dense 字在准确 cut 重构，至多一个 binary64 ulp 的补偿与原消费者相同。活动角图终端明确拒绝。

目标由原 ports.right 在同一物理端点产生。竖移仍为保存节点上的平均 $X_z-Y_z$，仅用于位置比较；这不是连续竖移包围。若以其配准闭面，R288 的半径/支持平移成本仍须支付。

更换有限重构方式所得层差不直接称为旧算法的收敛率。旧完整六 jet 保留。连续验收须用实际原场的完整分子、R286 的 $A,B,B_u$、R288 的 $E,Z$ 及全角端口包围。

## 3. 源与已执行核验

| 源 | SHA256 |
|---|---|
| analytic_shoulder_terminal_jets.cjs | e99ffadfdcdce140cbb147798b313367cd543b8a7b3575d175b74998b0694736 |
| read_analytic_shoulder_terminal_jets.cjs | 085dc2218405c9eee5027cc2033f173e9b62b0b994401617c85306d93a10746f |
| verify_analytic_shoulder_terminal_jets.cjs | 53ec26aba78b915102b93b0824e6b2c1d6977574b4b87729d4410858d9f12f39 |

code-mode V8 已实际核验97个解析单位球、129个非零 $P,Q,S$ 的解析扰动圆柱完整两阶 jet，137个含 Nyquist 项的全谱值/一次导数，以及原存储终端逐字一致和活动角图拒绝。

两类解析曲面最大数值差分别为 $2.221\,10^{-16}$、$4.441\,10^{-16}$；幅值 $10^{-9}$ 的全谱值/导数差小于 $5.460\,10^{-23}$。这是独立解析模型核验，不是原肩证书。

~~~sh
node read_analytic_shoulder_terminal_jets.cjs \
  --field field.json --field-sha256 ORIGINAL_SHA \
  --support equator-support.json --raw raw-100.json \
  --fixed fixed-meridian.json --physical physical.json --joint joint.json \
  --rays 1024 --step .0005 --sub 6 \
  --out direct-readback.json --jets-out direct-six-jets.json
~~~

两个输出分别存有限积分来源/全部 SHA 与原材料节点六 jet。旧字段和其他已付读回不覆盖；生成数组只在计算工件保存。

位置投影报告明确分列：normal为法向有号分量，angular_tangent为角向一维有号分量，radial_tangent为将原径切向对角切向正交化后的有号分量，full_tangent为完整二维切平面投影的长度。只有full_tangent的RMS/峰值与R291既有tangent观测同定义；不把一维分量直接冒作整个切平面误差。
