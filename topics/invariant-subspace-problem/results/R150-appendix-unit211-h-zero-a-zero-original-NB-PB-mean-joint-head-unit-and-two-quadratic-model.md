# unit211 的 h=0、a=0 图：完整 PB/NB/EB 联动的新单位与同点二次模型

日期：2026-11-29（UTC）。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明，没有数学执行。** 本篇处理此前已刊 $h=0$ 图中保留的 $a=0$ 整面。在当前真实 simple-$B$ 分歧图，原配对 $t$ 已为单位。本篇不重证 $k=1$ 或 $w=0$ 排除，而从完整原 $P_B,N_B,E_B$ 支付两个新的单位 $r$ 与 $J_B$，随后给出没有新首项逆的同点原理想缩减。

结论不是整个 $a=0$ 图为空。全部其它原 mean、最高与二阶值、真实一阶 jet 及物理位置条件仍保留；它们在本篇恢复的同一点代入，不由自由 Gram 解替代。

## 1. 原图、尺度与仍保留的 a=0 面

使用已刊
[原 U 值坐标层](R150-appendix-essential-four-unit-two-plus-one-plus-one-original-U-value-atlas.md)，blob bb166f1adf08d13bf28ce9badaf4ed7d16123a21，以及
[原 h=0、k=1 整支排除](R150-appendix-unit211-entire-h-zero-k-one-original-value-collision-exclusion.md)，实际 main 48ce1d9e71ec92e1b7493e5485bd4ac9d33ec1b2。

当前原 Frobenius 代数及 Gram 行为
$$
\mathcal A=\mathcal R[\epsilon]/(\epsilon^2)\oplus\mathcal R\oplus\mathcal R,
\qquad \tau(v)=av_0+v_1+bv_B+cv_C,
$$
$$
G=\begin{pmatrix}
0&0&p&q\\0&A_1&r&s\\p&r&0&t\\q&s&t&0
\end{pmatrix},\qquad
g_0=(0,0,p,q),\quad g_1=(0,A_1,r,s),
$$
$$
g_B=(p,r,0,t),\qquad g_C=(q,s,t,0).
\tag{1}
$$
不另把 $U_0$ 设为一。保留原 $P_0=P(g_0)=-U_0^3$ 及原 $p,q,p-q$ 单位；允许采用原文的 $p=1$ 同次齐次规范，但下列恒等式不需要这样做。

本篇取
$$
a=0,\qquad b+c=1,\qquad h=0,\qquad
\Delta=p-q,\qquad B=bc,\qquad d=c-b.
\tag{2}
$$
本篇中的 $B$ 是权重乘积 $bc$，不表示简单点标签；$d$ 不是原向量 $D_G\mathbf1$。有
$$
d^2+4B=1,\qquad 2P_0=Bd\Delta^3.
\tag{3}
$$
原 $P_0,B,\Delta$ 单位故支付 $d$ 单位。此前真实 simple-$B$ 分歧证明已支付 $t$ 单位，引用
[原 A1、t 单位与二重值层](R150-appendix-unit211-special-simple-activity-cusp-original-A1-t-units-and-double-value-layer.md)，实际 main a588e6e4。本篇只使用其 $t$ 单位，不使用 $A_1$ 单位；因此亦适用于任何已经由原来源支付 $t$ 的同一 $a=h=0$ 图。

为准确保留 $a=0$ 的来源，前篇三矩在 $h=0$、$k$ 单位图已给
$$
a=\frac{\lambda(k-2\lambda)
\{2(1-\lambda)k+4\lambda-3\}}{(k-1)^2}.
$$
其中 $\lambda,k-1,k-2\lambda$ 已为单位，故此处 $a=0$ 恰是花括号为零。在这整面，
$$
2(1-\lambda)(k-2)+1=0,
$$
所以 $1-\lambda,k-2$ 是原商单位，且同一三矩恢复
$$
k=\frac{3-4\lambda}{2(1-\lambda)},\qquad
ck=4\lambda(1-\lambda)^2,\qquad
w=\lambda(2\lambda-1)(3-2\lambda).
\tag{4}
$$
这些等式只是本支的既有权重恢复，不是一次新的消元或计算。所有原权重零面仍由原单位范围排除，不反任何未付新范数。

