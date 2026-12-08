# R603 — 对齐根邻段的真实速度纯度量二次项

**Astra-exact-e68bc6c3-20261206；2026-12-08。**

固定当前真实 R596 scalar v_A，只变化 η，|δη|≤10⁻⁷。ξ 的脉冲在两根邻域恒零。
使用[根及度量 jet](2026-12-08-e68bc6c3-R603-moving-root-metric-jets.md)和
[实际基场两侧 jet](2026-12-08-e68bc6c3-R603-two-sided-base-jets.md)，在
τ=R(η)+εs、0≤s≤.00008、ε=+1/−1（南/北）定价两真实特征速度
\[
 c_\sigma=(-M+\sigma\sqrt{-KW})/C .
\]
这个局部命题未包含把平台接回内部的肩部、整段流或 scalar–metric 交叉项。

## 精确链式法则

在固定 s 对 η 微分。对任何固定基场 f，
\[
 f_\eta=f_\tau R_\eta,\qquad
 f_{\eta\eta}=f_{\tau\tau}R_\eta^2+f_\tau R_{\eta\eta}.
\]
因此计算 Mηη 需要 vτττθ，计算 Wηη、Cηη 需要 vτττ；它们均是上一项实际观察到的基场量，未给未知增量添加三阶假设。

令 E=w⁻²、L=log w。对齐度量的准确导数满足
\[
 E_\eta=-2L_\eta E,\qquad
 E_{\eta\eta}=(4L_\eta^2-2L_{\eta\eta})E.
\]
使用
\[
 W=2v-E(p^2+a^2),\quad C=E(aa+up)-1,\quad
 M=E(pa-ua),
\]
其中 aa=vθθ、pa=vτθ，按上述公式作完整两次乘积微分。收据中对每个项先作正区间加乘，再取最终上端；没有把不同参数的混合乘积删除。

整个新参数窗取南/北 w>1.00195/1.59269。它们由原根处 w、|u|≤.06/.41、双侧 .00015 区间和 |g|≤1.235 给出。由新的 Wη、Cη 价格直接检查
\[
 W\ge W_{\rm old,min}-10^{-7}\sup|W_\eta|>.64,\ 1.14,
\]
\[
 -C\ge(-C)_{\rm old,min}-10^{-7}\sup|C_\eta|>.55,\ .49.
\]
这一步在源码中是严格有向比较，故后面的除法没有循环假设。

## 漂移与开方分开付价

写
\[
 c_\sigma=-M/C+\sigma\sqrt{s}\,B\sqrt W/C,\qquad
 B=\sqrt a/w,\quad a=-k(R+\epsilon s,\eta)/s .
\]
a 在 s=0 按积分式连续定义；Bη/B、Bηη/B 的上界来自已证移动根包络。

若 m_i,c_i 是 M,C 的前两阶 η 绝对上界，b_*=min|C|，漂移二阶由
\[
 {m_2\over b_*}+{2m_1c_1+m_0c_2\over b_*^2}
       +{2m_0c_1^2\over b_*^3}
\]
控制。开方因子使用
\[
 {|\partial_\eta\sqrt W|\over\sqrt W}\le {W_1\over2W_*},\qquad
 {|\partial_{\eta\eta}\sqrt W|\over\sqrt W}
 \le {W_2\over2W_*}+{W_1^2\over4W_*^2},
\]
及
\[
 {|(C^{-1})_\eta|\over|C^{-1}|}\le c_1/b_*,
 \qquad {|(C^{-1})_{\eta\eta}|\over|C^{-1}|}
 \le c_2/b_*+2(c_1/b_*)^2 .
\]
三因子 B、√W、1/C 的全部二阶交叉项按乘积法则保留，再乘 √s。
没有对 √s 作 η 微分，因 s 是对齐坐标。

| 全角上界 | 南 | 北 |
|---|---:|---:|
| Wη | 5.542610 | 27.363352 |
| Wηη | 94.240256 | 2782.621864 |
| Cη | 9.044553 | 5.300544 |
| Cηη | 198.160354 | 429.110920 |
| Mη | 2.654329 | 1.167248 |
| Mηη | 317.744745 | 995.105637 |
| cση | 27.986853 | 6.870834 |
| cσηη | 2037.613661 | 2645.614885 |

两符号使用同一个上界。特别局部速度本身的纯 η Taylor 余为
\[
 |c_\sigma(\eta_0+\delta\eta)-c_\sigma(\eta_0)
              -\delta\eta\,\partial_\eta c_\sigma(\eta_0)|
 \le \tfrac12 (2037.613661,\ 2645.614885)\,\delta\eta^2.
\]
这不是整脚的余项：还须乘实际输运、付轨迹改变，并接平台之外的两段。

[Q160 源](2026-12-08-e68bc6c3-R603-aligned-root-speed-metric-taylor.mjs)4518892a逐一核对三个输入 blob；
[完整短收据](2026-12-08-e68bc6c3-R603-aligned-root-speed-metric-taylor-receipt.json)aa344bff保存所有精确有向端点。
同一纯函数已在当前 JavaScript 隔离环境实际求值。它只做新组合价格，不重放原场或旧根计算。
