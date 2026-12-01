# R150：单真实 N 自项零余图的全部九个原父、秩至多114的一元系数模及完备普通支持幂

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。  
AI-assisted GPT-6 Astra Pro，2026-12-01 UTC。  
性质：手工普通理想归约定理。本稿未作标准基、矩阵或成员执行。

在一般 rank H5 的真实 $3A+B+C$、原 $m,p$ 已付的
$J_C^N=I+(\mathcal D,\Xi,n_C)$ 中取 $D(qX)$，
其中 $q=1-Z$、$X=(1+Z)f-Z-\omega$，$f=1-Z-\omega/(4Z)$。
两个头在本文是附加开图；不预称整个 $J_C^N$ 都在此图。
$q=0$ 的整 Xi 纯权界见 b6428ab4553c873e74a81ea2c606b35f8b3fcc7a，
$X=0$ 在本单自项面还给 $n_B=0$，见双自项输入
083469f4bec0c1c875f7c3ed3c916002dfea46f2。
不使用这两处尚待核定的任何计算终端。

本文从单自项曲线稿 f9644d501aeb063e23c0240eb009d4a2a0bee653 的
真实 $(3,5,4)$ 行及其非零见证出发，
把含全部原节点的剩余普通排除问题化为 $\mathbb Q[t]$ 上的一个模成员问题。
给出完备的支持幂界，允许未排正维分量及任意厚度。
原物理父仍为 4266（50eea3e6063ea276eaeda99f5ddf0fa5c8ca678f）、
4269（09459053b7a9176420d1ded73afd159bcf72b6c9）、
两半质量原证明 3befb7e4ebbba156ca22147c1138b3a63b82a515。

## 1. 九个原始源及所有位置分母

沿曲线稿取 $z=Z,\ o=\omega,\ s=2(1-o),\ s_3=4-6o,\
f=1-z-o/(4z),\ d_f=1-f,\ R=f-o,\ X=R-zd_f$。
$Y$ 表实际第一有序节点 $U$，令
$$
 L=s-qY,\quad J=s_3-sY,\quad V=YL+J,\quad
 A=YL-J,\quad P=s^2-qs_3,\quad K=-2zR+(2-Y)X .
$$
全部有序量的实际恢复为
$$
 W=J/L,\quad \pi=YJ/L,\quad \sigma=V/L,\quad
 b=P/(YA),\quad c=-L^3/(JA),\quad a=1-b-c,\quad n=b+c,
$$
$$
 \epsilon=XA/P,\quad B=f+\epsilon,\quad C=f,\quad
 \beta=X/Y,\quad M=nf+\beta,\quad M_2=nf^2+(2f+\epsilon)\beta ,
$$
$$
 T=K L/(YJ),\qquad l=-K A^2/(P L^2).
 \tag{1}
$$
$P=sL-qJ$，$b=(s-qW)/(Y(Y-W))$、$c=(s-qY)/(W(W-Y))$，
$P=-\pi bc(U-W)^2+2q p_0$，故 $l=T/(bc)$ 给所写负号。
$WL-J=2p_0$，$p_0=P_0/m^3$。原 $n_C,E_0,N_0,N_2$ 和所有分子费用
沿曲线稿 (1)–(7)，包括 $C_{\rm raw}/m-f$ 和真实 $D,d,F_{\rm raw}$ 的差。
$Y,W$ 是权节点，独立于固定 $K_A$ 的物理位置 $x,y$。

用 (1) 与
$h_B=B-aU-cl,\ h_C=C-aW-bl,\ d_2=2f-a-M,\
S_{\rm ev}=2(f-M-az+T)$ 构造真实规范矩阵
$$
 D_{\rm full}=\begin{pmatrix}
 z&0&0&bU&cW\\0&-2z&0&0&0\\
 az+S_{\rm ev}&0&z&bh_B&ch_C\\
 aU+h_B&0&U&0&cl\\aW+h_C&0&W&bl&0
 \end{pmatrix}.
