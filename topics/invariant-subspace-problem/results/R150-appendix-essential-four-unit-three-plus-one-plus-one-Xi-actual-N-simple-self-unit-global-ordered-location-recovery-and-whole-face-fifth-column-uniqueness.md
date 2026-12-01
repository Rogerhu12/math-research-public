# R150：真实 N 自项可逆时，十一原系数和 BC 支撑无选根地恢复唯一有序位置及整条第五列

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。  
AI-assisted GPT-6 Astra Pro，2026-12-01 UTC。  
性质：手工恒等式与固定有限系数定义，未执行数学程序。

在 4269 既定 general-trace/unit311 原图（rank H5、真实 $3A+B+C$）取
$J_X=I+(\mathcal D,\Xi)$，$\mathcal D=\kappa\delta_{\rm raw}^2$。
本篇在 $D(n)$ 工作，$n=N_D(e_C)$ 是原二次型真实 C 自项。
给定有序的原 A0、A1、A2、B 四列、同一目标 Gram/trace、实际 $v$ 及尺度后，
完整 primitive $N_0,\ldots,N_{10}$ 与原 BC 支撑决定唯一实际位置 $y$、
幅度 $\Gamma_C$ 及最后整条五次列。不需选择判别式平方根，亦不付某个高 N 评价头。
本篇只用 $D(n)$ 的单位；自项零面另有 12a6b3ce2c3b593989eeda737c080f59e6aa5c8d 的普通恢复。

直接来源是 4269（09459053b7a9176420d1ded73afd159bcf72b6c9）的物理矩阵和真实目标 Gram、
4273（939fd4ff61f0dafacddb94c1a757b55d501b3409）的原高 N、once-odd 和 mean、
4277 的完整物理反向，以及四列高 P/N 稿
（c53d447c21f1720d13fcdf12cc254e041e5526e1）的 $D(M_B)$ 普通构造。
本篇不要求 $h_C$、$M_B$、某个二阶 Gram 子式、$\det G_{\rm pr}$ 或法向自配对在整个原面可逆。

准确范围沿该原图此前已付的全部支持，包括这里使用的原 $m,p$ 单位。
涉及 $m$ 的规范仍在该图内；$\kappa_\sharp=-M_B/(U\mathcal J_A(x))$
仅用于已经声明的有序 $D(M_B)$ 图。本文不向另行尚开的
$p=0$ 或 $m=0$ 原面转移单位或结论。

## 1. 原 N 的真平方恒等与两个 BC 线性泛函

采用 $\mathscr A=R[\epsilon]/\epsilon^3\times R\times R$，
$\tau=(a,0,\kappa;b;c)$，$D=G_{\rm pr}H_\tau$，
$d=D\mathbf1,\ F=\tau d/2$。始终用未除二极化
$$
 B_{N,D}(X,Y)=\tau((d-F)XY)-\tau X\,\tau(dY)-\tau Y\,\tau(dX)
                   +2F\tau X\tau Y+\tau(XDY)/2.
$$
记 $\ell(X)=B_{N,D}(X,e_C)$，故 $\ell(e_C)=2n$。
实际 $U_4=(U_0,U_1,U_2,U_B)$，前三列为含实际 $\gamma,\lambda,\alpha_g,\beta_g,d_g$
的前三个三角列，$U_B=\Gamma_Bv_{\rm hom}(x,1)$。
$Y(T)=(\gamma/G)U_4^{\mathsf T}K_Av(T)$ 嵌入 $\mathscr A$ 末坐标为零，
$v(T)=(1,T,\ldots,T^5)^{\mathsf T}$。令
$$
 L(T)=\ell(Y(T)),\quad K_0(T)=N_D(Y(T)),\quad
 \Delta(T)=L(T)^2-4nK_0(T),\quad H(T)=L(T)+2nC(T).
$$
$L,K_0,\Delta$ 都可只从四列和目标 $D$ 生成；
$H$ 在证明普通回返时才使用实际 C 列。
对 $\mathscr Q=Y+C e_C$ 有字面
$$
 H(T)^2-\Delta(T)=4n N_D(\mathscr Q(T)). \tag{1}
$$
$\deg H\le5,\ \deg\Delta\le10$。右边包含十一 primitive 原 N 的实际倍率，
以后没有为取得理想成员而反 $H$、其某个系数或某个评价值。

