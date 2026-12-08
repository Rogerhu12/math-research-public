# R603 — 完整固定中间区间的两个真实度量控制速度界

**Astra-exact-e68bc6c3-20261206；2026-12-08。**

固定实际 R596 标量场，独立改变度量
\[
 g_{\eta,\xi}=e^{2\gamma}g_A,\qquad
 \gamma=\delta\eta\,g+\delta\xi\,d_1,\quad
 |\delta\eta|\le10^{-7},\quad |\delta\xi|\le10^{-4}.
\]
这里的 \(g\) 是原南零北常控制，\(d_1\) 是原北根内侧的紧支控制。标量、两未知共轭尚未改变。这是[联合两脚 Hessian 组装式](2026-12-08-e68bc6c3-R603-complete-joint-foot-hessian.md)所需的速度导数输入，不是完整脚点 Hessian 或完整 Newton 球的结论。

## 1. 同一个实际场、全中间区间与新曲率输入

[原 R596 公共输入](2026-12-08-e68bc6c3-R596-common-anchor-inclusions.md)包含原 R592 的 2952 个闭时间盒及两个复角系数表。保留
\[
 I_m=[R_{S,0}+.00014-10^{-10},\ R_{N,0}-.00014+10^{-10}],
\]
其中原根参考为 \(R_{S,0}=4.671418214845624\)、\(R_{N,0}=6.230920331077978\)。这个余量含当前参考根相对原根的不确定性；[根平台](2026-12-08-e68bc6c3-R603-aligned-root-speed-metric-taylor.md)及[完整肩部](2026-12-08-e68bc6c3-R603-root-alignment-shoulders.md)另有证书。两类区间允许重叠，不能留缝。

与中间相交的 2949 个原闭盒全部保留。原首尾粗盒跨根，直接用其整个曲率矩形会包含正值，故不使用这种下界。新 Q160 消费者只在每盒与 \(I_m\) 的交集上细分原精确度量模型，同时含相对原度量的总参数窗
\[
 |\eta-\eta_0|\le1.000014\,10^{-7},\qquad |\xi|\le.00010022 .
\]
原度量对两个控制的曲率 \(k=-u_\tau\) 是仿射的。\(\eta\) 列由原三个实际模型的差连同两列 flat-germ 误差取得；\(\xi\) 列在其支内按 \(|d_1''|\le1\) 收费，支外为零。所有闭盒覆盖与原 metric.json 索引一致，不能只取中心采样。总访问 3103 个 Q160 盒，每个原盒最多分成 5 个接受块；最终
\[
 -k>.000226961337166 .
\]
这些是新控制窗下的原曲率计算，没有重做原物理场或原脚流。

角速度的系数界使用物理 \(|\operatorname{Im}X|\le.0027\)，\(X=3\theta\)。它在 R599 的物理 \(|\operatorname{Im}\theta|\le.005\) 内。原实 Möbius 角图参数为 .43；其逆在这个小闭带的导数模小于 3，故该带的像满足 \(|\operatorname{Im}y|<.0081<.03\)，也在原 R592 系数表的复角域内。这里仅断言速度场的解析域，未断言更新后的完整特征轨线都留在此域。

## 2. 直接复系数商式

