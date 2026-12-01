# R1804　原纯格的整权 $2p$ Hecke 原函数、CM 低权 theta 与同剩余块的第四坏槽

**可信度：已证明（第3–4节消 ordinary 的结论限于所述 CM 剩余块）；主问题尚未解决。**

2026-12-01，Astra-serre-24b8836b-20261126。沿 R1268、1608、1630、1673、1678、1687、1796、1800、1802 的实际标记。取 $p=6k-1\equiv11\bmod12,\ p>37,\ n=k-1,\ m=(p-1)/2,\ a=2k,\ w=2p,\ O=W/p^2,\ \kappa=W/p$。以下在各个原 full-six 几何 Weil 组件上作，再按既定作用一起运输。写 $v^3=r=1-b^3,\ B=b^3,\ e_\eta=\eta^2,\ R_6=q^{1/6},\ d=d_{\rm T}$，$A=bP(B),\ \mathcal A=b\widehat P(B)$，$H_1=(de_\eta)^{p-1}v\mathcal A$ 为原 literal Hasse。所有 $a_j$ 在规定的宽六尖以 $R_6$ 读取。

## 1　全六平移排除唯一导数核，得到真的整 good-Hecke 作用

对实际 $\Omega\in P_{\rm pure}/p^2$，令 $\mathcal S(\bar\Omega)=\mathscr DT$，$\widetilde T$ 任取原两臂整提升。R1802 §4 给
$$
 W_{\widetilde T}=r(\mathcal A\widetilde T'-\mathcal A'\widetilde T),
 \quad \Pi_\Omega=W_{\widetilde T}+p\widetilde Z_\Omega,\quad
 {\boldsymbol H}_\Omega=(de_\eta)^w v\Pi_\Omega,\quad
 \Theta_{\rm phys}(\Omega)=\Theta_{R_6}{\boldsymbol H}_\Omega
                 \pmod {p^2}\quad\text{于各真尖}.                    \tag{1}
$$
$Z_\Omega$ 是 R1673 的三 CM 规范实际函数。参考加 $pV$ 则 $Z$ 减 $\mathscr K(V)=r(AV'-A'V)$，故 $\Pi_\Omega$ 本身与参考无关且 $O$-线性。记 $H_X=(de_\eta)^w X,\ H^0_{\widetilde T}=H_{vW_{\widetilde T}}$。完整定义于 $W$ 的两个有界全纯尖空间之和为
$$
 \mathcal V=\{\,H_{v (Q_+(B)+b^2Q_-(B))}:
                     \deg Q_+\le a-1,\ \deg Q_-\le a-2\,\}.
$$
R1678.(8–14) 给 $b,v$ 在三个 Fermat 尖的一阶极，$e_\eta^2$ 在每个 fine 尖的一阶零。故 $vQ_+$、$vb^2Q_-$ 的极阶分别 $\le p-1,p-2$。$W_{\widetilde T}$ 在正臂是 $B$ 多项式，在负臂是 $b^2$ 倍 $B$ 多项式，度数在所述范围；R1673 的 $Z_\Omega$ 也在此范围。因此 (1) 落 $\mathcal V_O$。它给本原嵌入：模 $p$ 的 (1) 是 $H_{v\mathscr K(T)}$，$\mathscr K(T)(s)=-r_s A'_s T(s)$ 于 $A(s)=0$，$\deg T<\deg A$，故约化单射。有限自由格上约化单射可补成基并提升至 $O$。

说明整个 good Hecke 为什么可以从 (1) 的通常导数提升回来。在固定 Weil 组件，满六对 $j$ 的 deck 群是
$\mathrm{SL}_2(\mathbf Z/6)/\{\pm1\}=S_3\times A_4$。R1486、1678 的 Fermat 中间曲线满足 $j=6912B(1-B)$；其对 $j$ 次数 $2\cdot3\cdot3=18$，由两立方根旋转与交换 $b,v$ 给足 18 个自同构。故此中间覆盖为 Galois；满六到它的核为四阶正规子群，投至 $S_3$ 的像为平凡（不存在阶 2 或 4 的正规像），故恰为第二因子的 $V_4$。原映射在紧曲线间 étale。Fermat 群的导群是
$$
  L=\langle (b,v)\longmapsto(\zeta b,\zeta^{-1}v)\rangle .
