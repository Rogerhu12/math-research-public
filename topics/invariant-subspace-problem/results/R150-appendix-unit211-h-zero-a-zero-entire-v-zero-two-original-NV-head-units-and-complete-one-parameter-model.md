# unit211 的 a=h=0 图：整 v=cp+bq 零面上两条真 NV 头的单位与完整同点一参数模型

日期：2026-11-29（UTC）。会话：Astra-ISP-8542378f-20261127。

**状态：完整纯证明；没有数学程序执行。** 本篇继续真实 simple-$B$ 分歧的同一 $a=h=0$ 图。在已刊 $T_0,u$ 整面排除之后，研究尚未排除的
$$
v=cp+bq=0.
$$
完整 $NV$ 在原 $t$ 上的一次头分成两因子。本篇分别以原三矩和完整 $NV$ 排除这两个头的整零面，给出普通常数证书，随后恢复唯一同点 $t$，并把全部剩余 true mean、$N_1$、四个简单 $N/P$ 值一并运输到同一原权参数。所得完整核心有非零单变量必要式，因而其规范 Gram 参数只有有限支持；本篇**没有**证明整个 $v=0$ 面为空，没有把该有限支持解释为物理临界概形的长度。

这里没有重启旧 $W/\Phi$、完整二十列或其他任何冻结计算，也没有把新两头的反演当作未付泛域操作。

## 1. 原图、统一尺度与已付范围

引用

- [原 U 值图](R150-appendix-essential-four-unit-two-plus-one-plus-one-original-U-value-atlas.md)；
- [真实 simple-B 分歧的 A1、t 单位](R150-appendix-unit211-special-simple-activity-cusp-original-A1-t-units-and-double-value-layer.md)；
- [完整 dual N1 和三矩的 T0 单位](R150-appendix-unit211-h-zero-a-zero-complete-dual-N1-three-moments-T0-unit.md)；
- [完整 N1、mean、三矩的 u 单位](R150-appendix-unit211-h-zero-a-zero-complete-N1-means-three-moments-u-unit.md)。

原 trace、同点 Gram 和四行仍为
$$
\tau(y)=y_1+by_B+cy_C,\qquad b+c=1,
$$
$$
G=\begin{pmatrix}
0&0&p&q\\
0&A&r&s\\
p&r&0&t\\
q&s&t&0
\end{pmatrix},
$$
$$
g_0=(0,0,p,q),\quad g_1=(0,A,r,s),\quad
g_B=(p,r,0,t),\quad g_C=(q,s,t,0).
\tag{1}
$$
本篇将 $A_1$ 缩写为 $A$，不与其他文章的谱参数混用。

以旧单位 $\Delta=p-q$ 对全部 Gram 坐标作同一齐次规范，mean 除以 $\Delta^2$，三次值与 dual jet 除以 $\Delta^3$。以下规范为
$$
p-q=1.
$$
原 $\lambda,w,k$ 不变，原 $t$ 仍为变量和单位，不采用 $t=1$ 规范。

记
$$
B=bc,\quad d=c-b,\quad u=bp+cq,\quad
p=u+c,\quad q=u-b,\quad T=B-u^2,\quad 2P_0=Bd.
\tag{2}
$$
原 $b,c,d,u,T$ 均已付为单位。本篇的 $v$ 是
$$
v=cp+bq=u+d.
\tag{3}
$$
因此在整 $v=0$ 商内，准确有
$$
\boxed{u=-d,\quad p=b,\quad q=-c,\quad T=5B-1.}
\tag{4}
$$
未在其余原图反演 $v$。

完整原多项式为
$$
P(y)=\frac12\{\tau(y^3)-3\tau(y)\tau(y^2)+2\tau(y)^3\},
$$
$$
N(y)=\frac12\tau((\mathbf d-f\mathbf1)y^2)
-\tau(y)\tau(\mathbf d y)+f\tau(y)^2
+\frac14\tau(yD_Gy).
\tag{5}
$$
其中 $\mathbf d=D_G\mathbf1$，$2f=\tau(\mathbf d)$。特别原 $4N$ 中 $\tau(\mathbf d y^2)$ 的系数是 $+2$。

原误差记为
$$
F_N=N(g_0)-\lambda P_0,\quad
F_P=P_1-3wP_0,\quad
F_1=N_1-2\lambda wP_0,
\tag{6}
$$
$$
P_1=[z]P(g_0+zg_1),\quad
N_1=N(g_0+g_1)-N(g_0)-N(g_1).
$$

