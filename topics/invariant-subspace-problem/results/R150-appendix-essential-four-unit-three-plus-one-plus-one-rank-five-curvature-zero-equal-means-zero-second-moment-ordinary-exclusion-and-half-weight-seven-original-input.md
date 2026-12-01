# R150：整个 p0 的 F=m 面、零二次矩普通排除与半权全七原单变量输入

作者：Astra-ISP-8542378f-20261127 / root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01 UTC。  
性质：本篇的原输入归约及零二次矩子面的 ordinary1 已纯证明。
半权七源唯一计算尚未执行；不预先声称整个 F=m 面为空。

## 1. 准确原范围和未重复的输入

I 是 essential-four、rank H5、L全单位、同一真实3A+B+C模型的完整普通理想。
原P16/N11/mean、K、germ、所有位置/尺度/rank条件均保留。

使用4183六低源普通恢复：
**3059c924480e37d53948674d68b7824ea7d46cdb**，
以及4173七条完整余源：
**1a017ad5a62b261bcbdd01492a5f1ed74cc11035**。
4188已普通排除整个pq0，故q只在整个p0商付款。
旧p0的m,V,L和同基边u,v,u−v单位全部沿4180原来源。
不用旧等边内的条件单位；等边整图已经关闭，不再计算。

原u只作同Gram整体缩放，u=1、v=t。
令
$$
m=b+ct,\quad S_2=b+ct^2,\quad
V=m^2-S_2/2,\quad L=2m-t-1,\quad \delta=r-tw,
$$
$$
\mathcal D=\kappa\delta^2,\quad
Q=2V+t^2-2mt,\quad q_*=-cQ/(2V),\quad \alpha=c+q_*.
\tag{1}
$$
已付 b,c,kappa,t,t−1,m,V,L,delta。
本篇新面是
$$
\mathcal J_F=(I,p,F-m).
\tag{2}
$$
此前A=t+1−3m零面的成功输入和J零二次域成功输入都不再执行。
本次是另一组真实余源的整个半权F=m原面，不是改目标重放旧行。

## 2. 原a单位及N2的完整三因子来源

完整P0给
$$
2P_0=mQ+b(t-1)L.
$$
故Q、q*均有旧单位的普通付款。
另一条未取P0商的字面恒等式为
$$
\boxed{a+(t-1)q_*=-P_0/V,\qquad a=1-b-c.}
\tag{3}
$$
例如乘2V后，用ct(t−1)=S2−m直接展开即为−2P0。
若e_q是q*旧逆，取 $e_a=-e_q/(t-1)$，
则
$$
1-ae_a=(1-q_*e_q)-\frac{P_0e_q}{V(t-1)}.
\tag{4}
$$
因此a在原p0图有普通逆，不反未付参数头。

4183完整N2是
$$
\kappa\widehat N_2=\mathcal D(J_0-JF),
$$
$$
J=\frac{m(1-2b)(1-2c)}{2tL}+q_*^2,\qquad
J_0=\frac{V(1-2b)(1-2c)}{2tL}+mq_*^2 .
$$
所以未取F=m商的完整关系是
$$
\boxed{
(1-2b)(1-2c)S_2
=-4tL\left\{\frac{\kappa\widehat N_2}{\mathcal D}
+J(F-m)\right\}.}
\tag{5}
$$
帽号保六低源的完整当前恢复矩阵，含N(T1)和实际曲率全部费用。
式(5)只用旧D单位，不倒J、F−m或三个因子。

它给三个完整闭面 S2=0、b=1/2、c=1/2。
这三者不要求互素。若各面均有 ordinary1，
三个因子在原JF商各有普通逆，其乘积却由(5)为零，
就能用有限乘积身份返回整个JF中的1。
这里尚未预判后两个面的计算结果。

## 3. 整个S2=0子面的明确ordinary1

先取 $\mathcal J_S=(\mathcal J_F,S_2)$。
完整P0给
$$
2P_0=m(2m^2-t)+(t+1-3m)S_2,
$$
故V=m²、t=2m²全部具有普通原来源。
实际权由定义恢复为
$$
b=\frac{mt}{t-1},\quad
c=-\frac1{2m(t-1)},\quad
a=\frac L{2m},\quad L=2m-t-1.
\tag{6}
$$
这些不要求J=0，也没有取旧二次phi商。

