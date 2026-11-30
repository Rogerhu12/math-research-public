# unit211 原 R=∞、R=0：四位置式和真实 A²BC 判别源的唯一 FIRST 输入

日期：2026-11-30 UTC。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**数学程序执行0次。** 本文固定唯一首轮的原来源、输入、顺序、普通目标、预算和失败边界。源码只作为文本编写保存，未导入或运行数学。所有旧 Hcal、K16、R_g、CNP/C7 和旧模尾保持冻结。

## 1. 源码身份和一次预算

源码文件：**2026-11-30-unit211-R-zero-infinity-four-position-double-activity-QQ-first-8542.py**

Git blob：**8b514bde76b82beed304af9d188a054befad3c7f**

字节：**27805**。SHA256：

**8c5a6e46b11a123f44953c8df46c0bd7230491107174de1744eef9b962f7dee7**

源自含，只用 Python 标准库。不读取旧系数文件、运行记录、因子、多项式缓存或外部数学数据，不导入或调用 flint。既有驱动可在预算外安装固定 Python/flint 环境；本源仍仅使用标准库。

固定一个进程、一个120秒实际墙钟 alarm、一个1 GiB RLIMIT_AS，外驱动135秒。START紧随最早的time导入，alarm和内存限制先于其余导入；其后全部定义、原式重建、来源核对和两个端点共用这一次预算。顺序为**原R=∞，然后原R=0**。两个端点的完整五输入和来源先形成，才开始第一端理想运算。

没有单端重新计时。资源超时或内存限额后的全部未返数学尾冻结，不换序、不拆列、不优化后重跑、不补字段、不选因子、不换目标。若有已识别的实现错误，则按根README第12条保留完整失败身份、原因和修补计数后作实现修复；不能借修补改变数学目标、算法、次序或资源预算。普通数学断言失败先准确报告已成和未成范围，不能自行当作实现错误绕过。一个端点若完成全部预定步骤但保留非零商，仍按预注册顺序进入另一端；这不补算前端。

## 2. 新原条件与准确范围

基础原证明：

- 两端四低位置式：R150-appendix-unit211-exact-double-ruling-original-R-zero-infinity-four-low-position-equations.md，blob **c5377b9fe8c3bc73dcf775f5686e08b6e712c022**，已刊3928。
- 整位置有限性：R150-appendix-unit211-original-R-zero-infinity-entire-finite-position-algebras-and-forty-length-bound.md，blob **96cb3b9f4ad98a2a4be1f3bbe9904cfb843f834c**。
- 完整同根 P/N、真原第三阶 jet、两原中心和相位来源：**3da43c8664ddb71b8362c3e689d868a55fec0ae6**、**b70bc071de2edb69b94e408d423223bdc54e8c37**、**c43abc1d8415df4ab1ca01ef0589f3000767de85**。
- 固定 K 的真实四次来源：**b256b91764e2a064bd79e2461716dc59e194e218**。该来源始终另外保真实 quartic pencil 无基点，不能用左核 determinant 替代。

本首轮新增真实双活动定义
$$
g(T)=(T-A)^2(T-B)(T-C).
\tag{1}
$$
由它加入完整判别必要源，而不是对旧四式重排或续算。原两个端点位置式从未运行；本轮五输入同时保四位置和新判别源。若必要理想返原单位，就可排物理图；抽象剩余位置不称临界点。

R是单位点在光滑(1,4)曲线上的外部原像，不是A或Z。不向R施mean；保一般双点trace、所有物理尺度和旧支撑，不套旧a_tr=0、rankH3或其它权面。

## 3. 整个二次代数和普通双变量环

令
$$
\Phi=\eta^2-3\eta+3,\qquad
\mathbb K=\mathbb Q[\eta]/(\Phi).
\tag{2}
$$
按基1、η使用整个二次域，不选复嵌入。非零常数的逆是
$$
(a+b\eta)^{-1}=\frac{a+3b-b\eta}{a^2+3ab+3b^2}.
\tag{3}
$$
分母只是非零有理常数，非参数头。最终所有字段运算仍回普通Φ余商。

每端均在**整个 K[s,w]**：

- 原R∞：w=d，t=s+w，Z=−1；
- 原R0：w=D，t=(w−s)/5；同时反序原坐标与K后，Z适配坐标为1/5，原Z是5。

不把它当K(w)[s]，不反非恒定头。w=0、降头、重根和幂零分量在普通环先完整保留。

