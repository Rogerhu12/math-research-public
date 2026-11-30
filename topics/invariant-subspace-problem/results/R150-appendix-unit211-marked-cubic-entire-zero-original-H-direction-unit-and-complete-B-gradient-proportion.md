# unit211：整 marked 三次零面的真实 H(z) 单位与 B 节点完整 P/N 梯度比例

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序执行次数为 0。** 本篇接同一 general-trace、固定 K、exact-e2、HB 与整 $\Phi_R=0$ 原图。上一稿已经普通支付实际 $w_0,M_1$；本篇将它们接回完整原 N 一 jet 和全部原 P，证明 B 节点处两个真实梯度精确成比例。这里不是自由 Gram 或一个 2×2 行列式的必要模型。

本篇不宣布整 $\Phi_R=0$、HB 或整个 unit211 排空。非整零 marked 三次仍保留；没有给 R、S 新增 mean，没有重开任何旧计算。

## 1. 同一原环、原单位与命名

使用：

- [marked 三次整零、线性余式整零的普通排除及全球方向恢复](R150-appendix-unit211-marked-cubic-entire-zero-linear-remainder-zero-original-even-polar-exclusion.md)，最终 blob f7fc6e7250d136d7873a4dab73b1ddcbff446aee，§7 的 $w_0,M_1$ 完整逆误差；
- [一般 HB 两原一 jet 与 mean 的固定 K 配对](R150-appendix-unit211-single-B-residual-original-two-first-jets-and-mean-fixed-K-position-pair.md)，blob a0acaaaa3fda4492a64e5d282d83830ed9047f46；
- [整 marked 三次零面的实际方向模型](R150-appendix-unit211-single-B-marked-cubic-entire-zero-true-direction-unit-pair-and-complete-quadratic-linear-position-model.md)，blob 0ec8703b29c155b7a86d68b488764e4a88595905；
- [全 e2 原 normal 极式](R150-appendix-unit211-one-four-double-contact-original-normal-polar-vanishing-and-third-order-unit-section-contact.md)，blob b70bc071de2edb69b94e408d423223bdc54e8c37，完整 $p_{11}$ 来源；
- [一般 R 的全部原 N/mean 与实际四基](R150-appendix-unit211-general-R-complete-original-N-mean-six-Gram-inverse-and-thirteen-linear-compatibilities.md)，发表 blob a5be88d5ad766175a70d02ef6157b602a98308e7。

仍取实际 R 适配帧，K 与物理列、germ 同时运输：
$$
n=K^{-1}\operatorname{coef}(a_A^2a_Ba_Ca_Z),\quad
V=K^{-1}\operatorname{coef}(Ya_A^2a_Ca_Z).
$$
保
$$
H(T)=T^2+hT+k,\quad
R_j=n_{j+2}+hn_{j+1}+kn_j,
$$
$$
w_j=V_{j+2}+hV_{j+1}+kV_j,\quad q=kw_0+hw_1+w_2,
$$
$$
\Delta=n_0n_2-n_1^2,\quad
M_0=n_0V_2-n_2V_0,\quad
M_1=n_1V_0-n_0V_1,\quad
M_2=n_1V_2-n_2V_1.
\tag{1}
$$
令 $\mathcal I$ 包含这个原图的全部真实 P/N、所有活动及 confluent mean、几何/换基定义、HB 与整 $\Phi_R=0$。上一稿已给 $\Delta,w_0,M_1$ 的普通逆。

下文写
$$
z=w_1/w_0,\qquad \mu=M_1/w_0.
\tag{2}
$$
$\mu$ 是新位置比例；**原零点 mean 仍记 m**，二者绝不混同。新比例允许使用的分母只是在上一稿已经支付的 $w_0,M_1$。若要求完全停留在未局部化原环，可逐次使用上一稿的 $i_0,i_1,\epsilon_0,\epsilon_1$ 差幂回填；本篇全部运算有限，不产生未知 norm 逆。

## 2. 原 recurrence 给 H(z) 的完整普通单位

