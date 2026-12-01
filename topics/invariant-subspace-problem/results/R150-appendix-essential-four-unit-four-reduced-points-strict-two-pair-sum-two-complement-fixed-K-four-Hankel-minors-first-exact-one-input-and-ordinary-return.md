# R150 FIRST定义：原固定K逆第五幂的全四Hankel子式、固定QQ[w] Euclid与唯一字面1

性质：完整执行前输入与普通返回证明。
本包准备过程中没有数学程序、导入、AST、试算或FIRST执行。
不预报成员性、最终gcd或原位置空性。

## 1. 三份固定输入与准确部署

唯一数学源码：

- blob c9a27f7f9876e58fec068d47628d6adb809e7858；
- 18536字节，517换行；
- SHA256 f894f697da0cf088d99e76484bb4682790cd763df5941f30e84dd74a26c0ffe9。

精确stdin JSON：

- blob 51ec7e2bb60974426b161094b2a9e2e810e5d97a；
- 1285字节，94换行；
- SHA256 4a2a76acf57fd18f3c302a8ccb92e3b5a1981688739c7cb1bcf20f4959035a2d。

完整父证明：

- blob 394885727af71e494b5ccecceabfcc59b6c58561；
- 21282字节，1014换行；
- SHA256 ace0cdcc597076b221b90ac1f5cef5e80db97b917b27d2da807846978a08d014。

上述三份均已create→fetch逐字核合。
本篇是另外的完整数学定义，不是要送入程序的JSON。

建议stem：

strict-sum-two-Kinverse-fifth-four-Hankel-one-FIRST

沿既有已修正launcher：

- notes/<stem>.py保存固定源码；
- notes/<stem>-input.md保存上述精确JSON，原字节送stdin；
- 本篇另存results中的输入证明或notes/<stem>-definition.md。

不得把本篇Markdown送给json.load，
也不把JSON仅放到launcher不会读取的另一个扩展名。

编号、invocation及实际首次派发由root统一确定。
尚未登记或执行。

## 2. 新目标及其与原物理图的关系

父证明已经给出以下新的有限普通链：

- 同一真实i列W=A+XB；
- 原mean首一二次QX=X²+aX+b；
- 八条真实曲线关系R_nu,j；
- 其完整余式r_nu,j+Xh_nu,j；
- 查询方向B=Kw逆e0的全部四个Hankel三阶子式，
  普通属于八头h的理想；
- 完整两primitive标记点图、真实Sym5运输及所有原误差。

本次计算仅处理原固定K逆第五幂曲线的四个固定子式，
不再计算旧Jpos、旧K0 PID、旧Sy960、旧五P恢复或其它冻结目标。

固定唯一目标是

$$
1\in(M_{012},M_{013},M_{023},M_{123})
\subset\mathbb Q[w].
\tag{I1}
$$

四个源全部先形成，顺序固定为012、013、023、123。
不得先试一个子集、先看数值点或先因式筛选。

若唯一目标完整成功，
本篇第9–12节把实际四标签乘子普通运回整primitive原帧，
再付八头共同理想，给同一原R/QX的完整X恢复。

这不会直接证明原严格总和二图为空，
也不付款某个单h头、Djet、任意物理Gram子式或单mean头。

若唯一目标非成员，则保完整最终monic gcd及原四标签。
不换成某个幂目标，不选根，不追加常数域扫描。

## 3. 原固定K与完整六坐标

坐标顺序始终为(1,t,t²,t³,t⁴,t⁵)。
固定矩阵为

$$
K_0=\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix},
\qquad\det K_0=-25600.
\tag{I2}
$$

定义

$$
V(w)=K_0^{-1}\operatorname{coef}(t-w)^5,\qquad
A_w=w^4(w+5).
$$

程序按父证明的完整原式构造六个多项式：

$$
V_0=-\frac{A_w-40w^2+16w+112}{128},\qquad
V_1=\frac{A_w-40w^2+16w-16}{128},
$$

$$
V_2=1-w,\qquad V_3=-\frac{A_w}{32},
$$

$$
V_4=\frac{-A_w-80w^3+432w-432}{40},
$$

$$
V_5=\frac{7w^5-5w^4-80w^3+432w-432}{8}.
\tag{I3}
$$

它随后逐行实际验证

$$
K_0V=(-w^5,5w^4,-10w^3,10w^2,-5w,1)^t.
\tag{I4}
$$

(I4)的六行都要返回。
没有从自由Gram、某个近似逆或未匹配的K变换制造源。

