# R150：u0 原物理零点的有限六阶 jet、完整 N 平移头单位与普通常数返回

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**准确新增结论。** 在 rank $H=4$、四个约化单位活动点与一个孤立零点、原 $m\ne0$、恰三个不同邻值、完整活动 $K_4$ 的 $u=0$ 原图中，
$$
\boxed{\mathfrak h_*=b-d\alpha\quad\text{是原商中的单位。}}
\tag{1}
$$
这里 $b$ 是已刊内部算子坐标，不是活动点权；$\mathfrak h_*$ 也不是此前共同 mean 头 $4n\beta-c$。

证明使用完整真实十一条 $H$ 与十六条最高方程在零点的前六个系数，以及旧五个真实物理列的显式左逆。有限环 $A[t]/(t^6)$ 中给出全部普通乘子；没有以 reduced 点集、形式解析曲线或无穷级数代替幂零厚度。没有求任意非原参数的偏导。

本篇为纯证明，数学程序、导入、试跑、消元执行均为0次。它与3971七源九十八列的资源停止无关：不恢复该次未返回的四十二列，不声称已经得到其 $z^{14}$ 或纯 $(n,\beta)$ 必要覆盖。

## 1. 原范围、已付单位与引用

使用以下既刊原来源：

1. [完整原五点梯度字典](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)，第1–2节；真实六模式 $K$、五个物理列、全部六 mean、十一 $H$ 与十六最高式保持不变。
2. [原三邻矩插值及准确恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-moment-interpolation-and-sixth-power-collision.md)，第2–3节及其后整碰撞面排除；全部邻值差、$v_i$ 与 $v_i-1$ 具有原来源。
3. [一般三邻完整原矩阵](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-weight-sum-full-original-matrix-and-monic-quadratic-source.md)，第1–4节；保 $\gamma$ 齐次规范、第四点及原 $N(w)$ 恢复误差。
4. [u0 稀疏完整 P/N](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-sparse-true-PN-positive-multiples-and-fourteen-seven-source-interface.md)，第1–3节；尚未施加 $E_D$ 时的十项真实二次矩阵。
5. [整个 u=alpha=0 原 K4 面的普通排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-alpha-zero-entire-ordinary-exclusion.md)，完整第2–5节，blob 2ff0933dc81b1b335589557a79a3a5d7e0c14ac5。

第5项是整个当前 $u=\alpha=0$ 面的十二原式普通单位返回，含唯一纯 $n$ 因子的三重厚度。它支付本图的 $\alpha$；不能把条件图中的其它头或别的支撑分拆单位一并搬来。其实际执行 run46345462013/job141606594358 已刊，本篇只引用其结论，不重算。

记原活动点为 $u_A,u_B,u_C,u_D$，零点为 $w$；权为 $a_A,a_B,a_C,d$，全部为单位且权和为1。以下仍采用
$$
n=1-d,\quad R=2n-1,\quad c=1+2d,\quad
a=-\frac d{2n},\quad \mu=n\alpha+\frac\beta2 .
\tag{2}
$$
原 $n,d,R,z,m,\gamma,\alpha$ 都已付。$a$ 也是内部坐标，不是某个 $a_i$。本篇不反演
$$
b-d\alpha,\qquad J,\qquad a-\mu,\qquad c,
\tag{3}
$$
亦不反演任何未付参数头、乘法范数或判别式。

若某个已付单位是由旧普通证书在原商中支付，本文出现其逆时使用该证书给出的逆像。等价地，可先在该单位的局部化中写有限恒等式，再用旧普通付款乘回。特别 $\alpha^{-1}$ 不增加新的几何开集。

## 2. 固定 K、真实极式与 gamma 尺度

固定原对称非退化形式 $K$，真实物理曲线仍是
$$
v_{\rm hom}(s,t)=(s^5,s^4t,s^3t^2,s^2t^3,st^4,t^5)^{\mathsf T},
\qquad v_{\rm hom}^{\mathsf T}Kv_{\rm hom}=0.
\tag{4}
$$
五个原代表写成
$$
u_i=\gamma_i v_{\rm hom}(s_i,t_i),\qquad
w=\gamma_w v_{\rm hom}(s_w,t_w).
$$
所有 $\gamma_i,\gamma_w$ 及任意两个支撑点的行列式都是原支撑图的单位。所有点，包括无穷远点，都继续保留。

已刊 D 列二次系数 $\gamma$ 是单位。一般矩阵稿以
$$
G=\frac{G_{\rm phys}}{\gamma},\quad
U=\frac{U_{\rm phys}}{\gamma},\quad m=\frac{m_{\rm phys}}{\gamma}
\tag{5}
$$
规范该系数为1。这里无需给原列另选平方根：本篇始终保留真实 $K,u_i,w$，只对数值 Gram 和极式作(5)的齐次缩放。

