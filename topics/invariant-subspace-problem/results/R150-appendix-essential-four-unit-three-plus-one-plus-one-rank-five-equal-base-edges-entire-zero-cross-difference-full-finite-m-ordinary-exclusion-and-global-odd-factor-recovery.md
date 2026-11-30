# R150：等基边整交差零面的全有限 m 普通排除，以及全图 odd 因子的真实恢复

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。  
作者：root，与 stable_kernel_return、r150_open_geometry。AI-assisted GPT-6 Astra Pro。

本篇接第4153条唯一 FIRST 的真实完整回执及其事前已全审的原环有限证明。
没有重跑、补跑、另取系数或继续任何被冻结的计算尾。

## 1. 准确结论和条件范围

令 I 为原 essential-four、rank H5、全单位 $3A+B+C$ 图的完整原理想；
所有实际固定 K、三阶 local germ、三个不同支撑、物理尺度和原 P/N/mean 都保留。
令 $I_{\rm eq}=I+(u-v)$，只在这个等基边图使用既刊的共同边和三个均值头单位。

沿共同 v 的真实整体 Gram 规范，写 $u=v=1$，
$$
\delta=w-r,\qquad
g=3m-1,\quad h=2m-1,\quad e=m-1,
$$
$$
n=b+c,\quad z=\kappa p,\quad
B=a+\kappa h_{\rm G}+c\ell,\quad
C=a+\kappa j+b\ell,\quad X=B-C,
$$
$$
\Psi=g\ell(c-b)-2e^2X .
\tag{1}
$$

本篇得到整个厚面上的普通排除
$$
\boxed{1\in I_{\rm eq}+(\delta).}
\tag{2}
$$
因此 $\delta$ 在整个等基边原商普通可逆。再用第4144条的完整原乘积
$\Psi\delta\in I_{\rm eq}$，可普通恢复
$$
\boxed{\Psi\in I_{\rm eq}.}
\tag{3}
$$

这将第4150条的九个一次 D 原源模型提升为整个等基边图的同源恢复。
这里并未排空整个等基边图、一般311图或普通 Hilbert ISP。
$m+1$、$7m-2$ 等用于证明(2)的条件面单位，不因此迁移到整个等基边图。

## 2. 唯一登记和实际执行边界

固定文件及事前输入见
[r150-unit311-equal-delta-zero-finite-m-whole-fields-full16-free4-target1-first-8542-input.md](../notes/r150-unit311-equal-delta-zero-finite-m-whole-fields-full16-free4-target1-first-8542-input.md)。

| 项目 | 实际记录 |
|---|---|
| main 事前登记 | 22e6092e8d60a5e843cc7f33b95e5e4a2c10978a |
| Actions run / job / attempt | 46539417912 / 142273876275 / 1 |
| 唯一调用 | ISP-8542-20261130-unit311-equal-delta-zero-finite-m-all-fields-full16-free4-one-first |
| source blob | cf9cbedd9238f01421d1e9a4b98dd86ef3f4e23b |
| source 字节 / 换行 | 56536 / 1452 |
| source SHA256 | d335f88b70c011944a8f03bd2f7ef6c7fd9f469b60e1f81f00970efde05f9284 |
| input blob | 2e7d4dce961db85d401a9b955407c71a96413706 |
| input 字节 / 换行 | 27715 / 771 |
| input SHA256 | fd29a9f64f4322c685aac98524120d7c94c696ce2aa5d4eda4dc01f4f01f1289 |
| runtime | Python 3.12.14 / python-flint 0.9.0 |
| 原限制 | 单 START 120秒、RLIMIT_AS 1 GiB、外包装135秒 |
| startUTC | 2026-11-30T23:45:45.491095+00:00 |
| endUTC | 2026-11-30T23:45:45.805503+00:00 |
| 实际 elapsedSeconds | 0.3142181080000057 |
| returncode / 外超时 | 0 / false |
| peakRSSKiB | 45340 |
| stdoutBytes / stderrBytes | 184866 / 0 |
| stdout SHA256 | e0465c9a15bab60532ab04c38226c9224b4d2fc9b733d856032b44752dfe36ab |

执行前实际 pull/read 是同一登记提交，UTC为23:45:45.220826。
根 README blob为99c5ad8d06e939e6cfbbab1afdeffa5463f15f18，
本题 README blob为5fbd905291dd044c88d35bd9c07ac0e586ff795a，两者均未变。

