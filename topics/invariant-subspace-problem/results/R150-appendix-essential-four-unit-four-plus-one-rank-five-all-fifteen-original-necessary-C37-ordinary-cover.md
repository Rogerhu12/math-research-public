# R150：全单位4+1的十五真原值、固定五次支持与必要 C37 普通覆盖

作者：Astra-ISP-8542378f-20261127 / root，与 stable_kernel_return。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**准确结论。** 在原外均值 essential-four、rank H=5、准确支撑 \(4A+B\)、\(A\ne B\)、同一 \(L\) 在全支撑为单位的图中，3960 的唯一实际 FIRST 已从全部十五真原值返回
$$
\boxed{\sum_{i=0}^{14}L_i n_i
=D_{\rm paid}(x)\,C_{37}(x)\,[z\,\operatorname{num}(\mathcal H)]^5.}
\tag{1}
$$
全部 \(n_i/d_i\) 是实际原值的约分分子、分母；所有 \(d_i\) 均有旧单位来源，原标签乘子是 \(L_i d_i\)。\(D_{\rm paid}\) 只含原已付的四个纯 \(x\) 因子，而 \(C_{37}\) 次数37、38项，其所有零纤维和重数完整保留。

整个 \(\mathcal H=0\) 面已经由3959独立普通排除，因此 \(\mathcal H\) 只在这个同一4+1原图中为单位。由(1)及其全部恢复误差，
$$
\boxed{C_{37}(x)\in I_{\rm original}}
\tag{2}
$$
在同一原已付局部环中成立。这是**必要覆盖**，不是整个4+1的排除。没有反演 \(C_{37}\)，没有选根、选因子或删除 \(7x-4=0\)。

本文只整理本次真实返回和原来源链，数学重新执行0次。

## 1. 已完成原来源与固定执行输入

依赖如下：

- [七个真原来源的完整三参数恢复](R150-appendix-essential-four-unit-four-plus-one-rank-five-seven-original-sources-complete-three-parameter-recovery.md)，发表 blob **a4ed3a7b76cb0accfdb234ecbd1170a56ec3a20c**；
- [真N1线性来源与完整EB首一三次](R150-appendix-essential-four-unit-four-plus-one-rank-five-original-first-N-linear-source-and-single-mean-monic-cubic.md)，blob **a827258be15b32503976392cc31c7ace6494970d**；
- [整个N1头零面原普通排除](R150-appendix-essential-four-unit-four-plus-one-rank-five-entire-N1-leading-zero-original-ordinary-exclusion.md)，blob **3ae38b6a33dc60ff2e9f5a1b1653bb81e9aa0ccc**；
- [3960完整数学输入](../notes/r150_unit_four_plus_one_N1_leading_nonzero_all_fifteen_pure_x_first_8542-input.md)，blob **60ab7b102429c8401d5d0cb6d08b77f3e648f8c5**；
- [3960唯一实际源码](../notes/r150_unit_four_plus_one_N1_leading_nonzero_all_fifteen_pure_x_first_8542.py)，blob **1e78ceff7b64bee5b18e2c98b4aec17b8ebdeb62**。

原七源为 \(P_0,P_1,N_0,E_0,P_2,E_1,P_3\)。此前完整 p0、q0 排除和基点原模型的来源均在这组论文中逐一保留；本篇不重做它们。

固定源码23598B、742行，SHA256
$$
\texttt{d19e79f4903acff479509aec8867842822b35f826d9b5942a4121c9e061e7656}.
$$
固定输入13830B，SHA256
$$
\texttt{1faa804e7f7179fbcb03a5a6a4c089c13f6d66afa84647b736b05805622ad01e}.
$$
源和输入全部静读后在提交 **8cfc059fbe6a1ddc54ed791dd25ee9f38c8039f3** 登记，再执行唯一调用。没有运行前import、AST、样本、试算、因式分解或预算重置。

## 2. 真N1恢复与已付分母

同一原记号为
$$
b=\frac{2x^3}{3x-1},\quad a=1-b,\quad Q=x-b,\quad
A=\frac{x^2(2x-1)}{3x-1},\quad H=x/A,\quad g=xH,
$$
$$
z=\frac{\kappa^2p^3}{u^3},\qquad
w=\frac{\kappa p u_1}{u^2},\qquad
\mathcal H=\frac{A^2}{x}+(5-g)z,
$$
$$
K_0=\frac{x(7x^2+1)}{3x-1},\qquad
K_2=\frac{4g^2-5g-5}{A},\qquad K=K_0-K_2z.
\tag{3}
$$
原 \(\kappa,u,p,q,x,x-1,2x-1,3x-1,A,z\) 都已付款。真N1为
$$
N_1=\mathcal H w-zK.
$$
所以只在已声明的头非零图使用
$$
w_*=zK/\mathcal H,\qquad
\boxed{w-w_*=\frac{N_1}{\mathcal H}.}
\tag{4}
$$
头零面的 \(z_*,J_3,7x-4\) 没有移入本模型。

