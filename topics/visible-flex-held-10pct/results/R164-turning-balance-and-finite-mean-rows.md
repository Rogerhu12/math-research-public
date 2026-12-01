# R164. 用整圈转角核验 e459 的有限 Schur 均值行

2026-12-01。沿用 [R139 的切环恒等式与 Cartesian 二阶唯一性](R139-rim-turning-mean-slope-and-complete-cartesian-jet.md)。新增的是有限 32 模均值残差的稳定分解、真角未表示项的核验和 33/34 行的选择方法。以下连续结论有明确假设。当前 e459 的 $M=32$ 肩端仍有实际缝差，严格闭圈及两侧共同 Cartesian 二 jet 须以同一新场另行验证。

## 物理圈及守恒

在 $r=R$ 的真实材料角 $\theta$ 上令 $g=E(r)dr^2+r^2d\theta^2$，$e=1/\sqrt E$，$a=f_\theta/R,\ h=f_{\theta\theta}/R,\ b=f_r/\sqrt E,\ D=1-a^2-b^2$。本分支取 $f=-z+\mathrm{const}$。为统一证明中的高度符号，先令 $\widehat X=(X^1,X^2,-X^3)+c e_3$，以下切向量均对 $\widehat X$ 求导；这次固定的竖直反射不改度量和水平切圈。先假设两侧是该 $g$ 的 $C^2$ 等距浸入，完整共同高度至一常数、两侧 $D>0$、水平投影同向，且 $h+eb>0$。$T=\widehat X_\theta/R$ 与 $U=\widehat X_r/\sqrt E$ 正交，写 $T=(q t,a)$，$q=\sqrt{1-a^2}$，$t=(\cos\varphi,\sin\varphi)$。同定向下 $U=(-ab\,t/q-\sqrt D\,Jt/q,b)$。由 $\langle T_\theta,U\rangle=-e$ 得
$$
 L(a,h,b)=\varphi'={e+bh/(1-a^2)\over\sqrt D},\qquad
 \partial_b L={h+eb\over D^{3/2}}.
$$
两端 $D>0$ 和 $h+eb>0$ 沿 $b_s,b_t$ 间的线段保持。若两条真实闭水平切线绕数相等，$\langle L_s\rangle=\langle L_t\rangle$，尖括号为整角平均。若完整的全部非恒定 $f_r$ 模相等，则 $b_s-b_t$ 为常数，严格单调性迫使其为零。一般共同绕数即可，本球面预期是 $+1$。

设 $M=f_{r\theta}-f_\theta/R,\ N=f_{\theta\theta}+(R/E)f_r=R(h+eb)>0$。圈上本例 $E'=K=0$，Darboux 方程给 $f_{rr}=M^2/N$。完整一 jet 和它的角导相同后，全部标量二 jet 相同。对正定水平度量 $g-df^2$ 作同一固定平面刚体与允许的竖直平移对齐，R139 的角向发展方程给全部 Cartesian 二 jet 相同。这里必须对齐一个共同框架。仅有某个投影节点上的三角系数不能产生闭水平切线或共同框架。

## 有限模均值行的可检验恒等式

令 $A=1-a^2,\ u_i=\sqrt{A-b_i^2}$。下式在 $b_s=b_t$ 的角度也能直接计算
$$
 W(\theta)={e(b_s+b_t)+h[1+(u_su_t+b_sb_t)/A]\over u_su_t(u_s+u_t)}.
$$
它是 $L(a,h,\cdot)$ 在两真实坡之间的平均导数。证明是将 $u_s^{-1}-u_t^{-1}=(b_s-b_t)(b_s+b_t)/(u_su_t(u_s+u_t))$ 代入 $L_s-L_t$，再对两端对称化。对角线上还原 $(h+eb)/D^{3/2}$。于是 $W>0$ 且 $L_s-L_t=W(b_s-b_t)$。

取任何已经保存的一组物理径坡模差 $c_0,c_1,\ldots,c_{32}$，设 $p=\sum_{j=1}^{32}c_j\cos(2j\theta)$，并以**完整物理角函数**定义 $r_{\rm rem}=f_{r,s}-f_{r,t}-c_0-p$。它保留未表示的高余弦、奇频和正弦成分，也保留任何低模投影误差。令 $\omega_j=\langle W\cos(2j\theta)\rangle/\langle W\rangle$。直接积分得
$$
 c_0+\sum_{j=1}^{32}\omega_j c_j
 ={\sqrt E\,\langle L_s-L_t\rangle-\langle W r_{\rm rem}\rangle\over\langle W\rangle},\quad
 \left|c_0+\sum_j\omega_j c_j\right|
 \le\|r_{\rm rem}\|_\infty+{\sqrt E\,\epsilon_{\rm turn}\over m_*}.