完整18个数学阶段都返回，没有未返回尾。程序在完整 FINAL 后才关闭闹钟。
全部日志 JSON、实际回执、原因式系数、每个字段和完整有限 DAG 元数据保存在
[2026-11-30-unit311-delta-zero-finite-m-full64-FIRST-complete-return-8542-metadata.json](../notes/2026-11-30-unit311-delta-zero-finite-m-full64-FIRST-complete-return-8542-metadata.json)。

原 source/input 已由 root 和 geometry 各自全文静审；
本次只执行所登记的这个源码一次，所有先前成功源及冻结尾均未调用。

## 3. 实际原值，而不是提前取商的替代值

以下固定量来自第4146条，先只在准确 $\delta=0$ 面使用：
$$
n=\frac{2m^3}{g},\quad a=1-n,\quad
z=-\frac{mhe}{g},\quad V=\frac{m^2h}{g},
$$
$$
F_*=\frac{m(4m^2+13m-6)}{6g},\quad
x_0=\frac{5m-1}{3},\quad M=nx_0,\quad
\Lambda=\frac{m^3h^2(7m-2)}{3g^2}.
\tag{4}
$$

第4146条定义的完整多项式 $L_m,S_m,D_m$ 满足
$$
D_m=m^3h^4(m+1)(7m-2),\qquad
\ell_*=\frac{L_m}{D_m},\quad S_*=\frac{S_m}{D_m},
$$
$$
\Pi_*=\frac{(M+\Lambda)S_*-\Lambda\ell_*-\mathcal C}{n}.
\tag{5}
$$
$\mathcal C,K_E,K_N$ 的完整定义固定于输入I2；本篇不另换这些输入。

源码的三个变量是 m、b、B。取
$$
c=n-b,\quad C=S_*-B,\quad M_{\rm act}=bB+cC,\quad R_M=M_{\rm act}-M,
$$
$$
H_B=B-a-c\ell_*,\quad H_C=C-a-b\ell_*,
\quad H_{\rm act}=bH_B+cH_C,\quad d_t=2F_*-am-M,
$$
$$
p=z/\kappa,\quad h_{\rm G}=H_B/\kappa,\quad
j=H_C/\kappa,\quad s=(d_t-az-H_{\rm act})/\kappa^2.
\tag{6}
$$
原 $\kappa$ 始终保作形式 Laurent 旧单位，没有设成1。

完整五行是
$$
\begin{aligned}
T_0&=(p\epsilon^2;1;1),&
T_1&=(-2p\epsilon;0;0),\\
T_2&=(p+s\epsilon^2;h_{\rm G};j),&
T_B&=(1+h_{\rm G}\epsilon^2;0;\ell_*),\\
T_C&=(1+j\epsilon^2;\ell_*;0).
\end{aligned}
\tag{7}
$$
代数仍是 $\mathscr R[\epsilon]/(\epsilon^3)\times\mathscr R\times\mathscr R$，
$\tau=(a,0,\kappa;b;c)$；原 D 按这五行完整形成。
特别，
$$
d=D1=(m,0,d_t/\kappa;B;C),\qquad
\boxed{F_{\rm act}=F_*+R_M/2.}
\tag{8}
$$
这项没有被删掉。

程序先形成全部实际十五源，固定顺序为
$$
(P_0,P_1,P_2,P_B,P_C,N_0,N_1,N_2,N_B,N_C,E_0,E_1,E_2,E_B,E_C).
\tag{9}
$$
$N_2=B_N(T_0,T_2)+N(T_1)$ 两项完整，原 $T_1=-2p\epsilon$ 没有消失。
P2/N2/E2乘旧 $\kappa$ 后权0，其余值权0，三个odd行本身为零且标签保留。
设这些权0值为 $\widetilde R_i=\kappa^{w_i}R_i$，
$w_2=w_7=w_{12}=1$，其余为0。

两首一关系和定义行都具有实际原来源：
$$
q_b=b^2-nb+\Lambda/\ell_*,
\qquad q_B=B^2-S_*B+\Pi_*,
$$
$$
E_0=2eR_M,\qquad
2N_0=(V-h)R_M-\ell_*q_b,
$$
$$
E_\Sigma=bE_B+cE_C
=-2nq_B+C_MR_M-2\ell_*(\ell_*+2e-S_*)q_b,
$$
$$
C_M=4F_*-2e+2M_{\rm act}-2S_*.
\tag{10}
$$
实际 $R_M^2$ 交项包含在 $C_MR_M$ 中。

