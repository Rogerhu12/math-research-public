# R150：严格总和二 p=0 的全图 primitive 方向、首一二次与完整原系数线性余式

性质：完整纯数学后继。数学程序、导入、AST、试算与 FIRST 均为零。

## 1. 原范围、来源与本篇新增结论

本篇只在严格总和二、唯一 2+2 四邻的一个真实 Ui=2m 互补分量上工作。
继续使用同一四权、四个活动点、marked 零点、实际幅度和原 P/H/四 mean。
本篇准确闭面是 I+(p)，不把它换成 p²=0。

直接来源为：

- 4241 整三低 P 退化厚层普通排除：
  377107bbb334f849eebc8c38585b20fcf6058bda；
  已刊 main 8b9252e0a9c12ea3c558cd0d32f4b21382bf67d4。
- 4244 [p0 完整 rest pencil、全物理恢复与纯位置必要式](R150-appendix-essential-four-unit-four-reduced-points-strict-two-pair-sum-two-complement-p-zero-rest-pencil-full-recovery-and-pure-position-constraint.md)，1449 行；
  37340 B，SHA256
  fed57e68c91d26037709a05a95a59ddc67861b595054c80ee492eb6f2589a906。
  该稿前 1201 行是 e08666555870680e027903f19c00ac71381ee3f0；
  本篇不改该稿字节，也不重做其全 24 元代数及纯位置非零证明。
- 4226 全 b 五 jet 与原误差：
  bc6af20740ec45f6c14c4e91a0513867e2368406。

由 4241 的真实普通身份
$$
1=J+A p^2+Bpq+C(q^2-tp),\qquad J\in I,
\tag{1}
$$
在 I+(p) 上 q 的逆可取 Cq。
本篇所有 q 逆都只按这一同图条件付款使用；
其离开 p0 的误差仍由 (1) 返回，不付款整个原图的 q。

原稿给出了真实 i 列
$$
Z_i=A+\chi D,\qquad
K_\xi D=
\frac{2k_3^2(tk_3-3qk_2)}{q^2}e_0
-\frac{2k_3^3}{q}e_1.
\tag{2}
$$
A、D 均不含 chi。
t 是原低 jet 头；本篇不取 t 逆。

新增结论是：

1. 在两张完整 primitive 图上，D 都可正乘分解为 cxi·B，
   其中 B 是实际、全图 primitive 的六向量；
2. B 自身的十个 RNC 二次生成单位理想；
3. 因而十个真实 i-RNC 的固定组合给一个全图首一二次 QZ；
4. 原全 P 的内容恢复给 chi 为 Z 的一次余式；
5. 全部剩余 P/H/四 mean/RNC 同时化为同一首一二次环境中的线性余式，
   不把一次余式的两个系数拆成两个没有来源的零条件。

第 2 点是方向 B 的二次头付款，
不是说实际列 A+ZB 的 RNC 方程生成单位理想。
本篇不由此宣布 p0 空或全部位置有限。

## 2. 两个实际帧与全部固定 k 系数

按升幂基 v(T)=(1,T,...,T^5)^t，原固定矩阵为
$$
K_0=
\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix},
\qquad \det K_0=-25600.
\tag{3}
$$
两张原 primitive 图分别使用
$$
M_0(w)=
\begin{pmatrix}w&-1\\1&0\end{pmatrix},
\qquad
M_\infty(\sigma)=
\begin{pmatrix}1&0\\\sigma&1\end{pmatrix}.
\tag{4}
$$
令 S 为真实五次对称幂矩阵，Kxi=S^t K0 S。
两个 M 的行列式都为 1，所以 Kxi 和 Kxi 的逆只具有固定非零有理数分母。