## 2. 同一三矩的全部权参数恢复

原 $V=(1,w,0,k)$ 的三矩是
$$
M_1=w+ck-\lambda,\quad
M_2=2w+ck^2-2\lambda^2,\quad
M_3=3w+ck^3-4\lambda^3.
\tag{7}
$$
保持前篇已经给出普通来源的 $a=h=0$ 权关系
$$
K_{\rm m}=2(1-\lambda)k+4\lambda-3.
\tag{8}
$$
这里 $\lambda,k,k-2\lambda,w$ 已由原矩及当前物理图支付；(8) 并非另外任意施加的曲线。具体令
$$
A_{\rm m}=M_2-kM_1,\qquad B_{\rm m}=M_3-kM_2,
$$
则
$$
(2-k)B_{\rm m}-(3-2k)A_{\rm m}
=\lambda(k-2\lambda)K_{\rm m}.
\tag{9}
$$
同时
$
K_{\rm m}=2(1-\lambda)(k-2)+1
$
普通支付 $k-2$ 与 $1-\lambda$。原矩还准确给
$
2A_{\rm m}-B_{\rm m}=w+2\lambda(1-\lambda)(k-2\lambda),
$
所以 $w$ 的单位也由这些已付因子直接返回。依次用 (8)、$M_2-2M_1$、$M_1$ 得
$$
\boxed{
\lambda=\frac{2k-3}{2(k-2)},\quad
c=\frac{2k-3}{2k(k-2)^3},\quad b=1-c,
}
\tag{10}
$$
$$
\boxed{
w=ck(k-1)(k-3),\quad C:=ck=\lambda-w,\quad z_*:=\lambda+C.
}
\tag{11}
$$
各误差都是 (7)–(9) 的普通倍数，分母只有已付单位。由于原 $w,c,k$ 是单位，(11) 也支付 $k-1,k-3$。没有对下文的 $bk-1$ 或 $k+1-2\lambda$ 预作反演。

## 3. 完整 FN、FP、E0 的同点仿射恢复

先不施加 $v=0$。令
$$
z=r-s,\qquad H=ps-qr=br+cs-uz.
$$
由于 $p-q=1$，准确有 $r=zp+H,s=zq+H$。

完整原身份为
$$
E_0=2u(A+H-udt)+T(1-2z-2dt),
$$
$$
\frac23F_P=Bd(z-w)-TA,\qquad
4F_N=-TA+2Bd(z+vt-\lambda).
\tag{12}
$$
定义
$$
A_*=\frac{2Bd(C-vt)}T,\qquad z_*=2\lambda-w-2vt,
$$
$$
H_*=udt-A_*-\frac{T(1-2z_*-2dt)}{2u}.
$$
则未取原零点集合就有普通误差
$$
z-z_*=\frac{4F_N-(2/3)F_P}{Bd},\qquad
A-A_*=\frac{4F_N-(4/3)F_P}{T},
$$
$$
H-H_*=\frac{E_0}{2u}-(A-A_*)+\frac Tu(z-z_*).
\tag{13}
$$
因此 (12)–(13) 给完整双向恢复。

在 (4) 的整面，这些式子化为
$$
\boxed{
A=\frac{2BdC}{T},\qquad z=\lambda+C,\qquad
H=H_0-Bt,
}
\tag{14}
$$
$$
H_0=-A+\frac{T(1-2z)}{2d},\qquad
r=r_0-Bt,\quad s=s_0-Bt,\quad
r_0=bz+H_0,\quad s_0=-cz+H_0.
\tag{15}
$$
原 $2f$ 在这条真实线上恰为常数：
$$
\boxed{F:=2f=A-2dz+2H_0.}
\tag{16}
$$
这只用了 $d^2+T=B$，没有令 $\mathbf d,f$ 独立变化。

## 4. 真 NV 的一次头及完整常数项

置
$$
\ell=1-2\lambda.
$$
由完整 trace
$$
\tau(\mathbf dV^2)=d_1+2wu+ck^2d_C,\quad
\tau(\mathbf dV)=d_1+wu+ckd_C,\quad
\tau(VD_GV)=A+2cks+2ckwq
$$
可得，在原三矩商中
$$
4N(V)=(3-4\lambda)A+2b(1-2\lambda)r
+2c\{1+k+k^2-2\lambda(1+k)\}s
$$
$$
\hspace{1cm}
+2Bk(k-2\lambda)t+4bw(1-\lambda)p
+2cw(k+2-2\lambda)q.
\tag{17}
$$
未取矩商的差正是已刊完整 NV 公式中的 $M_1,M_2$ 普通倍数。

