# unit211 的 a=h=0 图：完整两均值的新首一 s² 与同点 NV 线性式

日期：2026-11-29（UTC）。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明；没有数学执行。** 在刚由完整 $P_B,N_B,E_B$ 支付 $r,J_B$ 的原图，本篇从真实双点 mean $E_1$ 与简单 mean $E_C$ 得到一个首一 $s^2$。其头是旧单位 $8c^2$，不反 $p-t$ 或任何新几何头。完整 $E_0,E_C,N(V)$ 随后成为同一个二元环境中的三条一次值条件。尚未证明整支为空；全部剩余原 $N/P$、真实物理位置及单位像继续保留。

## 1. 前篇原恢复及本篇记号

引用
[完整 PB/NB/EB 的 J 单位与同点二次模型](R150-appendix-unit211-h-zero-a-zero-original-NB-PB-mean-joint-head-unit-and-two-quadratic-model.md)。
保持同一原代数
$$
\tau(v)=v_1+bv_B+cv_C,\qquad b+c=1,\qquad a=h=0,
$$
以及同一个真实 Gram
$$
G=\begin{pmatrix}0&0&p&q\\0&A_1&r&s\\p&r&0&t\\q&s&t&0\end{pmatrix}.
$$
前篇已在原 $t$ 单位图由实际三原式支付 $r,J_B$。写
$$
B=bc,\quad d=c-b,\quad m=r+ct,\quad X=p-m,
$$
$$
J_B=X^2+2btX+r^2+Bt^2,\qquad
\Theta=d(2rX-2crt-cdt^2).
$$
定义已付分母上的实际函数
$$
U=\frac{(2X+t)\Theta}{J_B},\qquad
q_*=\frac{\Theta-2XU}{2cr},\qquad
\kappa=\frac{p-t}{r}.
\tag{1}
$$
完整原恢复恰为
$$
\boxed{A_1=U-2cs,\qquad q=q_*+\kappa s.}
\tag{2}
$$
本篇的 $U$ 是 $A_1+2cs$ 的已付恢复值，不是原 $U$ 最高多项式，也不另规范 $U_0$。

置
$$
F=U+2bm,\qquad D_1=U+br,\qquad u_*=bp+cq_*.
\tag{3}
$$
在同一原线上，
$$
\boxed{
2f=F,\quad d_1=D_1-cs,\quad d_C=s+bt,\quad
d_B=m,\quad u=d_0=u_*+c\kappa s.
}
\tag{4}
$$
特别 $f$ 与 $s$ 无关。这是 (2) 和原定义 $2f=A_1+2br+2cs+2Bt$ 的普通结果，不是另设独立 $f$。

## 2. 保留真双数交叉的全部 mean 系数

全部 mean 使用原定义。双点一阶是
$$
E_1=2\tau(g_0g_1)-2\tau(\mathbf d g_1)-4u d_1+4fd_1;
\tag{5}
$$
简单点则是
$$
E_C=\tau(g_C^2)-2\tau(\mathbf d g_C)-2d_C^2+4fd_C.
\tag{6}
$$
其中
$$
\begin{aligned}
\tau(g_0g_1)&=bpr+cqs,\\
\tau(\mathbf d g_1)&=uA_1+bmr+c(s+bt)s,\\
\tau(g_C^2)&=2qs+bt^2,\\
\tau(\mathbf d g_C)&=qd_1+us+bmt.
\end{aligned}
\tag{7}
$$
因此这些系数来自完整原 trace，不把 $g_1$ 当成一个独立简单行。

代入 (2) 后，写
$$
\overline E_C=C_2s^2+C_1s+C_0,\qquad
\overline E_1=D_2s^2+D'_1s+D_0.
$$
这里 $D'_1$ 与 (3) 的 $D_1$ 区分。逐项展开 (5)–(7)，得
$$
\boxed{
\begin{aligned}
C_2&=2(\kappa-1),\\
C_1&=2\{q_*-bp-\kappa D_1-2bt+F\},\\
C_0&=-2q_*D_1+bdt^2+2bt(F-m),
\end{aligned}}
\tag{8}
$$
以及
$$
\boxed{
\begin{aligned}
D_2&=2c\{(1+4c)\kappa-1\},\\
D'_1&=2c\{q_*-\kappa U+4u_*-bt-2\kappa D_1-F\},\\
D_0&=2brX-2u_*U+(2F-4u_*)D_1.
\end{aligned}}
\tag{9}
$$
例如真 $E_1$ 的二次头分为
$$
2c\kappa+(4c^2\kappa-2c)+4c^2\kappa,
$$
分别来自 $2\tau(g_0g_1)$、$-2\tau(\mathbf d g_1)$ 与
$-4ud_1$；$4fd_1$ 没有二次项。这明确保留了两处不同的 true dual 交叉项。