令
$$
\Pi_{\rm act}=BC,\quad
P_M=2(S_*^2-\Pi_{\rm act})-6S_*+3(1+a),
$$
$$
C_\Pi=-2M+6n-2nS_*,
\qquad K_P=2\ell_*^2-6-3\ell_*S_*+6S_*.
$$
完整两个simple P值给
$$
F_P=2(bP_B+cP_C)-P_MR_M+C_\Pi q_B+\ell_*K_Pq_b.
\tag{11}
$$
$P_M$ 保实际 $\Pi_{\rm act}$，所以 $R_Mq_B$ 项也没有被丢掉。

由(10)(11)以及输入I2定义，
$$
\mathfrak P=g^2D_m^2F_P=\sum_{i=0}^{14}p_i\widetilde R_i.
\tag{12}
$$
程序在 BRat 和完整 Laurent-$\kappa$ 两层均实际回乘；
随后只正乘全部实际有限分母，得到
$$
\sum_{i=0}^{14}O_iN_i=U_{\rm old}\mathfrak P,\qquad
\widetilde R_i=N_i/d_i.
\tag{13}
$$
$U_{\rm old}$ 是实际已付纯 m 单位，记录为4次、5项。
所有 $d_i$ 及(10)的模型分母都通过固定
$$
S_{\rm old}=mgh e(m+1)(7m-2)L_m
\tag{14}
$$
的有限整除付款。其范围仅是当前 $\delta=0$ 条件面。

## 4. 完整实际因式和原重数

唯一完整 QQ 分解及全积回乘实际给出
$$
\boxed{\mathfrak P=-2953216\,
(m-\tfrac12)^4(m-\tfrac27)m^7\,\phi_{13}(m).}
\tag{15}
$$
实际 $\mathfrak P$ 是25次、19项；并非只知道原26次上界。
完整 $\phi_{13}$ 是首一不可约十三次，下面按升幂列出全部实际系数：

| j | $[m^j]\phi_{13}$ |
|---:|---:|
| 0 | $-3/6592$ |
| 1 | $223/26368$ |
| 2 | $-5375/79104$ |
| 3 | $80723/237312$ |
| 4 | $-298403/237312$ |
| 5 | $1312015/355968$ |
| 6 | $-1560625/177984$ |
| 7 | $56201/3296$ |
| 8 | $-1595803/59328$ |
| 9 | $82043/2472$ |
| 10 | $-37081/1236$ |
| 11 | $201793/11124$ |
| 12 | $-71387/11124$ |
| 13 | $1$ |

因式总系数载荷715字节，未超过固定16384字节上限，因此本次原运行已输出全部系数。
本篇只是读取这份已返回数据，没有另做因式或系数提取调用。

三个线性因子分别在固定旧支持(14)上为零：
$2m-1$、$7m-2$、m 都已付款。对每个 $\phi$，程序实际返回
$$
S_{\rm old}=\phi Q_\phi
\tag{16}
$$
及其原指数4、1、7的完整幂差。
它没有在这些零支持分量构造含未定义逆的四维商，更没有假报64列扫描。

每个四因子均先完成16 NUM、16 DEN、旧支持以及两模型 NUM/DEN
共37项的普通模数商余。三个支持分量共111项，十三次分量另37项。

## 5. 整个十三次字段和完整64列

唯一支持有效字段是
$$
K_{13}=\mathbb Q[m]/(\phi_{13}).
$$
全部13个共轭始终在这个整字段内，没有选择一个复根或嵌入。

两首一关系给初始
$$
\mathcal A_4=K_{13}[b,B]/(\bar q_b,\bar q_B)
$$
的固定全基 $(1,b,B,bB)$。所有重根和 b/B 幂零都保留。
16个来源是(9)的全部15值，再加实际 $R_M$；不是删减过的必要列表。

完整64列及两种模型 cofactor在0.16974324000000252秒时全部返回。
随后固定全64扫描，0.2511217130000034秒时：
rank=4、pivots=(0,1,2,3)，唯一字面目标1为成员。
非零解列恰为8、9、10、11，即原P2行的全部四个基乘子；
后面52列仍全部扫完，没有提前停止或改目标。

所有六个系数逆都有完整 QQ[m] Bezout 见证及模数余商。
上述 rank/member 只是中间阶段，后续普通返回也实际完成：
先把所有模型 cofactor和域系数 lift 回完整 $\mathbb Q[m,b,B]$，
再消 $R_M,q_b,q_B$，回全部十五实际原标签。
得到
$$
T_{13}=\sum_{i=0}^{14}Z_{13,i}N_i+B_{13}\phi_{13}.
\tag{17}
$$
$T_{13}$ 为固定旧支持所付的10次、7项纯 m 单位，
不是未经付款的域主元。

