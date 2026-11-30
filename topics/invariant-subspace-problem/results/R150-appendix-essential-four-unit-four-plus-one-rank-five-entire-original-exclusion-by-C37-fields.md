# R150：rank H=5 全单位4+1整个原分支排除，C37全常数域及五重厚度的十五来源普通合成

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 完成定理与准确范围

在原外均值 essential-four、rank \(H=5\)、准确长度五支撑 \(4A+B\)、\(A\ne B\)、同一 \(L\) 在两个因子上均为单位的分支，完整原理想记为 \(I_{4+1}\)。本篇完成
$$
\boxed{1\in I_{4+1}}
\tag{1}
$$
在该支撑图原已付局部环中的普通来源身份。因此，**整个 rank \(H=5\)、全单位 \(4+1\) 分支排空**。

新增实际输入3967处理既成必要 \(C_{37}\) 的全部有理不可约因子和原重数。三个完整常数域都实际返回十五原值、实际分母和模数 cofactor 的普通证书；原五重因子经有限幂差恢复，最后返回
$$
\boxed{\sum_{i=0}^{14}Y_i\,d_iR_i
=K_{\rm old}\,[z\,\operatorname{num}(\mathcal H)]^{61}.}
\tag{2}
$$
这里 \(R_i=n_i/d_i\) 是同一实际物理来源，\(Y_i\) 是有限普通加乘DAG中的多项式，\(K_{\rm old}\) 只含旧已付纯 \(x\) 因子。再与3959的整个 \(\mathcal H=0\) 面普通1有限合成，得到(1)。

本篇不把 rank \(H=4\) 的单位四重点加孤立零点结论移入；单点B的原 Frobenius 权始终为单位。也没有付款一般图中的 \(7x-4\)，没有选复根、选嵌入、删原重数或把泛域gcd1当作原图排空。其余长度五分拆及普通 Hilbert 不变子空间问题不由本篇解决。

本文只整理已完成的原来源和3967真实返回。写作、取metadata及合成期间，数学程序重新执行0次。

## 2. 同一原图、尺度及全部既有付款

依赖：

- [长度五原代数与rank缺陷](R150-appendix-essential-four-outer-mean-length-five-algebra-and-rank-defects.md)；
- [全单位4+1原基点配对、完整mean/P/N及半根单位](R150-appendix-essential-four-unit-four-plus-one-rank-five-base-pairing-mean-and-half-root-units.md)，blob **7fe86788180ad10ff36db5a6dafe1a14afdb38f5**；
- [整个q0原排除](R150-appendix-essential-four-unit-four-plus-one-rank-five-entire-q-zero-original-exclusion.md)，blob **de6433c3a5e2dbc1493b7f6732651cb6115018dc**；
- [整个p0原排除](R150-appendix-essential-four-unit-four-plus-one-rank-five-entire-p-zero-original-exclusion.md)，blob **d54a2463d86f0d5f70fb55c408776b718b6c73cd**；
- [七个原来源完整三参数恢复](R150-appendix-essential-four-unit-four-plus-one-rank-five-seven-original-sources-complete-three-parameter-recovery.md)，发表blob **a4ed3a7b76cb0accfdb234ecbd1170a56ec3a20c**；
- [真N1线性来源与完整EB首一三次](R150-appendix-essential-four-unit-four-plus-one-rank-five-original-first-N-linear-source-and-single-mean-monic-cubic.md)，blob **a827258be15b32503976392cc31c7ace6494970d**；
- [整个N1头零面普通排除](R150-appendix-essential-four-unit-four-plus-one-rank-five-entire-N1-leading-zero-original-ordinary-exclusion.md)，blob **3ae38b6a33dc60ff2e9f5a1b1653bb81e9aa0ccc**；
- [全部十五原值的必要C37普通覆盖](R150-appendix-essential-four-unit-four-plus-one-rank-five-all-fifteen-original-necessary-C37-ordinary-cover.md)，blob **38c2e24b3fe4b9b00431d4808cb3b754c051560b**。

