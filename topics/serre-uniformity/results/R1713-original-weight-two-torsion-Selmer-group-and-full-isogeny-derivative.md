# R1713　原权二 CM 比值的全部 torsion Selmer 群与真同源分歧的判别式导数

沿用 R1705、R1708 的 $p\equiv11\bmod12,\ p>37$，避开固定权四的有限 Weston 例外。$K=\mathbf Q(\sqrt{-3})$，$v\mid p$ 唯一，$W$ 为原未分歧整系数环，$E=\operatorname{Frac}(W)$。$\lambda_g=\Psi_m/\Psi_m^c$ 是 R1705 的权二 CM 好 Hecke 比值，$T=W(\lambda_g^\sigma),\ V=T\otimes_WE,\ A=V/T$。$\sigma$ 先在 $\mathcal O_{K_v}$ 上取未歧共轭（对实际这些特征值即 $\lambda_g^\sigma=\lambda_g^{-1}$），在扩标量时作相容系数运输；固定原 Kummer 算术根单位。设 $S$ 为 $K$ 在 $2,3,p,\infty$ 上的位。此篇的 $H_f^1(K_w,A)$ 始终是 $H_f^1(K_w,V)$ 的像，$T$ 的条件是逆像。这是实际权二有限条件。

对 R1708.(1) 的 $S_p$ 和 R1269 的权二 $\eta=\mathscr B(g,g)$，有
$$
 H_f^1(K,V)=H_f^1(K,T)=0,\qquad
 \operatorname{Ann}_W H_f^1(K,A)=S_p W,\qquad
 H_f^1(K,A)\simeq W/S_pW.                                      \tag{1}
$$
该同构须选基。原 $W/\eta W$ 经同一实际全局类嵌入此群；其商的长度为 $v_p(S_p)-v_p(\eta)$。式 (1) 对 $\eta$ 的单位支也成立。下面还把该理想放回 R1491 的真满层同源，在固定物理纤维的全部 $p+1$ 个核上读其同一生成元。

## 1. 一个全局坐标及所有非本位条件

R1689 §2、R1708 §§1、4 对给定的剩余字符给出 $H^0(G_{K,S},\bar T)=H^2(G_{K,S},\bar T)=0$，$H^1(G_{K,S},\bar T)$ 剩余维数一。逐层短正合列后 $H^2(G_{K,S},T/p^j)=0$，各 $H^1$ 满射，在极限无 $\varprojlim^1$，$H^2(G_{K,S},T)=0$。真七平滑范数相容类 $c=c_\infty^\sigma$ 的约化本原；其证明只用上述固定权四剩余消失与 R1701、R1708.(10a) 前的本原性论证，不需 $p\mid\eta$。故 $H^1(G_{K,S},T)=Wc$，取系数正合列得到
$$
 H^1(G_{K,S},V)=Ec,\qquad
 E/W\xrightarrow{\ \sim\ }H^1(G_{K,S},A),\qquad
 x\bmod W\longmapsto \text{类 }xc\text{ 的像}.                  \tag{2}
$$

在 $w\nmid p$、$T$ 未歧处，令 $a_w$ 为 $\operatorname{Fr}_w$ 的特征值。若 $a_w\ne1$，则 $a_w-1$ 在 $E/W$ 上满射，$H^1_{\rm ur}(K_w,A)=A/(a_w-1)A=0$，与 $H_f^1(K_w,V)$ 的像相同。若 $a_w=1$，则 $E\twoheadrightarrow E/W$ 在未歧读值上满射，两条件也相同。$w\notin S$ 的有限条件因而等价于在该处未歧，故全局可用 (2)。在 $w\mid2,3$，R1692 §1 的相同实算用于当前权二比值：在 $(2)$，主元为有理 $2$，比值 $a_w=1$；在 $(\sqrt{-3})$，主元与共轭比为 $-1$，有限 Teich 因子为其平方，故 $a_w=-1$。比值在两处本身未歧：原导子中的有限局部单位因子与其共轭相同，在比中约掉。$Nw$ 分别是 $4,3$，两个 $Nw-a_w$ 都是 $p$ 进单位。野惯性对 $p$ 初等系数无同态，tame $p$ 惯性读值被 $Nw-a_w$ 杀死，于是这两处全 $H^1(K_w,A)$ 本来就未歧。对 $V,T$ 同样排去惯性，$T$ 取有限条件的逆像即可。复位无条件。至此 (2) 仅需在 $v$ 作一次有限商。

## 2. 唯一本位的整商与全部挠深度

记 $L=H^1(K_v,T)$，$L_f=L\cap H^1_f(K_v,V)$。R1708 §§2–3 中的两个剩余 $H^0$ 均为零，也分别给出 $H^0(K_v,A)=0$ 与 $H^0(K_v,T^\vee(1)\otimes E/W)=0$。局部对偶给 $H^2(K_v,T)=0$。因而
$$
 H^1(K_v,V)=L\otimes E,\quad H^1(K_v,A)=(L\otimes E)/L,\quad
 H^1(K_v,A)/H^1_f(K_v,A)=(L/L_f)\otimes(E/W).                    \tag{3}
$$
$L$ 自由秩二，$L_f$ 饱和秩一。取同一严格 Honda 坐标中从 $1+Z^h$ 做 Coleman 范数迭代、tame 投影、Soulé 扭与下降得到的 $b_{\rm ref}$，其在 $L/L_f$ 的像是本原基。用 R1708.(8–10) **未取赋值**的比
$$
 r=\frac{\exp^*\operatorname{res}_{K_v(U)}c}
         {\exp^*\operatorname{res}_{K_v(U)}b_{\rm ref}}\in W,\qquad
 rW=S_pW.                                                         \tag{4}