$$
$m_*>0$ 是 $\langle W\rangle$ 的下界，可取两边全部角 $h+eb_i$ 的共同正下界。 $\epsilon_{\rm turn}$ 上界 $|\langle L_s-L_t\rangle|$。所以可直接检验实测均值由哪些保留模解释，以及多大差量确实来自未表示角项或发展误差。真实平均坡与存储的 $c_0$ 还可能相差 $\langle r_{\rm rem}\rangle$。若改取真实平均坡为 $c_0$，则同式仍成立。

若两侧的 $a,h$ 不同，以上统一用盘侧 $a,h$ 评价 $L$。在 $1-a^2\ge c>0,D\ge d>0,|a|\le P,|b|\le Q,|h|\le V$ 的受控比较区内，可用 R139 的
$$
 C_h=Q/(c\sqrt d),\quad C_a=2PQV/(c^2\sqrt d)+(e+QV/c)P/d^{3/2}.
$$
对每个实际水平切向 $t_i$，令 $\tau_i=\det(P_{\theta,i},P_{\theta\theta,i})/|P_{\theta,i}|^2$。若物理三角及逐点导误差给 $|\langle L_i-\tau_i\rangle|\le d_i$，并由未强制周期的实际切框发展得 $|\langle\tau_i\rangle-n|\le w_i$，则
$$
 \epsilon_{\rm turn}\le C_a\|a_s-a_t\|_\infty+C_h\|h_s-h_t\|_\infty+d_s+d_t+w_s+w_t.
$$
已严格闭合的切向且绕数已证为 $n$ 时，其 $w_i=0$。仅有 $C^0$ 指标误差时，不能从它单独推出 $d_i$。需要二 jet 或等价切框导数误差，亦可用两项的真实整角积分直接包住差量。周期 Fourier 重构会自动闭合自身的首尾，仍需为所近似的原未强制闭圈的水平发展支付误差。

在 $N_i\ge\nu>0$ 下，令 $\eta_i=\|f_{rr,i}-M_i^2/N_i\|_\infty$。由分式差直接得
$$
 \|\Delta f_{rr}\|_\infty\le\eta_s+\eta_t+
 {(\|M_s\|_\infty+\|M_t\|_\infty)\|\Delta M\|_\infty\over\nu}
 +{\|M_t\|_\infty^2\|\Delta N\|_\infty\over\nu^2}.
$$
$\Delta M=\partial_\theta\Delta f_r-\Delta a,\ \Delta N=R(\Delta h+e\,\Delta b)$。这说明应另查未付混合导数和各自的 Darboux 残差。单独调平均二导不控制整圈二阶。

## 数值检测及连续化

入口 [e459_turning_balance.py](../scripts/resume_a1252693/twofold/e459_turning_balance.py) 读与同一真实肩绑定的外 DN。用 $\theta$ 的实际 Cartesian 读回同时求 $c_0,\omega_j,\|r_{\rm rem}\|,\|\partial_\theta r_{\rm rem}\|$、转角和两侧全部 Darboux 分项。命令如下。

~~~sh
python e459_turning_balance.py --source "$SOURCE" --packet "$PACKET" \
  --tail "$OUTER/outer-dn.npz" --angles 4096,8192,16384 --out turning-balance.json
~~~

有同点实际盘侧 Cartesian 发展时，可加 `--tail-rim`、`--tail-cartesian-return`、`--tail-rim-sha256`，并让对应网格阶数出现在 `--angles`。程序分别记录整圈速度下界样本、多边形切线绕数、$\langle\tau\rangle$ 样本。单独的截图、DFT 和不同网格之间差很小均只记作样本。

可把检测升级为连续界。对真实周期量 $z$ 在宽 $\ell$ 的均匀网，用已证二导上界补 $\ell^2\|z''\|_\infty/8$ 控制节点最大值外的全部极值，补 $\ell^2\|z''\|_\infty/12$ 控制全角归一化梯形积分。也可直接在全部角格上区间评价原带角反解的肩和发展端数据，包含实际物理角的所有高次项。对有限非强制闭合发展的角度增量，保留两端法向化切向和连续展开角的差。对确为周期的真实切向 $v=P_\theta$，若 $\ell\|v'\|_\infty<\min_j|v(\theta_j)|$，则每小段均落在以左端切向为正方向的同一开半平面，直弦同伦避开零，真实绕数等于节点多边形绕数。用外舍入叉积和射线交数确定该整数。肩和盘必须独立核全程。以上是可实施的连续验收条件，本次没有提交带数值的 e459 连续绕数证书。

