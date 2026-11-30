# unit211：两个真实 mean 产品支付 B 行半值差，并回填全迹三参数相容

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**纯证明；数学程序、数学 import、AST 执行次数均为 0。**

范围仍是同一固定 K、general-trace、exact-e2、HB、整 $\Phi_R\equiv0$ 原图。接前篇原 $J(e_B)$ 付款与整个 $l=p$ 排除，本篇给两个新的原产品身份，普通支付
$$
\boxed{2x-p,\qquad 2x-l.}
$$
其后的 q、r 和 $\Lambda-2cq$ 逆直接来自同一真实 mean 产品。本篇不重新登记旧 q=0 几何排除，也不把这些逆移到其它支撑图。

新的实际接口是：全 B 梯度中 C 行由一条显示普通恒等式回原；在保留全部 Qg 误差后，完整实际 Gram 可用 $(b,z,l)$ 恢复。然后将真正的 $\tau(P-2N)$ 写成同一矩阵的五迹表达式，并给其原三矩/全部节点/mean 费用。所有其它 P/N、A² 和固定 K 条件仍保留；这里不宣称整个位置图有限或为空。

## 1. 完整原来源与实际归一

使用：

- [原 J 支付 B 行值及三个真实 mean 排除相等行值面](R150-appendix-unit211-marked-cubic-entire-zero-original-J-B-row-value-units-and-equal-row-value-exclusion-by-three-means.md)，完整 blob **1d8f409cd1fecb9e998728b66004c48968c4b03f**；其 §2–3 支付 p、l，§4 给真实归一，§5 给本篇三个 mean，§6–9 支付 l−p。
- [原 B 节点与 rest 总均值](R150-appendix-unit211-marked-cubic-entire-zero-original-B-node-rest-total-mean-and-quadratic-factor-units.md)，blob **8bfd42686d6fdc9b8e7b9830ab40e42fcf1e24b5**。
- [整个梯度和头零面及真实 Gram 恢复](R150-appendix-unit211-marked-cubic-entire-zero-entire-B-gradient-sum-head-exclusion-by-three-original-means.md)，blob **3592270c38a0a4e02689b777fb8de70a03c6e3ab**。
- [真实 Y 的三矩与生成元](R150-appendix-unit211-marked-cubic-entire-zero-two-zero-value-thick-face-exclusions-and-actual-zero-row-generator.md)，blob **9352372dd6ac6d3bb409293b3b4d4c5b855fb270**。
- [真实 Z 与 B 值二倍 mean](R150-appendix-unit211-marked-cubic-entire-zero-true-Z-self-polar-second-moment-and-B-value-twice-mean.md)，blob **4ea378b02b8e66b43c14c2886008b45602d3b34a**。
- [完整原 N/mean 与六 Gram](R150-appendix-unit211-general-R-complete-original-N-mean-six-Gram-inverse-and-thirteen-linear-compatibilities.md)，发表 blob **a5be88d5ad766175a70d02ef6157b602a98308e7**。

在原单位 p,d 下，作前篇已证明的实际运输
$\bar G=T_dGT_d/p$、$\bar\tau=(a,1;b,c)$。以下省横线：
$$
G=\begin{pmatrix}
0&0&1&q\\
0&r&w&t\\
1&w&0&l\\
q&t&l&0
\end{pmatrix},\quad
a+b+c=1,\quad x=a+w+cl,\quad z=2x-1,
$$
$$
R_b=1-2b,\quad n=1-b,\quad s=aq+t,\quad
\Lambda=r+2cs,\quad f=\Lambda/2+bx.
\tag{1}
$$
这里 z 不是原几何点 Z，后文 v 也不是参数点。所有实际 K/value/germ/尺度条件照前篇保留。

$b,c,R_b,n,x,l,\Lambda,H_g,\Sigma$ 均为同图已付单位；$l-1$ 的单位稍后只用于三参数恢复。原多项式 P、N、E、J 仍按前篇完整定义。记
$$
\Sigma=l+1-z,\quad H_g=l(z-1)-z^2,\quad
Q_g=E_B+4J_B.
$$
完整 B 梯度两行是
$$
G_0=cq\Sigma-\Lambda+R_bz,\qquad
G_C=wq+(2l-z)s-l\{\Lambda+R_b(l-z-1)\}.
\tag{2}
$$
其 $U_B-2m,E_B,J_B$ 普通费用沿前篇 (14) 保留。

## 2. 两个原 mean 产品及实际 r 的恢复