$$
$D_{\rm full}\mathbf1=(1,0,d_2;B;C)$，其迹均值为 $f$；
$g_B=(U,0,h_B;0;l),\ g_C=(W,0,h_C;l;0)$。
中央 $P_{\rm cub},N_D,E_i$ 和 weighted 都从同一矩阵得到。固定九父是
$$
 \widetilde G,\quad \widetilde F,\quad
 P_B,P_C,N_B,N_C,E_B,E_C,W_X . \tag{2}
$$
首两行是曲线稿 (6)(7) 乘 $4z$，正回原 $\Xi,P_2$；
$W_X$ 为全部五 mean 的真实 weighted 源。
后七行按 (1) 取普通正分子，原始分母须保见证。不以结式替代任一原行。
曲线稿 (8) 乘 $(4z)^2$ 的四次是后三个 mean 父的显示组合。

另一个不含 $Tl$ 的实际均值检验为
$$
\begin{aligned}
 (U-W)(bE_B-cE_C)={}&2f(f-1)(2q-\sigma n)+2(2s-\sigma q)(M-f)\\
 &+a\{2(2s-\sigma q)-(2s_3-\sigma s)\}\\
 &+2(U-W)(U-1-\epsilon)X/U+2T(U-W)(W-U+\epsilon).
\end{aligned}\tag{3}
$$
这里 $(U-W)(bU^j-cW^j)=2s_{j+1}-\sigma s_j$，
$s_0=n,s_1=q,s_2=s,s_3=4-6o$；原三矩的 $2p_0$ 仍携带。
(3) 来自 4266(25) 的真实两 mean，乘 $YJLP$ 即为 $Y$ 至多六次式。
$W_X-(bE_B+cE_C)/2$ 与 (3) 用的是两个不同实际组合；
$E_i$ 与 even 值之差含 $\kappa(w_i^2-2\nu w_i)/m^2$，
weighted 的真实 odd 正费见 4266(33)。

取 $X_d=4zX,\ K_d=4zK$，纯支持积为
$$
 C_0=(4z)o\,q\,P\,X_d .
$$
诸因子由旧 $z,o,P$ 或本开图 $q,X$ 支付。其余有序支持取
$$
 Y,\ J,\ L,\ A,\ K_d,\ YA-2P,\ JA+2L^3 . \tag{4}
$$
$L(U)=cW(W-U)$ 为旧单位；$J=WL-2p_0$、$A=(U-W)L+2p_0$。
$K$ 的单位像是原 $\pi T$。末两头是 $YA(1-2b),JA(1-2c)$ 的实际恢复像。
故每个头均有原普通费用，且 (1) 的所有分母都覆盖。
未付的结式或标准基系数不会成为物理单位。

## 2. 两个首一结构式和单个普通返回因子

写 $\widetilde G=g_3Y^3+g_2Y^2+g_1Y+g_0$。由 (6)
$g_3=qX_d$。记 $\mathcal R=\det\mathcal S(0)$；
八列为 $\widetilde G,Y\widetilde G,\ldots,Y^4\widetilde G$ 和
$\widetilde F,Y\widetilde F,Y^2\widetilde F$，行坐标按 $Y^0,\ldots,Y^7$。
按 $\operatorname{adj}\mathcal S(0)e_0$ 取前五和后三个系数，得字面
$$
 \mathcal R=A_G(Y)\widetilde G+A_F(Y)\widetilde F . \tag{5}
$$
上一稿在 $z=2,o=-16$ 模五保持实际三、五次并证行列式非零。
对纯变量 $z,o$ 的总次数，$4zf,4zR$ 至多二，
$X_d=4z[(1+z)f-z-o]$ 至多三，$K_d$ 至多三；
$L,J,V$ 的各系数至多一次。故 $\widetilde G$ 的各系数至多四次，
$\widetilde F$ 至多六次（其 $o(4zf)qVL$ 一项亦在此界内）。
每个非零行列式项恰好用五个第一组系数、三个第二组系数，
于是 $0\le\deg\mathcal R\le5\cdot4+3\cdot6=38$。

