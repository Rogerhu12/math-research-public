# R809　由同一空间标架的两个曲率形式重建真实材料角、全纬位置和两端刚帽

设 $0<a<b$，$m(r)=\sqrt{E(r)}>0$ 固定。物质目标是 $g=m^2dr^2+r^2d\phi^2$。两硬帽的材料位置为 $C_s+sQ_s e_r(\phi)$，$s=a,b$，$Q_s\in SO(3)$；可固定外部世界框。辅助圆 $\psi\in\mathbb R/2\pi\mathbb Z$ 不预设等于材料角。下述公式处理整圈光滑实标架，没有镜面对称或有限 Laurent 假设。取足以交换出现的导数的正则性，例如 $m\in C^1$、标架具有两连续径导以及这些公式所需的三角导；分片场要在接缝核实同一实体所用连续导数。定理不证明指定材料已经有非刚性解。

[R687](R687-global-darboux-frames-with-quantitative-periodic-immersion-reconstruction.md) 在固定材料角上用 $(eP)_\phi-T-rT_r$、自由中心斜率及角原函数重建实体。[R698](R698-two-component-latitude-curl-with-the-actual-signed-binormal-speed.md) 用 $D\cdot T_\phi=-1$ 选取法平面径列再施加真实径长。[R701](R701-actual-material-latitude-reparametrization-and-fixed-radial-mass.md) 用正标量质量根构造材料重标。这里直接以任意世界标架的两个实际联络数求出重标的一阶微分，再同时沿径运输材料角和位置。两标量方程及定向端点积分都是在原固定 $m$ 上。

## 两个一阶条件和完整反向构造

写 $R=(P,T,N)\in SO(3)$，$N=P\times T$。对 $i=r,\psi$ 设
$$
 A_i=P\cdot T_i,\qquad B_i=N\cdot T_i,\qquad C_i=N\cdot P_i .
$$
故 $P_i=-A_iT+C_iN,\ T_i=A_iP+B_iN$。设
$$
 J=-m A_\psi,\qquad z=-m A_r,\qquad
 G=m'A_\psi+m(C_r B_\psi-C_\psi B_r),\qquad
 H=C_\psi-rA_r B_\psi+rA_\psi B_r.                                    \tag{1}
$$
在真实等距面的任意正向辅助材料标记 $\phi(r,\psi)$ 上取 $P=F_{r|\phi}/m,T=F_\phi/r$，则 $X=F(r,\phi(r,\psi))$ 满足 $X_r=mP+r\phi_r T$、$X_\psi=r\phi_\psi T$。混合导数在 $P$ 上的投影给 $\phi_r A_\psi-\phi_\psi A_r=0$，在 $T$ 上的投影利用 $\phi_{r\psi}=\phi_{\psi r}$ 给 $-mA_\psi=\phi_\psi>0$。由此前式即得 $z=\phi_r$。$N$ 分量再给 $H=0$。这些推导不除 $B_\psi$ 或材料坡。

任取这样的周期实标架，外端 $P_b=Q_be_r(\psi),T_b=Q_be_\phi(\psi)$，假设 $m(b)=1$。定义
$$
 \Phi_o=\psi+\int_b^r z(u,\psi)\,du,\quad
 X_o=C_b+bQ_be_r(\psi)+\int_b^r[mP+uzT](u,\psi)\,du.                    \tag{2}
$$
由导数可交换有
$$
 z_\psi-J_r=G,\qquad
 \partial_\psi(mP+r zT)-\partial_r(rJT)=rG T+mH N .
$$
因此
$$
 (\Phi_o)_\psi=J+\int_b^rG,\qquad (X_o)_\psi=rJT+\int_b^r(uGT+mHN).     \tag{3}