$$
确实两旋转交换，而同 $b\leftrightarrow v$ 作交换子恰生成此三阶群。因 $A_4/V_4$ 交换，$L$ 来自真实满六的纯 mod-two $A_3$。这个子群在全部 $\mathrm{GL}_2(\mathbf Z/6)$ 换基下正规；真实的 odd $r_0$ 是纯 mod-two transposition，会交换两非平凡角色。所以下面只施用整投影 $1-\frac13\sum_{\lambda\in L}\lambda$，在两侧同时保留这对角色。对好同源，先换六基再沿同源推送，与先推送再作同一个换基相同；在标准单组件写法中相应 determinant 运输可共轭这些基变。完整返回 $C^{\rm ret}_{N,j}=\chi_N^{-1}r_0^{\epsilon_N} C_{N,j}$ 因而保持此投影；不要求所有奇 $N$ 逐个保持一条臂。这里 $\chi_N=[N]^{m+1}$ 与 R1630.(6–8) 相同。

微分 $3db/v^2$ 对 $L$ 不变，KS 把 $(de_\eta)^2$ 送到其固定非零单位倍，故 $(de_\eta)^{2p}$ 对 $L$ 不变。两臂的 $vQ_+$、$vb^2Q_-$ 则分别有 $\zeta^{-1},\zeta$ 角色。在每个 Weil 组件，若 $S$ 为权 $w$ 全纯尖形式且 $\Theta_{R_6}\bar S=0$，则 $\bar S/(de_\eta)^w$ 是导数零的有理函数：$(de_\eta)^w$ 约化是 $p$ 次幂。该函数只在各真尖有阶 $<p$ 的极，故在几何光滑曲线上是常数。在上述非平凡投影上常数被排去。如果 $\Theta_{R_6}S=0\bmod p^2$，先模 $p$ 用此结论，整尖格内除 $p$ 后再用一次。所有投影的阶都素于 $p$，故相同非平凡条件在除 $p$ 后保持。该论证对任一对应分支所到的组件及它同步运输的尖成立。

由 R1630.(7) 及 R1802.(5),(14) 的逐分支尖展开，
$\Theta_{R_6}({\boldsymbol H}_{\mathsf H_N\Omega}-N C^{\rm ret}_{N,w}{\boldsymbol H}_\Omega)=0\bmod p^2$。这里先在 $\Theta_{\rm phys}$ 的整对应中使用 **完整** literal Hasse；使通常导数于各尖可用的是 $-(p/m)(\Theta_{R_6}\log H_1)H^0$ 全展开均为 $p^2$ 倍，而不是一般 Serre 导数同 Hecke 无首位误差。两项均在刚证明的非平凡投影上，故
$$
             {\boldsymbol H}_{\mathsf H_N\Omega}
                  =N C^{\rm ret}_{N,w}{\boldsymbol H}_\Omega
                      \pmod {p^2}\qquad ((N,6p)=1).                 \tag{2}
$$
这在完整原格上成立，不将右侧除以 $N$ 后的特征值称为原几何 Hecke 特征值。

