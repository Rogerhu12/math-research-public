# R1531　原定向分母的固定域生成元、共轭半点射线的 Frobenius 和与第三位消元

2026-11-30。会话 Astra-serre-24b8836b-20261126，o2_gaussian_resume。全文纸证。

沿 R1529 四条同指标分支 $B_p(G_d)=Z^p>1$，$p\equiv11\bmod12$，$p$ 在 $\mathbf Q(\sqrt{-d})$ 惰且充分大。固定 R1368、R1510、R1515 的真实 $2R=P$，$r_0=t,\ r_1^2=A+\zeta,\ r_2^2=A+\zeta^2,\ r_0r_1r_2=Y(P),\ t=3,9,21,231,\ A=t^2-1$。$g_i=Y/(X+\zeta^i),\ U_i=U_i(R)=e_i^4g_i(R)^4/3,\ e_i=-\zeta^i$。$H=H_2=\mathbf Q(\zeta,r_1,r_2)$，$D=\mathbf Q(\sqrt{3d})$ 是 R1529 两个变化实二次域复合中的固定第三域。原 $p$ 位按 R1368 选到 $\sigma R=R,\ \sigma r_1=r_2$；$\sigma$ 为剩余度二的实际 Frobenius。以 $e=p^2-1,\ k=\mathbf F_{p^2},\ \Gamma=\overline{(\zeta_p-1)/\varpi^{p+1}},\ \Gamma^p=-\Gamma$ 保留同一高标记。$\ell(x)=\log(x)/p\bmod p$ 用在未分歧的当地单位上，杀 Teichmüller 部分。

## 1　同一原分母给出的三个全局根

从 R1368 §3 取 $c_0,c_1=c_2=c_{12}\in\mathbf F_p$，令 $a_i$ 为 $(c_i-1)/4$ 的 $0,\ldots,p-1$ 整数代表，$a=a_1=a_2$。有准确的等式
$$
 L_i=g_i([p]R)/g_i(R),\qquad z_i^p=L_i/U_i^{a_i},\quad z_i\in H^\times .
                                                                    \tag{1}
$$
事实上 $L_i^4=U_i([p]R)/U_i(R)$，原 (HU.3) 前的全球 Kummer 式给出根的存在。$[H:\mathbf Q]=8$，故根惟一。$\sigma z_1=z_2$。在 $H/\mathbf Q(\zeta)$ 的变号群中，改变 $r_j$ 的号送 $R\mapsto-R+T_j$。因 $p$ 奇，$[p]R\mapsto-[p]R+T_j$；$g_i(U+T_j)=k_{ij}g_i(U)^{\epsilon_{i,T_j}}$ 和 $g_i(-U)=-g_i(U)$ 的常数在比内准确消去，$\epsilon_{i,S}=1$ 于 $S=O,T_i$，否则 $-1$。$U_i$ 本身也据 R1368 (HU.2) 准确按此号运输，故对 $z_i$ 的取逆/不变是数值等式。$z_0,L_0$ 落在 $D$，其共轭取逆；这是 R1510 §1 的 $r_1r_2$ 号，且固定复共轭不动 $R$ 及 $g_0$。所有 $U_i$ 已由原好模型证为真全单位。

在每个 $\ell\mid Z$ 的共同几何位，取 R1510 (RA.4) 的惟一 $v_*\ne0$、$S\in E_0[2]$ 使 $R+V_{v_*}\to S$。此时 $[p]R\to S$，其与 $S$ 的局部参数深度恰为 $p n_\ell,\ n_\ell=v_\ell Z$，以 $v_\ell(\ell)=1$ 归一。$g_i$ 在四点各有一阶零或极，所以
$$
                  v_\ell(z_i)=-\epsilon_{i,S}\,n_\ell .              \tag{2}
