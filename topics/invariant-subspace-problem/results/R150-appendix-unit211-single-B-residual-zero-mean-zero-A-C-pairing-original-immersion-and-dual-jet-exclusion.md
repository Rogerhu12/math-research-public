# unit211：单 B 活动余根的零均值、零 A–C 配对面——完整原 mean、真实不分歧与双点 jet 的普通排除

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**全文纯手推，数学程序执行 0 次。** 本篇继续同一个固定原 $K$、真实活动代数 $2A+B+C$、光滑 $(1,4)$、单位点原像 $R$、精确二重 ruling 的原临界图。它不恢复任何旧 Hcal、有限模、K16 或其他冻结计算。

记完整原条件理想为 $I$，整个余二次为 $H$。真实活动 Gram 记为
$$
G=
\begin{pmatrix}
0&0&p&q\\
0&r&s&t_G\\
p&s&0&l\\
q&t_G&l&0
\end{pmatrix},
\qquad x=\tau(g_B).
$$
本篇证明
$$
\boxed{(I,H(B),x,q)=(1).}
\tag{1}
$$
所以在准确的单 $H(B)=0$、$x=0$ 原图中，$q=G(A,C)$ 是单位。B、C 交换给对应的 $(I,H(C),\tau(g_C),p)=(1)$。

本篇没有关闭整个 $H(B)=0$ 或整个 $x=0$ 面。证明不借旧 W 图的任何 q 单位，不预付一般 q 或总标量 f，也不把必要自由 Gram 模型当成原临界图。

## 1. 原来源与同一物理运输

使用以下已刊完整来源：

- [一般 R 的完整 N、六 Gram 逆与全部原 mean](R150-appendix-unit211-general-R-complete-original-N-mean-six-Gram-inverse-and-thirteen-linear-compatibilities.md)，最终 blob **a5be88d5ad766175a70d02ef6157b602a98308e7**，特别是 §2(5)–(11)、§4(20)–(27)。
- [精确二重 ruling 的活动余根及完整 N 一次系数](R150-appendix-unit211-exact-double-ruling-active-residual-A-B-A-C-original-collision-exclusion.md)，blob **8b0328b6863636c22d7c389dbd661994699b132d**，特别是 §2(8)–(12) 的真实无基点付款与 §3(17)。
- [同根三次与完整 P/N](R150-appendix-unit211-one-four-double-contact-same-root-cubic-and-complete-PN-quintic-model.md)，blob **3da43c8664ddb71b8362c3e689d868a55fec0ae6**。
- [第二原中心与真实四列换基](R150-appendix-unit211-one-four-double-contact-second-original-center-phase-descent-and-third-contact-position-model.md)，blob **c43abc1d8415df4ab1ca01ef0589f3000767de85**。

原迹为
$$
\tau(h)=a h_A+d h_1+b h_B+c h_C,\qquad a+b+c=1,
\tag{2}
$$
其中 $d,b,c,\rho$ 为旧原单位。基环可非约化。四个实际行是
$$
g_A=(0,0,p,q),\quad g_1=(0,r,s,t_G),\quad
g_B=(p,s,0,l),\quad g_C=(q,t_G,l,0).
\tag{3}
$$
$g_1$ 始终是实际 dual 一阶项，包含原尺度的导数。

令
$$
D h=\tau_T(G(\cdot,T)h(T)),\qquad
\mathbf d=D\mathbf1=(u,v,x,y),\qquad 2f=\tau(\mathbf d).
$$
使用完整原式
$$
P(h)=\frac12\{\tau(h^3)-3\tau(h)\tau(h^2)+2\tau(h)^3\},
$$
$$
N(h)=\frac12\tau((\mathbf d-f)h^2)
-\tau(h)\tau(\mathbf dh)+f\tau(h)^2+\frac14\tau(hDh).
\tag{4}
$$
不删除最后的真实 $D$ 项。原 mean 为
$$
E_i=\tau(g_i^2)-2\tau(\mathbf d g_i)
-2\tau(g_i)^2+4f\tau(g_i),
$$
$$
E_1=2\tau(g_Ag_1)-2\tau(\mathbf d g_1)
-4uv+4fv.
\tag{5}
$$
$E_1$ 是双点的真正一次 mean，不是另加一个简单点条件。

定义
$$
J_B=DN(\mathbf1)[g_B]
=\frac{\tau(\mathbf d g_B)-2fx}{2}.
\tag{6}
$$
已刊完整 N 的一次系数身份给 $J_B\in(I,H(B))$。这是整个原 N 多项式的合法系数来源，不是在外部 R 加 mean。

