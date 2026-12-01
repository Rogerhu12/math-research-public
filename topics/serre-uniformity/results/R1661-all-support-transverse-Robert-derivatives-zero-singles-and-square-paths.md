# R1661　满导子各阶椭圆导数在原素数处的纯分歧、零单导数与平方条件

2026-12-01，Astra-serre-24b8836b-20261126，o2_gaussian_resume。取 R1649、1656、1659 的同一秩一分支 $s=4,\beta_F=0,h_0\in p\mathcal O,\mathfrak B_4\ne0$。$E=A_*$、$D=\mathbf Q(E[p])$、$V=E[p]$；$B$ 是 R1620 中原 $\eta=\phi_{*,*}\delta_{p,F_*}R$ 的非零惯性集。$z=\lambda\delta_{p,E}W$ 生成原普通 Selmer，$z_p=\eta_p\ne0$。在各个负位 $\ell$ 的有理未分歧 Tate 商坐标记 $b_{\ell,x}$，$b_\ell=b_{\ell,z}$，原惯性系数为 $r_\ell=3m_\ell a_\ell$。所有 Robert 值共用 R1656 的平滑 $\mathfrak a$ 及原满导子。全文为纸证。

## 1. 多素数导数的另一个当地坐标

允许有限个惰性于 $K$、与 $6p\mathfrak a\mathfrak f$ 互素、在 $E$ 好且 $\ell\equiv-1\bmod p$ 的不同有理素数。在这些位的有理 $H^1$ 分裂成未分歧线 $U_\ell$ 和纯分歧线 $T_\ell$。$T_\ell$ 由 $\mu_p$ 方向上的有理均匀元类生成，限制至 $D_w=K_{(\ell)}$ 是未歧二次基变。在每个 $\ell\in B$ 沿 R1656.6 的实际 $\sigma_\ell,X_w,i_w,\nu$。设 $C$ 是上述素数的一个有限集，以 R1659 §2 同法取 $\mathsf D_C,\kappa(C),K_C$：原 $p\mathfrak f\prod_{\ell\in C}(\ell)$ 的整椭圆单位 $\eta_1(C)$，经 Rubin Definition 8.7 的 Hilbert 90 真下降，得 $\kappa(C)\in D^\times/D^{\times p}$。随后作复共轭号 $(-1)^{|C|}$ 的投影及 $J^{|C|}\iota$，其中 $J=[\sqrt{-d}]$。空集给 $K_\varnothing=z$。R1659 的 CRT 群与 R1659.(D2) 逐个因子用于任意方自由积，故 $K_C$ 在 $p,C$ 外有限，且对 $i\in C\cap B$ 的奇异坐标给
$$
                    t_i(K_C)=\frac{2}{\nu}\,b_{i,K_{C\setminus i}} .
                                                                       \tag{1661.1}
$$
此处 $t_i(x)$ 是真系数，相对于固定 $\phi_*$ 运输的 $i_w$ 及同一个算术驯参数。以下证明在 $C$ 的每个素数处，**完整**局部化属于 $T_i$。

固定 $i\in C$，$D(C)=K(E[p\prod_{\ell\in C}\ell])$。全相对群的 $i$ 因子阶 $h_i=i^2-1$，且正是该因子的全部惯性，其余因子在 $i$ 未歧。在 $D(C)$ 的选定上位，$\kappa(C)$ 的幂类由 $\eta_1(C)^{\mathsf D_C}$ 代表；下降中所除的 $\beta^p$ 在这里是 $p$ 次幂。$\mathsf D_i=\sum_{u=1}^{h_i-1}u\gamma_i^u$，而 $\gamma_i$ 平凡作用在该上位的剩余域。其它 $\mathsf D_\ell$ 先作用得到的仍是单位。因此所得剩余是一个 $h_i(h_i-1)/2$ 次幂，指数被奇素数 $p$ 整除。主单位群为 pro-$i$ 群，所以 $\kappa(C)$ 在该完整局部域是 $p$ 次幂。