本次不需要程序重求固定K的逆。
(I2)的固定非零行列式由父证明给定；
(I4)实际核对使用的六坐标确是该原逆的第五幂像。

## 4. 全四源、齐次次数与无穷远源

对任意六列Z，定义

$$
\mathscr H(Z)=
\begin{pmatrix}
Z_0&Z_1&Z_2&Z_3\\
Z_1&Z_2&Z_3&Z_4\\
Z_2&Z_3&Z_4&Z_5
\end{pmatrix}.
$$

四个源为

$$
M_I(w)=\det\mathscr H(V(w))_I,
\quad I=012,013,023,123.
\tag{I5}
$$

全部四个三阶行列式按同一六项公式构造，
不根据中途结果更换行或列。

令

$$
\widehat V(\omega_0,\omega_1)
=K_0^{-1}\operatorname{coef}
(\omega_1S-\omega_0T)^5,
$$

$$
\widehat M_I=\det\mathscr H(\widehat V)_I.
\tag{I6}
$$

所有widehat M保持同一个完整齐次次数15。
即使某个Mi的有限w最高系数为零，
也不把齐次次数降掉。

程序还实际形成另一图的六坐标和全四源：

$$
V^\infty(s)=s^5V(1/s),\qquad
M_I^\infty(s)=\det\mathscr H(V^\infty(s))_I.
$$

然后逐个验证

$$
\boxed{M_I^\infty(s)=s^{15}M_I(1/s).}
\tag{I7}
$$

在任何一次Euclid之前，
(I3)–(I7)及全部四源都必须形成并验证。

固定原无穷远常数为

$$
V^\infty(0)
=(-1/128,1/128,0,-1/32,-1/40,7/8)^t,
$$

$$
\lambda_0=M_{012}^\infty(0)=3/327680.
\tag{I8}
$$

程序实际核对(I8)，以及

$$
\deg M_{012}=15,\quad
[w^{15}]M_{012}=\lambda_0,\quad
M_{012}(0)=1379/160.
\tag{I9}
$$

(I8)(I9)来自已经纯手证的固定K式。
它们不是针对未知gcd预先进行的数值pilot。

## 5. 固定全四Euclid与四个原标签

系数环严格为QQ[w]。
代码仅使用标准库Fraction及有限列表多项式，
不使用浮点、有理函数系数域QQ(w)、数值线性代数或模素数算法。

多项式采用升幂Fraction元组。
每个函数返回去掉高端零系数的不可变元组。
零多项式为空元组。

从g_−1=0、四标签全0开始，
按固定i=0,1,2,3，对当前g与第i源作完整extended Euclid。

每个除法都验证

$$
r_{\rm old}=q\,r_{\rm divisor}+r_{\rm remainder}.
\tag{I10}
$$

最后把实际非零gcd的有理常数首项除掉，
同时缩放左右两个乘子。
每个有理常数逆都有实际乘回等于1的检查。

若该步给

$$
g_{\rm new}=u\,g_{\rm old}+v\,M_i,
$$

四个源标签同时更新为

$$
c_j^{\rm new}=u\,c_j^{\rm old}+\delta_{ij}v.
\tag{I11}
$$

每一步都实际验证完整四标签身份

$$
g_{\rm new}=\sum_{j=0}^3c_j^{\rm new}M_j.
\tag{I12}
$$

即使某一步gcd已成为1，也必须处理其余固定源。
不能跳过其余源、删掉记录或改变次序。

阶段记录保存实际商、余式、左右乘子、monic缩放常数，
以及当时完整四标签的不可变编码快照。
没有把后续会原位改变的标签列表当作旧规则。

四步全部返回后，还要逐个正除全部四源，
实际验证

$$
M_i=q_i g\quad(i=0,1,2,3).
\tag{I13}
$$

(I12)(I13)共同证明原四源理想恰为(g)，
而不是只报告一个共同因子或仅报告“gcd1”。

## 6. 唯一目标和非成员分支

固定目标只有常数1。
在最终monic g上作一次完整除法

$$
1=q_{\rm target}g+r_{\rm target}.
\tag{I14}
$$

若余式为零，
把q_target乘实际四标签，并实际验证

$$
\boxed{1=\sum_{I}c_I(w)M_I(w).}
\tag{I15}
$$

本次没有其它试探目标或参数分支。

若余式非零：

- 完整保g及它的四原标签；
- 完整保全部(I13)与(I14)；
- 不因式、不取根式、不选某个常数域；
- 不丢原g的重数；
- 不改试F^degree、某个旧单位幂或其它目标；
- 全局八头付款与X无新头恢复均不得宣布完成。

