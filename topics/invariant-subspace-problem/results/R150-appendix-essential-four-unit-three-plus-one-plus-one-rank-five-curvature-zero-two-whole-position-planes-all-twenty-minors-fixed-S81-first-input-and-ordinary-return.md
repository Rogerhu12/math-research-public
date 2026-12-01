# R150：311 曲率零两张完整位置平面的全部二十个子式与固定 S81 原成员输入

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：完整静态输入证明及待登记源码；本篇编写期间数学执行、导入、AST、pilot、试跑均为0。

## 1. 原范围、实际新输入及尚未取得的结论

原 I 是 essential-four、rank H5、同一个 L 为单位、真实支撑
3A+B+C 的完整普通理想。全部原 P16、N11、五 mean、真实 K、
物理幅度、三 jet、支撑差与 rank 条件保持同一来源。

本篇只为 p=0 的两张真实 A=2、A=-6 位置平面准备一次完整新输入。
它使用前篇

41bd73baad1e0ae21531f8472adc2e853e61c39b，
26827字节、891换行，尤其§7–12、(26)–(49)，

已经逐项证明的原普通桥。前篇在一般311上先独立支付原 BN 系数理想，
再以实际 Hermite 右逆和五个合流 mean 支付 ambient C 系数；
没有借四邻旧 Omega_w、四条 Ui 或2+2特殊权重。

通用九元空间的定义源仍为
f6e1c09663e80c1145437984568d85dfc3dacc38，
20319字节、607换行，4166§2–3。
本篇不将该旧文的 degree45 或 CM 结论当成三重 A 限制后的有限性。

固定目标如下：在每个完整 QQ[s,pi] 系数环中，
对全部十个最大子式求同一个预定多项式 S_A^81 的 ordinary 成员判定，
同时返回全部十个实际原子式的多项式 cofactor。
两端共二十个源全部构造后，才开始任何一端的求解。

本篇没有预先断言 S_A^81 是成员，
没有断言位置有限、必要位置环为空或整个311为空。
第5节仅证明支持局部化为空时，固定81次幂足够；
因此目标不是试算后选出的幂。

这不是4215全七 QQ(t)[m] 未返 Euclid 尾的续算，
也不是4220或其它冻结输入的改名、改序、换幂或追加预算。
新输入只含下述两个固定10×9位置矩阵及原支持，
不导入那些未返商、gcd、resultant 或普通乘子。

## 2. 两张实际常数矩阵与完整九列

令 v(T)=(1,T,...,T^5)^t，位置坐标固定为
$$
s=x+y,\qquad \pi=xy,\qquad
f(T)=T^3-sT^4+\pi T^5.
\tag{1}
$$
x=0 或 y=0 表示相应 simple 点位于原无穷远，未删除这些面。

在两张实际 A 帧中，
$$
K_A=
\begin{pmatrix}
0&0&0&-q_0&5&-r_0\\
0&0&q_0&b_3&5r_0&-1\\
0&q_0&s_0&-4r_0&5&0\\
-q_0&b_3&-4r_0&-8&0&0\\
5&5r_0&5&0&0&0\\
-r_0&-1&0&0&0&0
\end{pmatrix},
\tag{2}
$$
$$
(q_0,s_0,r_0,b_3)=(-16,-42,3,16)
\quad\hbox{或}\quad(144,-234,-5,112).
$$
两者 det K_A=-25600。这些是原固定 K 的实际平移矩阵，
不是可变 Gram，也没有待付的位置分母。

令 C^0,...,C^9 为前篇(27)的十个完整 conic 系数矩阵。
为使 JSON 独立，以下同时列它们的非零上三角项；
对角外项按对称方式填写：

|nu|上三角的 (i,j,value)，下标0到5|
|---|---|
|0|(0,2,1)，(1,1,-2)|
|1|(0,3,1)，(1,2,-1)|
|2|(0,4,1)，(1,3,-2)，(2,2,2)|
|3|(0,5,1)，(1,4,-2)，(2,3,1)|
|4|(1,3,1)，(2,2,-2)|
|5|(1,4,1)，(2,3,-1)|
|6|(1,5,1)，(2,4,-2)，(3,3,2)|
|7|(2,4,1)，(3,3,-2)|
|8|(2,5,1)，(3,4,-1)|
|9|(3,5,1)，(4,4,-2)|

