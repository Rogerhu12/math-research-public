# R150：四邻非零矩的整个两对等权原图由一个加权节点恒等式排除

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**状态：整个命名原分支已证明为空；完整纯证明，没有数学程序执行。** 本篇关闭 essential-four、四个约化单位活动点、一个孤立零点邻接全部四点、$m\ne0$、权为 $(a,a,b,b)$ 且 $a+b=1/2$ 的全部真实原图及标签置换。关键是完整原节点满足
$$
\sum_i a_i(P_i-2N_i)=4a^2b^2(a-b)^2R^3
$$
模已经付款的原 mean 来源；左端又由全部八个同点节点、零 mean 与零最高值属于原理想，而右端是已付单位。

证明覆盖此前两个平方头、全部活动缺边、所有碰撞和非约化参数，不依赖新七式的任何计算或未知消元。两半权 $(a,-a,1/2,1/2)$ 是不同族，本篇不对其首次失败或剩余范围作任何改判。

## 1. 原范围、已闭 $R=0$ 与完整定义

沿用[两等对完整四均值与交点排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-two-equal-pairs-full-means-and-four-cycle-intersection-exclusion.md)和[整个 $R=0$ 分量排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-two-equal-pairs-entire-R-zero-four-cycle-exclusion.md)。原权为
$$
(a_A,a_B,a_C,a_D)=(a,a,b,b),\qquad a+b=\frac12,\qquad d=a-b.
\tag{1}
$$
原 $a,b,m,U_i$ 均为单位；此前四个 $1/4$ 权整面排除支付 $d$ 为单位。

六条原活动 Gram 边写为
$$
G_{AB}=x,\quad G_{CD}=y,\quad
G_{AC}=S+L+T+Z,\quad G_{AD}=S+L-T-Z,
$$
$$
G_{BC}=S-L+T-Z,\quad G_{BD}=S-L-T+Z,
\tag{2}
$$
并置 $X=x-2S,Y=y-2S,R=X+Y$。完整原 mean 给 $(X-Y)R=0$；原交点排除支付两分量互素，整个 $R=0$ 分量现已关闭。因此在剩余原商中
$$
R\in A^\times,\qquad X=Y=R/2,\qquad x=y=2S+R/2.
\tag{3}
$$
本篇无需假设 $x,\alpha=S+aR,\beta=S+bR,Z,L,T$ 各自非零。它们所有零面都包含在以下普通反证内。

原算子与完整二次、三次为
$$
\mathsf D=G\operatorname{diag}(a,a,b,b),\quad
\mathbf d=\mathsf D1,\quad F=\tfrac12\tau\mathbf d,\quad
\tau V=a(V_A+V_B)+b(V_C+V_D),
$$
$$
N(V)=\frac12\tau((\mathbf d-F1)V^2)
-(\tau V)\tau(\mathbf dV)+F(\tau V)^2
+\frac14\tau(V\mathsf DV),
$$
$$
P(V)=\frac12\tau V^3-\frac32(\tau V)(\tau V^2)+(\tau V)^3.
\tag{4}
$$
全部原节点和零点值保持
$$
P_i=P(G_i),\quad N_i=N(G_i),\quad
\mathcal C_i=P_i+U_i^3,\quad H_i=N_i+mU_i^2,
$$
$$
m=\tau U,\qquad E_w=\tau U^2-2(\tau U)^2,\qquad P_w=P(U).
\tag{5}
$$
特别 $m=\tau U$ 是准确原定义。本文不把一个自由 $m$ 下的简式冒称未取该定义商的恒等式。

## 2. 原 mean 的全部必要误差与普通来源

只按旧 $R$ 规范化：
$$
\chi=x/R,\quad l=L/R,\quad t=T/R,\quad z=Z/R,\quad
s=S/R=\chi/2-1/4.
$$
定义
$$
A_0=\frac{\chi+d}{2},\qquad B_0=\frac{\chi-d}{2},\qquad
H_0=\frac{\chi-2d^2}{2}.
\tag{6}
$$
这里没有反演 $A_0,B_0,H_0,\chi,l,t,z$。原两个 mean 差及平均给
$$
e_1=tz-A_0l,\quad e_2=lz-B_0t,\quad
e_C=z^2-s^2+2d(l^2-t^2)+ab.
\tag{7}
$$
它们只是已刊四个原 $E_i$ 的已付单位倍。

