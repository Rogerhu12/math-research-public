# R250. 原固定角图中的完整有号 Gram 残差，无须内部逆角求值

**已证明。** R241 的六个有号运输方程可在原固定计算角内直接验证。把残差乘以同一个正因子后，所有角向量都是有限三角多项式的加乘与导数；不必在每个内部径角盒求原角图的逆。这个恒等式保留原方程的对流项和完整高模，适用于 R247 自由赤道或有非零真实初误差的原赤道。它本身不提供尚未计算的整个肩面误差证书。

## 同一个物理标签下的导数

沿用原度量 $g=d\ell^2+r(\ell)^2du^2$，令
$
 u=\xi+\eta(\ell)q(\xi),\quad
 J=1+\eta q_\xi>0,\quad V=\eta' q .
$
$q,\eta$ 是固定参考图的真实函数，不随形状未知量更换。在 $(\ell,\xi)$ 表示一切试场。用下标 $\ell,\xi$ 表示这两个坐标的偏导，则固定物理标签下的导数恰为
$
 {\cal D}=\partial_\ell-(V/J)\partial_\xi,\qquad
 \partial_u=J^{-1}\partial_\xi .
$
这直接来自 $du=J\,d\xi+V\,d\ell$。特别是径向系数插值的偏导不能直接当作 ${\cal D}$。

记 $A=M^2-rr''$、$L=A/N$、$p=M/r$。原始两个 Codazzi 残差仍为
$
 f={\cal D}M-\partial_uL+(r'/r)M,\qquad
 k={\cal D}N-\partial_uM-rr'L-(r'/r)N .
$
假设 $r>0$，$N$ 与零分离。定义
$
 D=Jr^2N^2>0,\quad
 T(z)=r^2N^2(Jz_\ell-Vz_\xi),\quad
 B=JrMN^2,\quad C=Jr^2AN,
$
以及两个有号分子
$
 \begin{split}
 F={}&T(M)-r^2(2MM_\xi N-AN_\xi)+r'B,\\
 K={}&rN^2(JN_\ell-VN_\xi-M_\xi)-r'C-Jr'N^3 .
 \end{split}
$
这里 $K$ 仅是此节分子的名称，不是 Gauss 曲率。直接商法则给
$
 F=Df,\qquad K=D\,k/r .
$
例如 $\partial_uL=(2MM_\xi N-AN_\xi)/(JN^2)$；而 $k/r$ 中的最后一项是 $-r'N/r^2$，乘 $D$ 后恰为 $-Jr'N^3$。

## 六个完整残差的分子

取任意可微试场 $\widetilde e=(a,b,c)$、$\widetilde v=(P,Q,S)$，不要求它们已解投影方程。R241 的原物理方程为
$
 {\cal D}a=Lc-k/r,\quad {\cal D}b=pc+f,\quad
 {\cal D}c=-La-pb,
$
$
 {\cal D}P=LS,\quad {\cal D}Q=pS+c,\quad
 {\cal D}S=-LP-pQ-b .
$
每个残差按左侧减右侧定义。其乘以 $D$ 的六个确切分子依次是
$
 \begin{split}
 {\cal P}_{e,1}&=T(a)-Cc+K,\\
 {\cal P}_{e,2}&=T(b)-Bc-F,\\
 {\cal P}_{e,3}&=T(c)+Ca+Bb,\\
 {\cal P}_{v,1}&=T(P)-CS,\\
 {\cal P}_{v,2}&=T(Q)-BS-Dc,\\
 {\cal P}_{v,3}&=T(S)+CP+BQ+Db .
 \end{split}
$
证明只需将 $DL=C$、$Dp=B$、$Df=F$、$Dk/r=K$ 和 $D{\cal D}z=T(z)$ 代回六式。没有舍弃原高频、以投影行代替原行，或者将不同材料角的导数混在一起。

若 $M,N$ 的最大实际角频率为 $m$，$q$ 的为 $m_q$，试场两组三分量的为 $p_0$，则每个上述分子的角频率至多 $3m+m_q+p_0$。径向偏导不增加角频率，乘法将频率相加。这个保守计数也覆盖与试场无关的 $F,K$。真实 $r,r',r''$ 只依赖 $\ell$，因而不增加角频率。它们仍必须按原物理剖面严格包围；本结果不声称真实径向函数是有限多项式。

## 从整格分子到整个肩面的 Gram 界

在一个真实径区间上，若全角的 $J\ge j_*>0$、$r\ge r_*>0$、$|N|\ge n_*>0$，且各分子的完整绝对上界为 $E_i,W_i$，则可取
$
 \epsilon_e=\frac{\sqrt{E_1^2+E_2^2+E_3^2}}{j_*r_*^2n_*^2},
 \qquad
 \epsilon_v=\frac{\sqrt{W_1^2+W_2^2+W_3^2}}{j_*r_*^2n_*^2}.