$$
若 $G=H=0,J>0$，$\Phi_o$ 每圈增 $2\pi$、严格单调；$X_o$ 每圈周期。令 $F(r,\phi)=X_o(r,\Phi_o^{-1}(r,\phi))$，有 $F_\phi=rT,\ F_{r|\phi}=mP$，得到全部三项度量。所有位置周期、材料角总质量和指定外圈同时来自 (2)，不用另行假设积分常数。反向已由上段证明。在任一真实内圈等距解上若 $m(a)=1$ 且 $P_a=Q_ae_r(\psi+\alpha),T_a=Q_ae_\phi(\psi+\alpha)$，则 $J(a)=1$。与指定内帽的标角/位置只须在同一标记 $\psi=0$ 核
$$
 \Phi_o(a,0)=\alpha\pmod {2\pi},\qquad X_o(a,0)=C_a+aQ_a e_r(\alpha).
$$
因两边 $\psi$ 导数分别为 $1$、$aT_a$，一个标记给全材料圈。$\alpha$ 是辅助标号，不改固定材料帽的平面内旋转；$Q_a,C_a$ 必须使用同一真实世界姿态。若两端还有 $m'=0$ 与 $P_r-zP_\psi/J=0$，则真根的 $F_{rr}=0$，$\ F_{r\phi}=Q_s e_\phi,\ F_{\phi\phi}=-sQ_s e_r$；连同 $F_r=Q_s e_r,F_\phi=sQ_s e_\phi$ 给同一材料的所有六迹，允许真实接圈。单一边场的这些零迹本身不证明两圈间整壳 reach 或全相位。

## 未解时也能使用的同一实体

从真内帽同样定义 $\Phi_i=\psi+\alpha+\int_a^r z,\ X_i=C_a+aQ_a e_r(\psi+\alpha)+\int_a^r(mP+u zT)$。令 $v=X_i-X_o,h=\Phi_i-\Phi_o$，两者在固定 $\psi$ 与 $r$ 无关；选连续同一绕数支。以 $\chi=1$ 靠内帽、$\chi=0$ 靠外帽，令 $X=X_o+\chi v,\ \Phi=\Phi_o+\chi h$。对每侧 $s$ 记 $e_s=\int_s^r G,\ K_s=\int_s^r(uGT+mHN)$，再记 $e=(1-\chi)e_b+\chi e_a,\ K=(1-\chi)K_b+\chi K_a$。则
$$
 \Phi_\psi=J+e,\quad L=(K-rTe)/(J+e),\quad
 F_\phi=rT+L,\quad F_{r|\phi}=mP+\chi'(v-rTh)-(z+\chi'h)L .             \tag{4}
$$
严格正的 $J+e$ 是反标的真实门。故全域三Gram可用 (4) 直接读，或用两个误差列的归一 Frobenius 范数 $b_0$ 给上界 $2b_0+b_0^2$。即使会相消，$v,h$ 也不以任一侧的一个点值代全圈，除非 (1) 真成立；例如 $h_\psi=e_a-e_b,\ v_\psi=K_a-K_b$。由同一 $\Phi$ 与 $X$ 在固定 $\phi$ 的实际全六偏导为
$$
 \nu=-\Phi_r/\Phi_\psi,\quad F_r=X_r+\nu X_\psi,\quad F_\phi=X_\psi/\Phi_\psi ,
$$
$$
 F_{rr}=X_{rr}+2\nu X_{r\psi}+\nu^2 X_{\psi\psi}
   -\frac{\Phi_{rr}+2\nu\Phi_{r\psi}+\nu^2\Phi_{\psi\psi}}{\Phi_\psi}X_\psi ,
$$
$$
 F_{r\phi}=(X_{r\psi}+\nu X_{\psi\psi})/\Phi_\psi
       -(\Phi_{r\psi}+\nu\Phi_{\psi\psi})X_\psi/\Phi_\psi^2,\quad
 F_{\phi\phi}=X_{\psi\psi}/\Phi_\psi^2-\Phi_{\psi\psi}X_\psi/\Phi_\psi^3 . \tag{5}
$$
曲率用此 $F$ 的 $g_F=(dF)^TdF,\ b_F=(F_r\times F_\phi)_{\rm unit}\cdot F_{ij}$。对未解候选直接用 (1) 的联络当其形算子没有根据。若某控制在边界上把完整 $R_s$ 定为所需端帧、$P_r=T_r=T_{rr}=0$ 且 $m'=0$，(2) 在该侧给硬帽全部六迹，不需 $G=H=0$；这只是一个充分端条件。全径取固定硬帽开领并不自动允许准确非轴延拓。真正深材料、中央各实体和所有混对仍须原物理两轴法向、径/角曲率、全径管与宏观支撑门。