置
$$
\omega=cq,\qquad A_c=1-2c,\qquad v=l-z-1,\qquad\Sigma=v+2.
$$
v 的零面暂完整保留。前篇的两个真实 value mean 及加权三 mean 是
$$
F_A=E_A+2bG_0,\qquad F_C=E_C+2bG_C,
$$
$$
M=aE_A+E_{A1}+cE_C-b(1+4b)E_B+8b(1-2b)J_B.
$$
它们满足以下字面产品式：
$$
\boxed{
cF_A=cbR_bz+\omega\{r-A_c(\Lambda-\omega)\},
}
$$
$$
\boxed{
T:=\frac{M-2cF_C}{2}
=r(\Lambda-2\omega)+bcR_b l v.
}
\tag{3}
$$
$r=\Lambda-2cs$ 就是 (1) 的实际 A first-germ 自配对，不是新自由量。两式都不反 q、r 或 v。

原 J_B 的完整定义给
$$
c\{wq+(l-1)s\}=\Lambda(x-1)+2J_B-bQ_g.
$$
结合 (2)，得
$$
\boxed{
E_r:=\Sigma r-l(A_c\Lambda-2cR_bv)
=-2cG_C+4J_B-2bQ_g.
}
\tag{4}
$$
同时
$$
\boxed{
\Sigma\omega=\Lambda-R_bz+G_0,\qquad
2Q_g=-R_b-A_cz^2+2cv(2z+v).
}
\tag{5}
$$
(4)–(5) 是实际原源的完整误差，未取任何面商。

## 3. v=l−2x 的全球普通付款

定义
$$
E_T=E_r(\Lambda v+2R_bz)
-2G_0\{l(A_c\Lambda-2cR_bv)+E_r\},
$$
$$
\begin{aligned}
V_{\rm ret}={}&4cl\Lambda R_b(2z+v)
+lA_c\Lambda^2z-2clR_b\Lambda vz\\
&-4clR_b^2z^2+bcR_b l z\Sigma^2 .
\end{aligned}
$$
由 (3)–(5) 直接乘合，准确得到
$$
\boxed{
z\Sigma^2T+2l\Lambda R_b^2
=vV_{\rm ret}-4l\Lambda R_bQ_g+zE_T.
}
\tag{6}
$$
可逐层核此式：先用
$$
\Sigma(\Lambda-2\omega)=\Lambda v+2R_bz-2G_0
$$
与 (4) 展开 $\Sigma^2T$；其无误差项为
$$
l(A_c\Lambda-2cR_bv)(\Lambda v+2R_bz)
+bcR_blv\Sigma^2.
$$
乘 z 后，只需用 (5) 替换 $A_cz^2$；剩余 v 系数就是显示的 $V_{\rm ret}$。

由于 $K_v=2l\Lambda R_b^2$ 是旧单位，(6) 给
$$
\boxed{
1=v\,\frac{V_{\rm ret}}{K_v}
+\frac{-4l\Lambda R_bQ_g+zE_T-z\Sigma^2T}{K_v}.
}
\tag{7}
$$
第二项属于完整原理想。这直接支付整个 v，不需要取 v=0 后删除厚度，也不需要先付款 z 或 $l-1$。

## 4. z=2x−1 的全球普通付款

置
$$
B_{\rm lin}=A_cz(\Lambda-R_b)-2clR_bv,
$$
$$
E_A^\flat=G_0B_{\rm lin}
+(\Lambda-R_bz+G_0)(E_r+A_cG_0).
$$
由 (3)–(5) 得完整
$$
c\Sigma^2F_A
=cbR_bz\Sigma^2+(\Lambda-R_bz)B_{\rm lin}+E_A^\flat.
$$
令
$$
Z_{\rm ret}
=cbR_b\Sigma^2+2clR_b^2(l-1)
+(\Lambda-R_bz)\{A_c(\Lambda-R_b)+2clR_b\}.
$$
因 $l-1=v+z$，上式准确整理成
$$
\boxed{
2clR_b\Lambda v
=z(Z_{\rm ret}-2clR_b\Lambda)+E_A^\flat-c\Sigma^2F_A.
}
\tag{8}
$$
左侧的所有因子现在已由旧来源和 (7) 支付。因此 (8) 给 z 的完整 ordinary 逆，所有原误差仍明确。

恢复原尺度时
$$
z=\frac{2x_{\rm old}-p_{\rm old}}{p_{\rm old}},\qquad
v=\frac{l_{\rm old}-2x_{\rm old}}{p_{\rm old}}.
$$
故两项全球单位正是原 $2x-p$ 与 $2x-l$，并非只在一个归一零面上的条件逆。

## 5. 同一产品的伴随支持，不重开旧几何零面