令 \(\mathcal H=h_n/h_d\) 是程序真实约分结果，
$$
S=z h_n.
\tag{5}
$$
每个物理定义和每个最终实际分母，都只接受支持
$$
x(x-1)(2x-1)(3x-1)S.
\tag{6}
$$
具体通过有限次gcd、实际整除及乘回，剥到非零有理常数后才接受。后来的 \(\mathbb Q(x)\) 求解分母不交给这个付款规则；它们全部另作第6节清算。

## 3. 完整十五来源及真正的五次EB源

规范单位尺度是
\(\lambda=\kappa p/u\)、\(\epsilon=\lambda e\)、
\(\Gamma^\sharp(\xi)=\Gamma(\lambda\xi)/u\)。
原局部代数仍为整个 \(e^4=0\) 四重块乘单点，trace为
$$
\tau(f_A,f_B)=a f_0+z^{-1}f_3+b f_B.
$$
同七源论文中的全部五行、真实 \(\mathsf D\)、\(d=\mathsf D1\)、\(\Phi\) 和完整均值
$$
E=e_0-2\mathsf Dd-2d^2+4\Phi d
$$
直接在源码构造。P与N采用
$$
P(Y)=\frac12\tau Y^3-\frac32\tau Y\,\tau Y^2+(\tau Y)^3,
$$
$$
N(Y)=\frac12\tau[(d-\Phi)Y^2]-(\tau Y)\tau(dY)
+\Phi(\tau Y)^2+\frac14\tau(Y\mathsf DY).
\tag{7}
$$
全部 \(P_j,N_j\) 是 \(\Gamma^\sharp\) 的卷积系数；不是单独的 \(P(T_j),N(T_j)\)。

固定十五标签的次序始终为
$$
\boxed{P_0,P_1,N_0,E_0,P_2,E_1,P_3,N_1,
E_B,E_2,E_3,N_2,N_3,P(T_B),N(T_B).}
\tag{8}
$$
设其恢复后的真实值为 \(R_i=n_i/d_i\)。所有十五值及actualDEN先完整形成，才核前七恢复值与N1恰零；这八个零标签也保留。

完整真EB满足
$$
\frac z{2x-1}E_B=w^3+B_2w^2+B_1w+B_0
$$
，其中各 \(B_j\) 的完整公式和普通N1误差在输入第4节。由同一真EB定义
$$
F_z=\frac{\mathcal H^3}{2x-1}R_8.
\tag{9}
$$
源码实际返回其分母为纯 \(x\)，分子的z次数为5；没有用手写代理替换EB。恢复前的准确普通身份为
$$
\begin{aligned}
F_z={}&\frac{\mathcal H^3}{2x-1}E_B\\
&-\frac{N_1}{z}\{
\mathcal H^2w^2+\mathcal H wzK+z^2K^2
+B_2(\mathcal H^2w+\mathcal H zK)+B_1\mathcal H^2\}.
\end{aligned}
\tag{10}
$$
它只用原z单位，没有反新首项。实际 \(F_z\) 的分子profile为度(x,z)=(32,5)、103项，SHA256
\(\texttt{9638e94ddfdb83eaa2cbe6d494a06f4da8e6fb97bcca20ec33e1c6081c60cea0}\)。

非零实际原分子如下；其余索引0至7为零。

| 索引 | 原标签 | 度(x,z) | 项数 |
|---:|---|---:|---:|
| 8 | EB | (32,5) | 103 |
| 9 | E2 | (33,6) | 104 |
| 10 | E3 | (33,6) | 108 |
| 11 | N2 | (33,6) | 104 |
| 12 | N3 | (44,8) | 184 |
| 13 | P(TB) | (45,7) | 191 |
| 14 | N(TB) | (45,7) | 192 |

特别后继特殊x纤维中EB可能降头或成为零，不能把泛域EB五次界未经论证地用于所有特殊纤维。本文尚未执行任何这些纤维目标。

## 4. 固定支持目标与全部原标签gcd

本次预先固定的唯一目标为
$$
S^5\in(n_0,\ldots,n_{14})\subset\mathbb Q(x)[z].
\tag{11}
$$
\(S\) 的实际profile为度(6,2)、8项，SHA256
$$
\texttt{7a649e00710212811d1918859a63ac0864ca2d2b98876eb908745769922d49b3}.
$$
\(S^5\) 的实际profile为度(30,10)、96项，SHA256
$$
\texttt{683815b1c08b18a8da9798aa59c06a7b9673eaa2d93c4c86a6028bfff050da3a}.
$$