令
$$
k(T)=e_5^tK_\xi v(T)=k_0+k_1T+k_2T^2+k_3T^3.
$$
真实两图的四个系数为
$$
\begin{array}{c|cccc}
&k_0&k_1&k_2&k_3\\ \hline
w&
1+w&5&
-2w(w^2+3w-6)&w^2(w-2)(w+6)\\
\sigma&
5\sigma-1&-1-7\sigma^2&
\sigma(1+6\sigma-24\sigma^2)&
\sigma^2(1-2\sigma)(1+6\sigma)
\end{array}.
\tag{5}
$$
这些是原 K 的实际变帧系数，不是假定一个自由 cubic。

第一行也可从
$$
K_0(v(s),v(t))=(t-s)^2Q(s,t)
$$
直接得到：
$$
Q(s,t)=5(s^2+t^2)-22st-(s^3+t^3)
+3st(s+t)-st(s^2+t^2)+3s^2t^2.
$$
因为
$$
k_w(T)=T^3Q(w,w-1/T),
$$
所以 k3=Q(w,w)、k2=-Q_t(w,w)、k1=Q_tt(w,w)/2=5、
k0=-Q_ttt(w,w)/6=1+w。
第二行由同一个 (3)、(4) 的实际矩乘法展开得到。

写成统一记号
$$
k_2=\xi a(\xi),\quad
k_3=\xi b(\xi)=\xi^2 g(\xi),
\tag{6}
$$
其中
$$
\begin{array}{c|ccc}
\xi&a&b&g\\ \hline
w&12-6w-2w^2&w(w-2)(w+6)&(w-2)(w+6)\\
\sigma&1+6\sigma-24\sigma^2&
\sigma(1-2\sigma)(1+6\sigma)&(1-2\sigma)(1+6\sigma)
\end{array}.
$$

以下两个是整多项式的字面 Bezout 恒等式：
$$
192=(16-14w-3w^2)a(w)-2(3w+11)b(w),
\tag{7}
$$
$$
1=(1+21\sigma/2-27\sigma^2)a(\sigma)
 +(54\sigma-33/2)b(\sigma).
\tag{8}
$$
分别记其归一系数为 Uxi、Vxi，故
$$
U_\xi a+V_\xi b=1.
\tag{9}
$$
不反 a、b、g 或 xi。
特别是 xi=0、g=0 及其全部 nil 厚层一直保留。

## 3. 全图 primitive 方向与正乘变量

令
$$
c_\xi=\xi^5g(\xi)^2,
\qquad
d_0=\frac{2(tb-3qa)}{q^2},
\qquad
d_1=-\frac{2b}{q},
$$
$$
\boxed{B=K_\xi^{-1}(d_0e_0+d_1e_1).}
\tag{10}
$$
将 (6) 代入 (2)，得到字面式
$$
\boxed{D=c_\xi B.}
\tag{11}
$$
这一步只乘正幂，未从一个已取商等式中除 cxi。

由
$$
a=-\frac q6\left(d_0+\frac tq d_1\right),
\qquad
b=-\frac q2d_1
$$
与 (9)，定义
$$
\kappa_0=-\frac{qU_\xi}{6},
\qquad
\kappa_1=-\frac{tU_\xi}{6}-\frac{qV_\xi}{2}.
$$
便有准确普通恒等式
$$
\boxed{\kappa_0d_0+\kappa_1d_1=1.}
\tag{12}
$$
令
$$
L_j=\kappa_0(K_\xi)_{0j}+\kappa_1(K_\xi)_{1j}.
$$
则
$$
\boxed{\sum_{j=0}^5 L_jB_j=1.}
\tag{13}
$$
所以 B 是全图 primitive 六向量。
这不是通过一个未知范数或挑选非零坐标付款。

添实际定义
$$
Z=c_\xi\chi.
\tag{14}
$$
Z 不是新单位，cxi 不是新单位。
真实 i 列变成
$$
Z_i=A+ZB.
\tag{15}
$$

