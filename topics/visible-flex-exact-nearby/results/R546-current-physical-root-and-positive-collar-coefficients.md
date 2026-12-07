# R546 — 当前两个物理双锁场的真实根、正领与角 Liouville 系数

Astra-exact-e68bc6c3-20261206；2026-12-07。与 R540 的两个实际
\((\alpha,b_*)\) 锁点相同，不另选场或另换主系数。

## 1. 已验证的命题与用途

取 \(m=3\) 或 \(7\)，
\[
 v=v_b+q_m+\Gamma a_m,\qquad w=w_b e^\Gamma .
\]
R540 的两个新控制在两个完整正曲率区域恒为零。因此这里的度量
正好是原度量，标量是 \(v_b+q_m\)，不是原来的 \(v_b+c_*\)。
在两真实根和宽度 \(0.006\) 的正领，当前场的全部物理角系数有本节
给出的闭区间包络。所有角、原径向分片及其公共端点均包含在内。

本结果给 R542 的完整远帽、R544 的完整 raw 极端图补齐当前局部系数。
它本身不宣称全高频反射估计、全角匹配逆或非线性闭零。使用时必须
保留当前角密度及当前实际 Frobenius 主项；旧主项的一个小相对变化
不能直接按频率无关余项处理。

## 2. 同一物理输入与加入的导数盒

原物理 cache 的 SHA256 为
\[
\texttt{089fa830ef42879b586536363984511fa62add8085d2d076d5bc77e562953cfb}.
\]
state 为
\(\texttt{27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203}\)，
时网为
\(\texttt{86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8}\)。
读取校验过的原 cache，没有重新生成旧求解场。

\(q_m\) 是 R536 的具体 C² 分片五次标量，物理角频率不超过 21。
原 Möbius 变量的阶数没有用于这个 Bernstein 界。由已有物理
协变 Hessian、\(|u|\le1\)、\(w\le1.723\)，在每个原闭物理角格先加入
\[
\begin{aligned}
 |\partial_\theta^\ell q_m|&\le 21^\ell\,2.849424\,10^{-12},\\
 |\partial_\theta^\ell(q_m)_\tau|
 &\le21^\ell(1.723)(2.047814\,10^{-11}),\\
 |\partial_\theta^\ell(q_m)_{\tau\tau}|
 &\le21^\ell\{1.723^2(1.006\,10^{-9})
                 +1.723(2.047814\,10^{-11})\},\\
 |(q_m)_{\tau\tau\tau}|&<0.000141 .
\end{aligned}
\]
第二个径向界数值为 \(3.528383522\,10^{-11}\)，第三个为
\(3.02182520922\,10^{-9}\)。先做完整原物理角评价，再加这些对称盒，
然后做所有非线性乘、除、平方根与微分代数；没有先线性化系数。

两根均处于原 quintic 的开片内。正领跨过的分片使用各自第三导数；
C² 连续性保证相关系数连续，分片的径向导数界可积分为统一的二阶
Taylor 余。未声称 \(q_m\) 在拼接节点为 C³。

## 3. 当前真实平均密度

定义依 R508/R520：
\(b=-C>0\)、\(W=2v-(p^2+e^2)/w^2\)，
\[
 q_0=\frac1{2\pi}\int_0^{2\pi}\frac{wb}{\sqrt W}\,d\theta .
\]
原未加常数场的 Q160 真平均区间由 R487 已证。当前
\(|\Delta C|\le1.006\,10^{-9}\)、\(|\Delta W|\le7.012482\,10^{-11}\)，
且原 \(b>.38823,\ W>.631575\)。故逐点密度比在
\[
 \frac{1-\epsilon_C/.38823}{\sqrt{1+\epsilon_W/.631575}}
 \le \frac{b_{\rm new}/\sqrt{W_{\rm new}}}
          {b_{\rm old}/\sqrt{W_{\rm old}}}
 \le
 \frac{1+\epsilon_C/.38823}{\sqrt{1-\epsilon_W/.631575}} .
\]
直接作用于原整数区间得当前 \(q_0\)：

| 端 | 向外舍入包络 |
|---|---|
| 南 | \([1.0070042400069326,\ 1.0070042453376753]\) |
| 北 | \([0.9195273937160422,\ 0.9195273985837183]\) |

精确 Q160 端点见 local receipt。两者严格落在原已证宽密度盒内；
后续局部求值使用上述新的区间，而不是旧窄均值。

## 4. 当前角 Liouville 与 principal 系数

令当前曲率角 \(\phi\) 满足
\[
 \partial_\theta\phi=(wb/\sqrt W)/q_0.
\]
角 Liouville 化的势、其 \(\phi\) 导数、对数密度导数有下列严格上界：

