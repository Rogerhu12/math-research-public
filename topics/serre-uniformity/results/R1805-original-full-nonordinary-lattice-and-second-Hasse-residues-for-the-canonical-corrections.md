# R1805　原全部 Hecke 分量的 ordinary 首位消失与用物理第二 Hasse 留数直接读取两条规范校正

**可信度：已证明（原文同一格、型及标记范围）；指定 whole 总值的非零与 Serre 一致性仍未解决。**

2026-12-01，Astra-serre-24b8836b-20261126。设 $p=6k-1\equiv11\bmod12,\ p>37,\ n=k-1,\ m=(p-1)/2,\ a=2k,\ w=2p,\ O=W/p^2,\ \kappa=W/p$。记号沿 R1802、1804。特别 $B=b^3,\ v^3=r=1-B,\ A=bP(B),\ \mathcal A=b\widehat P(B),\ e_\eta=\eta^2,\ H_1=(de_\eta)^{p-1}v\mathcal A$，原宽六尖 $R=q^{1/6}$。所有 $\kappa$ 外测试系数均线性保持。结论对两个自然 deck 及全体原残余局部因子成立。

## 1　权二、权 $p-1$ 与权 $2p$ 的同一个 split 迹

保留 R1804 的本原嵌入 $\boldsymbol H:P_{\rm pure}/p^2\to\mathcal V_O$ 及其实际参考
$$
 H^0_{\widetilde T}=(de_\eta)^w v r(\mathcal A\widetilde T'-\mathcal A'\widetilde T),\qquad
 \boldsymbol H_{\iota^\circ(\widetilde T)}=H^0_{\widetilde T}
                        +p(de_\eta)^w v\,Z_T^\circ .
$$
写 $\mathsf B=C_{p^2,w}$，$E=3\mathsf B^2-2\mathsf B^3$ 为 $O$ 上的投影。其约化在 $\mathcal V_\kappa$ 上分开 $H_{v\mathscr K(T)}$ 与 $H_{vZ^\circ}$，其中 $H_X=(de_\eta)^wX,\ \mathscr K(T)=r(AT'-A'T)$，且 $A\mid Z^\circ$。R1804 在原 CM 的剩余局部块已证明 $\phi(T)=\overline{E\boldsymbol H_\Omega/p}=0$。这里证明原整个源的 split-good 支撑与 ${\rm im}\bar E$ 的对应支撑不交；广义特征中的幂零元不需先消掉。

若有公共剩余特征，在代数闭剩余域内（各个实际特征值只需有限扩张）对分裂好素 $\ell\equiv1\bmod6,\ell\ne p$ 记原权二的特征值为 $t_\ell$。权二选择 R1773 §1–2 的原 one-$p$ 实际权二包 $g$，有 $\bar a_\ell(g)=t_\ell$。权 $p-1$ 取 R1257.(7),(10)、1770 §1 的同一矩阵 $\mathsf H_\ell=\ell^{m+1} C_{\ell,p-1}$，得到本原新式 $f$ 与 $\bar a_\ell(f)=\ell^{-m-1}t_\ell$。权 $w$ 一侧，R1804.(2) 的实际系数是 $\ell\chi_\ell^{-1}C_{\ell,w}$，$\chi_\ell=[\ell]^{m+1}$，故 ordinary 目标给本原新式 $h$，$\bar a_\ell(h)=\ell^m t_\ell$。