该 expanded base在0.2662604779999924秒实际回乘完成。
最终非零原标签为 P2、N0、E0、EB、EC。
另外十个标签仍在完整15向量中保留为零。
这些标签不表示原物理证明只依赖五条方程；
形成(4)(5)及(13)的完整恢复仍使用其全部已登记原来源。

(17)的实际 NUM乘子总次数分别为24、24、26、18、16，
cofactor为(m,b,B)多次数(21,2,2)、146项、总次数23。
对应每个真实 DEN和原 Laurent-$\kappa$ 权也实际回乘。
本篇不把“模 $\phi$ 为零”直接代替这个 expanded ordinary base。

## 6. 原重数、完整积和实际原十五标签

每个已返 base写为
$$
T=\sum_i Z_iN_i+\phi B.
$$
原指数 e 使用完整有限几何和
$$
G_e=\sum_{j=0}^{e-1}T^{e-1-j}(\phi B)^j,
$$
$$
T^e=\sum_i(Z_iG_e)N_i+\phi^eB^e.
\tag{18}
$$
这保留(15)的4、1、7、1全部厚度。

依固定字段顺序的原乘积更新为
$$
T_{\rm acc}T_{\rm new}
=\sum_i[T_{\rm new}A_i+B_{\rm acc}F_{\rm closed}Z_i]N_i
+B_{\rm acc}B_{\rm new}F_{\rm closed}\phi^e .
\tag{19}
$$
四个原幂及四次完整积更新均已返回，没有未知或未处理因子。
$F_{\rm open}=1$，闭积准确为 $\mathfrak P/(-2953216)$。

最后代入(13)，字面得到
$$
\boxed{
U_{\rm old}T_{\rm acc}
=\sum_i\left[U_{\rm old}A_i+\frac{B_{\rm acc}}{-2953216}O_i\right]N_i.}
\tag{20}
$$
当前 $T_{\rm acc}=S_{\rm old}^{12}T_{13}$；
左侧是当前条件面内完整旧单位乘积。

每个 $N_i$ 再用 $N_i=d_i\kappa^{w_i}R_i$ 回到真正十五源。
因此(20)的普通乘子是每个实际有限标签乘自己的 DEN和对应 $\kappa$，
没有把 $\kappa=1$ 当作物理模型。

最终有限 DAG有510个节点、15条规则，
SHA256为9e14c99bac9e1953569e011fe4aecc1a17bd63df628284cfea695ca936a251be。
统计同时返回：四个 expanded base、四个原重数、149个模数商余
（4×37加十三次base的一个完整差商）、64个列标签、六个系数逆。
没有 proper quotient或未知原厚输入留下。

运行内完整多项式叶均实际保存；输出保全部有界profiles和完整有限操作/DAG规则。
base层是实际展开回乘，高次原幂和全积层是显示有限加乘幂证明。
本篇不声称所有高次全局乘子都另导出了全系数表。

## 7. 从规范模型回整个原厚面

设 $J=I_{\rm eq}+(\delta)$。输入I16–I18的原费用是本证明不可删的一层。
其顺序固定为原偶低恢复、原odd恢复、P2恢复F、原E2/N2恢复ell与S，
然后才是(6)的实际C变化。

前三偶低差为
$$
\delta_n=-2P_0/g,\qquad
\delta_M=(1+2m)\delta_n/2-E_0/2,
$$
$$
\delta_\Lambda=2N_0+h\delta_M
-\delta_n(2V_*-F+z_*-\delta_n).
\tag{21}
$$
原 P1/E1/N1保完整 $\nu E_0/2$ 及其它差，给
$W=\nu=w=r=q=0$ 于J，而 $T_1=-2p\epsilon$ 仍在。
随后完整P2两项曲率给
$$
F-F_*=\frac{\kappa gP_2}{9mh^2e}
\tag{22}
$$
于前三恢复商，再沿(21)有限回填。

令实际 $S=B+C$、$\Pi=BC$、$E_\Sigma=bE_B+cE_C$，
$$
R_E=(\kappa E_2-E_\Sigma)/2,\qquad
J_N=2\kappa N_2-eE_\Sigma,\qquad \chi=1-2n.
$$
第4146条给全部原乘子
$$
\ell-\ell_*=\frac{2J_N-(4m-3)R_E}{\Lambda\chi},
\qquad
S-S_*=\frac{J_N-(n+2e)R_E}{\Lambda\chi},
$$
$$
\Pi-\Pi_*=
\frac{(M+\Lambda)(S-S_*)-\Lambda(\ell-\ell_*)+E_\Sigma/2}{n}.
\tag{23}
$$
$\Lambda,\chi$ 在本条件面的付款分别来自完整N2和E2/N2的原常数证，
不以未知参数头非零代替。