原代数为 \(\mathscr R[\epsilon]/(\epsilon^4)\times\mathscr R\)，同一 \(X=u_{\rm curve}/L\) 和 trace 满足
$$
\tau(f_A,f_B)=a(f_A)_0+\kappa(f_A)_3+b f_B,\qquad
a+b=1,\qquad \kappa,b\in\mathscr R^\times.
$$
这里小写 \(u=K(X_A,X_B)\) 是已付的基点配对，不是上式的曲线向量。原 \(\kappa,u,p,q\) 已由上述同图完整闭面排除支付。七源恢复采用
$$
x=\frac{\kappa q+bu}{u},\quad
b=\frac{2x^3}{3x-1},\quad a=1-b,\quad Q=x-b,
$$
$$
A=\frac{x^2(2x-1)}{3x-1},\quad H=\frac{x}{A},\quad g=xH,\quad
z=\frac{\kappa^2p^3}{u^3},\quad w=\frac{\kappa p u_1}{u^2}.
\tag{3}
$$
原已付单位包括
$$
\kappa,u,p,q,x,x-1,2x-1,3x-1,A,z.
\tag{4}
$$
a、w及其余新头不在(4)内。

规范化只用整数幂的原单位：
$$
\lambda=\kappa p/u,\qquad
\epsilon=\lambda e,\qquad
\Gamma^\sharp(\xi)=\Gamma(\lambda\xi)/u.
\tag{5}
$$
因此规范 trace 是
$$
\tau(f_A,f_B)=a f_0+z^{-1}f_3+b f_B.
$$
没有由z选取p或任何立方根。原系数运输为
$$
P_j^\sharp=\lambda^jP_j/u^3,\qquad
N_j^\sharp=\lambda^jN_j/u^3,\qquad
E_j^\sharp=\lambda^jE_j/u^2.
\tag{6}
$$
单点值采用相应的 \(u^{-3}\) 或 \(u^{-2}\)。

## 3. 真N1恢复及完整十五来源

定义
$$
\mathcal H=\frac{A^2}{x}+(5-g)z,\qquad
K_0=\frac{x(7x^2+1)}{3x-1},\qquad
K_2=\frac{4g^2-5g-5}{A}.
$$
同一真N1完整身份为
$$
N_1=\mathcal H w-z(K_0-K_2z),\qquad
\boxed{w-w_*=\frac{N_1}{\mathcal H},\quad
w_*=\frac{z(K_0-K_2z)}{\mathcal H}.}
\tag{7}
$$
本节至第8节先在 \(\mathcal H\) 非零图工作；第9节明确消去这一额外开图条件。

五个实际行不是自由Gram。沿七源论文的完整有理恢复，写其系数为
\(D,\Phi,L,C,U,M,T,V,J,\mathcal R,\mathcal S\)，则
$$
\begin{aligned}
T_0&=(ze^2+zQe^3,1),\\
T_1&=(-2ze-zQe^2+z^2\mathcal R e^3,w_*),\\
T_2&=(z-zQe+z^2\mathcal S e^2+z^2T e^3,zU),\\
T_3&=(zQ+z^2\mathcal R e+z^2T e^2+z^2V e^3,z(D-a)),\\
T_B&=(1+w_*e+zUe^2+z(D-a)e^3,0).
\end{aligned}
\tag{8}
$$
这些符号的恢复顺序、七原误差与全部分母在所引七源论文中给出；3967源码完整自含构造同一组式子，未以新代理替换。

对 \(Z=(Z_0,Z_1,Z_2,Z_3;Z_B)\)，实际
$$
\mathsf DZ=aZ_0T_0+
z^{-1}(Z_0T_3+Z_1T_2+Z_2T_1+Z_3T_0)+bZ_BT_B,
$$
$$
d=\mathsf D1=(x,L,zM,zJ;D),\qquad \tau d=2\Phi,
$$
$$
e_0=aT_0^2+2z^{-1}(T_0T_3+T_1T_2)+bT_B^2,\qquad
E=e_0-2\mathsf Dd-2d^2+4\Phi d.
\tag{9}
$$
P与N使用完整有限乘法：
$$
P(Z)=\frac12\tau Z^3-\frac32\tau Z\,\tau Z^2+(\tau Z)^3,
$$
$$
N(Z)=\frac12\tau[(d-\Phi)Z^2]
-\tau Z\,\tau(dZ)+\Phi(\tau Z)^2+\frac14\tau(Z\mathsf DZ).
\tag{10}
$$
原 \(P_j,N_j\) 是
\(\Gamma^\sharp=T_0+\xi T_1+\xi^2T_2+\xi^3T_3+\cdots\)
的真实卷积系数；一般不能改成 \(P(T_j),N(T_j)\)。

