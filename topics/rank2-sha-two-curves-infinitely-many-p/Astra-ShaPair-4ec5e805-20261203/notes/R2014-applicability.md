# R2014 对两条固定合同数曲线的适用性

核读时间：2026-12-03 07:34:26 UTC。只核适用范围，不重做已登记证明。

来源：私库 Rogerhu12/math-research，
topics/bsd-selmer-to-analytic-rank/HANDOFF.md；
results/R2014-original-cm-relative-trace-integral-lambda-kernel-and-bsd-size-bound.md。
本次从提交4235d26f52c4c9c8d7b1f756fb0fd1308c47ae64读取；main的该文件最新history为ca7616873a083f96dc9698b3db543cae39f4a64f。已读HANDOFF、正文首部/§1–2、§4–5和§10及尾部限制；未声称逐行重新审整代数证明。

## 可直接用的部分

R2014的范围包括任意CM E/Q、每个固定素数p。E137和E219均在此范围。没有ordinary、p>3或nebentypus平凡前件；原p=2因素也保留。它不假定母曲线通常Sha[p∞]有限。

先取足够大的圆分层m，使真实MW点群稳定、后续扭曲中心值全部非零。m依E,p；对两曲线可取两阈值的最大值。此后h任意，设M=Q_m、L=Q_{m+h}、
B=ker(Res_{L/Q}E→Res_{M/Q}E)，λ=1−σ。
σ为整个Gal(L/Q)生成元，**不是**相对Gal(L/M)的生成元。实际整群方案B[λ]=E[p^h]。

BF2024 Corollary8经CM modular factors与同源不变性用于原B，给
$$
S_{d,p,h}=\#\Sha(B/\mathbf Q)
=\frac{L(B,1)T_h^2}{\Omega_B\prod_\ell c_\ell(B)},\qquad
T_h=\#E(\mathbf Q_m)[p^h].
$$
两个挠点因子T_h²来自对偶实际点群计算；Ω_B是原Néron周期，包括完整实点体积，不是裸母曲线周期幂。

记b_h=v_pS_h，M_h=Sha(B)[p∞]。原两通常Kummer像交的指数
$$
u_h=\sum_v\log_p[E(\mathbf Q_v):N_{v,h}]
$$
使用对角母点到中间层的原相对范数。原计数返回母曲线：
$$
h\,s_d(p)+\ell_pF[p^h]
\le b_h-\ell_p(\lambda M_h)+u_h
\le b_h+u_h,
\quad F=\Sha_d[p^\infty]/\mathrm{div}.
$$
这是R2014式(5.5)，母有限层挠点e_h已严格相消。

## 对本题准确新增的可选入口

对无穷多个p，若可选d∈{137,219}及h≥1使
$$b_{d,p,h}+u_{d,p,h}<4h,$$
便由本题rank2、通常余秩偶性及(5.5)得s_d(p)=2，完成首阶段G0。不需先以母解析秩恰2作前提。

也可用更弱的精确λ核界
$$b_{d,p,h}-\ell_p(\lambda M_{d,p,h})+u_{d,p,h}<4h,$$
或R2014 §8原整presentation的Smith数据。若两曲线采用共同m,h，联合总量<8h也是一条可选充分条件，但不是本题必须证明的强化。

## 仍未支付的部分

R2014明确没有证明任何曲线/素数必有满足门槛的h，更没有无穷p的门槛。它给了真正的rank0 BSD数量→原usual有限性接口，未给母秩二逆向BSD或G0。

完整B中心值是许多圆分扭曲中心值的乘积，不是母L的一个复首项。全部因子非零只保证S_h为已知有限整数，不给v_p上界。Ω_B、全部Tamagawa和u_h必须保留；u_h只有另证ordinary范数界后才可视作有界常数。

整圆分order归一化损失随h增长，分角色箭头留下E[p^{h−1}]，不能记为固定同源常数。总Sha阶、极大order Fitting理想及完美交替配对也不决定第一λ核长度：§9给相同数据而第一核长度2与2c的有限模，故不能用“rank0辅助Sha有限”省掉指定核。

因此本条属于全局节点(b)的新可用原数量界；后续只有取得足够小的增长率、足够大的λ像或同等强度的原局部范数控制，才会缩短G0。