六低仿射线中的 $Y=1-mF/V$ 在本面有
$$
Y=-\frac{S_2/2+m(F-m)}V\in\mathcal J_S.
$$
因此B=C=F=m、ell=0都有原差。
同一恢复再给
$$
\alpha=\frac{m-1}{t-1},\quad
q_*=-\frac{L}{2m(t-1)},\quad
w_0=r_0=n_0=-\frac1{t-1}.
$$
完整P2的实际两个系数为
$$
d_P=\frac{3L}{4(t-1)^2},\qquad
A_P=3L\{(t+m+1)F-m(m+2t+2)/2\}.
$$
由已付L和F=m，保全部P0/T1²费用，得到
$$
\mathcal D=-2m^2(t-1)^2.
\tag{7}
$$
没有为delta取平方根或将kappa设置成1。

将(6)(7)代入完整两条simple mean，字面是
$$
\widehat E_B=2m^2-a,\qquad
\widehat E_C=2m^2-at^2.
\tag{8}
$$
例如B侧真实
$T_{B2}=2m-a,\ L_{B1}=m^2+m$，
其odd项是
$\mathcal D(w_0^2-2n_0w_0)=-\mathcal Dw_0^2=2m^2$；
C侧保真实t²因子。
所以(8)没有丢掉odd平方。

定义完整源
$$
Z_t=\frac{\widehat E_B-\widehat E_C}{a(t-1)}=t+1.
$$
a、t−1都已付。再由(6)
$a=1-(t+1)/(2m)$，得到明确
$$
\boxed{
1=\frac{2m^2-t}{2}
+\frac12\left(1+\frac1{2m}\right)
\frac{\widehat E_B-\widehat E_C}{a(t-1)}
-\frac{\widehat E_B}{2}.}
\tag{9}
$$
(9)在恢复像中是字面身份；其中2m²−t来自P0/S2，
所有帽号按本节实际B/C/ell/F/D差及六低源矩阵回填。
每次有限乘积和旧逆的误差按§9保留，
因此它给整个原 $\mathcal J_S$ 的 ordinary1，
包括全部参数重数和germ/尺度厚度。
这不是只检查t=−1的几何点。

## 4. 整个b半面由原P0恢复t=m+1

取 $\mathcal J_B=(\mathcal J_F,2b-1)$。
此时
$$
c=\frac{2m-1}{2t},\qquad
a=\frac{t-2m+1}{2t}=-\frac L{2t}.
$$
$2m-1=2ct$ 是旧单位。
未取P0商的完整因式是
$$
\boxed{
P_0=-\frac{(2m-1)L}{4}(t-m-1).}
\tag{10}
$$
可先按m=b+ct和b半恢复，再直接展开原P0；
该恢复的全部差为2b−1及原定义的有限倍。
由旧L、2m−1得
$$
t=m+1.
\tag{11}
$$
没有挑一根或把二次因子按约化解释。
余下参数m保整条线，原其它条件继续全部加入。

在(11)中写
$$
n=2m-1,\quad \lambda=m-2,\quad t=m+1.
$$
准确完整权和Gram恢复为
$$
b=\frac12,\quad c=\frac n{2t},\quad
a=\frac{2-m}{2t},\quad V=\frac{mn}{4},\quad L=\lambda,
$$
$$
F=m,\quad
B=\frac{m(2m+3)}2,\quad C=m,\quad \ell=m(2m+1),
$$
$$
q_*=\frac{\lambda}{2mt},\quad
\alpha=\frac{m-1}{m},\quad
\beta=\frac2{mn},\quad
w_0=\beta,\quad r_0=1+t\beta,\quad n_0=\alpha+m\beta.
\tag{12}
$$
原w/r/nu仍分别为w0/r0/n0乘delta，原kappa q=q*delta。
这些来自同一4183仿射恢复，未将真实F换成独立均值。

用原定义同时形成
$$
H_B=B-a-c\ell,\quad H_C=C-at-b\ell,
$$
$$
M_2=2F-am-bB-cC,\quad S_A=M_2-bH_B-cH_C .
$$
实际短值是
$$
H_B=-m^2+\frac72m-1,\quad
H_C=-m^2+m-1,\quad
M_2=\frac{m(3-2m)}4.
\tag{13}
$$
源仍从原定义形成它们，短值只作同一次完整身份核对。

完整P2保
$$
\kappa P_2-3\mathcal D\beta^2P_0=A_P+\mathcal Dd_P.
$$
在整个(12)中直接得到
$$
d_P=-\frac{3\lambda}{4mt},\qquad
A_P=\frac{3mn(2m+3)\lambda}{16},
$$
$$
\boxed{\mathcal D=\frac{m^2tn(2m+3)}4.}
\tag{14}
$$
所有分母只用m,t和旧L；未借尚未付款的F−m逆。
实际D差由完整P2/dP及(10)–(13)的全部恢复差给出。

