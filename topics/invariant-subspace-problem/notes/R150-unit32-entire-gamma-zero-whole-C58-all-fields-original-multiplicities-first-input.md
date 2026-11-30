# R150：整个Gamma0的C58全部QQ常数域、原重数与十五真来源 ordinary FIRST

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-30 UTC。

## 1. 这是一个尚未执行的完整新目标

本文件固定一个真正新的目标：从已经成功返回的整个
\(\Gamma=0\) 必要多项式 \(C_{58}(x)\) 出发，处理它的**全部**
QQ不可约因子及全部原重数，并对各完整常数域中的十五条原来源给出
ordinary证书或准确保留整个未决因子。

本目标数学执行计数为0。没有import、AST、参数试值、预因式、字段试算、
pilot、旧入口调用或预算外系数提取。源码是静态文本；计数和SHA仅是文本操作。

唯一新源：

- 文件建议：
  **R150-unit32-entire-gamma-zero-whole-C58-all-fields-original-multiplicities-first.py**
- immutable Git blob：
  **10661b2b9311dc3bda65c3877858efd74e9c3fbf**
- 63537B，1639行。
- SHA256：
  **f6c886b1a96cd7495f627b040d7a8b36f8bc846a798ef0a4ffb276918c6d6e6a**
- create后已fetch原字节相同。
- 对应输入建议同stem加 **-input.md**。

根端登记后只作一个FIRST数学调用。完整输入生成、import、所有定义、
全QQ因式分解、所有字段、全部普通返回和最终拼接共享同一个120秒时限；
地址空间1GiB，外层135秒。计时在第一个 **import time** 后立即开始，
然后才导入其余模块及python-flint。没有分阶段重置时钟。

本篇不预先声称 \(\Gamma=0\) 排空，更不声称一般3+2或普通ISP完成。

## 2. 已成输入与其准确实际历史

成功的4031源固定为：

- 源blob **1ec2effdff563ae4b38207f34b6932251bf58d53**；
- 29516B，854行；
- 源SHA256
  **826fcb6c3433b4f5e58e6a5b5708d1e252e30545682a556c1a56511b0e2bdffb**；
- 输入blob **091e2cbe69d1f76c83d2d6315b7ae51d57a9edb5**；
- 15523B，SHA256
  **28458772b49291db554af830fd24700c5f192c16ab3b21d5eb3bee009526dbda**。

该旧目标已经全部成功返回，实际信息是：

- 注册main：**25f440608c510983d26a988019978669a2546a25**；
- run **46407488773** / job **141809498242** / attempt1；
- 2026-11-30 **11:14:55.755400–11:14:56.020355 UTC**；
- **0.264770063秒**，exit0，RSS35032KiB，stderr0；
- 14个数学记录全部返回；
- 全十五真Quad、十五个奇系数、七个恢复零行均返回；
- 八源gcd次数按固定序为3,0,0,0,0,0,0,0；
- 唯一固定支持目标 \(S^0=1\) 返回；
- 全十五NUM/实际DEN/RAW/完整Quad返回；
- 非零普通标签仅PB/PB1。

旧完整实际metadata不可变blob：
**0f5078247000a032506e26c9cc1ea5c6f3e3e0e1**，119258字符。
其stdout66617B，SHA256
**adbf70dca1f9e68fec439a63d5d16ed29e2bae0c7f3216b964c7cfb80f3d5a60**。

真实普通输入是
\[
\sum_{i=0}^{14}O_i(x,K)n_i(x,K)
=K_{\rm old}(x)C_{58}(x).
\tag{1}
\]
这里 \(n_i=d_iR_i\)，\(R_i\) 是原十五来源，\(d_i\) 是每个实际分母。

实际profile：

| 对象 | 度数/项数 | SHA256 |
|---|---|---|
| Dclear | x度64 | 95491d886659650208f0984c100ba115701430033b7583900a53acb68fb43fb1 |
| Kold | x度6 | 61577682a946a6aed56f19a0d498476883cc8653ee33641429b5f14e54b7e4f2 |
| C58 | x度58/59项 | 70dfc1579799c44eb90699cecc618906dd933398e5701d522048efdb53f5e1ee |

旧完整ordinary证书SHA256：
**7082e7c4151148ea5a65fe12e63b7268c963e5276fb173e226c4da1369f4f431**。