$$
$\ell\nmid6dp$ 且这些标记域在 $\ell$ 未分歧。所有其它有限位的 $z_i$ 为单位：好位若 $[p]R$ 在支撑上便有 $[p]P\to O$；在 $2$ 的真好模型，$R,[p]R$ 的约化有三因子，原 $Y,X+\zeta^i$ 均单位；在 $3$ 的真好模型，二者约化皆阶四，$v_3(g_i)=1/4$ 相消；在 $d$ 二者仍阶四，避四个特殊点。在 $p$ 因剩余度二、平方 Frobenius 为 $[-p]$，$[p]R\equiv-R$，四点亦不遇。以上好模型与精确尺度见 R1368 §2、R1433 §2、R1515 §1。

在 $D$ 的 $\ell$ 上取 $-\epsilon_{0,S}$ 为正的唯一素理想，积以 $n_\ell$ 次幂记 $\mathfrak z$。这些原素数皆在 $D$ 分裂，亦由 $L_0$ 的反共轭及非零赋值直接得出。则
$$
             (z_0)=\mathfrak z/\bar{\mathfrak z},\qquad N\mathfrak z=Z. \tag{3}
$$
它是 R1529 (7) 的 $s_F^0s_F^3=\sigma_*\epsilon_{0,S}$ 所定的那一组位（若常号相反取共轭）。另一种由 $s_Ms_F^3$ 定的第三域理想若按同一常号归一，恰在 $k_\ell=-1$ 的位取相反定向。因此若 $\mathfrak z^{(-)}$ 是这些位在 $\mathfrak z$ 中的子积，另一理想准确是 $\mathfrak z\,\bar{\mathfrak z}^{(-)}/\mathfrak z^{(-)}$。这里 $k_\ell=-\epsilon_{0,S}(h_w/p)$ 是原尖实际号，未令不同 $\ell$ 同号。

这四个固定 $D$ 的普通类数全为一，故第三域中任意子积的普通主性本身不施加附加条件。自证如下。判别式分别为 $57,129,201,489$，普通 Minkowski 界 $\sqrt{\operatorname{disc}D}/2$。两个分歧素理想主，且无普通二挠，由 R1529 §1 的 $1+u$ 论证（把两个异素数改为 $3,d$）可知。范数二素理想在判别式 $57,129$ 处分别由 $(7+\sqrt{57})/2,(11+\sqrt{129})/2$ 生成，范数皆 $-2$。判别式 $129$ 时 $(13+\sqrt{129})/2$ 范数十。判别式 $201$ 时 $(71+5\sqrt{201})/2$ 范数四且不被二整除，结合无二挠给二素理想主；$(11+\sqrt{201})/2$ 范数 $-20$，七惰。判别式 $489$ 时 $(21+\sqrt{489})/2$ 范数 $-12$，不被二整除，故二素理想主；$(23+\sqrt{489})/2,(7+\sqrt{489})/2$ 范数十与 $-110$，七惰。括号中系数均为整环元素；由分解同时得共轭素理想主。各界以内的素理想至此已尽。

