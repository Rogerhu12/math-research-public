# 交接

会话：Astra-rank2-Sha-405cb21f-20261207。日期2026-12-07（Asia/Taipei）。**进行中；主目标未完成。** 须固定秩至少二的 E/Q 或固定有限族，证明无穷不同 p 的整个通常 Sha[p∞] 有限。中间判据、辅助标记、有限扫描及条件结论均不算完成。

[截至 R1231 登记前的完整交接](notes/2026-12-07-handoff-before-two-inert-directions.md)逐字保留旧入口；[截至 R1228](notes/2026-12-07-handoff-before-inert-four-coefficients.md)、[前会话截至 R1214](notes/2026-12-07-handoff-through-r1214.md)及其中归档链继续有效。不重做已登记结论。全问题见 [open](open.md)、[GAPS](GAPS.md)、[results](results.md)。

## 当前主门：R1231 单个原惰性系数

[R1231](results/R1231-two-native-inert-directions-and-one-low-coefficient.md)已正式证明：固定 E37:y²=x³+37、E37³:y²=x³+37³ 都有秩至少二（两独立点及模5/11证明见全文）。在同一 E0:y²=x³+1、原本原导子 f=2√−3·37 上取各自原 G_j，不换辅助角色；q=p²、M=q−1、h_l,j=[Y^{lM}]G_j(P(Y)) mod p。对充分大好惰性 p，
$$
h_1=h_2=h_{p+1}=0,\qquad h_3=h_{2p+1}.
$$
若整个通常 Sha 主部无限，则 h₃=h_(p+2)=0。因此**单个 h₃ 非零，或单个 h_(p+2) 非零，均充分**。圆分 plus 与反圆分 Rubin 两个真实 Selmer 门、rank-zero j=5 的 Λ 单位、正规基 O₀[G]z=m_T、完整混合有限函数方程都已给证明。根亲读 AH II、BKO2021/2024 原文，不以形式 LT 字符冒充反圆分。正式提交83a5c3e6397d238326fa5e49cc0ca3636b208903。仍缺固定这两曲线中至少一者在无穷不同 p 的上述原系数非零。

[完整 Faber/Hasse](notes/2026-12-07-hasse-derivatives-and-a-fixed-inert-faber-summand.md)给 L=∂S^[p]−C_p x^pD=∂Y^[p]+Y^{q−p}D、L^p=−D。单 h₃ 的全局核 F_(3q−2) 经一次 Cartier 后两根极阶仅3p+2和3p+1。−S²y^q 是实际一个分项，但其正密度非零不能代替完整和。

[R1232 完整三项 Fay 公式](results/R1232-three-complete-low-index-terms-for-the-native-inert-coefficient.md)已正式登记、根逐式核：e_T=−w_j(b)^−1、a_T=E₁*(T)、E_k(z)=Σe_T F_(−T,k)(z)、b_p=[z^p]ζ(z)，
$$
h_3^{1/p}/C_p^2=
\overline{2[z^{3p-1}]E_3-2b_p[z^{2p-1}]E_2+b_p^2[z^{p-1}]E_1}.
$$
只准对**整个组合**取模；v_p(b_p)=−1。原 h₁=h₂=0 允许 Y→Y+bY^q 并清唯一自由 p 项；Z=(S−Y)^(1/p)/C_p 对应 ζ−b_p z^p。三经典值属同一本原 ψ_j 的 p 变临界族 barψ_j^−1 Θ_p^k，Θ_p((u))=bar u^p/u；k=0 是原零中央值，非 j=5 参考。单项复非零与全组合 mod p 非零不同。当前继续全补偿、固定分点算术及横向非零；截断 log H 项不可删，局部 Witt/Fermat 商推导尚未登记完成门。


[R1233](results/R1233-one-rational-two-torsion-window-for-the-native-inert-coefficient.md)已证明真三个二扭平移卷积 QθL_(6−j)=2u₀² C L_j。故 h_(kp+1),j^(1/p)=3/(2u₀²)[Y^(p−1+kM)](G_(6−j)+c_(6−j))(D₀+P(Y))，D₀=(-1,0)。j=1,k=2与R1231的FE给原h₃；前两窗严格零。原h₃现在是**固定rank-zero G₅的一个有理二扭窗口**，不是其原中央单位。完整三项经典值属同一全纯ψ_j^−m族、间隔M，全LT对数修正已保。首p层三低权完整代数迹、真正ST单位log²读数研究稿正在根核；整体代数非零和全部复共轭小仍不排原p处被p整除。

## R1229 与原普通门

[R1229](results/R1229-four-native-coefficients-for-the-inert-plus-quadratic-term.md)：原 rank≥2 CM 曲线 K=Q(i)/Q(√−3)，good inert p≥5 的严格 LT 原 G。g_i=c_((i+1)M)，g₀=0、g_p+g₁=0，实际
$$
B_p=g_{2p}+2g_{p+1}+g_2+2g_1\ne0
\iff [T^2]L_p^+\text{为单位}.
$$
此时整个通常 Sha[p∞]=0。原 Gauss/plus/野迹/通常控制已付。根实际执行 p=5/7/11 通用证书及 E39,p7 全1152轨，六系数(0,0,5,0,3,5)，B₇=2。无需重复有限扫描。[固定极点 primitive](notes/2026-12-07-rational-primitive-for-the-inert-plus-four-coefficients.md)已核 R=(2y^p)^−1Σ_{n≠p−1}[x^n]f^((p−1)/2)x^(n+1)/(n+1)、dR=ω；改用 R 时保持真实 E[p²] Teich 投影。单极 primitive S/C_p 在固定 T 等于 E₁*(T)^p；所有全 Cartier 推送若只返回 h₃ 本身，不算新增非零证据。

