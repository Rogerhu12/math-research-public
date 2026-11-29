# R786（三阶正文独立重构）　真实双核的三阶兼容与一次固定的两谷材料选择

本文件是在原本地 R786 草稿不可读之后依据原公式独立重构的正文。原论文 SHA256 为 c8320fc6c8af39fb3469e0ad96186ecb9d99b002aba05744b268989fd1d4eb3c；原两消费者 SHA256 为 3732c0368fde2747f095e60c9617a4d5c94bccb5d0ff6d0f4504efbe6df6c292 和 ee72513f6848f3520ddf042081cdcc23d46f8c16f77eb9755c6f61b17cfd76a6。本稿不沿用这些字节身份，未执行科学评估。所用旧数据为 R759 真实两材料参数的严格共同根、R771 真实物理倍数及 R780 的二阶边界场。R780 自然结果已严格分离第 4、5 模，原第 6 模包含零。在全二阶场可用前，下面的实三阶载荷仍是条件定义，不能用一张任意近似的二阶面取代。

## 1　由全部三个真实 Gram 方程得到可积分的三阶投影

记 $X_0=r e_r+Z(r)e_z$，$W=Z'>0$，$m^2=1+W^2$。写
$$
 X=X_0+\epsilon D+\epsilon^2 P+\epsilon^3 V+O(\epsilon^4).
$$
不插额外阶乘。$D$ 是 R780 同一实际规范的两条匹配射线；零物质相位约定为高度 $-a_2 f_2\sin(2\varphi)-a_3 f_3\sin(3\varphi)$。$P$ 是同一幅和同一世界框架下含真实帽心与转角的二阶边值解。第三阶向量 $V=u e_r+v e_\varphi+h e_z$ 的实物三方程是
$$
 u_r+Wh_r=A,\quad rv_r+u_\varphi-v+Wh_\varphi=B,\quad u+v_\varphi=C,
$$
其中
$$
 A=-D_r\cdot P_r,\qquad B=-D_r\cdot P_\varphi-P_r\cdot D_\varphi,\qquad
 C=-D_\varphi\cdot P_\varphi/r .
$$
这些是固定材料下展开三 Gram 的真实世界内积。要重用物理六迹，$C_r$ 可直接取
$$
 C_r=-(D_{r\varphi}\cdot P_\varphi+D_\varphi\cdot P_{r\varphi})/r+
                         D_\varphi\cdot P_\varphi/r^2 .
$$
不对三阶未知量作差分，不将峰值、merit 或单个局部旋度当成这些量。