置
$$
\bar C_2=n_2-2n_1z+n_0z^2,\qquad
\bar C_3=V_2-2V_1z+V_0z^2.
$$
二者在 $\mathcal I$ 中，且上一稿保有不倒 w0 的完整逆误差。定义
$$
T_0=M_0+2M_1z=n_0\bar C_3-V_0\bar C_2,\quad
T_1=M_2+M_1z^2=n_1\bar C_3-V_1\bar C_2.
\tag{3}
$$
原三项还满足字面恒等式
$$
\boxed{
n_0w_0=M_0-hM_1+V_0R_0,\qquad
n_1w_0=M_2+kM_1+V_1R_0.
}
\tag{4}
$$
所以令
$$
e_0=(T_0+V_0R_0)/w_0,\quad
e_1=(T_1+V_1R_0)/w_0,\quad e_2=R_0-he_1-ke_0,
$$
有完整恢复
$$
\begin{aligned}
n_0&=-\mu(h+2z)+e_0,\\
n_1&=\mu(k-z^2)+e_1,\\
n_2&=\mu z(hz+2k)+e_2.
\end{aligned}
\tag{5}
$$
全部 $e_i$ 都有原标签。未付 n0、k 或 h。

记 (5) 的三个主项为 $N_0,N_1,N_2$。直接相乘得到
$$
N_0N_2-N_1^2=-\mu^2H(z)^2,
$$
$$
\boxed{
E_\Delta:=\Delta+\mu^2H(z)^2
=N_0e_2+N_2e_0+e_0e_2-2N_1e_1-e_1^2.
}
\tag{6}
$$
于是
$$
i_H=-\mu^2H(z)/\Delta,\qquad
1-i_HH(z)=E_\Delta/\Delta\in\mathcal I.
\tag{7}
$$
这是真正 H(z) 的普通付款，不是从 reduced 点非零作猜测。

令 $S=-h-B$，则 $H(S)=H(B)=:H_B$，并且字面
$$
H(z)=(z-B)(z-S)+H_B.
$$
故
$$
i_{B-z}=-(z-S)i_H,\qquad
1-i_{B-z}(B-z)=E_\Delta/\Delta+i_HH_B.
\tag{8}
$$
在这个整原图，B−z 与 S−z 都因而是实际单位；没有把 z 任意选成二次方向的某个根。

## 3. 真实 ruling、B 节点与原二次极式

保实际可逆基
$$
Q_{\rm can}=TFv_0+Fv_1+THv_2+Hv_3,\qquad v_0=\lambda\mathbf1,
$$
$$
U_{\rm can}=\tau_0F+HL_2,\quad
L_2=\ell_2T^2+\ell_1T+\ell_0,\quad
E_Q=Q-Q_{\rm can},\quad E_U=U-U_{\rm can}.
\tag{9}
$$
$F_B=F(B),\tau_0,\lambda,H'_B,\ell_2$ 与原基行列式都是旧单位。真实 $U_B=U(B)$ 也是旧单位。这里 $H'_B=2B+h$，不能与 H 的系数 h 混名。

记
$$
g=Q(B)=g_B,\quad x=\tau(g),\quad
P_B=P(g),\quad N_B=N(g),
$$
$$
J_B=DN(\mathbf1)[g]=\frac{\tau(\mathbf d g)-2fx}{2},\quad
E_B=\tau(g^2)-2\tau(\mathbf d g)-2x^2+4fx.
\tag{10}
$$
完整 N 是
$$
N(v)=\frac12\tau((\mathbf d-f)v^2)-\tau(v)\tau(\mathbf d v)
+f\tau(v)^2+\frac14\tau(vDv),
$$
其中 $D\mathbf1=\mathbf d$，$2f=\tau(\mathbf d)$。真实 g 的 B 坐标为零，D 与 Frobenius 配对自伴。

从这些原定义准确得到
$$
DN(g)[\mathbf1]=J_B,\quad
DN(g)[e_B]=\frac b2E_B,\quad
DP(g)[\mathbf1]=0,
$$
$$
DP(g)[e_B]=-\frac{3b}{2}(E_B+4J_B).
\tag{11}
$$
$J_B$ 的原源是已刊全部 N 在真实 R 的一次系数与其 ordinary 误差，不是新增 R mean。

## 4. 原 B 一 jet 与真实 A² 隔离：保全部消项误差

最高、第二梯度的实际多项式为
$$
F_P=P(Q)+\rho U^3,\qquad F_N=N(Q)+\rho mU^2.
\tag{12}
$$
m 为同一点固定 mean。定义真实未归一化一 jet
$$
\delta_*=U_BQ'(B)-U'_Bg.
$$
由 Euler，字面
$$
\boxed{DN(g)[\delta_*]=U_BF_N'(B)-2U'_BF_N(B)=:\mathcal J_N.}
\tag{13}
$$
所以右边完整属于原理想；没有用一个自由导向量替换真实 $Q'(B)$。

