# unit211 单活动余根 H(A)=0 的原双点 Gram 头零面：真实 dual 双零、整四次常数核与至多九十六维标记位置环境

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；没有数学程序执行。** 当前仍是固定原 $K$、真实 $2A+B+C$、光滑 $(1,4)$ 型、单位点原像 $R$、精确二重 ruling 的同一原图。本篇加入
$$
H(A)=0,\qquad \mathfrak r=G_{11}=0,
\tag{1}
$$
其中 $\mathfrak r$ 是真实双活动一阶向量的自配对，不是投影分歧条件。

新的原位置限制是：$A$ 只余 $2,-6$；$R$ 落在两个显示的整个四次代数中；余二次的另一个根由同一原极式的线性余商唯一恢复。进一步接原零列、整相位和实际四列后，全部有标记位置通过一个有限 $\mathbb Q$-代数，其长度至多
$$
\boxed{8\cdot3\cdot2\cdot2=96.}
\tag{2}
$$
这是规范位置数据的有限环境，不是完整临界商长度。全部原 $P/N$、mean、物理尺度、未付位置头及所有常数重数继续保留。本篇不声称 (1) 整面为空。

## 1. 已刊来源与实际原对象

使用：

- [精确二重 ruling 与双余位置核](R150-appendix-unit211-one-four-external-unit-point-ruling-contact-classification-and-double-residual-position-core.md)，blob 4f4261aa4a1ffd99e6313e23381f521b56f47685；
- [第二原中心与 canonical quartic pencil](R150-appendix-unit211-one-four-double-contact-second-original-center-phase-descent-and-third-contact-position-model.md)，blob c43abc1d8415df4ab1ca01ef0589f3000767de85；
- [三种活动余根的前两条普通排除](R150-appendix-unit211-exact-double-ruling-active-residual-A-B-A-C-original-collision-exclusion.md)，blob 8b0328b6863636c22d7c389dbd661994699b132d；
- [B、C 余根整排除及活动交模](R150-appendix-unit211-exact-double-ruling-B-C-residual-original-exclusion-and-cyclic-active-intersection-module.md)，blob 3e6458d55ce1116f9086c3909d5c8ed3f5a179a2；
- [光滑 (1,4) 型排除 A=0、∞](R150-appendix-unit211-smooth-one-four-type-excludes-zero-infinity-double-activity.md)，已刊 blob cd382a24b78a82a0731541b319d63b3f24e4acd8；
- [原 double germ、秩九十六位置稿](R150-appendix-unit211-original-double-activity-tangency-and-entire-rank-nine-sixteen-position-cover.md)，已刊 blob cacc66dcb93b29656c8c0b3f777f952b55c01a51，本篇仅引用其 §7(22)–(23) 的固定 $K$ 多项式身份。该旧稿的双尖点假设与本篇不同，其 $B,C$ 恢复不在这里调用。