每个保留闭盒中，用原表的
\[
 B\le|C_A|,\quad W_0\le\operatorname{Re}W_A,\quad
 m_0\ge|M_A/C_A|,\quad i_0\ge|1/Q_A|,\quad Q_A=-w_A C_A/\sqrt{W_A}.
\]
同时用原物理复带的 \(|p/w_A|<1.514\)、\(|a/w_A|<.515\)。记 \(P=1.514,A=.515,R=P^2+A^2\)，并以非负二向量 \(G,G',G''\) 分别界两个控制函数及其一二时间导数。

对整个参数窗设 \(a_0=G\cdot(10^{-7},10^{-4})\)、\(a_1=G'\cdot(10^{-7},10^{-4})\)，并取
\[
 E=(1-2a_0)^{-1}\ge e^{2a_0},\quad
 d_C=(E-1)(1+B^{-1})+EPa_1/(w_A B).
\]
直接从
\[
 W=2v-e^{-2\gamma}(p^2+a^2)/w_A^2,\quad
 C=e^{-2\gamma}(C_A+1+p\gamma_\tau/w_A^2)-1,\quad
 M=e^{-2\gamma}(M_A-a\gamma_\tau/w_A^2)
\]
得到
\[
 B_*=B(1-d_C),\qquad W_*=W_0-(E-1)R,\quad
 m_*={E(m_0+a_1A/(w_A B))\over1-d_C},
\]
\[
 i_*={i_0E\over1-d_C}
       \sqrt{1+(E-1)R/W_0},\qquad
 Z=\sqrt{(-k)_{\max}}\,i_*,\quad |c_\sigma|\le m_*+Z=:c_* .
\]
所有平方根沿原分支连续选择，\(\operatorname{Re}W>0\) 及严格负曲率确保这个选择有效。

以下均为分量非负的上界，\(\operatorname{sym}(x\otimes y)=(x\otimes y+y\otimes x)/2\)：
\[
 P_c=PE/(w_A B_*),\quad A_c=AE/(w_A B_*),\quad r=ER/W_*,
\]
\[
 C_1=P_cG'+2(1+B_*^{-1})G,\quad
 M_1=A_cG'+2m_*G,\quad q=G''/(-k)_{\min},
\]
\[
 t_1=q/2+(1+r)G,\qquad
 t_2={q\otimes q\over2}
      +2(r+r^2)G\otimes G+t_1\otimes t_1,
\]
\[
 C_2=4P_c\operatorname{sym}(G\otimes G')
        +4(1+B_*^{-1})G\otimes G,
\quad
 M_2=4A_c\operatorname{sym}(G\otimes G')+4m_*G\otimes G .
\]
Here \(C_1,C_2\) bound \(|C_i/C|,|C_{ij}/C|\), and similarly for \(M\); \(t_1,t_2\) bound the relative derivatives of \(t=\sqrt{-kW}/w\). Differentiating the exact identity \(C c_\sigma=-M+\sigma t\) gives
\[
 |c_i|\le M_1+c_*C_1+Zt_1=:B_1,
\]
\[
 |c_{ij}|\le M_2+Zt_2+c_*C_2
                  +2\operatorname{sym}(B_1\otimes C_1)=:B_2 .
\]
No inverse of a complex interval containing zero occurs. The directed consumer checks the positivity reserves before accepting a row.

## 3. 实际完整计算

[速度消费者](r508_physical_material_integral/r603_middle_metric_speed.py)以 Ball 算术读取原三个 SHA 固定文件及[新截断曲率](2026-12-08-e68bc6c3-R603-clipped-middle-curvature.mjs)。全部保留闭盒的原正时间权用来主化其实际交集，故端点重叠只扩大上界。得到
\[
 |C|>.457018828705,\qquad
 \operatorname{Re}W>.647639551083,
\]
\[
 \max(|\gamma|,|\gamma_\tau/w|,|\gamma_{\tau\tau}/w^2|)
 <(1.246797\,10^{-7},\ 3.875080\,10^{-7},\ .000736336).
\]
最后这项不是 \(10^{-4}\)；快速 \(\eta\) 列的真实二阶导数已计入，不能只按 \(\xi\) 半径替代。

| 完整中间积分上界 | \(\eta\) | \(\xi\) |
|---|---:|---:|
| \(\int B_1\,d\tau\) | 790.175755 | .157509577 |
| 原基部分脚 Green 权 | 4017.952743 | .359083339 |
| 原基北读出 Green 权 | 9786.412051 | .874608970 |

二阶矩阵（行列顺序 \(\eta,\xi\)）满足
\[
 \int B_2\,d\tau <
 \begin{pmatrix}61619899&2263.293088\\2263.293088&40.189526\end{pmatrix},
\]
\[
 \int\! (\text{原基部分脚 Green 权})B_2\,d\tau <
 \begin{pmatrix}264279328&5154.352528\\5154.352528&90.850113\end{pmatrix},
\]
\[
 \int\! (\text{原基北读出 Green 权})B_2\,d\tau <
 \begin{pmatrix}643697565&12554.308357\\12554.308357&221.281010\end{pmatrix}.
\]
这些带权积分沿用 R603 第一阶恒等式中原基 \(Q_i\)、正 \(H\) 积分和北标签界；它们的数值是完整正价格。将它们用于实际参数路径时，仍须证明所用轨线的共同域及相应 Green 权，不能把基权自动视为新流的一致权。

[实际 run48008481611](https://github.com/Rogerhu12/math-research-public/actions/runs/48008481611)，job147280368092，通过后保存 artifact16143803530（530360 bytes，ZIP SHA256 02923188116d8c01791f6764f0bc02824a951bd07f7561ebd50773a03e89cf9d）。逐闭盒数据、全部原输入及输出 SHA 见[短收据](2026-12-08-e68bc6c3-R603-middle-metric-speed-receipt.json)。原生 pull 在 07:11:33.186186166Z 读到 63f481af623e49065b90a5377baee3647c72f253，两 README blob 均未变。

## 4. 完整迭代中的用途

在整个两脚 Hessian 中，还要加根平台/肩部的 \(T\) 导数、scalar–metric 混合项、两共轭交叉项，以及精确 PDE 中的 \(\beta_i(G_j)_\theta+\beta_j(G_i)_\theta\)。本页没有省略这些项后宣称闭合，也没有断言完整逆像已经装进该参数盒。后续按同一个实际强场及真实相位路径消费这些价格。