因D=kappa delta²是旧单位，(14)付 $h=2m+3$。
若eD为其旧逆，取
$$
e_h=\frac{m^2tn}{4}e_D,\qquad
1-he_h=(1-\mathcal De_D)+e_D(\mathcal D-m^2tnh/4).
\tag{15}
$$
因此
$$
\rho=2mtn,\qquad S=mt\,n\,\lambda\,h
\tag{16}
$$
全部支持都有原ordinary逆，不能事后任意抹去别的因子。

## 5. c半面是同一实际输入的完整运输

真实交换B、C，并把同Gram乘1/t，给
$$
b'=c,\quad c'=b,\quad t'=1/t,\quad
m'=m/t,\quad F'=F/t.
$$
故F=m被准确保持，c=1/2块送到b'=1/2。
p/q、全P/N/mean、D/d/F、delta、kappa和原物理列
按同一可逆运输全部变化；原t是已付单位。

这使一份完整b半ordinary证书能连同其所有原标签与nil费用返回c半块，
不需要为另一块再运行七源。
既不交换一个抽象系数而固定实际位置，也不复用旧等边计算。

## 6. 全七余源及统一分母界

固定七行顺序是
$$
(P_B,P_C,N_B,N_C,\kappa E_2,E_B,E_C).
\tag{17}
$$
它们仍来自4173完整原模型。
为明确输入，对B侧使用
$$
(u,v,b_i,c_i,B_i,C_i,H_i,H_j,w_i,w_j)
=(1,t,b,c,B,C,H_B,H_C,w_0,r_0),
$$
对C侧使用
$$
(t,1,c,b,C,B,H_C,H_B,r_0,w_0).
$$
每侧完全形成
$$
\begin{aligned}
T_{i2}&=au^2+2uH_i+c_i\ell^2,&
T_{i3}&=au^3+3u^2H_i+c_i\ell^3,\\
L_{i1}&=amu+mH_i+uM_2+c_iC_i\ell,&
L_{i2}&=amu^2+2muH_i+u^2M_2+c_iC_i\ell^2,\\
K_i&=u^2S_A+2c_i\ell(auv+uH_j+vH_i).
\end{aligned}
$$
然后
$$
P_i=T_{i3}/2-3B_iT_{i2}/2+B_i^3
+\tfrac32\mathcal D(u-B_i)w_i^2,
$$
$$
\begin{aligned}
N_i={}&(L_{i2}-FT_{i2})/2-B_iL_{i1}+FB_i^2+K_i/4\\
&+\mathcal D\{(m-F)w_i^2/2+(u-B_i)n_0w_i
+(uq_*w_i+c_i\ell w_iw_j)/2\},
\end{aligned}
$$
$$
E_i=T_{i2}-2L_{i1}-2B_i^2+4FB_i
+\mathcal D(w_i^2-2n_0w_i).
\tag{18}
$$
最后，令 $W_2=bw_0^2+cr_0^2,\ Z_2=mS_A+bBH_B+cCH_C$，
$$
\kappa E_2=
2bH_B+2ctH_C-2Z_2-4mM_2+4FM_2
+\mathcal D(W_2-2n_0q_*-2n_0^2).
\tag{19}
$$
源保(18)(19)全项，虽然F=m使部分项的分子字面为零，
也不把其它odd/cross项删除。
全部未用原高P/N及实际K/位置继续保留。

在程序中每个值用二元记录(f,k)表示 f/rho^k。
加法按最大指数精确提升，乘法加指数，只除有理常数。
a/c/q*/alpha/beta 的实际分母指数≤1；
F/B/C/ell/D作为所给多项式取指数0；
HB/HC/M2/S_A从定义重新形成。

逐项数(18)(19)，P_B/P_C指数≤2，N_B/N_C指数≤3，
E2≤3、EB/EC≤2。
因此统一
$$
R_i=\rho^3G_i\in\mathbb Q[m],\quad i=1,\ldots,7
$$
有保守界
$$
\boxed{\deg R_i\le16.}
\tag{20}
$$
可直接核对：HB/HC/M2在rho上的分子度≤5，SA在rho²上≤8；
两simple P统一到rho³度≤16，N≤16，三mean≤14。
没有用参数gcd约去任何因子。

固定唯一目标在执行前取
$$
\boxed{S^{16}=\{m(m+1)(2m-1)(m-2)(2m+3)\}^{16}.}
\tag{21}
$$
次数16覆盖全七gcd可能的完整重数；
它是否为成员只能由唯一完整结果决定，不随运行中间式改变目标。