同一原无基点式
$$
I_FF+I_HH=1
$$
及 $\mathcal U=F+HW$ 给
$$
\omega_B U_B+\widetilde v_B H(B)=1
\tag{7}
$$
的显示普通身份。因而 $H(B)=0$ 上 $U_B$ 为单位，原节点
$F_{PB}=P_B+\rho U_B^3$ 给 $P_B$ 为单位。

## 2. 在 x=0 上先支付 p、l、l-p

先不归一化 p。记 $e_B=\tau(g_B^2)$。由 (5)–(6) 字面有
$$
e_B=E_B+4J_B+2x^2.
\tag{8}
$$
另一方面
$$
ds=x-ap-cl,
$$
故
$$
e_B=-ap^2-2cpl+cl^2+2px.
\tag{9}
$$
三次原迹给完整身份
$$
\boxed{
2P_B-cl(l-p)^2
=(2p-3x)e_B-p^2x+2x^3.
}
\tag{10}
$$
例如先用
$\tau(g_B^3)=-2ap^3-3cp^2l+cl^3+3p^2x$，
再代 (9)，便逐项得到 (10)。

在 $(I,H(B),x)$ 的整个商中，(8)–(10) 给
$$
2P_B=cl(l-p)^2,\qquad
p(ap+2cl)=cl^2.
\tag{11}
$$
$P_B,c$ 为单位，故先支付 l 和 l-p，再由第二式支付 p。这些都是普通单位付款：例如 p 的逆可用 $(ap+2cl)/(cl^2)$，其乘回误差由 (8)–(9) 给出；没有反演未知的 $ap+2cl$。

现在把全部实际 Gram 和零行同乘 $p^{-1}$，并在双点作
$\epsilon'=\epsilon/d$ 的真实基变换。于是
$$
p=1,\qquad \tau=(a,1;b,c).
\tag{12}
$$
原 mean 只乘 $p^{-2}$，原节点 P/N 同乘 $p^{-3}$；dual 一次源另乘旧 d 单位。零行 m、U 同乘 $p^{-1}$，rho 保留。因此所有原源及零面的含义不变。

置
$$
z=l-1,\qquad l=z+1.
$$
c、b、z、l 都已为单位，a 不要求为单位。由 (8)–(9) 及 trace 的总权关系，先恢复
$$
\boxed{
a=c(z^2-1),\qquad b=1-cz^2,\qquad s=-czl.
}
\tag{13}
$$
这些等式的误差分别由 $e_B,x$ 和 $a+b+c-1$ 返回。例如
$a-c(z^2-1)=-e_B+2x$，在尚未置 x 为零时保右端即可。

下文每次显示恢复值，均保持实际变量减恢复值的普通标签。对多项式使用
$$
F(X)-F(X_*)=(X-X_*)\sum_{j\ge1}F_j
\sum_{i=0}^{j-1}X^{j-1-i}X_*^i;
\tag{14}
$$
对旧单位分母另使用
$X^{-1}-X_*^{-1}=-(X-X_*)/(XX_*)$。
所有恢复只反 (11)–(13) 已付单位。

## 3. 完整 mixed 原式的三变量恢复

暂保 q。设
$$
u=b+cq,\qquad w=u-b=cq,\qquad t=\frac{2f}{cz}.
\tag{15}
$$
新字母 t 只是总标量 f 的可逆改记，**不是**实际 Gram 项 $t_G$；此时不反演 t。

由 (6)、(13) 和 $\mathbf d=D\mathbf1$，
$$
2J_B=v+cl(y-u),\qquad
2f=cz(lu-y)+2J_B.
$$
因而模有完整原标签的 $J_B$，
$$
\boxed{
\begin{aligned}
y&=lu-t,\\
v&=cl(t-zu),\\
t_G&=l(2-z)w-t,\\
r&=c[(z+2)t-2lw].
\end{aligned}}
\tag{16}
$$
在 (13) 已恢复后，取商前四个差准确为
$$
y-(lu-t)=\frac{2J_B}{cz},\quad
v-cl(t-zu)=-\frac{2J_B}{z},
$$
$$
t_G-[l(2-z)w-t]=\frac{2J_B}{cz},\quad
r-c[(z+2)t-2lw]=-\frac{4J_B}{z}.
\tag{17}
$$
较早的恢复误差按 (14) 同时运输；没有被忽略。

完整 mean 有一个特别短的普遍组合。由 (13)–(16)，
$$
\tau(\mathbf d^2)=ct^2,\qquad
\operatorname{tr}(D^2)=2l(3-z)w^2-4wt.
\tag{18}
$$
这里 $\operatorname{tr}$ 是同一四维算子的矩阵迹。一般恒等式
$$
\tau(E)=\operatorname{tr}(D^2)-4\tau(\mathbf d^2)+8f^2
$$
于是给
$$
\boxed{
\mathcal W:=\frac{aE_A+E_1+cE_C}{2}
=l(3-z)w^2-2wt-c(1+b)t^2.
}
\tag{19}
$$
式 (19) 是在已恢复的 $E_B=0$ 商中的准确式；未恢复时把
$bE_B/2$ 及 (14)、(17) 的差商加回。它保整个 $z=3$、$b=-1$、$t=0$，不倒任何新头。