于是
$$
D_2-c(1+4c)C_2=8c^2.
\tag{10}
$$
$8c^2$ 是旧权单位，而非一次新计算的非零测试。

## 3. 完整 ordinary 来源与首一环境

定义
$$
\boxed{
q_s(s)=\frac{\overline E_1-c(1+4c)\overline E_C}{8c^2}
=s^2+\alpha_s s+\beta_s,
}
\tag{11}
$$
$$
\alpha_s=\frac{D'_1-c(1+4c)C_1}{8c^2},\qquad
\beta_s=\frac{D_0-c(1+4c)C_0}{8c^2}.
$$
这是完整原 mean 的首一二次，不是只在 $s$ 泛域中规范化。

为展示原来源，令
$$
R_A=A_1-(U-2cs),\qquad R_q=q-(q_*+\kappa s).
$$
它们在前篇已由 $P_B,N_B,E_B$ 的普通身份返回。对任一原多项式 $H(A_1,q,s)$，依次作普通差商
$$
Q_A=\frac{H(A_1,q,s)-H(U-2cs,q,s)}{R_A},\qquad
Q_q=\frac{H(U-2cs,q,s)-\overline H(s)}{R_q}.
$$
两个商都是原多项式环中的多项式，故准确有
$$
H-\overline H=R_AQ_A+R_qQ_q.
\tag{12}
$$
(11) 因而给 $q_s$ 对原 $E_1,E_C,P_B,N_B,E_B$ 的完整普通来源；所有分母只来自前篇实际支付的 $r,J_B$ 和旧 $bc,t$。没有反 $\kappa-1$ 或 $p-t$。

反向关系为
$$
\overline E_1=8c^2q_s+c(1+4c)\overline E_C.
$$
故在同一原恢复环中
$$
(\overline E_1,\overline E_C)=(q_s,\overline E_C).
\tag{13}
$$
特别 $\kappa=1$ 的整面仍由 (11) 的非零首一头完整处理。

## 4. 基点 mean 的全部系数及两条同点一次余式

完整 $E_0$ 是
$$
E_0=bp^2+cq^2-2\{bpm+cq(s+bt)\}-2u^2+2Fu.
$$
同点代入 (2)、(4) 后
$$
\overline E_0=H_2s^2+H_1s+H_0,
$$
$$
\boxed{
\begin{aligned}
H_2&=c\kappa\{(1-2c)\kappa-2\},\\
H_1&=2c\{(\kappa-1)q_*+\kappa(F-bt-2u_*)\},\\
H_0&=bp^2+cq_*^2-2bpm-2Bq_*t-2u_*^2+2Fu_*.
\end{aligned}}
\tag{14}
$$
于是定义普通余式
$$
L_C=\overline E_C-C_2q_s,\qquad
L_0=\overline E_0-H_2q_s.
\tag{15}
$$
两者都恰至多一次，而且
$$
\boxed{
(\overline E_0,\overline E_1,\overline E_C)
=(q_s,L_0,L_C).
}
\tag{16}
$$
这里 (12) 给全部未消元原式的反向返回。因此当前四条真实 mean 中，$E_B$ 已用于前篇的仿射恢复，其余三条的精确来源就是 (16)。没有漏掉或重命名 true $E_1$。

## 5. 同一原 NV 的一次式及未付的两因子头

原 $V=(1,w,0,k)$。记
$$
M_1=\tau V-\lambda=w+ck-\lambda,\qquad
M_2=\tau V^2-2\lambda^2.
$$
前篇 (5) 的完整原 $N$ 使用 $+2\tau(\mathbf d V^2)$ 的符号。这里三个真实 trace 分别为
$$
\tau(\mathbf d V^2)=d_1+2wu+ck^2d_C,\qquad
\tau(\mathbf d V)=d_1+wu+ckd_C,
$$
$$
\tau(VD_GV)=A_1+2cks+2ckwq.
$$
因此不先取 moment 商即有
$$
4N(V)=F_V-2fM_2+
M_1\{8f\lambda+4fM_1-4\tau(\mathbf d V)\},
\tag{17}
$$
其中 $F_V$ 是以下真实线性多项式：
$$
\begin{aligned}
F_V={}&(3-4\lambda)A_1+2b(1-2\lambda)r\\
&+2c\{1+k+k^2-2\lambda(1+k)\}s\\
&+2Bk(k-2\lambda)t+4bw(1-\lambda)p\\
&+2cw(k+2-2\lambda)q.
\end{aligned}
\tag{18}
$$
(17) 保留两条 moment 的普通乘子。它没有把 $N(V)$ 换为对独立向量的任意测试。

同点代入 (2) 后，
$$
\boxed{\overline F_V=V_1s+V_0,}
\tag{19}
$$
$$
\boxed{V_1=2c(k+2-2\lambda)\{k-1+\kappa w\},}
\tag{20}
$$
$$
\begin{aligned}
V_0={}&(3-4\lambda)U+2b(1-2\lambda)r\\
&+2Bk(k-2\lambda)t+4bw(1-\lambda)p\\
&+2cw(k+2-2\lambda)q_*.
\end{aligned}
\tag{21}
$$
系数化简只用普通恒等式
$$
1+k+k^2-2\lambda(1+k)-3+4\lambda
=(k-1)(k+2-2\lambda).
$$
更明确地，
$$
F_V-\overline F_V
=(3-4\lambda)R_A+2cw(k+2-2\lambda)R_q.
\tag{22}
$$
因此 (17)、(22) 连同前篇来源给 (19) 的完整原标签。

两因子 $k+2-2\lambda$ 与 $k-1+\kappa w$ 目前都未支付为单位；(19) 在其零面必须保持完整常数项，不能倒头。特别本篇不根据 (20) 宣告某一个首项支为空。

## 6. 真二元模与范围

取前篇的同一 $X$ 首一二次
$$
X^2-\frac{r^3+3Br t^2+Bd t^3}{3r}=0.
$$
先在该真实二元代数中保留前篇已付单位的实际像，再加入 (11) 的真首一 $s^2$。后一个环境在该系数代数上自由二元，基为 $(1,s)$。

本篇不把前一个代数定位 $J_B$、$p$ 等实际几何像之后的对象，冒称为未定位纯权基上的自由二元；因此也不据形式“两次二次”就宣布整个未定位权环自由四元。所有几何单位像仍按原付款保留。固定全部基参数 $b,c,\lambda,k,w,r,t$（满足原三矩及前篇 (4)）之后，纤维长度至多四仍有效；这里没有让 $\lambda$ 或 $k$ 继续变化。

若 $L_i=a_i+b_i s$ 分别是 $L_0,L_C,\overline F_V$，其全乘法列精确为
$$
\begin{pmatrix}a_i\\b_i\end{pmatrix},
\qquad
\begin{pmatrix}-\beta_s b_i\\a_i-\alpha_s b_i\end{pmatrix}.
\tag{23}
$$
三条一次式及全部 $s$ 倍共六列，给真正的 $2\times6$ 原子系统呈示；每一列都通过 (12)、(15)、(17)、(22) 返回原 mean、$N(V)$ 与 moment。未把必要子式当作整个原理想或 annihilator。

剩余完整 $N_0/P_1$、双点 $N_1$、$C$ 点 $N/P$ 以及物理最高／二阶系数仍保留，全部在这一同点环境中作普通首一除法。真分母、全部降头、幂零厚度及原 $U_0$ 尺度均未删除。新结论是 (10) 的旧单位首一头和全部显示普通来源；不是整个 $a=h=0$ 分支排空。本篇没有数学执行，也没有继续任何旧冻结的列、共同 gcd 或域尾。