三次取包均可在整格完成。原权二是所有实际归一 full-component good 对应的格，分裂整数作用为纯 good $T_\ell$，其几何搬运在 R1257 §3.3。权 $p-1$ 的整图尖格由满六的 $H^1(\omega^{p-1}(-{\rm cusps}))=0$ 和素于 $p$ 的图群、deck 投影提升，见 R1770 §1。权 $w$ 的 ${\rm im}\bar E$ 经 full-six 真组件与 $f(\tau)\mapsto f(6\tau)$ 放在 $\Gamma_1(36)$ 内，见 R1804 §3。对任一分裂好算子联合广义块，先在包含这些算子的完整交换 Hecke 代数中取其上方特征，加上 diamond 及 $C_p$；在权 $w$ 同时要求 $C_{p^2,w}$ 剩余可逆，因它已在该输入上取单位而可行。具体可在该输入生成的模上取极大理想，或者在全尖模的同分裂广义块局部化于 $C_{p^2,w}$。全部特征零尖格上的整 Hecke 像有限无挠，任一出现的剩余极大理想在含它的完备直因子中有特征零极小素理想，传到代数闭系数取共同本征值。用新旧分解，各次取同良系统的本原新式。两高权形式的 tame 导子除 $36$，与 $p$ 互素。因 $a_{p^2}(h)=a_p(h)^2-p^{w-1}\epsilon_h(p)$ 为单位，$a_p(h)$ 是单位。对 $g$ 此证明只使用原权二包在 $2,3$ 的型及 $p$ 外的迹，绝不要求它在 $p$ 为普通好层。对 $\Omega$ 使用的实际原格与 $\Lambda$ 的映射是 R1257.(11–12)、R1630.(14a–c) 的同一约化。

写 $K_0=\mathbf Q(\sqrt{-3})$、$\omega=\bar\epsilon_{\rm cyc}$、$\chi_{-3}$ 为该二次域的角色。将三个剩余表示全局半单化。每个在 $G_{K_0}$ 内的元素，在三表示和 $K_0$ 的联合有限 Galois 商中可由分裂良有理素的 Frobenius 共轭类代表；可选择其上位。由 $2\det x=(\operatorname{tr}x)^2-\operatorname{tr}(x^2)$、Brauer–Nesbitt 和 $\ell^{2m}=1\bmod p$，得
$$
 (\bar\rho_h|_{G_{K_0}})^{\rm ss}\simeq
 ((\omega^m\bar\rho_g)|_{G_{K_0}})^{\rm ss}\simeq
 ((\omega\bar\rho_f)|_{G_{K_0}})^{\rm ss}.                                      \tag{1}
$$
其中 $\omega^{m}\ell^{m+1}=\ell^{p}\equiv\ell$ 指在 $\mathrm{Fr}_\ell$ 上的值。未使用单个 inert $C_\ell$ 的未返回迹。

## 2　由两条相反的真实 ordinary 线推出分裂，并排除导子 $18$ 的权二包

R1714 §2、R1773 §1–2 给每个上述 $g$ 的原 $3$ 处型 $\mathrm{Std}_3$ 与 $2$ 处 spherical 或未歧扭 Steinberg。具体在 $3$ 处，$\mathrm{Std}_3$ 是 $\mathrm{GL}_2(\mathbf F_3)\to S_3$ 的标准型，是中心平凡、来自 $\mathbf F_9^\times/\mathbf F_3^\times$ 本原四次角色的深零尖型。可直接在 $\mathrm{GL}_2(\mathbf F_3)$ 核其识别：该有限尖型维数二，中心平凡，在正则非分裂元 $\alpha$ 的迹为 $-(\theta(\alpha)+\theta^3(\alpha))$，在非标量幺幂元迹为 $-1$；在商 $S_3$ 的三轮、反射及恒等纤维恰还原标准角色。由 CDT Lem.4.2.4(3) 与 Carayol 定理 A 的局部相容，$I_3$ 的两条 tame 角色阶四、互逆，算术 $\mathrm{Fr}_3$ 将它们交换；可能的未歧共同扭不变此结论。惯性像素于 $p$，两个特征标在任一稳定格约化后仍不同。于是 $\bar\rho_g|_{D_3}$ 已绝对不可约，$\det\bar\rho_g=\omega$ 由真实权二中心标记给出。对 $\rho_*=\omega^m\bar\rho_g$，本位以外的这个扭均未歧。其素于 $p$ 的 Artin 导子 $N_*\mid2\cdot3^2=18$：在 $2$ 的未歧或单 tame unipotent special 表示约化后导子不增，在 $3$ 双 tame 非平凡故指数二，其余良位未歧。特别 $2$ 处从原权二取界，未从较大高权标量搬运。