固定十五标签保持如下次序：
$$
\boxed{P_0,P_1,N_0,E_0,P_2,E_1,P_3,N_1,
E_B,E_2,E_3,N_2,N_3,P(T_B),N(T_B).}
\tag{11}
$$
全部十五真实值 \(R_i=n_i/d_i\) 和每个实际约分分母都先形成，随后才核索引0至7由七源及(7)恢复恰为零。它们的标签和恢复前普通误差仍保留。

令 \(\mathcal H=h_n/h_d\) 是程序真实约分结果，固定
$$
S=z h_n.
\tag{12}
$$
所有物理定义及实际 \(d_i\) 只接受
$$
x(x-1)(2x-1)(3x-1)S
\tag{13}
$$
的因子支持，逐次实际整除、乘回到非零有理常数后才付款。特别 \(\mathcal H\) 分母 \(h_d\) 只含旧纯x单位。任何后续未知纯x分母不并入(13)。

非零实际原分子的z次数依次为
$$
5,\ 6,\ 6,\ 6,\ 8,\ 7,\ 7
\tag{14}
$$
，对应索引8至14。其它八个原分子为零。新常数域目标采用事前固定 \(S^8\)；不能把泛域EB五次界用于EB在特殊域中降头或变零后的全部原理想。

## 4. 已成必要C37的准确输入身份

3960已从全十五原来源实际返回
$$
\boxed{\sum_i O_i n_i
=K_{\rm old}\,C_{37}\,S^5.}
\tag{15}
$$
其中 \(O_i\in\mathbb Q[x,z]\)，所有actualDEN均已回乘；原值乘子为 \(O_i d_i\)。

| 实际对象 | 次数 | 项数 | SHA256 |
|---|---:|---:|---|
| 旧实际清算 \(D_X\) | 95 | 66 | 86277448a46707c79b8d351664259edc2e945f2de2bac9ce6428969793281372 |
| 已付 \(K_{\rm old}\) | 58 | 29 | 94c1909b6ac48a33204805da4a3675d4eee94b4bfd95fbfe84237a18fc06b5c1 |
| 必要 \(C_{37}\) | 37 | 38 | cfaba8015d0a1caf4cc6f4fa6def252c9ed1ac257cfa8906905bce3d2dd35bab |

\(K_{\rm old}\) 只含(4)中的四个纯x因子，普通清算给
\(D_X=K_{\rm old}C_{37}\)。旧普通证书SHA256为
**667b436e2a11a252321433c4a77aeb89a0c3a936cf7dbeec05b7972faad842c0**。

3967在同一120秒预算内自含生成这一已成功必要输入，核对其实际profile后接新的全部常数域目标。它没有调用3960旧独立执行入口，没有把输入构造另记作新结论，也没有重跑任何冻结数学尾。原数学前缀逐字保留；新源只追加新全C37目标及其普通证书运输。

## 5. 一次完整QQ分解及每域的真实原返回

本次完整分解实际为
$$
\boxed{C_{37}=f_0^5f_1f_2,}
\tag{16}
$$
常数因子1。分解的全部因子和原重数如下：

| 因子 | 次数 | 重数 | 项数 | SHA256 |
|---|---:|---:|---:|---|
| \(f_0\) | 3 | 5 | 4 | 4d78cde2c65bcd52746201ce1f6297668dd15e6ef88add537fc3c3fa7d78e6f7 |
| \(f_1\) | 3 | 1 | 3 | d7879b729d5c2f75b71b6c6b906bd91088a3d1216cc5c4bab9e5064428753e19 |
| \(f_2\) | 19 | 1 | 20 | 305101b31eb385a9369032179744325fd1054092766ace64a09b48687ddc6a51 |