直接有 v^t C^nu v=0，全部十一次系数均为零。
置
$$
J_A=K_A^{-1},\quad
\ell_A(C)=\operatorname{tr}(J_A C),\quad
\ell_A(C^0)=-1/64,
$$
$$
D_A^\nu=C^\nu+64\ell_A(C^\nu)C^0,\qquad1\le\nu\le9.
\tag{3}
$$
这是完整 conic/trace-free 九元自由基，不选择某个未知 minor。

对任意对称 C，令 A_C=J_A C，并用全次数公式
$$
\begin{aligned}
d_l(T)&=\sum_{r>l}f_rT^{r-l-1},\\
\mathcal R_f(C;T)
&=\sum_{l,j=0}^5(A_C)_{lj}d_l(T)T^j
-f(T)\sum_{j>l}(A_C)_{lj}T^{j-l-1}.
\end{aligned}
\tag{4}
$$
这些是有限多项式求和，未反 f5=pi。
次数5到9字面消去，四次项为
$$
[T^4]\mathcal R_f(C)
=\pi\operatorname{tr}(J_A C)-(CJ_A\operatorname{coef}f)_5.
\tag{5}
$$

本次完整输入矩阵是
$$
M_A(s,\pi)=
\left[
\begin{array}{c}
D_A^\nu J_A(0,0,0,1,-s,\pi)^{\mathsf T}\\
[T^0]\mathcal R_f(D_A^\nu)\\
[T^1]\mathcal R_f(D_A^\nu)\\
[T^2]\mathcal R_f(D_A^\nu)\\
[T^3]\mathcal R_f(D_A^\nu)
\end{array}\right]_{\nu=1,\ldots,9}.
\tag{6}
$$
行顺序为六条 center 行，再四条 residue 行；
列顺序为nu=1,...,9。
每个条目在 QQ[s,pi] 中总次数至多1。

对i=0,...,9，删除第i行并保持其它行次序，定义
$$
d_i^A=\det(M_A)_{\widehat i}.
\tag{7}
$$
全部十个 d_i 都保留。每个总次数至多9。
前篇§11的两端 f=T^3 模7手算只证明这些多项式并非全零；
那个点 Delta_pos=0，不是物理解。
本输入不在该点进行物理取根，也不据此删掉任何一行。

## 3. 三个准确支持因子

令
$$
d(X)=-q_0X^2+5X-r_0,\qquad
e(X)=q_0X^3+b_3X^2+5r_0X-1.
$$
前篇(35)–(39)给同一实际两列
v_B=vhom(x,1)/d(x)、v_C=t vhom(y,1)/d(y)，以及
$$
\delta=r-tw=
\frac{t(y-x)}{D_d}W_A(s,\pi).
\tag{8}
$$
因此实际旧单位支持是
$$
\Delta_{\rm pos}=s^2-4\pi,\qquad
D_d=d(x)d(y),\qquad W_A,
\qquad
S_A=\Delta_{\rm pos}D_dW_A.
\tag{9}
$$

完整多项式为
$$
\begin{aligned}
D_d={}&q_0^2\pi^2-5q_0s\pi+q_0r_0s^2
 +(25-2q_0r_0)\pi-5r_0s+r_0^2,\\
W_A={}&-q_0^2\pi^2+5q_0s\pi-q_0r_0s^2
 +(5b_3+6q_0r_0)\pi\\
&-(b_3r_0+q_0)s+5(1-r_0^2).
\end{aligned}
\tag{10}
$$
所以S_A是非零、总次数至多6的固定多项式。

两张 JSON 表分别明确使用
$$
\begin{aligned}
D_+&=256\pi^2+80s\pi-48s^2+121\pi-15s+9,\\
W_+&=-256\pi^2-80s\pi+48s^2-208\pi-32s-40,\\
D_-&=20736\pi^2-720s\pi-720s^2+1465\pi+25s+25,\\
W_-&=-20736\pi^2+720s\pi+720s^2-3760\pi+416s-120 .
\end{aligned}
\tag{11}
$$
目标用这些未删因子的字面乘积(9)，不将W改成某个首一因子，
不反pi、ell、某个最高系数或某个九阶子式。