在 $w$ 的一个原射影局部坐标 $t$ 中选择实际次数五帧
$$
\boldsymbol v(t)=\sum_{j=0}^5\boldsymbol v_jt^j,\qquad
\boldsymbol v(0)=w .
\tag{6}
$$
其六个系数列组成的矩阵
$\mathcal V=[\boldsymbol v_0,\ldots,\boldsymbol v_5]$ 可逆，逆分母仅来自射影坐标变换和原非零帧尺度。例如可用另一个已分离支撑点作无穷远点；只除已付支撑差。此过程包括原 $w=\infty$。

定义同一点上的规范极式
$$
q_i(t)=\frac{K(u_i,\boldsymbol v(t))}{\gamma},
\qquad
\mathcal R(t)=\frac{K(w,\boldsymbol v(t))}{\gamma}.
\tag{7}
$$
它们均为次数至多五的真多项式，且
$$
q(0)=U=2m(v,0),\qquad \mathcal R(t)\in(t^2).
\tag{8}
$$
后式来自(4)的常数及一次自配对恒等，是整个参数环上的恒等，不只是几何点的消失阶估计；允许更高自零阶。

真实两种多项式为
$$
P(Y)=\frac12\tau Y^3-\frac32\tau Y\,\tau Y^2+(\tau Y)^3,
$$
$$
N_{\lambda,J}(Y)
=\frac12\tau((d_{\rm vec}-F1)Y^2)
-\tau Y\,\tau(d_{\rm vec}Y)+F(\tau Y)^2
+\frac14\tau(Y\mathsf D Y).
\tag{9}
$$
$N$ 的全部第四点和二次交叉都在(9)内。原完整方程正是
$$
\mathcal P(t)=P(q(t))+\mathcal R(t)^3,\qquad
\mathcal H(t)=N_{\lambda,J}(q(t))+m\mathcal R(t)^2.
\tag{10}
$$
$\mathcal P,\mathcal H$ 分别有十六、十一条原系数来源。相对未规范原式，(10)均只是乘 $\gamma^{-3}$；没有更换 $K$ 或把自由 Gram 代替真实极式。

## 3. 原矩商与完整 lambda 恢复误差

同一组三个实际邻值满足
$$
v^2=v+e,\qquad ve=z-2znv,\qquad
e^2=-z+zv-2zne,
$$
$$
\tau_\triangle1=n,\quad \tau_\triangle v=\frac12,\quad
\tau_\triangle e=0,\quad
\tau_\triangle(ve)=0,\quad
\xi:=\tau_\triangle(e^2)=-\frac{zR}{2}.
\tag{11}
$$
这里 $u=v_A+v_B+v_C-1=0$。$\xi$ 是旧单位。三点基的行列式和所有评价逆只用已付邻值差，不选择三次多项式的某个根。

式(11)先在原矩理想中使用。其普通误差由矩插值文的
$$
\tau f(v)-\frac{f(0)+f(1)}2
=f_1\rho_1+f_2\rho_2+f_3\rho_3
\quad(\deg f\le3)
\tag{12}
$$
以及同一首一三点多项式的普通余式给出。其中
$$
\rho_1=0,\quad
\rho_2=\frac{E_w}{4m^2},\quad
\rho_3=\frac{2\mathcal C_w+3mE_w}{8m^3}.
\tag{13}
$$
所以稍后在该矩商中得到的有限身份，可逐项沿(12)–(13)回到原零点 mean/最高值；不是从矩商中裸删误差。

记 $N_w^0=N_{\lambda,J}((v,0))$。完整原恢复是
$$
\lambda_0=Ra,\qquad
\lambda-\lambda_0=-\frac{2N_w^0}{zn},
\qquad
\mathcal H(0)=4m^2N_w^0.
\tag{14}
$$
本篇不恢复 $J$，不需施加 $E_D$。

对独立四点函数 $Y$ 定义有限普通差商
$$
Q_\lambda(Y)
=\frac{N_{\lambda,J}(Y)-N_{\lambda_0,J}(Y)}
       {\lambda-\lambda_0}.
\tag{15}
$$
这是多项式的差商定义，不反演 $\lambda-\lambda_0$。在实际 $Y(t)$ 上代入后仍有
$$
N_{\lambda_0,J}(Y)
=N_{\lambda,J}(Y)+\frac{2N_w^0}{zn}Q_\lambda(Y).
\tag{16}
$$
即使 $Y(t)$ 自身由原物理列给出，(16)也成立：先把 $Y$ 当独立变量写普通恒等式，再同点代入即可。