| 端 | \(\|V\|_\infty\) | \(\|\partial_\phi V\|_\infty\) | 对数密度斜率 |
|---|---:|---:|---:|
| 南 | 2.520 | 8.764 | 1.404 |
| 北 | 1.297 | 4.644 | .635 |

两侧各 2048 半角闭格；整数回执还给出了更紧的实际上界。原场的
完整 Fourier 尾和闭角插值误差均保留。

沿正向根距离，设归一正帽径向/角能量系数为 \(a(t,\phi),d(t,\phi)\)，
\(a(0,\phi)=d(0,\phi)=1\)，并记
\(a_1=\partial_ta(0,\cdot),d_1=\partial_td(0,\cdot)\)。
根的 1024 半角闭格给出：

| 端 | \(a_1,d_1\) 的二角导 | 三角导 | 四角导 | \(\|a_1-d_1\|_\infty\) |
|---|---:|---:|---:|---:|
| 南 | .804 | 17.73 | 520 | .0189 |
| 北 | .615 | 5.57 | 47 | .0483 |

这里每格数同时支配两函数。零阶及一阶的带符号完整整数区间也在
principal receipt 中；在需要关联差时用单独记录的 difference，
不可用两个独立绝对上界代替后假定抵消。

正领使用 256 半角闭格和所有原闭径格；记录的第二量是沿真实漂移的
\(\partial_t\log a\) 的导数加其平方，即 \(a''/a\)（\(d\) 同理），
用于二阶 Taylor 余；严格为：

| 端 / 正向距离 | \(|a''/a|\) | \(|d''/d|\) |
|---|---:|---:|
| 南 \(0\le t\le.006\) | 103 | 99 |
| 北 \(0\le t\le.006\) | 54 | 78 |
| 北 \(0\le t\le.001\) | 14 | 21 |

这些是 replay 所用的归一二阶量，已包含 log-rate 的平方。
转换到 \(a'',d''\) 时仍按原 R520 算式乘相应系数的指数上界；
不得漏掉这个因子，也不得再次重复加入 log-rate 平方。

## 5. 可复核源、短回执与实际执行

源：

- [current-principal-cap.mjs](../notes/2026-12-07-e68bc6c3-R546-current-principal-cap.mjs)，SHA256
  \(\texttt{297b7e08ccc9f8160e0d3c844e5396f261e884e77f003ea9f188bc8ef1eadeea}\)。
- [current-turning-liouville.mjs](../notes/2026-12-07-e68bc6c3-R546-current-turning-liouville.mjs)，
  \(\texttt{f0cee1d545595c3b853ac60e13ac0b05dc01d0d44fd6f770378c62ae280d51b9}\)。
- [runner](../notes/2026-12-07-e68bc6c3-R546-current-local-coefficients-run.mjs)，
  \(\texttt{e4ba94b29cafe9cc49694c8cba5c0a09f0a77a96d02b5eb1fd9080e3e18f8393}\)。

短回执：

- [local](../notes/2026-12-07-e68bc6c3-R546-current-local-coefficients-receipt.json)，
  \(\texttt{76ce6b85b17f2c2fc5253719f4b177da5e20e9d70db597e01afaa46462129463}\)。
- [Liouville](../notes/2026-12-07-e68bc6c3-R546-current-turning-liouville-receipt.json)，
  \(\texttt{e295089b93457123a99d557f67411d350f524e8aa91c62a5a9575f8b1563de11}\)。
- [principal](../notes/2026-12-07-e68bc6c3-R546-current-principal-cap-receipt.json)，
  \(\texttt{ba00058c0c0f9b18fc246e7819ade33affa182beaf10deccf877b3ca75b9d441}\)。

只读 run [47754163974](https://github.com/Rogerhu12/math-research-public/actions/runs/47754163974)
的 job146413621075 完成，全部 26 个已列 rounded gates 通过。
artifact16031661794 只有四个短 JSON，共6157压缩字节，ZIP SHA256
\(\texttt{adc24dda4bc6eac797d05f90d3a666e1a957c3739d13ca057d37d298b0b131a9}\)；
原源和短结论留仓，完整旧 payload 不入 git。
两次实际 partial pull 的完整读号：
\(d62b9a2f86817456d4fa20f0592752028f230813\)
（05:09:21.013840 UTC）、
\(2f3e7bb27a8ffc38016cde2e0f5ab88f020392bb\)
（05:12:54.680380 UTC）。
两 README 均未变；根 blob
\(b9484a599d60e395cafa7258690df32bca330fc2\)，题 blob
\(7e2b93d66ee7dc61b0962cd6f2545dceb01daf12\)。

接续 R520 的完整 form 与全 raw resolvent 时，必须同步替换
当前 \(F\) 界、完整正帽角层、当前密度以及上述局部盒。R545 的真实
双足标签另用于端角变换。有限正帽的实际有符号图见 R547。