再置
$$
e_\Gamma=z^2-A_0B_0.
$$
已刊完整原节点曾给 $(I_{\rm original},l,t)=(1)$，并有未取商身份
$$
e_\Gamma l=ze_2+B_0e_1,\qquad
e_\Gamma t=ze_1+A_0e_2.
\tag{8}
$$
若其旧普通单位证书写为 $1=Al+Bt+J$、$J\in I_{\rm original}$，则
$$
e_\Gamma
=A(ze_2+B_0e_1)+B(ze_1+A_0e_2)+e_\Gamma J.
\tag{9}
$$
所以 $e_\Gamma$ 有完整原来源；这里不需要先分别支付 $l$ 或 $t$。

定义
$$
q_+=\frac{(\chi-d)(\chi-2d^2)}{16d^2}
=\frac{B_0H_0}{4d^2},\qquad
q_-=\frac{(\chi+d)(\chi-2d^2)}{16d^2}
=\frac{A_0H_0}{4d^2},
$$
$$
e_l=l^2-q_+,\qquad e_t=t^2-q_-.
\tag{10}
$$
它们同样是普通原后果，准确乘子为
$$
\boxed{
e_l=\frac{te_2-le_1}{d}
-\frac{B_0(e_C-e_\Gamma)}{2d^2},\qquad
e_t=\frac{te_2-le_1}{d}
-\frac{A_0(e_C-e_\Gamma)}{2d^2}.
}
\tag{11}
$$
核对只需
$$
e_C-e_\Gamma=2d(l^2-t^2)+H_0/2,\qquad
te_2-le_1=A_0l^2-B_0t^2.
$$
(8)–(11) 的分母只有旧 $R,d$ 和有理常数。所有平方零、重根及首项退化仍保留。

## 3. 从完整原 N/P 直接取真实行

对 $G/R$ 定义规范二次 $\widehat N=N/R$。其真实数据是
$$
\widehat F=\chi/4-ab,
$$
$$
\widehat d_A=\chi/2-b/2+2bl,\quad
\widehat d_B=\chi/2-b/2-2bl,
$$
$$
\widehat d_C=\chi/2-a/2+2at,\quad
\widehat d_D=\chi/2-a/2-2at.
\tag{12}
$$
对任意四向量置
$$
u=(V_A+V_B)/2,\ p=(V_A-V_B)/2,\quad
v=(V_C+V_D)/2,\ q=(V_C-V_D)/2,\quad
\ell=u-v,\quad \mu=\tau V.
$$
完整原式 (4) 的普通展开为
$$
\begin{aligned}
\frac{\widehat N(V)}{ab}={}&
\mu(d\ell+2lp+2tq)
+\left(\frac\chi2-2d^2\right)\ell^2
+\left(\frac\chi2-b\right)p^2
+\left(\frac\chi2-a\right)q^2\\
&+4(2b-a)l\ell p+4(b-2a)t\ell q+2zpq,
\end{aligned}
$$
$$
P(V)=2ab\,\ell[-2d\ell^2+3(p^2-q^2)].
\tag{13}
$$
这一步只用 $X=Y$ 的可逆坐标，没有先施加任何 (7) 或平方关系。原 $\tau(V\mathsf DV)$ 的所有连接项都在第一式中。

A、B 两条真正规范行在这些坐标中分别为
$$
\begin{array}{c|cccc}
 &\ell&p&q&\mu\\ \hline
A&1/4-l&-\chi/2&t+z&\chi/2-b/2+2bl\\
B&1/4+l&\chi/2&t-z&\chi/2-b/2-2bl .
\end{array}
\tag{14}
$$
逐项代入完整 (13)，得到**尚未施 mean 的**两条普通式
$$
\boxed{
\frac{P_A+P_B}{abR^3}
=-\frac d8-6dl^2+\frac{3\chi^2}{4}
-3(t^2+z^2)+24ltz,
}
\tag{15}
$$
$$
\boxed{
\begin{aligned}
\frac{N_A+N_B}{abR^3}={}&C_N+
[(1-4d)\chi-4ad]l^2+(3\chi-6a)t^2\\
&-(\chi+2a)z^2+16a\,ltz ,
\end{aligned}}
$$
其中
$$
C_N=\frac{\chi^3}{4}-\frac{b\chi^2}{2}
+\frac{(4d+1)\chi}{16}-\frac{ad}{4}.
\tag{16}
$$
例如原平移项在两行之和中为
$$
(\chi-b)(d/4+2t^2)-4b(d+\chi)l^2+8bltz;
$$
其余完整中心项给 (16)。因此 (15)–(16) 没有用某个简化二次型代替原 N。

交换两对真实活动标签，$a\leftrightarrow b,d\mapsto-d,l\leftrightarrow t$，$R,\chi,z$ 不变，给 C、D 两行的准确对应式。

## 4. 两个行对的完整 ordinary mean 误差

