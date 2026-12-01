# R150：整 Xi 面两条实际 second-Gram 头的普通单位覆盖

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。  
AI-assisted GPT-6 Astra Pro，2026-12-01 UTC。  
性质：已证明的局部代数排除，使用一次完整精确有理计算。普通 Hilbert 空间不变子空间主问题仍未解决。

## 1. 定理

在一般 trace、rank H5、真实 $3A+B+C$ 的原呈示中取
$$
\delta=r_{\rm raw}-(v/u)w_{\rm raw},\qquad
\mathcal D=\kappa\delta^2,\qquad J_X=I+(\mathcal D,\Xi).
$$
采用 4269、4280 保持实际 $Z=\kappa p/m$ 时同一原 profile 的两条头
$$
 M_B=\frac{US_*}{2Z}-h_*,\qquad M_C=\frac{WS_*}{2Z}-j_* .
$$
原支撑及其已付普通单位见证均随原呈示。则
$$
\boxed{J_M:=J_X+(M_B,M_C)=(1).}
$$
因而在原环模 $J_X$ 后，两条头共同生成单位理想。其谱由 $D(M_B)$ 与 $D(M_C)$ 覆盖，此结论包括非约化结构。定理只在上述 $\mathcal D=\Xi=0$ 的同一原范围给出两图覆盖。两个开图各自仍待研究。

以下式号带“输入”者指
[4288 的原输入证明](../notes/2026-12-01-unit311-common-M-actual-three-means-S32-input-8542.md)，
blob 2533fef7ffbbcc87dd984e39322dff0813d986e8。
4284 的原平方父证明 blob 为 baa3f4767f752bcae098f9acc567a319274cee85，
4280 的实际两头证明为 5a5b1e7ee147afe677fbabd9db1d5a428ec3a245，
4269 的固定核、五列与物理尺度证明为 09459053b7a9176420d1ded73afd159bcf72b6c9，
4266 的整 Xi profile 证明为 50eea3e6063ea276eaeda99f5ddf0fa5c8ca678f。
下文以 $K(r,Z)$ 表示纯权多项式；物理双线性核始终另记 $K_A$。

## 2. 五个计算源和六个实际父行

记 $U=u/m,\ W=v/m,\ \omega=V/m^2,\ r=\omega/Z,\ q=1-Z=bU+cW,\ a=1-b-c$。
在 even 基 $\eta=\epsilon^2/\kappa$ 下 $\tau\eta=1$。取实际
$e=S/(2Z),\ g=a+e,\ T=bc\ell,\ f=g+T,\ \sigma=U+W,\ \pi=UW$。
设 $H_B=h-eU,\ H_C=j-eW$。4284(4) 给
$$
 H_B=-M_B+\varepsilon_h-U\varepsilon_S/(2Z),\qquad
 H_C=-M_C+\varepsilon_j-W\varepsilon_S/(2Z).
$$
把 even 的 $h,j$ 改为 $eU,eW$ 所得 $D_M$ 正是输入(3)。
它仍有 $\epsilon$ 对角 $-2Z$。其
$d=D_M1=(1,0,g(1+Z)-a;B;C)$，
$B=gU+c\ell,\ C=gW+b\ell,\ f=\tau d/2$。
原 even 的 $\Delta d=(0,0,bH_B+cH_C;H_B;H_C)$，
$\Delta f=bH_B+cH_C$。
两 simple 查询取 $g_B=(U,0,eU;0;\ell)$，$g_C=(W,0,eW;\ell;0)$。
原 simple mean 和 weighted mean 为
$$
 E_i=\tau(g_i^2)-2(D_Md)_i-2d_i^2+4fd_i,\qquad
 E_\Sigma=\operatorname{tr}(D_M^2)-4\tau(d^2)+8f^2 .
$$
同一次矩阵形成给出输入(7)–(11)的完整对称式。取
$E_L=E_B+E_C,\ E_0^{\rm lin}=-WE_B-UE_C$；
用旧单位 $U-W$ 可由
$UE_L+E_0^{\rm lin}=(U-W)E_B$、
$WE_L+E_0^{\rm lin}=-(U-W)E_C$ 回到两条原行。
矩阵 trace 中 $(-2Z)^2$ 已计入。

取恢复值（下标 $0$）
$$
 g_0=3/r,\quad f_0=1-Z-r/4,\quad T_0=f_0-g_0,\quad
 a_0=3(4+4r-2rZ-r^2)/(4r^2),