完整乘积(16)实际乘回。每次只在整个
\(K_j=\mathbb Q[x]/(f_j)\) 上工作，没有取某个复根、实根或嵌入。

每域先形成所有十五 \(n_i,d_i\) 的完整多项式代表和模数cofactor，再形成S及 \(S^8\) 的代表和cofactor。每域共32条实际原输入模数返回；三域共96条。系数域逆以 \(\mathbb Q[x]\) 中的Bezout多项式代表实际回乘，不反演z多项式，也不把actualDEN或某个首项额外当单位。

全部十五原分子按固定次序在 \(K_j[z]\) 中进入带十五标签的gcd。三域最后gcd的z次数分别为
$$
3,\quad0,\quad0.
$$
第一域不是gcd1，但其gcd确整除预定 \(S^8\)。三域均完整返回这个同一预定目标，没有换成其它幂或挑选来源。

将域内系数代表提升回 \(\mathbb Q[x,z]\)，源码实际形成并乘回
$$
\boxed{\sum_{i=0}^{14}A_{j,i}n_i+B_jf_j=S^8.}
\tag{17}
$$
同时逐个实际核 \(n_i=d_iR_i\)，所以(17)也完整返回十五原值形式
$$
\sum_i(A_{j,i}d_i)R_i+B_jf_j=S^8.
$$
没有额外的域清算单位。每条 \(B_j\) 都是真正普通模数cofactor；不是仅在 \(K_j[z]\) 中相等。

| 因子 | 全15输入及32模数返回 | 固定S8域内返回 | 完整普通(17)返回 | 非零原标签 |
|---|---:|---:|---:|---|
| \(f_0\) | 0.504502597秒 | 0.520110474秒 | 0.537384733秒 | EB、E2 |
| \(f_1\) | 0.574912028秒 | 0.605474414秒 | 0.649458876秒 | EB、E2、P(TB) |
| \(f_2\) | 0.717268251秒 | 3.000831314秒 | 3.416720769秒 | EB、E2、E3 |

所有零标签仍按(11)保留。三个完整普通base证书SHA256依次为：

- **536fa5d8f099cc753b8395f616dd5e3c7da6b25c9600ea5c081dbb04dab4ab5f**；
- **60d1e9a29693f3b127a44e3e104360b152b41bda7ba9821ac0d9c6587d81ba18**；
- **c4ea4910b4337d46563e6f73e0b2d0c36eae63a40529f90238f055dec63604f0**。

## 6. 五重厚度和累计全乘积的有限普通DAG

令 \(m_j\) 为(16)的原重数，\(T=S^8\)。从(17)定义固定有限和
$$
G_j=\sum_{\ell=0}^{m_j-1}
T^{m_j-1-\ell}(B_jf_j)^\ell.
$$
差幂公式直接给
$$
\boxed{
\sum_i A_{j,i}G_jn_i+B_j^{m_j}f_j^{m_j}
=S^{8m_j}.}
\tag{18}
$$
这是普通乘加恒等式。第一域保原 \(m_0=5\) 全厚度，不以平方自由因子或点集代替。

若此前累计恒等式为
$$
\sum_iL_i n_i+B_{\rm acc}F_{\rm closed}=S^E,
$$
新厚化恒等式为
$$
\sum_i a_i n_i+b f^m=S^{8m},
$$
则固定更新为
$$
L_i^{\rm new}=S^{8m}L_i+B_{\rm acc}F_{\rm closed}a_i,\qquad
B_{\rm acc}^{\rm new}=B_{\rm acc}b,
$$
$$
F_{\rm closed}^{\rm new}=F_{\rm closed}f^m,\qquad
E^{\rm new}=E+8m.
\tag{19}
$$
将两原恒等式代入立即得到更新后的普通身份，不需要反 \(F_{\rm closed}\)、b或任何未知头。

三次原重数及累计DAG都实际完成：

| 累计因子 | 原累计次数 | S指数 | 完整累计返回时刻 |
|---|---:|---:|---:|
| \(f_0^5\) | 15 | 40 | 0.537956681秒 |
| \(f_0^5f_1\) | 18 | 48 | 0.650158643秒 |
| \(f_0^5f_1f_2=C_{37}\) | 37 | 56 | 3.417700401秒 |