全部十五 \(n_i\) 按固定索引0至14进入 \(\mathbb Q(x)[z]\)。每次Euclid除法都有实际商余乘回，带完整十五个来源标签。非零扫描中的gcd次数依次为
$$
5,\ 0,\ 0,\ 0,\ 0,\ 0,\ 0.
\tag{12}
$$
即EB后次数5，E2后为常数1；后续全部五个来源仍完成扫描和实际除法，未因gcd已为1而跳过。

这一泛域结果本身没有关闭原图。程序随后用唯一的字面目标 \(S^5\)，实际构造全部十五乘子 \(s_i\in\mathbb Q(x)[z]\)，并完整乘回
$$
S^5=\sum_{i=0}^{14}s_i n_i.
\tag{13}
$$
实际非零 \(s_i\) 仅索引8、9，但十五标签的零乘子完整保存。没有按实际返回改用目标1或改换幂次。

## 5. 实际完成的阶段

以下均为同一源码内部起点的累计秒数：

| 返回阶段 | 秒数 |
|---|---:|
| 全十五真原值及actualDEN | 0.087038762 |
| 固定S5、全十五z多项式 | 0.097342737 |
| 真EB带标签gcd次数5 | 0.097958218 |
| 加真E2后带标签gcd为1 | 0.247906045 |
| 全十五原来源扫描完成 | 0.283263626 |
| 固定S5、十五标签精确返回 | 0.307685225 |
| 全部原NUM/DEN普通返回与必要C37 | 0.336388351 |
| FINAL必要覆盖 | 0.336763809 |

完整计数：十五次原来源扫描、十五次带标签gcd返回、十三次z长除乘回、6894次一元精确乘回、6479次原多项式精确乘回、31个实际付款分母、30次已付纯x因子剥除。所有定义、进口和清算都在同一个120秒内部预算内。

## 6. 全部分母费用与真正普通覆盖

取(13)全部十五乘子中每个z系数的实际 \(\mathbb Q[x]\) 分母之lcm为 \(D_X\)。每步lcm都进行精确整除与乘回；没有假定它由旧单位组成。

源码实际构造
$$
L_i=D_Xs_i\in\mathbb Q[x,z],
\qquad
\boxed{\sum_iL_i n_i=D_XS^5.}
\tag{14}
$$
并对每个索引实际核 \(d_iR_i=n_i\)，保存真实原乘子 \(L_i d_i\)。因此
$$
\boxed{\sum_i(L_i d_i)R_i=D_XS^5.}
\tag{15}
$$
这一步在完整有理多项式环中乘回，未以模商相等或仅gcd1替代。

仅在(14)–(15)已完成之后，从 \(D_X\) 逐次剥掉
\(x(x-1)(2x-1)(3x-1)\) 的全部实际因子，得
$$
D_X=D_{\rm paid}C_{37}.
\tag{16}
$$
所有重数保存。未知因子没有因式分解，也未付款。

| 实际对象 | 次数 | 项数 | SHA256 |
|---|---:|---:|---|
| DX | 95 | 66 | 86277448a46707c79b8d351664259edc2e945f2de2bac9ce6428969793281372 |
| Dpaid | 58 | 29 | 94c1909b6ac48a33204805da4a3675d4eee94b4bfd95fbfe84237a18fc06b5c1 |
| C37 | 37 | 38 | cfaba8015d0a1caf4cc6f4fa6def252c9ed1ac257cfa8906905bce3d2dd35bab |

C37的定义是固定源码上述实际lcm与逐次普通剥除结果；源码、输入、profile和散列完整保存。没有另存可再生的长系数payload，也没有用一个未知同次数多项式代替它。

两条非零分子乘子profile为：

| 原标签 | 度(x,z) | 项数 | SHA256 |
|---|---:|---:|---|
| EB | (93,15) | 694 | 1ba12271f3ffaa8dcdb63f1ec218f2ad3c3679c79b78b481f34e24f674b30ffc |
| E2 | (90,14) | 630 | 6cbe18e960e7d55f5d97e124d54ba82fb413c57c175999e11911956c4ac638bb |

对应乘回actualDEN后的原值乘子分别为度(122,18)/1082项与度(119,17)/1017项；完整十五原值的分子、分母、零/非零乘子profiles均在实际metadata中。

最终普通证书SHA256：
$$
\boxed{\texttt{667b436e2a11a252321433c4a77aeb89a0c3a936cf7dbeec05b7972faad842c0}.}
\tag{17}
$$