## 4. 稀疏原 P/N 与待付头

对
$$
Y=(x_0+x_1v+x_2e,\ y_D),\qquad X=x_0-y_D,
$$
真实 P 为
$$
\frac{8P(Y)}R
=-4ndX^3-6dX^2x_1-6dzXx_2^2
-6zx_1^2x_2+3zx_1x_2^2+4nz^2x_2^3 .
\tag{17}
$$
恢复 $\lambda=\lambda_0$ 后，
$$
\frac{8N_{\lambda_0,J}(Y)}R
=Y_c^{\mathsf T}\mathcal N Y_c,\qquad
Y_c=(x_0,x_1,x_2,y_D)^{\mathsf T}.
\tag{18}
$$
完整对称阵上三角为
$$
\begin{array}{ll}
\mathcal N_{00}=2cda-4d^2\mu,
&\mathcal N_{01}=cb-2d^2\alpha,\\
\mathcal N_{02}=-cJ+dz,
&\mathcal N_{03}=-4d^2a-2dR\mu,\\
\mathcal N_{11}=0,
&\mathcal N_{12}=zU_{12},\\
\mathcal N_{13}=-d(2b+R\alpha),
&\mathcal N_{22}=zU_{22},\\
\mathcal N_{23}=d(2J-z),
&\mathcal N_{33}=4dn\mu-2dRa,
\end{array}
\tag{19}
$$
其中
$$
U_{12}=(4d-1)a-4nb-2d\beta,\qquad
U_{22}=8nJ-ca-2d^2\alpha+d\beta.
$$
(17)–(19)均由完整(9)展开，并有前引稀疏稿的逐项矩阵来源。这里特别保留
$$
\begin{aligned}
\mathcal N_{00}+2\mathcal N_{03}+\mathcal N_{33}&=0,\\
\mathcal N_{00}+\mathcal N_{03}&=2d(a-\mu),\\
\mathcal N_{01}&=d\alpha+c\mathfrak h_*,\\
\mathcal N_{01}+\mathcal N_{13}&=\mathfrak h_*,\\
\mathcal N_{02}+\mathcal N_{23}&=-J .
\end{aligned}
\tag{20}
$$
这些都是显示矩阵的普通恒等式。最后三行将把所有 $\mathfrak h_*$ 误差显式保留。

## 5. 有限六阶环；不倒未知极式

在原已付局部化及矩商的系数环 $A$ 上，仅使用
$$
\mathcal J_6=A[t]/(t^6).
\tag{21}
$$
由同一原三点评价基，唯一写成
$$
\frac{q(t)}{2m}
=\bigl(A_0(t)+B(t)v+C(t)e,\ D_0(t)\bigr).
\tag{22}
$$
四个系数函数都是次数至多五的多项式；由(8)，
$$
A_0(0)=C(0)=D_0(0)=0,\qquad B(0)=1.
$$
在(21)中准确取有限逆
$$
B^{-1}=\sum_{j=0}^5(1-B)^j .
\tag{23}
$$
它不是在参数环中把整条 $B(t)$ 或某个未知 norm 加入支持。

置
$$
x=\frac{A_0-D_0}{B},\qquad
\zeta=\frac C B,\qquad
y=\frac{D_0}{B},\qquad
r=\frac{\mathcal R}{2mB}.
\tag{24}
$$
于是
$$
x,\zeta,y\in(t),\qquad r\in(t^2),\qquad
Y=\frac{q}{2mB}=(x+y+v+\zeta e,\ y).
\tag{25}
$$
特别 $r^3=r^4=0$ 在 $\mathcal J_6$ 中成立；这是原自极式二重零的有限正幂后果，不把 $r$ 自身设为0。

定义
$$
A_P=-6z+3z\zeta-6dzx\zeta+4nz^2\zeta^2,\qquad
B_P=-6d-4ndx,\qquad c_P=\frac8R,
$$
$$
A_N=2d\alpha+\mathcal N_{00}x
       +4d(a-\mu)y+2\mathcal N_{02}\zeta,
$$
$$
B_N=2zU_{12}-2Jy+zU_{22}\zeta,\qquad c_N=\frac{8m}{R}.
\tag{26}
$$
由(17)–(20)，完整两式为
$$
\boxed{F_P=A_P\zeta+B_Px^2+c_Pr^3,}
$$
$$
\boxed{F_N=A_Nx+B_N\zeta+c_Nr^2
                +2\mathfrak h_*(cx+y).}
\tag{27}
$$
这里 $2\mathfrak h_*(cx+y)$ 尚未删除。