(8)的实际普通逆可取 e_W=t(y-x)/(delta Dd)，
并保原delta定义、germ恢复及所有旧逆费用。
Delta_pos由原B-C差平方付款，Dd由原两个simple尺度付款。
三者的实际父证据均是前篇§9–10；本篇不重新设定物理尺度。

有序两点仍由完整首一式
$$
x^2-sx+\pi=0,\qquad y=s-x
\tag{12}
$$
恢复。这一自由秩2覆盖保两共轭和pi=0面。
本次纯位置成员计算不选其中一根，也不把(12)作为减少源数的理由。

## 4. 每一个 minor 的原普通父式

沿前篇(30)–(34)，在每张实际 A 分量中已有
$$
C_{\rm amb}=\sum_{\nu=1}^9b_\nu D_A^\nu+\Xi,\quad
M_A\mathbf b=\mathbf r,\quad
1=\mathbf u^{\mathsf T}\mathbf b+e_0,
\tag{13}
$$
其中Xi、r、e0全部有完整原N、五mean及定义差的普通父标签。
u由一般311的原BN系数单位和实际Hermite右逆得到，
不是新纯位置单位或自由系数。

于是全部十条父式为
$$
\boxed{
d_i^A=
\mathbf u^{\mathsf T}\operatorname{adj}((M_A)_{\widehat i})
\,\mathbf r_{\widehat i}+d_i^A e_0.}
\tag{14}
$$
没有使用任何minor的逆。
在本次程序返回cofactor c_i以后，右边的普通乘子就是
c_i u^t adj(Mhat_i)和c_i d_i；
伴随是固定有限的八阶行列式多项式，而非待假定可逆的矩阵。

对于independent raw变量，前篇(43)–(49)已完整给出：

- raw C与真实 KUHN U^tK 的三项矩阵差，保两个实际操作数；
- N随G和Q同时改变的完整DeltaQ平方及交项；
- 五mean随D、d、F、Gram同时改变的所有二次交项；
- center及Rf的DeltaC行；
- 四个Hermite配对的epsilon_r/epsilon_s及其交项；
- 所有旧逆的原父见证及实际像差。

本篇沿同一个有费同态代入s=x+y、pi=xy；
若s/pi另作为原独立变量，则继续保s-x-y、pi-xy定义差。
不以只有一个标签名的“ordinary误差”替代上述实际父式。

## 5. 为什么固定81次幂足够：完整条件命题

以下是任意非零S的通用命题，先不假定本次源的成员结果。

设R=QQ[s,pi]，Ipos由次数至多9的有限组多项式生成。
则
$$
\boxed{
I_{\rm pos}R[S^{-1}]=R[S^{-1}]
\quad\Longleftrightarrow\quad
S^{81}\in I_{\rm pos}.}
\tag{15}
$$
右推左直接使用S在局部化中为单位。
左推右的证明必须保共同曲线与非约化厚度，具体如下。

### 5.1 非零Ipos及最大公因子

假设Ipos非零。令g为全部非零生成元的gcd，
k=deg g，0<=k<=9；写
$$
I_{\rm pos}=gJ,\qquad \gcd(J)=1,\qquad
\deg(\hbox{给定的J生成元})\le e=9-k.
\tag{16}
$$
这是证明用的分解。本次源码不先计算g或因式，
不靠取某个g分支来省略原十个源。

若局部化后Ipos为单位，g的每个不可约因子都必须除S。
每个因子在g中的重数至多k，因此
$$
g\mid S^k .
\tag{17}
$$
这里保g的所有重数，没有把g去根。

### 5.2 J为单位理想与k=9边界

若J=R，定义其商的长度为0。
由(17)，S^k属于gJ即可。

特别k=9时e=0，非零J的给定生成元均为常数；
gcd(J)=1迫J=R。这一边界不使用
“两个正次数互素多项式”的论证，也不把零长度当正长度。

### 5.3 proper J的二维Artin长度

若J proper，因gcd(J)=1，可在给定生成元的QQ常数线性组合中，
先取非零h1，再避开h1的有限个不可约因子取h2，使h1、h2互素。
若h1为非零常数，J已是单位理想，回到上一小节。
因此在proper情形二者正次数均至多e。

将h1、h2按各自实际次数齐次化。
两者没有共同齐次因子：新的无穷远因子只可能是齐次变量，
而实际次数齐次化的每个多项式都不被该变量整除。
其余共同因子去齐次后会违反原h1、h2互素。