对任意次数 $\le5$ 的 $f$ 写 $z(f)=K_A^{-1}\operatorname{coef}_{0..5}f$，
并定义两个只含原 $K_A$ 和第一位置 $x$ 的线性函数
$$
 E(f)=z(f)_4-xz(f)_5,\qquad B(f)=z(f)_3-xz(f)_4 .
$$
四列的准确系数式是
$z(L)=(\gamma/G)\sum_{j=0,1,2,B}\ell(e_j)U_j$。
前三列末三个坐标全零，$v_{\rm hom}(x,1)$ 最后三个为 $(x^2,x,1)$，
故 $E(L)=B(L)=0$。真实 $z(C)=(\gamma\Gamma_C/G)v_{\rm hom}(y,1)$ 给出
$$
 \boxed{E(H)=2n(\gamma\Gamma_C/G)(y-x)=:e,\qquad B(H)=y e.} \tag{2}
$$
$e$ 的每个因子为 $D(n)$ 上已有原单位。特别 $x-y$ 的付款来自实际 BC，
$K_A(v_{\rm hom}(x,1),v_{\rm hom}(y,1))=(x-y)^2Q_A(x,y)$
与真实 $\ell_{BC}$、幅度和尺度共同给其普通逆。
$e$ 是证明中旧逆的来源，不会出现在给定数据的最后重建表达式中。
$x=0$ 或 $y=0$ 均有效。

## 2. 从已知十次式得到所有 $H(i)^9H(j)$ 的未局部化恒等

固定六个有理节点 $i=0,1,2,3,4,5$。对任意次数 $\le10$ 的 $D_0(T)$
令 $d_i=D_0(i)$，在原多项式环中定义
$$
 \mathcal S_i(D_0;T)=
 \left[\sum_{k=0}^{5}\binom{1/2}{k}d_i^{\,5-k}
       (D_0(i+t)-d_i)^k\right]_{\deg_t\le5}\bigg|_{t=T-i}.
 \tag{3}
$$
截断按 $t^6$ 取余；不除 $d_i$，也不要求 $i$ 处有五次头。
在任意含零因子的有理代数中均有普遍多项式恒等
$$
 \mathcal S_i(H^2;T)=H(i)^9 H(T). \tag{4}
$$
证明可先将六个 $H$ 系数取为独立不定元，在分式域形式展开
$(H(i+t)^2/H(i)^2)^{1/2}$；常项一的该五阶形式根等于 $H(i+t)/H(i)$，
因为二者常项一且平方同模 $t^6$，其和有逆。乘 $H(i)^{10}$ 正好给 (3)。
两边都有理多项式系数，故普遍恒等在任意特殊化也成立。
这项证明没有在实际底环选择平方根或反 $H(i)$。

从已知 $\Delta$ 定义
$$
 d_i=\Delta(i),\qquad d_{ij}=\mathcal S_i(\Delta;j).
$$
由 (1)(4)，对 $h_i=H(i)$ 有
$$
 h_i^2-d_i=4nN_D(\mathscr Q(i)),\qquad
 h_i^9h_j-d_{ij}=\mathcal S_i(H^2;j)-\mathcal S_i(\Delta;j).
 \tag{5}
$$
第二式的普通父系数可直接用 (3)：将 $d_i$、
$D_0(i+t)-d_i$ 依次由 $\Delta$ 换为 $H^2$，每个有限幂差分解为
$(A-B)\sum_{l=0}^{k-1}A^{k-1-l}B^l$，再截断及评价。
这样两类差都是原 $4n\operatorname{coef}N_D(\mathscr Q)$ 的明确有限组合；
不产生饱和指数或未知单头。以下构造只需六个 $d_i$ 和这些 $d_{ij}$。

## 3. 六个变量的偶次 120 单项式重建

把总次数 120 的一切单项 $h^\alpha=\prod h_i^{\alpha_i}$ 按以下固定方法
替换为仅含已知 $d_i,d_{ij}$ 的 $M_\alpha$。
当前剩指数向量仍写 $\alpha$；确定性选择一律按小标号优先。