写 $\delta_S=S-S_*$、$\delta_\ell=\ell-\ell_*$。
只固定 b、B、m、$\kappa$，把C换成 $S_*-B$ 后，
$$
\widehat M_{\rm act}-M=-c\delta_S,\qquad
F_{\rm act}-F_*=-c\delta_S/2,
$$
$$
h_{\rm G}-\widehat h_{\rm G}=-c\delta_\ell/\kappa,\quad
j-\widehat j=(\delta_S-b\delta_\ell)/\kappa,
$$
$$
d_2-\widehat d_2=0,\qquad
s-\widehat s=(-c\delta_S+2bc\delta_\ell)/\kappa^2 .
\tag{24}
$$
trace和D、d、F始终随同五行变化，没有冻结旧D。
模型两首一也有原费用
$$
q_b=bc\delta_\ell/\ell_*,
\qquad q_B=B\delta_S-(\Pi-\Pi_*).
\tag{25}
$$

对(20)任意有限叶和DAG，使用固定的乘积差与幂差
$$
A^r-B^r=(A-B)\sum_{j=0}^{r-1}A^{r-1-j}B^j
\tag{26}
$$
逐项返回J。所有出现的星值逆先正乘有限分母，再从旧单位的普通逆误差下降。
例如 $1-ad_*=\epsilon\in J$，且某个 $d_*^N\in J$，则
$$
1=(ad_*)^N+\epsilon\sum_{j=0}^{N-1}(ad_*)^j\in J.
\tag{27}
$$
因此无需假设未恢复原环中星值分母字面可逆，也没有无限级数或根理想步骤。

共同v规范是同一个真实Gram整体除v，P/N乘 $v^{-3}$、mean乘 $v^{-2}$，
原 $u-v$ 差与已付v逆一并有限下降。实际局部参数没有开平方改变。
(21)–(27)由事前全文静审的原证明固定，机器返回层准确止于规范Laurent模型。

于是(20)左侧的旧单位全部普通下降，给出(2)。
同一个论证保所有nil、原位置和无穷远；
额外实际K/高P/N/支撑条件一直存在，必要源返回1足以排整个原面。

## 8. 整个等基边图的delta付款与Psi恢复

把(2)的有限普通身份按delta收集，可写成
$$
1=S_I+\delta r_\delta,\qquad S_I\in I_{\rm eq}.
\tag{28}
$$
这给整个等基边图的delta普通逆，不只是点集上delta非零。

第4144条完整原六低源已给 $\Psi\delta=R_\Psi\in I_{\rm eq}$。
故未取其它商就有
$$
\boxed{\Psi=r_\delta R_\Psi+\Psi S_I\in I_{\rm eq}.}
\tag{29}
$$
没有反 $\Psi$，也没有把乘积的两个分量作约化分拆。

令 $D_\delta=\kappa\delta^2$。因 $\kappa$ 原已付，
$$
D_\delta\bigl(\kappa^{-1}r_\delta^2\bigr)=(1-S_I)^2,
$$
所以D_delta也有完整普通单位来源。
第4149条已经在整个等基边图付款ell、Lambda及
$L=\Lambda/(2z^2)$；本篇与它的范围相同。

因此第4150条九个同源一次式
$$
A_i(m,L,\eta)+D_\delta B_i(m,L,\eta),
\qquad \eta=(c-b)/n,
\tag{30}
$$
现在是整个等基边图的恢复，不再需要外加“Psi=0”的独立条件。
把(29)代入第4150条的全部Psi/旧低差即可逐项得到原费用。

可用初始环境
$$
\mathcal B=\mathbb Q[m,L,\eta,(mgh eL(1-\eta^2))^{-1}],
$$
$$
\mathcal C=\mathcal B[\kappa,\kappa^{-1},D_\delta,D_\delta^{-1}],
\qquad
\mathcal E=\mathcal C[\delta]/(\delta^2-D_\delta/\kappa).
\tag{31}
$$
其初始基 $(1,\delta)$ 仍首一自由二次；delta逆是 $\kappa\delta/D_\delta$。
原底环及九源和其后实际条件中的nil没有被删除。
后继物理商或任意支持局部化仍不能冒称自由二次。

整个eta0、F0、其它未知高头，以及实际同K/germ/位置相容继续保留。
特别没有把证明delta0排除时的 $m+1,7m-2,F_*$ 等条件量付款到(31)。
成功FIRST永久不重播，后续只从这些新原来源继续。