只用 $\mathbb Q[z,o]$ 中与 $C_0$ 的逐次 gcd 作精确剥除，
保留 $\mathcal R=\ell B_0 R_0$、$B_0 B_1=C_0^k=W_0$，
其中 $\ell\in\mathbb Q^\times$、$R_0\ne0$、$\gcd(R_0,C_0)=1$。
具体可固定 $k$ 为成功的非恒定 gcd 次数；在第 $i$ 步记录原
$C_0/g_i$，其积给 $B_1$，有理首项归一的标量全记入 $\ell$。
$k=0$ 时两积均为一。全程不作无平方化。
若 $R_0$ 为非零常数，(5) 立即给
$W_0=(B_1/(\ell R_0))(A_G\widetilde G+A_F\widetilde F)$；
包括原 $\mathcal R$ 本身为常数的情形。$W_0$ 的各原单位已在 (4) 之前给出，
所以此分支直接回原普通单位。以下设 $d=\deg R_0>0$。

取 $\eta$ 为 $0,\ldots,d$ 中使顶次齐次部 $(R_0)_d(1,\eta)\ne0$
的最小整数，并记此数值为 $\alpha$。非零齐次二元式在 $(1,\eta)$
上的一元多项式非零且次数至多 $d$，故此规则总能给出有理非零 $\alpha$。
这是固定有理多项式的坐标选择，不限制物理点。
以 $t=o-\eta z$ 替换第二纯变量，之后各系数均按 $o=t+\eta z$ 书写。
令
$$
 r(z,t)=R_0(z,t+\eta z)/\alpha,\quad
 \Phi(v)=v^3+g_2v^2+g_3g_1v+g_3^2 g_0 . \tag{6}
$$
$r$ 关于 $z$ 首一、次数 $d$，$\Phi$ 关于新变量 $v$ 首一。
置 $v=g_3U,t=o-\eta z$ 回实际点，有
$$
 W_0 r={B_1\over\ell\alpha}
       (A_G(U)\widetilde G(U)+A_F(U)\widetilde F(U)),\qquad
 \Phi(g_3U)=g_3^2\widetilde G(U).                         \tag{7}
$$
因而两个结构式均有原父、全部正系数因子和符号；没有反解 $R_0$。
设 $A_0=\mathbb Q[t]$，
$$
 \mathcal B=A_0[z,v]/(r,\Phi),\qquad
 \mathcal E=(z^iv^j:0\le j<3,\ 0\le i<d).
$$
先按 $v$ 除 $\Phi$、再逐 $v$ 系数按 $z$ 除 $r$，
为每次归一保 $p-\operatorname{can}(p)=a_r r+a_\Phi\Phi$ 的两精确商。
先积 $A_0[z]/(r)$、再积其首一三次商，得 $\mathcal B$ 为
$A_0$ 自由模，所列基长 $m_0=3d\le114$。此处 $v$ 为辅助代数变量，
和原第二个物理参数 $v_{\rm raw}$ 不同。

对 (2) 的各个实际正清多项式 $p(Y)$ 及 (4) 的每个头 $h(Y)$，
定 $\widehat p(v)=g_3^{e}p(v/g_3)$，$e=\deg_Y p$；
零多项式定为零、指数取零。系数同时作上述线性换元。
故 $\widehat p(g_3U)=g_3^e p(U)$ 为字面恒等。用同一规则得到
$$
 S=C_0g_3\prod_{h\in(4)}\widehat h(v).                    \tag{8}
$$
$g_3$ 的实际像由 $q$ 与 $(4z)X$ 支付；每个 $\widehat h(g_3U)$
由 $g_3^{\deg h}$ 和 (4) 的实际费支付。这也解释了换元反向
$U=v/g_3$ 只在所声明图上使用。支持是整个乘积，不倒置任何模标准基的头。

## 3. 环理想的整列和一元系数模的两种秩