原齐次列是
$$
v(X,Y)=(Y^5,XY^4,X^2Y^3,X^3Y^2,X^4Y,X^5)^{\mathsf T}.
$$
真实两个双活动向量为
$$
w_0=\gamma_Av(A),\qquad
w_1=\alpha_Av(A)+\beta_Av'(A),
\qquad \gamma_A\beta_A\text{ 为原单位}.
\tag{3}
$$
保全部 value 加项 $\alpha_A$。记
$$
k_A(T)=K(v(A),v(T)),\quad
\dot k_A(T)=K(v'(A),v(T)),\quad
Q_1(T)=K(w_1,v(T)).
$$
因此
$$
Q_1=\alpha_A k_A+\beta_A\dot k_A.
\tag{4}
$$
无穷远使用实际局部参数和相应线丛平凡化，不把 $v'(A)$ 当成另一简单点。

## 2. H(A)=0 迫真实 dual 极式在 R 双零

在适配 $R=[1:0]$ 的实际 chart，保持同一 $K$ 的同步运输：
$$
\mathbf q=(XF,YF,XY^2H,Y^3H),\quad
\mathcal U=YV,\quad V=F+HW,\quad
\mathbf q(R)=\kappa\mathbf1.
\tag{5}
$$
$F=F_{\rm can}$；$F(R),H(R),\kappa$ 及 quartic pencil 无基点 resultant 均为既刊单位。原 $R-A$ 差也是单位，故 $A$ 在此 chart 有限。

真实 dual 坐标泛函在全单位 $\mathbf1$ 上取零，所以 (4) 在此实际四列中准确写为
$$
Q_1=Y\{\alpha F+YH\ell\},
\tag{6}
$$
$\ell$ 是一次式。这里 $\alpha$ 是 ruling 展开的系数，与 (3) 的 $\alpha_A$ 区别明确。

固定核的自极二重性给 $Q_1(A)=0$。令
$$
I_F(T)F(T)+I_H(T)H(T)=1
$$
为既刊实际无基点普通身份。在 $Y(A)=1$ 的平凡化中，
$\alpha F(A)+H(A)\ell(A)=0$，故全程不先除 $F(A)$：
$$
\boxed{\alpha=H(A)\{I_H(A)\alpha-I_F(A)\ell(A)\}.}
\tag{7}
$$
于是 $Q_1(R)=0$ 恒成立，而它在 $R$ 的真实一次 jet 也是 $H(A)$ 的普通倍数。特别，(1) 上
$$
\boxed{Q_1=a_R^2H\ell}
\tag{8}
$$
成立，所有省略的尺度都是相应 chart 的原单位。式 (7) 是本篇新增的 dual 双零来源；没有把它换成旧双尖点的分歧方程。

在原坐标的任一 $R$-chart，对 (4) 取目标参数导数并消去 value 加项：
$$
\boxed{
k_A(R)Q_1'(R)-k_A'(R)Q_1(R)
=\beta_A\{k_A(R)\dot k_A'(R)-\dot k_A(R)k_A'(R)\}.
}
\tag{9}
$$
左边由 (7) 普通返回 $H(A)$。jet 换图只乘可逆因子并加 $Q_1(R)$ 的倍数，因此 (9) 完整覆盖 $R=\infty$；尚未在这里删除该点。

## 3. 原 Gram 头与 A=0、∞ 的普通付款

固定原核给
$$
K(v(A),v(A))=K(v'(A),v(A))=0,
$$
$$
\boxed{
\mathfrak r=\beta_A^2K(v'(A),v'(A))
=-2\beta_A^2A^2(A+6)(A-2)
}
\tag{10}
$$
在有限 chart 成立。其齐次曲率截面为
$-2X^2Y^2(X+6Y)(X-2Y)$。因此 $\mathfrak r=0$ 的全部原位置包含
$0,\infty,2,-6$，前两者各带二重因素，不能先删除。

旧 (1,4) 型稿已经准确排除 $A=0,\infty$ 的几何点。为使本篇在实际 quartic-pencil atlas 上保普通厚度，补如下同一来源的普通论证。

设 $k_A,\dot k_A$ 在实际四维空间
$\langle XF,YF,XG,YG\rangle$ 中写成
$$
k_A=l_0F+l_1G,\qquad
\dot k_A=m_0F+m_1G,\qquad
\Delta=l_0m_1-l_1m_0,
\tag{11}
$$
所有 $l_i,m_i$ 为一次式。实际 frame 是可逆的，$F,G$ 保整个无基点 resultant 单位。

在 $A=0$，既刊原式为
$$
k_0=X^3\,X(5Y-X),\qquad
\dot k_0=X^3(-32Y^2+5XY-X^2).
\tag{12}
$$
两二次余式的 resultant 为 $1024$：在有限 chart 第一式为
$T(5-T)$，其两个根 $0,5$ 上第二式均为 $-32$，并保原最高系数。因此其固定四阶 Sylvester 矩阵在 $\mathbb Q$ 上可逆。

由 (11)，$X^3$ 同时除 $\Delta F$、$\Delta G$。在 $Y=1$ 的实际 chart 及任意原系数环 $\mathcal A$ 上，进入 $\mathcal A[X]/(X^3)$。原无基点 resultant 的普通 Bézout 身份在此商中给 $F,G$ 的单位组合；因此 $\Delta F=\Delta G=0$ 严格迫 $\Delta=0$。因为 $\deg\Delta\le2$，这就是未取商多项式的全部系数为零，不使用逐点秩或含 nil 环的 UFD 论证。

令 (12) 的两二次余式为 $F_2,G_2$。再由
$m_1k_0-l_1\dot k_0=0$ 和 $-m_0k_0+l_0\dot k_0=0$，只取消单项式 $X^3$；单项式在任意多项式系数环上均不为零因子。于是
$$
m_1F_2-l_1G_2=0,\qquad -m_0F_2+l_0G_2=0.
$$
固定四阶齐次 Sylvester 逆分别迫两组一次系数全零，即
$l_0=l_1=m_0=m_1=0$。将其返回 (11)，(12) 的固定单位系数 $-1$ 给普通 $1$。四阶逆只有非零有理常数分母。

在 $A=\infty$，换真实局部 chart 后
$$
k_\infty=-Y^3\,Y(X+Y),\qquad
\dot k_\infty=5Y^3(X^2+XY+Y^2).
\tag{13}
$$
除旧常数 $-1,5$ 后两个二次余式在 $X=1$ chart 的 resultant 为 $1$。同一三次整除、四阶 Sylvester 返回逐字成立。换图的矩阵行列式与线丛尺度都是原单位。

以上每步只用原 (11)、实际无基点 Bézout、固定四阶 adjugate 及普通短除。因此在本篇实际 (1,4) atlas 内，$A=0,\infty$ 两面有普通单位返回。这不对其它 quadric 类型作任何付款。

在 (10) 中据此支付 $A$ 与有限 chart 尺度，得到
$$
\boxed{(A-2)(A+6)=0.}
\tag{14}
$$
两个因子差为 $8$，故其整 CRT 准确保为 $A=2$ 与 $A=-6$ 两分量；没有按支集丢弃额外 nilpotent。

## 4. 新原双零回乘与两个整个四次代数

沿用旧固定 $K$ 身份，写
$$
k_A(T)=(T-A)^2S_A(T),\qquad
\dot k_A(T)=(T-A)^2R_A(T).
$$
全部四个三次为
$$
\begin{aligned}
S_2&=-3T^3+23T^2-40T+12,&
R_2&=-T^3+21T^2-56T+20,\\
S_{-6}&=5T^3+95T^2+456T+396,&
R_{-6}&=-T^3-43T^2-296T-300.
\end{aligned}
\tag{15}
$$
已刊的普通乘法是
$$
S_AR_A'-R_AS_A'=8C_A,
$$
$$
\begin{aligned}
C_2(T)&=5T^4-32T^3+74T^2-52T+16,\\
C_{-6}(T)&=15T^4+256T^3+1478T^2+2868T+2448.
\end{aligned}
\tag{16}
$$
本篇不重新求它们的 gcd、因子或根。

将 (15)–(16) 代入新的原 source (9)，得到
$$
\boxed{
8\beta_A(R-A)^4 C_A(R)
=k_A(R)Q_1'(R)-k_A'(R)Q_1(R).
}
\tag{17}
$$
$\beta_A,R-A$ 均为原单位，右端按 (7) 返回 $H(A)$。所以整个 (1) 图通过常数代数
$$
\boxed{
\mathbb K=
\mathbb Q[R]/(C_2/5)
\ \times\
\mathbb Q[R]/(C_{-6}/15),\qquad
\dim_{\mathbb Q}\mathbb K=8.
}
\tag{18}
$$
两边的所有根和全部原重数均保留。

两个齐次四次在无穷远的值分别为 $5,15$，都是单位，因此其原关系已排 $R=\infty$；在这一付款之后才使用 (18) 的仿射坐标。已刊 §7 的六个特值同时给 $R$ 不落 $0,2,-6$，但不将这些事实误读成 $R$ 是旧第二尖点。

还需下文使用的一个短普通付款：
$$
C_2(-1)=179,\qquad C_{-6}(-1)=817.
\tag{19}
$$
令 $Q_A(R)=[C_A(R)-C_A(-1)]/(R+1)$，则
$(R+1)Q_A=C_A-C_A(-1)$。因此 $R+1$ 在整个 (18) 中是单位，不依赖任何因子分解。

## 5. 原极式的完整线性余商恢复 H 的另一根

由真实单位点条件，
$\gamma_A k_A(R)=\kappa$，故 $S_A(R)$ 是原单位。定义不含新分母的三次
$$
K_{A,R}(T)=S_A(R)R_A(T)-R_A(R)S_A(T)
=k_3T^3+k_2T^2+k_1T+k_0.
$$
(16) 给
$$
K_{A,R}(R)=0,\qquad K_{A,R}'(R)=8C_A(R).
$$
首一普通短除因而有完整身份
$$
\boxed{
K_{A,R}(T)
=(T-R)^2\Lambda_{A,R}(T)+8C_A(R)(T-R),
}
$$
$$
\boxed{\Lambda_{A,R}(T)=k_3T+k_2+2Rk_3.}
\tag{20}
$$
整个线性式保留；不除 $k_3$，因此其根可以是原坐标的无穷远。

从 (4) 与 $Q_1(R)=0$，
$$
Q_1(T)=\frac{\beta_A}{S_A(R)}(T-A)^2K_{A,R}(T).
\tag{21}
$$
另一方面，由 $H(A)=0$ 及前篇的普通
$(H(A),H'(A))=1$，写 $H=a_AH_1$。在 (8) 中取 $A$ 的实际导数：
$$
Q_1'(A)=\frac{\mathfrak r}{\beta_A}
=a_R(A)^2H'(A)\ell(A).
$$
所以 (1) 上 $\ell(A)=0$，普通一次除法给
$\ell=\sigma a_A$，进而
$$
Q_1=\sigma a_R^2a_A^2H_1.
\tag{22}
$$
这里 $\sigma$ 也是原条件单位。确切付款可用固定线性泛函
$$
\mathcal L_A(Q)=
(e_1^{\mathsf T}-Ae_0^{\mathsf T})
K^{-1}\operatorname{coef}(Q).
$$
它在 (4) 上给 $\mathcal L_A(Q_1)=\beta_A$。因此
$$
\sigma\,\mathcal L_A(a_R^2a_A^2H_1)=\beta_A.
\tag{23}
$$
右端为原单位，没有倒置未知余式头或 norm。

比较 (20)–(22) 并保 (17) 误差，得到 $H_1$ 与
$\Lambda_{A,R}$ 相差一个显示的原单位。因此 $H$ 的另一根 $S$ 由完整 projective 线性式
$$
\boxed{\Lambda_{A,R}(S)=0}
\tag{24}
$$
唯一恢复，不增加常数扩张。

其 primitive 付款同样完整。由 $S_A(A)=0$，
$$
(A-R)^2\Lambda_{A,R}(A)=S_A(R)R_A(A)
\quad\bmod C_A,
$$
而
$$
R_2(2)=-16,\qquad R_{-6}(-6)=144.
\tag{25}
$$
故 $\Lambda_{A,R}(A)$ 为原单位，两个线性系数生成单位理想。$H(R)$ 又支付
$\Lambda_{A,R}(R)$。所以 $S$ 不与 $A,R$ 重合。前两篇的原 pair 证书及 $H(Z)$ 付款还保
$S\ne B,C,Z$。所有结论都来自显示的原单位，不把 $k_3$ 付为单位。

于是可以取 $H=a_A\Lambda_{A,R}$，只改变已付的公共尺度；在适配 $R$ 的 chart，其最高项由 $H(R)$ 支付为单位。

## 6. 原零列给整个首一 Z 三次

原核具有显示的因式
$$
k_s(t)=(t-s)^2h(s,t),
$$
$$
\boxed{
h(s,t)=-(s+1)t^3+(3s^2+3s+5)t^2
+(-s^3+3s^2-22s)t+s^2(5-s).
}
\tag{26}
$$
该式关于 $s,t$ 对称，来自同一个固定 $K$；没有改变核或位置坐标。

原 $\mathcal U(R)=0$、$R-Z$ 单位，准确给
$$
h(R,Z)=0.
\tag{27}
$$
由 (19)，把 (27) 视为 $Z$ 的三次，其最高项 $-(R+1)$ 已在整个常数代数中支付。因此在 (18) 上保完整首一代数
$$
\mathbb K_Z=\mathbb K[Z]/\bigl(-h(R,Z)/(R+1)\bigr),
\qquad \dim_{\mathbb Q}\mathbb K_Z=24.
\tag{28}
$$
(27) 的普通源是 $k_Z(R)/(R-Z)^2$，只除原位置差。最高项同时排除该图中的 $Z=\infty$，因此没有遗漏无穷远根。

仍保既刊的原简单零条件 $\partial_Rh(Z,R)$ 单位、全部原位置差与真实零列尺度。它们在 (28) 中只作原有支持的局部化，不替换为未知范数。

## 7. 整相位、canonical pencil 与真实 monic g 恢复

保整个原相位
$$
\eta^2-3\eta+3=0.
\tag{29}
$$
在 (28) 上加入 (29) 得一个自由二次环境，长度 $48$。未选择其中一个相位。

将同一个固定 $K$、$H$、原零列同步搬到 $R=[1:0]$。位置恢复只取零列的旧公共单位尺度为一，即 $\mathcal U=k_Z$；恢复其原尺度只把下面的 $F$ 乘同一单位，不改变四维空间。普通除法 $\mathcal U=YV$ 的余项是已经支付的 $\mathcal U(R)$，不得丢掉其 source。

写
$$
H(1,y)=h_2+h_1y+h_0y^2,\quad
V(1,y)=v_0+v_1y+\cdots,\quad
j=v_1h_2-v_0h_1.
$$
$h_2,v_0$ 分别由原 $H(R)$ 与 $\mathcal U$ 的简单零 jet 支付。第二原中心稿的完整普通恢复为
$$
J_R=\frac{v_0}{h_2}X^2+\frac{j}{h_2^2}XY,\qquad
F_{\rm can}=V-\eta HJ_R,\qquad G=Y^2H,
$$
$$
W_q=\langle XF_{\rm can},YF_{\rm can},XG,YG\rangle.
\tag{30}
$$
这里所有系数已经落在 (28)–(29) 的有限常数环境，连同原有支持局部化。$F_{\rm can}(R)=(1-\eta)v_0$ 是原单位，因为
$(\eta-1)(\eta-2)=-1$；完整无基点条件仍作为原支持保留。

下面只用实际线性系恢复活动四次，不作任何旧 $4\times5$ 数值计算。以适配 $R$ 的有限参数 $T$ 写
$$
g(T)=(T-A)^2(T-B)(T-C)=T^4+g_3T^3+g_2T^2+g_1T+g_0.
$$
原第二中心稿的整模身份为
$$
\operatorname{Ann}(W_q)
=\{K_R^{-1}\operatorname{coef}(gL):\deg L\le1\}.
\tag{31}
$$
$K_R$ 是同一个原 $K$ 的已付可逆运输。

令 $w_j$ 为 (30) 的四个实际截面，定义
$$
M_{ji}=
\operatorname{coef}(w_j)^{\mathsf T}
K_R^{-1}\operatorname{coef}(T^i),
\qquad 0\le j\le3,\ 0\le i\le4.
\tag{32}
$$
取 $M_<=(M_{ji})_{0\le i\le3}$。它的行列式是原单位，理由是明确的真实矩阵因式：从原 value/jet/$B$/$C$ 四列到 (30) 的 frame 变换可逆，而在次数至多三多项式上的原四评价矩阵正是
$$
p\longmapsto(p(A),p'(A),p(B),p(C)).
$$
其 confluent Vandermonde 行列式为
$(B-A)^2(C-A)^2(C-B)$，只差排列符号及原尺度单位。因此没有倒一个尚未付款的 generic minor。

由 (31)–(32)，
$$
\boxed{
(g_0,g_1,g_2,g_3)^{\mathsf T}
=-M_<^{-1}(M_{04},M_{14},M_{24},M_{34})^{\mathsf T}.
}
\tag{33}
$$
这是完整 ordinary adjugate 运输；所有系数在上述有限基的原支持局部化中。未对已冻结 $R_g$、K16 或任何矩阵尾运行算法。

原 $g(A)=g'(A)=0$ 继续保为 (33) 的两个普通余项。按首一 $(T-A)^2$ 短除后，剩下一个首一二次 $g_{BC}$。添一个满足 $g_{BC}(B)=0$ 的根，再以系数和恢复 $C$，保留两种排序和整二次厚度。$B-C$ 及全部旧位置差仅按原支持局部化。

从适配 $R$ 的有限坐标回到原射影直线用齐次逆矩阵；若例如 $T=1/(t-R)$，原点为 $[RT+1:T]$。因此 $T=0$ 的原无穷远没有被除去。

## 8. 完整位置长度界与普通来源边界

按定义，位置常数基先后为：

1. (18) 的两个整个四次分量，总长度 $8$；
2. (28) 的整个首一 $Z$ 三次，长度乘 $3$；
3. (29) 的整个相位二次，长度乘 $2$；
4. (33) 后的整个有序 $B,C$ 二次，长度至多再乘 $2$。

$S$ 在 (24) 是 primitive 线性恢复，没有另一次扩张。$A$ 的两值已包含在第一步。

每次进一步加入实际位置、frame、相位和原无基点兼容式都只是商；每次反演已支付的实际支持只在有限 Artin 基上作局部化，保相应整个 primary 分量并且不增加 $\mathbb Q$-长度。因此得到 (2) 的确切有限环境上界。

这里的原单位包括实际 $H(R),H'(A),R-A$、零列简单 jet、原活动差、真实 frame 和 (32) 的 confluent Vandermonde。没有把未知多项式 norm 当作单位，也没有先取 reduced 常数根。原完整 $P/N$、mean 与物理尺度仍须逐一进入这个位置环境；它们不是被 (2) 取代的条件。

本篇没有将“旧双尖点四次”直接套到当前光滑 $(1,4)$ 图。新的必要性由 (6)–(9)、(17) 的真实 dual 双零普通 source 独立支付；旧稿仅提供已经展开的固定核恒等式 (15)–(16)。整个 $\mathfrak r\ne0$ 的单活动余根支、无活动余根支，以及其它未排原临界类型均继续保留。

全程纯证明，没有执行程序、求根、gcd、Buchberger、矩阵消元或任何旧冻结尾。