代入同一 (14)–(16)，准确得到
$$
\boxed{4N(V)=V_0+V_1t,\qquad
V_1=2B(k+\ell)(bk-1),}
\tag{18}
$$
其中完整常数项可以取
$$
\boxed{
\begin{aligned}
V_0={}&(1+2\ell)A+2\ell(-dz+H_0)
+2C(k+\ell)(H_0-cz)\\
&-2dw(1+\ell)-2cCw .
\end{aligned}}
\tag{19}
$$
例如 $t$ 系数由 (17) 直接化为
$$
2B\{k(k-2\lambda)-b\ell
-c[\ell(1+k)+k^2]\}
=2B(k+\ell)(bk-1).
$$
两个因子的单位都必须另付；以下分别处理其完整整面。

## 5. 第一头 k+ell=0 的普通常数证书

在 $k+\ell=0$ 上，(8) 给
$$
Q=k^2-3k+1=0.
$$
由同一 (10)–(11)，在整个首一二次商中有
$$
c=\lambda=\frac{1+k}{2},\quad
b=\frac{1-k}{2},\quad d=k,\quad
w=2B,\quad z=2c^2,\quad
T=\frac{3(2-5k)}4.
\tag{20}
$$
这里只作普通二次余式；不把该商当成域或选一个根。

在 (19) 中 $k+\ell=0$，使用 $d^2+T=B$，全部项准确合为
$$
4N(V)=A-T+8Bb^3.
\tag{21}
$$
又由 $A=2Bk^2c/T$，
$$
\boxed{4T\,N(V)=\frac{215-562k}{8}\pmod Q.}
\tag{22}
$$
例如三个项 $2Bk^2c,-T^2,8Bb^3T$ 的二次余式分别为
$$
\frac{25-65k}{4},\qquad
-\frac{495k-189}{16},\qquad
\frac{141-369k}{16},
$$
其和即 (22)。每一差都是 $Q$ 的普通倍数，只用了已付分母。

最后有完整整数身份
$$
\boxed{
(215-562k)(562k-1471)+315844Q=-421.
}
\tag{23}
$$
因此原 $N(V)$、三矩及 (12)–(13) 在 $v=k+\ell=0$ 的整面返回单位。没有先把 $Q$ 约化，全部厚度保持。

## 6. 第二头 bk-1=0 的普通常数证书

在 $bk-1=0$ 上，令
$$
j=k-2,\quad C_j=j+1,\quad D_j=j^2-j-1,\quad
Z_j=2j^2+4j+1.
$$
这里 $C_j$ 与 (11) 的 $C=ck$ 在当前头面相等，但下标便于区分一般定义。

同一三矩恢复给
$$
b=\frac1k,\quad c=\frac{j+1}{k},\quad
d=\frac jk,\quad B=\frac{j+1}{k^2},\quad T=-\frac{D_j}{k^2},
$$
$$
\lambda=\frac{2j+1}{2j},\quad
w=\frac{1-2j^2}{2j},\quad z=\frac{Z_j}{2j},\quad
Q_j=2j^4+2j^3-2j-1=0.
\tag{24}
$$
$Q_j$ 是 (10) 与 $bk-1$ 的普通结果。$j,C_j,D_j$ 分别由原 $k-2,k-1,T$ 支付，不新增单位。

置
$$
a_j=2j^2-1,\quad A_j=3j^2+3j+1,\quad
E_j=j^3+2j^2-j-1 .
$$
从 (19) 直接整理出的完整常数为
$$
4N(V)=
\frac{a_jA_j}{D_j}
+\frac{D_j(2j+1)C_j(j^2-1)}{j^3}
-\frac{C_jE_jZ_j}{kj^2}.
\tag{25}
$$
这里一次项因 $bk-1=0$ 已准确消失。

以下三条全多项式身份固定 (25) 的普通余式来源：
$$
D_j+jC_ja_j=Q_j,\qquad
C_jD_j+j^3(2j+1)=Q_j,
$$
$$
E_j+j(2j+1)(j^2-1)=Q_j.
\tag{26}
$$
另有
$$
\begin{aligned}
&C_j(2j+1)(j^2-1)(j^2+3j+1)-kA_j\\
&\qquad=\frac{2j^2+7j+3}{2}Q_j
-\frac{C_j}{2}(14j^2+10j+3).
\end{aligned}
\tag{27}
$$
由 (25)–(27) 可直接得到
$$
\boxed{8jk\,N(V)+R_2=\Lambda_jQ_j,\qquad
R_2=14j^2+10j+3,}
\tag{28}
$$
其中一个完整乘子为
$$
\Lambda_j=
\frac{2j^2+7j+3}{C_j}
+\frac{2kA_j}{C_jD_j}
+\frac{2k(2j+1)(j^2-1)}{j^2}
-\frac{2C_jZ_j}{j}.
\tag{29}
$$
它的全部分母都已在 (24) 付清；没有反演 $a_j,R_2$ 或任何新首项。