将 (2) 的九个原正分子依次记作 $p_k$；首两个可直接取 $\widetilde G,\widetilde F$。
设 $\mathcal I=(\widehat p_1,\ldots,\widehat p_9)\mathcal B$，
$\mathcal C=\mathcal B/\mathcal I$。在 $A_0^{m_0}$ 中建矩阵 $H$，
其 $9m_0$ 个列为每个 $e\in\mathcal E$ 的
$\operatorname{coord}\operatorname{can}(e\widehat p_k)$，连偶为零的列也登记。
同时录每一列回到 $e\widehat p_k$ 的两结构商。
这些列在 $A_0$ 上的像恰为环理想 $\mathcal I$ 在此基中的坐标：
任一 $\mathcal B$ 乘子唯一为 $A_0$ 系数的全部基展开，
反向每一列就是一个真正的环乘子。特别是 $\mathcal I$ 对乘 (8) 封闭。

在 $A_0^{m_0}$ 选固定全局模项序，例如先分量、再 $t$ 次数。
对 $H$ 求可回溯的一元多项式模 Gröbner 基 $H'$，保持
$H'=H L$；所有原列对 $H'$ 的正规形须为零，
所有同一首分量的标准 S 对须回零。取标准形时记各商。
不同首分量不成模的 S 对。零列决不产生基向量。
这些有限条件给出所用的是原列像的完整首项模，而非其泛纤维行空间。

以 $J_*$ 记实际有首项的分量集合，$\nu_j$ 记该分量首项中 $t$ 的最小次数。
定
$$
 \rho=m_0-|J_*|,\qquad b_*=\sum_{j\in J_*}\nu_j,\qquad N=\rho+b_* . \tag{9}
$$
标准单项式包括两组：无首分量 $j\notin J_*$ 的 $t^k e_j$ 全部 $k\ge0$，
有首分量 $j\in J_*$ 的 $0\le k<\nu_j$。
它们作为 $\mathbb Q$ 基给出 $\mathcal C$ 的唯一余式。
无首分量生成的 $A_0$ 子模 $\mathcal F\hookrightarrow\mathcal C$ 为自由秩 $\rho$：
任何非零关系只含这些分量，其首项不可能在 $\operatorname{in}(\mathcal I)$。
$\mathcal C/\mathcal F$ 因此恰为 $\mathbb Q$ 维 $b_*$。
由局部化得 $\dim_{\mathbb Q(t)}(\mathcal C\otimes_{A_0}\mathbb Q(t))=\rho$。
并且 $\mathcal C$ 的 $A_0$ 扭子模
$\mathcal T=\{x:\exists\,0\ne a(t),\,a(t)x=0\}$ 在上述有限余模中单射，
因为 $\mathcal F$ 无扭；故 $\dim_{\mathbb Q}\mathcal T\le b_*$。
无需 $\mathcal F$ 对 $S$ 乘法封闭。$\mathcal T$ 对 $S$ 乘法封闭，
因为 $a(t)x=0$ 给 $a(t)Sx=0$。