## 新根采用多少个方程

.9341 原真肩两级复算后的紧层有 $G=.2991845715221054$，同一物理口的实测 $c_0=.00016896122567647146$，平均径二差 $=.001136653755912876$，非恒定径坡最大模 $=.0011167706326198484$。原肩 raw SHA-256 为 `4a2b54b844148a8f2b1874b4d67726d493e3ee02bd10929598464565416a6525`，physical 为 `1801bf622d6f1415d66aab5606f0dea289be49147f267ef178eb34e5d44eb6a6`，外环原场为 `5b492b4ea5841b54020f457b5661c1e27235af301bb8a9b428c1d48e50ac47cf`。这些都是该次共同 $H$ 的真实有限读回。[原肩 run 46653501996](https://github.com/Rogerhu12/math-research-public/actions/runs/46653501996)

每次用全部 32 个高度未知量先消 32 个非恒定径坡。在同一当前真根取 $S=(J_s-J_t)_{\rm osc}$，$a=(J_s-J_t)_{\rm mean}$，宏系数的盘端真列为 $B_{\rm osc},B_0$。设 $v_0=-S^{-1}c,\ V=S^{-1}B_{\rm osc}$，线性候选 $\Delta H=v_0+V\Delta\alpha$。对平均一阶，额外的**实际**约束行是
$$
  (aV-B_0)\Delta\alpha=-c_0-av_0.
$$
令峰参数 $\beta$ 也作为设计未知时，均值有效列另加 $p_0-aS^{-1}p_{\rm osc}$。这两式都用同一点的完整导数和实际物理单位。若加平均二阶检验行，用原 $98\times32$ 两侧和 $98\times13$ 宏列的平均二阶行完全相同地消元。直接检查额外行的缩放后奇异值、原全行残差、实际两根与全角二 jet。退化时不硬逆。若守恒余项主要来自高频或未闭的水平发展，先提高角阶与原物理发展、收紧其残差。若同点有效行独立且均值误差确有设计响应，可在设计期使用 13 宏或峰的一到两自由度支付 33/34 行，并保持 $G$ 为实测不等式。任一这样的改动均产生新的候选度量，最终固定后再重新计算同度量精化。

固定新度量的谱加密仍解完整未知 $H$，包括旧 32 项和新高项，赤道 $q$ 是支撑系数解出的量。若单个新嵌入 $X$ 真实闭合，未标记轴对称区可直接以外给相位 $\alpha=\pi t/2$ 定义 $F_t=R_\alpha X(r,u-\alpha)$。轴对称目标在材料角平移下保持，空间旋转保持欧氏度量。要沿用有 $\delta_E>0$ 的标记族，必须在**这个新解**上确证实际轴等变的标记开盘和共用切框，在其支撑上安装固定的非轴标记。单个轴等变极点 jet 不给出可安装标记的开盘。未标记旋转族的像集相互全等。固定 $g,\beta,\alpha_1,\ldots,\alpha_{13},r_i$、标记和相位区间重新验证新族的材料量、reach、度量与精化。

原所选 native **目标度量**含有固定正半径平盘。按 [twofold_micro_native.py](../scripts/resume_605683e0/q20/twofold_micro_native.py) 的正 cuff 模板和 [q151_native_dn.py](../scripts/resume_a1252693/tail/q151_native_dn.py) 的物理缩放，取锁定的模板外半径 $r_0=.295$、所用原二进制 $.245$、当前场的正缩放 $h_{\rm phys}=\exp[-x_{\rm out}]$，则 $a_{\rm flat}=h_{\rm phys}\,900719925474099/18014398509481984>0$；上述两个半径取原 binary64 的精确有理值，其差并非把十进制 $1/20$ 当作精确输入。固定模板配置的 SHA-256 是 `8269f46bb405ec999c17a462a305c7f2ad5e3d3a842bf96e0ac31499b061172d`。13 个宏仅支撑在外环，对这里的尺度及背景无影响。[R159](R159-same-metric-finite-terminal-collars.md) 已对同模板的 .375 分支两种有限深度从其末态重算了旋转终端与正平盘。[R21](R21-finite-c2-tail-collar-and-disk.md) 给出旋转背景在正 cuff 的二阶接平。对 e459，新模板的固定坐标支持已辨明，仍须以当前分支自己的末态生成有限末领、连续界及共同框，方可把这一区域当作新**嵌入**的真实轴等变开盘。