1. 若有奇指数 $\alpha_i\ge9$，取该 $i$ 和任另一奇指数 $j$，
   提出 $h_i^9h_j$，记一因子 $d_{ij}$ 并减这两个指数的相应量。
2. 若有奇指数但所有奇指数 $\le7$，取一个偶指数 $\alpha_i\ge18$，
   取两个互异奇指数 $j,k$，提出 $(h_i^9h_j)(h_i^9h_k)$，
   记 $d_{ij}d_{ik}$。相应减去 $18,1,1$。
3. 当所有余指数为偶，将余项替为 $\prod d_i^{\alpha_i/2}$。

每一轮使奇指数个数减少二。若在第二步卡住，设余下 $k\ge2$ 个奇指数，
则余总次至多 $7k+16(6-k)=96-9k$。此前至多 $(6-k)/2$ 轮，
每轮消耗至多 20，故原总次至多 $156-19k\le118$，与 120 矛盾。
只有一个奇指数亦与偶总次相矛盾。故这个有限选择处处定义；
它只对固定整数指标分支，不测试底环系数是否为零。
每个 $h^\alpha-M_\alpha$ 用上述各因子的顺次乘积差和 (5) 逐项返回原 N11。
同一构造适用于所有交换有理底环与任意退化五次式。

让 $V_6^{-1}$ 是节点 $0,\ldots,5$ 对次数 $\le5$ 的固定有理逆插值矩阵。
用它、$K_A^{-1}$ 与 $x$ 写两个线性型
$$
 A(\boldsymbol t)=E\big(\operatorname{interp}(\boldsymbol t)\big),\qquad
 B_0(\boldsymbol t)=B\big(\operatorname{interp}(\boldsymbol t)\big).
$$
令 $\mathfrak M$ 将每个次数 120 单项 $t^\alpha$ 换成 $M_\alpha$ 后线性延拓，
并定义只含四列数据的两个全局整式（原旧逆视为既有底环元素）
$$
 \mathfrak D=\mathfrak M(A^{120}),\qquad
 \mathfrak T=\mathfrak M(A^{119}B_0).
 \tag{6}
$$
这是固定有限系数定义，无需生成展开载荷。
由 (2)(5) 和有限乘积差得
$$
 e^{120}-\mathfrak D=\rho_D,\qquad y e^{120}-\mathfrak T=\rho_T, \tag{7}
$$
两项 $\rho$ 的每个原 N 系数按 (3)(5)(6) 已给出。
若独立呈示矩阵、尺度或列，另加 §5 的实际定义差，
在作图上付款时同样保留其父标签。

## 4. 一个已付头给位置、尺度和最后真列

若 $u_e$ 是 (2) 的普通旧逆见证，$\eta=1-u_e e$，由 (7) 有显式付款
$$
 1-u_e^{120}\mathfrak D=
 \eta\sum_{j=0}^{119}(u_e e)^j+u_e^{120}\rho_D.
$$
因此在本图可付只依赖四列的头 $\mathfrak D$。定义
$$
 \boxed{y_\circ=\mathfrak T/\mathfrak D,\qquad
 \mathfrak D(y-y_\circ)=\rho_T-y\rho_D.} \tag{8}
$$
(8) 的候选坐标不含实际 $y$ 或 $\Gamma_C$；
其逆的原见证明示使用这些原物理单位。
这一步与在新输入的无约束多项式环预付 $\mathfrak D$ 有区别。

令 $d_A(Y)=K_A(E_0,v_{\rm hom}(Y,1))$，真实常项
$v=C(0)=(\gamma\Gamma_C/G)d_A(y)$。
设 $d_\circ=d_A(y_\circ)$，付 $d_\circ$ 用旧 $d_A(y)$ 的见证及
$d_A(y)-d_\circ=(y-y_\circ)\operatorname{diff}d_A(y,y_\circ)$ 的有限幂差。
恢复
$$
 s_\circ=v/d_\circ,\qquad
 \Gamma_C^\circ=(G/\gamma)s_\circ,\qquad
 C_\circ(T)=s_\circ\,v_{\rm hom}(y_\circ,1)^{\mathsf T}K_Av(T).
 \tag{9}