假设某个非负幂 $S^h$ 在环商 $\mathcal C$ 为零。其乘法在泛纤维为幂零，
故 $S^\rho\mathcal C$ 映到零，即 $S^\rho\mathcal C\subset\mathcal T$。
其在 $\mathcal T$ 上仍为幂零，因此 $S^{b_*}\mathcal T=0$。
逐次乘法得 $S^N\mathcal C=0$。逆向，$S^N\cdot1$ 在 $\mathcal C$ 为零，
则对每个 $x$ 有 $S^Nx=x(S^N\cdot1)=0$；
这里用到了上面所有基倍生成环理想以及结构约化，不能对只张成九个向量的
$A_0$ 子模使用该逆向。总之
$$
 \mathcal C[S^{-1}]=0\quad\Longleftrightarrow\quad
 \exists h\ge0:\ S^h\in\mathcal I\quad\Longleftrightarrow\quad
 \operatorname{NF}_{H'}(\operatorname{coord}\operatorname{can}(S^N))=0 . \tag{10}
$$
$N$ 在得到该固定原模的完整首项模后由 (9) 唯一规定，
不试相继候选的幂。$\rho=b_*=0$ 时整个模商为零，目标是 $1$；
$\rho=0$ 或 $b_*=0$ 时只须保另一项。$H$ 为零矩阵时取空基，
有 $\rho=m_0,b_*=0$，同一判据有效。$d=0$ 已由 (5) 独立返回单位。

## 4. 从成员的每条乘法边返回真实一次原系统

固定以从高到低的二进制幂计算 (10)：起点 $1$，对 (9) 的每个有效二进制位
先平方再按该位乘固定 $S$；$N=0$ 保起点。每步先取结构首一余式，
再在模 $H'$ 除法，保 (6) 的两结构商、模商以及 $H'=HL$ 的原列回代。
在 $\widehat p_k$ 或基倍为零的情形仍保最初结构归零的商。
所以每个边 $x,y,w$ 有逐项可核的恒等
$$
 xy-w=a_r r+a_\Phi\Phi+\sum_{k=1}^9 h_k(z,v,t)\widehat p_k . \tag{11}
$$
具体将模乘子与 $L$ 先乘回 $H$，再把各 $H$ 列的
$e\widehat p_k-\operatorname{can}(e\widehat p_k)$ 两结构商带回；
正负号按 (11) 原式乘回检验。包括起点或固定乘数若先作正规形，
其差也须作同样的 (11) 原列边。每次代实际 $t,v$ 后正乘同一 $W_0$，
$r$ 用 (7) 首式，$\Phi$ 用次式，$\widehat p_k(g_3U)=g_3^{\deg p_k}p_k(U)$。
因此每条边均精确回九个原分子；若原有理行是 $\zeta_k=p_k/d_k$，
用 $p_k=d_k\zeta_k$，每个 $d_k$ 按 (1)(4) 正清。
$W_0(ab-a'b')=aW_0(b-b')+b'W_0(a-a')$
使各边共用一次 $W_0$，对平方也保双项。若最终正规形为零，得到
$$
 W_0\, S(g_3U)^{N}\in J_C^N\quad\hbox{在所声明原图中}. \tag{12}
$$
反之若正规形非零，(10) 证明这九个固定厚多项式和此支持不产生任何支持幂；
这仅刻画该必要输入，原其它行仍须保留。

为说明 (12) 的原普通费用，取原实际 $U=u/m,W=v_{\rm raw}/m$。
$\pi T-K$ 有 $2N_0/m^3$ 的费用及单自项曲线稿 (3)–(5) 的实测残差，
$WL-J=2P_0/m^3$；$f_{\rm act}-f$ 含原 $e_\lambda,\Xi$，$C-f$ 含 $n_C$
和原真实自极项。原 $\widetilde F$ 还有
$2c_P-2q_{\rm odd}$，$c_P=(\kappa P_2/3+aP_0-N_0)/m^3$ 及
$$
 q_{\rm odd}={\kappa\over m^3}
 \{b(u-m)w^2/2+c(v_{\rm raw}-m)r_{\rm raw}^2/2
       -\nu(buw+cv_{\rm raw}r_{\rm raw})+m\nu^2\}.
$$
$\widetilde G$ 的原费用包括 $2\pi\Xi/m^2$ 按原归一记 $\xi$ 的项；
准确倍率固定为曲线稿 (5) 的 $2\pi\xi$，随后按 (6) 乘 $L,4z$。
两个有序 simple 查询的 $P,N,E$ 分别除 $m^3,m^3,m^2$；
原 $P_i$ 到 even 的差为 $3\kappa(u_i-B_{i,\rm raw})w_i^2/2$，
原 $N_i$ 的差为 $w_i Z_\epsilon(g_{i,\rm ev})+
\kappa(m-F_{\rm raw}-\kappa p)w_i^2/2$，
mean 差为 $\kappa(w_i^2-2\nu w_i)$，其中 $w_B=w,w_C=r_{\rm raw}$。
weighted 的原费为
$(\tau E_{\rm mean}-2\kappa(bw^2+cr_{\rm raw}^2-2\nu^2))/(2m^2)+2e_0$；
保全五个 mean 及 $E_0$。若采用独立 Gram 列必须重算
$D=G_{\rm pr}H_\tau,d=D\mathbf1,F_{\rm raw}=\tau d/2$；
$P$ 保完整三阶有限差，$N$ 保 $N_{\Delta D}(g+\Delta g)$，
mean 保 $\Delta D\Delta d,(\Delta d)^2,\Delta F\Delta d$；
由同一张表的两有序查询重新构造各差，不先冻结 $D$ 或 $F_{\rm raw}$。

在这些式中使用已有一次恢复
$w=w_o\delta_{\rm raw}+uR_k$，$r_{\rm raw}=r_o\delta_{\rm raw}+v_{\rm raw}R_k$，
$\kappa q_{\rm raw}=q_o\delta_{\rm raw}+R_\eta+\kappa pR_k$，
$\nu=n_o\delta_{\rm raw}+R_\eta+mR_k$。含平方处逐项保交乘和误差平方，
仅 $\delta_{\rm raw}^2=\mathcal D/\kappa$ 归回原平方父。
一次 $\Psi_o\delta_\sharp$、$\delta_{\rm raw}=m\lambda\delta_\sharp$、
十五 Gram、原 P16/N11、BC/self、两 second-Gram 和固定 $K_A$ 保留；
原物理 $m,\gamma,\kappa$ 与首一忠实 $\lambda^2-\kappa_\sharp/\kappa$
依原倍率。最后 $W_0,S(g_3U)$ 的每个实际头均按 (1)(4)(8)
有原逆证；由 $1-(e h)^j=(1-eh)\sum_{i=0}^{j-1}(eh)^i$ 逐个合并，
(12) 即给实际原普通 $1$。该结论以 (10) 的固定成员为条件，
本手稿没有计算该成员的真值。

交换两个实际节点及其质量时，$\Xi$ 对称、$\mathcal D$ 乘旧单位
$(u/v_{\rm raw})^2$；另一单自项面的相应开图有同样的判据。
本定理未宣称整体 Hilbert 不变子空间问题或未付 $m,p$ 原面已解决。

## 5. 本次唯一注册进程的全原乘子 DAG

本次初始数据是固定 JSON 和 Singular 源。计时进程从有理函数域
$\mathbb Q(z,o,Y)$ 的同一实际矩阵重算全部九行；
在此源构造环，物理分母的逐项判断仍由 (4)(8) 及逆向映射承担。
先求规约的分子分母，正分子含 $4z$ 的首两行保持原值，
所有实际正分子、分母和十二个已付头在普通多项式环和函数域之间逐个双向核。
原 $\widetilde G=(4z)L\pi[2(1+z)(f-z/2)-2M-2a\omega+\sigma T]$，
$\widetilde F=(4z)\pi L^2[(\pi+2\sigma-\sigma^2)T-6z^2+2\omega(f+z-M)]$；
两个字面核验均在离开原方程之前完成。
负幂的系数清理均在原单位中进行，$S$ 的整个幂按 (4) 正证，
从未把 $g_3$ 或 $C_0$ 的形式逆选成新的原变量。

从完整 $8\times8$ 矩阵求八个替列行列式并乘回，(7) 与两个正乘原源逐项核。
纯剪去时保除数、补因和原幂，(6) 的坐标选取固定为最小 $\eta$。
在两座普通有理多项式环之间分别检验线性剪切的反向、
$v\mapsto g_3Y$ 后的全部九父、七个有序头与全部 (8)，以及
$\widehat{\widetilde G}=g_3\Phi$、$\Phi(g_3Y)=g_3^2\widetilde G(Y)$。
每个 $e\widehat p_k$ 用两个首一式的带商长除单独存入原列边。
终端证书采用确定的算术有向无环图；每个引用指向较早节点，
父多项式商及非零有理标量原样记录。
允许通过以下逐边核验复合乘子，不须把嵌套多项式压成一个展开乘子。

(9) 的模以 $\sum c_{ij}(t)z^iv^j$ 编码，固定在 $(v,z,t)$ 的全局字典序，
所以分量先按 $(j,i)$ 字典序，最后才比较 $t$ 幂。
每一输入确为原 $9(3d)$ 个基倍之一。始终每个已占用分量保一个 pivot：
当首系数 $a(t)$ 的次数小于该 pivot 系数 $p(t)$ 时，交换 pivot 与活动列；
然后作 $a=q p+r$，活动列减去 $q$ 倍 pivot，并将非零余列按其有理首项系数归一。
每次都核 $r=0$ 或 $\deg r<\deg p$，并保存
$\mathrm{old}=c\,\mathrm{new}+q\,\mathrm{pivot}$，含原引用号和 $c,q$。
位置有限；同一位置在交换后严格降低其 pivot 次数，在不交换时活动列
要么离开该位置，要么下一步交换并严格降低 pivot 次数。
故每个输入的消去终止。最终所有 pivot 首分量互异，
没有同首分量 S 对；它们都沿原 DAG 属于旧列像。
再以实际末 pivot 系数除适当的 $t$ 多项式，从最高分量逐次向下计算
每一旧列的正规形，每一项都保乘子并验归零。这证明两个模相等，
并以 (9) 的实际 pivot 次数得到 $\rho,b_*$。
全部零列和空末基允许；$d=0$ 则由结构式 $r=1$ 零秩正返。

固定目标使用高位先行的二进制幂。起点 $1$ 与固定乘数 $S$ 都记录独立
结构和模除法，随后每一位的平方边与必要的乘 $S$ 边记录两个实际父号、
两结构商、全部参与的末 pivot 系数和最终余式。
逐边检验 (11)，每一次回到最终原九父的系数是把所列 DAG 从后至前相乘累加，
按 (7) 及 $\widehat p_k(g_3U)=g_3^{e_k}d_k\zeta_k$ 回到实际原有理行，
单个公共 $W_0$ 沿乘积差传递。物理 once-$\delta$、完整 $D/F$ 以及
$P,N,E_i,W_X$ 的费用是 §4 的确定公式。
若末余式非零，保普通完整代表，(10) 给严谨的九父非成员解释。
若末余式为零，(12) 以及实际 $S,W_0$ 的逆见证才给本图的物理单位。

整个第一次运行包括源构造、八阶结式、全列、全 Euclid 与全部反向和幂边。
数学进程从入口起有 900 秒实钟与 6 GiB 地址空间；同 PID 读取原 JSON 后 exec 到
Ubuntu Noble 的固定 Singular 4.3.2，外进程 960 秒，合并流限 65536 字节。
证书只在 runner 临时路径；外端只保阶段、实际资源、输入及证书字节数及 SHA256。
文中没有执行、推定实际 $d,\rho,b_*$、注册第二种目标或预测终端。

### 5.1 两个一般节点的独立原 N 对照

设 $x=U$ 或 $W$，$x'=W$ 或 $U$，$C_x$ 为另一节点质量，
$B_x,B_{x'}$ 为本节点及另一节点的实际 mean，$h_x$ 为本节点 $A^2$ 坐标。
4266(23)(24) 使用
$$
 S_x=a x^2+2x h_x+C_x l^2,\qquad
 K_x=2zxB_x+S_{\rm ev}x^2+
       2C_x l(x'B_x+xB_{x'}-a\pi-zx-lq).
$$
其中 $K_x=\tau(g_xD_{\rm full}g_x)$。于是独立 N 对照的全式为
$$
 N_x=\tfrac12\{(1-f)S_x+d_2 x^2+C_x(B_{x'}-1)l^2\}
        +(f-1)B_x^2-d_2xB_x-C_x l(B_{x'}-1)B_x+K_x/4 .
$$
两次分别按原 (24) 在 $U,W$ 评价，与直接五阶矩阵所得 $N_x$ 比较。
特别 $z,q=1-z$ 都取本图的真实变量。$K_x$ 的 $2zxB_x,-zx,-lq$
均在同一次一般三变量求值中保留。原 P、E 对照分别按原 (23)(25) 取同样两点。