两式的真实原标签准确是
$$
\boxed{F_P=\frac{\mathcal P(t)}{m^3RB^3},}
$$
$$
\boxed{
F_N=\frac{2\mathcal H(t)}{m^2RB^2}
       +\frac{16N_w^0}{znR}Q_\lambda(Y).}
\tag{28}
$$
(23)解释了(28)中每个 $B$ 逆。由(14)，第二项也只是 $\mathcal H(0)$ 的普通已付倍。因此(27)的前六条系数全有实际最高/H系数来源，没有添加外部 mean、任意物理导数或新的节点条件。

## 6. 保完整 h* 误差的一次消去与有限逆

定义
$$
\widetilde F_N=F_N-2\mathfrak h_*(cx+y),
$$
$$
\mathscr L=A_PA_N-B_NB_Px,\qquad
G=A_P\widetilde F_N-B_NF_P.
\tag{29}
$$
直接正乘相减给未删项身份
$$
\mathscr Lx=G-A_Pc_Nr^2+B_Nc_Pr^3.
\tag{30}
$$
在 $\mathcal J_6$ 中，$r^3=0$，平方时 $r^4=0$，所以
$$
\mathscr L^2x^2=G(G-2A_Pc_Nr^2).
$$
再将(27)第一式乘 $\mathscr L^2$，得到完整普通身份
$$
\boxed{
A_P\mathscr L^2\zeta
=\mathscr L^2F_P-B_PG(G-2A_Pc_Nr^2)
\quad\text{于 }\mathcal J_6.}
\tag{31}
$$
没有令 $x^2$、$r^2$ 或任何参数幂零项为零。

设
$$
D(t)=A_P\mathscr L^2,\qquad
D_*=-864d^2\alpha^2z^3.
$$
由(25)–(26)，
$$
A_P(0)=-6z,\qquad A_N(0)=2d\alpha,\qquad
\mathscr L(0)=-12d\alpha z,\qquad D(0)=D_*.
\tag{32}
$$
$D_*$ 仅由旧单位组成。令 $\epsilon=D/D_*-1\in(t)$，则
$$
V=D_*^{-1}\sum_{j=0}^5(-\epsilon)^j,\qquad VD=1
\quad\text{于 }\mathcal J_6.
\tag{33}
$$
(33)是字面的六项多项式，不是未展开的无限解析逆。

为明确每个普通乘子，置
$$
T=G-2A_Pc_Nr^2,
$$
$$
C_P=V(\mathscr L^2+B_PB_NT),\qquad
C_N=-VB_PA_PT,\qquad
C_* =2VB_PA_P(cx+y)T.
\tag{34}
$$
将(29)代入(31)，准确得到
$$
\boxed{\zeta=C_PF_P+C_NF_N+C_*\mathfrak h_*
       \quad\text{于 }\mathcal J_6.}
\tag{35}
$$
所以 $C=B\zeta$ 的全部六个系数都由(28)、(34)–(35)普通返回
$$
C_j\in
\bigl(\mathfrak h_*,[\mathcal P]_0,\ldots,[\mathcal P]_5,
                  [\mathcal H]_0,\ldots,[\mathcal H]_5\bigr)
\quad(0\le j\le5)
\tag{36}
$$
并保留第3节的原矩误差。

式(36)不是从“每个几何点上 $C$ 有六重零”推出。它由显式有限乘子逐系数给出，故任意系数环上的幂零厚度都在内。又实际 $C(t)$ 次数至多五，故这六条就是其全部真实系数。

## 7. 同一物理极式的五列左逆返回普通 1

记三角真实向量
$$
E_*=\sum_{i=A,B,C}a_i e_i u_i,\qquad e_i=v_i^2-v_i .
\tag{37}
$$
由(7)、(11)、(22)，同一个固定 $K$ 给精确身份
$$
\boxed{K(E_*,\boldsymbol v(t))=2\gamma m\,\xi\,C(t).}
\tag{38}
$$
其原因是
$\tau_\triangle e=\tau_\triangle(ev)=0$、
$\tau_\triangle e^2=\xi$。任何先前矩误差按(12)–(13)回填。

令 $\mathbf C=(C_0,\ldots,C_5)^{\mathsf T}$。由(6)、(38)，
$$
E_*=2\gamma m\,\xi\,K^{-1}\mathcal V^{-{\mathsf T}}\mathbf C .
\tag{39}
$$
此处的 $K^{-1}$ 和 $\mathcal V^{-1}$ 都属于真实原六维环境；不把五列 Gram 当作可逆矩阵。