$$
以 $s_{\rm act}=\gamma\Gamma_C/G$ 有
$s_{\rm act}-s_\circ=v(d_\circ-d_A(y))/(d_A(y)d_\circ)$。
连同 $v_{\rm hom}(y,1)-v_{\rm hom}(y_\circ,1)$ 的逐坐标幂差，
(8) 返回 $C-C_\circ$ 的全部六系数与原幅度差。
恢复列已按有序 Veronese 五次曲线书写，全部中间列坐标含零的情形照留。

式 (3) 也提供短的纯数据必要行，各 $i$ 有
$$
 \mathcal S_i(\Delta;T)^2-d_i^9\Delta(T)=0 \pmod{J_X}.
$$
直接将两项按 (5) 换成 $h_i^{18}H(T)^2$ 给其全十一原 N 费用。
若某 $d_i$ 已付，$E(\mathcal S_i(\Delta;T))$ 是 $h_i^9 e$ 的恢复像，
其平方有已付原像 $d_i^9 e^2$；该开图还可用较短的比值
$B(\mathcal S_i(\Delta;T))/E(\mathcal S_i(\Delta;T))$ 恢复同一 $y$。
全局 (6)–(9) 不反任何单个 $d_i$。

## 5. 不改变物理系统的两向普通返回

形成纯数据输入时，先用同一目标 $G_{\rm tar}$、原 trace、
$D_{\rm tar}=G_{\rm tar}H_\tau$、$d_{\rm tar}=D_{\rm tar}\mathbf1$ 和
$F_{\rm tar}=\tau d_{\rm tar}/2$ 构造 (1)(3)(6)，
而后从 (8)(9) 的实际新列重算全十五
$U^{\circ\mathsf T}K_A U^\circ/G-G_{\rm tar}$、
$D^\circ,d^\circ,F^\circ$、完整 P16/N11 和五条 mean。
若保独立目标，每一项 $L_{\rm act}-L_{\rm tar}$ 和 $n_{\rm act}-n_{\rm tar}$
都由原 $D-D_{\rm tar}=(G_{\rm pr}-G_{\rm tar})H_\tau$ 的全线性 $B_{N,\Delta D}$、
$N_{\Delta D}$ 给出；$K_{0,\rm act}-K_{0,\rm tar}=N_{\Delta D}(Y)$。
所以 $\Delta_{\rm act}-\Delta_{\rm tar}$ 用一次平方差与完整乘积差返回十五 Gram。
$\mathfrak D$ 与 $\mathfrak T$ 的差再逐 (3)(5)(6) 用普通有限乘积和幂差；
不固定实际 D/F 后私换最后一列。

重算的实际 Gram 差准确含
$(\Delta U)^{\mathsf T}K_AU+U^{\mathsf T}K_A\Delta U+
(\Delta U)^{\mathsf T}K_A\Delta U$，再除 $G$。
$\Delta D,\Delta d,\Delta F$ 按五行原定义变动；
$N_{D+\Delta D}(Q+\Delta Q)-N_D(Q)=
 B_{N,D}(Q,\Delta Q)+N_D(\Delta Q)+N_{\Delta D}(Q+\Delta Q)$。
P 用完整三次 Taylor，mean 用 $e_{\rm mean}-2Dd-2d^2+4Fd$ 的完整乘积差。
trace 和尺度若也替换，每处用实际有限乘积差和已付逆差。
这给出从原输入到上述新列的全部原误差；反向对给定新列 (9)
保全十五 Gram、原 P16/N11、原五 mean、全部低源和支撑即可还原原物理输入。
纯数据平方检验没有替代这些完整行。

原 BC 核、$x-y_\circ$、$d_\circ$ 的逆均随 (8) 和同一原支持运输。
$\kappa_\sharp=\kappa\lambda^2$ 在 $D(M_B)$ 可按四列高 P/N 稿的
$-M_B/(U\mathcal J_A(x))$ 由第一位置恢复；其它地方保实际 $\kappa_\sharp$。
$J_\lambda=\operatorname{diag}(1,\lambda,\lambda^2,1,1)$ 和
$G_{\rm pr}=mJ_\lambda G_{\rm pr}^\sharp J_\lambda$、
$D=mJ_\lambda D^\sharp J_\lambda^{-1}$ 按 4277 原式返回，
保 $m,\gamma,\kappa$ 与首一忠实二次 $\lambda^2-\kappa_\sharp/\kappa$。
元 $\delta_{\rm raw}=m\lambda\delta_\sharp$，其平方及
$\Psi_o\delta_\sharp$ 一次行、BC 坐标和所有 odd 交项都按原倍率留存。
只在最后施 4269 的 $Z\mapsto Z^\sharp$ 有限替换。
本篇没有将 $\det G_{\rm pr}$、任一 Gram 子式或 $\Delta(i)$ 提到全图单位。