固定两式的Koszul列因互素而正合：
若u h1+v h2=0，则h1整除v，随后所有关系是
(h2,-h1)的倍数。由此齐次Hilbert级数直接给交点总长度
deg(h1)deg(h2)，仿射部分长度不超过该数。
由于(h1,h2)包含于J，得到
$$
L=\dim_{\mathbb Q}R/J\le e^2=(9-k)^2.
\tag{18}
$$
不需要J约化，亦未声称原Ipos自身零维。

Ipos支持局部化为空蕴含(R/J)[S^-1]=0。
乘S是有限维QQ向量空间R/J上的幂零算子，
其幂零指数不超过L。因此S^L属于J。
与(17)相乘，
$$
S^{k+L}\in gJ=I_{\rm pos}.
\tag{19}
$$
而
$$
k+(9-k)^2\le81,\qquad
81-\{k+(9-k)^2\}=k(17-k)\ge0 .
\tag{20}
$$
乘上剩余非负幂即得(15)。

### 5.4 Ipos=0边界及本次源

若Ipos=0且S非零，R是整环，
所以Ipos局部化不可能成为单位理想，S81也不属于Ipos；
(15)仍成立，其前件为假。

本次两端Ipos非零由前篇§11的未局部化手工见证保证。
源码在构造全部十源之后核对这一事实；
若该定义检查失败，应报告输入/实现错误，不能临时换一个有利子集。

(15)是条件充分幂和完全成员判据，
不预先证明本次Ipos的局部化为空。
所有幂零、共同曲线和特殊最高头都仍在完整理想中。

## 6. 程序形成的每个源及其真实正规化

源码从精确JSON的完整K和十个conic矩阵开始。
先计算K的有理常数逆并核两侧乘积、det=-25600、trace pivot；
再形成全部九列和全部十行。

Rf按(4)的全和形成，不按降头后的片段代替。
程序核次数5到9的全消去和(5)的trace-free版本；
每个矩阵条目再核总次数至多1。

每行只清QQ常数分母、除整数content，得到
$$
\widehat M=\operatorname{diag}(r_0,\ldots,r_9)M,
\qquad r_i\in\mathbb Q^\times.
\tag{21}
$$
每一条目都实际核对hatM_ij=r_i M_ij。

全部十个最大子式用固定最后一列Laplace递推形成：
第k层保前k列的全部k行子集，
第k项递推恰对该子矩阵最后一列展开。
k=1,...,9，共5110个子项转移；
两端合计10220个转移，且没有多项式除法或参数头逆。

程序还核九条完整矩形子式恒等式
sum_i(-1)^i hatM_ij det(hatMhat_i)=0。
每个整数行列式只除带符号整数content，得到首项正的primitive源f_i。
于是
$$
f_i=c_i d_i^A,\qquad
c_i={\prod_{j\ne i}r_j\over\operatorname{content}
       (\det(\widehat M)_{\widehat i})}\in\mathbb Q^\times.
\tag{22}
$$
零源的content固定为1并原样记录。
(22)逐个以完整有理多项式实际核验，所有c_i保在证书中。

两张矩阵、全部二十个原子式及其(22)都形成完毕，
才发出ALL_TWENTY_ORIGINAL_POSITION_SOURCES并开始求解。
程序没有先试某个九行子集，也没有依一个常数minor提前返回。

## 7. 固定整数Buchberger及所有普通行

系数域始终为QQ，变量为(s,pi)。
不改成QQ(s)[pi]，不倒未知纯s或纯pi头。

单项式次序固定为grevlex(s>pi)；
两变量中相应排序键是(total_degree,s_exponent)。
对待约减多项式，按降序扫描可约减项，
再选最早加入基的可除首单项式。
中间多项式以整数primitive代表保存。

若当前多项式为F，选择基行G，首整数系数为lc(G)，
被消项系数为a，单项式位移为mu，则准确步骤是
$$
F_{\rm new}=
\frac{\operatorname{lc}(G)F-a\,s^{\mu_1}\pi^{\mu_2}G}{c},
\qquad c\in\mathbb Z\setminus\{0\},
\tag{23}
$$
其中c是该差的带符号content；零差约定c=1。
每一步只除非零QQ常数。