## 2. 完整原多项式及 PB 对 r 的付款

令 $D_G$ 为原 Gram 算子，$\mathbf d=D_G\mathbf1$，$f=\tau(\mathbf d)/2$。使用同一完整原式
$$
P(v)=\frac12\{\tau(v^3)-3\tau(v)\tau(v^2)+2\tau(v)^3\},
$$
$$
N(v)=\frac12\tau((\mathbf d-f\mathbf1)v^2)
-\tau(v)\tau(\mathbf d v)+f\tau(v)^2
+\frac14\tau(vD_Gv).
\tag{5}
$$
真实简单 mean 为
$$
E_B=\tau(g_B^2)-2\tau(\mathbf d g_B)-2d_B^2+4fd_B.
\tag{6}
$$
在 $h=0$ 上，原条件就是 $P_B=P(g_B)=0$、$N_B=N(g_B)=0$。没有把它们替换为孤立偶部或任意范数。

置
$$
m=r+ct=d_B,\qquad X=p-m=p-r-ct,\qquad \mathcal P=2P_B.
$$
真双数乘法直接给
$$
\boxed{\mathcal P=3rX^2-r^3-3Br t^2-Bd t^3.}
\tag{7}
$$
例如 $\tau(g_B)=r+ct$、$\tau(g_B^2)=2pr+ct^2$、$\tau(g_B^3)=3p^2r+ct^3$，代入 (5) 即得 (7)。因而
$$
\boxed{
r(3X^2-r^2-3Bt^2)-\mathcal P=Bd t^3.
}
\tag{8}
$$
右边已经为单位。因此在完整原商中，$r$ 为单位，且 (8) 给出其普通逆的来源。不是先假设 $r\ne0$ 再丢掉该整面。

以下 $\mathcal P_p,\mathcal P_r,\mathcal P_t$ 都是显示多项式 (7) 按原独立变量 $p,r,t$ 的形式偏导，不把这些偏导本身添为原条件。它们仅用来简写完整原 $N_B,E_B$ 的系数。
$$
\begin{aligned}
\mathcal P_p&=6rX,\\
\mathcal P_r&=3X^2-6rX-3r^2-3Bt^2,\\
\mathcal P_t&=-6crX-6Br t-3Bd t^2.
\end{aligned}
\tag{9}
$$

## 3. 真 NB/EB 联动：没有自由化偏导

在 (2) 中直接有
$$
u=bp+cq,\quad d_1=A_1+br+cs,\quad d_C=s+bt,
\quad f=A_1/2+br+cs+Bt.
\tag{10}
$$
因此所有下列 trace 都是原同一点的完整值：
$$
\begin{aligned}
\tau(\mathbf d g_B)&=p d_1+ur+c d_Ct,\\
\tau(\mathbf d g_B^2)&=p^2d_1+2pru+ct^2d_C,\\
\tau(g_BD_Gg_B)&=p^2A_1+2ct(ps+qr).
\end{aligned}
\tag{11}
$$

定义
$$
\Lambda_B=r-bt-X,\qquad
\Theta_B=\frac{d(\mathcal P_p+\mathcal P_t)}{3b}
=d\{2rX-2crt-cdt^2\},
$$
$$
\mathcal F_B=4N_B+pE_B.
$$
按 (5)、(6)、(10)、(11) 逐项整理，得到未取商的普通恒等式
$$
\boxed{
E_B=-2X A_1+2c\Lambda_Bs-2crq+\Theta_B,
}
\tag{12}
$$
$$
\boxed{
\mathcal F_B=
\frac{\mathcal P_r}{3}A_1+
\frac{2\mathcal P_t}{3}s
-2cr\Lambda_Bq+p\Theta_B+2b\mathcal P.
}
\tag{13}
$$
这些偏导只是 (12)、(13) 的显示系数，实际误差仍严格是 $P_B,N_B,E_B$。