Mi中M012已经非零，
因此g=0应是不可能的输入错误，代码会如实报错，
不会把零理想当作含1。

## 7. 成功时两个primitive图的实际普通1

本节只在(I15)确已返回后执行。
它是同一目标的固定普通运输，不是第二个搜索目标。

设

$$
D=\max_I\deg c_I,\qquad N=15+D,
$$

$$
u_I(s)=s^D c_I(1/s).
$$

零乘子保零，不通过降低15来改变N。
由(I7)(I15)得到

$$
\boxed{s^N=\sum_Iu_I(s)M_I^\infty(s).}
\tag{I16}
$$

程序完整形成这些实际uI并核对(I16)。

令

$$
M_{012}^\infty(s)=\lambda_0+s\psi(s),\qquad
z=-s\psi/\lambda_0.
$$

lambda0是(I8)的实际非零有理常数。
定义完整有限多项式

$$
G_N(s)=\lambda_0^{-1}\sum_{j=0}^{N-1}z^j,\qquad
T_N(s)=(-\psi/\lambda_0)^N.
$$

则

$$
1=M_{012}^\infty G_N+z^N,\qquad z^N=T_Ns^N.
\tag{I17}
$$

程序完整展开并分别核对这两式。
因此另一图的实际四乘子为

$$
c_I^\infty=T_Nu_I+\delta_{I,012}G_N,
$$

$$
\boxed{1=\sum_Ic_I^\infty M_I^\infty.}
\tag{I18}
$$

(I18)也要以完整多项式实际乘回。
没有仅在s=0取一个值后宣布整个无穷图成立。

程序最后取全部cI与cI∞系数分母的实际正整数LCM，
记为D_const，并验证其乘后系数全部为整数，
以及两个实际普通身份

$$
D_{\rm const}=\sum_I(D_{\rm const}c_I)M_I,
$$

$$
D_{\rm const}=\sum_I(D_{\rm const}c_I^\infty)M_I^\infty.
\tag{I19}
$$

这里只清QQ中的实际常数分母。
不存在被悄悄反演的未知w多项式分母。

## 8. 完整primitive覆盖与全部nil

(I15)(I18)分别覆盖omega1单位、omega0单位两个图。
在原primitive坐标环中，(omega0,omega1)是单位理想。

还可以完全正乘给出同一个有限普通胶合。
设

$$
N_0=15+\max_I\deg c_I,\qquad
N_1=15+\max_I\deg c_I^\infty.
$$

将(I15)(I18)按实际次数齐次化，得到

$$
\omega_1^{N_0},\ \omega_0^{N_1}
\in(\widehat M_{012},\widehat M_{013},
\widehat M_{023},\widehat M_{123}).
\tag{I20}
$$

每个乘子由相应实际cI的齐次化给出。

若1=a omega0+b omega1是原primitive覆盖见证，
展开其N0+N1−1次幂。
每一单项必含omega1^N0或omega0^N1；
按这一固定阈值分组，再代(I20)，即给原普通1。

这保所有非约化底环和全部位置零头，
不从点上无共同零直接跳到普通理想成员性。

本次机器直接核的是两个图的(I15)(I18)(I19)。
(I20)及primitive二项式合成是本输入已明确的有限普通证明，
不冒称机器另展开了高次数的全齐次二项式。

## 9. 从原四子式到真实查询方向的四子式

本节所有构造已在父证明第6–8节完整给出。
这里把成功时的实际乘子逐项接入，
避免只作零集推断。

两原帧为

$$
M_0(w)=\begin{pmatrix}w&-1\\1&0\end{pmatrix},\qquad
M_1(s)=\begin{pmatrix}1&0\\s&1\end{pmatrix}.
$$

记Klambda=S5(Mlambda)^tK0S5(Mlambda)，
Blambda=Klambda逆e0。
在各图中

$$
V_\lambda=-S_5(M_\lambda)B_\lambda.
$$

完整Catalecticant协变为

$$
\mathscr H(S_5(M)Z)=S_2(M)\mathscr H(Z)S_3(M)^t,
\qquad \det S_2(M_\lambda)=1.
$$

因此对每一个原行组I，字面

$$
M_I^\lambda
=-\sum_{J}
\det\!\bigl(S_3(M_\lambda)^t_{J,I}\bigr)
\det\mathscr H(B_\lambda)_J.
\tag{I21}
$$

I、J均遍历全部012、013、023、123。
所有4×4项都是已给实际Sym3矩阵的明确三阶子式。

令c_I^0=c_I、c_I^1=c_I∞，并定义