## 4. q=0 时 t 的真实几何付款

现在施加原 q=0，因此 w=0。四个实际行中的 A 两行成为
$$
g_A=(0,0,1,0),\qquad
g_1=(0,c(z+2)t,-czl,-t).
\tag{20}
$$
所以这两行的全部二阶子式生成理想 $(t)$；例如其 B/C 两列子式是 $-t$，其他非零子式均为 t 的普通倍数。

为何该子式理想为单位，须使用真实位置而不能假设自由 Gram 满秩。沿已刊实际四列可逆换基，在适配 R 的有限参数 T 中，
$$
q_{\rm rul}(T)=(TF(T),F(T),TH(T),H(T)).
$$
$A\ne R$ 是旧单位位置条件，故这个 chart 包含实际 A，连原旧坐标中 A 在无穷远的情形也已由同一个原坐标运输覆盖。真实 value/derivative 尺度均为单位。

两对列的 Wronskian 分别为 $-F(A)^2$、$-H(A)^2$。若
$IF(A)F(A)+IH(A)H(A)=1$，则
$$
\begin{aligned}
1={}&F(A)^2[IF(A)^3F(A)+3IF(A)^2IH(A)H(A)]\\
&+H(A)^2[3IF(A)IH(A)^2F(A)+IH(A)^3H(A)].
\end{aligned}
\tag{21}
$$
这是实际 value 与 derivative 楔积子式的普通单位组合。变回原活动四基时，只作已刊可逆外平方变换；加到 derivative 上的 value 项在楔积中自动消失，真实导数尺度只乘旧单位。

因此 $g_A\wedge g_1$ 的子式理想在整个原 chart 上为单位。结合 (20)，得到
$$
\boxed{t\ \text{在当前 }(I,H(B),x,q)\text{ 商中为单位}.}
\tag{22}
$$
其普通逆就是将 (21) 的子式乘子代入 (20) 后得到的系数。它并非从某个约化点的不分歧断言推来的未知逆，也不借旧 W 的 t 单位。

## 5. 三个完整 mean 给唯一有理 Gram，保全部误差

在 w=0 后，$u=b$，完整原 mean 精确成为
$$
E_A=b(1-2b+2czt),
$$
$$
\mathcal W=-c(1+b)t^2,
$$
$$
E_C=l^2b(1-2b)
+2b(2z+3+czl)t-2(1+cz)t^2.
\tag{23}
$$
第三式可直接由
$e_C=bl^2$、$(D\mathbf d)_C=-bt$、
$y=lb-t$ 展开；未删任何 dual 项。式 (19) 已给第二式的完整 $E_1$ 来源。

为显示全厚度普通返回，定义
$$
B_0=-\frac{\mathcal W}{ct^2}=b+1,\quad
D_0=cz^2-2=-B_0,
$$
$$
C_0=\frac{E_A}{b}+2B_0=3+2czt,
$$
$$
C_1=B_0(bl+1)-\frac{E_C-l^2E_A}{2t}
=1+(1+cz)t.
\tag{24}
$$
这些除数只用已经支付的 b、c、t。最后一个字面等式来自
$$
E_C-l^2E_A
=2t\{(b+1)(bl+1)-1-(1+cz)t\}.
$$
以下两条是未取商的普通身份：
$$
\boxed{
4t+3z=zC_0-2D_0t,\qquad
3z+2=(z+2)C_0-2D_0t-4C_1.
}
\tag{25}
$$
它们先付 z 的真实常数恢复，而没有解一个平方后挑根。

再由
$$
c-\frac92
=\frac{D_0-(3z+2)(3z-2)/2}{z^2},
$$
$$
t-\frac12=\frac{4t+3z-(3z+2)}4
\tag{26}
$$
和 (13)、(16) 的差商，得到完整唯一恢复
$$
\boxed{
z=-\frac23,\quad l=\frac13,\quad
c=\frac92,\quad b=-1,\quad a=-\frac52,\quad t=\frac12,
}
$$
$$
\boxed{
f=-\frac34,\quad r=3,\quad s=1,\quad t_G=-\frac12,\quad
\mathbf d=(-1,-1/4,0,-5/6).
}
\tag{27}
$$
每个实际变量与 (27) 的差，均已是 (24)–(26) 的原 mean 普通组合，再加 (14)、(17) 的先前误差。这是整理想恢复，不能解释为只找到一个支集点。

## 6. 同一实际 G 上的原 P/N 与真正双点 jet

