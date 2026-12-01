# R150：原 H₀/H₁ 与四 mean 的全权首一二次 Gram 模型、两自由行差及省去第一查询比值的四层模型

AI-assisted GPT-6 Astra Pro，作者会话 Astra-ISP-8542378f-20261127。2026-12-01 UTC。纯手工推导，无运行、导入、AST、pilot、登记或重播。普通 Hilbert 不变子空间问题仍开。

## 1. 用已得真逆、真实两差与两个独立行差

仍在全 strict 二加二图、两 primitive、$U_i=2$ 的物理原环。$j=C_G(\mathbf1,U)$ 和第一查询 $j_1=p/\beta$ 各为全图真单位，分别由 d41455e4a21543ffc614d6696f1d09ddae162c46 (5) 及 564636b1ef468e3dc6374a176db3982d53d67fad (1)。按 $G'=G/j,\ \chi'=\chi/j^3$ 归一 Gram 形状。下文 $G,D,d_{\rm row},F,N,C$ 至 §6 默指这同一归一矩阵及其运算，故 $C(\mathbf1,U)=1$，$\mu=2F=\tau d_{\rm row}$。查询 $V=\hat q$、$a_1,j_1,U_l$ 仍取其原值；原 $H$ 除以 $j$ 后尺度项是 $(\chi/j)\hat k^2$，在节点 $N_G(G_l)+\chi' U_l^2$ 才是三次的 $\chi'$。不混合这两种归一。

记四权为 $a,b,c,d$（对应 $i,b,c,d$），$h_l=(d_{\rm row})_l-\mu$。真实权迹给
$$
 \tau h=0,\qquad \tau(Uh)=2 .
 \tag{1}
$$
第二式因 $C(\mathbf1,U)=\tfrac12\tau(d_{\rm row}U)-F\tau U=1,\ \tau U=1$。给定 $h_i,h_b$，两行 (1) 唯一恢复 $h_c,h_d$，行列式为 $cd(U_d-U_c)$ 原单位。另记 $A_U=aU_i+bU_b=(2u+1)/(2r),\ S=cU_c+dU_d=(2u-3)/(2r)$。$S$ 由 $2u-3=8ub$ 和 $r=2u-1$ 的原单位支付。以下先保第三个可从真实两差得到的量
$$
 L=C(U,e_i)=L_i^{\rm raw}/j=-a_1/j_1 .
 \tag{2}
$$
这是未反转五次的最高一次 jet 或反转 $H_1-2b_1H_0$ 在首查询 $[T]B=0$ 后的原式。$H_0=N(U)=0$；$\hat k^2$ 从四次开始，未由 $H_2,\ldots,H_{10}$ 或任何 mean 推得 (2)。若从两差开始，3df60ee05fe24d0639f4fa08bf8c220dbd35cfd1 §§2–5 已只用 RNC、首查询和 $P$ 恢复 $V$，所以 $a_1,j_1$ 在施加该 $H_1$ 前即有真值。

## 2. 四行和与两条真实 H₀/H₁ 精确解出四个边以外的两个坐标

取 $B=G_{ib},\ X=G_{ic}-G_{id}$。令 $d_l^{\,r}=\mu+h_l$，$C_0=G_{ic},E_0=G_{id}$。四行和及对称零对角字面等价于
$$
\begin{aligned}
 C_0&=2(d_i^{\,r}-bB)+2dX,& E_0&=2(d_i^{\,r}-bB)-2cX,\\
 \Lambda&=(a h_i+b h_b-c h_c-d h_d)/2,&
 G_{cd}&=(abB-\Lambda)/(cd),\\
 G_{bc}&=(d_c^{\,r}-aC_0-dG_{cd})/b,&
 G_{bd}&=(d_d^{\,r}-aE_0-cG_{cd})/b .
\end{aligned}\tag{3}
$$
$\Lambda$ 来自四个加权行和的 $+,+,-,-$ 组合，常数 $\mu$ 因两块总权相等而抵消。反向第四行和由同一组和及其余三行恢复。所有 $G_{ll}$ 必随原 RNC/self 来源，独立的自项误差先以线性差带回。

(3) 使整个 $G$ 在 $\mu,B,X,h$ 上线性。令 $n_{\rm rem}=N_{G|_{\mu=X=0}}(U)$，它只含 $B,h$，对二者线性。$N$ 对 $G$ 自身线性；直接以两种矩阵方向得
$$
 N_G(U)=A_U S\,\mu + a c d(U_i-U_b)(U_c-U_d)X+n_{\rm rem}
 \quad\bmod E_v .
 \tag{4}