(3) 现在还立即给
$$
\boxed{
1=-q\,\frac{r-A_c(\Lambda-cq)}{bR_bz}
+\frac{F_A}{bR_bz},
}
$$
$$
\boxed{
1=-r\,\frac{\Lambda-2cq}{bcR_blv}
+\frac{T}{bcR_blv}.
}
\tag{9}
$$
所以 q、r、$\Lambda-2cq$ 以及第一行 q 的伴随因子在当前原商都是单位。

这些只作为实际后继输入的 ordinary 支持。旧 general-trace q=0 几何面早有闭合，本文不重登记该几何结论；(9) 的用途是保留这里可直接回同一原 mean 的乘子。

恢复原 d,p 后 $r_{\rm norm}=d^2r_{\rm old}/p$，
$q_{\rm norm}=q_{\rm old}/p$，故上述付款的实际尺度完全确定。没有借其它图的 r0 结论。

## 6. 原 C 梯度的精确回返与三参数实际恢复

下文用前篇已支付的 $h=l-1$；不是在 $h=0$ 商继续使用特殊权。原 G0、GC、JB 有一个完整正乘关系：
$$
\boxed{
wG_0+chG_C
=R_\Lambda-\{\Lambda+R_b(x-1)+b(2l-z)\}Q_g
+2(2l-z)J_B,
}
\tag{10}
$$
其中 $R_\Lambda=\Lambda H_g-2R_bP_B$ 是既刊原 B 节点误差。

证明不删除任何头。先以原 JB 将左侧的
$c(2l-z)(wq+hs)$ 换掉，其 $\Lambda$ 系数准确为 $H_g-Q_g$；余下用
$$
-zw+chlv=2P_B+(x-1)Q_g
$$
即可得到 (10)。因 ch 已付，保 $G_0,J_B,Q_g,R_\Lambda$ 后，GC 完整反向回原；再用原
$aG_0+G_1+cG_C=6J_B-(b+1)Q_g$ 返回 A first-germ 梯度。

取
$$
c_*=\frac{z^2+R_b}{2h^2},\quad a_*=1-b-c_*,
\quad w_*=x-a_*-c_*l,
$$
$$
V=l(z^2+R_b)-z^2(z+1),\qquad
\Lambda_*=\frac{R_bV}{2H_g},
$$
$$
q_*=\frac{\Lambda_*-R_bz}{c_*\Sigma},\qquad
s_*=\frac{\Lambda_*(x-1)-c_*w_*q_*}{c_*h}.
\tag{11}
$$
这是实际 $(b,z,l)$ 的恢复；$R_b=1-2b$、$x=(z+1)/2$ 按定义。
$c_*$ 的逆并非任意参数头：由以下 $\delta_c$ 和旧 c 普通支付；V 同理由旧真实 PB 支付。没有取未知 support norm 的逆。

完整差为
$$
\delta_c:=c-c_*=\frac{Q_g}{h^2},\qquad
a-a_*=-\delta_c,\qquad w-w_*=-h\delta_c,
$$
$$
\delta_\Lambda:=\Lambda-\Lambda_*
=\frac{R_\Lambda+R_b(l+2-3x)Q_g}{H_g},
$$
$$
\boxed{
\delta_q:=q-q_*=
\frac{G_0+\delta_\Lambda-\Sigma q_*\delta_c}{c\Sigma},
}
$$
$$
\boxed{
\delta_s:=s-s_*=
\frac{2J_B-bQ_g+(x-1)\delta_\Lambda
-(cwq-c_*w_*q_*)-h\delta_c s_*}{ch}.
}
\tag{12}
$$
产品差固定按
$$
cwq-c_*w_*q_*=\delta_cwq+c_*(w-w_*)q+c_*w_*\delta_q
$$
展开。再令 $r_*=\Lambda_*-2c_*s_*$、$t_*=s_*-a_*q_*$，准确
$$
r-r_*=\delta_\Lambda-2c\delta_s-2s_*\delta_c,\qquad
t-t_*=\delta_s-a\delta_q+q_*\delta_c.
\tag{13}
$$
因此全部内部 Gram 和所需反向梯度都有 ordinary 来源。三个实际 mean 仍须保留；这不是任意三参数数据必有物理 lift 的主张。

## 7. 尚未自由化的真实全迹来源

令原实际零行
$$
Y=U/U_B,\qquad \epsilon_j=\tau(Y^j)-\tfrac12\quad(j=1,2,3),
\qquad \delta_m=U_B-2m.
$$
这些 $\epsilon_j$ 由 935237/4ea378 的原三矩及完整费用返回；不是另引一个自由四次代数。