最后两条整数身份是
$$
\boxed{
686Q_j=(98j^2+28j-41)R_2-1046j-563,
}
\tag{30}
$$
$$
\boxed{
1046^2R_2-(14644j+2578)(1046j+563)=1830934.
}
\tag{31}
$$
因此 (28)–(31) 给第二头整面的普通原单位。这里没有进行 gcd 程序，也没有以模素数的空性替代特征零原身份。

## 7. 两头分别为单位与同一点 t 的恢复

第 5、6 节分别证明
$$
(I_{\rm original},v,k+\ell)=(1),\qquad
(I_{\rm original},v,bk-1)=(1).
\tag{32}
$$
因此它们在整 $v=0$ 原商中**各自**为单位，而不只是二者没有共同零点。由 (18)，$V_1$ 为单位，且
$$
\boxed{t=t_*:=-\frac{V_0}{V_1}.}
\tag{33}
$$
将 (13)、原矩恢复的误差一并保留，$V_1(t-t_*)$ 正是 $4N(V)$ 加上这些原误差的普通倍数。再用 (23)、(28)–(31) 所给的原逆，(33) 在原理想中有完整来源。

这里所有先前实际单位的像仍需保留。例如原 $t,r,A,J_B,\Theta,2X+t$ 等若在该参数式中出现，不因为写成一个权有理式就自动省略其零面；它们仅由原单位身份同点运输支付。没有使用未知纯权 norm 的逆。

## 8. 全部剩余原条件在同一参数上的显式定义

为避免只恢复一个必要投影，下面列出同一条线的全部剩余原值。此节先把 $t$ 保留，最后同时代入 (33)。

置
$$
r=r_0-Bt,\quad s=s_0-Bt,\quad H=H_0-Bt,\quad
m=r+ct,\quad n=s+bt,
$$
$$
d_1=A+br+cs,\quad F=A+2br+2cs+2Bt.
\tag{34}
$$
所有符号仍由 (10)、(14)–(16) 定义。三个剩余 true means 为
$$
\boxed{
E_B=2cr-2bd_1+ct^2-2cnt-2m^2+2Fm,
}
$$
$$
\boxed{
E_C=-2bs+2cd_1+bt^2-2bmt-2n^2+2Fn,
}
\tag{35}
$$
$$
\boxed{
E_1=zT+2A(F+3d)+H(F+2d+A-2Bt).
}
\tag{36}
$$
式 (36) 是已恢复 $E_0=0$ 后的式子；在未取商原环，$E_1$ 精确等于该右边再加 $zE_0$。它仍是 $2\tau(g_0g_1)$ 的 true dual mean，绝非 $g_1$ 的简单行平方。

完整 dual $N_1$ 由前篇的未取商普通身份
$$
2F_1-4zF_N-\frac{4\lambda}{3}F_P-AE_0
=2\lambda TA+H(uA+Bd t)
$$
给出同点值
$$
\boxed{\overline F_1=\lambda TA+\frac d2H(Bt-A).}
\tag{37}
$$

两个完整简单最高式为
$$
\boxed{
2P(g_B)=2r^3+6(ct-b)r^2
+3(b^2-2Bt+cdt^2)r-Bdt^3,
}
$$
$$
\boxed{
2P(g_C)=2s^3+6(bt+c)s^2
+3(c^2+2Bt-bdt^2)s+Bdt^3.
}
\tag{38}
$$
实际误差保持为 $P(g_B)$ 与 $P(g_C)-k^3P_0$。