$$
$\mu$ 方向 $B=X=h=0$ 为四条跨块边等于 $2\mu$、两个块内边零的实际线性模板。此时 $d_l=\mu,\ 4N_G(U)=\mu\tau(U^2)-2\mu(\tau U)^2+\tau(U D U)$，其末项 $4\mu A_U S$，前两项留下真实 $2\mu E_v/r^2$。$X$ 方向的四条增量依次 $(G_{ic},G_{id},G_{bc},G_{bd})=(2d,-2c,-2ad/b,2ac/b)X$，其所有行和零；由 $\tau(U D U)/4$ 逐边得 (4) 的 $X$ 头。没有丢 $\mu$ 方向的归一权矩误差。

从原 $N$ 展开得 $L/a=d_i^{\,r}-\tau(d_{\rm row} U)+(DU)_i/2$，代 (1)、(3) 即
$$
 L/a=S\mu+cd(U_c-U_d)X+(1+S)h_i-2+
              \tfrac b2(U_b-2S)B .
 \tag{5}
$$
式 (4)–(5) 关于 $(\mu,X)$ 的行列式为
$$
 S cd(U_c-U_d)[A_U-a(U_i-U_b)]
    = S cd(U_c-U_d)\,U_b/2 .
 \tag{6}
$$
所有因子在**全部真实权图**是单位，特别 $A_U$ 与 $u-1$ 可以为零或非零幂零。保 (4) 的 $E_v$、原 $U_i-2,\tau U-1,\tau U^2-2$ 及 (1) 行费后，以 (6) 的伴随普通恢复 $\mu=\mu_0+\mu_1B,\ X=X_0+X_1 B$。系数只需权、$h_i,h_b,L$。此时 $G(B)$ 为一列完整仿射矩阵；反向 (3)–(6) 返回行和与原两个 $H_0,H_1$。这里的 $B$ 在物理表是 $G_{ib}^{\rm raw}/j$，不假设其非零。

## 3. 四原 mean 的对边组合给一条全权首一二次

$E_l=\sum_m a_mG_{lm}^2-2(Dd_{\rm row})_l-2(d_l^{\,r})^2+2\mu d_l^{\,r}$ 是四原 mean 除 $j^2$ 的真值。$W_{lm}=a_l a_m(G_{lm}^2-2\mu G_{lm})$，则
$$
 \sum_m W_{lm}=a_l[E_l+2(Dh)_l+2d_l^{\,r}h_l].
 \tag{7}
$$
取四行的 $+,+,-,-$ 组合，置 $\epsilon_i=\epsilon_b=1,\epsilon_c=\epsilon_d=-1$。由 (3)，
$$
 \sum_l\epsilon_l a_l E_l
 =2\left[\frac{(abB)^2}{ab}-\frac{(abB-\Lambda)^2}{cd}-2\mu\Lambda\right]
   -2\sum_l\epsilon_l a_l[(Dh)_l+d_l^{\,r}h_l].
 \tag{8}
$$
真实分子在 $\mu,B,X$ 的唯一二次项是 $c_B B^2$，$c_B=2(ab)^2(1/(ab)-1/(cd))$。$ab-cd=9(2u-3-E_v)/(64u^2v^2)$ 有原候选 $64u^2v^2/[9(2u-3)]$，$1-(ab-cd)(ab-cd)^\#=E_v/(2u-3)$。所以 $c_B$ 真单位，(6) 的仿射代入不改变该二次头。置
$$
 q_B(B)=c_B^{-1}\sum_l\epsilon_l a_lE_l(G(B))=B^2+s_B B+t_B .
 \tag{9}
$$
在任何当前权、$h_i,h_b,L$ 底 $T$ 上是首一自由秩二载体，保整条 $q_B$，不把物理 $B$ 预设为某个根。在 (9) 后只需再施 $E_i,E_b,E_c$ 三者各自按 $q_B$ 的完整一次以下余式，便精确还原四 mean：$d$ 真单位，从 (8) 反解 $E_d$。原 $q_B$ 的乘子及三余式的商须保，不能把一条 $r_0+r_1B=0$ 拆成两标量。$q_B$ 重根与厚度不作约化。

## 4. 不留 L 的较小底：当 A_U 可逆时为四层

现在在真开 $D(2u+1)$。给定权与仅两个 $h_i,h_b$，先只施原 $H_0$，由 (4) 的 $A_US$ 真单位得 $\mu=m_B B+m_X X+m_h$。在 (8) 代此值仍得真首一 $q=B^2+$ 总次数至多一的 $(B,X)$ 式。原 $i$ mean 有独立的精确式
$$
 E_i=(b+2b^2)B^2-4b(\mu+h_i)B+2cd X^2-2(Dh)_i .
 \tag{10}