置新的二次多项式
$$
\boxed{J_B=X^2+2btX+r^2+Bt^2,\qquad U_B=A_1+2cs.}
\tag{14}
$$
从 (9) 可直接检查
$$
\frac{\mathcal P_r}{3}+2\Lambda_BX=-J_B,
\qquad
\frac{2\mathcal P_t}{3}-2c\Lambda_B^2=-2cJ_B.
$$
故 (12)、(13) 等价地写为
$$
\boxed{
E_B=-2XU_B+2c(p-t)s-2crq+\Theta_B,
}
\tag{15}
$$
$$
\boxed{
\mathcal R_B:=\mathcal F_B-\Lambda_BE_B-2b\mathcal P
=-J_BU_B+(2X+t)\Theta_B.
}
\tag{16}
$$
其中 $p-\Lambda_B=2X+t$。这一步是原 $N/E$ 的完整联动；仅由 (7) 的平面三次光滑性并不能宣布 $J_B$ 单位。

## 4. J_B=0 整面有显式 ordinary 单位证书

只使用已付 $t,r$，作记号
$$
x=r/t,\quad y=X/t,\quad
\Pi=\mathcal P/t^3=3xy^2-x^3-3Bx-Bd,
$$
$$
j=J_B/t^2=y^2+2by+x^2+B,\quad
L=2y+1,\quad Z=2x(y-c)-cd.
\tag{17}
$$
注意这里 $Z$ 只是本节显示的二次式，不是原孤立支撑点。$x$ 为单位。
有 $\Theta_B=dt^2Z$，所以原 (16) 精确给
$$
\frac{\mathcal R_B}{t^3}=-j\frac{U_B}{t}+dLZ.
\tag{18}
$$

### 4.1 第一条普通常数返回

恒有
$$
\Pi+xj-xL(2y-c)=cd(x-b),
\tag{19}
$$
$$
\frac14=j-(x+b)(x-b)-\frac L2\left(y+2b-\frac12\right).
\tag{20}
$$
故 $1=A_P\Pi+A_Jj+A_LL$，其中
$$
\begin{aligned}
A_P&=-\frac{4(x+b)}{cd},\\
A_J&=4\left(1-\frac{x(x+b)}{cd}\right),\\
A_L&=4\left\{\frac{x(x+b)(2y-c)}{cd}
-\frac12\left(y+2b-\frac12\right)\right\}.
\end{aligned}
\tag{21}
$$
分母仅为已经支付的 $c,d$。

### 4.2 第二条普通常数返回

令 $H=y^2-2dy+c^2-3B$。有
$$
\boxed{4xy^2=\Pi+xj-bZ,}
\tag{22}
$$
$$
\boxed{
c^2=4(y-c)^2j-Z\{2x(y-c)+cd\}-4y^2H.
}
\tag{23}
$$
在 (23) 用 (22) 替换 $4y^2$，即得
$1=B_P\Pi+B_Jj+B_ZZ$，其中
$$
\begin{aligned}
B_P&=-\frac{H}{xc^2},\\
B_J&=\frac{4(y-c)^2-H}{c^2},\\
B_Z&=\frac{bH/x-2x(y-c)-cd}{c^2}.
\end{aligned}
\tag{24}
$$
这里只反原先由 (8) 支付的 $x$ 及旧 $c$。

### 4.3 合成并返回完整原 N/E

置
$$
C_P=A_P+A_LLB_P,\qquad
C_J=A_J+A_LLB_J,\qquad
C_T=A_LB_Z.
$$
(21)、(24) 的普通乘法给
$$
1=C_P\Pi+C_Jj+C_TLZ.
$$
用 (18) 而不是另加 $LZ=0$，准确得到
$$
\boxed{
1=C_P\Pi+
\left(C_J+\frac{C_TU_B}{dt}\right)j
+\frac{C_T}{d}\frac{\mathcal R_B}{t^3}.
}
\tag{25}
$$
最后按 (16) 代回
$$
\mathcal R_B=4N_B+(2X+t)E_B-2b\mathcal P.
$$
(25) 是 $1$ 对 $\mathcal P,N_B,E_B,J_B$ 的完整普通组合，全部分母只来自已列单位。因此
$$
\boxed{(I_{\rm original},a,h,J_B)=1
\quad\text{在原 }t\text{ 单位图上}.}
\tag{26}
$$
即 $J_B$ 在当前原商为单位。此证明保留 $L=0$、$Z=0$ 及其交叉的全部幂零厚度，没有先分约化点、没有调用 Nullstellensatz，也没有把两个开图的解集覆盖冒称为普通证书。