$$
$$
 \sigma_0=2+Z(5-r)/T_0,\quad
 \pi_0=\sigma_0^2-2\sigma_0+2rZ-2rZ^2/T_0,\quad n_0=1-a_0.
$$
令 $t=4rT_0,\ \Pi_n=t^2\pi_0,\ D_n=t^2(\sigma_0^2-4\pi_0)$，
$E_n=16r^4t^2(n_0\sigma_0q-n_0^2\pi_0-q^2)$。
均为输入(15)的整多项式。
恢复 $\ell_0=4r^3tD_n/E_n$。
以下三条 mean 父行指将其完整对称表达在这些恢复值处评价所得值。
第四个有理父行是实际二阶矩定义差
$$
 E_V=\sigma_0q-\pi_0(1-a_0)-2(1-rZ).
$$
记 $C_d=8r^4t^3E_n^2$，
$S_o=rZt\Pi_nD_nE_n$。两纯权多项式为
$$
\begin{aligned}
 P&=32r^2Z^2+4r(r^2-12r+66)Z-3r^4+20r^3-28r^2+24r-96,\\
 K&=16r^2Z^2+2r(5r^2+28r-136)Z+r^4+8r^3-52r^2-16r+96.
\end{aligned}
$$
五个整分子依次是
$$
 (N_0,N_1,N_2,N_3,N_4)
 =(K^2,C_dE_V,C_dE_L,C_dE_0^{\rm lin},C_dE_\Sigma).
$$
真实次数依次为 $8,32,32,33,32$，$\deg S_o=26$。
输入§5逐行给清分母的正幂。$P$ 是环境的另外一条原父行。

## 3. 精确成员回执及完整普通恒等式

取输入(25)–(28)的 $A_r,H_r,B_r,C_r$ 以及
$L=P-2K,\ u_*=A_rH_r+2B_r-L,\ v_*=4A_r^2-2u_*$。
由 $R_8=u_*P+v_*K$ 得到
$$
 R=R_8^2/81=R_P P+R_K K^2,\qquad
 R_P=(u_*^2P+2u_*v_*K)/81,\quad R_K=v_*^2/81.
$$
保留 $PK$ 项。$R$ 首一16次，$c_0=R(0)=44160^2/81$。
$e_r=-(R-c_0)/(rc_0)$ 是多项式。沿输入(28)把
$Z^2+e_r^2(P-32r^2Z^2)/32$ 的两个低次 $Z$ 系数模首一 $R$ 短除，
得到
$$
 \overline P=B_P P+B_R R,\quad B_P=e_r^2/32,\quad
 B_R=(2-R/c_0)Z^2/c_0-Q_{\rm bar}.
$$
$Q_{\rm bar}$ 是这两项短除的商。于是在
$\mathbb Q[r,Z]/(R,\overline P)$ 的两个 $Z$ 块上各保十六个 $r$ 幂，
共32个基元 $m_j$。这里未约化，亦未按 $S_o$ 先行局部化。

对全部 $5\cdot32$ 原列，精确短除给
$$
 N_i m_j=C_{ij}+Q^R_{ij}R+Q^P_{ij}\overline P.
$$
对实际 $S_o$ 的32条逐次乘法边，记余项为 $T_k$，
$T_0=1$（本段只将 $T_k$ 用作余项），每步
$S_oT_{k-1}=T_k+J_k^R R+J_k^P\overline P$。
从零开始令 $H_k^\bullet=S_oH_{k-1}^\bullet+J_k^\bullet$，则
$S_o^{32}=T_{32}+H_{32}^R R+H_{32}^P\overline P$ 是多项式恒等式。
程序核了全部160列、实际 $S_o$ 在32个基上的乘法表以及完整32条边。
列矩阵秩32，整数行变换395项，解得 $\alpha_{ij}\in\mathbb Q$。
令 $c_i=\sum_j\alpha_{ij}m_j,\ Q_\bullet=\sum_{i,j}\alpha_{ij}Q^\bullet_{ij}$；
实际回传核对了整多项式
$$
 T_{32}=\sum_i c_iN_i-Q_R R-Q_P\overline P.