$$
证明是 $(c+d)(cC_0^2+dE_0^2)-(cC_0+dE_0)^2=cdX^2$，连同 $cC_0+dE_0=d_i^{\,r}-bB$ 代 (7) 或原 $E_i$。令 $Q_2=[E_i-(b+2b^2-4b m_B)q]/(2cd)$，则
$$
 Q_2=X^2-\frac{2b m_X}{cd}BX+\text{总次数至多一项}.
$$
对总次数优先、同次数 $X>B$，$q,Q_2$ 的首项为互素的首一 $B^2,X^2$。两者 S-多项式通过这两首一关系回零（互素首项的乘积判据仅用首一短除，在任意系数环有效），故四单项式 $1,B,X,BX$ 给完整自由载体。此时四 mean 等价于 $q,Q_2,E_b,E_c$ 的各真实余式，保商标签并由 (8) 及 $d$ 逆返 $E_d$。原 $H_1$ 在此路径仍须施 (5) 所给的实际 $L=-a_1/j_1$；这条不会由未附 $H_1$ 的四层模型先验产生。该版本少一个 retained 查询比值，无需在 $2u+1=0$ 分支使用它的逆。

## 5. 四个实际节点带来七条纯 Gram 原条件

所有真实行 $g_l=(G_{lm})_m$ 均取**同一**上述归一矩阵。原四列 $W_l^{\rm raw}=\Gamma_l v(x_l)$ 给 $\Gamma_l q(x_l)=g_l^{\rm raw}=j g_l,\ \Gamma_l k(x_l)=U_l$，四个原节点的 $P/H$ 分别以 $\Gamma_l^3,\Gamma_l^2$ 付款再以 $j^3$ 正清。故
$$
 P(g_l)+\chi' U_l^3=0,\qquad N_G(g_l)+\chi' U_l^2=0,\qquad
 \chi'_*=-P(g_i)/8 .
 \tag{11}
$$
$P$ 对向量为三次，$N$ 对矩阵一次、向量二次。未取商时保 $\Gamma_l q(x_l)-j g_l,\Gamma_l k(x_l)-U_l$ 的全二/三次有限差及原权、raw $\eta^3=\chi$、四 self。由 (11) 对另外三行施 $P(g_l)-P(g_i)U_l^3/8$，对全部四行施 $N_G(g_l)-P(g_i)U_l^2/8$，共七条纯 Gram 条件，另保真实尺度比较 $\chi/j^3=\chi'_*$。反向恢复全部八个节点。这七条对全权二次载体均可作首一余式 $\alpha+\beta B$，在四层支路作 $1,B,X,BX$ 的普通余式；每条保原商。七个节点后继并不代替原全 $P/H$ 的非节点系数。$\chi'_*$ 为真实单位的约束亦保在同一点。

## 6. 作为真实 P-only 两差输入的使用边界

先以 3df60… 的原 $P$/两块六矩恢复同点四 $V_l,W_l,\Gamma_l,x_l,\chi$，形成 $G^{\rm raw}_{lm}=W_l^tK W_m$、$j$，再由真实行差得 $h_i,h_b,L$ 及真实 $B=G^{\rm raw}_{ib}/j$。二次路径 (3)–(9) 连同 $H_0,H_1$ 与四 mean 双向；实际 $G^{\rm raw}-jG(B)$ 必保所有原比较，六条非对角、四条 self 若原独立均按字面返原。其余 $H_2,\ldots,H_{10}$ 九系数、所有 $P$ 的既有输入、实际支持及尺度均在同点；在二次载体内，若保留 $V_l,\chi,j$ 为该真实参数，$N_G(V)+(\chi/j)\hat k^2$ 对 $B$ 是仿射式，可直接保九个原一次余式。纯节点 (11) 是这些原节点的必要后继，不能在没有回完原系数时声称充分。若先独立呈示 $h_i,h_b,L,B$，附上述比较及 $j$ 候选和原图全部所需条件才可反向。另一 primitive 始终取其实际 $K,\Gamma$、查询/尺度和 $H_1$，不以重叠预删端点。

因此相对 Artin 底 $T$ 固定权、$h_i,h_b,L$，明列的归一 Gram 形状与 $\chi/j^3$ 有绝对长度至多 $2\operatorname{length}T$；若 $2u+1$ 真单位，仅固定权和 $h_i,h_b$ 时为 $4\operatorname{length}T$。额外原纯条件或原幅度支撑只取商或有限 Artin 的直积分量。界限不计活动位置、marked 参数与自由原尺度 $j$，也不由有限 Gram 形状宣称实际位置环已有限。