## 真实变分和主符号

设空间实旋量 $\xi$ 表示 $\delta R=\widehat{\xi}R$。则逐项
$$
 \delta A_i=-\xi_i\cdot N,\quad \delta B_i=\xi_i\cdot P,\quad
 \delta C_i=-\xi_i\cdot T.                                                \tag{6}
$$
在固定 $m$ 下 (1) 的完整导数由此直接乘积法则取得；没有未列的零阶刚转项。$\delta z=-m\delta A_r,\delta J=-m\delta A_\psi$，实际位置原函数的变分为 $\int[m\,\xi\times P+u\delta z T+u z\,\xi\times T]$ 加各帽位姿差，$\Phi$ 变分为 $\int\delta z$ 加标角差。固定 $\phi$ 还需 $\delta\psi=-\delta\Phi/\Phi_\psi$。可按完整 $\psi$ 拉回来成含正 Jacobian 的真实物质积分，但须声明行的固定标记是哪一个。

去掉公因子 $i$，对实协向 $(s,t)$，两行在局部基 $(P,T,N)$ 的主符号为
$$
 g=(m(C_r t-C_\psi s),m(B_r t-B_\psi s),-m't),\quad
 h=(r(A_\psi s-A_r t),-t,r(B_\psi s-B_r t)).
$$
辅助角的重标在根上给无穷小规范方向 $\Omega_\psi=(B_\psi,-C_\psi,-A_\psi)$。事实上 $g\cdot\Omega_\psi=tG,\ h\cdot\Omega_\psi=tH$。任意标架均有
$$
 (g\times h)_P=-mr(B_\psi s-B_r t)^2-m't^2 .                            \tag{7}
$$
当 $m'>0$ 且为真根时必 $B_\psi\ne0$：若 $B_\psi=0$，由 $H=0$ 得 $B_r=-C_\psi/(rA_\psi)$；代 $G=0$ 得 $m'A_\psi^2=-mC_\psi^2/r$，与 $J>0$ 矛盾。故在每个 $m'>0$ 点的所有非零实协向上，(7) 严格负，两真实物理方向满秩；在紧正曲率子域有统一符号余量。$m'<0$、$B_\psi\ne0$ 的根处，两行的特征为 $B_\psi s-B_r t=\pm\sqrt{-m'/(mr)}\,t$：因为叉积与非零首分量为 $B_\psi$ 的 $\Omega_\psi$ 平行，首分量消失等价全叉积消失。$B_\psi=0$ 处仍由完整矩阵判别，不作上述除法。平坦/变号域、两端条件和全角小除数没有因此取得一致逆。

## 自然父态和数值代表

R799 的实际世界六迹采用 $(F,F_r,F_\phi/r,F_{rr},F_{r\phi}/r,F_{\phi\phi}/r^2)$。在**同一真实材料标记**取 $T=F_\phi/|F_\phi|,\ P=(I-TT^T)F_r/|(I-TT^T)F_r|$。两分母、输入帧的一径一角导和实际 $J,z$ 逐点收费。本工单先反到原真实材料角，再用此角作为新参考标，故新参考 $(\phi_r,\phi_\psi)=(0,1)$，对它的差可直接逐点读。原未改辅助格的已存 $\Phi,\Phi_\psi$ 独立保留；未保存的原全角 $\Phi_r$ 不用平均相位导代替。若保留旧辅助标 $\psi$，用真旧 $\phi_\psi,\phi_r$ 把得到的材料导换到同一 $\psi$，不能用未居中原始 spinor 的 $J$ 代 R799 有限原函数的真实角导。这个 Gram–Schmidt 保留来源方位和真正两切平面，要分别保存原三Gram、全部六迹和新发展物理实体的偏差；它不保存不等距试场的原中心、子午长度或二阶形状。$J\le0$ 时此图的原因与被拒圈必须留下，不丢原态/费用。允许变换全局图或继续旧坐标。

在有限代表中可把同一速度 $z,mP+rzT$ 的值和实际径导在相同正半径标签作三次 Hermite 插值、逐系数精确积分；$\psi$ 以实三角插值及其实际角导表示。这给 $C^2$ 的 $(\Phi,X)$，两侧常数和 (5) 属于**这同一个**实体。节点之间的 $G,H$ 积分等式若用于证书，还要加真实速度到插值的误差；两角/两径加密只是观察。若只迁移两个正切口之间的 ordinary 域，切口须分别以原深帽的同一 $X,\Phi$ 的 $0,1,2$ 径迹（及相应角迹）拼接。例如在正宽 $\delta$ 内放置乘一的端 Taylor 二次修正并用端二阶为零的窗消去，补量取实际导数差并付 $(\delta^{-1},\delta^{-2})$ 的全域代价。切口非刚圈，不能在那里使用刚圈的简化周期及六迹。保留原真实深帽并不把其未付误差提升成零；日后同一 $g$ 的逐级逼近若需消掉固定深缺陷，须把匹配切口延伸入真正 dyadic 胞、给真实无穷余项或直接修正深域。上述范围未消耗原 R799 未自然完成的任何新科学对象，也没有已经通过宏观门的场。

**原 R799 的六迹可在真物质标记恢复。** 若某层的独立已保存读数含真实 $F,F_r,F_\phi,F_{rr},F_{r\phi},F_{\phi\phi}$、$j=\Phi_\psi$、$\Phi$ 及完整均匀辅助角格，令 $d$ 是该层原 $X,\Phi-\psi,z$ 的最高频数。对有限连续定义，$F$、$jF_r$、$jF_\phi$、$j^3F_{rr}$、$j^3F_{r\phi}$、$j^3F_{\phi\phi}$ 均是三角多项式，频数上界依次 $d,2d,d,4d,3d,2d$。例如 $U=jX_r-zX_\psi$，$F_{r\phi}=(jU_\psi-U j_\psi)/j^3$，$F_{rr}=[j^2 U_r-jj_rU-z(jU_\psi-Uj_\psi)]/j^3$。R799 独立格为 $8d+5$，三层皆超过 $8d$。故可在布置过的每个真实径向标签上直接从已保存整圈六迹重建这些完整有号有限分子，由 $\Phi$ 的实际反标及正分母送到同一物质角；该重建属于新的小额转换，不需重复原 Jacobi 矩阵、原形状投影或整个旧曲面求解。分子有界次数的结论指明确有限系数的数学定义，浮点读出还须保存超过各次上限的剩余频、原标签回读差与逆标误差；严格资格需有向包围或同一原函数。

这也允许正切口处使用真实的非三角端函数。在该真切口可同时规定角增量 $\Phi-\psi$ 的零、一、二径迹都为零。由这些整圈条件也有 $\Phi_\psi=1$、$\Phi_{r\psi}=\Phi_{\psi\psi}=0$。这时取 $X_s(\psi)=F_{\rm old}(s,\psi),\ (\partial_r X)_s=F_{r,\rm old},\ (\partial_r^2 X)_s=F_{rr,\rm old}$。仅在切口取 $\Phi=\psi$ 并不强迫 $\Phi_r=\Phi_{rr}=0$；若保留其他真实角迹，须改取 $X_r=F_r+F_\phi\Phi_r$、$X_{rr}=F_{rr}+2F_{r\phi}\Phi_r+F_{\phi\phi}\Phi_r^2+F_\phi\Phi_{rr}$，所有 $F$ 偏导在同一材料标记读。此入口的 `Field.at` 把 $\Phi-\psi$ 三个径迹显式置零，`Surface` 用实际端窗落实三迹，再由 `SewnSurface` 在固定物质角对完整反标端函数补三迹。在两端用其和新实体对应三迹之差乘相应径向 Hermite 端窗，保留它们作为完整反角有理函数（含真实角导），从而与旧材料世界六迹拼接；把这几个函数的有限角采样再作短 Fourier 截断会改变接头，须独立给出真实 splice 误差。即使成分在两侧各自光滑，保留完整一侧的曲率/法向/净空仍须与改变的中央一起检验所有混对。