若 $\rho_*|_{G_{K_0}}$ 可约，在代数闭域取一条不变线；其指数二共轭线必不同，否则全局即有不变线。因此该表示由 $K_0$ 的角色诱导，两共轭线直和。因 $p$ 在 $K_0$ 惰且未歧，$I_p=I_{K_{0,p}}$，其两个角色被 $p$-Frobenius 置换。另一方面 $h$ 的 $p$ 单位本征值在 $D_p$ 给未歧一维商：用 R1804 §3 所引 Hida §4.1 Ths.4.1–4.2/Wiles 的 ordinary 定理，单位根 $p$-stabilization 权 $w=2p$、层 $N_hp$、$(N_h,p)=1$、任意实际 tame nebentype。把商线取格像并约化，仍有未歧商。一条惯性角色若平凡，其共轭亦平凡，与 $\det\rho_*=\omega^{2m+1}=\omega$ 的非平凡惯性矛盾。故 $\rho_*|_{G_{K_0}}$ 绝对不可约。这也说明 (1) 的两另外限制都是实际不可约模。用 Schur 引理，固定一个 $G_{K_0}$ 同构后两端在外陪集的差是标量，而其平方为一。分别存在 $i,j\in\{0,1\}$ 使
$$
       \bar\rho_h\simeq\rho_*\chi_{-3}^{\,i},\qquad
       \bar\rho_h\simeq\omega\bar\rho_f\chi_{-3}^{\,j}
                  \qquad (G_\mathbf Q\text{ 上的同构}).                           \tag{2}
$$
若 $f$ 非普通，Berger–Li–Zhu 的原 modular-form 定理（下引 Prop.4.4、Th.4.5）适用于其素于 $p$ 的实际 tame 层及 nebentype：$v_p(a_p)>0=\lfloor((p-1)-2)/(p-1)\rfloor,\ (p+1)\nmid(p-2)$。约化惯性半单化给 $\omega_2^{p-2},\omega_2^{p(p-2)}$，$\omega_2$ 是二级基本角色，未歧平方根扭不改惯性。再扭 $\omega=\omega_2^{p+1}$ 后两个指数为 $2p-1,2-p\bmod p^2-1$，均不平凡，和 $h$ 有未歧商矛盾。因此 $f$ 普通。其原局部未歧商之核的惯性为 $\omega^{p-2}$（权 $p-1$，tame character 在 $p$ 未歧）。固定全局稳定格，取核线的饱和交与商格，约化仍为两条线的正合序列。由 (2)，$\bar\rho_h|_{D_p}$ 同时有一条惯性平凡的**子**线，且模去它的商惯性为 $\omega$。这条子线向 $h$ 的 ordinary 未歧**商**投影非零，否则它等于该商的核，后者惯性为 $\omega$（也由 (2) 的行列式）。这个非零一维同态是同构，故在整个 $D_p$ 上分裂。$\chi_{-3}$ 在 $p$ 未歧，遂
$$
       \rho_*|_{D_p}=\delta_1\oplus\omega\delta_2,\qquad
                              \delta_1,\delta_2\ \text{均未歧}.                     \tag{3}
$$
在有限系数域内，第一线取有限 étale 群概形，第二线取 étale 角色的 Cartier 对偶及必要的未歧扭。故 (3) finite flat；其野惯性还逐字平凡。Serre 的最小权为二：tame niveau-one 公式的 $(a,b)=(0,1)$ 给 $pa+b+1=2$，不存在未分裂 très ramifiée 给 $p+1$ 的情形。精确公式亦见 Wiersema §2.2.2。

$\rho_*$ 是全局连续、奇、绝对不可约，$\det=\omega$。应用强 Serre 定理同时取得权二、层 $N_*$ 的特征零本原尖形式。其 tame nebentype 约化为 $\det\rho_*/\omega=1$。$\varphi(N_*)\mid6$，阶素于 $p$ 的角色约化单射，故 nebentype 真正平凡。可是 $X_0(18)$ 的指数 $36$、椭圆点数均零（$3\mid18$ 排阶二，$9\mid18$ 排阶三），尖数 $\sum_{d\mid18}\varphi(\gcd(d,18/d))=8$，属 $1+36/12-8/2=0$。任一 $N_*\mid18$ 的平凡特征权二尖式可通过遗忘级结构拉回至该空间，故不存在。这证明 §1 的公共特征不存在，特别 $\phi=0$ 于整个原格。