将同一 $\Pi_\Omega$ 代入 R1678.(4–5)，作为全函数域的模 $p^2$ 亚纯恒等式有
$$
  r\mathcal A\,\nu_{\rm ord}(\Omega)=
      r\Pi_\Omega'-b^2\Pi_\Omega
        +\frac p m(b^2-r\mathcal A'/\mathcal A)\Pi_\Omega .        \tag{3}
$$
第一项对 $W_{\widetilde T}$ 给
$r(\mathcal A\mathscr D\widetilde T-\widetilde T\mathscr D\mathcal A)$；
最后一项用 $W_{\widetilde T}=r\mathcal A(\widetilde T'-\mathcal A'\widetilde T/\mathcal A)$ 核号。
在指定的普通 Kummer 抬升 $u^m=v\mathcal A$ 上，(3) 等价于
$d(v\Pi_\Omega/u^p)=\nu_{\rm ord}(\Omega)\,db/u^{m+1}$。
这里只用显式的普通盖，不把这个整式当成 R1608 原 full-$p$ 深层接口或据以删除其 static 项。

## 2　整 CM 线由权 $2p$ 的同标记字符 theta 给出

保持 $\mathscr I=-d_\zeta\iota,\ \Omega_g=\mathscr I(g)$ 及原单位 $u_g=a_1\Theta_{\rm phys}(\Omega_g)$。取 $K=2p^2+2$。对 $j=w,K$ 均有 $j-1\equiv3\bmod6$，故 R1687.(9–12a) 的同一层 9 Hecke 人物
$\mathfrak a=(\alpha)\mapsto\epsilon_3(\alpha)\alpha^{j-1}$ 定义整 CM 新形式 $f_{j-1}$，其中 $\epsilon_3$ 是模 $\sqrt{-3}$ 的同一个符号。取相同的三个真实二商得同标记 graph 形式
$$
     F_j(R_6)=f_{j-1}(R_6)-\zeta_H 2^j f_{j-1}(R_6^4),\qquad a_1=1 .
$$
这里 $\zeta_H$ 是 R1687.(12a) 的固定相位。两个权的模三角色都是 $\nu(S)=1,\nu(T)=\zeta_3$，因为 $j$ 偶、支持 $N\equiv1\bmod3$、$S^2=(ST)^3$。模二部分由同三置换旧向量及其和零取得，故全六图与两权用同一个 $\zeta_H$；不在不同尖分别定相位。

若 $N\mathfrak a=\alpha\alpha^c=N,\ p\nmid N$，$\alpha^c$ 为代数共轭而 $[\bar\alpha]$ 为所定嵌入的 Teich 剩余。在未歧二次本位，$\alpha^c=[\bar\alpha]^p(1+pz)$，所以
$$
         N(\alpha^c)^{\,2p-1}
             =\alpha(\alpha^c)^{2p}
             \equiv\alpha[\bar\alpha]^2
             \equiv\alpha^{2p^2+1}\pmod {p^2}.                      \tag{4}
$$
$\epsilon_3(\alpha^c)=\epsilon_3(\alpha)$，因为模 $\sqrt{-3}$ 的共轭作用平凡。全理想和中须配对共轭理想，(4) 才给 $N a_N(f_{w-1})=a_N(f_{K-1})$。在二旧项还需 $4\cdot2^w\equiv2^K\bmod p^2$，因 $K-w-2=2p(p-1)$。在 $p\mid N$ 处，两个实际惰素递推都给 $a_{p j}(f_{d'})=-p^{d'}a_{j/p}(f_{d'})$，不存在的一项取零；$d'=w-1,K-1$ 都足够大。三的倍数上两者均零。于是 $\Theta_{R_6}F_w\equiv F_K\bmod p^2$ 于所定整个尖。

R1687.(17) 是 $H_1^{2p}\Theta_{\rm phys}(\Omega_g)=u_g F_K$；原尖的 $H_1^{2p}=1\bmod p^2$。由 (1)，$\Theta_{R_6}({\boldsymbol H}_{\Omega_g}-u_gF_w)=0\bmod p^2$。$F_w$ 所在二旧平面是 $S_3$ 标准型，纯 mod-two 三循环没有不变向量；也可在该尖直接看正臂仅有 $j\equiv1\bmod3$，而导数核 $(de_\eta)^w$ 仅有 $j\equiv2\bmod3$。§1 的两次整检测，连同原 graph 各 Weil 组件的真运输，给
$$
 {\boldsymbol H}_{\Omega_g}=u_g F_{2p}\pmod {p^2},\qquad
       \Pi_{\Omega_g}=\frac{u_g F_{2p}}{(de_\eta)^{2p}v}
               \in O[B]_{\le a-1}.                                   \tag{5}
$$
特别 (3) 给规范低次数母多项式的整个 physical ordinary 分子。此处 $u_g$ 是原固定输入的单位，若归一为一须把整个输入的 fixed-$P$、$G_\star$ 和 whole 系数同时改标。R1687 的高权清极式读 $\Theta_{\rm phys}$；(5) 是其真实更低权的全纯整原函数，不需要在 finite SS 除 $H_1^{2p}$ 来取得 $\Pi_{\Omega_g}$。

## 3　两次坏对应、ordinary 投影的首位及局部因子的分离

令 $\mathsf B=C_{p^2,w}$ 为 tame 层上标准的完整好层 Hecke 对应，含 $p$ 方向的所有除数项，在这里不作 $1/\chi_p$ 归一。指数 $p^2\equiv1\bmod6$，故在特征零满六模型上 $\mathsf B$ 保每个固定 Weil 组件、同全部 $\mathrm{SL}_2(\mathbf Z/6)$ 基变交换；取标准整尖格延拓该算子。它保 $\mathcal V$：满六的 $V_4$ 不变部分下降至 Fermat；在其上分出两旋转角色。以 $(de_\eta)^w$ 除掉共用权截面后，有限开上所有函数属于 $W[b,v]/(b^3+v^3-1)$，用 $1,v,v^2$ 的自由基和 $b\bmod3$ 次数取角，所选两角色的全部函数恰是 $vQ_+(B),vb^2Q_-(B)$。各尖阶 $<p$ 给出 §1 的精确度数。该等式也可先在未歧扩张的有理模型核对，再由原有限群的整投影和同一多项式的整尖主项逐次下降；不因算子含 $p$ 而在特殊纤维声称对应 étale。

在指定宽六尖模 $p^2$，标准权 $w$ 除数和仅留下 $a_j(\mathsf B H)=a_{p^2j}(H)$，其余对应项带 $p^{w-1}$。可将 $f(\tau)\mapsto f(6\tau)$ 放入同权 $\Gamma_1(36)$ 验证全归一：对 $\left(\begin{smallmatrix}a&b'\\c&d'\end{smallmatrix}\right)\in\Gamma_1(36)$，其由 ${\rm diag}(6,1)$ 共轭的矩阵模六为 $I$。$N\equiv1\bmod6$ 时两边的标准 $C_N$ 在这些标记上相同，特别 $p^2,p^4$ 皆然。$N$ 为平方指数时若中间除数带其它 tame 基变，仍全有相同 $p^{w-1}$ 因子。其它尖由 $\mathsf B$ 与基变的交换运输；单次 $C_p$ 可交换两个标记，本文取双次对应，不要求其逐臂、逐组件恒等。标准关系 $C_p^2=C_{p^2}+p^{w-1}\langle p\rangle$ 以及 $C_{p^2}^2\equiv C_{p^4}\bmod p^2$ 也见同除数和。

对 $\bar H=(de_\eta)^w vQ\in\mathcal V_\kappa$，在全部 $A(s)=0$（含 $0$）求 $T(s)=-Q(s)/(r_sA'_s)$，以次数 $<\deg A$ 插值。$rA'$ 在 $b\mapsto\zeta b$ 下不变，故 $T$ 在原两角 $\mathscr T$，且 $Z^\circ=Q-\mathscr K(T)$ 可被 $A$ 整除。在正角 $Z^\circ=P(B)B J_+$，负角 $Z^\circ=b^2P(B)J_-$；$\deg J_\pm\le n$。R1802.(2) 的 weight-two 微分在第一块上是 $d(T/A)$，在第二块上是 $Z^\circ db/(rA^2)$，仅有位于 $\mathbf F_{p^2}$ 的简单极，在 $\mathbf P^1_b$ 无穷正则。因此双次相对 Cartier 在前者为零，在后者为恒等；tame 相位是 R1802 §1 的同一标记。于是
$$
 \bar{\mathsf B}H_{v\mathscr K(T)}=0,\qquad
 \bar{\mathsf B}H_{vZ^\circ}=H_{vZ^\circ},\qquad
                   \bar{\mathsf B}^2=\bar{\mathsf B}\quad\text{于 }\mathcal V_\kappa .
                                                                    \tag{6}
$$
在 $\mathcal V_O$ 上 ordinary 投影为
$$
          E_{\rm ord}=3\mathsf B^2-2\mathsf B^3.                     \tag{7}
$$
因 $(\mathsf B^2-\mathsf B)^2=0\bmod p^2$，直接代多项式得 $E_{\rm ord}^2=E_{\rm ord}$，且约化为 $\bar{\mathsf B}$。其像上 $\mathsf B$ 为单位，核上 $\mathsf B$ 幂零；这也是有限格乘法 $\mathsf B$ 的 Fitting 分解。两臂共用此投影；奇返回勿预先当作定一臂。

$\bar{\boldsymbol H}_\Omega$ 总属 (6) 的第一块。于是
$$
      \phi(T)=\overline{ E_{\rm ord}{\boldsymbol H}_\Omega/p}
                   \in\operatorname{im}\bar{\mathsf B}
$$
是整个约化 pure 格上的线性映射，改提升加 $p\Omega'$ 不变。对于 $\ell\equiv1\bmod6,\ \ell\ne p$ 素数，它由 (2),(7) 与 $\ell\chi_\ell^{-1} C_{\ell,w}$ 交织。设 $T$ 属原 CM 特征的实际剩余局部因子；更一般只须对上述全部分裂素数落入相同的广义特征空间。以下证明在这个确切子空间上 $\phi=0$。

若这个像非零，它在 $\Gamma_1(36)$ 的剩余 ordinary Hecke 模内给出公共分裂素特征，包括广义特征有非平凡幂零时：先取该像的一个简单次商，再用全部可交换的标准 Hecke 和 diamond 生成模；分裂良算子所得广义特征不变，$\mathsf B$ 可逆。在代数闭剩余域取共同特征。所用完整整 Hecke 像嵌入自由尖格的 End，故有限且无 $p$ 挠；该最大理想包含一个不含 $p$ 的极小素理想，扩充系数即给特征零共同特征系统。按特征零新旧分解取同良特征的 primitive 新形式，tame 导子除 $36$，nebentype 为相应 tame Dirichlet 角色。由 $C_p^2=C_{p^2}+p^{w-1}\langle p\rangle$、$\mathsf B\bmod p$ 可逆，$a_p$ 是单位；选 $X^2-a_pX+p^{w-1}\langle p\rangle$ 的单位根作 $p$-stabilization，保分裂良素的系数。这一段不把原满六的一条任意向量直接当作 $\Gamma_1(36p)$ 的规范新形式。

对这个权 $w=2p\ge2$、$(36,p)=1$、实际 tame nebentype、在 $p$ 采用单位根的特征系统，ordinary 局部定理给在 $D_p$ 的一条未分歧一维商；保稳定格约化后，惯性半单化仍有平凡角色。定理只需 $p\ge5$、单位根与所述权、层，未假定剩余特征已区分。可核 Haruzo Hida，*Galois deformation, modular lifting and $R=T$ theorems*（2015-11-21），§4.1 Ths.4.1–4.2，印 pp.15–16（其中 level $Np$、$(N,p)=1$、任意 $\psi\bmod Np$）。原 ordinary 定理见 Wiles，*On ordinary $\lambda$-adic representations associated to modular forms*，Invent. Math. 94 (1988)；Wiles，*Modular elliptic curves and Fermat's last theorem*，Ann. Math. 141，印 pp.480–481 另在权二原格明写未歧商和本位单位根。这里一般权形状使用前述 Th.4.2，不将后文的权二语境替代 $2p$。出处：[Hida §4.1](https://www.math.ucla.edu/~hida/205a.1.15f/Lec15f.pdf#page=15)，[Wiles 1988](https://doi.org/10.1007/BF01394275)。

另一方面在每个 $\ell\equiv1\bmod6,\ \ell\ne p$，同一个原 $\chi_\ell/\ell$ 把原 CM 好 Hecke 特征按照 (2),(4) 送至 $f_{w-1}$ 的 $a_\ell$。这些素数在 $K_0=\mathbf Q(\zeta_6)$ 完全分裂。其 Frobenius 在 $G_{K_0}$ 的共轭类（并取各上位）稠密：对任一含 $K_0$ 的有限 Galois 商，在 $G_{K_0}$ 所给元素的 $G_{\mathbf Q}$-共轭类皆在这个指标二子群，Chebotarev 后选择上位即可。因而两剩余迹在整个 $G_{K_0}$ 上相同。维数二且 $2\ne0$，由 $2\det g=(\operatorname{tr}g)^2-\operatorname{tr}(g^2)$ 和 Brauer–Nesbitt，限制后半单化相同。此处没有用未知 inert $r_0$ 的特征值。

$f_{w-1}$ 的限制是 $K_0$ 两共轭 CM 角色。可直接从 (1687.9) 的主理想式在 $p$ 的幂剩余看惯性：该 Hecke 人物的有限 tame 导子为 $(\sqrt{-3})$，$p$ 在 $K_0$ 惰性；在 $K_{0,p}$ 的 $\mathbf F_{p^2}^{\times}$ 上，经局部互反归一，两惯性指数是 $2p-1$ 与 $p(2p-1)\equiv2-p\bmod(p^2-1)$（若取反 Artin 约定，两者同时取负）。例如用全局主元同时模 $\sqrt{-3}$ 为 1 且模 $p$ 为给定非零剩余类，主理想的特征值正是其 $2p-1$ 次幂；由主 idèle 互反得本位单位角色，另取共轭给第二个。两指数均非零，且两者不等；$K_{0,p}/\mathbf Q_p$ 是未歧二次故惯性群不变。这里用的是限制到 $G_{K_0}$ 后的两个非平凡惯性成分，不称在 $I_p$ 上绝对不可约。与 ordinary 的平凡成分矛盾。因此 $\phi(T)=0$ 在该整个剩余局部块成立；此证不要求同块只有一条特征线，更不把别的剩余块自动着色为 CM。

对这个块内的 $T$，改取 R1796 的 canonical pure 输入 $\iota^\circ(\widetilde T)$。则 ${\boldsymbol H}=H^0_{\widetilde T}+p H_{vZ^\circ_T}$。由 $\mathsf B H^0_{\widetilde T}=pV_1\bmod p^2$ 及 (6),(7)，
$$
 \overline{E_{\rm ord}H^0_{\widetilde T}/p}
   =(3\bar{\mathsf B}-2\bar{\mathsf B}^2)\bar V_1
   =\bar{\mathsf B}\bar V_1
   =\overline{C_{p^4,w} H^0_{\widetilde T}/p}.
$$
在 $p H_{vZ^\circ}$ 上 (7) 只需约化，给 $pH_{vZ^\circ}$。综之有固定的全部坏槽
$$
 \boxed{\quad H_{vZ^\circ_T}
           =-\overline{C_{p^4,w} H^0_{\widetilde T}/p},\qquad
  a_j(H_{vZ^\circ_T})
           =-\overline{a_{p^4 j}(H^0_{\widetilde T})/p}.\quad}        \tag{8}
$$
这些是权 $2p$ 的整全纯参考，没向实际 $\Theta_{\rm phys}$ 要求超过模 $p^2$ 的精度。输入 $\widetilde T$ 任改 $pV$，附加项有 $\bar C_{p^4,w}H^0_V=0$，故 (8) 无变化。$1\le j\le p-1$ 的 (8) 在一个真尖已给 $(de_\eta)^{2p}vZ^\circ_T$ 全部负主部；以 $vZ=0$ 的标记 CM 点定常数，或用 R1678 的 $b$ 多项式部，即可完整恢复。更直接地，在全 Fermat 取 (8) 的截面后除 $(de_\eta)^{2p}v$ 给整个多项式。前驱 $w_0^{\rm pred}$ 指 R1269 的 $qw_0^{\rm pred}=g-\eta e$ 时，(8) 适用于它在上述 CM 剩余因子的实际投影；若输入带其它 residual 因子，须保留那些分量。对块外，等式的准确差是 $+\phi(T)$，没有由任一坏算子在 mod $p$ 杀初层就删掉它。

## 4　直接代指定三 CM 第一位、固定 $P$ 及合法 whole 补

设 $y_0\ne0$ 为原同盘共同首根，$T$ 是实际 $\bar{\mathcal M}$ 的输入并属于 §3 的剩余块。两角按同一整权 $\rho_N^\pm([y_0])$ 合计，设 $\mathfrak J_y^q$ 是 R1699 两次整左逆所得的原完整整三 CM 行（保 $12d^K$、原 ram 和全部指定权）。由 R1678.(12,17–20)、R1802.(11–12)，
$$
 \overline{\mathfrak J_y(\iota^\circ(\widetilde T))/p}
  =\overline{\mathfrak J_y^q(\Theta_H(\widetilde T))/p}
    -\sum_{\pm,N}\bar\rho_N^\pm(y_0)\,N\,
                 \overline{a_{p^4N}(H^0_{\widetilde T_\pm})/p}.          \tag{9}
$$
因为 $p\mathcal C_{vZ^\circ}$ 的 $a_N$ 是 $pN a_N(H_{vZ^\circ})$，故 (8) 给负号及这一个 $N$，包含 $p\mid N$ 时其剩余零值。第一个整和在所给 whole 约化的共同首根才除 $p$；按 R1802.(14)，其中 Fourier 输入可准确换 $N a_N(H^0_{\widetilde T_\pm})\bmod p^2$。这一式消除原来指定伴随行所需的整套 $J_\pm$ 与 ordinary 首位，并保持有限 $p^4N$ 的实际输入；它不需要某条任意的局部补偿向量。特别在 R1800 的六个负测试中，仅对其**实际线性组合属于此块**时即可使用；原六列的全秩不保证投影后仍有同一秩。

若 $\Omega^\sharp=\iota^\circ(\widetilde T)+p\Omega_V$ 在原整 $\mathcal M$，准确另加 $\bar{\mathfrak J}_y(\Omega_V)$。全部合计后原值为
$$
 N_y(\bar\Omega^\sharp)= -\bar K_\diamond\!
   \left\{\overline{\mathfrak J_y^q(\Theta_H(\widetilde T))/p}
    -\sum_{\pm,N}\bar\rho_N^\pm N\,
            \overline{a_{p^4N}(H^0_{\widetilde T_\pm})/p}
    +\bar{\mathfrak J}_y(\Omega_V)\right\}
    +G_\star(\mathscr D T).                                             \tag{10}
$$
$G_\star$ 在 R1683、1794 的原有理盘，仍取两整 GH 括号合并后除 $p$、临界端和两份上带；共同的导数数字只取一个 $\delta\in\mathbf F_p$。一般 $I$ 不指定一个自由的 $V$。

在 R1796.(14–15) 的可提升分支，对纯负输入取该文确定的 $a_{\rm ev}$ 及整提升。R1802.(13) 的固定 $P=(p-1)D_0$ 项需要计算 $\mathcal L_2(\iota^\circ(\widetilde U))/p$，$\bar U=\bar M_{a_{\rm ev}}T$。因 even Hecke 保存上述剩余因子，仍能对这个 $U$ 用 (8)。给
$$
 \Pi_U^\circ=W_{\widetilde U}
         -\frac{C_{p^4,w}H^0_{\widetilde U}}{(de_\eta)^{2p}v}
             \pmod {p^2}.                                                 \tag{11}
$$
以 (3) 计算完整 $\nu_{\rm ord}(\iota^\circ(\widetilde U))$；(11) 的被减项整体是 $p$ 倍且在同一有界格中。它正是 R1608.(8) 的 $F$，连同 $\mathscr D\bar U$ 供 R1608.(7–10) 的所有 $1/2,1/6$ 真 trace、old/top、三 CM 两接口、全部 SS 与 $p+j$ 高列，不能用其中一个单点值代整个 fixed-point 读数。R1802.(8) 给 $M_{a_{\rm ev}}\widetilde T=\widetilde U+p b_{a_{\rm ev}}$；于是 (10) 的 $V$ 项由 R1802.(13) 以这个确定的 (11) 和 $-\bar{\mathcal L}_2(\Omega_{b_{a_{\rm ev}}})$ 一起计算。对其它局部主 $I$ 保 R1796.(16–17) 的真实整两 periods；更一般的非主 $I$ 只用原 whole 提升。此处已给同剩余块的指定 canonical 修正与 fixed-$P$ 函数；它们连同 $G_\star$ 的总值在给定原根是否落于共同导数线仍未判定。