## 5. 完整三原式的精确仿射恢复

由已付 $J_B$ 定义
$$
\mathcal U_B=\frac{(2X+t)\Theta_B}{J_B},\qquad
q_B^*=\frac{\Theta_B-2X\mathcal U_B}{2cr}.
\tag{27}
$$
这些分母现有实际原付款。由 (15)、(16)，在 (7) 的同一点，
$$
\boxed{
A_1=\mathcal U_B-2cs,\qquad
q=\frac{p-t}{r}s+q_B^*.
}
\tag{28}
$$
反向也准确：代入 (28) 后 (15)、(16) 为零，而
$\mathcal F_B=\mathcal R_B+\Lambda_BE_B+2b\mathcal P$，故 $N_B=0$。
于是原三式 $(P_B,E_B,N_B)$ 与 $(\mathcal P,\text{两条 (28) 的分子差})$
在同一原单位环上生成相同理想。

尤其整 $p-t=0$ 面保留；(28) 从未将 $p-t$ 反演。也没有把 $q_B^*$ 的分子当成新单位。

## 6. 真 N0 与 P1 共同给 Delta 的新二次关系

现在保留真实外部 jet
$$
P_1=[z]P(g_0+zg_1),\qquad
F_N=N(g_0)-\lambda P_0,\qquad
F_P=P_1-3wP_0.
$$
此处 $z$ 是临时 jet 参数。定义 $\widehat F_P=2F_P/3$。
令
$$
u=bp+cq,\qquad T_0=bp^2+cq^2-2u^2,\qquad v=cp+bq.
$$
直接按 (5) 的真双数乘法有
$$
\widehat F_P=-T_0A_1+Bd\Delta^2(r-s)-wBd\Delta^3,
\tag{29}
$$
$$
4F_N=-T_0A_1+2Bd\Delta^2(r-s)
+2Bd\Delta v t-2\lambda Bd\Delta^3.
\tag{30}
$$
例如 $p^2-2up-T_0=cd\Delta^2$、
$q^2-2uq-T_0=-bd\Delta^2$，而
$p^2+pq+q^2-2u(p+q)-T_0=d\Delta v$，所以 (30) 完整保留原二次核的所有项。

写 $S=\lambda+ck$，$M_1=w+ck-\lambda$。则未取商的普通身份是
$$
\boxed{
4F_N-\widehat F_P=-Bd\Delta\mathcal S+Bd\Delta^3M_1,
}
\tag{31}
$$
$$
\mathcal S=\Delta s-(r-2bt)\Delta+S\Delta^2-2pt.
\tag{32}
$$
由 $Bd\Delta$ 已付，可用 $\mathcal S$ 与 $F_P$ 精确替换 $F_N,F_P$，同时保留原第一矩。没有反 $T_0$ 或 $u$。

利用 (28) 以及 $q=p-\Delta$，定义
$$
\begin{aligned}
C_2&=r-S(p-t),\\
C_1&=(p-t)(r-2bt)-r(p-q_B^*),\\
C_0&=2pt(p-t),\\
\mathcal Q_\Delta&=C_2\Delta^2+C_1\Delta+C_0.
\end{aligned}
\tag{33}
$$
令 $U_B=\mathcal U_B$ 后，(15)、(32) 有完整普通运输
$$
\boxed{
\mathcal Q_\Delta
=\frac{\Delta}{2c}E_B-(p-t)\mathcal S.
}
\tag{34}
$$
其中 $\mathcal U_B$ 的代入差由 $J_BU_B-(2X+t)\Theta_B$ 返回；将 (34) 写回未代入变量时只须加该原差的显式线性乘子。因此 (34) 没有把已消元变量自由化。

