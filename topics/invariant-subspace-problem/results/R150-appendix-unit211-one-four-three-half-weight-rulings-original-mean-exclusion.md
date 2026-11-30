# unit211 光滑 (1,4) 型的三个半权 ruling 全闭：真双点 mean、普通 A1 返回与原单位点落曲线

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**已证明；全程纯推导，没有数学程序执行。** 本篇接[单位顶点 quadric 零面及三条半权 ruling 覆盖](R150-appendix-unit211-one-four-unit-vertex-quadric-face-and-original-half-weight-ruling-cover.md)，blob 3081ef4497bce923bb46f377d91c0f630926a6d1。该篇留下的三个例外现在全部由原 mean 与真实 germ 关闭。

准确结论是：在当前 unit211 原 U-atlas、真实四坐标光滑 $(1,4)$ 型上，
$$
\boxed{Q(\mathbf e)=0\quad\Longrightarrow\quad[\mathbf e]\in C_4,}
\tag{1}
$$
其中 $\mathbf e=(1,0,1,1)$。也就是说，$Q(\mathbf e)=0$ 且单位点不在曲线上的整个有限型原图为空，包括其全部幂零厚度。

本篇不把 $Q(\mathbf e)$ 付为全图单位：单位点落曲线的外部残余根关联仍保留，$Q(\mathbf e)\ne0$ 图也仍开放。全图 mean 仅使用原活动支撑及真实 confluent 条件，没有增加参数 $R$ 处不存在的全参数 mean 身份。

## 1. 原四维 Gram、真实 mean 与本篇允许的单位

保留一般双点迹
$$
a=1-b-c,\qquad
\tau(x)=ax_0+x_1+bx_B+cx_C.
$$
原 Gram 的四行为
$$
g_0=(0,0,p,q),\quad
g_1=(0,A_1,r,s),\quad
g_B=(p,r,0,t),\quad
g_C=(q,s,t,0).
\tag{2}
$$
这里 $g_1$ 是原 dual-number 一阶系数，绝非一个额外的简单点。

记
$$
u=bp+cq,\quad d_1=A_1+br+cs,\quad
X=ap+r+ct,\quad Y=aq+s+bt,
$$
$$
d=(u,d_1,X,Y),\qquad 2f=\tau(d).
$$
按原定义直接有
$$
\boxed{2f=A_1+2bX+2cY-2bc\,t.}
\tag{3}
$$
四条真 mean 是
$$
\begin{aligned}
E_0&=\tau(g_0^2)-2\tau(dg_0)-2u^2+4fu,\\
E_1&=2\tau(g_0g_1)-2\tau(dg_1)-4ud_1+4fd_1,\\
E_B&=\tau(g_B^2)-2\tau(dg_B)-2X^2+4fX,\\
E_C&=\tau(g_C^2)-2\tau(dg_C)-2Y^2+4fY.
\end{aligned}
\tag{4}
$$
尤其 $E_1$ 的二次 dual 项是 $-4ud_1$，没有使用已撤回的 $-2d_1^2$ 定义。

当前 [原 U-atlas](R150-appendix-essential-four-unit-two-plus-one-plus-one-original-U-value-atlas.md)，blob bb166f1adf08d13bf28ce9badaf4ed7d16123a21，已付
$$
bc\,p\,q\,(p-q)\ne0.
\tag{5}
$$
原活动 value 尺度与一阶 germ 尺度也均为旧单位。下文不预先反 $A_1,r,s,t,a,b-c$ 或任何新的 mean 头。

## 2. 四截 ruling 的真 germ 必须付 A1 单位

这是本篇把新几何图接回原 Gram 的关键，不能改用裸 $k'_A$。