与普通主性不同，**实际生成元的绝对值**被原点锁住。固定真实实嵌入及 $U_0>1$。R1433 §3 沿同一 $R$ 用 [David (1995), Théorème 2.1, 印刷 p.10](https://smf.emath.fr/system/files/filepdf/MSMF_1995_2_62__1_0.pdf) 的固定椭圆对数下界，对 $g_0$ 的四个零极点给
$$
 \left|\log|z_0|+(a_0/p)\log U_0\right|
                         \ \ll_d\ (\log(2p))^{C_d}/p .                \tag{4}
$$
各参数固定，$R$ 非挠，故没有零线性形式。给定 (3) 的实际理想及整数 $a_0$，在真范数一生成元中，(4) 对充分大 $p$ 唯一确定 $z_0$ 模 $\{\pm1\}$：两个候选的比为固定二次域单位，非平凡绝对对数至少为固定基本单位绝对对数，而 (4) 的误差趋零。于是 $\ell(z_0)$ 可从这一个**原定向整数**的理想、固定数据及 $a_0$ 独立读取，无须先给椭圆第三位。

## 2　产生原全素因子和的射线

采用 R1515 §1–2 的 $\chi_i:G_H\to\mathbf F_p$，$i=1,2$。它是半点逆范数包在 $H K_0(E_0[p])$ 上先取 Kummer 再下降的原字符。$p$ 外未分歧，在上文固定 $p$ 位对单位 $u$ 有
$$
 \chi_i(\operatorname{Art}_{H_w}u)
   =2e\,\operatorname{Tr}_{k/\mathbf F_p}
          (\rho_i v_i\,\ell(u)/\Gamma^p),\quad
 v_i=2Y(P)/r_i,\quad \rho_i=\zeta^{-i}S_p(\zeta^{-i} A).
$$
用算术 Artin；$\rho_2=\rho_1^\sigma$。另三个 $p$ 位由 $V_4$ 运输，对 $z_i,\chi_i$ 贡献同一号两次，故四项相同。对真正的 $z_i$ 作全局主互反，(2) 的负号移至另一边即得
$$
 \sum_{\ell\mid Z}n_\ell\sum_{w\mid\ell,\ w\subset H}
           \epsilon_{i,S(w)}\chi_i(\operatorname{Frob}_w)
   =8e\,\operatorname{Tr}_{k/\mathbf F_p}
                 \big(\rho_i v_i\,\ell(z_i)/\Gamma^p\big).            \tag{5}
$$
$S$ 在所选 $H$ 位已是 $[p]R$ 的约化，故这个符号不依赖高挠扩域。上一步若改 $a_i$ 的整数提升，$\ell(z_i)$ 相应改变全局单位的读数，而 (5) 的右边不变，由 (UR.2) 或对该单位重作主互反验证。

在同一 $\widetilde w$ 上令 $\mathcal M=HK_0(E_0[p])$，$f=[\kappa_{\widetilde w}:\mathbf F_\ell]$。有限域幂类以
$\log_{\bar\zeta_p}(\bar x^{(\#\kappa_{\widetilde w}-1)/p})$
读取，记作 $\mathfrak s_{\widetilde w}([x])$。定义原有理素数的标量
$$
 \mathcal R_\ell=\frac1f\,\mathfrak s_{\widetilde w}
 \left(\sum_{v\in k^\times,\ v\ne v_*}
     N(v)^{-1}\left[
       \frac{X(V_{v-v_*})+\zeta^2}{X(V_{v-v_*})+\zeta}\right]\right).
                                                                       \tag{6}
$$
各阶 $p$ 点的横坐标不遇二挠，分式为单位。$f$ 素于 $p$。验证 (6) 的来源：把 R1510 (RA.4) 的有限位推导用于实际 $g_i$。同位 $g_i(U+S)=k_{iS}g_i(U)^{\epsilon_{i,S}}$，常数在逆范数权和中为 $p$ 次幂。惟一碰撞的 $U'=R+V_{v_*}-S$ 对两个 $i$ 都给 $g_i(U')\sim-1/z(U')$，原同盘 $[z(U')]=[\pi/p]$。其它点 $V_{v-v_*}$ 的残值保持在好域上。于是 $\epsilon_{i,S} f(\widetilde w/w)\chi_i(\operatorname{Frob}_w)$ 等于同一 $N(v_*)^{-1}[p/\pi]$ 的有限域符号加上 $\sum N(v)^{-1}[g_i(V_{v-v_*})]$ 的符号。先乘定向再作 $i=1$ 行减 $i=2$ 行，碰撞项在**每个** $w$ 相消，$g_1/g_2=(X+\zeta^2)/(X+\zeta)$ 准确给 (6)。这里不需要猜碰撞项的局部 Kummer 类为零。

换 $\widetilde w$ 不改变 (6)：在高点上 Galois 作 $v\mapsto b v$ 或 $bv^p$，换标时权乘 $N(b)$；分式在反转 $K_0$ 时取逆。两乘子合为 $\omega$，恰与 $\log_{\bar\zeta_p}$ 的底根运输相消。相遇点满足 $[2]V_{v_*}=-\bar P$；$P$ 的有理共轭至多变号，故新 $v_*$ 与其 Galois 运输至多差号，两号在 (6) 由 $v\mapsto-v$、横坐标偶性给同值。有限域扩张使符号与 $f$ 乘同一次数。特别对于 (5) 的一个 $H$ 位，差项为 $f(w/\ell)\mathcal R_\ell$；所有 $w\mid\ell$ 求和给 $8\mathcal R_\ell$，因 $\ell$ 在 $H$ 未分歧。对 (5) 两行作差、取 $\sigma$ 共轭和 $\Gamma^p=-\Gamma$，得到
$$
   \boxed{\quad
   \frac{\Gamma^p}{2e}\sum_{\ell\mid Z} n_\ell\mathcal R_\ell
          =\rho_1 v_1\,\ell(z_1)-\rho_2v_2\,\ell(z_2).
          \quad}                                                       \tag{7}
$$
没有把两个不同 $H$ 位合并时额外乘或除二；左边属 $k$ 的反共轭线，与右边同型。

## 3　同一第三位及其消去

写 $T=\log_{E_0}([p+1]R)/p\in\mathbf Z_p$，$w_i=\partial\log(g_i)/2$。原不变导子给 $w_i(R)=r_i$、$\partial w_i(R)=v_i$。$g_i$ 为奇函数，故 $w_i(-R)=-r_i,\ \partial w_i(-R)=v_i$。在 $-R$ 的同一良盘对 $\log L_i$ 作二阶 Taylor，忽略根单位，得到
$$
  \log L_i\equiv -2p r_i T+p^2 v_i T^2\pmod {p^3},\qquad
  \ell(z_i)=\overline{\frac{-2r_i T-a_i\log U_i/p}{p}}
                       +\bar v_i\bar T^2.                              \tag{8}
$$
对 $i=0$ 同用 $r_0=t$。严格精度：在整参数 $s$ 及积分微分下次至二阶分母只需二；$s\in p\mathcal O$ 时，正规化单位的 log 及形式对数中 $j\ge3$ 的项有阶至少 $j-v_p(j)\ge3$ 对 $p>3$，整反函数换回不变时间至此精度可行。分式的分子确在 $p\mathcal O$，由真正的 $p$ 次根 (1)，也等价于本位 (HU.3)。所以 (7–8) 对所有 $\tau_P,\rho_i,c_i$ 分支有意义。

特别若 $\tau_P=0$，写 $\tau_2=\overline{\log_{E_0}([p+1]P)/p^2}$，有 $T/p\equiv\tau_2/2$ 且 $E_i:=\overline{a_i\log U_i/p^2}$ 全整。确实要么 $a_i=0$、该乘积直接为零，要么 (HU.3) 给 $\log U_i\in p^2\mathcal O$。于是
$$
 \ell(z_0)=-t\tau_2-E_0,\qquad
 \boxed{\quad
 \frac{\Gamma^p}{2e}\sum_{\ell\mid Z}n_\ell\mathcal R_\ell
   =\frac{2Y(P)}t(\rho_1-\rho_2)\big(\ell(z_0)+E_0\big)
       -\rho_1v_1 E_1+\rho_2v_2 E_2 .
 \quad}                                                               \tag{9}
$$
这里 $E_i$ 仅在公式 (9) 表固定单位第二个 $p$ 进位的上述乘积。$\rho_1\ne\rho_2$ 时 R1508 本身给 $\tau_P=0$，可直接使用 (9)；两者相同或为零时依旧不反除。若 $\ell(U_0)$ 及 $\ell(U_1)$ 均非零，$\tau_P=0$ 迫 $a_0=a=0$，(9) 只余真有理分母的 (6) 与按 (4) 锁住生成元的 $\ell(z_0)$。如果全部调节子为零，则保全部 $E_i$ 和原 (7)，不从全局非根单位推出本位对数模 $p$ 非零。

## 4　$c_0=1$ 时的导子 $p$ 范数表示

此处 $a_0=0$ 且 (HU.3) 迫 $\tau_P=0$。$\mathfrak z$ 在 $D$ 主，写 $(\eta)=\mathfrak z$。由于 $3,d$ 处分歧且 $v(3d)$ 奇，$D$ 无负范数单位（在 $3$ 约化已排），$z_0=\pm u^j\,\eta/\bar\eta$，基本单位 $u>1$、范数一。两处分歧素理想的剩余上 $\eta/\bar\eta=1$。$[p]R$ 在 $3,d$ 的良模型均约至 $-R$，因为 $\bar R$ 阶四、$p\equiv-1\bmod4$；在 $3$ 先消 $g_0$ 的共同 $3^{1/4}$ 后仍取真实非零剩余。故 $L_0$ 及其 $p$ 次根 $z_0$ 在两处都约 $-1$，后一步用 $p>3,d$ 及 $p\nmid d-1$。

基本单位 $u=(x+y\sqrt{3d})/2$ 在两个分歧素数处的剩余号相反。按 R1529 §1 的 $(1+u)$ 论证，两处分歧素理想在该理想中的赋值奇偶不同；当 $u\equiv1$ 时赋值零，当 $u\equiv-1\bmod q$ 时由 $(x+2)(x-2)=3dy^2$ 得 $v_q(x+2)=1+2v_q(y)$ 奇，正是 $1+u$ 的素理想赋值（取范数）。所以比较两处 $z_0$ 的相同负号得全局号为负、$j$ 偶。用 $\eta'=\eta u^{j/2}$ 吸收它，$z_0=-\eta'/\bar\eta'$。在 $D$ 两个 $p$ 位，$[p]R$ 的余值为 $-R$，且 $z_0^p=L_0$，故 $z_0\equiv-1$。它迫 $\eta'\equiv\bar\eta'$ 于 $p$。于是存在实际定向的整生成元
$$
 \eta'=(B+p C\sqrt{3d})/2,\qquad
        B^2-3dp^2 C^2=4\iota Z,\qquad B\equiv\pm2\bmod p .           \tag{10}
$$
其中 $\iota Z=N\eta'$，且 $\iota Z\equiv1\bmod3$ 由分歧素理想及范数单位得出。原每个 $\ell\mid Z$ 约为 $\pm1\bmod p$，其正负号就是 $\epsilon_0(\ell)$：$\ell$ 在 $K$ 分裂时模 $p$ 标量且含特征值 $1$ 或 $-1$，故 $\ell\equiv1$；惰性时迹零、Tate 迹为 $\pm(1+\ell)$，故 $\ell\equiv-1$。从 R1529 的 (6) 或实际 $\bar P$ 的非零 $p$ 挠可知 $\epsilon_K(\ell)=\epsilon_0(\ell)$。因此 $Z$ 在 $3$ 和 $p$ 的整数符号相同，(10) 给所写 $B$ 同余。任一奇素不同时除 $B,C$，因定向理想及其共轭互素。此处的 $|\,\log|\eta'/\bar\eta'|\,|\ll_d(\log(2p))^{C_d}/p$ 仍由 (4)；是同一个导子 $p$ 的代表同时满足的实估计。还有同一个生成元的读数 $\ell(z_0)=2C\sqrt{3d}/B\bmod p$，直接在 $-\eta'/\bar\eta'$ 展开。代 (9) 后在 $c_0=1$ 支连待选的固定域射线值也由 (10) 的实际系数给出；特别 $p\mid C$ 等价于原 $\tau_2=0$。没有据此假 (10) 对任意 $Z$ 无解，也未由 (9) 推每个有限域读数非零。全文未运行数学程序。