给出所需五列左逆的直接齐次公式。对五个支撑点 $i\in\{A,B,C,D,w\}$，令
$$
\ell_i(s,t)=s_it-t_is.
$$
任意固定选 $j(i)\ne i$。定义次数五齐次式
$$
L_i(s,t)=
\frac{\ell_{j(i)}(s,t)\prod_{k\ne i}\ell_k(s,t)}
{\gamma_i\,\ell_{j(i)}(s_i,t_i)
                 \prod_{k\ne i}\ell_k(s_i,t_i)}.
\tag{40}
$$
把 $L_i$ 视为原六维向量空间上的协向量，有
$$
L_i(u_j)=\delta_{ij}.
$$
全部分母仅为旧尺度和五点支撑差；无需反演 Gram 边、任意 jet 系数或新的行列式。

取
$$
\ell=\sum_{i=A,B,C}e_iL_i .
$$
则
$$
\ell(u_A)=e_A,\quad\ell(u_B)=e_B,\quad\ell(u_C)=e_C,
\quad \ell(u_D)=\ell(w)=0,
$$
$$
\ell(E_*)=\sum_{i=A,B,C}a_ie_i^2=\xi.
\tag{41}
$$
将(39)代入并仅除旧 $\xi$，得到字面普通恒等式
$$
\boxed{
1=2\gamma m\,
   \ell K^{-1}\mathcal V^{-{\mathsf T}}\mathbf C.}
\tag{42}
$$
它给出了将(36)合成为1的最后一行原乘子。

若写
$(\ell K^{-1}\mathcal V^{-{\mathsf T}})_j=\omega_j$，则本篇完整有限表达为
$$
\boxed{
1=2\gamma m\sum_{j=0}^5\omega_j[t^j]\,
 B\bigl(C_PF_P+C_NF_N+C_*\mathfrak h_*\bigr),
}
\tag{43}
$$
在原矩定义商中成立；其中所有量均由(23)、(26)、(29)、(32)–(34)、(40)有限定义。(28)逐项换回真正 $\mathcal P,\mathcal H$，第3节逐项补回原矩误差，便给整个原局部化环中的 ordinary $1$。没有隐含的目标求解、系数拟合或新增运行。

## 8. 幂零、旧付款和全原范围

说明(43)的三个层次：

1. **原矩定义层。** (11)的每个使用均由(12)–(13)及原首一三点关系回填。固定同一三根与同一权，没有任择嵌入。
2. **原 N 恢复层。** 唯一恢复是(14)，其差商在(28)中显式保留；$J$ 自由，未把 $E_D$ 藏入定义。
3. **有限 jet 层。** 截去 $t^6$ 只因为(43)抽取 $0,\ldots,5$ 系数。$r^2$、$\mathfrak h_*$ 及参数幂零均没有被删；只有原自极式保证的 $r^3,r^4$ 在这个有限环中恰为零。

因此在原已付局部化环中，
$$
\boxed{1\in(I_{\rm original},\mathfrak h_*).}
\tag{44}
$$
若(43)中某个旧单位逆最初只在 $I_{\rm original}$ 商内给出，用其既刊普通逆像替换后，差仍是 $I_{\rm original}$ 的普通倍。所有分母只来自已付款的原量，故(44)不是饱和后得到但未乘回的结论。

由(44)把 $\mathfrak h_*$ 的乘子移到左边，即给它在整个当前原商中的普通逆。这里排除的是完整闭面 $(\mathfrak h_*)$，没有把它先约化，也没有用某个字段点集排除取代厚度证书。

## 9. 一个准确几何推论与仍开放范围

本节采用半极化约定 $N_B(X,Y)=\tfrac12\{N(X+Y)-N(X)-N(Y)\}$。在已经恢复原 $N(w)$ 的商中，由(18)–(20)，对真正两个函数
$1=(1,1,1,1)$ 与 $v_0=(v,0)$，
$$
N(1)=N(v_0)=0,\qquad
N_B(1,v_0)=\frac R8\mathfrak h_* .
$$
所以本篇新付款给
$$
N(x1+yv_0)=\frac R4\mathfrak h_*xy,
\tag{45}
$$
即该二维限制是原单位系数的双曲平面。这里没有据此声称完整 $N$ 的其余秩、光滑性或原物理参数图已空。

一般 $u=0$ 的其余真实节点、全部物理位置与全系数条件仍开放；其它三邻分量、四邻图、rank $H=5$ 其它分拆及原不变子空间问题不受本篇扩张。3971只确认形成了四个种子的完整五十六列，其未返回部分仍按实际资源边界保留。本篇(44)来自新增完整物理 jet 来源，不能记作该旧计算的尾部完成。