$$
令 $h_R=H_{32}^R-Q_R,\ h_P=H_{32}^P-Q_P,\ h=h_R+h_PB_R$。
逐项相合即给出六父恒等式
$$
\begin{aligned}
 S_o^{32}
 ={}&(h_PB_P+hR_P)P+(c_0'+hR_K)K^2\\
 &+C_d(c_1E_V+c_2E_L+c_3E_0^{\rm lin}+c_4E_\Sigma).
\end{aligned}
\tag{1}
$$
此处 $c_0'=\sum_j\alpha_{0j}m_j$ 特记撇号，以别于非零常数 $R(0)$。
六个 cofactor 都在 $\mathbb Q[r,Z]$，程序保存其有限加减乘有向无环图；
其身份由上述局部多项式等式及有理系数原列求和逐步推出。
除法的 pivot 均为有理常数。即使某行最终 cofactor 为零，该行的形成与32列检验仍已完成。

## 4. 从六父回到原呈示

用 $\varepsilon_z=z-z_0$ 表示五个 $z=a,g,f,\sigma,\pi$ 的实际差；
其普通源逐条是 4284(8)–(19) 的原 $P_2/P_0/N_0/E_0/N_2,\Xi$、真实 BN、
两条 $M$ 及实际 $D,F$ 差。特别 $T-T_0=\varepsilon_f-\varepsilon_g$。
以下逐项说明式(1)的父值。

1. 由 4284(20)–(22)，
   $P=(8rT_0^2/Z^2)\{2p_0-(Z-1)\varepsilon_\pi-2(1-\omega)\varepsilon_\sigma\}$。
   这里 $p_0=P_0/m^3$ 是原低源。
2. 由 4284(24)–(30)，$Z^2N_{0Y}=H_4^*+R_Y$，
   $R_Y=\varepsilon_{4M}-e^2n_0^{\rm src}
       -eZ\{-\xi+(2g-1)e_0^{\rm src}/4\}-Z^2\mathcal E_Y$；
   其中 $n_0^{\rm src},e_0^{\rm src}$ 是原 $N_0,E_0$ 的模型值，
   $\mathcal E_Y,\varepsilon_{4M}$ 是 4284(26)(27)的完整极化差与 profile 差。
   故
   $$
   K^2=\left(32r^3/(3Z^2)\right)^2
    \bigl((H_4^*)^2+2H_4^*R_Y+R_Y^2\bigr).
   $$
   原 $H_4^*=I_4+\Xi A_4+\delta B_4$ 只在平方时从 $\mathcal D=\kappa\delta^2$
   及已付 $\kappa$ 普通返回。一次 $\delta B_4$、真实 $N_4$ 的一次 odd
   与全部交叉项均保留。整个证明只消费 $K^2$。
3. 原 $V=m^2-(bu^2+cv^2)/2$ 给
   $E_V=-q\varepsilon_\sigma+(1-a)\varepsilon_\pi-\pi_0\varepsilon_a$。
   若外呈示把 $V$ 列为独立变量，另加
   $2\{V-m^2+(bu^2+cv^2)/2\}/m^2$ 这个原定义差。
   外层自由 $a,Z$ 同理先保 $a+b+c-1,Z+bU+cW-1$ 两条原定义。
4. 两 simple 和 weighted 的父项分别取原 $E_B+E_C$、
   $-WE_B-UE_C$ 及原 $E_\Sigma$。从实际 Gram 到模型，令
   $\Delta d=\Delta D\,1,\ \Delta f=\tau(\Delta d)/2$，$\Delta g_i$ 为相应查询差。
   每条 simple 的实际值减模型值是
   $$
   2\tau(g_i\Delta g_i)+\tau((\Delta g_i)^2)
   -2(D_M\Delta d+\Delta Dd+\Delta D\Delta d)_i
   -4d_i\Delta d_i-2(\Delta d_i)^2
   +4f\Delta d_i+4\Delta f\,d_i+4\Delta f\,\Delta d_i .
   $$
   weighted 的同向差是
   $$
   2\operatorname{tr}(D_M\Delta D)+\operatorname{tr}(\Delta D^2)
   -8\tau(d\Delta d)-4\tau((\Delta d)^2)+16f\Delta f+8(\Delta f)^2 .
   $$
   even 的 $H_B,H_C$ 用§2的显示见证；剩余 odd 的线性 trace 由 even/odd
   分块为零，二次项将原三 odd 恢复式完整相乘，得到原一次误差的乘子及
   $\delta^2=\mathcal D/\kappa$。一次 odd 余源保在原呈示中。
   原质量、Gram 与 trace 若另有独立定义，取同一定义差。
5. 上一步仍给 actual 权处的对称式。令
   $E=n\sigma q-n^2\pi-q^2,\ n=1-a,\ D_w=\sigma^2-4\pi$，
   所有 $\ell=(f-g)D_w/E$。对上一项三个函数任一 $F$，$N_F=E^2F$
   是 $a,g,f,\sigma,\pi$ 的多项式。按此顺序逐变量望远镜差，记其有限差商为
   $\Gamma_z$。从 actual 减 rec 的准确值是
   $$
   \sum_z\varepsilon_z
    \left\{\frac{\Gamma_z(N_F)}{E_{\rm act}^2}
       -\frac{N_{F,\rm rec}(E_{\rm act}+E_{\rm rec})\Gamma_z(E)}
                  {E_{\rm act}^2E_{\rm rec}^2}\right\}.
   $$
   $\Gamma_z$ 逐项用 $X^d-Y^d=(X-Y)\sum_{k<d}X^{d-1-k}Y^k$。
   扣除上一步和这一步的两个差就得到式(1)中的恢复父行。
   所需逆只在两个端点，来源见下一节。

## 5. 六支持、正清及普通 1

$r=V/(\kappa p m),\ Z=\kappa p/m$ 的单位来自原 $V,\kappa,p,m$。
$t=4rT_0$ 来自 $T=bc\ell$ 和 $T-T_0$，
$\Pi_n=t^2\pi_0$ 来自 $UW$ 和 $\varepsilon_\pi$。
$D_n=t^2D_{\rm rec}$，其 actual 父为 $(U-W)^2$，
$D_{\rm rec}-D_{\rm act}=-\varepsilon_\sigma(\sigma_0+\sigma)+4\varepsilon_\pi$。
$E_n=16r^4t^2E_{\rm rec}$，其 actual 父为 $bc(U-W)^2$，
$$
 E_{\rm rec}-E_{\rm act}
 =\varepsilon_a\{q\sigma_0-(n_0+n)\pi_0\}
    -nq\varepsilon_\sigma+n^2\varepsilon_\pi .
$$
依此顺序，若 $1-e_A A_{\rm act}=\eta_A$，则
$1-e_A A_{\rm rec}=\eta_A+e_A(A_{\rm act}-A_{\rm rec})$。
设六因子依次为 $s_i$，各自的普通单位见证为 $1-e_i s_i=\eta_i\in J_M$；
乘积的见证明确为
$$
 e_S=\prod_i e_i,\qquad
 E_S=1-e_SS_o=\sum_i \eta_i\prod_{k<i}e_ks_k\in J_M .
 \tag{2}
$$
正幂的见证同样是有限几何和。这一顺序先付两个端点，才取§4的两个逆。

原尺度正清也可给统一指数。每个原列的两个短除商总次数至多47，
每个实际 $S_o$ 乘法边的局部商至多40（输入§10.1按两个首一除式逐步计数）。
因此 $H_{32}^\bullet$ 至多 $31\cdot26+40=846$ 次。
$B_R,B_P,R_P,R_K$ 次数分别至多 $18,30,12,8$，新六个 cofactor
总次数均至多876。置 $w=\kappa p m$，代
$r=V/w,\ Z=(\kappa p)^2/w$，$w^{900}$ 正清这次全部新 cofactor；
左端恰是
$$
 w^{900}S_o^{32}=w^{68}(w^{26}S_o)^{32}.
$$
六个旧父的分母由§4及原父证明逐一清除。具体若某正清给
$d^kX\in J_M,\ 1-ed=\eta\in J_M$，则
$X=e^k(d^kX)+X\eta\sum_{j=0}^{k-1}(ed)^j$ 是相同原呈示中的恒等式。
逐层使用这个式子也处理已付 $w$ 的正幂。于是式(1)普通返回
$S_o^{32}\in J_M$，式(2)进一步给
$$
 \boxed{1=e_S^{32}S_o^{32}
        +E_S\sum_{j=0}^{31}(e_SS_o)^j\in J_M.}
 \tag{3}
$$
计算中的平方环境、所有原根的重数和一次 odd 费用全经过普通多项式恒等式返回。
这里无须从闭点为空推理想为单位。

## 6. 原物理层和覆盖的系数

本证明沿 4269(29)–(44c) 保留同一 $K_A$ 和同一实际五列，
包括实际 $BC$ 配对、两 amplitudes、germ 定义和原先所有未消费的系数。
保原 $m,\gamma,\kappa$ 与首一
$\lambda^2-\kappa_\sharp/\kappa=0$ 的整个自由秩二忠实扩张。
$J_\lambda=\operatorname{diag}(1,\lambda,\lambda^2,1,1)$；
$G_{\rm pr}^{\rm act,\sharp}=J_\lambda^{-1}G_{\rm pr}J_\lambda^{-1}/m$，
$D^{\rm act,\sharp}=J_\lambda^{-1}DJ_\lambda/m$，
$G=s_{\rm ph}\gamma^2/m,\ \Gamma_B=\gamma a_B,\ \Gamma_C=\gamma a_C$。
查询按 $J_\lambda^{-1}\widehat Q(\gamma v)/m$，原 $P,N$ 各乘 $m^{-3}$
（$N$ 含 $D/m$），mean 按 $J_\lambda^{-1}/m^2$。
如在二次层书写等式，沿自由基 $1,\lambda$ 投影到常数系数将扩张理想中的 $1$
返到底环原理想。全 $P_{16}/N_{11}$、五 mean、十五 Gram 及 Gram 改变后的
$d=D1,F=\tau(d)/2$ 保留同一原来源；$\Psi_o\delta$ 等实际一次余源亦保留。
本次始终先用实际 $Z$；需要用 $Z^\sharp$ 的呈示时，另以
$Z-Z^\sharp=2P_0/(\pi m^3)$ 按 4269(44a)–(44c)逐项运输，先付评价端点的逆。

将式(3)的有限展开按原源收集。每一项给原源乘子，故得
$1=b_X+u_BM_B+u_CM_C$，其中 $b_X\in I+(\mathcal D,\Xi)$。
在原环模 $J_X$ 后 $u_BM_B+u_CM_C=1$，即得定理的两个主开集覆盖。
系数的取得也可在全部回返的加减乘图上给每项保其生成元标签并线性相加；
系数允许含两头本身。这一步只给两头共同生成单位。
平方 $\mathcal D$、$\Xi$ 以及以上所有物理条件仍限定这个覆盖的范围。

## 7. 唯一计算的小回执

源 [2026-12-01-unit311-common-M-actual-three-means-S32-8542-source.py](../notes/2026-12-01-unit311-common-M-actual-three-means-S32-8542-source.py)，
blob 8c380e723c5452537408476044a3fe288a90b918，35771 字节，823 换行，
SHA-256 129ad4e3c54da0bb2d45102b7d5f6ea88bf7ce750e52a5687cedf5f0a73d3697。
独立输入 blob 84fb34a183c1b738132021a05d215ad5ca19ee8e，2246 字节，119 换行，
SHA-256 0a42fa14932ba2a49a7ec7b41d1408e0f3d53400d6b0ac28effd431dbe500d31。
输入证明 20422 字节、686 换行，
SHA-256 6686325605c31a018536b1ec9c48784cc7f33d94fd79e838203568a10f669cfa。
启动器 212021216dd731ca67735c4516609b17b6e43fe5，8530 字节、195 换行，
SHA-256 ff126e029af243082edad1f5836f60e2a521ec8f9aef934dcf03b6b622458469。
4288 登记于 main e54ea039f0392deb0ea1f7fee3829ec23bfd6df4。

[Actions run 46737835154，job 142966454929，attempt 1](https://github.com/Rogerhu12/math-research-public/actions/runs/46737835154/job/142966454929)
由 helper 17116e1a156909b92eed4d179e21c016b4fd721f 实际 pull/read main
3fd7e7354e80027bb6ec652317eaf3e3d0bad0ec，README 两份均未变。
原 JSON 的 2246 字节一次入 stdin 后关闭。
UTC 数学起止 20:27:17.767554 至 20:28:19.054596，外测 61.287051461999994 秒，
exit 0，峰值 RSS 104156 KiB，stderr 0 字节。
160 列于 24.082731939 秒完成，32 条真实 $S_o$ 边于 55.576354075 秒完成。
全160列扫描，秩32、成员为真、395项行操作。
终端 COMPLETE_FIXED_S32_MEMBER_ORIGINAL_PARENT_DAG 于 60.899557734 秒，
6082 项检查。临时证书 66238013 字节，
SHA-256 e140bf69e5e13be49fd0ac537c50ff5a93eb353a24b50bd99a830591dcab60fa。
程序所核为本次实际通用 even 源、新纯父式、全列及全部乘法边。
§4–6 的原物理见证由引用的完整有限恒等式复合，未另行执行。
[4289 的完整小回执](../notes/2026-12-01-common-M-S32-FIRST-complete-return-8542.json) 为 blob c9713bfd3100a19f8708ae7c692b8db77021c7a8，7276 字节，SHA-256 907e5b5352b2195f9974ecb5539131b019c617ef73fbf014ff9e3892dd053775。