用有限Laurent式重建原表时，唯一非恒定分母是已付w。设
$$
q=w^2,\qquad G(T)=qg(T).
\tag{4}
$$
所有实际种子、support和终端普通对象都断言指数非负。

## 4. 固定K及两个独立真实表

原矩阵为
$$
K=\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix}.
\tag{5}
$$

### 原R∞

令A_aux=s(w+1)+w：
$$
u_0=-1/(5w),\ u_1=1/(5w),\ u_2=1/5,\ u_3=-A_{\rm aux}/(5w),
$$
$$
n_0=\frac{17(s-2)w-8(s-4)}{25w^2},\
n_1=-1-n_0,\ n_2=s-wn_0,\ n_3=t-s^2+A_{\rm aux}n_0.
$$
$$
g_3=5n_2-6,\ g_1=-32n_3,\ g_0=g_1+32u_3,\
g_2=32n_0-\frac95g_3+\frac{136}5-8n_3.
$$
$$
n_4=(32n_0-36n_3-63n_2+38)/5,\quad n_5=5n_4+32n_3-32u_3,
$$
$$
u_4=(32n_0-9n_2-8n_3+4u_3)/5+136/25,\quad
u_5=5u_4+32n_3-32u_3.
\tag{6}
$$
V的升幂系数是(6,38,63,36,5)。源实际核Ku=coef(Yg)、Kn=coef((X+Y)g)全部12行。w的原付款为
$$
wu_0=-1/5.
\tag{7}
$$

### 原R0

这里Ksharp=P_rev K P_rev，t=(w−s)/5，A_aux=sw−t：
$$
u_1=1/(32w),\ u_0=5u_1,\ u_2=-1/32,\ u_3=A_{\rm aux}/(32w),
$$
$$
n_1=\frac{(172-270s-5120t)w+270t-25}{1024w^2},\
n_0=5n_1+5,\ n_2=-wn_1-5t,\ n_3=A_{\rm aux}n_1+5st.
$$
原坐标系数：
$$
g^{old}_1=5u_1+54u_3+1/8,\quad
g^{old}_3=5n_3,\quad g^{old}_4=u_3-n_3,
$$
$$
g^{old}_2=u_1+\frac{54}5g^{old}_4-\frac{1-g^{old}_1}{8}-n_1.
$$
适配图g的升幂顺序准确为
$$(g^{old}_4,g^{old}_3,g^{old}_2,g^{old}_1,1).$$
$$
u_4=-g^{old}_2/32-g^{old}_3/40-g^{old}_4/8+1/128,\quad
u_5=-g^{old}_4-u_4,
$$
$$
n_4=(5g^{old}_3-g^{old}_2)/32-g^{old}_3/40+
(6-5g^{old}_1)/128,\quad n_5=-g^{old}_4-n_4.
\tag{8}
$$
V的升幂系数为(−6,155,−1260,3975,−4000)。实际核Ksharp u=coef(Yg)、Ksharp n=coef((Y−5X)g)。原零列5⁵尺度未删除；w的付款为
$$
wu_1=1/32.
\tag{9}
$$
这不是复制前一端的数值。

## 5. 全四位置输入及其普通标签

共用
$$
H=T^2+sT+t,\quad
F_{\rm can}=V-\eta H[v_0T^2+(v_1-v_0s)T],
\tag{10}
$$
其中(v0,v1)分别为(5,36)、(−4000,3975)。源实际核
u(H)=u(TH)=n(H)=n(TH)=0。定义
$$
E_0=n(T^2H),\ d_u=u(T^2H),\ e_u=u(T^3H),\ d_n=n(T^3H),
$$
$$
s_u=u(V),\ t_u=u(TV),\ t_n=n(TV),
$$
$$
E_1=s_u-\eta v_0d_u,\quad E_2=t_n-\eta v_0d_n,\quad
E_3=t_u-\eta[v_0e_u+(v_1-v_0s)d_u].
\tag{11}
$$
实际原行
$$
R_0=E_0,\quad R_1=u(YF_{\rm can}),\quad
R_2=n(XF_{\rm can}),\quad R_3=u(XF_{\rm can})
$$
满足
$$
E_0=R_0,\ E_1=R_1,\ E_2=R_2+\eta(v_1-v_0s)R_0,\ E_3=R_3,
$$
$$
n(YF_{\rm can})=-\eta v_0R_0.
\tag{12}
$$
全部实际核等，未省第二中心。

前四种子统一为qE_i，与原25qE_i/1024qE_i仅差有理常数。R0是真实同根Hankel核行；其余三行是真正Fcan的两中心配对。按两端原稿(22)/(42)以及其完整P/N、第三阶jet的ordinary误差链全部回到原物理条件；不重新执行旧R_g问题。