$$
分子分母采用同一嵌入与微分。该限制上 $\exp^*$ 的核是相应几何线，原线经 tame 限制返回时可用素于 $p$ 的次数。故 $r$ 正是 $\operatorname{loc}_v c$ 在 $L/L_f$ 的坐标。R1708 §5 独立证明 $S_p\ne0$。由 (2),(3)，在 $E$、$W$ 的那一维全局坐标上，本位有限商分别为乘非零 $r$；在 $A$ 上则为 $E/W$ 上的乘 $r$。于是
$$
 H_f^1(K,A)= (r^{-1}W/W)c \ \subset (E/W)c .                     \tag{5}
$$
这证明 (1)。选择上述两个基后将 $x$ 送 $rx\bmod rW$ 给出同构。换本原基只乘单位，理想、长度及群中各个 $p^j$ 杀死的子群本身与选基无关。在 $A[p^j]$ 使用到 $A$ 的逆像条件，因全局 $H^0(K,A)=0$，其 Selmer 群恰为 (5) 的 $p^j$ 挠，长度 $\min(j,v_pS_p)$。对系数共轭前的 $W(\lambda_g)$，输运同一有限条件及本原类，相应生成元为 $\sigma^{-1}r$，其理想在未歧离散赋值环中仍为 $p^{v_p S_p}W$。这也明确区分权二字符与只在模 $p^2$ 上相合的高权字符。

## 3. 原同余子群的整包含

令 $t=v_p\eta$。若 $t\ge1$，R1708 §§1–2 从原 $qg=0,\ qw=g-\eta e_{\rm pr}$ 的自由 $W/p^t$ 双数表示得到本原非对角类；实际整 type 映射给 $\operatorname{loc}_v c\in L_f+p^t L$。所以 $r\in\eta W$；$t=0$ 的包含也成立。因而在原全局坐标中
$$
 W/\eta W\hookrightarrow H_f^1(K,A),\qquad
 u\bmod\eta W\longmapsto (u/\eta)c\bmod Wc .                      \tag{6}
$$
核为零，像是 (5) 中唯一的 $\eta$ 挠子群。对 $t=0$ 左侧为零。群的近似层级在此可直接读出，例如 $v_pS_p=t$ 当且仅当 (6) 满；$v_pS_p>t$ 时还存在不能从此同余子群读出的更深一层。本篇只用原权二 Hecke order 的真映射，不将 Selmer 群的所有元素先提为原 Hecke 切向，也不预设最小变形环和这一物理 Hecke order 的反向同一。

R1708.(13) 的范数证明实际上可直接使用 $v_pS_p$。在选定的 $K_s$ 素位，$v_p(A_p^s)=s\,v_pS_p+s-1$，因为 $j_*=(p-1)^2,\ s=(p+1)/2,\ e=p^2-1$。故
$$
 \operatorname{length}_W H_f^1(K,A)
 \le {\varphi(s)\over2}\log_p(Cp^2\log(2p))-1+1/s
 \le (1/6+o(1))p .                                                \tag{7}
$$
这里 $C$ 为固定绝对常数，最后一步用 $6\mid s$。不假原末端 period 深度随 $p$ 另外增长。

## 4. 全部同源分支的实际导数

取 R1491.(1–3) 的常判别式族，$\Delta_0=-432,\ c=-1/(2\kappa_E)$，在 $Q_-=(0,-v_0)$ 的物理短式恰为 $E_\circ:y^2=x^3+1$，$\omega_f=dx/(2y)$。在特征零以 R1708 的 $P=\phi(U)$ 为 $E_\circ[p]$ 的 CM 基。每一循环子群 $C$ 取一 $[\gamma]P$ 为生成元，令 $\chi(C)=\gamma^{2(p-1)}$。因指数被 $p-1$ 整除，换 $C$ 的生成元不改此权；全部 $p+1$ 个 $C$ 刚好分割全部非零挠点。R1491.$(10),(15),(16)$ 在每支分别给
$$
 D_{\rm base}\log\lambda_C=-{c\over p}\sum_{R\in C-\{0\}}x(R),
 \qquad
 \lambda_C^{12}=\Delta_{{\rm V},C}/\Delta_0.
$$
这些是标记在各实际核上的函数域微分，特征零循环子群对应在该光滑源点 étale，故可在 $Q_-$ 取值。$\Delta_{{\rm V},C}$ 来自该支 Vélu 规范商的实际短式。于是
$$
 \boxed{\displaystyle
 S_p=-\frac{p}{12ceU^{j_*}}\sum_C\chi(C)
 \biggl[D_{\rm base}\log\!\left(\frac{\Delta_{{\rm V},C}}{\Delta_0}\right)\biggr]_{Q_-}.} \tag{8}
$$
这里 $D\log f=(Df)/f$，常数域和靶判别式不必另选对数支。不同生成点/同源对应上的微分尺度在左、右按 R1491 的同一标记使用。式 (8) 的特定权为 $2(p-1)$，所有核枝和首项 $U^{j_*}$ 都保留。它给 (1) 的物理生成元；原 R1699/1701 真 whole 向量在野层先整除 $p$、再取范数及指定深轴的非零性仍须另证。全文纸证。


## 审核记录

冻结原稿 b460a131c9744691146761ac57f60edf99f32372；global 全文及 R1491 原两列/判别式独审，O2 对 §§1–3 独审，root 全文与 R1491.(1–10),(15–16) 终核。特征零 L 值只付 S_p 非零，未付其模 p 单位；原全局指定 whole 向量仍待。全文纸证，O0–O6 全 OPEN。