对 $j\ge2$，投影径向与高度为 $-u_j\sin(j\varphi),-h_j\sin(j\varphi)$，周向为 $v_j\cos(j\varphi)$。相应 $A_j,C_j$ 取负正弦系数，$B_j$ 取正余弦系数。则 $u_j+jv_j=C_j$，$u'_j+Wh'_j=A_j$，$rv'_j-ju_j-v_j-jWh_j=B_j$。消去周向量并微分径向式得
$$
 N_j=r C'_j-C_j-rA_j-j B_j,\qquad
 (j^2-1)u_j=N_j+W(rh'_j-j^2h_j),
$$
$$
 (Wh'_j)'-\frac{j^2 W'}r h_j
   =\frac{(j^2-1)A_j-N'_j}{r}.
$$
对 $j=2,3$ 逐一乘原全域非零齐次物理线 $f_j$，以真实 $dr$ 从内帽积至外帽。带高阶刚体姿态的有界 $h_j,h'_j$ 与真 $f_j,f'_j$ 在端给 $[W(f_jh_j'-f_j'h_j)]_a^b=0$，$[f_jN_j/r]_a^b=0$。故固定原材料上两个真实相容载荷为
$$
 K_j=\int_a^b\left[\frac{(j^2-1) f_j}r A_j+
                  \left(\frac{f'_j}r-\frac{f_j}{r^2}\right)N_j\right]dr .
$$
它们须为零。这是固定相位的两真实标量；若同时释放不受反射限制的两种角奇偶，须对相应独立正余弦投影各自支付方程。

## 2　真实中央双参数的有号响应

另可联合选一次材料而后固定。取两谷 $v=v^*+\epsilon^2 d$，展开围绕各组 $v$ 自己的轴对称等距件。这样源度量变化及轴对称参照的变化同阶配对。设 $w=\sum_p d_p\partial_{v_p}W$。两个真实中央切口外 $w=0$，同一个中峰 $r_c=.145$ 处 $w=0$；该处 $s_c=.56/\sqrt{1-.56^2}$ 固定。$a_j f_j$ 的一阶线性方程额外贡献三阶 $a_j[(w f_j')'-j^2 w'f_j/r]$。与同一 $f_j$ 配对并分部积分得
$$
 M_{jp}=\int_a^b \partial_{v_p}W\left[(f'_j)^2-j^2(f_j^2/r)'\right]dr,\qquad
 0=K_j+a_j\sum_p M_{jp}d_p.
$$
R759 的实际项目方向为 $z=s_c f/v_{\rm ray}$，$v_{\rm ray}=W(r f'-j^2f)$，两模在实中峰共同使用原第 1 项目轴。对原内侧单元归一 $f(\mathrm{cut}_-)=1$，令 $v_{-,j}$ 是已付的真实内线末值；外侧以其有号倍率配到同一物理线。$\det[(f,Wf'),\partial(f,Wf')]$ 的增量为 $\int\partial W[(f')^2-j^2(f^2/r)']$。中峰处 $f\,\partial v_{\rm ray}-v_{\rm ray}\,\partial f=r_c\det[(f,Wf'),\partial(f,Wf')]$。所以若 $J_{jp}=\partial_{v_p}(z_--z_+)$ 用原物理谷参而非编码百分之一，则
$$
 M_{jp}=-\frac{v_{-,j}^2}{r_c s_c}\,J_{jp}.
$$
原 R759 严格根收缩门给这同一真 $J$ 非奇异；原物理归一的两个 $v_{-,j}$ 都离零。对非零 $a_2,a_3$，三阶调谷向量唯一，
$$
 d=J^{-1}\operatorname{diag}_{j=2,3}
                  \!\left(\frac{r_c s_c}{a_jv_{-,j}^2}\right)K.
$$
要给其数值，必须先给同一 $P$ 在两真帽及整个中央的 $K$ 包围。$d$ 是材料设计的三阶兼容响应，不是已建等距族的一条随时间换材料的轨迹。

## 3　取得真实载荷所需的全部数据和帽端余量

在旋转基中 $D_j$ 的高度和径向分别为 $-f_j\sin j\varphi,-U_j\sin j\varphi$，周向为 $-(U_j/j)\cos j\varphi$，其中 $U_j=W(rf'_j-j^2 f_j)/(j^2-1)$、$U'_j=-W f'_j$。内外均采用各自已付的同一全域射线。固定世界坐标的 $D_{r\varphi},D_\varphi$ 可从上述有限 Fourier 多项式作准确材料角导。$P_r,P_\varphi,P_{r\varphi}$ 必须由同一二阶世界实物六迹取出；以 $X+iY$ 编码水平分量时，世界内积是 $\mathrm{Re}(H_1\overline{H_2})+Z_1Z_2$，故复共轭会反转谐波下标。三阶数值读取应在每个真径子胞上先做这些有限 Fourier 乘积，再按 $\int dr$ 累各自有号项。不同来源计算到的同一侧末迹只能取交，不能调参使其相合。

两条真帽上，刚平移不影响上述导数，二阶刚转对 $P_r,P_\varphi,P_{r\varphi}$ 有实际、有界的世界项。R776 的真实非齐稳定特解和高模齐次解需按 R780 同一真实二边系数接到自己的切口；不能把未知的齐次幅置零。两端的准确高模切口为
$$
 y_j=\frac{L_- U_+-L_+ U_-}{\Delta_j},\qquad y_j=(f_j^{(2)},WH_j^{(2)}).
$$
对应的齐次末幅连同两侧 $j=1$ 的定积分、$\theta_2,C_x,C_y,C_z$ 一并进入该帽的二阶 $P$。在某一真实深 $N$ 以后，若已认证有限帽界给 $|P_r|+|P_\varphi|+|P_{r\varphi}|\le C_P$（包括刚转），并给各物理低线和 $D$ 的真锥常数，R776 的稳定界 $|f_j|+|D_\varphi|\le C\gamma^\ell$、$|f'_j|+|D_r|+|D_{r\varphi}|\le C(2\gamma)^\ell$ 可用于第 $N+\ell$ 胞。以 $r\ge a$ 代入上节逐项得 $|A_j|+|N_j|\le C'(2\gamma)^\ell$。因此两种有号积分密度的绝对值皆不超过该帽真实首界乘 $(2\gamma)^{2\ell}$，真实胞长再乘 $2^{-\ell}$，无限未展尾受首胞界的 $(1-2\gamma^2)^{-1}$ 倍控制。有限住的全部正、负胞须以其真位置和父级实际费用逐一进入，两个帽的 $C_P$ 不可互借。旧 R780 中央真域未含该帽的全纪录。若只取得中央载荷或只知 $\Delta_6$ 的包围含零，严格的完整 $K$ 与 $d$ 仍未交付。

这一级处理真实二阶面所施加的三阶两低模约束。高阶的有限逻辑可在每一新材料阶重新配对，但各阶收敛、完整帽标与所有高模/三周期均另有条件。R797 若先通过保两实际切口的小材料改变取得 $\beta\ne0$，本节的原中央 $J$ 继续使用；若又作 R795 全径选材，则相应物理谷参导要在新材料核实其同一非奇异延续，不使用旧区间数冒作新数。材料最终只选一次，宏观相位应由同一真实有限件的转相产生。