## 6. 新判别源和全部五定义标签

lc(G)=q。定义
$$
\mathcal B(T,U)=\frac{G(T)G'(U)-G(U)G'(T)}{T-U}.
\tag{13}
$$
它的4×4对称系数矩阵B_G满足准确正号
$$
\boxed{\det B_G=q^2\operatorname{Disc}(G)=q^8\operatorname{Disc}(g).}
\tag{14}
$$
源码先由字面矩阵求det，再精确除单项式q²=w⁴，形成第五种子Disc(G)。这一步不是反未知头；q²将完整乘回终端目标。

A仍是未选择的真实双活动参数。令
$$
d_j(A)=[T^j]\frac{G(T)-G(A)}{T-A},\quad
e_j(A)=[T^j]\frac{G'(T)-G'(A)}{T-A}.
$$
若a_row为adj(B_G)第一行，置α=a_row·e、β=a_row·d。实际核
$$
B_G(1,A,A^2,A^3)^{\mathsf T}=G'(A)d-G(A)e,
$$
$$
\boxed{q^2\operatorname{Disc}(G)=\beta(A)G'(A)-\alpha(A)G(A).}
\tag{15}
$$
adj行全部四坐标也核，不只用点集解释。

再保五个原定义
$$
D_j=[T^j]\{G(T)-q(T-A)^2(T-B)(T-C)\},\quad0\le j\le4.
\tag{16}
$$
最高D4字面为0，仍保第五标签。
$$
G(A)=\sum_{j=0}^4A^jD_j,\qquad
G'(A)=\sum_{j=1}^4jA^{j-1}D_j.
\tag{17}
$$
源实际验证(15)–(17)。没有选择A/B/C根，没有把Disc=0视为exactly-double的充要条件；其余支撑和物理限制仍保。

## 7. 旧support付款的完整比例

固定
$$
J=\operatorname{Res}(H,V),\quad G_Z=G(z_Z),\quad S=wG_ZJ.
\tag{18}
$$
z_Z是−1或1/5。若monic H短除后V≡a+bT，则
$$
J=a^2-sab+tb^2.
\tag{19}
$$
整个H二次代数、包括二重根，均保。H判别式从未取逆。

三个单位的准确来源：

- w由(7)/(9)普通常数身份支付。
- GZ=qg(Z)，第一端g(−1)=u(K_Z)；第二端5⁵g(1/5)=5g_old(5)=u(K_Z)。这些是原活动支撑避Z的旧单位。
- 真正已保无基点的quartic pencil为(Fcan,Y²H)。实际
$$
F_{\rm can}(R)=v_0(1-\eta),\quad(\eta-1)(\eta-2)=-1,
$$
$$
\boxed{\operatorname{Res}_4(F_{\rm can},Y^2H)
=[v_0(1-\eta)]^2\operatorname{Res}(H,V).}
\tag{20}
$$
第一端比例[5(1−η)]²，第二端[−4000(1−η)]²。原因子化和已付可逆pencil基变换保左边为单位，故支付J。明确使用真实pencil无基点，不能替成某个左核determinant；也不因J叫norm就擅自倒它。

S是实际旧单位像的字面乘积。GB中不反S、不剥因子；J只作终端正乘support，不用于系数除法。

## 8. 唯一目标及全厚度充分幂

每端唯一普通目标预先固定为
$$
\boxed{q^2S^{20}=w^4(wG_ZJ)^{20}.}
\tag{21}
$$
不事后改权式、norm或幂。

完整位置有限性稿已在整个K[s,w]证明qE0、qE1互素且总次≤5、4：ordinary内容证书排所有竖直纤维，已显示的纸面模13短链仅证固定Sylvester非零，不作模空升QQ。平面Koszul/Bézout长度给未局部化的整个交长≤20；加入后三源只取商，故
$$
\dim_{\mathbb K}K[s,w]/(qE_0,qE_1,qE_2,qE_3,\operatorname{Disc}(G))\le20.
\tag{22}
$$
若S开图为空，S在整个Artin商中幂零，指数≤20。因此这个固定幂保全部根与重数，不需逐因子或另补厚度。

反之(21)返理想就排原物理图。因为w整除S，q²S²⁰=0推出S²⁴=0，再用(22)得S²⁰=0；所以用S²⁰的类构造最后q²倍证书，不会因这个清分母倍数漏掉相同完整理想中可排的支。

## 9. 固定全五标签 Buchberger

五源顺序固定：
$$
(qE_0,qE_1,qE_2,qE_3,\operatorname{Disc}(G)).
\tag{23}
$$
两端全输入先成。采用s>w的graded reverse lexicographic顺序，固定精确带标签Buchberger：

1. 输入按(23)除当前基；每个新元仅除非零K常数首系数。
2. S-pair顺序固定为(lcm总次,−lcm的s次,旧下标,新下标)；约除用基插入顺序。
3. 只用互素leading monomial的标准product criterion，余pair全部处理；不适应性选式、选根或投影。
4. 每个基元和零余式实际回乘五源。全部pair完成，或得到常数1时基已完成；含1无需继续无意义pair。
5. 全部五输入再逐条除完整基并回乘；非单位基须给整个标准单项式商，长度≤20。

所有除数仅(3)的常数。普通环保全部参数降头；不把Fitting当annihilator。未返完整基不声称理想阶段完成。

## 10. 同一固定目标的两种预注册 ordinary DAG

**基含1：** 先实际回1=Σm_iF_i，按§11返q²的九原+Φ，再把所有乘子共同正乘字面S²⁰。终端仍是(21)，1仅是更强中间证书。

**完整基非单位：** r0=1，固定恰二十步
$$
Sr_{i-1}-r_i=\sum_{j=0}^4m_{ij}F_j,\quad i=1,\ldots,20,
\tag{24}
$$
r_i为全基normal form。各步都实际回乘并按§11返q²倍。中间变0也不增/减预算或换目标，剩余固定步仍按定义完成。

用S²⁰⁻ⁱ正乘各步，完整普通望远镜身份为
$$
q^2(S^{20}-r_{20})
=\sum_{i=1}^{20}S^{20-i}(q^2Sr_{i-1}-q^2r_i).
\tag{25}
$$
r20=0才获得(21)，否则保整个商及准确末余式profile/hash，不试更高幂。DAG的每个内边实际核等，最末正乘和望远镜恒等明列，不以数值代替普通来源；无需展开S²⁰巨型可再生系数。

## 11. 五源到九原定义和Φ的实际回升

对T=Σm_iF_i乘q²。四个位置原分子qR_i的标签为
$$
q^2[m_0+\eta(v_1-v_0s)m_2],\quad
q^2m_1,\ q^2m_2,\ q^2m_3.
\tag{26}
$$
五定义D_j的标签为
$$
m_4[j\beta(A)A^{j-1}-\alpha(A)A^j],\quad0\le j\le4,
\tag{27}
$$
j=0的首项取0。代码在K[s,w,A,B,C]核全部九原回乘，A/B/C保持形式变量。

最后把每个字段代表a+bη作为普通QQ[η,s,w,A,B,C]多项式提升。乘积最多η²，写
$$
q^2T-\sum_{\nu=1}^9L_\nu{\rm Raw}_\nu=D_0+D_1\eta+D_2\eta^2.
$$
实际核D0=3D2、D1=−3D2，得到
$$
\boxed{q^2T=\sum_{\nu=1}^9L_\nu{\rm Raw}_\nu+D_2\Phi.}
\tag{28}
$$
所有字段逆都已被这个普通Φ余商吸收。没有模裸升QQ、没有嵌入选择、没有未付分母；q²保留在预注册字面目标。

(26)继续按已刊完整两中心/原P/N/jet链回物理，(27)回实际A²BC定义。没有common取消、factor stripping或用residue lift冒充字面旧单位。

## 12. 输出与失败边界

仅输出profile/hash/count、小回执：五源/G/Disc/Bézout行/support的degree、terms、SHA；实际基元profile；整个商长度；每个五源和九原+Φ回返的profile/hash；固定DAG规范SHA和末余式profile。不会打印系数、矩阵payload、普通乘子表、根、GB表或完整DAG系数。所有实际多项式只在进程中临时保存，源与输入只保存定义。

首checkpoint未返就不称输入完成；停在基计算中不称整体理想已成；九原+Φ终端未返不能用局部满秩宣布原空。每端只能宣称其实际完成的固定目标结果。

一般R、整个exact-e2、e1、Q(E)≠0和其它rankH不在本两端范围。必要位置商非零不表示存在原临界点。资源耗尽后的未返数学尾冻结，无补轮、变算法或续字段；已识别实现错误仅依§1及根README第12条保留失败与修补计数后修复，不扩数学授权。root完整登记后才首次运行；本输入本身未执行任何数学程序。