这些profile只是必要输入的准确身份。新程序在本次120秒预算内从完整原式
重新构成(1)及C58并匹配profile，不在预算外或另一个入口先生成它。

旧4031源从 **import time** 起到文件末尾的28601字符，在新源中**逐字相同**。
新文件头明确说明这些旧阶段标签描述的是本次必要输入阶段；不是再调用一次旧目标。
新字段代码只接在该完整前缀之后。没有改旧source或旧成功记录。

## 3. 原Gamma0图、真实尺度与已付分母

使用完整纯恢复：

[整个Gamma0两参数原恢复](../results/R150-appendix-essential-four-unit-three-plus-two-rank-five-delta-zero-entire-gamma-zero-two-parameter-original-recovery.md)

不可变blob
**2c57cf06763787f06a1e160a51cfd71c5c658521**，11278B/416行；
SHA256
**5375079b971f761801b8da25cdf825bff4e2bb701d7f0c758c33ab1a7e6d98f7**。

准确范围是原全单位rankH5、3+2图中的整个 \(\Gamma=0\)。
全图已刊原 \(t=0\) 排除及 \(v=p\) 排除支付 \(t\) 与 \(v-p\)；
原 \(\Delta t\) 关系据此支付 \(\Delta\in I_{\rm original}\)。

其中：

- 4016整t0：main **f536a43c491339ceac2a9937316ec3ff723776b0**；
- 4020整v=p、Delta0：main **4b37f43d82e1de6630665d757e7fd70fa6f9461f**。

本输入不把J0、chi、D−1或一般K首项当作单位。
新J0/chi0纯稿不进入本次支持或来源。

取
\[
c=2x-1,\quad g=3x-1,\quad
R_2=24x^2-29x+9,
\]
\[
N_3=108x^3-192x^2+106x-17.
\]
完整恢复为
\[
p=x/9,\quad A=2xg/9,\quad
v=2x(3x-2)/9,\quad b=2x(2-x)/3,\quad a=1-b,
\]
\[
D=\frac{xN_3}{2gR_2},\qquad K\text{为未逆的自由多项式参数},
\]
\[
F=(1-x)D-K+A.
\tag{2}
\]
这些式子保持全部P0、Gamma、Delta的普通误差，
而不是仅在某个复点上选一个解。

偶坐标：
\[
h=D-a,\qquad
e=2xF-xp-(b+v)D-A,
\]
\[
k=-4A(F-p)-4(xp-A)D+2ce,
\]
\[
j=e-av-k,\qquad M=2F-ax-bD-e,\qquad s=M-ap-bh-j.
\tag{3}
\]
真实E0符号为 \(e-e_*=-E_0/2\)，没有沿用相反号的旧误差。

令
\[
W=j-vh,\quad Z_G=s-2ph,\quad
H_o=pxc+A(K-p/2),
\]
\[
\chi=\frac{8-15x}{2g}-\frac{9K}{x}=-\frac{H_o}{pA}.
\]
原P2的准确偶部分及V头是
\[
E_{\rm even}=AZ_G+(A-c/2)W+pAD-3xp^2,
\]
\[
C_V=c(v-p),\qquad V_\Gamma=-E_{\rm even}/C_V.
\tag{4}
\]
\(V_\Gamma\) 是K的一次以下多项式，分母仅含下列五个实际x单位。

形成原来源时，系数代数始终为整个自由二次代数
\[
\mathbb Q(x)[K,t]/(t^2-V_\Gamma).
\tag{5}
\]
不选平方根、不以t逆构造原来源、不删V=0纤维。

## 4. 字面支持和它的唯一付款来源

原五个x支持：
\[
S_x=x(2x-1)(3x-1)(24x^2-29x+9)(6x-5).
\tag{6}
\]
它们由(2)及既刊p/A/c/v−p和Gamma0原恢复普通支付：
x由p，g由A及x，R2由Gamma0恢复，6x−5由v−p及x，c为原既成单位。

每个物理坐标、每个原来源的**实际**分母在输入阶段逐次以(6)的因子
整除付款；不会先声明全部QQ(x)分母可逆。

将(4)准确写成
\[
V_\Gamma=V_{\rm num}(x,K)/V_{\rm den}(x).
\]
\(V_{\rm den}\) 仅用(6)。原P2关系和已刊t单位给实际
\(V_{\rm num}\) 单位；这是支持中最后一因子的唯一来源。