现在核其限制核。对于 $\ell\in C\setminus i$，$(i)$ 在 $D(\ell)/D$ 上的 Frobenius 由 $\psi((i))=-i$ 给出，是 $k_\ell^\times$ 中有理剩余子群的元，阶除 $\ell-1$，素于 $p$。因此这些因子合起来的当地未歧次数仍素于 $p$。在 $D(i)/D$，因 $i$ 整除域因子在 $i$ 全驯分歧，唯一的 $p$ 幂次子域正是 $D H_i$，其中 $H_i/K$ 是原 $i$ 射线域中 $M_i=p^{v_p(i+1)}$ 次的子域。这个描述也由 R1656 的 $\{\pm1\}$ 完整 CRT 给出。故 $D(C)/D$ 当地的 $p$ 部分都来自同一个 $H_i$。对于 $D_w=K_{(i)}$，有理均匀元 $i$ 在 $H_i/K$ 当地的 Artin 是一：$(i)$ 为全局主元，在 $i$ 外均为该射线扩张的未歧单位，复位亦无贡献。由局部互反，$\kappa(C)$ 相应的 Kummer 特征在 $D_w$ 经这一驯商分解、在 $\operatorname{Art}(i)$ 为零。这里的 $p$ 次单位根在 $D_w$，可逐个 Kummer 坐标运算。全部 $C$-投影、复共轭及 $J$ 都保持这一性质；回有理底的未歧坐标限制至 $D_w$ 乘二，是单射。遂得
$$
                      (K_C)_i\in T_i\qquad(i\in C).                    \tag{1661.2}