若 K、k2、k3、D 或 B 在原环中尚以独立坐标呈示，定义
$$
E_K=K_\xi B-d_0e_0-d_1e_1.
$$
则 (13) 的准确误差是
$$
\sum L_jB_j-1=\kappa_0(E_K)_0+\kappa_1(E_K)_1.
\tag{16}
$$
(11) 的误差是 (2)、k2-xi a、k3-xi b、
(6)、原 q/t 定义误差的有限多项式差商。
固定矩阵恢复时再加 K 与 S^tK0S 的完整线性误差。
所有分母仅为旧 q 的幂和固定有理数，没有 xi、g、a、b 的逆。

## 4. 两个真实 K 二次的有限 straightening

用独立六元 B0,...,B5，定义十个二次
$$
Q_{ab}(B)=B_aB_{b+1}-B_{a+1}B_b,
\qquad 0\le a<b\le4,
$$
$$
J_B=(Q_{ab}(B)).
\tag{17}
$$

下面固定一个全整数的二次 straightening：
对 B_i B_j，保持 i+j，
逐次用 (17) 把低指标向 0、高指标向 5 移动。
同一 i+j 的二次单项式因此差一个明确的 J_B 元素。
取边界单项式 B0 B(i+j) 或 B(i+j-5) B5 为固定代表。

若某个二次 F(B) 在 B_j=T^j 上字面为零，
它各个总指标的系数和均为零。
上述有限 straightening 就给 F 的十个普通乘子。
这仅是单项式有限差，不使用域、根或约化性。

原 K 的曲线自极与一阶为
$$
v(T)^tK_\xi v(T)=0,\qquad
v(T)^tK_\xi v'(T)=0.
\tag{18}
$$
它们来自 (3)、(4) 的实际 Sym5 变换。
令
$$
B^+=(0,B_0,2B_1,3B_2,4B_3,5B_4)^t.
$$
由上述固定 straightening，存在准确的十项表达
$$
B^tK_\xi B=\sum u_{ab}Q_{ab}(B),
\qquad
B^tK_\xi B^+=\sum v_{ab}Q_{ab}(B).
\tag{19}
$$
每个系数都由 Kxi 的实际条目线性构成。
原 K 的固定有理数分母已在 (3) 支付。

采用 (10) 时，(19) 左边分别是
$$
E_{\rm self}=d_0B_0+d_1B_1,\qquad
E_{\rm tan}=d_1B_0.
\tag{20}
$$
不先把自由 B 当作真实曲线。

在独立 EK 呈示中，完整两条误差为
$$
E_{\rm self}
=B^tK_\xi B-\sum_{j=0}^5 B_j(E_K)_j,
$$
$$
E_{\rm tan}
=B^tK_\xi B^+
-\sum_{j=1}^5 jB_{j-1}(E_K)_j.
\tag{21}
$$
若原 K 尚有矩阵定义误差，也按 (19) 两个二次的完整线性矩阵差返回。
因此后面的理想推导全部可回到同一原 K/方向定义，不把自极或切向免费加入。

## 5. 十个方向二次的完整 ordinary 单位

先以实际定义 (10) 工作，此时 EK=0。
本节给出
$$
\boxed{1\in J_B.}
\tag{22}
$$
最后按 (16)、(21) 回未恢复的原坐标。

由 (12)、(20)，有字面式
$$
B_0^2=
\kappa_0B_0E_{\rm self}
+(\kappa_1B_0-\kappa_0B_1)E_{\rm tan}.
\tag{23}
$$
所以 B0² 已有十个二次的普通乘子。

### 5.1 五次单项式差与 38 次 nil 界

对 j=1,2,3,4，有
$$
B_j^5-B_0^{5-j}B_5^j\in J_B.
\tag{24}
$$
可用以下固定有限算法构造原乘子：
从五个指标均为 j 的单项式开始，
只要两个指标 a,b 都严格介于 0 与 5 之间，取 a<=b，
用
$$
B_aB_b=B_{a-1}B_{b+1}-Q_{a-1,b}
$$
把它们向两端移动。
每步指标平方和严格增加，最多十五步停止。
终点除 0、5 外至多剩一个指标；
总指标 5j 是 5 的倍数，所以该指标也必须是端点。
终点正是 (24) 的第二项。
每一步保留实际 Q 的单项式乘子。