每次完整division都返回
$$
R=\alpha F+J(\mathbf f),\qquad \alpha\in\mathbb Q^\times,
\tag{24}
$$
并将右侧普通J实际展开到所核的多项式层检查。
所有R项均不能再被当前基的首单项式约减。
J的叶是实际十个primitive源，不是新增未绑定的成员标签。

最初十个源按删除行0,...,9完整处理；
零源、冗余源和余式为零的源也保完整记录。
随后pair队列固定按
(lcm总次数,lcm的s次数,基编号i,基编号j)递增。

唯一允许的跳过是两个首单项式互素的product criterion。
其理由可直接从两个首项的相消表示得到：
互素时S-polynomial有首单项式严格小于该lcm的标准表示。
其它pair全部形成完整S-polynomial、回核普通父行、做完整division。
非零余式作为新基行加入，仍由(24)绑定原十源。

队列清空后，程序核所有最终基对恰有一个记录；
数量为B(B-1)/2且(i,j)互不重复。
没有在出现常数基行时提前删掉未处理的原源或已有pair。
这些标准表示证明返回的是完整Groebner基，
并非只得到一些必要余式。

每个新基行的普通表示先准确核验，才作为后续核验的旧anchor。
anchor是已经通过的多项式恒等，不是“属于理想”的字符串假设。
整个来源DAG保持所有原叶、整数交叉乘法、
有理常数正规化和单项式位移。

## 8. 固定81条乘法边及全部十个原cofactor

目标不需要直接展开总次数可达486的S81。
令R0=1、A0=1、H0=0。
第j步对S R_(j-1)做上述完整division，得到
$$
R_j=\alpha_j S R_{j-1}+J_j(\mathbf f).
\tag{25}
$$
程序逐条准确核验这一多项式恒等式。
随后只按固定递推定义
$$
A_j=\alpha_j A_{j-1},\qquad
H_j=\alpha_j S H_{j-1}-J_j .
\tag{26}
$$
归纳给字面
$$
A_jS^j=R_j+H_j(\mathbf f),\qquad j=1,\ldots,81.
\tag{27}
$$
即使某一步Rj为零，仍记录并完成其后的全部固定81步；
不缩短目标，也不根据结果换幂。

最后除非零QQ常数A81，再将每个primitive叶按(22)替回：
$$
\boxed{
S^{81}=\frac{R_{81}}{A_{81}}+
\sum_{i=0}^9 C_i(s,\pi)\,d_i^A(s,\pi).}
\tag{28}
$$
完整十个C_i用实际多项式电路返回。
电路只允许QQ常数、s/pi单项式位移、加法和乘完整S；
没有未绑定的auxiliary source或未知参数逆。
每个原f_i叶的c_i因子实际附在相应d_i坐标上。

程序逐节点将来源DAG投影成十维cofactor DAG，
并输出十个最终根和全部投影行。
零cofactor也保根0，不能因其为零省略原源。
这些都是确定、有限、可展开的QQ[s,pi]多项式。

验证分为三层：

1. K/矩阵/子式正规化和所有(22)的完整多项式核验；
2. 全源、全pair和每个division(24)的完整多项式核验；
3. 全部81条(25)的完整多项式核验及固定有限递推(26)(27)。

本篇准确声称的是该完整ordinary电路已经按每条局部边可验证；
不声称另行展开了S81和全部高次cofactor再做一次大展开。
有限归纳(27)本身就是普通恒等式的完整证明，不依赖约化。

由于最终基完整，R81没有可约减项，
故R81=0恰好判定S81成员。
非零R81也连同(28)和全基原样返回；
不能因非成员再修改算法、支持、源顺序或目标幂。

## 9. 成员返回后怎样回到同一个物理普通理想

这一节是条件返回规则，不是当前执行结果。

若某端实际返回R81=0，将(14)代入(28)，得到
$$
S_A^{81}
=\sum_i C_i\left\{
\mathbf u^{\mathsf T}\operatorname{adj}((M_A)_{\widehat i})
 \mathbf r_{\widehat i}
+d_i^A e_0\right\}
=:B_A .
\tag{29}
$$
B_A属于同一原J_A=I+(p,A-Astar)，所有父费用沿(14)保留。

令实际旧支持见证为
$$
1-e_S S_A=\epsilon_S\in J_A .
$$
它可从三个因子的实际见证合成。
若z1=eDelta Delta_pos、z2=eD Dd、z3=eW WA，
则字面
1-z1z2z3=(1-z1)+z1(1-z2)+z1z2(1-z3)；
未免费删去各个逆的误差。