最后没有未处理因子，\(F_{\rm open}=1\)，而得到
$$
\boxed{\sum_iL_i n_i+B_{\rm acc}C_{37}=S^{56}.}
\tag{20}
$$
所有原重数返回均在其base普通式已完成后进行；不存在从“域内gcd已经为1”跳过模数或厚度的步骤。

## 7. 与必要C37的完整原标签合成

用(15)和(20)定义
$$
Y_i=B_{\rm acc}O_i+K_{\rm old}S^5L_i.
$$
准确相消给
$$
\begin{aligned}
\sum_iY_i n_i
&=B_{\rm acc}K_{\rm old}C_{37}S^5
 +K_{\rm old}S^5(S^{56}-B_{\rm acc}C_{37})\\
&=\boxed{K_{\rm old}S^{61}.}
\end{aligned}
\tag{21}
$$
再乘回每个实际 \(d_i\) 即是(2)。这没有把 \(K_{\rm old}\) 膨胀成S幂，也没有增加额外未知支持。

最终非零原标签恰为索引8、9、10、13，即
$$
E_B,\quad E_2,\quad E_3,\quad P(T_B).
$$
其余十一零标签和所有恢复误差仍保留。全DAG为97节点、32个多项式叶、14条普通证明规则，SHA256为
$$
\boxed{\texttt{450a9c1ab20c7fa5b9e94c6a2fa9ee125dcdaf576204c9cc70fcd6545ef20515}.}
\tag{22}
$$
完整最终普通原证书SHA256为
$$
\boxed{\texttt{057a0e1b79cf10820e368642a15989406cb53dbe41061e367e3cb056b1616f45}.}
\tag{23}
$$
最终原NUM/DEN返回在3.424302007秒完成，FINAL在3.424579658秒完成，状态准确为整个Hline非零原图ordinary unit。源最终记录本身没有先声称整个4+1；全图合成在下面完成。

## 8. 旧七源、N1与原尺度的普通回填

式(21)首先位于同一恢复模型。必须依原固定顺序回填：

1. \(P_0,P_1,N_0,E_0,P_2,E_1,P_3\) 给的七步恢复，其每个未恢复变量减恢复值都有真原来源及已付头；
2. 第八步w恢复的准确误差是(7)，不能把它只当解点代值；
3. 原分子 \(n_i=d_iR_i\) 和所有实际 \(d_i\) 都在(17)、(21)中明确保留；
4. 局部参数与原P/N/mean的运输使用(5)–(6)，只含原单位整数幂。

对每个多项式差，使用有限差商
$$
F(t)-F(t_*)=(t-t_*)\frac{F(t)-F(t_*)}{t-t_*};
$$
对每个已付逆，使用
$$
a^{-1}-b^{-1}=(b-a)/(ab).
\tag{24}
$$
因此(21)沿上述八步恢复给原理想的有限普通加乘身份，保全部非约化误差。这里没有从代数点集空性反推理想1，也没有把分子在商内相等误作原式相等。

在 \(\mathcal H\) 非零图，(4)、(12)–(13)支付 \(K_{\rm old}\) 与S，所以(21)及全部回填给
$$
1\in I_{4+1}[\mathcal H^{-1}].
\tag{25}
$$
这就是本次全C37计算实际支付的开图结论。

## 9. 与整个头零证书拼回同一4+1全图

3959已在未加Hline非零条件的同一原已付环中返回
$$
\boxed{1=I_0+\mathcal H V,\qquad I_0\in I_{4+1}.}
\tag{26}
$$
该来源是整个头零面、全部九维和十五原式的普通1，不是单根排除。其普通证书SHA256为
**bd465ed4b73360c285d94a5ee5b14043f0cd07b0d21fd660d4932ebbc9379f84**；
不可变实际metadata为
**2400b30e79ed29a7ac0dc005906813bc843391c0**。
3959主提交 **3976cb97382fd10f9680ceb70db12b48f6fa526b**。