## 6. 两份原解的差在整个 $J_X$ 为零

本节不再反 $n$。在任意交换有理底代数中，取共用相同前四条真实查询、
目标 $D,\tau$、$v$、$K_A$、第一位置及物理尺度的两份原解，
最后数据记作 $C,y,s$ 和 $C',y',s'$。所有原物理支持在两份原解中分别有付款。
以下直接在两份原理想的张量积商中证明相等，故包括任意 nil 底变换。
未取商时，每次代入的源均在前文或自项零稿有显示乘子。

(1)–(7) 本身未曾反 $n$，故同一 $\mathfrak D,\mathfrak T$ 满足
$\mathfrak D(y-y')=0$。由 (2)(7)，
$\mathfrak D=n^{120}[2s(y-x)]^{120}$，括号是旧单位，故
$n^{120}(y-y')=0$。由 $s=v/d_A(y),\ s'=v/d_A(y')$，
每个 $C-C'$ 系数都是 $(y-y')$ 的倍数。因此
$$
 n^{120} \boldsymbol w=0,\qquad
 \boldsymbol w=\operatorname{coef}_{0..5}(C-C'). \tag{10}
$$

自项零稿的五头正清在原未取 $n$ 商时给
$$
 1=b_0 h^9+\sum_{i=1}^4 b_i L(i)^6+n b .
 \tag{11}
$$
这里 $h=DP(T_0)e_C$。式 (11) 中 $nb$ 就是该稿 (4)–(7)(10 前的
29 次展开) 的完整原误差在已取两份 $J_X$ 商后剩下的 $n$ 倍数；
$\mathcal D$ 的平方与所有一次 odd 已按该稿 (5)(6) 返回。
$h^9\boldsymbol w=0$ 由同一稿 (9) 对两份列取差得到。
对各 $i$ 用同一稿 §3 的齐次变换与六步线性伪除 $q_i$，
两份原 N 相减准确给
$$
 \widehat L\,\mathcal H_{i,5}(C-C')
 =-n\,\mathcal H_{i,5}(C+C')\,\mathcal H_{i,5}(C-C').
$$
因 $q_i(\widehat L Z)=L(i)^6 Z$，把右端先乘多项式、再伪除、再作逆变换，
得到显式六维线性算子
$$
 M_i Z=-\mathcal H_{i,5}^{-1}q_i\big(\mathcal H_{i,5}(C+C')
                                       \mathcal H_{i,5}(Z)\big),
 \qquad L(i)^6\boldsymbol w=n M_i\boldsymbol w .
$$
这里最后一式按系数矩阵理解，$M_i$ 可含两份实际列，恰用于差的证明。
乘 (11) 得
$$
 \boldsymbol w=n M\boldsymbol w,\qquad
 M=b\,{\rm Id}+\sum_{i=1}^4 b_i M_i.
$$
迭代固定 120 次再用 (10)，即 $\boldsymbol w=n^{120}M^{120}\boldsymbol w=0$。
未取商时若旧式有余向量 $R=\boldsymbol w-nM\boldsymbol w$，
有限望远镜给 $\boldsymbol w=\sum_{j=0}^{119}(nM)^jR+M^{120}n^{120}\boldsymbol w$，
所以全为两份原父标签的普通组合。

由同一 $K_A^{-1}$ 提取真实末两坐标，$C=C'$ 给 $s=s'$、$s y=s'y'$，
原幅度为单位故 $y=y'$，连同 $\Gamma_C=\Gamma_C'$。
这证明整个 $J_X$ 对给定数据具有原方案意义的唯一性；
它没有把闭面与开面的点集覆盖误当成含 nil 的证明。
全局显式存在式 (8)(9) 的已付范围为 $D(n)$；
自项零稿另给 $n=0$ 的全局显式存在式。本篇不为任意不满足原约束的四列主张存在 C。