用固定有限几何和，完整ordinary1为
$$
\boxed{
1=e_S^{81}B_A+
\epsilon_S\sum_{j=0}^{80}(e_SS_A)^j.}
\tag{30}
$$
此式保所有nil厚度，没有用点集空性替代乘子。

若两端均实际返回成员，则分别收集为
1=B_+ +(A-2)h_+、
1=B_- +(A+6)h_-，其中B±属于I+(p)。
相乘并用前篇实际(A-2)(A+6)原身份，
得到整个p0的ordinary1。
差8的原CRT和两个射影图的有限覆盖均沿前篇§10；
不把某一端常数K用于另一端。

因此双成员若实现，所能推出的是1属于(I,p)，
即p在一般原311商中为单位。
这不是整个311空性。
如果只有一端返回，或另一端未完成，
不能跨端扩大结论。

若某端R81非零，(15)说明该纯位置必要环的支持局部化并非零环；
它仍不证明存在满足全部原高P/N/mean的物理解。
所有尚未使用的原条件保持，(28)作为完整返回多项式信息归档。

若程序在构造、求解或回返中达到预算，
只记录实际最后返回的完整阶段；
未返回的成员/非成员及ordinary尾一律不作结论。

## 10. 完整预算、输出位置与首次调用约定

固定一进程、两端合计预算为120秒和1GiB地址空间。
该预算包括全部两端原输入构造、全部二十个行列式、
全部Groebner处理、两套81步目标、cofactor投影、
普通回核、临时证书序列化与hash。
不为第二端重新给一个120秒预算。

源码首先import time并立即记录START；后续imports、输入构造及全部回返
均计入同一内部绝对120秒预算。
其余imports后设置RLIMIT_AS，并将SIGALRM剩余时间固定为
max(0.001,120-(time.monotonic()-START))；
不会在imports结束后重新获得完整120秒。
现有root启动器的外层timeout为135秒，供启动、终止和接收回执；
本篇不宣称启动器另有120秒外层timeout，内部截止按上述同一START计时。
输入必须作为已核exact JSON字节经stdin实际传入，
不能使用空stdin或另取默认profile。

两端完整formation先保存到
/tmp/r150-unit311-triple-A-all-ten-S81/formation.json。
每个完整端点返回后，包含全部多项式和DAG的证书存入同目录的独立临时文件；
输出其byte/hash后释放该端的大DAG，再处理另一端。
最后terminal.json只收小元数据和两端实际flags。

这些证书只保于RAM或runner临时存储。
公共库只登记源码、exact输入、本文、实际run回执和hash；
不把大矩阵/cofactor/临时证书正文提交公共库。
stdout仅打印阶段、小统计、路径及hash，不输出巨型单行证书。

现有canonical静态字节为：

- 源码 3b8f4d6c1bed7e4a12521d1d5fb68a240c790f8f，
  34284字节、882换行；
- 独立exact JSON 2f01e446087a74f81fd65601a940c462b1f66258，
  2895字节、89换行。

源码从上述JSON读全部K、十个conic、两套Dd/W以及固定顺序，
并核固定f系数、trace pivot和行顺序。
运行时另外记录实际源码与输入的SHA256；
静态Git blob身份和该运行字节hash同时保留，不混为同一hash算法。

完整源、exact输入及本证明登记后，
只有root在真实pull并读取两份README后首次调用。
本篇没有自行执行源码、导入、AST解析、模块试载、pilot、
小特化或任何数学运行；静态文本写入及byte/换行核对不属于数学预执行。

## 11. 结果记录应遵守的边界

预定完整terminal为BOTH_WHOLE_CHART_S81_CERTIFICATES_RETURNED。
其member_by_chart和both_members必须按真实返回读取；
进程exit0本身不能替代两个成员flag。

当两个完整证书实际返回时，可以用(28)准确描述各端ordinary结果；
物理结论还须按(29)(30)及旧CRT完整回填。
在此之前，本篇只提供新输入、条件界和可核验的返回规则。

本篇未选择有利minor、未反纯位置新头、未舍去pi=0、
未把一个复根当完整有序覆盖、未删子式最高项退化，
也未把任何旧计算的未返尾带入新输入。