(25)的有限原表达中只有有限多个 \(\mathcal H^{-1}\) 幂。清掉这些实际分母，得到某个有限整数N及真正普通身份
$$
\mathcal H^N\in I_{4+1}.
$$
这里N由回填表达的有限实际分母决定；不把模型中的61冒称恢复前唯一所需指数。其余分母全是旧原单位。

把(26)乘入，使用固定有限幂差
$$
\boxed{
1=I_0\sum_{j=0}^{N-1}(\mathcal H V)^j
  +V^N\mathcal H^N}
\tag{27}
$$
便得到(1)。本步不用再运行程序，不取根理想，也不重新执行头零九维来源。

头零证明里条件支付的 \(7x-4\)、\(z_*\)、\(J_3\) 仅用于证成(26)。它们没有移入(3)–(25)的一般图，或作为C37分解的筛选条件。

## 10. 固定源码、数学输入与实际回执

3967固定源码：

- [全C37、十五来源、固定S8源码](../notes/r150_unit_four_plus_one_C37_all_fields_fifteen_sources_fixed_support_eight_first_8542.py)；
- blob **716b510101a05b2673baeaab87d35648fc1484b2**；
- 55071B、1532行；
- SHA256 **c81c9a880ea7afa6c352f3db335f9fbea86e0385662fea9e4c1f4a4bcd36cda3**。

固定数学输入：

- [完整FIRST输入](../notes/r150_unit_four_plus_one_C37_all_fields_fifteen_sources_fixed_support_eight_first_8542-input.md)；
- blob **693e4321f60e27658e8d7535446b8021b7287dba**；
- 20095B、472行；
- SHA256 **2700486a66c1e5dcaea22fd7f33b2774bfeaabafd9c16a5cd0f43cfe64a4258c**。

全部来源、完整分解、各域固定目标、原重数、普通cofactor和最终字面目标都在运行前固定。源码和输入先全文静读，注册后唯一实际调用；本文没有为它添加复测或其它执行。

| 项目 | 实际值 |
|---|---|
| Actions run / job / attempt | 46363747266 / 141664537569 / 1 |
| 唯一FIRST注册提交 | 8310d95eab498951e87ea08e827ece3266c165e2 |
| 开始UTC | 2026-11-30 06:04:23.247241 |
| 结束UTC | 2026-11-30 06:04:26.719843 |
| 驱动总时间 | 3.472337506秒 |
| return code | 0 |
| peak RSS | 62268KiB |
| stdout / stderr | 168618B / 0B |
| Python / python-flint | 3.12.14 / 0.9.0 |
| 固定预算 | 内120秒 / 1GiB / 外135秒 |
| restart / 外部timeout | 均无 |

stdout SHA256：
**6c8e7a28947460bc673dce1159bac7646f35babf745f7866e670f2f39137c662**。

完整实际metadata blob：
**b33f8a24f16d77739df2c784341c033718a2c24a**，111349B。它保留56条数学记录、全部真实receipt；177个完全相同的有界profile仅做字典引用去重，可按所载规则逐项恢复。没有省略字段、来源或方程，没有完整长系数附件。本文未从未保存的系数payload重建数学计算。

注册前实际pull于06:04:09.897375取得
**918565c59e1bd63cd93cf7f740b8b6a7d5933ab2**；
注册push于06:04:13.296693成功。执行前实际pull于
06:04:22.756864取得注册提交
**8310d95eab498951e87ea08e827ece3266c165e2**。
根README与本题README分别为
**99c5ad8d06e939e6cfbbab1afdeffa5463f15f18**、
**5fbd905291dd044c88d35bd9c07ac0e586ff795a**，两次实际pull规则均无变。

## 11. 已闭范围与后继

(1)覆盖原准确4A+B支撑中的所有物理位置、全部局部厚度、a零值、所有w值及全部特殊x纤维；旧p0、q0、基点配对零面、半根面和Hline0面均由各自完整普通证书并入，没有额外泛域假设。

这只完成原rank H5、同L全单位的4+1分拆。长度五其余分拆与其它原rank图须继续按同一真实P/N/mean和物理Gram处理，不从本分拆付款单位。普通Hilbert不变子空间问题尚未完成。