写
$$
a_B=Bv_0+v_1,\quad t_B=Bv_2+v_3,\quad
\delta_g=H_Bt_B+E_Q(B),
$$
$$
\epsilon_u=H_BL_2(B)+E_U(B),\quad
\epsilon_{u1}=H_BL'_2(B)+E'_U(B),\quad
\delta_{Q1}=H_Bv_2+E'_Q(B).
$$
则
$$
g=F_Ba_B+\delta_g,\quad U_B=\tau_0F_B+\epsilon_u,
$$
$$
Q'(B)=F_Bv_0+F'_Ba_B+H'_Bt_B+\delta_{Q1},
$$
$$
U'_B=\tau_0F'_B+H'_BL_2(B)+\epsilon_{u1}.
$$
由此完整
$$
\delta_*=F_B\{\tau_0F_Bv_0+
H'_B[\tau_0t_B-L_2(B)a_B]\}+E_\delta,
$$
$$
\begin{aligned}
E_\delta={}&\epsilon_u(F_Bv_0+F'_Ba_B+H'_Bt_B)
+U_B\delta_{Q1}\\
&-\epsilon_{u1}F_Ba_B-U'_B\delta_g.
\end{aligned}
\tag{14}
$$
Eδ 的每个实际坐标都有 HB、EQ/EU 及导数标签。

真实 (1) 的 A²CZ 隔离仍是
$$
\zeta e_B=G_Vv_0+F_Vv_1+w_1v_2+w_0v_3+\ell_V(E_Q),
$$
$$
0=\tau_0F_V+\ell_2q+e_\ell w_1+
(\ell_0-k\ell_2)w_0+\ell_V(E_U),
\tag{15}
$$
其中 $F_V=\ell_V(YF)$、$G_V=\ell_V(XF)$、$e_\ell=\ell_1-h\ell_2$ 是整个 e2 已刊原源，$\zeta$ 为旧真实隔离单位。

令
$$
D_i=DN(g)[v_i]\quad(i=1,2,3),\qquad
E_e=\zeta bE_B/2-G_V\lambda J_B-DN(g)[\ell_V(E_Q)].
$$
由 (11)、(15) 得
$$
D_3=-zD_2-(F_V/w_0)D_1+E_e/w_0.
\tag{16}
$$
最关键的消项不是取商猜测；其未取商形式是
$$
\boxed{
E_L:=\tau_0F_V/w_0+L_2(B)
=\ell_2H_B+e_\ell(B-z)-\frac{\ell_2q+\ell_V(E_U)}{w_0}.
}
\tag{17}
$$
因此 $E_L\in\mathcal I$。

将 (16)–(17) 代入 (13)–(14)，精确得到
$$
\boxed{
\begin{aligned}
\tau_0F_BH'_B(B-z)D_2
={}&\mathcal J_N-DN(g)[E_\delta]
-F_B\lambda[\tau_0F_B-BH'_BL_2(B)]J_B\\
&+F_BH'_B E_LD_1-\tau_0F_BH'_B E_e/w_0.
\end{aligned}}
\tag{18}
$$
全部右端真回原源。用 (8) 和旧 $\tau_0F_BH'_B$，支付
$$
\boxed{DN(g)[v_2]\in\mathcal I.}
\tag{19}
$$
没有反演一个尚未支付的两 gradient 行列式。

## 5. 全 P 的同一方向与四坐标完整比例

全 e2 的原 $p_{11}=0$ 是
$$
p_{11}=DP(v_1)[v_2].
$$
保 $g_*=F_B(Bv_0+v_1)$。因为 P 沿全单位平移不变，准确
$$
\boxed{
DP(g)[v_2]=F_B^2p_{11}
+D^2P(g_*)[\delta_g,v_2]
+\frac12D^3P[\delta_g,\delta_g,v_2].
}
\tag{20}
$$
它仍完整保真实 $\delta_g$，故这个方向也在原理想中。

定义真正四维线性泛函
$$
\mathcal L_B=3U_BDN(g)-2mDP(g).
\tag{21}
$$
由 (11)、(19)、(20)，
$$
\mathcal L_B(\mathbf1)=3U_BJ_B,
$$
$$
\mathcal L_B(e_B)=\frac{3b}{2}
[(U_B+2m)E_B+8mJ_B],\qquad
\mathcal L_B(v_2)=3U_BD_2-2mDP(g)[v_2].
\tag{22}
$$
同时，两原节点直接给
$$
\mathcal L_B(g)=6(U_BN_B-mP_B)
=-6[mF_P(B)-U_BF_N(B)].
\tag{23}
$$
因此
$$
\mathcal L_B(v_1)
=\frac{\mathcal L_B(g)-BF_B\lambda\mathcal L_B(\mathbf1)
-\mathcal L_B(\delta_g)}{F_B}\in\mathcal I.
\tag{24}
$$
最后从 (15) 直接得到
$$
w_0\mathcal L_B(v_3)=
\zeta\mathcal L_B(e_B)-G_V\lambda\mathcal L_B(\mathbf1)
-F_V\mathcal L_B(v_1)-w_1\mathcal L_B(v_2)
-\mathcal L_B(\ell_V(E_Q)).
\tag{25}
$$
已付 w0 令其全回原源。原 $[v_0,v_1,v_2,v_3]$ 是旧可逆四基，故 (22)–(25) 返回**全部四个实际坐标**：
$$
\boxed{3U_BDN(g)-2mDP(g)=0\quad\bmod\mathcal I.}
\tag{26}
$$
它比“某个 2×2 行列式为零”更强，并且从未将 eB 或 germ 作为自由坐标补入。

若在五个变量 $(v,u)$ 中保两个真实多项式
$$
\mathscr F_N(v,u)=N(v)+\rho m u^2,\qquad
\mathscr F_P(v,u)=P(v)+\rho u^3,
$$
则 u 分量的同一组合字面为零。故 (26) 也是
$$
3U_BD\mathscr F_N(g,U_B)-2mD\mathscr F_P(g,U_B)=0.
\tag{27}
$$
$\partial_u\mathscr F_P=3\rho U_B^2$ 是旧单位，所以这是同一点实际 Jacobian 的秩一条件，不是选出的某一小子矩阵秩降。它本身不宣告原图为空。

## 6. 完整实际 D 的向量形式

上述比例还可写成保原矩阵的一个紧凑向量源。令
$$
\lambda_m=2m/U_B,\qquad
\mathscr R_B=Dg+2(\mathbf d-f)g-2x\mathbf d
-\lambda_m g^2+2\lambda_m xg.
$$
由 (10) 的真实 P/N，逐项恒等
$$
\boxed{
\frac{2}{3U_B}\mathcal L_B(v)
=\tau\!\left(
[\mathscr R_B+\lambda_mE_B\mathbf1+(4\lambda_m-4)J_B\mathbf1]v
\right).
}
\tag{28}
$$
原 Frobenius 矩阵及其逆为
$$
H_\tau=\begin{pmatrix}a&d&0&0\\d&0&0&0\\0&0&b&0\\0&0&0&c\end{pmatrix},
\quad
H_\tau^{-1}=
\begin{pmatrix}0&d^{-1}&0&0\\d^{-1}&-a/d^2&0&0\\0&0&b^{-1}&0\\0&0&0&c^{-1}\end{pmatrix}.
$$
只用旧 d、b、c 单位。因此 (26)、(28) 还给真正原 D 的全部四坐标：
$$
\boxed{
Dg=\frac{2m}{U_B}g^2+
\left(2f-\frac{4mx}{U_B}\right)g
+2x\mathbf d-2\mathbf d\,g
\quad\bmod\mathcal I.
}
\tag{29}
$$
这里的乘法是原 dual-number 加两个 simple 因子的乘法，D 是同一真实 Gram 的算子。没有将二次项或 Hessian 改为自由变量。

## 7. 厚度、无穷远与下一范围

每个新逆都显示了误差：(7) 支付 H(z)，(8) 支付 B−z，上一稿的逆误差支付 w0/M1。其它分母均为同一旧物理尺度、原基行列式、F_B、U_B、H'_B 或非零有理常数。若在中间普通式中使用字面逆，依各已列 $1-i_s s$ 作有限差幂即可回到未局部化原理想，不删除 nil 层。

全部 R 图与 A/C/Z 无穷远由原 $K_M=S_M^{\mathsf T}KS_M$、真实 Sym5 系数和同一 germ 比例运输；(1)、(15) 保 A² 隔离，(13) 始终是实际 B 一 jet。这里没有把一个自由 R/Z 图或某个常数域根当作全图。

新结果是整个整 marked 三次零面上的 H(z) 单位与原 B 节点完整梯度比例 (26)–(29)。全部其它 P/N、mean、固定 K 位置与真实 A²CZ 条件仍要同时施加；尚不因此断言该面有限或为空。数学程序执行次数仍为 0，所有冻结尾不变。