把 (24) 平方，再用 (23)，得到
$$
B_j^{10}\in J_B\quad(1\le j\le4).
\tag{25}
$$
置 N=(B0,B1,B2,B3,B4)。
任一次数 38 的单项式，
要么含 B0²，要么含某一个 Bj^10。
因为
$$
1+(2-1)+4(10-1)=38,
$$
故
$$
\boxed{N^{38}\subset J_B.}
\tag{26}
$$
这保留完整幂零结构，并非只证明五个坐标在所有点上为零。

### 5.2 B5 的条件逆仅是有限多项式

写
$$
n=\sum_{j=0}^4L_jB_j,\qquad
1=L_5B_5+n.
$$
定义
$$
B_5^\#=L_5\sum_{r=0}^{37}n^r.
$$
则有准确式
$$
\boxed{B_5^\#B_5=1-n^{38}.}
\tag{27}
$$
右边误差已经由 (26) 返回原十个二次。
这不是增加一个未付的 B5 局部化。

### 5.3 原 k2/k3 到图参数，再回 B5

由于 KB 仅有第 0、1 分量，
其第 2、3 分量给
$$
k_2B_5=-\sum_{j<5}(K_\xi)_{2j}B_j,
\qquad
k_3B_5=-\sum_{j<5}(K_\xi)_{3j}B_j.
\tag{28}
$$
乘 (27) 的实际 B5#，保 n^38，
得 k2、k3 属于 N+JB。

由 (6)、(9)，有字面式
$$
\boxed{\xi=U_\xi k_2+V_\xi k_3.}
\tag{29}
$$
所以 xi 属于 N+JB。
又 b=xi g、d1=-2b/q，故 d1 也属于 N+JB。

KB 的第 1 分量准确给
$$
k_1B_5=d_1-\sum_{j<5}(K_\xi)_{1j}B_j\in N+J_B.
\tag{30}
$$
第一图 k1=5，直接给 B5 属于 N+JB。
第二图 k1=-1-7sigma²，
而 sigma 已属于 N+JB，因此
$$
-B_5=k_1B_5+7\sigma^2B_5\in N+J_B.
$$
这里不取 k1 逆，也不删除 k1=0 的任何纤维。

现在 (13) 给 1 属于 N+JB。
固定上面逐步得到的表达，写成
$$
1=A_J+n_J,\qquad A_J\in J_B,\quad n_J\in N.
$$
完整有限提升为
$$
1=A_J\sum_{r=0}^{37}n_J^r+n_J^{38}.
\tag{31}
$$
第二项用 (26) 全返，得到 (22)。

### 5.4 固定普通乘子的意义

本证明实际指定了十个多项式 Lambda_ab，使
$$
\boxed{\sum_{a<b}\Lambda_{ab}Q_{ab}(B)=1.}
\tag{32}
$$
其有限构造依次是：

- (19) 中固定总指标的二次 straightening；
- (23)；
- (24) 按指标升序选择两个内指标的有限移动；
- (25)、(26) 按多重指标字典序的单项式分配；
- (27) 的 38 项几何和；
- (28)–(30)；
- (31) 的有限展开。

每步只加、乘和使用原 q 逆与固定有理数。
不存在通过某个域上无零点而省略的 ordinary 回返。

若 B、K、q、k 系数独立，
将所有上述等式的差按 (16)、(21)、(6)、(9) 的原定义逐次代回即可。
中途 n^38 的完整十项标签一直保留。
原 q 逆误差最终以 (1) 付款。
因此 (32) 不是只在一个约化自由模型中的声明。

## 6. 实际 i-RNC 给全图首一二次

令 W(Z)=A+ZB，并记
$$
R_{ab}(Z)=Q_{ab}(W(Z)).
$$
由 (32)，定义
$$
\boxed{
Q_Z(Z)=\sum_{a<b}\Lambda_{ab}R_{ab}(Z)
      =Z^2+\alpha_Z Z+\beta_Z.}
\tag{33}
$$
它在两张图的整个系数环上首一；
没有 a2、Norm(a2)、xi、g 或某个单独 RNC 二次的逆。

对每个 a<b，作一次字面短除：
$$
R_{ab}(Z)-Q_{ab}(B)Q_Z(Z)=\ell_{ab}Z+c_{ab}.
\tag{34}
$$
因此
$$
(R_{ab}(Z):a<b)
=(Q_Z,\ \ell_{ab}Z+c_{ab}:a<b)
\tag{35}
$$
在任意底环上普通双向。
不对两个根作选择，不把十条线性余式拆成二十个系数零条件。

父稿实际保留的四个 i-RNC 为
$$
R_{0b}(Z),\qquad b=1,2,3,4.
$$
实际 Gamma_i=W0 是旧幅度单位。
对 0<a<b，字面式
$$
W_0R_{ab}=W_aR_{0b}-W_bR_{0a}
\tag{36}
$$
给全部十式的原来源。
所以 (33) 是四个真实 i-RNC 的 ordinary 后果。
这里只使用实际 Gamma_i 及其完整定义 W0-Gamma_i；
不倒它在一个裸代数中的未知范数。

保留四式并加入 (33) 不改物理理想。
反向采用 (34)、(35)、(36) 得到同四式。
若初始 finite 模型尚未加入实际 Gamma_i 支撑，
则十式与四式的上述等价只在该旧支撑局部化后使用；
不把任意局部化后的二元模称作自由二元模。

## 7. 原 P 内容给 chi 的一次恢复

固定父稿实际内容泛函 Wcal：
$$
\mathcal W(k^3)=1.
\tag{37}
$$
它来自 K 的真实 primitive 支撑与已经证明的有限三次内容返回；
不取单个 k_j 的逆。
同点变帧和 k 定义的误差均沿父稿保留。

令 qZ 为 W(Z) 的真实 K 极式，其余三条 rest 极式不变，定义
$$
g_P(Z)=\mathcal W(P(q_Z)),\qquad \deg_Z g_P\le3.
$$
原全 P 的一个准确普通组合为
$$
E_\chi=\chi+g_P(Z).
\tag{38}
$$
它的来源是
Wcal(P(qZ)+chi k³)，不是新添自由方程。

令 EZ=Z-cxi chi。
有字面双向式
$$
F_Z=E_Z+c_\xi E_\chi
    =Z+c_\xi g_P(Z),
\qquad
E_Z=F_Z-c_\xi E_\chi.
\tag{39}
$$
因而
$$
(E_Z,E_\chi)=(F_Z,\chi+g_P(Z)).
\tag{40}
$$
不反 cxi；整个 cxi=0 和 nil 厚层都保留。

用首一 (33) 除 gP：
$$
g_P(Z)=g_0+g_1Z+Q_Z(Z)g_Q(Z).
\tag{41}
$$
所以完整 P/RNC 商中
$$
\boxed{\chi=-g_0-g_1Z.}
\tag{42}
$$
保留的原来源是
Echi-QZ gQ=chi+g0+g1Z。
再将 (39) 中 FZ 以 QZ 短除，得到一个真实的一次余式，
仍只是一条元素，并非两个系数分别为零。

必须另保原尺度定义的这一条余式：
$$
\boxed{\overline F_Z=c_\xi g_0+(1+c_\xi g_1)Z.}
\tag{42a}
$$
准确地，FZ=FbarZ+cxi QZ gQ，且
$$
(Q_Z,E_Z,E_\chi)
=(Q_Z,\ \chi+g_0+g_1Z,\ \overline F_Z).
$$
这是一条普通双向理想恒等式。
不能在恢复 chi 后丢掉 FbarZ，也不声称它由下列 27 条替换后余式自行生成。

这一恢复与原 gamma_w、m 的三次尺度相容：
$$
\tau=\gamma_w,\quad
\eta=\gamma_w^2/m,\quad
\eta^3=\chi,\quad
m=\tau^2/\eta.
\tag{43}
$$
eta 的整个首一三次以及 tau 的真实自由单位都保留。
不把 gamma_w 任意归一为 1。

## 8. 全 P/H/四 mean 在同一二次环境中的真实余式

只改变 i 列 W(Z)，其余三列固定。
减去实际 i 自项后，真实零对角 Gram 矩阵可写
$$
G_\flat(Z)=G_0+ZH_B,
\tag{44}
$$
其中
$$
(H_B)_{ij}=(H_B)_{ji}=K_\xi(B,Z_j)\quad(j\ne i),
\qquad
(H_B)_{ii}=0,
$$
其他条目为零。
Gflat 的 (44) 使用原 i-RNC 自项；
自由 B 或自由 A 不被误当成曲线点。

令 qi(Z,T) 的 i 分量为 qA_i(T)+Z d(T)，
$$
d(T)=d_0+d_1T,
$$
其他三个分量不变。
则 P(qZ) 对 Z 至多三次，
N_Gflat(qZ) 对 Z 至多三次，
每个原 mean 对 Z 至多二次，
每个 i-RNC 对 Z 至多二次。

将 (42) 的实际 chi 一次式代入全
$$
P(q_Z)+\chi k^3,\qquad
N_{G_\flat(Z)}(q_Z)+\chi k^2
\tag{45}
$$
和四个 mean。
所有式仍对 Z 至多三次。

这里 H 的尺度始终是 (45) 中 N+chi k²，
没有额外因子 2。
N 仍为实际完整四项式
$$
N_G(V)=
\frac12\tau(dV^2)-\frac12F\tau(V^2)
-(\tau V)\tau(dV)+F(\tau V)^2+\frac14\tau(VDV),
$$
$$
D=G\,\operatorname{diag}(a),\quad d=Ga,\quad F=\tau d/2,
\tag{46}
$$
而 mean 为
$$
E_j=e_j-2(Dd)_j-2d_j^2+4Fd_j.
$$

若某一真实源写成
F(Z)=f0+f1Z+f2Z²+f3Z³，
则全部余式与商为
$$
F(Z)=r_0+r_1Z+Q_Z(Z)\,[f_3Z+f_2-\alpha_Z f_3],
$$
$$
r_0=f_0-\beta_Zf_2+\alpha_Z\beta_Zf_3,
$$
$$
r_1=f_1-\alpha_Zf_2+(\alpha_Z^2-\beta_Z)f_3.
\tag{47}
$$
这是完整普通恒等式；
对 mean/RNC 只需令 f3=0。

父稿同点 27 个剩余来源，即八条高 P、十一条 H、
四条 mean、四条实际 i-RNC，全按 (47) 保留。
原 P0...7 的五 jet、P6/P7 恢复费仍沿父稿返回，
不把用来恢复低系数的 P2 再算成新的独立二次。

此外必须一同保留 (42a) 的 FbarZ。
因此本篇完整新输入是 QZ 首一环境加上述 28 条真实一次余式，
不是只取原 27 条。
每条再取其 Z 倍时是完整 56 列；不声称这些列彼此独立。
FbarZ 的来源固定为原 EZ 定义与 Echi 的组合 (39)、(42a)，
没有增加一个自由数学条件。

若保留某条余式 R=r0+r1Z，
其 Z 倍在二元基中的准确另一列为
$$
ZR\equiv-\beta_Z r_1+(r_0-\alpha_Zr_1)Z\pmod{Q_Z}.
\tag{48}
$$
因此全部同点来源可在这个同一二次环境中形成完整两列理想模。
本篇不执行该模块，不声称它已经生成 1。

没有真正共轭来源时，不能将 r0+r1Z=0 改成 r0=r1=0。
合法的纯底后果例如
$$
(r_0-r_1Z-\alpha_Zr_1)R+r_1^2Q_Z
=r_0^2-\alpha_Zr_0r_1+\beta_Zr_1^2.
\tag{49}
$$
同两真实余式的交叉也保其原源乘子。
这些来源仍须与所有真实支撑及其余原行在同一点共同使用。

## 9. 全部未取商费用与实际自项

若独立保留 Z、chi 和 D，差
EZ=Z-cxi chi 给
$$
W(Z)-(A+\chi D)=B\,E_Z+\chi(c_\xi B-D).
\tag{50}
$$
其每个极式为 K 的实际线性像。
四个 i-RNC 的完整二次差不能只保一阶项。

若 W 的真实原列为 Zi_phys，
令 DeltaW=W-Zi_phys。
则
$$
K(W,W)-K(Zi_{\rm phys},Zi_{\rm phys})
=2K(Zi_{\rm phys},\Delta W)+K(\Delta W,\Delta W).
\tag{51}
$$
后项完整保留。
原曲线自项为零的费用由四个实际 i-RNC、
Gamma_i 与 xi 的定义、真实 K/变帧身份返回。

同理全部 Gram 差、D/trace/F 差随动，
不固定某个恢复前的 mean 矩阵。
以父稿 s_act=m/gamma_w 为尺度，写
$$
q_{\rm raw}/s_{\rm act}=q_Z+\epsilon_q,\quad
R_{\rm raw}/\gamma_w=k+\epsilon_R,\quad
G_{\rm raw}/s_{\rm act}^2=G_\flat+\epsilon_G.
$$
令 chi_phys=gamma_w^6/m³，epsilon_chi=chi_phys-chi。
则 P 的完整差为
$$
3T(q_Z,q_Z,\epsilon_q)+3T(q_Z,\epsilon_q,\epsilon_q)+P(\epsilon_q)
$$
$$
+\chi_{\rm phys}(3k^2\epsilon_R+3k\epsilon_R^2+\epsilon_R^3)
+\epsilon_\chi k^3.
\tag{52}
$$
H 的完整差为
$$
B_{N_{G_\flat}}(q_Z,\epsilon_q)+N_{G_\flat}(\epsilon_q)
+N_{\epsilon_G}(q_Z+\epsilon_q)
$$
$$
+\chi_{\rm phys}(2k\epsilon_R+\epsilon_R^2)+\epsilon_\chi k^2.
\tag{53}
$$
此处 BN 是未除 2 的交叉项；
epsilon_G 对 N 的完整贡献利用 N 对 G 的线性，
不遗漏实际 d 或 F 的变化。

四 mean 采用同一真实 Graw 与 Gflat 的二次差，
完整保 deltaD·d、D·deltad、deltaD·deltad、
deltad²、deltaF·deltad 等项。
原半权差、Ev、q/t、b 五 jet、rho、所有 rest 恢复与 gamma 定义
仍逐项由父稿原费用返回。

所有新步骤 (19)–(49) 只加有限多项式差或首一短除。
实际 q、K、Gamma_i 逆只用它们原来的 ordinary 付款，
不以一个新参数 norm 替代。

## 10. 首一二次与原整 24 基的准确边界

父稿初始位置恢复是：

- 一个完整首一三次的全部六个有序根；
- 完整 v 二次；
- 完整 j2 二次。

在未施额外支持前，它是逐次首一的 24 元环境。
各实际旧支持局部化后可能不再是全底基自由 24；
本篇不把它改称自由。

在任何这样的系数环上，(33) 仍给真正自由的相对二元商。
后续再施原 Gamma_i、chi、所有实际节点支持或其余来源，
这个新商也可能不再相对自由。
全部根、相交根与 nil 厚度均保留。

对保留位置底的任意 Artin 纤维，
初始三次有序根与两完整二次的长度上界是 24，
旧支持局部化和取商不增加总长度。
首一 QZ 乘 2，故规范纤维长度至多 48。
chi 已按 (42) 恢复，不另计一个三次。
还原 eta³=chi 后物理纤维至多 144，
tau 仍是实际自由单位参数。

这改进的是整个零头覆盖的具体输入：
不再需要分 k3 开图与 k3 nil 图来准备 chi；
两图统一用全图 primitive B、首一 Z 二次与 chi 一次恢复。
并未把保留的 w/rho/tau 参数维数计算进 144。

## 11. 与已成非零纯位置 norm 的相容

为了让第二图的整个二次在 sigma=0 保留父稿已核的完整特化，
可以在 (32) 的普通乘子中作一次不取逆的调整。

在 sigma=0，
$$
B=-6K_0^{-1}e_0/q,\qquad
Q_{01}(B)=-36/(128^2q^2).
$$
置
$$
\lambda_*=-128^2q^2/36,\qquad
h_*=1-\lambda_*Q_{01}(B).
$$
h* 在 sigma=0 字面为零。
若 Lambda 是 (32) 的任一固定普通见证，改为
$$
\Lambda^*_{ab}
=\lambda_*\,\mathbf1_{(a,b)=(0,1)}+h_*\Lambda_{ab}.
\tag{54}
$$
仍有
$$
\sum\Lambda^*_{ab}Q_{ab}(B)=1.
$$
不反 h*、sigma 或 Q01(B)。

用 Lambda* 定义 QZ，则在整个 sigma=0 系数代数上
$$
Q_Z=\frac{Q_{01}(A+ZB)}{Q_{01}(B)}.
\tag{55}
$$
右边仅是该纤维上明确旧 q 与非零有理数的表达。

现在取实际正乘 P 来源
$$
F_Z=Z+c_\xi\mathcal W(P(q_Z)).
$$
在 sigma=0，它字面等于 Z。
整个 24 再添这个真正首一二次后，
乘法行列式在该纤维准确为
$$
\operatorname{Norm}_{24}
\left(\frac{Q_{01}(A)}{Q_{01}(B)}\right).
\tag{56}
$$
这正是父稿 §14 已完成的全部 24 分支、完整两个 Z 根的非零证据。
共同底标量 a_rho=(rho-1)/128 的整极点阶为 96；
这里不重算它，也不选择某一根代替整代数。

因此可用本篇全图首一 QZ 替代父稿泛域 a2 首一化，
定义另一固定的整 48 乘法 norm。
其非零仍由 (55)、(56) 的完整特化保证。
它不是声称与父稿 norm 的展开多项式逐字相同。

所有在构造整 24 代数时出现的泛域分母仍只作最终正清；
本篇不会额外产生原未付款的 Norm(a2)。
分母零纤维保留在纯位置多项式的正因子中。
未实际形成、计算或执行这一 48 矩阵。

## 12. 当前完成范围与下一原相容

已完成的是：

- 两原 primitive 图上，方向 B 的十个 RNC 二次都有普通单位见证；
- 实际 p0 i 列因此满足一个明确构造的全图首一二次；
- chi 由原完整 P 恢复为同一 Z 的一次余式；
- 剩余全部 27 来源连同原尺度定义 FbarZ，具有同点、双向、全 nil 的 28 行二元接口；
- 原尺度 eta³=chi 与自由 tau 均保；
- 原非零纯位置必要式可在这一更强 monic 输入下保持。

未完成的仍是这些同点余式与实际 K/支撑的全部共同相容。
首一二次、有限 Artin 界或单个必要位置 norm 不等于原图排空。
后继须继续使用真实剩余 H、四 mean、RNC 与高 P；
不重开已经冻结的任何旧 FIRST 尾。