固定字面支持：
\[
\boxed{S(x,K)=S_x(x)V_{\rm num}(x,K).}
\tag{7}
\]
不能反chi、D−1、未知K头、任何未知x因子，也不把旧QQ(x) Euclid
生成的Dclear因子自动支付。

## 5. 全部十五原来源先形成

实际乘法代数是
\(\mathbb Q[\varepsilon]/(\varepsilon^3)\times
\mathbb Q[\delta]/(\delta^2)\)，迹为
\[
\tau(z_0,z_1,z_2;y_0,y_1)=az_0+z_2+by_0+y_1.
\]
完整原五行：
\[
T_0=(0,0,p;1,v),\quad T_1=(0,-2p,q;w,r),
\]
\[
T_2=(p,q,s;h,j),\quad T_B=(1,w,h;0,0),
\quad T_{B1}=(v,r,j;0,k).
\]
其中
\[
w=\chi t,\quad q=(p\chi+c-2A)t,\quad
r=(v\chi+2A)t,\quad \ell=(x\chi+c)t.
\]
因此 \(T_1^2\) 与全部真实奇jet均保留。

真实D算子为
\[
\mathcal D Z=T_0(az_0+z_2)+T_2z_0+T_1z_1+
T_B(by_0+y_1)+T_{B1}y_0.
\]
令 \(d=\mathcal D1\)，原P/N/mean为
\[
P(Z)=\tfrac12\tau Z^3-\tfrac32\tau Z\,\tau Z^2+(\tau Z)^3,
\]
\[
N(Z)=\tfrac12\tau((d-F)Z^2)-(\tau Z)\tau(dZ)
+F(\tau Z)^2+\tfrac14\tau(Z\mathcal DZ),
\]
\[
E=aT_0^2+2T_0T_2+T_1^2+bT_B^2+2T_BT_{B1}
-2\mathcal Dd-2d^2+4Fd.
\tag{8}
\]
先从真实曲线
\(T_0+zT_1+z^2T_2\)、\(T_B+zT_{B1}\)
取完整P/N系数，再取原E的五个位置。

十五标签固定为
\[
[P_0,P_1,P_2,P_B,P_{B1},
 N_0,N_1,N_2,N_B,N_{B1},
 E_0,E_1,E_2,E_B,E_{B1}].
\tag{9}
\]
全十五Quad必须先形成；逐项返奇t系数为0，然后才取常数。
准确恢复零行是
\[
[0,1,2,5,6,10,11].
\]
实际八源固定顺序是
\[
\boxed{[3,4,7,8,9,12,13,14]
=[P_B,P_{B1},N_2,N_B,N_{B1},E_2,E_B,E_{B1}].}
\tag{10}
\]
所有零标签仍保留在每次ordinary返回中。

全十五实际来源写成
\[
R_i(x,K)=n_i(x,K)/d_i(x),\qquad
n_i\in\mathbb Q[x,K],\quad d_i\in\mathbb Q[x].
\tag{11}
\]
所有 \(d_i\) 在原物理分母支持中逐次付款。K不进入任何物理分母。
源形成后自含核八源K次数至多4、三个mean至多3。
不只沿用首个PB的实际次数，因为在某常数域上它可能降次或全零。

## 6. 一次完整QQ分解与所有字段

在本次预算内完整形成(1)后，匹配C58的度数/profile，
然后只调用一次完整QQ因式分解：
\[
C_{58}(x)=c_{\rm fac}\prod_\nu\phi_\nu(x)^{m_\nu},
\quad c_{\rm fac}\in\mathbb Q^\times.
\tag{12}
\]
所有 \(\phi_\nu\) 首一不可约，所有 \(m_\nu\ge1\) 原样保留。
按次数及完整系数串的固定字典序处理全部因子。
程序实际回乘(12)，不选择子集或复根。

对每个因子，使用**整个**常数域
\[
F_\nu=\mathbb Q[x]/(\phi_\nu).
\]
它的每次常数逆均有QQ[x]欧几里得普通身份
\(aA+\phi_\nu B=1\)。
仅允许这种常数域逆；不逆K多项式，不先删某个K头零面。

每个字段首先形成并普通返回全部31项：