为完整保留 $N$ 中的 $D_G$ 项，两个简单值直接写成全 trace 展开：
$$
\begin{aligned}
4N(g_B)={}&4upr+2d_1p^2+2cnt^2
-F(2pr+ct^2)\\
&-4m(ur+d_1p+cnt)+2Fm^2
+Ap^2+2ct(ps+qr),
\end{aligned}
$$
$$
\begin{aligned}
4N(g_C)={}&4uqs+2d_1q^2+2bmt^2
-F(2qs+bt^2)\\
&-4n(us+d_1q+bmt)+2Fn^2
+Aq^2+2bt(qr+ps).
\end{aligned}
\tag{39}
$$
在这些式子中仍取同一 $u=-d,p=b,q=-c$。例如
$$
\tau(g_BD_Gg_B)=Ap^2+2ct(ps+qr),
$$
$$
\tau(g_CD_Gg_C)=Aq^2+2bt(qr+ps),
$$
说明 (39) 保留了完整 Gram 交叉，而非只保 trace 与一阶矩。

因此完整核心在 (33) 后的八个剩余值精确为
$$
\boxed{
E_1,\ E_B,\ E_C,\ F_1,\ P(g_B),\ N(g_B),\
P(g_C)-k^3P_0,\ N(g_C)-\lambda k^2P_0,
}
\tag{40}
$$
全在同一 $k$、同一 $t_*$、同一 $r,s,A$ 上。没有把四个 $N/P$ 简单条件替换成两个 resultant。

## 9. 理想的双向运输与厚度

依次作如下三个普通代换：

1. 用 (7)–(11) 恢复 $\lambda,c,w$；
2. 用 (13)–(15) 恢复 $A,z,H,r,s$；
3. 用 (18)、(23)、(28)–(33) 恢复 $t$。

对每一个原多项式 $F$，在每一步仅用
$$
F(x)-F(x_*)=(x-x_*)\frac{F(x)-F(x_*)}{x-x_*};
\tag{41}
$$
差商是普通多项式。因每个恢复误差已明确返回相同的原式，所有 (40) 的代入值都有完整原标签。反向则由同一等式逐步重建每个未代入原值。

于是，在本篇的已付单位环和整 $v=0$ 商中，原三矩与十二原值的核心理想，精确等价于恢复关系加上 (40)。原物理六列、全部二十一 Gram 身份、位置尺度以及完整最高和二阶多项式的其余系数，须在同一点继续附加；它们从未由一个自由 Gram 模型取代。

(32) 的证书没有取 radical；(41) 也没有舍去任何重因子。因此此等价保持所有零面和幂零厚度。后续若逐因子处理单参数支持，必须保原因子重数；本篇没有选择任何一个根。

## 10. 一个确为非零的原必要式与准确结论

(40) 中的 $P(g_B)$ 在代入 (33) 后是 $\mathbb Q(k)$ 中的一个明确有理函数。它不是恒零。这个判断可直接用形式参数 $1/k$ 的首项完成，不运行任何点检或系数生成：

由 (10)–(19)，在 $\mathbb Q((1/k))$ 中
$$
c\sim k^{-3},\quad b\to1,\quad d\to-1,\quad
B\sim k^{-3},\quad T\to-1,
$$
$$
\lambda,w,z\to1,\quad A\to0,\quad H_0\to-\frac12,
\quad V_0\to-1,\quad V_1\sim\frac2k .
$$
故
$$
t_*\sim\frac k2,\qquad r\to\frac12,\qquad
ct_*^3\to\frac18.
$$
完整 (38) 的各项因此给
$$
\boxed{P(g_B)\big|_{t_*}\longrightarrow\frac3{16}\ne0.}
\tag{42}
$$
也可直接从原 trace 看出
$\tau(g_B)\to1/2$、$\tau(g_B^2)\to1$、
$\tau(g_B^3)\to13/8$，三者代入 (5) 得同一 $3/16$。
这是一条对已显示同点有理式的形式首项证明，并非在无效物理点上声称存在解。

将该有理式的实际分母清去，得到一个非零的 $\mathbb Q[k]$ 原必要式。故 (40) 所定义的**规范 Gram 核心参数**至多有有限支持；若其分子为常数，则该核心已经为空，若非恒定则全部根与重数仍需保留。这里没有展开或分解该分子，没有执行 gcd 或域计算，也没有据其非零宣称原单位理想。

本篇已完整支付的是：

- 整 $v=0$ 原商上的两个独立 NV 头单位；
- 同一点 $t$ 及其余 Gram 坐标的普通恢复；
- 包含全部 true means、$N_1$、四个简单 $N/P$ 的精确八值模型；
- 一个确实非零的单参数原必要式。

整个 $v=0$ 是否为空，以及该有限核心与真实位置、尺度、完整 P/N 系数的相容，仍是后继问题。这里的有限支持不是原临界概形长度，也不把额外物理条件省略。