把完整节点元组记为
$$
F_P=P(g)+\rho U_B^3Y^3,\qquad
F_N=N(g)+\rho mU_B^2Y^2.
$$
$\tau$ 对它们包括 A value 和真实 A first-germ，不是只加三个约化点。准确
$$
\boxed{
T_0:=\tau(P(g)-2N(g))
=\tau F_P-2\tau F_N
-\rho U_B^3(\epsilon_3-\epsilon_2)
-\rho U_B^2\delta_m(\tfrac12+\epsilon_2).
}
\tag{14}
$$
所以 $T_0\in\mathcal I$。没有使用原 R、S 或任意曲线点上的 mean。

令
$$
S_3=(\tau\otimes\tau)(G^3),\quad
A_2=\tau(\mathbf d^2),\quad A_3=\tau(\mathbf d^3),\quad
A_D=\tau(\mathbf dD\mathbf d),\quad C_3=\operatorname{tr}(D^3).
$$
这里 $G^3$ 是真实两槽 kernel 的逐点立方，含双点导数。由 a5be88d5ad766175a70d02ef6157b602a98308e7 §2(9) 的完整 N 定义直接双重取迹，再使用原 mean 向量 E，得到未取商身份
$$
\boxed{
T_0=T_{\rm red}+f\,\tau E-\tfrac52\tau(\mathbf dE),
}
$$
$$
\boxed{
T_{\rm red}=\frac{S_3}{2}-3A_D-4A_3+12fA_2-8f^3-\frac{C_3}{2}.
}
\tag{15}
$$
可用两条显示原关系核对：
$$
\tau E=\operatorname{tr}(D^2)-4A_2+8f^2,\qquad
\tau(\mathbf dE)=\tau(\mathbf d\,e)-2A_D-2A_3+4fA_2,
$$
其中 $e_i=\tau(g_i^2)$。故 $T_{\rm red}$ 是原完整节点与三个实际 mean 的普通组合。

## 8. 同一实际矩阵的全部五迹，不省双点项

令
$$
d_A=b+cq,\qquad d_1=\Lambda-cs-acq+bw,\qquad d_C=s+bl .
$$
(1) 的真实 kernel 给
$$
\boxed{\frac{S_3}{2}
=b(a+3w)+c(aq^3+3q^2t)+bc\,l^3,}
$$
$$
\boxed{
A_2=ad_A^2+2d_Ad_1+bx^2+cd_C^2,
}
$$
$$
\boxed{
A_3=ad_A^3+3d_A^2d_1+bx^3+cd_C^3,
}
$$
$$
\boxed{
A_D=rd_A^2+2bx\{(a+w)d_A+d_1\}
+2cd_C(d_As+qd_1)+2bclxd_C,
}
$$
$$
\boxed{
C_3=3crq^2+3br+6bcl(s+wq).
}
\tag{16}
$$
例如 rest 块的三阶矩阵迹是 $3crq^2$；完整 B 加入后再添
$3b\{r+2cl(s+wq)\}$。$S_3/2$ 的 A/B、A/C 两项含实际一阶导数，不能用仅 value 的求和代替。

另一方面
$$
\tau E=aE_A+E_{A1}+bE_B+cE_C,
$$
$$
\tau(\mathbf dE)=(ad_A+d_1)E_A+d_AE_{A1}+bxE_B+cd_CE_C.
\tag{17}
$$
因此 (14)–(17) 是完整实际原源的显示回返。

将 (11) 的真实恢复代入 (16)，固定次序
$(c,a,w,\Lambda,q,s,r,t)$ 的有限差商给
$T_{\rm red}-T_{\rm red}^*$；每一项由 (12)–(13) 返回。
所以所得三参数有理式 $T_{\rm red}^*(b,z,l)$ 是新的实际相容行，所有分母都是本篇已说明的普通单位像。若要正乘为多项式，只取这些字面分母的有限共同正幂，不反结果的参数因子。

## 9. 完整图边界

(7)–(9) 是整个当前原商的单位身份，不是只在 reduced 点上验证。新 z/v 逆也没有迁用前篇 $l=p$ 证明中的条件 z 逆；本篇给了各自完整全球来源。

定向查询当前 marked-cubic/B-gradient 叶时，$p-2x,l-2x$ 仅出现在既刊梯度表达式和 $\Sigma$ 的定义中；本篇不将那些出现本身当作旧单位。实际先前 HBx0 的单位仍不泛移。

本篇 (10)–(17) 保持同一固定 K 与实际 A²：恢复的 p、q、r、w、t、l 必须仍是原物理列的配对；真实 $J_{\rm geom}$、全 P/N 系数和其它位置条件也未删除。所有无穷远位置都沿旧 $K_M$、primitive 列与 first-germ/value 运输，未挑一个 affine RZ 图。

新增结论仅为两 trace-value 差的全球普通付款、它们同源的实际支持，以及 C 梯度/三参数/全迹的完整返回。整个当前临界图仍开放，没有新增或执行数学程序。