$$
\tau_J^\lambda
=-\sum_I c_I^\lambda
\det\!\bigl(S_3(M_\lambda)^t_{J,I}\bigr).
$$

将实际(I15)或(I18)代(I21)，得到字面

$$
\boxed{1=\sum_J\tau_J^\lambda
\det\mathscr H(B_\lambda)_J.}
\tag{I22}
$$

这里的全部逆只在旧QQ常数及原实际帧中。
没有把某个单子式倒入系数环。

## 10. 八个实际头的ordinary单位及X恢复

保父证明同一点的

$$
W=A+XB,\qquad Q_X=X^2+\mathfrak aX+\mathfrak b,
$$

$$
R_{\nu j}=r_{\nu j}+Xh_{\nu j}-Q_Xd_{\nu j}.
\tag{I23}
$$

父证明第6节逐列行列式差商给

$$
\det\mathscr H(B)_J
=\sum_{t=0}^2\sum_{\nu=1}^2
h_{\nu,j_t}D_{J,\nu,t}.
$$

用(I22)的实际tau，明确置

$$
\sigma_{\nu j}
=\sum_{\substack{J,t\\j_t=j}}\tau_JD_{J,\nu,t}.
$$

于是

$$
\boxed{1=\sum_{\nu,j}\sigma_{\nu j}h_{\nu j}.}
\tag{I24}
$$

(I24)是普通单位理想，而非仅仅在域上的满秩。
也没有付款任何单个h。

进一步定义

$$
C_*=\sum_{\nu,j}\sigma_{\nu j}r_{\nu j},\qquad
T_*=\sum_{\nu,j}\sigma_{\nu j}d_{\nu j}.
$$

从同一(I23)字面得到

$$
\boxed{
X+C_*=\sum_{\nu,j}\sigma_{\nu j}R_{\nu j}+Q_XT_*.
}
\tag{I25}
$$

因此若本次目标完整成功，
同一原R/QX商中X的恢复是X*=−C*，
不再需要父证明条件F开图中的F逆。

原i位置和幅度由父证明的完整八R递推给出：

$$
x_i^*=L_1(W),\qquad
\Gamma_i^*=2W_0,\qquad
1=W_0k(x_i^*)+\vartheta.
\tag{I26}
$$

vartheta及全部六坐标差均有实际R乘子。
本次不把W0的二次范数取逆。

每个剩余原多项式F(X)的完整代换误差使用

$$
F(X)-F(-C_*)=(X+C_*)\,\Delta_XF.
\tag{I27}
$$

Delta_XF是有限幂差商，全部其他原变量固定。
所以全部高P/H、四mean、双方曲线和旧支撑
都可以在同一个恢复值X*上普通双向返回。

实际图仍需满足这些剩余原来源。
(I24)或(I25)不能被写成原物理理想含1。

## 11. 原P/H、K、幅度、半权和mean费用

(I23)–(I27)的完整原来源沿父证明第3–5及第11节，
这里明确分层，不能把模型身份称为未取商raw身份。

首先四曲线C2…C5到八R的正向返回使用实际W0旧单位，
其付款为

$$
1=\kappa_iW_0+\kappa_i(W_{{\rm phys},0}-W_0).
\tag{I28}
$$

完整Kw/i列差为

$$
K_w(W_{\rm phys}-W)
=\epsilon_z-\epsilon_KW_{\rm phys}.
\tag{I29}
$$

epsilon_z含全部独立查询、Ui=2m、幅度和归一恢复差；
epsilonK含原固定K及真实Sym5帧的有限定义差。

曲线Cj(W)的正向来源保
Wphys与W的所有线性、平方差。
八R的反向位置递推还保最后第五坐标差、
kappa与Gamma的真实定义，未取RNC商前不删自项。

两个自然Gram自项为

$$
G^\natural-G^\flat
=4K_w(W,W)e_ie_i^t
+K_w(Z_b^*,Z_b^*)e_be_b^t.
\tag{I30}
$$

其平方和交叉项全部进入原mean差。
原D、d、F同时随动；
不只替换某一条Gram边而保持F不变。

QX是父稿同三个rest mean的实际组合。
所以若写原归一mean为Eraw=Emodel+epsilonE，
则QX由实际原mean乘子减同乘子的epsilonE返回。
其分母是实际alpha、s和gj，
不是规范代表或未知norm。

b列仍由原五P-jet的完整链恢复：

$$
F_j=P_j+\frac{3E_v}{r^2}\tau V_j,
$$

$$
\ell_b(B_j-B_j^*)
=F_j-\{S_j(B_{<j})-S_j(B_{<j}^*)\}.
\tag{I31}
$$