$$
此式同时适用于辅助好素数。原始定义与有限–奇异态射出处为 [Rubin，*Elliptic Curves with Complex Multiplication and the Conjecture of Birch and Swinnerton-Dyer*，§8，Defs.8.1、8.3、8.7、8.9 及 Prop.8.10，印 pp.37–42](https://swc-math.github.io/notes/files/99RubinCM.pdf#page=38)。

## 2. 零读数的单导数全域为零

若 $i\in B$ 且 $b_i=0$，R1656 已给 $K_i=c_i z$。取 R1659 的同一个辅助 $q$，使 $b_{i,K_q}\ne0$。R1659.(D3) 的唯一严格单素类 $Y_i$ 是 $K_{\{i,q\}}-c_iK_q-d_i z$ 乘一个已知非零常数，其 $i$ 惯性非零。由 $Y_i$ 与自身的全局 Weil–Tate 互反，$i$ 外全是零局部配对：$p$ 处类为零，余处为有限条件。故在 $i$ 的双曲平面中 $Y_i$ 各向同性。其惯性非零即迫其未歧坐标为零。由 (1661.2)，$K_{\{i,q\}}$ 的这坐标为零，$z$ 的这坐标亦即 $b_i=0$，所以 $c_i b_{i,K_q}=0$。由真 $q$ 检测得 $c_i=0$。结合 R1656.3 的非零惯性方向，得到
$$
       K_i=0\ {\rm in}\ H^1(\mathbf Q,V)\ \Longleftrightarrow\ b_i=0 .
                                                                       \tag{1661.3}
$$
因此 R1659.(D3) 只须以 $K_{\{i,q\}}-d_i z$ 校准；$d_i$ 仍由该二导数在原本位的真实有限值确定。没有在 $b(i)=\infty$ 时反除任何不可逆数。

## 3. 全部子集的带符号关系与本位平方

若 $C\subseteq B$，对 $K_C$ 与 $\eta-z$ 取全局配对。其 $p$ 位严格消失。在 $i\in C$，由 (1661.2)，只剩 $t_i(K_C)$ 配上原 $-b_i$，在 $j\in B\setminus C$ 只剩原 $r_j$ 配上 $b_{j,K_C}$。其它位同有限条件。所有 $D_w/\mathbf Q_i$ 限制均乘二，配对本身为对称型。与原 (1656.5) 同一局部符号遂给
$$
     \frac{2}{\nu}\sum_{i\in C} b_i b_{i,K_{C\setminus i}}
                 =\sum_{j\in B\setminus C} r_j b_{j,K_C}.              \tag{1661.4}
$$
这是一组有相同 $r_j$ 的真实幂剩余条件。$C=\varnothing$ 恢复原主互反行，单元素恢复原平方行。

所有 $K_{C,p}$ 本身都各向同性：除 $p$ 外，在 $C$ 处用 (1661.2)，其它各处用有限条件，自杯积全为零。设 $\langle\ ,\ \rangle_p$ 用原 $\mathbf F_p$ 值局部不变量。取实际常数 $\alpha$，使 R1656.7 中 $\langle z_p,K_{i,p}\rangle_p=\alpha b_i^2$：其值等于负的单个均匀元线与算术 Frobenius 未歧线的配对归一，乘 $2/\nu$（所有原位共用相同的 Weil 乘子），故 $\alpha\ne0$，即使原 $b_i$ 全零也可由此直接定义。设 $i\in B\setminus C$。$K_C,K_{C\cup i}$ 在共同的 $C$ 各位同在分歧线，各处贡献均零。其互配只在 $p,i$ 可能非零，故对每一原指标有
$$
          \langle K_{C,p},K_{C\cup i,p}\rangle_p
                              =\alpha\, b_{i,K_C}^{\,2}.                \tag{1661.5}
$$
量 $b_{i,K_C}$ 是 $i$ 处未歧值，由满导子原乘积可读取，且 $i$ 在组成 $H_j$ 的 $p$ 射线各层全裂。以第二各向同性线上的 $\mathcal U_p$ 归一至 $\langle z_p,\mathcal U_p\rangle_p=\alpha$。若 (1661.5) 的右端非零，两端 $K_{C,p},K_{C\cup i,p}$ 非零且分属两条不同的各向同性线；用各自的 $z_p,\mathcal U_p$ 表示的系数之积就是 $b_{i,K_C}^2$。

## 4. 原分母素数次序的检验

在 $p$ 外，$\eta$ 与 $K_B$ 在 $B$ 处同属 (1661.2) 的同一分歧线，余处同为有限。故 $\langle K_{B,p},\eta_p\rangle_p=0$，即 $K_{B,p}\in\mathbf F_p z_p$。这一步使用原 $\eta$ 的真实支撑及 $z_p=\eta_p\ne0$。给同一 $B$ 任选排列 $(i_1,\ldots,i_s)$，记 $C_j=\{i_1,\ldots,i_j\}$、$b_j^*=b_{i_j,K_{C_{j-1}}}$。

* $s$ 奇时，每个这样的排列必须有 $b_j^*=0$。否则沿 (1661.5) 从 $z_p$ 开始交替换线，终点在第二线上非零，违反原端点。在子集有向图中至少有 $s$ 条不同的零边：固定任一循环次序，从各个起点顺序取到整集给 $s$ 条边不相交的路径；每条边所加的元素及其前驱集合大小唯一决定该循环路径的起点。
* $s$ 偶时，若某一排列的全部 $b_j^*\ne0$，其终点有准确的非零平方坐标
$$
        K_{B,p}
          =\left(\frac{b_2^* b_4^*\cdots b_s^*}
                        {b_1^* b_3^*\cdots b_{s-1}^*}\right)^2z_p .
$$
这是连续使用 (1661.5) 的标量积。若多条排列均无零边，其该比的平方须一致。没有保证存在此种排列。

本篇只对同一个已给的原 $Z$、$B$ 与实际满导子读数给出上述条件。它不从辅助素数的存在断言任何新素数整除该分母。

## root 独立核验

主会话与 o1_theta_resume 分别全文纸核。先在实际 $D(C)$ 上使用已下降的 $\kappa(C)$ 与字面单位导数相差 $p$ 次幂，完整惯性因子的系数和为 $h_i(h_i-1)/2$，故该上位确为 $p$ 次幂；不是只知原幂类不变。其它因子的 Frobenius 是有理剩余标量，阶素于 $p$，所以当地唯一 $p$ 次子扩张来自原 $H_i$。由主互反的 $\operatorname{Art}(i)=1$ 读到的是全部 Kummer 特征的均匀元值，从而把完整局部类放在固定 $T_i$，未遗漏一个未歧补项。

单素严格类的全局自杯积只剩 $i$，奇特征下双曲型与非零惯性迫其未歧槽为零。这正消去 $c_i$，但不消去 $p$ 位的 $d_i$。全部子集的相邻配对在共有支撑都因纯分歧而消，剩余一位的尺度仍是原 $2/\nu$；$\alpha$ 可由共同的当地配对直接定义，因此全部 $b_i=0$ 时亦不反除零。两个变量的 Weil–Tate 型为对称型，边公式不另添交替号。

末端使用原 $\eta_p=z_p$ 及其整个实际奇异支撑，迫 $K_{B,p}$ 在有限线。由非零边逐次换线得到奇数路径断点，循环旋转的各路径确边不交；偶数情形逐次用相邻系数之积为平方，给正文显示的交错平方比。原集合上是否有无零路径仍未取得，此条件不替代 Serre 一致性完成标准。无数学程序。