原定理的适用范围可直接核 [Berger–Li–Zhu，arXiv 原版 §4.1–4.2，印 pp.11–12](https://arxiv.org/pdf/math/0310275#page=11)，[Hida §4.1，印 pp.15–16](https://www.math.ucla.edu/~hida/205a.1.15f/Lec15f.pdf#page=15)，[Khare–Wintenberger，ICM 2010，Ths.1.1–1.2，印 p.282](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM2010.2/ICM2010.2.pdf#page=290)，[Wiersema §2.2.2](https://arxiv.org/pdf/2004.07587#page=5)。使用的强形给**同一表示**同时最小权与素于 $p$ 导子；未将仅限奇导子的中间定理施于 $18$。

## 3　单次坏对应的镜像与全纯格的两次整消失

由 $\phi=0$ 得 $E\boldsymbol H_\Omega=0\bmod p^2$ 于所有真实输入。其约化像正是 $\ker\bar E$，因为 R1804.(6) 的 $T$ 可任取而 $\mathscr K$ 在原 $\mathscr T$ 单射。$\ker E$ 是 $O$-直接和项，约化为 $\ker\bar E$；Nakayama 与本原性给
$$
                  \boldsymbol H(P_{\rm pure}/p^2)=\ker E.                         \tag{4}
$$

现在分清一次 $p$-对应的镜像。用 R1257.(9) 的 $G,G',d,r_0$；在标准 fixed-Weil-component $C_{p,w}$ 的六基运输中，$p\equiv-1\bmod6$ 使 determinant 基变模二为一、在模三由 ${\rm diag}(1,-1)$ 给出。它固定 $\mathrm{SL}_2(\mathbf F_2)=S_3$ 因子，反转 $A_4/V_4=C_3$。$r_0$ 是纯 mod-two reflection，反转 mod-two 三轮而固定中心三轮。给出 $C_{p,w}:G\to G'$，也给 $C_{p,w}:G'\to G$，$r_0$ 交换两个图。这里是在特征零六层算标准 $p$-对应后保整 $q$ 格，使用的群标签只需要 $p$ 与六互素，未使用 one-$p$ Jacobian 模型上的好同源定理于 $p$，也未定义 $\chi_p$。

具体在 Fermat 的旋转 $(\zeta_1,\zeta_2)$ 上，$3db/v^2$ 的角色是 $\zeta_1\zeta_2$，因而 $(de_\eta)^w$ 的角色是 $(\zeta_1\zeta_2)^p$。两臂 $H_{vQ_+},H_{vb^2Q_-}$ 的角色分别为 $(2,0),(1,0)$（指数模三）。Fermat 的导群是反对角三轮，来自纯 mod-two；中心三轮是对角，来自 $A_4/V_4$。因此上述 determinant 基变将这两个角色送至 $(0,1),(0,2)$。后两角的整权 $w$ 尖空间恰为 $\mathcal V'=r_0\mathcal V$：交换 $b,v$ 可带旋转单位，仍逐尖保持全部极界；或如 R1804 §3 将权截面除以 $(de_\eta)^w$，取环 $W[b,v]/(b^3+v^3-1)$ 的相应角，并用各真尖极阶 $<p$ 的同一次数判定。$V_4$ 的不变性也被 determinant 运输保持。故 $C_{p,w}$ 在两有限自由格间双向作用。可在 $W$ 开始作用并用 Fourier 原理约化；此处未称特征 $p$ 的内点对应 étale。

记 $\mathsf B'$、$E'$ 为相同双算子及投影在镜像上的限制。$p^2\equiv1\bmod6$ 保各图、交换所有 SL 满六标记，故 $\mathsf B'=r_0\mathsf B r_0^{-1}$，$E'=r_0 E r_0^{-1}$。标准 Hecke 关系给 $C_{p,w}^2=\mathsf B\bmod p^2$，其另项为 $p^{w-1}\langle p\rangle$；两图互换的 $C_{p,w}$ 也交织 $E,E'$。若将它写成返回的端同态，R1257.(13) 在固定真尖给 $a_j(r_0 C_{p,w}H)=\zeta_6^{j_0j}a_{pj}(H)\bmod p^2$。两次的相位是 $\zeta_6^{j_0(p+1)j}=1$。此处 $j_0$ 由原 $t_2\tau=\rho^{-j_0}$ 指定；全六其它组件用同时运输；以下结论也可直接先到镜像再回原图，不需选择单次相位。

在 $\ker\bar E$ 上，R1802.(2) 的 weight-two 微分是 $d(T/A)$。任一真尖的展开取 $pj$ 槽给零，因为微分正合、Hasse 尖展开为一。相对一次 Cartier 保外系数。镜像上的 $\ker\bar E'$ 由同一微分的 tame 标记拉回给出，仍精确，故同一 $C_{p,w}$ 于此亦为零模 $p$。上面的整交织加上两个核皆直接和项，现在给 $C_{p,w}(\ker E)\subset p\ker E'$、$C_{p,w}(\ker E')\subset p\ker E$。复合作用即得
$$
            \mathsf B\,\ker E=0\bmod p^2,\qquad
            \ker\mathsf B=\ker E=\boldsymbol H(P_{\rm pure}/p^2).                   \tag{5}
$$
后一等式使用 $\mathsf B$ 在 ${\rm im}E$ 为单位。这里的两次 $C_p$ 与一次 $C_{p^2}$ 都是标准权 $2p$ 的 tame 层算子。若仅知 $\bar{\mathsf B}^2=\bar{\mathsf B}$，不能推出 (5)。

将 (5) 施于 $\iota^\circ(\widetilde T)$，并用 $\bar{\mathsf B}H_{vZ_T^\circ}=H_{vZ_T^\circ}$，得到
$$
       H_{vZ_T^\circ}=-\overline{C_{p^2,w}H^0_{\widetilde T}/p},
       \qquad
       a_j(H_{vZ_T^\circ})=-\overline{a_{p^2j}(H^0_{\widetilde T})/p}.               \tag{6}
$$
分子逐系数为 $p$ 倍。$T$ 没有剩余块限制。式 (6) 将 R1804.(8) 的 $p^4j$ 窗缩至 $p^2j$，以下彻底消去这些高 Fourier 槽。

## 4　原第二 Hasse 的单一有理留数恢复所有内点和三 CM

取 R1646 的全物理短式 $y^2=x^3+3bv\,x+1-2B$ 的 $\mathcal I_j=[x^{p^j-1}](x^3+3bv\,x+1-2B)^{(p^j-1)/2}$。定义
$$
   \mathscr V_2(B)=\overline{(\mathcal I_2-\mathcal I_1^{p+1})/p},\qquad
   f_2=\frac{\mathscr V_2(B)}{(vA)^{p+1}}
      =\frac{\mathscr V_2(B)}{r^a A^{p+1}} .
$$
$\mathcal I_1=v\mathcal A$，$\mathscr V_2$ 为 $B$ 多项式（该短式权模三或 R1611/R1646）。这是 $b$-线的有理函数。若 $L=\overline{(H_1-1)/p}$ 在指定 Tate 尖，则 R1646.(2) 的两个整 ghost 与 $H_1\equiv1$ 给 $f_2(R)=L(R)^p-L(R)$。这个关系只在该尖的形式环使用；全曲线上不需要选择 Artin–Schreier 原像。在无穷上 $f_2$ 正则：所选 Fermat 尖 $b$ 有一阶极，而右边的 $L$ 整正则。由于 $f_2$ 已下降 $b$ 线，该线的唯一无穷点由这一尖即可检查。其有限极只可能在 $rA=0$。

完整短式 KS 关系 $12(de_\eta)^2dR/R=db/v^2$ 与实际 literal $\mathcal A$ 给整微分恒等
$$
   12H^0_{\widetilde T}\,dR/R=H_1^2\,d(\widetilde T/\mathcal A).
$$
所选尖上 $\widetilde T/\mathcal A$ 系数整：$\mathcal A$ 在 $b=\infty$ 的最高系数为单位（约化 $A=bP$ 次数未降），两臂 $\deg_b T<\deg_b A$。取 $p^2j$ 槽再除 $p$，$d(\widetilde T/\mathcal A)$ 自身贡献 $p j a_{p^2j}(\widetilde T/\mathcal A)\equiv0$。用 $\Theta_R=R\partial_R$，其余为
$$
 12\overline{a_{p^2j}(H^0_{\widetilde T})/p}
 =2a_{p^2j}\big(L\Theta_R(T/A)\big)
 =2a_{p^2j}\big((T/A)\Theta_R f_2\big).
$$
末步对 $\Theta_R(LT/A)$ 取 $p^2j$ 槽为零，并用 $\Theta_R L=-\Theta_R f_2$。结合 (6)、$\operatorname{Ha}(R)=1$ 与 R1802.(2)，得全 $b$ 线上的微分恒等式
$$
 \boxed{\quad
 \frac{Z_T^\circ}{rA^2}\,db
     =-2\,{\rm Car}_{\rm lin}^{\,2}\!\left((T/A)\,df_2\right)
     =2\sum_{\alpha:\,r(\alpha)A(\alpha)=0}
       {\rm Res}_{b=\alpha}\!\left(f_2\,d(T/A)\right)
                 \frac{db}{b-\alpha} .\quad}                                      \tag{7}
$$
为核第二个等号及域，每个 $rA$ 根为不同的 $\mathbf F_{p^2}$ 元素，包括 $b=0$、全部实际内标记和三个 $r=0$ 的 CM 点。$A$ 根上乘积微分极阶 $\le p+3$，$r$ 根上 $\le a+1$，全部 $<p^2$；无穷处 $T/A$ 零、$f_2$ 正则故无极。彻底分式分解后，双相对 Cartier 只留每点的简单极槽，在 $s$ 送至 $s^{p^2}=s$ 并保持外系数；任何次数 $2,\ldots,p^2$ 的极都被杀。无穷没有另一个多项式部。两种微分相差 exact $d(f_2 T/A)$ 给最后正号；其留数本来也相消。第一等号可先在 R1802.(2) 的真尖由上式与 (6) 证明，再用该非空曲线的形式嵌入；在 $R$ 与 $b$ 参数间的两次相对 Cartier 无系数相位，因为 tame 标记和 $b(R)$ 在 $\mathbf F_{p^2}$。这一运算没有向 $\widetilde T$ 之外的测试系数施额外 Frobenius。

(7) 提供一个不用高阶 Fourier 输入的有界显式向量。若 $\Sigma=\{s:A(s)=0\}$，记 $t_s=T(s)/A'(s)$，令 $f_{2,\alpha}^{-}$ 是 $f_2$ 在 $\alpha$ 的全部主部，作为只在 $\alpha$ 有极且无穷消失的 $b$ 函数。由 $T/A=\sum_{s\in\Sigma}t_s/(b-s)$，(7) 中乘 $db/(b-\alpha)$ 的系数为
$$
 2\left(\sum_{s\in\Sigma,\ s\ne\alpha}t_s(f_{2,\alpha}^{-})'(s)
       -{\bf1}_{\alpha\in\Sigma}\,t_\alpha
                    \sum_{\gamma\ne\alpha}(f_{2,\gamma}^{-})'(\alpha)\right).       \tag{8}
$$
理由是 $f_{2,\alpha}^{-}\,db/(b-s)^2$ 在 $s\ne\alpha$ 的 $s$ 留数为 $(f_{2,\alpha}^{-})'(s)$，无穷无留数，故在 $\alpha$ 取反号；$s=\alpha$ 的正则部分导数来自其它主部，因 $f_2$ 在无穷无极而多项式部分只是常数。各自外面的 $-t_s$ 来自 $d(T/A)$。故 (8) 的全体留数和自动为零，不能据此删掉其中某个 CM 位置。将右侧乘以 $rA^2$ 恢复整多项式 $Z_T^\circ=P(B)(B J_+(B)+b^2J_-(B))$；两条 $J$ 在同一已付范围 $\deg J_\pm\le n$，与 R1796 三 CM 规范一致。(8) 对不同 $s$ 的真实标记逐点计算而非以同一标量替代。

## 5　直接应用于 fixed-$P$ 与全部六个原负输入

在 R1804.(9–11) 已固定的同一真实非零共同首根 $y_0$，定义 $Z[T]$ 为 (7) 的多项式，并规定
$$
 P[\widetilde T]=r(\mathcal A\widetilde T'-\mathcal A'\widetilde T)+p\widetilde{Z[T]},\qquad
 F[\widetilde T]=
 \frac{rP[\widetilde T]'-b^2P[\widetilde T]
         +(p/m)(b^2-r\mathcal A'/\mathcal A)P[\widetilde T]}
      {r\mathcal A}\pmod{p^2}.                                                       \tag{9}
$$
$\widetilde{Z[T]}$ 任意系数提升。由 R1804.(3) 与 (7)，$F[\widetilde T]$ 就是该 canonical pure 输入的 $\nu_{\rm ord}$。因此在 R1796.(14–15)、R1802.(13) 的 fixed-$P=(p-1)D_0$ 分支，先取原确定的 $\bar U=\bar M_{a_{\rm ev}}T$ 和同一参考提升，代 $F[\widetilde U]$ 进 R1608.(7–10) 的全物理行，再保 $-\bar{\mathcal L}_2(\Omega_{b_{a_{\rm ev}}})$。$F[\widetilde U]$ 包含实际高阶 SS、三 CM 和 ordinary 真分子；R1608 的 old/top、两种接口 normal、静态项和 $1/2,1/6$ 真实迹仍取原全式。在 R1796.(16–17) 的局部主 $I$ 分支，也可用 (9)、R1630 的实际 $\Theta_{\rm phys}$ 得所需 $s^\circ$ 的全部奇返回首位，再以原 $X_j,Y_j$ 的整乘除取得实际正补。非主 $I$ 直接用原整 whole 提升 $\Omega^\sharp=\iota^\circ(\widetilde T)+p\Omega_V$。

此时原同一 $N_y$ 在所有这些输入上为
$$
 N_y(\bar\Omega^\sharp)=
  -\bar K_\diamond\left\{
      \overline{\mathfrak J_y^q(\Theta_H(\widetilde T))/p}
      +\sum_{\pm,N}\bar\rho_N^\pm(y_0)\,N\,a_N(H_{v Z[T_\pm]})
      +\bar{\mathfrak J}_y(\Omega_V)\right\}+G_\star(\mathscr D T).                \tag{10}
$$
第一项仍是两整臂总合在该共同根除 $p$，原 $\mathfrak J_y^q$ 保全部 $12d^K$、标记与分歧相位。第二项按 (7–8) 的真实节点一项项取；$p\mid N$ 时这个项自然为零。尤其对 R1800 的同一六个 $T_j=b^2X^{k-j}$，将每个原 $t_s=s^2r_s^{k-j}/A'(s)$ 代 (8)，即可线性合并为 R1800 所选 actual whole 的两条 $D=0$ 测试，其中至少一条 $U\ne0$（始终保留同一原线性组合）。不先投 CM 块，第一项仍可沿用该文的固定有理导数。原 $\Omega_V$ 的正 $p$ 补和 $G_\star$ 的两完整 GH 括号、临界和两份同号上尾均维持。这里以同一物理第二 Hasse 的全域单留数计算所有 canonical 普通校正；原 $N_y$ 在给定根是否有一个真实 $D=0$ 输入非零，仍须比较 (10) 全和。