该二次式不是只在泛域非零。其最高与常数两个系数满足
$$
\boxed{r=C_2+\frac{S}{2pt}C_0.}
\tag{35}
$$
$r,p,t$ 已为单位，故 $(C_2,C_0)=1$。于是全部三个系数不可能同时消失，且这个结论也有 ordinary 单位返回；没有新选主元、没有删掉 $C_2=0$ 或 $p-t=0$。

## 7. 同点原理想替代与剩余条件

在原三矩及 (2) 的同一单位环中，以
$$
X=p-r-ct,\qquad \Delta=p-q
$$
为变元。完整恢复式为
$$
\boxed{
\begin{aligned}
p&=X+r+ct,\qquad q=p-\Delta,\\
s&=r-2bt-S\Delta+\frac{2pt}{\Delta},\\
A_1&=\mathcal U_B-2cs.
\end{aligned}}
\tag{36}
$$
于是原五条误差
$$
(P_B,E_B,N_B,F_N,F_P)
$$
精确等价于同一点的
$$
\boxed{
\mathcal P=0,\qquad \mathcal Q_\Delta=0,\qquad
F_P\big|_{(36)}=0.
}
\tag{37}
$$
证明双向顺序为：先用 (16)、$J_B$ 支付和 (15) 运输原 $E_B,N_B$；再用 (31) 替换 $F_N$；(32) 因 $\Delta$ 旧单位恢复 $s$；最后 (34) 因 $\Delta/(2c)$ 为单位恢复 $E_B$。反向逐式代入 (36) 即可，未诉诸只相同的零点集。

其余完整原 $E_0,E_1,E_C,N_1,N(V),P_C-k^3P_0,N_C-\lambda k^2P_0$ 等仍全部保留，在 (36) 的同一点代入。每个多项式的差由 $A_1-A_1^*,s-s^*,q-q^*$ 的普通除法返回；原分母只用本篇已付单位。真实物理位置、原 $U_0$ 和同一次 Gram 尺度也保留，不能将 (37) 独立当作物理充分条件。

特别是 $E_1$ 始终指
$$
2\tau(g_0g_1)-2\tau(\mathbf d g_1)-4d_0d_1+4fd_1,
$$
不取另一个简单行的平方。

## 8. 精确的有限纤维边界

由 $r$ 单位，(7) 给真正首一二次环境
$$
X^2-\frac{r^3+3Br t^2+Bd t^3}{3r}=0.
\tag{38}
$$
这是在反任何几何像之前的自由二元环境。随后仍须把原 $p,q,p-q,P_0$ 及本篇已付单位的实际像按原范围处理；不把几何局部化后的全权商冒称为自由二元。

固定满足原三矩及 (4) 的全部基参数 $b,c,\lambda,k,w,r,t$ 的复值后，(38) 的 Artin 环长度为二，包含重根。这里 $\lambda,k,w$ 也固定，不将它们可能的不同取值合计为一个长度四的纤维。先在该环定位原 $p$ 等已付像，不会增加长度。在其任一局部分量，(35) 保证 $\mathcal Q_\Delta$ 的剩余多项式非零，次数至多二。

若其模极大理想的次数为 $d_\Delta\le2$，高于该次数的系数均幂零。依幂零理想的有限过滤，逐层用该剩余首一多项式作普通除法，能将 $\mathcal Q_\Delta$ 乘一个单位多项式改为同次数的首一多项式；每层只消掉本层的高次幂零系数，有限步结束。次数零时整个分量为零。因此该分量的商长度不超过 $d_\Delta$ 乘原 Artin 长度。再取 $\Delta$ 及其余原单位像的局部化、再加 (37) 第三式及其它完整原条件，只会进一步取商或删去分量。

所以固定这些基参数后的原 $a=h=0$ 纤维长度至多四。**这不是整个原临界概形的长度，也不是全权环上的四生成断言。** 新的主要付款是 (8)、(25) 的 $r,J_B$ 单位，以及 (31)、(34) 的完整原五式同点替代。全部未付位置／权重分支和二次降头继续保留。本篇没有运行、续算或重新排列任何已冻结数学目标。