ell_b=3(2u−3)/(2r²)是同图旧单位。
没有重新使用已消费P2来建立另一独立二次。

原公共尺度仍为同一个

$$
s_{\rm act}=m/\gamma_w,\qquad
\chi=\gamma_w^6/m^3.
$$

P与H的完整实际误差，原独立m、半权、Ev、邻值和幅度差，
均沿同一父链回填。
没有引入另一自由尺度或外部mean。

对有理叶始终使用实际有限式

$$
\frac A d-\frac{A^*}{d^*}
=\frac{d^*(A-A^*)-A^*(d-d^*)}{dd^*}.
\tag{I32}
$$

最后正乘真实d、d*，不只乘商中的规范代表。
(I24)(I25)如先保独立模型变量，
其每个系数也按同一固定变量顺序做有限差商。

这样原raw行等于模型行加完整epsilon时，
(I25)实际读作

$$
X+C_*=
\sum_{\nu,j}\sigma_{\nu j}
(\widetilde R_{\nu j}-\epsilon_{R,\nu j})
+(\widetilde Q_X-\epsilon_Q)T_*.
\tag{I33}
$$

若X及其恢复参数也独立，
再加它们的原有限定义差。
这明确给原标签，不省掉误差，也不把系数头当原零源。

本次机器核到(I19)的固定四源层；
(I20)–(I33)是已预写的有限普通运输证明，
不冒称运行另计算了整个物理多变量消元。

## 12. 全剩余系统和范围

八R与父稿i的四条真实曲线在原旧支撑上普通双向。
五个真实低P/H行仍按整条a+Xb保留。

若(I1)成功，
每个primitive实际帧都可用(I25)恢复同一最后查询，
并按(I26)恢复同一真实i点和幅度。
两图通过实际Sym5及原幅度变换相接。

仍保原十个高P、十一个H、四mean、
b曲线和所有实际支撑、权及共同尺度。
没有删掉Djet²层、k3零头或任何低查询的零头。

固定K的结论不依赖选择哪个互补标签i。
可在4216各真实互补CRT分量中分别使用同一四源证书，
但不得把它迁成原Ui−2m的全局单位或整个严格总和二图空性。

若(I1)非成员，父证明首一十五次保留层继续有效。
由g的实际四源乘子及(I21)和父证明的逐列差商，仍有g属于八头理想。
因此仅在八头共同零层保完整g=0，在其N次厚层保完整g^N；
这不是整个原物理图都满足g=0，也不由非成员推出物理解存在。
不声明其中某个因子已经关闭，也不追加域内目标。

## 13. 资源、输出和精确失败边界

一次总预算固定为：

- 数学源码120秒，导入/定义、全部源形成、Euclid和两个图的普通回返共用；
- 内存1GiB；
- 外部135秒；
- 没有子块重置时钟、重启或分段续算。

源码在首个time导入可读时钟后立即置START，
随后导入、所有定义、stdin、证书序列化和SHA均计同一个120秒。
原生runner另记录从进程启动起的实际总时间。
signal与每个主要多项式循环的绝对时钟检查同时保留。

stdout总量硬限制65536字节，
只输出短事件、次数、项数、实际系数bytes/hash和状态。
没有可再生系数表输出。

实际完整系数、四标签、Euclid商余、两图乘子、
整数清分母和所有固定输入在RAM中完整编码。
编码为升幂有理系数，每个分子/分母用带符号十六进制字符串；
分母由Fraction规范为正。
完整canonical RAM JSON有字节数和SHA256。

这说明运行实际形成并验证的完整对象的身份；
不把未印到stdout的系数表冒称为已附在发表文本中。

任何checkpoint只证明其实际已返范围。
必须以完整FINAL中literalOneMember和
bothPrimitiveChartOrdinaryOne均为true，
并核对实际exit/resource状态，才可使用成功后果。

若只有部分gcd、只有有限图身份或没有完整FINAL，
未返尾按实际边界保留。
workflow绿色本身不作为数学成功。

实际非成员、数学失败或资源未返尾保原身份，
不换算法、目标、资源、源序、删除记录或分段补尾。
若发生确定的实现或传输错误，
仅按根README第12条如实处理修复次数和身份；
本稿不另设与既有授权冲突的永久禁修门。

## 14. 执行前状态

源码、JSON和本输入都只经过静态文本审读及元数据保存。
没有导入、AST、接口探测、数学运行、pilot或预筛选。

下一步由root全文静审固定包后，统一登记唯一FIRST。
在真实结果返回以前，保留两种数学结果及全部资源失败边界。