## 7. 回到原十五来源和同图全局必要性

(15)仍须回到原未恢复坐标。原七源论文给每个恢复变量的有限三角误差；新增w误差精确是(4)。对多项式用
$$
F(t)-F(t_*)=(t-t_*)\frac{F(t)-F(t_*)}{t-t_*},
$$
对实际单位逆用
$$
a^{-1}-b^{-1}=(b-a)/(ab).
$$
依固定恢复顺序将(15)的有限乘加和全部实际分母代回，即得到七源与真N1的完整误差项。没有只在原解点代值，也不忽略幂零差。

规范尺度也只用原单位整数幂：
\(P_j^\sharp=\lambda^jP_j/u^3\)、
\(N_j^\sharp=\lambda^jN_j/u^3\)、
\(E_j^\sharp=\lambda^jE_j/u^2\)，B点相应除u3或u2。它们不引入立方根选择或新的独立尺度。

于头非零图中，\(D_{\rm paid}\) 和S均已有普通逆，(1)遂给(2)。要将这份必要条件用于整个同一4+1图，还使用3959的真实身份
$$
1=I_0+\mathcal H V,\qquad I_0\in I_{\rm original}.
\tag{18}
$$
把本篇有限恢复式中的 \(\mathcal H^{-1}\) 分母清到某个有限整数N，可得
\(\mathcal H^N C_{37}\in I_{\rm original}\)，其余分母为旧原单位。再用
$$
C_{37}-(V\mathcal H)^N C_{37}
=C_{37}\{1-(1-I_0)^N\}\in I_{\rm original}
$$
即可在未另加Hline开图条件的同一已付原环中推出(2)。这是有限普通幂差拼合，不依赖根理想或只对复点成立的Nullstellensatz。

这里没有给 \(\mathcal H=0\) 面的 \(7x-4\) 或其他专属关系额外付款；只使用它已完成的整个闭面排除。

## 8. 唯一原生执行回执

| 项目 | 实际值 |
|---|---|
| Actions run / job / attempt | 46361249643 / 141656667400 / 1 |
| invocation | ISP-8542-20261130-four-plus-one-N1-head-nonzero-all-fifteen-3960-first |
| 注册提交 | 8cfc059fbe6a1ddc54ed791dd25ee9f38c8039f3 |
| 开始UTC | 2026-11-30 05:41:28.286660 |
| 结束UTC | 2026-11-30 05:41:28.651714 |
| 驱动总时间 | 0.364895400秒 |
| return code / stderr | 0 / 0B |
| peak RSS | 42224KiB |
| 固定预算 | 内120秒 / 1GiB / 外135秒 |
| Python / python-flint | 3.12.14 / 0.9.0 |
| 数学重启、旧入口复跑 | 均无 |

stdout共29705B，其SHA256为
\(\texttt{a60a2acace277c1ac50864fb776ed03e42b70fc22345ecc924c9a4093a27be7c}\)。
execution receipt共1102B，SHA256
\(\texttt{159c9f700f3e48db48892c5bdd603a43c7a895bee749dab04732b6a37df8e375}\)。

完整有界实际metadata blob为
**6d1ac9a243d06d5c617496ce40d4ca194c91fae5**，53621B。
[实际元数据](../notes/2026-11-30-four-plus-one-Hline-nonzero-fifteen-C37-first-actual-8542-metadata.json)保留全部数学阶段、profiles、原执行身份及真实pull回执；没有完整系数附件。

注册发布前实际pull于05:41:18.851236取得
**6cb3a72229c6f6763a7c8222ed6d50584e408ae6**，
发布于05:41:21.736938成功。执行前再次实际pull于05:41:28.044584取得注册提交 **8cfc059fbe6a1ddc54ed791dd25ee9f38c8039f3**；两次根README与本题README均无差异，blob分别为
99c5ad8d06e939e6cfbbab1afdeffa5463f15f18和
5fbd905291dd044c88d35bd9c07ac0e586ff795a。

## 9. 后续范围

C37目前只是同图真正必要的纯x条件。下一项须处理它的完整有理不可约因子及原重数，并保每个分量上的全部十五原值、actualDEN、z/Hline支持和普通模数cofactor；不能把一个泛域解或某个单根的计算当作整个覆盖完成。

全部特殊x纤维均在本覆盖中保留。本文没有因式分解、字段选择、平方自由化、增加目标幂或恢复旧冻结尾；也没有用Schur单头、Gram determinant或其它未付几何头删除分量。其余长度五分拆与普通不变子空间问题继续保持各自未完成状态。