- 十五个 \(n_i=\widetilde n_i+\phi_\nu q_i\)；
- 十五个实际 \(d_i=\widetilde d_i+\phi_\nu e_i\)；
- 一个字面 \(S=\widetilde S+\phi_\nu q_S\)。

所有K系数逐一保留。
这31个cofactor必须完整形成并记录后，才开始该字段固定八源扫描。
原分母在该字段可能为0；原分子/分母对和cofactor仍保留。
若 \(\widetilde S\ne0\)，原付款保证所有 \(\widetilde d_i\ne0\)；
源码准确核这一点，不通过逆0来构造原来源。

## 7. 每字段固定八扫描与唯一支持目标

从零gcd开始按(10)扫描所有八源，包括降为0的行。
即使gcd已经为1，仍对剩余行完成同序除法和十五标签返回。
各步都实际保持
\[
g_\nu(K)=\sum_{i=0}^{14}a_{\nu i}(K)\widetilde n_i(K)
\quad\text{in }F_\nu[K].
\tag{13}
\]
不会凭前两条的泛域结论跳过其余原标签。

若 \(\widetilde S\ne0\) 且 \(g_\nu\ne0\)，唯一目标是
\[
\boxed{\widetilde S^{\,\deg_Kg_\nu}.}
\tag{14}
\]
该指数事前由规则固定，不试多个幂。
实际做一次普通除法；余0时乘回完整十五标签。
若余非零，整 \(\phi_\nu^{m_\nu}\) 保留在Fopen，不另换目标、支持、顺序、源或算法。
若全部八源为0且 \(\widetilde S\ne0\)，也保留整因子与原重数。

独立确定的支持零情况：
若 \(\widetilde S=0\)，已返第31个cofactor直接给
\[
S=q_S\phi_\nu.
\tag{15}
\]
这是当前原开图上的整个字段已空的普通返回，
不需要倒某个原分母，也不是试加支持幂。
该支的十五原乘子全部为0，指数固定1。
所有十五输入及全部八扫描仍先完成。

## 8. 成功字段必须实际回原十五来源

在(14)成功时，将整个域中的十五乘子取唯一x次数低于
\(\deg\phi_\nu\) 的QQ[x]代表，记为 \(L_{\nu i}(x,K)\)。

必须在**普通QQ[x,K]** 中真正计算
\[
B_\nu=\frac{S^{e_\nu}-\sum_iL_{\nu i}n_i}{\phi_\nu}
\]
的完整多项式商，并实际回乘
\[
\boxed{\sum_iL_{\nu i}n_i+B_\nu\phi_\nu=S^{e_\nu}.}
\tag{16}
\]
所有提升后系数的分母只是非零有理常数，不是新的x或K单位。
支持零支(15)也是(16)，其十五 \(L_{\nu i}=0\)。

再逐项用全部十五**实际**分母返回
\[
\boxed{
\sum_i(L_{\nu i}d_i)R_i+B_\nu\phi_\nu=S^{e_\nu},}
\tag{17}
\]
并在原完整自由Quad代数中同样实际返回(17)。
不能只返回域内gcd1、模数0或压缩后的必要来源。

每个字段的完整expanded base及actual NUM/DEN/RAW/Quad证书先打印profiles和hash，
随后才作原重数与累计拼接。

## 9. 原重数必须普通提升，不删除厚度

对原重数 \(m=m_\nu\)，由(16)记
\[
T=S^{e_\nu},\qquad H=B_\nu\phi_\nu,\qquad
G_m=\sum_{j=0}^{m-1}T^{m-1-j}H^j.
\]
准确整数身份
\[
T^m-H^m=(T-H)G_m
\]
给
\[
\boxed{\sum_iL_{\nu i}G_mn_i+B_\nu^m\phi_\nu^m=S^{e_\nu m}.}
\tag{18}
\]
这在普通环中保留原 \(\phi_\nu^m\)，不作radical或只记各约化域。

所有乘子以有限polynomial DAG定义。
底层(16)(17)必须已展开并实际回返；
高层只使用显示的整数差幂/乘积规则，不宣称未展开的系数payload已算出。

每次厚化后，全部新的DAG节点、规则和原m都会输出；
若之后另一字段资源中止，已经真正返回的字段与其厚度有明确独立边界。