记
$$
T_A=\frac{P_A+P_B-2N_A-2N_B}{abR^3},
\quad
T_C=\frac{P_C+P_D-2N_C-2N_D}{abR^3}.
$$
由 (15)–(16)，不倒任何新头，准确有
$$
\boxed{
T_A=-\frac b{2d}(\chi^2-4d^3)+\mathcal E_A,
}
\tag{17}
$$
其中
$$
\boxed{
\begin{aligned}
\mathcal E_A={}&
[6\chi+4d(1-d)]e_l+6(d-\chi)e_t
+2(\chi+d-1)e_\Gamma\\
&+16(1-d)l e_1.
\end{aligned}}
\tag{18}
$$
这可按 $ltz=A_0l^2+le_1$、$l^2=q_++e_l$、$t^2=q_-+e_t$、$z^2=A_0B_0+e_\Gamma$ 逐项核对。全部常数余式是
$$
-\frac b{2d}\chi^2+2bd^2;
$$
不省略任何平方关系误差。

另一权块的完整式为
$$
\boxed{
T_C=\frac a{2d}(\chi^2+4d^3)+\mathcal E_C,
}
\tag{19}
$$
$$
\boxed{
\begin{aligned}
\mathcal E_C={}&
[6\chi-4d(1+d)]e_t-6(\chi+d)e_l
+2(\chi-d-1)e_\Gamma\\
&+16(1+d)t e_2.
\end{aligned}}
\tag{20}
$$
(18)、(20) 与 (7)–(11) 给两条行对的全部普通原 mean 来源，而不是只在四个选定平方根上的等式。

## 5. 原加权迹给已付单位

按原四权加权，有
$$
\begin{aligned}
\sum_i a_i(P_i-2N_i)
&=abR^3(aT_A+bT_C)\\
&=4a^2b^2d^2R^3
+abR^3(a\mathcal E_A+b\mathcal E_C).
\end{aligned}
\tag{21}
$$
这里 $\chi^2$ 项精确相消，常数来自
$$
a\left[-\frac b{2d}(\chi^2-4d^3)\right]
+b\left[\frac a{2d}(\chi^2+4d^3)\right]
=4abd^2.
$$
因此主单位是 $4a^2b^2d^2R^3$，没有借任何未知行列式或参数范数。

另一方面，原定义 $m=\tau U$ 下，全部八个节点和两个零点值给**未删任何项**的身份
$$
\boxed{
\sum_i a_i(P_i-2N_i)
=\sum_i a_i\mathcal C_i-2\sum_i a_iH_i-2P_w-mE_w.
}
\tag{22}
$$
确实
$$
2P_w+mE_w=\tau U^3-2m\tau U^2.
$$
若在独立变量环中另留自由 $m$，必须同时保 $m-\tau U$ 的普通误差；本篇 (5) 已把它固定为原定义，不混用这两个语义。

将 (21)–(22) 合并，得到完整普通原单位反证
$$
\boxed{
\begin{aligned}
4a^2b^2d^2R^3={}&
\sum_i a_i\mathcal C_i-2\sum_i a_iH_i
-2P_w-mE_w\\
&-abR^3(a\mathcal E_A+b\mathcal E_C).
\end{aligned}}
\tag{23}
$$
最后一行的每个 $e$ 已由 (7)–(11) 返回原条件。除以旧 $4a^2b^2d^2R^3$，即得当前 $X=Y$ 完整原理想中的 $1$。所有幂零厚度都被 (23) 包含，不需要 Nullstellensatz 的点集简化。

## 6. 合并已有分量与结论边界

已有整个 $R=0$ 原分量排除，连同两分量互素的普通 CRT；本篇 (23) 关闭其唯一剩余 $X=Y$ 分量。因此
$$
\boxed{
\text{四邻、}m\ne0\text{、权 }(a,a,b,b),\ a+b=1/2
\text{ 的整个真实原图为空。}
}
\tag{24}
$$
包括所有活动边型、两个平方头零面、一般 K4、邻值碰撞、原物理无穷远点和非约化参数。真实物理点、五列秩和其它原梯度从始至终保在原图内；证明只用了其中足够的一组必要条件。标签置换仅在四个活动点中进行，不交换孤立零点。

此前新七纯参数模型仍是准确的原定义模型，但本篇给出了更强、更短的普通单位组合，不需要对该七式启动任何执行。已写的平方头、缺边和邻值差付款可作为这条链的条件结构；它们不是本篇 (23) 的前置依赖。

本文不关闭不同的两半权族、不改变它的唯一首次失败记录或冻结尾；也不宣称一般权四邻、全部 rankH4 开分支或原不变子空间问题已完成。所有新运算均为上述显示普通恒等式，没有数学程序执行。