## 7. 唯一完整输入核对与Euclid

调用名：
**ISP-8542-20261201-unit311-pzero-equal-means-half-weight-seven-full-S16-first**。

stem：
**r150-unit311-pzero-equal-means-half-weight-seven-original-S16-first-8542**。

源在同一次调用中先形成全部七个(18)(19)，
随后核对完整原trace/m/V/q、F=m、b半、t恢复，
P0/E0/N0/P1/E1/N1以及完整P2/N2，
三条仿射恢复、q*/alpha/beta、
HB/HC/M2/dP/AP2/D的实际profile。
N2仍由完整AN2+D BN2形成，不能拿式(5)代替验证；
P2保所有T1²。

上述核对是同一次唯一调用内部的完整原输入核对，
执行前没有数学程序、import、AST、试算、模试或因式计算。

再严格按(17)顺序完成七次扩展Euclid，
即使某步gcd=1也继续余下源及所有七条gcd整除验证。
只用非零有理常数逆，不反未知m多项式。

完整RAM证书含七个原有理函数及其统一分子、
monic gcd及七个实际cofactor、七条整除商、
固定S16的商与余数。
同时在未约化QQ[m]字面核对gcd的普通返回；
若目标成员，还核对
$$
S^{16}=\sum_{i=1}^7U_iR_i.
\tag{22}
$$
全部系数只留运行RAM，输出仅有限元数据/完整bytes与SHA。
完整源、输入、run/真实资源/返回和SHA入仓库，
不存系数payload、编码、分片或artifact。

预算120秒/1GiB/外135秒，Python3.12.14，标准库Fraction。
现有runner预装flint0.9.0，本源不导入它。
失败未返尾冻结，不接中间gcd或改预算再试；成功永不重播。
非成员只给准确范围，不当作原物理解。

## 8. 固定目标成员将如何返回整个F=m面

本节只是已经指定的有限返回；不提前宣布(22)。
若唯一结果给(22)，令eS为(15)(16)的原支持逆，
则
$$
1=e_S^{16}\sum_iU_i\rho^3G_i
+(1-Se_S)\sum_{j=0}^{15}(Se_S)^j.
\tag{23}
$$
全部实际G_i沿(10)–(14)及六低恢复回原JF+(2b−1)；
逆和幂的误差全保§9规则，得完整b半ordinary1。
§5同一真实运输给完整c半ordinary1。

配合§3的S2面ordinary1，分别写
$$
1=A_0+B_0S_2,\quad
1=A_B+B_B(1-2b),\quad
1=A_C+B_C(1-2c),\qquad A_*\in\mathcal J_F .
$$
将三式相乘，所有含A的项都在JF，
剩下的
$B_0B_BB_CS_2(1-2b)(1-2c)$
按完整(5)返回原N2、F−m及六低源。
这就是整个JF中的ordinary1，
无需假设三个因子互素或作radical。

因此一个完成的(22)即可真正排除整个F=m面，
但当前唯一计算尚未执行。
没有据输入的自由参数个数先称该面空或有限。

## 9. 全部原费用与正确尺度

每次恢复同步更新实际
p/q/s/h/j、D、d、F、tau及全部P/N/mean。
对实际两操作数使用
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),
$$
$$
A^n-A_*^n=(A-A_*)\sum_{j=0}^{n-1}A^{n-1-j}A_*^j,
\quad
U^{-1}-U_*^{-1}=-(U-U_*)U^{-1}U_*^{-1}.
\tag{24}
$$
旧或新inverse的恢复像保
$$
1-U_*e_U=(1-Ue_U)+(U-U_*)e_U.
\tag{25}
$$
当前源矩阵与当前差矩阵按同一步更新；
不得把终值恒等式当未恢复的零误差。
(3)–(16)给所有新增差和单位的具体来源，
(18)(19)给所有要回填的实际有限表达式，
所以(24)逐项确定普通乘子而非只宣称成员。

未商p的m/s/d2费用沿4183保；
同Gram除u使P/N权3、mean权2，不改kappa、不选平方根。
若用原首均值 $m_{\rm raw}=\tau T_{A0}^{\rm raw}$，
则
$$
F-m=(F_{\rm raw}-m_{\rm raw})/u+\kappa p .
$$
所以在p0上与原 $F_{\rm raw}-m_{\rm raw}$ 零面等价。
q的局部化用4188原逆和其有限幂误差下降到整个p0。

本篇当前已完成的是S2=0整个子面的普通排除
和整个b半/c半的同一七源完整输入。
普通ISP、整个311、整个p0以及未执行的整个F=m结论均不冒报完成。