记固定六模式曲线为 $v(z)$，固定原可逆配对为 $K$。在 $A$ 所在的一个局部参数图中，真实两个活动向量是
$$
w_0=\gamma_Av(A),\qquad
w_1=\alpha_Av(A)+\beta_Av'(A),
\qquad \gamma_A\beta_A\ \text{为旧单位}.
\tag{6}
$$
参数无穷远时改用 $1/z$ 的真实一阶 germ，等式形式相同；$\beta_A$ 的变化只乘可逆过渡因子。定义真实 polars
$$
q_j(z)=K(w_j,v(z)).
$$
固定核的自极二重性给
$$
q_0(A)=q_1(A)=0,\qquad
\boxed{A_1=K(w_1,w_1)=\beta_Aq'_1(A).}
\tag{7}
$$
等式 (7) 保留 $\alpha_A$ 的 value 加项：它之所以消失，是 $q_1(A)=0$，不是人为把 $\alpha_A$ 设零。

前篇的三条例外 ruling 分别有以下两条真实线性方程：

| ruling | 两个限制截面 | 第二截面在 $A$ 的值 |
|---|---|---|
| $\langle\mathbf e,e_B\rangle$ | $q_1,\ q_0-q_C$ | $-q/\gamma_A$ |
| $\langle\mathbf e,e_C\rangle$ | $q_1,\ q_0-q_B$ | $-p/\gamma_A$ |
| $\langle\mathbf e,e_B+e_C\rangle$ | $q_1,\ q_B-q_C$ | $(p-q)/\gamma_A$ |

每条 ruling 与 $(1,4)$ 曲线的拉回是长度四除子 $G_4$。设第二截面为 $j$，则有完整二元除法
$$
q_1=G_4\ell_1,\qquad j=G_4\ell_2,
\tag{8}
$$
$\ell_1,\ell_2$ 为一次式。表中右栏均为旧单位，因此 $G_4(A)$ 与 $\ell_2(A)$ 都为单位；$q_1(A)=0$ 遂给
$$
\ell_1=\kappa a_A,\qquad q_1=\kappa a_A G_4.
\tag{9}
$$
其中 $a_A$ 是在当前局部参数上取 $z-A$ 的齐次一次式。

这里 $\kappa$ 也有普通旧单位来源。记 $\mathbf c(F)$ 为五次式系数列，固定线性泛函
$$
\mathcal T_A(F)=(e_1^{\mathsf T}-A e_0^{\mathsf T})K^{-1}\mathbf c(F).
$$
由 $v(A)=(1,A,\ldots)$ 及 (6) 得
$$
\mathcal T_A(q_1)=\beta_A.
$$
所以令 $T_G=\mathcal T_A(a_AG_4)$，有
$$
\boxed{\kappa T_G=\beta_A.}
\tag{10}
$$
再由 (7)、(9)
$$
A_1=\beta_A\kappa G_4(A).
$$
若表中相应原配对记为 $\epsilon\in\{-q,-p,p-q\}$，即
$\gamma_Aj(A)=\epsilon$，得到显式普通付款
$$
\boxed{
A_1\,\gamma_A\ell_2(A)T_G=\beta_A^2\epsilon.
}
\tag{11}
$$
右边全为 (5)–(6) 的旧单位。因此三条 ruling 上的 $A_1$ 都是原图单位。在无穷远图，同步反序六个系数并运输 $K^{-1}$，用最后两项对应的线性泛函；这仍是同一固定原配对的一次可逆基变换。

(8)–(11) 用完整四次除子，不要求其根互异。局部参数和线丛平凡化覆盖无穷远，变换只乘旧尺度及 chart 单位。没有在任何一步把一个未知四次式范数倒置。

## 3. b=1/2、dB=2f 上的两条紧凑真 mean 关系

现在先取
$$
b=\frac12,\qquad a=\frac12-c,\qquad \ell=1-a=\frac12+c.
\tag{12}
$$
暂写 $A=A_1$。前篇由原 $N|_{\langle\mathbf e,e_B\rangle}=0$ 得
$$
\Delta:=X-2f=0.
\tag{13}
$$
这是原极化
$$
N(\mathbf e,e_B)=\frac14\Delta
$$
的准确来源。

为先显示核心，暂在 $E_0=\Delta=0$ 中。由 (3)–(4)：
$$
A=c(t-2Y),\qquad X-Y=p-aq.
\tag{14}
$$
置 $h=A/(cq)$，这里只除原 $cq$ 单位。则
$$
Y=\frac{t-qh}{2},\qquad
s=-\frac{qh}{2}-aq,
$$
$$
X=Y+p-aq,\qquad
r=at-\frac{qh}{2}+(1-a)p-aq.
\tag{15}
$$
直接按真 (4) 展开，得到
$$
E_B=A(t-p)-2cqr,
$$
$$
\boxed{E_1=E_B-cq^2J,\qquad
E_C=\frac{E_B}{2c}-q^2K_0,}
\tag{16}
$$
其中
$$
J=h^2+3\ell h+2a^2,\qquad
K_0=\ell h+2a^2.
\tag{17}
$$
例如 (16) 的 $E_1$ 展开只用
$$
\tau(g_0g_1)=\frac{pr}{2}+cqs,\qquad
\tau(dg_1)=uA+\frac{Xr}{2}+cYs,
$$
及真 dual 项 $-4ud_1$。因此该式与旧错误紧凑 $R_2$ 无依赖。

最后一个普通恒等式是
$$
\boxed{\ell J-(\ell+h)K_0=4ch.}
\tag{18}
$$
其验证只需 $\ell+a=1$、$a-\ell=-2c$：
左边等于 $2h(\ell^2-a^2)=4ch$。

由 (16)–(18)，在当前原商中
$$
\boxed{
8c^2q^2A
=(cq\ell-A)E_B-2cq\ell E_1
+2c(cq\ell+A)E_C.
}
\tag{19}
$$
所以三条真 mean 已迫 $A_1=0$，与 (11) 的单位矛盾。

## 4. 未取 E0 或 Delta 商的完整普通返回

本节把 (19) 的全部误差保回原方程，不以“模若干关系”代替来源。

仍只取 (12)，令
$$
R=X-Y-p+aq,\quad
\Delta=X-2f,\quad
V=p+t-2X,\quad h=\frac{A}{cq}.
$$
由原定义准确有
$$
\boxed{E_0=2cqR-2u\Delta,\qquad
A=c(t-2Y)-\Delta.}
\tag{20}
$$
原 (4) 分别给
$$
E_B=A(t-p)-2cqr+\Delta V,
$$
$$
E_1-E_B=-cq^2J+2R(A+cs)-\Delta Z_1,
\quad
Z_1=\frac Ac+aq+V+2d_1,
$$
$$
E_C-\frac{E_B}{2c}
=-q^2K_0-\frac AcR+\frac{2a}{c}(Y-q)\Delta.
\tag{21}
$$
所有变量都在 (2)–(4) 的同一原 Gram 内；没有令 $X,Y,A,f$ 独立而忘记 (3)。

定义以下普通多项式：
$$
M_R=2A^2+6cq\ell A+4c^2q\ell s,
$$
$$
\begin{aligned}
M_\Delta={}&-2q\ell A-2acq^2\ell
-2cq\ell(V+2d_1)\\
&-4a(cq\ell+A)(Y-q),
\end{aligned}
$$
$$
\mathcal S=(cq\ell-A)E_B-2cq\ell E_1
+2c(cq\ell+A)E_C.
\tag{22}
$$
逐项合并 (18)、(21) 即得
$$
8c^2q^2A=\mathcal S+R M_R+\Delta M_\Delta.
\tag{23}
$$
再用 (20) 消去 $R$，得到完全不含新分母的原返回：
$$
\boxed{
16c^3q^3A
=2cq\,\mathcal S+M_RE_0
+\Delta(2uM_R+2cqM_\Delta).
}
\tag{24}
$$
因此 $A_1$ 的付款只用原四 mean、$N(\mathbf e,e_B)$ 与旧 $cq$。结合 (11)，在明确保留 $N|_L=0$ 的本关联图内得到完整 ordinary 单位身份；无需引入 $\lambda,h,k$ 的任一旧特图。对最初未添线限制系数的全原图，前篇首先给逐几何点的必要性，本篇第 6 节再作整个空图的有限型下降；没有假称已将 $\Delta$ 写成未展开的全梯度指定次幂组合。

## 5. c=1/2 与总半权 ruling

交换原简单点 $B,C$，同时交换
$$
b\leftrightarrow c,\quad p\leftrightarrow q,\quad
r\leftrightarrow s,\quad X\leftrightarrow Y
$$
并保 $A_1,t$ 不变，(24) 给 $c=1/2,\ Y=2f$ 上的同一个普通 $A_1$ 返回。第二条 ruling 的 (11) 以旧 $p$ 付款，因此此面也整闭。

最后取第三条 ruling。前篇从完整原 $N$ 得
$$
b+c=\frac12,\qquad t=0,\qquad S:=bX+cY=f.
\tag{25}
$$
原迹公式 (3) 直接给
$$
\boxed{A_1=2(f-S)+2bc\,t.}
\tag{26}
$$
所以本面同样 $A_1=0$。第三条 ruling 的 (11) 只用原 $p-q$，故与 (26) 矛盾。

这一步没有借旧 $t\ne0$ 结论，没有将 $b+c=1/2$ 自动送入旧 Phi、W、S0/Lt0、$a_{\rm tr}=0$ 或等权图；原身份 (26) 本身已经足够。

三个半权交面也已覆盖：每一条可能的 ruling 都有独立的 (11) 与对应普通 mean 返回，不按权重点的支集任意选择一个方向而遗漏其它。

## 6. 整体下降与仍保留的真实关联

前篇证明：在每个代数闭特征零几何点上，
$$
Q(\mathbf e)=0,\quad E\notin C_4
$$
迫某个四截 ruling 为本篇三条之一。第 2–5 节逐条给原矛盾。因此这个原 $(1,4)$ 几何图没有几何点。

用前篇明确的有限型 $(1,4)$ atlas，反旧尺度、$\det K$、Segre 变换和 $\operatorname{Res}(F,G)$；有限个参数 chart 覆盖全部无穷远。若该图的代数非零，极大理想经 Zariski 引理给一个代数闭特征零点，与上段矛盾。故整图为零环，非约化厚度也全部消失。这是整个空图的合法下降，不声称可以在任意非平坦增厚上无代价地选择 ruling 截面。

结论 (1) 后仍必须保留：
$$
q(R)=\kappa\mathbf e,\qquad
R\notin\{A,B,C,Z\},\qquad
m_Z\gamma_Z^2 a_Z(R)^4h(Z,R)^2=0.
\tag{27}
$$
其来源、$R$ 的唯一性与原参数尺度均在前篇 §7。没有把平方厚度擅自改成 $h(Z,R)=0$；没有把这里的平滑 $(1,4)$ 点误称为 cusp 或套用一般分歧位置有限性。

本篇的真正新增结果是三条半权 ruling 在原完整 mean 下全部排除，以及 (24) 的明确 ordinary 返回。未执行新的消元、矩阵或 gcd 算法；所有 Hcal、二十列和常数域冻结尾维持原状态。整个 unit211 与普通 Hilbert 空间不变子空间问题仍未完成。