$
固定 $\ell$ 时 $J>0$ 给整个圆的双射，故对 $\xi$ 取上确界就是对物理 $u$ 取上确界。沿 $\xi'=-V/J$ 的特征线保持同一个 $u$。因此 R241 的正交运输证明原样给出
$
 A(\ell)=A_0+\int_0^\ell\epsilon_e,\qquad
 B_0(\ell)=B_{\rm init}+\int_0^\ell(\epsilon_v+A).
$
这里 $B_0(\ell)$ 是 $\widetilde v$ 的误差上界，区别于上节代数系数 $B$。将 $\widetilde v$ 的整角区间放大此误差后，代入
$
 w=Q/r+(P^2+Q^2+S^2)/(2r^2),\qquad
 \lambda_\pm=w\pm\sqrt{w^2+(P/r)^2}
$
便得到原 Cartesian 径向发展的整个相对 Gram 谱界。正常分量仍只二阶进入，没有改成较松的 $2|v|/r$ 估计。

对于 R247 的准确归一化自由赤道，左 $M\equiv0$、完整物理平均与由同一个 $N(0,\cdot)$ 定义的真初曲线给真实 $e(0)=v(0)=0$。若数值试场也取零初值，可用 $A_0=B_{\rm init}=0$。对旧指定赤道，R241 的完整初端误差仍必须支付。若为准确平均作全场 $N+d$ 修正，上述所有 $A,D,B,C,F,K$ 都必须使用修正后的同一个 $N+d$。

对实三角多项式 $P$ 的完整角包围，可以使用严格点值和 Bernstein 不等式：若角频率至多 $s$，在 $n$ 个等距节点上的绝对值连同求值舍入误差都小于 $U$，且 $(s\pi/n)^2<2$，则
$
 \|P\|_\infty\le U/[1-(s\pi/n)^2/2].
$
在 $|P|$ 的最大点，一阶导数为零；Taylor 余项和 $\|P''\|_\infty\le s^2\|P\|_\infty$ 证明此式。节点本身的角误差若非零，还须加到最近节点距离的上界中。径向则须对每个完整原区间分别包围系数、剖面和余量；仅在若干径点执行这个角规则不能给整个二维域的结论。

[原六变量与精确谱公式](R241-original-codazzi-residuals-to-the-entire-cartesian-joint.md) · [自由赤道及准确均值](R247-free-equator-from-the-original-normal-curvature-trace.md) · [六个分子的共同算术入口](../scripts/resume_980f70e5/scaled_chart_body_residual.cjs)

入口接受调用者提供的 add/sub/mul，因此可用于精确有理数、严格向外区间或多项式系数运算。普通 binary64 调用只给诊断。源曾与另行直接构造的六个原物理商式，在48组非退化任意精确有理输入上逐分量核等；这里的符号代入才是全输入的证明。尚无未计算的场、原径盒或全族几何被计入本结论。

## 固定参考角上的六变量试场入口

[fixed_chart_signed_body.cjs](../scripts/resume_980f70e5/fixed_chart_signed_body.cjs) 给后验验证构造有限试场。它在固定均匀 $\xi$ 网格求角谱导，把六个左侧 $\mathcal D z$ 改写为 $z_\ell-(V/J)z_\xi$，因此推进时保留全部 $+(V/J)z_\xi$。原 $M,N$ 由传入节点及传入原径导数词作三次 Hermite；若传入 R259 原六阶 dense 字，则全部原 bubble 同时保留，$r,r',r''$ 仍由原剖面入口给出。一般真自由赤道初值为 $e=(0,M(0),0),v=0$；入口保留所有原左 M 字，只有它们确实全零时才用零 e。它不调用内部逆角；原图 $q,q_\xi$ 直接从全部固定参考词求值。传入的全场均值修正一并用于 $N,L,f,k$。

例如在原肩入口的 bodyReader 参数中传入 `fixedChartBody(eq,{hex,rays:512})`，另保留原 `freeGeometry` 参数。回传明写为有限试场，径步、角格和这些点上的 Gram 数不冒连续证。可用 `onCell` 保存自己试场以供上面的完整残差多项式检查；生成数组不入 git。

独立坐标核对使用 $r=1$、参考 $q=-.12\sin(2\xi)$、原退出权 $\eta$，在 $0\le\ell\le.8$ 取 $M=.003\ell\sin2\xi+.0009\ell^2\sin4\xi$、$N=-1+.0018\ell\cos2\xi-.0006\ell^2\cos4\xi$。其起点误差为零，每个固定图系数都是精确的二次径式。与另一个真正固定物理 $u$ 的六ODE逐变量末端比较，64角最大差 $4.572\,10^{-13}$，128角差 $3.221\,10^{-17}$；后者两种计算的 Gram 采样峰分别为 $6.650146322776266\,10^{-7}$、$6.650146322776107\,10^{-7}$。这个交叉核对验证实现中的变图对流与符号，不能替代实际肩场的整格证。