## 10. 全闭因子乘积的普通拼接

若已有
\[
\sum_iA_in_i+B_{\rm acc}F_{\rm closed}=S^E
\]
并有下一字段(18)
\[
\sum_iL'_in_i+B'\phi^m=S^{E'},
\]
固定定义
\[
A_i^{\rm new}=S^{E'}A_i+B_{\rm acc}F_{\rm closed}L'_i,
\quad B_{\rm acc}^{\rm new}=B_{\rm acc}B',
\]
\[
F_{\rm closed}^{\rm new}=F_{\rm closed}\phi^m.
\]
逐步得到真正ordinary
\[
\boxed{\sum_iA_in_i+B_{\rm acc}F_{\rm closed}=S^E.}
\tag{19}
\]
初值是 \(A_i=0,B_{\rm acc}=F_{\rm closed}=1,E=0\)。

所有成功因子的原幂进入Fclosed；所有未决因子的原幂进入Fopen。
最终实际核
\[
C_{58}=c_{\rm fac} F_{\rm closed}F_{\rm open}.
\tag{20}
\]
每个因子恰计一次、每个原重数恰保一次。
不把某个未知x因子支付为单位。

## 11. 与已经成功的C58普通输入拼合

旧(1)准确除非零有理数 \(c_{\rm fac}\)，得
\[
\sum_i(O_i/c_{\rm fac})n_i
=K_{\rm old}F_{\rm closed}F_{\rm open}.
\]
用该式代入(19)，最终乘子固定为
\[
L_i^{\rm final}=K_{\rm old}F_{\rm open}A_i
+B_{\rm acc}O_i/c_{\rm fac}.
\]
所以
\[
\boxed{
\sum_iL_i^{\rm final}n_i
=K_{\rm old}(x)F_{\rm open}(x)S(x,K)^E.}
\tag{21}
\]
源码保一般旧指数eold的同式；实际成功输入eold=0。

所有实际原乘子是 \(d_iL_i^{\rm final}\)。
完整十五NUM、实际DEN及原Quad在有限DAG中均保留。
没有把旧Kold膨胀成更高S幂；字面终端就是(21)。

若 \(F_{\rm open}\) 为非零常数，(7)和旧Kold原单位来源给整个
Gamma0原图ordinary1，再按既刊完整恢复误差与原尺度下降回原图。
若 \(F_{\rm open}\) 非常数，只得到(21)对应的必要整覆盖，
保其所有原重数，不宣称存在或排空。

本输入不提前知道哪个情形会发生。

## 12. 原模型误差与下降范围

从原物理图到(2)–(8)的恢复只用已经支付的原单位。
P0/f、Gamma、Delta、P1/N1、真实E0/N0、
P2/V恢复的完整差和商均由2c57纯稿给出。

本次对恢复来源给出的ordinary表示依有限差幂逐项替回这些差；
不能把恢复后曲线上的点集结论代替普通原理想。
自由t二次代数保留两个基系数，最后ordinary常数从1系数下降；
没有选一条平方根。

原u/κ/η尺度及原自由rho二次扩张均沿既刊规范归一下降，
不引入新的半权或其它分拆单位。
最终只可能关闭整个Gamma0面；一般Gamma非零、一般3+2及普通ISP仍开放。

## 13. 固定输出与资源边界

只输出完整profiles、计数、hash和有限DAG；
不输出完整大系数payload，不绘图，不请求额外计算。

必须按顺序看见：

1. 同预算内完整4031必要输入生成及C58身份匹配；
2. 一次完整QQ因式分解和实际全积；
3. 各字段全部十五分子/分母及S的31个普通cofactor；
4. 每字段固定八源全扫描与全部十五标签；
5. 非零支持/非零gcd的唯一(14)尝试，或准确(15)/全零边界；
6. 每个成功字段的完整expanded(16)(17)；
7. 每个成功字段原重数(18)和累计全积(19)；
8. 所有因子处理完后的(20)与最终(21)完整DAG。

运行异常、预算或资源中止必须记录真实已返边界；
没有返回的字段base/厚度/全glue不能称已成。
不能把gcd1本身当最终original ordinary返回。

没有程序预运行，没有额外审计门。
该首次只在根端登记冻结source/input之后执行一次；
不会并行启动，不改变固定八序、支持或唯一目标。