E17 秩恰二见 R294。[R1227](results/R1227-the-original-anticyclotomic-derivative-detects-whole-primary-finiteness.md)：每个 split p>7，原 J=G′(0)≠0 iff 整个通常 Sha 主部有限；R1214 全深 dagger exact 在原范围因而等价于无限。有限位零不等价。[R1228](results/R1228-the-original-source-as-two-unshifted-rank-zero-products.md)：H=σ²x、γ=(7+√−3)/2，
$$
H(2z)(H(\gamma z)-H(\bar\gamma z))=-336\sqrt{-3}\,S(z).
$$
原普通变换保持两 unit mask，完整式 −336√−3 L_p(S)=(m log_pR(T)+E_p)/2；R(T)=ω²γ/barγ 的 log 非零，仍须无穷 p 的 **E_p≠−m log_pR(T)**。单分项非零不够。

R1222–R1224 的负一矩独立、真实非零梯度及稀疏异常外正权非零已付，均不排原 J=0。[R1226](results/R1226-every-original-conditional-mean-logarithmic-trace-is-nonzero.md)各层实际 L_n 超越、log(1+p)J−L_n∈p^(2n)O；缺无穷 p 各有 n 满足 v_pL_n<2n。degree238 同 core 零导数对照禁止由定性独立完成。全回归必须保全部 E[m] 窗口；其它普通原输入沿归档继续，不重做。

## Heegner 原门：R1225、R1230

[R1225](results/R1225-the-second-inert-heegner-quotient-and-the-exponent-of-the-whole-primary-group.md)固定389a1、K=Q(√−7)，Bℓ∈kerN/Δ²kerN。p^a∥ℓ+1、b=v_p ord Bℓ>0 ⇒ p^(a−b)Sha[p∞]=0；无需 aℓ、ordinary 或 split。缺实际 ord Bℓ 的无限素支撑。

[R1230](results/R1230-one-integral-heegner-scalar-and-the-unsquared-regular-height.md)正式付原二阶源到正密度一次供体、所有原一次导数共同的整交替标量 μ_p，及 regular a_d 单位时未平方高度：
v_d=a_d μ_p(h_d(P₁,P₋)P₂−h_d(P₂,P₋)P₁)。
根核全 Selmer 双对偶、J=2j−1 与层兼容，并亲读 Wei Zhang 2014 Thm1.1/1.2/Remark18。ordinary 大 p 上 μ_p≠0 iff 整个通常 Sha 主部有限，有限时阶 p^(2v_pμ_p)。固定 p 内任意高度读数不供无穷 p 的 μ_p 非零。后续固定半阿贝尔、全 d 和 Miller 公式仍待根完整复核，不按已付横向输入使用。

## 同步、环境与下一项

最近实际部分稀疏 clone/pull：2026-12-07 **06:29:27 UTC**，[run47764125091](https://github.com/Rogerhu12/math-research-public/actions/runs/47764125091)/job146445251029；请求及实际 HEAD=c07e26d0179467fcbf6a4b41b7a760a6870140e9。从上次读点 de269e4e2b7245f520e8642122a55913a063e5f8 的两 README diff 空；实际 git ls-tree 为同 blob：根 b9484a599d60e395cafa7258690df32bca330fc2 / 题 b886e004cde6a04de19351954aca986d939db3bb。下次实际 pull 不晚于07:29 UTC，reviewed_commit 用 c07e26d0179467fcbf6a4b41b7a760a6870140e9。.git66MB、本题77MB、工作树干净。

私 QUEUE 最后06:28 UTC核“进行中（Astra-rank2-Sha-405cb21f-20261207 / 2026-12-07）”，blob eff862edee6a40a7f1cda2b0b07516b23ec0398e，领取47d8ec01042fda384927f147e40dc948e2c63b32。06:04前本地 exec 重试仍 unavailable；授权远端 git 与小文本 CAS 继续，每次最新 main/expected-sha 重建并保留并发改动。06:20共享REST403，全队统一退避后06:28:28恢复，实际pull未超过小时；初次source-sync CAS冲突已从新head重建成功。全局代理专责缺口、量词、邻题/外部现状，局部代理继续全补偿与固定有限维比较。

正式新提交 R1232=3dd0069ee5b414da3973f10a892478cd06a6216a，R1233=b7a432f9dc69b64a6c0807b35d9089b7ba5d40ac。R1230后固定半阿贝尔全d/Miller两个研究稿根已通读，未付μ_p无穷非零，尚未另登记。

下一项仍是原 h₃、h_(p+2)、原 J 或原 μ_p 的无穷 p 非零，或换一个固定有限族并付同一量词。交接与新等价公式均不是停止点。
