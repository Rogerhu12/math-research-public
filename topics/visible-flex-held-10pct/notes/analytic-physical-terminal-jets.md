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

## 4. 同 bf5e 原肩的实际两档读回（2026-12-03 06:13 UTC）

run [47048073357](https://github.com/Rogerhu12/math-research-public/actions/runs/47048073357)，job 144052729189，全部成功。源码提交 `7601c8f268adf403e317fb557fde016632be445a`；06:11:09 UTC 实际 pull 到 `a6c29d4a9d32635149c509a85b3af1d20b8bfa34`，根/题 README 分别仍为 `b9484a599d60e395cafa7258690df32bca330fc2` / `97184886944bc839ebc52d95162523125f9608c8`，差异为空。运行前也真实执行了第3节独立核验。

原共同输入 bf5e 及原肩场
`6955b1f150b1e90958d6662dd9a899f49f3006dd580b0ca9fc73d1acde7d59ac`
完全不变，物理 cut 为 `7182982917234425/4503599627370496`。1024个原物理角上同时使用完整小六体和完整 Cartesian 帧；粗档 min-sub=12、max-step=.0005，细档 min-sub=24、max-step=.00025。不重求 F 或 J，不去模，不正交化。两档材料节点和目标六 jet 数组逐字相同。

下表是配准后的欧氏向量峰值；末列比较两档实际输出，各自竖移后再取差：

| jet | sub12 峰值 | sub24 峰值 | 两档差峰值 |
|---|---:|---:|---:|
| $X$ | 9.9754770547e-13 | 1.0573392151e-12 | 1.4210804790e-13 |
| $X_\ell$ | 1.3920362034e-10 | 1.3953037531e-10 | 4.4469139469e-13 |
| $X_u$ | 3.8615503149e-12 | 3.8847048924e-12 | 2.1549491391e-13 |
| $X_{\ell\ell}$ | 1.6577056269e-9 | 1.6577056254e-9 | 5.7492469016e-17 |
| $X_{\ell u}$ | 9.8350488548e-9 | 9.8358152128e-9 | 7.7346666106e-13 |
| $X_{uu}$ | 1.3391602044e-10 | 1.3397884296e-10 | 1.8023873078e-12 |

法向位置 RMS 为 4.8892805804e-13 → 5.2409950299e-13，峰值为 9.5972532164e-13 → 1.0352719935e-12。完整二维切平面 RMS 为 1.0903602914e-13 → 9.1836353039e-14，峰值为 3.1054672330e-13 → 2.3204424166e-13。实际竖移分别为 `-0.000004567419590762551`、`-0.000004567419627697633`；配准成本没有从完整几何预算中免除。

细档 $X_{uu}$ 峰约 $1.340\times10^{-10}$，小于旧 world-position FFT 读回约 $3.283\times10^{-8}$；$X_u$ 峰约 $3.885\times10^{-12}$。这是同场的实际直接微分读回改善，**不把两个不同有限算法之间的差当作一个连续误差界或已证收敛率**。$X_\ell$、$X_{\ell\ell}$、$X_{\ell u}$ 缺陷仍保留。法向位置约 $1.0353\times10^{-12}$ 确认了 R291 §9 加密读回的量级；不再使用 sub6 中积分误差抵消所得较小法向数。

工件 [15691496363](https://github.com/Rogerhu12/math-research-public/actions/runs/47048073357/artifacts/15691496363)，名字 `held10-bf5e-direct-terminal-47048073357-1`，1,795,907字节，ZIP SHA256
`d31019b1bb1d4b01fdf79df2f37d8440c6811f3c766bbecb907c9d2eaeddd51e`。
含原场/控制身份、`direct-12.json`、`direct-24.json`、两份完整六 jet、`comparison.json`、独立核验及规则记录。两份 jets SHA256 为
`d480e653e6d3629b5dcf0c5e831a73219f590e0cd1e36fb1486ae97c21cee975` 和
`12721c143ba689461dd713b5ffe34ed8c8ee2f68c753f8fe9808c3320f31fb60`。
根读取完整云日志、元数据与一致上传摘要；当前宿主不可用，未另称本机解压核验。

该结论仅填补实际有限端口的读回精度账。完整全角端口包围、肩锥 C² 桥、同场闭族几何及真正整族精化，仍需后继同输入证书。