恢复后的完整实际矩阵及算子为
$$
G_*=
\begin{pmatrix}
0&0&1&0\\
0&3&1&-1/2\\
1&1&0&1/3\\
0&-1/2&1/3&0
\end{pmatrix},
\qquad \tau_*=(-5/2,1;-1,9/2),
$$
$$
D_*=
\begin{pmatrix}
0&0&-1&0\\
3&0&-1&-9/4\\
-3/2&1&0&3/2\\
-1/2&0&-1/3&0
\end{pmatrix}.
\tag{28}
$$
确实 $D_*\mathbf1=(-1,-1/4,0,-5/6)$，
其中全单位是 $(1,0,1,1)$，不是局部幂等元 $e_A$。

取真实
$$
g_A=(0,0,1,0),\qquad g_1=(0,3,1,-1/2).
$$
所有需要的有限原迹如下：
$$
\tau(g_A)=\tau(g_A^2)=\tau(g_A^3)=-1,\qquad
\tau(g_1)=-1/4,
$$
$$
\tau(g_Ag_1)=\tau(g_A^2g_1)=-1,\qquad
\tau(\mathbf d g_A)=0,
$$
$$
\tau((\mathbf d-f)g_A^2)=-3/4,\quad
\tau(g_A Dg_A)=0,
$$
$$
\tau((\mathbf d-f)g_Ag_1)=-3/4,\quad
\tau(\mathbf d g_1)=-9/8,\quad
\tau(g_A Dg_1)=-9/4.
\tag{29}
$$
因此直接由 (4)，
$$
\boxed{P_A=-3,\qquad N_A=-9/8.}
\tag{30}
$$
真正一次项是
$$
P_1=\frac32\{\tau(g_A^2g_1)-v\tau(g_A^2)
-2u\tau(g_Ag_1)+2u^2v\},
$$
$$
N_1=\tau((\mathbf d-f)g_Ag_1)
-v\tau(\mathbf d g_A)-u\tau(\mathbf d g_1)
+2fuv+\frac12\tau(g_A Dg_1).
\tag{31}
$$
式 (31) 中最后一项用了 D 的 Frobenius 自伴性；没有漏掉两条 cross 项。逐项是
$$
P_1=-45/8,\qquad
N_1=-3/4-9/8-3/8-9/8=-27/8.
\tag{32}
$$
这里只手算了显示的同一四维原乘法，没有任何数值或符号程序。

## 7. 四条真正原 source 的常数返回

令 $U_A,U_1$ 是原零行在 A 的 value 和完整 dual 一次项。保持原 rho 与 m，不需要在本节求它们，也不反演未知的 N 值。

四个真正原 source 为
$$
F_{PA}=P_A+\rho U_A^3,\qquad
F_{NA}=N_A+\rho mU_A^2,
$$
$$
F_{P1}=P_1+3\rho U_A^2U_1,\qquad
F_{N1}=N_1+2\rho mU_AU_1.
\tag{33}
$$
这是完整原最高/二阶梯度在同一真实双点的 value 与一次系数；不加参数偏导。

有普遍的未取商普通身份
$$
\boxed{
3P_AF_{N1}-2N_AF_{P1}
-6\rho U_AU_1(mF_{PA}-U_AF_{NA})
=3P_AN_1-2N_AP_1.
}
\tag{34}
$$
所有 rho 项逐项相消。代入 (30)、(32)，右端为
$$
\boxed{3(-3)(-27/8)-2(-9/8)(-45/8)=567/32.}
\tag{35}
$$
取商前先用 (14)、(17)、(24)–(26) 把实际四个值运输到 (30)、(32)；这些误差全部在原 mean、完整 N 一次来源、x、q、H(B) 的理想中。然后 (34)–(35) 返非零有理常数，乘 $32/567$ 即给 1。

因而 (1) 是整个原非约化基环的普通理想等式。既未取 radical，也未分解 $t^2$ 的根，亦未丢掉 a、b、c 的任何未付权面。唯一条件反演 t 已由真实原 pencil 的 (21) 先支付。

## 8. 准确后继范围

在完整单 $H(B)=0$、$x=0$ 图内，(10)–(11) 原本已支付 p、l、l-p；本篇新增 q 的普通单位。$H(B)$ 的整个余二次仍保留全部外部重根与位置厚度。B、C 交换给严格对称的另一个结论。

当前结果不证明 x 为单位，不证明整个 $H(B)=0$ 空，也不把这里的 q 付款移到未施 x=0 的一般图。继续研究该余图时，仍须保固定 K、全部原 P/N、实际位置尺度及全部五个原 mean；本篇不是自由 Gram 解的存在性结论。

所有旧计算、失败、冻结尾与执行预算保持原记录；本篇没有新增数学执行。
