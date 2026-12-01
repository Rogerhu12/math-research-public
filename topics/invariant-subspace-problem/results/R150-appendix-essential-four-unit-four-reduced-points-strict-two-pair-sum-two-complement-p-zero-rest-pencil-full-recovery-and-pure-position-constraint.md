# R150：严格总和二互补图 p=0 的真实 rest pencil、完整双向恢复与有限 Artin 纤维

性质：完整纯数学后继；程序、导入、AST、试算、FIRST 与数学执行均为零。

## 1. 原范围与本篇目标

只在严格总和二、唯一2+2四邻原图的一个 Ui=2m 互补分量中工作。
i,b同块，c,d同块；原活动点、marked零点、幅度、全P/H和四mean保持同一点。

本篇接：
- 4216 canonical 4452575f3baf410fbf44bd6fd1652479b514a6d7；
- 4226 全b五jet及全原误差 bc6af20740ec45f6c14c4e91a0513867e2368406；
- 4241 三低P整退化厚层普通排除 377107bbb334f849eebc8c38585b20fcf6058bda，
  已刊 main 8b9252e0a9c12ea3c558cd0d32f4b21382bf67d4。

后者已证明
$$
1\in I+(p^2,pq,q^2-tp).
\tag{1}
$$
本篇研究准确的闭面 I+(p)，不将它偷换成 p²=0。
由(1)，在本面 q²、因而 q 是实际普通单位。
若(1)写为 1=J+A p²+Bpq+C(q²-tp)，则 q 的逆可取 Cq，
并保 J、p 的完整误差。
q不是整个原图的单独单位。

下文给出：
1. 三个真实rest列落在固定K的一个明确线性pencil上；
2. 整首一三次的全部六个有序根、两次完整平方根及同一点 i 列恢复；
3. 全 P/H/四mean和RNC的普通双向模型；
4. 对保留(w,rho,tau)的任意Artin基纤维，完整物理模型长度至多144。

这个144不计保留基的维数，不证明位置有限或原图排空。
后续原相容全部保留，不拆成没有原来源的系数零条件。

## 2. 实际权矩、低头与已付分母

沿父稿记
$$
r=2u-1,\quad E_v=v^2-(u-1)^2-2,\quad e=E_v/r^2,
$$
$$
a_i=\frac{2u+3}{8u},\quad a_b=\frac{2u-3}{8u},\quad
a_c=\frac{2v+3}{8v},\quad a_d=\frac{2v-3}{8v},
$$
$$
U=(2,-2/r,2(u-v)/r,2(u+v)/r).
\tag{2}
$$
全部原u、v、r、四权和幅度支持仍保。
在显示恢复表达式中
$$
\tau1=1,\quad\tau U=1,\quad
\tau U^2=2+2e,\quad\tau U^3=4+6e.
$$
P始终是
$$
P(V)=\frac12\tau V^3-\frac32(\tau V)(\tau V^2)+(\tau V)^3.
\tag{3}
$$
因此 P(U)=0，且 P(V+a1)=P(V)。
未恢复权矩的费用按父稿完整保留。

令 alpha=ai，
$$
\ell=\frac{3(2u-3)}{2r^2},\quad
\beta=2D^2P_U(e_i,e_i)=12a_i a_b,\quad
D_{cd}=U_c-U_d=-4v/r.
\tag{4}
$$
ell、beta、Dcd是同图旧单位。
实际低头为
$$
p=2D^2P_U(e_i,V_1),
$$
$$
q=2D^2P_U(e_i,V_2)+6\mathcal T(e_i,V_1,V_1),
$$
$$
t=2D^2P_U(e_i,V_3)+12\mathcal T(e_i,V_1,V_2),
\tag{5}
$$
其中 T(V,V,V)=P(V)。

先在精确 Ev=p=0 的模型中写主式。
第11节给完整未取商费用，所有后续平方均保。

## 3. 原前五P产生的整个线性pencil

真实归一列、极式和反向多项式是
$$
Z_j=\Gamma_jv(x_j),\quad v(x)=(1,x,\ldots,x^5)^t,\quad
q_j(T)=K_w(Z_j,v(T)),
$$
$$
\widehat q(z)=z^5q(1/z)
=U+\sum_{\nu=1}^5V_\nu z^\nu.
$$
原零点极式
$$
k(T)=K_w(e_5,v(T))=k_0+k_1T+k_2T^2+k_3T^3
$$
满足
$$
\widehat k(z)=z^2(k_3+k_2z+k_1z^2+k_0z^3).
$$
全部P来源为
$$
\mathcal P(z)=P(\widehat q(z))+\chi\widehat k(z)^3,\qquad
\chi=\gamma_w^6/m^3.
\tag{6}
$$

用整个真实c,d多项式定义
$$
b(z)=\frac{\widehat q_c-\widehat q_d}{D_{cd}},\qquad
a(z)=\frac{U_c\widehat q_d-U_d\widehat q_c}{D_{cd}}.
\tag{7}
$$
a(0)=0，b(0)=1；它们次数至多5。
置
$$
\widehat q=a1+bU+I(z)e_i+B(z)e_b.
\tag{8}
$$

父稿的两行普通左逆在p0上先给
$$
V_1=a_11+b_1U,\qquad
V_2=a_21+b_2U+\frac q\beta e_i.
\tag{9}
$$
第二式用到原P2；本篇不会再把它当独立rho二次重复计数。
由P3，Eb的第三项也返回原理想。
所以
$$
I(z)=j_2z^2+j_3z^3+j_4z^4+j_5z^5,\qquad
B(z)=f_4z^4+f_5z^5,\qquad j_2=q/\beta.
\tag{10}
$$
这里是完整五次多项式，不是另选一个自由jet。

令
$$
H_{ib}=D^2P_U(e_i,e_b),\qquad P_i=P(e_i).
$$
在z8以前，原三次精确为
$$
P(\widehat q)
\equiv \ell b^2B+\frac\beta4bI^2+H_{ib}bIB+P_iI^3
\pmod{z^8}.
\tag{11}
$$
被省略的项只为 bB² 和 I²B、IB²、B³的明确高次项；
不省略任何前七系数。

P4、P5给
$$
f_4=-\frac{\beta j_2^2}{4\ell}
=-\frac{q^2}{4\beta\ell},
\qquad
\rho:=f_5/f_4,\qquad
j_3=\frac{j_2(\rho+b_1)}2.
\tag{12}
$$
f4是真单位；rho没有另选根。
再由(5)
$$
t=\beta j_3+b_1q
=\frac q2(\rho+3b_1).
\tag{13}
$$
因此 rho=2t/q-3b1。

定义
$$
\lambda_b=D_{cd},\quad
\lambda_c=U_d-U_b,\quad
\lambda_d=U_b-U_c.
$$
它们满足
$$
\lambda_b\widehat q_b+\lambda_c\widehat q_c+
\lambda_d\widehat q_d=D_{cd}B(z).
$$
令
$$
\mathfrak a_4=D_{cd}f_4,\qquad
n_\rho=K_w^{-1}(e_1+\rho e_0).
$$
则
$$
\boxed{
\lambda_bZ_b+\lambda_cZ_c+\lambda_dZ_d
=\mathfrak a_4n_\rho.}
\tag{14}
$$
尺度是 Dcd f4；不得漏掉 Dcd 而误写为 f4。

在Ev商中
$$
\lambda_c\lambda_d=-8/r.
$$
完整未商式为
$$
\lambda_c\lambda_d=-8/r+4E_v/r^2.
\tag{15}
$$
所以三个lambda在本面全部由原单位付款。
这不是任意三个点的自由线性分解。

## 4. 固定K矩与首一rest三次

写
$$
n_\rho=(n_0,n_1,\ldots,n_5)^t,\qquad
c_j=\lambda_j\Gamma_j/\mathfrak a_4.
$$
原身份(14)给
$$
n_\nu=\sum_{j=b,c,d}c_jx_j^\nu,\qquad0\le\nu\le5.
\tag{16}
$$
每个cj都是实际单位。

定义
$$
H_\rho=(n_{a+b})_{0\le a,b\le2},\qquad
V_\rho=(n_3,n_4,n_5)^t.
$$
真实分解给字面式
$$
\det H_\rho=
c_bc_cc_d
\prod_{j<l}(x_l-x_j)^2.
\tag{17}
$$
所有因子来自同一个primitive图的真实幅度和原点差。
因此detHrho在本面普通可逆。
它不是一个被任意倒入的未知参数norm。

固定定义
$$
(g_0,g_1,g_2)^t=-H_\rho^{-1}V_\rho,\qquad
g(T)=T^3+g_2T^2+g_1T+g_0.
\tag{18}
$$
(16)与Vandermonde左逆严格给
$$
g(T)=(T-x_b)(T-x_c)(T-x_d).
\tag{19}
$$
整个三次及其所有根都保留。

反向呈示先添 g(xb)=0 的首一三次，
再添
$$
g_b(x_c)=0,\qquad
g(T)=(T-x_b)g_b(T)+g(x_b)
$$
中的首一二次，
最后置 xd=-g2-xb-xc。
该初始有序分裂代数是自由6元；
后续原支持局部化不冒称仍然自由。

在三个原差单位支持上，反向定义
$$
c_j=
\frac{n_2-(x_k+x_l)n_1+x_kx_ln_0}
{(x_j-x_k)(x_j-x_l)},\quad\{j,k,l\}=\{b,c,d\}.
\tag{20}
$$
前三矩字面恢复，(18)的三步递推恢复其余三矩，
故(16)全部六项反向成立。
反向(17)也成立；例如
$$
c_b^{-1}=c_cc_d
\prod_{j<l}(x_l-x_j)^2(\det H_\rho)^{-1},
$$
所以各cj的付款同样有实际普通逆。
没有为一个根选择嵌入，也没有只保约化分量。

## 5. 真权与rest幅度的完整双根恢复

记
$$
\omega_j=c_jk(x_j),\qquad
\theta=\frac{\omega_c-\omega_d}{3\omega_b}.
\tag{21}
$$
因为 k^tnrho=0，
$$
\omega_b+\omega_c+\omega_d=0.
\tag{22}
$$
这里 k^t nrho=e5^t Kw nrho，是 e1+rho e0 的第5坐标，
故(22)是固定K身份。

前向实际列给
$$
\omega_j=\lambda_jU_j/\mathfrak a_4.
$$
在Ev商中逐项为
$$
\omega_b=\frac{8v}{\mathfrak a_4r^2},\quad
\omega_c=\frac{4[3(u-1)-v]}{\mathfrak a_4r^2},\quad
\omega_d=-\frac{4[3(u-1)+v]}{\mathfrak a_4r^2}.
\tag{23}
$$
因此
$$
\theta=(u-1)/v,\qquad
(1-\theta^2)v^2=2.
\tag{24}
$$
omega_b为实际单位，1-theta²=2/v²也由原v付款；
二者都不是任意纯位置头。

反向用完整首一二次
$$
v^2-\frac2{1-\theta^2}=0,\qquad
u=1+\theta v,\qquad r=2u-1.
\tag{25}
$$
两个根及全部nil保留，随后只局部化原u/r/四权支持。

定义
$$
f_4=-\frac2{r\omega_b},\quad
\mathfrak a_4=D_{cd}f_4=\frac{8v}{r^2\omega_b},\quad
f_5=\rho f_4,
$$
$$
\Gamma_j=\mathfrak a_4c_j/\lambda_j,\quad j=b,c,d.
\tag{26}
$$
由(22)(25)可逐项反向得到
$$
\Gamma_jk(x_j)=U_j.
\tag{27}
$$
具体地，(22)(21)给
$$
\omega_c=\omega_b(3\theta-1)/2,\qquad
\omega_d=-\omega_b(3\theta+1)/2;
$$
代(25)(26)，这恰是(23)。
故全部三条实际邻值同点恢复。

再由(14)(16)(26)，(7)产生的完整Eb正是
$$
B(z)=f_4z^4(1+\rho z).
\tag{28}
$$
此前P1至P5的来源没有因此改成自由Gram输入。

## 6. i列的完整平方根及P6/P7线性恢复

由(12)(26)，保完整首一二次
$$
j_2^2-\frac{8\ell}{\beta r\omega_b}=0.
\tag{29}
$$
右边是实际单位，故j2及q=beta j2在此塔中可逆。
再置
$$
j_3=j_2(\rho+b_1)/2,\qquad
t=q(\rho+3b_1)/2.
$$
b1,b2,b3来自(7)的同一实际rest多项式。

将(11)完整取z6、z7系数，得到
$$
P_6=\frac q2 j_4+C_6+\chi k_3^3,
$$
$$
P_7=\frac q2 j_5+\frac t2j_4+C_7+3\chi k_3^2k_2,
\tag{30}
$$
其中
$$
\begin{aligned}
C_6={}&
\ell[(2b_2+b_1^2)f_4+2b_1f_5]\\
&+\frac\beta4[j_3^2+2b_1j_2j_3+b_2j_2^2]
+H_{ib}j_2f_4+P_ij_2^3,
\end{aligned}
$$
$$
\begin{aligned}
C_7={}&
\ell[(2b_3+2b_1b_2)f_4+(2b_2+b_1^2)f_5]\\
&+\frac\beta4[b_1j_3^2+2b_2j_2j_3+b_3j_2^2]\\
&+H_{ib}[j_2f_5+j_3f_4+b_1j_2f_4]
+3P_ij_2^2j_3.
\end{aligned}
\tag{31}
$$
这些C6/C7均不含j4、j5、chi。
本篇两条旧单位头均为q/2；未用任何新导数或k3逆。

因此普通恢复
$$
j_4=-2(C_6+\chi k_3^3)/q,
$$
$$
j_5=-\frac tqj_4-\frac2q(C_7+3\chi k_3^2k_2).
\tag{32}
$$
两条实际原误差分别为2P6/q与2P7/q加前一误差的t/q倍数，
所以(32)是双向普通恢复，不只必要代入。

用
$$
\widehat q_i=a+2b+j_2z^2+j_3z^3+j_4z^4+j_5z^5
$$
和真实Kw逆定义整i列。
它对chi仿射：
$$
Z_i=A+\chi D.
\tag{33}
$$
D的真实查询系数仅为
$$
K_wD=d_0e_0+d_1e_1,
$$
$$
d_1=-\frac{2k_3^3}{q},\qquad
d_0=\frac{2k_3^2}{q^2}(tk_3-3qk_2).
\tag{34}
$$
A、D不含chi，且字面
$$
k^tA=2,\qquad k^tD=0.
\tag{35}
$$
i的原幅度为Gamma_i=(Zi)0，原位置为xi=(Zi)1/(Zi)0；
只在这个真实旧Gamma_i支持上恢复。

## 7. 全RNC的一条有用普遍普通恒等

以下只为(33)证明系数primitive，不把这些系数分别设为原源。

对任意六坐标W，令
$$
Q_{ab}(W)=W_aW_{b+1}-W_{a+1}W_b,\qquad0\le a<b\le4.
$$
考虑十个完整二次多项式
$$
Q_{ab}(A+\chi D)=C_{ab}+B_{ab}\chi+A_{ab}\chi^2.
\tag{36}
$$
设D primitive，k^tD=0，k^tA=2。
则这些三十个系数共同生成单位理想。

给出有限普通证明。令J为全部(36)系数理想。
在D0可逆图，记 d=D0、x=D1/d。
由Q(D)的四个0行关系递推
$$
D_j=dx^j+\epsilon_j,\qquad
\epsilon_j=\frac{Q_{0,j-1}(D)}d+x\epsilon_{j-1}.
$$
各epsilon_j属于J，d分母指数至多j-1。
令 a=A0、b=A1-xA0。
由(36)的一次系数递推
$$
A_j=ax^j+jbx^{j-1}+\delta_j,
$$
其中
$$
\delta_j=
\frac{B_{0,j-1}-A_0\epsilon_j+A_1\epsilon_{j-1}}d+x\delta_{j-1}.
\tag{37}
$$
delta_j的d分母指数至多j。

特别
$$
b^2=A_0\delta_2-Q_{01}(A).
\tag{38}
$$
同时(35)给
$$
2-bk'(x)=\sum_{j=0}^5 k_j
\left(\delta_j-\frac{A_0\epsilon_j}{d}\right),
\tag{39}
$$
这里epsilon0=epsilon1=delta0=delta1=0。
右边普通属于J，其d分母至多5。
故
$$
4=(2+bk'(x))[2-bk'(x)]+b^2k'(x)^2
\tag{40}
$$
普通属于J，全部d分母至多10。
所以 D0^10属于J。
反向六坐标作同一递推，得到D5^10属于J；
不反任何k′或新的曲率。

由全部Q(D)，有限二次搬运给
$$
D_j^5-D_0^{\,5-j}D_5^j\in J,\qquad0\le j\le5.
$$
这可逐次把D_aD_b换成D_(a-1)D_(b+1)，
每步差是一个显示2×2minor，直到五个指标均为0或5。
于是D_j^50属于J。
若sum l_j D_j=1是D的真实primitive证书，
将其295次幂展开，每项含某D_j^50，
即得到1属于J的有限普通乘子。
没有只在域上看秩，也没有省略nil。

在k3单位图，(34)给
$$
\sum_{\nu=0}^5\frac{(K_w)_{1\nu}}{d_1}D_\nu=1.
\tag{41}
$$
所以本节适用于真实i列；这里只借该图已声明的k3逆。

实际原RNC只需四条
$$
R_j=(Z_i)_0(Z_i)_j-(Z_i)_1(Z_i)_{j-1},
\qquad2\le j\le5.
\tag{42}
$$
在Gamma_i=(Zi)0旧单位支持上，固定递推恢复Zi=Gamma_i v(xi)，
并把全部十个Q_ab(Zi)按四R_j普通返回。
由这些完整二次式约束同一个chi；
绝不把(36)的三十个系数分别当作原零条件。

## 8. k3的整幂零层与全P内容泛函

k3不全局付款。
在保留基的某Artin局部分量上，只有两种情形：
k3是单位，或者k3属于幂零极大理想。
后一情形不等于直接设k3=0。

真实k的四系数primitive证书来自
$$
k=K_we_5,\qquad
\sum_{j=0}^3(K_w^{-1})_{5j}k_j=1.
$$
沿4209已刊的有限立方content返回，
固定一个不含chi的有限系数泛函W，使
$$
\mathcal W(k^3)=1.
\tag{43}
$$
它只使用真实Kw逆和k的旧单位理想。

在k3幂零分量，由(34)，D的全部坐标属于同一幂零理想N。
对完整同一点P施(43)，得到
$$
F_\chi=\mathcal W\big(P(q_i(\chi),q_b,q_c,q_d)+\chi k^3\big)
=a_0+(1+a_1)\chi+a_2\chi^2+a_3\chi^3,
\tag{44}
$$
其中a1、a2、a3属于N，a0不限。
这是全部原P系数的有限线性组合。
没有把D规范成零，也没有删chi²或chi³的nil头。

第9节的有限准备将(44)化为单位多项式乘一个首一一次式。
因此此分量上chi至多贡献一倍Artin长度。
k3单位分量则由第7节的primitive全二次系数贡献至多二倍。

## 9. 所用Artin有限准备及长度界

设B为Artin局部环，极大理想N幂零。
若有限多项式族的全部系数共同生成单位理想，
取其中在残值域上非零的一条f；
设其残值次数为d。
其d次系数可逆，而全部更高系数属于N。

将f的至d次部分除以该单位头，得首一g0；
最初余误差在N[T]。
若已得f-u_ng_n在N^(n+1)[T]，
先用单位多项式u_n的有限逆，再对首一g_n作普通短除，
写余误差为q_ng_n+r_n，deg r_n<d。
更新
$$
u_{n+1}=u_n(1+q_n),\qquad g_{n+1}=g_n+r_n.
$$
新增交项q_nr_n至少在N^(n+2)，
有限步后得到f=u g，g首一次数d，u为单位多项式。
d=0时f本身是单位，商为零。
这是完整nil准备，不是从约化根数推全环自由性。

因此第7节的RNC多项式族在每个Artin分量上
给chi商长度至多2 len(B)；
第8节的nil-k3分量可取d=1。
原chi/Gamma/位置差等支持局部化在有限Artin模上是Fitting直和因子，
不会增加长度，也不保证仍然自由。

令保留几何基是(w,rho)及其已证明的真实支撑。
对其任意Artin纤维B，初始塔和上界为：
- 整rest三次的全部有序根：6；
- 完整v二次：2；
- 完整j2二次：2；
- 同一个chi上的全部i-RNC和P：至多2。

以A_norm表示附上全部实际剩余源的规范模型，
其作为B模满足
$$
\boxed{\ell_B(A_{\rm norm})\le48\,\ell_B(B).}
\tag{45}
$$
在k3幂零分量，该乘积可收为24，但本篇统一使用48。
所有其它原源是同一个商上的额外理想，不会增加长度。

这个结论只断言Artin纤维界。
不能把前述支持局部化后模型无条件称为全(w,rho)基上的自由48元代数，
也不能由此宣布位置(w,rho)已经有限。

## 10. 原共同尺度、完整余P/H/mean与反向

保持实际自由tau=gamma_w。
定义
$$
\eta=\gamma_w^2/m,\qquad
\eta^3=\chi,\qquad
m=\tau^2/\eta,\quad s_{\rm act}=m/\gamma_w=\tau/\eta,
$$
$$
\gamma_j=s_{\rm act}\Gamma_j.
\tag{46}
$$
完整首一三次全部保留；不选一个根，
tau仍是实际自由单位，不计进有限长度。
故对保留(w,rho,tau)的Artin纤维，
$$
\boxed{\ell_B(A_{\rm phys})\le144\,\ell_B(B).}
\tag{47}
$$

用真实恢复列定义natural Gram，
再把i自项按原定义减掉，得到原zero-diagonal flat Gram：
$$
G^\natural_{jl}=K_w(Z_j,Z_l),\qquad
G^\flat=G^\natural-K_w(Z_i,Z_i)e_ie_i^t.
\tag{48}
$$
rest三列已经是真RNC，故它们的自项字面为零。
i自项的完整RNC费用由(42)递推返回。
不把自由i列的自项当作免费零。

N采用4226同一真实式：
$$
\begin{aligned}
N_G(V)={}&\frac12\tau(d_GV^2)-\frac{F_G}{2}\tau V^2
-(\tau V)\tau(d_GV)\\
&+F_G(\tau V)^2+\frac14\tau(VD_GV),\\
D_G={}&G\operatorname{diag}(a),\quad d_G=Ga,\quad F_G=\tau d_G/2.
\end{aligned}
$$
全部H保为
$$
\widehat{\mathcal H}=N_{G^\flat}(\widehat q)+\chi\widehat k^2.
\tag{49}
$$
四mean为
$$
E_j=e_j-2(D_Gd_G)_j-2(d_G)_j^2+4F_G(d_G)_j,
\qquad e_j=\sum_l a_lG_{jl}^2.
\tag{50}
$$
没有新增外部mean。

本模型完整保留：
$$
[z^j]\mathcal P,\quad8\le j\le15;
\qquad[z^j]\widehat{\mathcal H},\quad0\le j\le10;
$$
$$
E_i,E_b,E_c,E_d;\qquad R_2,R_3,R_4,R_5.
\tag{51}
$$
这是8+11+4+4=27条实际剩余行，
另保所有初始单首一关系、定义、原支持及(46)。
“27”不声称各行独立。
P0至P7由前述普通恢复返回，不能再重复作为额外次数来源。

反向：(18)–(20)恢复同六矩；
(25)–(28)恢复全部三rest邻值及Eb；
(29)与j3恢复P4/P5；
(32)恢复P6/P7；
(42)恢复实际i位置、幅度及自项；
(46)(49)(50)恢复原共同尺度、全H和四mean。
再附(51)，得到与原I+(p)普通双向的同一点模型。
正向每步也已由原低P及真实列推出。
没有把必要pencil的自由向量冒充实际K几何。

## 11. 全部未取商误差与实际付款

### 11.1 原两jet与B前三项

主式前沿用父稿完整左逆，而非先令e=0：
$$
L_0(V)=DP_UV+3e\tau V,\quad
L_1(V)=2D^2P_U(e_i,V),
$$
$$
E_b(V)=\frac{L_0(V)-3e[A(V)+B(V)]}{\ell},
$$
$$
E_i(V)=\frac{L_1(V)+12a_ieB(V)+6a_ia_bU_bE_b(V)}{\beta}.
$$
p0的p仍作为原标签保留。
V1、V2的所有平方定义费按377107的(20)–(24)回填。
P3给B第三项时，保
D²P_U(V1,V2)、P(V1)的完整极化差。
这些项模已恢复V1/V2只剩已列原P1/P2/e/p倍数，
并不反新的头。

(11)在原E_i、E_b尚未替换时，采用完整立方Taylor；
低系数差全部按有限多项式差商保。
f4、f5、j2、j3恢复的正乘头只为ell、beta、q及f4；
每一个已在本面给出真实单位证书。

### 11.2 pencil和Hankel恢复的实际费

若(14)的残差为epsilon_Lambda，
先用真实Kw逆返回六矩差：
$$
n_\nu-\sum_jc_jx_j^\nu
=\frac{(\epsilon_\Lambda)_\nu}{\mathfrak a_4}.
$$
其来源是完整Eb前五项及P4/P5，而非一个新增自由矩条件。

Hrho逆的付款使用(17)的实际乘积；
独立矩与恢复矩不同时，
$$
H_{\rm phys}^{-1}-H_{\rm rec}^{-1}
=H_{\rm phys}^{-1}(H_{\rm rec}-H_{\rm phys})H_{\rm rec}^{-1}
$$
保全部差。
三次系数与三根的差通过Hrho和Vandermonde两个真实伴随返回。
原因子分解若仍独立，保g(xj)及完整系数差，
不能只在分裂点集上识别(19)。

### 11.3 theta、v和幅度的完整Ev误差

令
$$
\epsilon_j=\mathfrak a_4\omega_j-\lambda_jU_j.
$$
每项精确分解为
$$
\epsilon_j=
(\mathfrak a_4c_j-\lambda_j\Gamma_j)k(x_j)
+\lambda_j[\Gamma_jk(x_j)-U_j].
\tag{52}
$$
前项由同六矩恢复，后项是实际邻值定义费。

完整代数给
$$
\begin{aligned}
3\mathfrak a_4\omega_b[v\theta-(u-1)]
={}&-\frac{8vE_v}{r^2}
+v(\epsilon_c-\epsilon_d)-3(u-1)\epsilon_b.
\end{aligned}
\tag{53}
$$
从而
$$
v^2(1-\theta^2)-2
=E_v+[u-1-v\theta][u-1+v\theta].
\tag{54}
$$
这保Ev平方及全部theta恢复差。
原1-theta²的付款由(54)与真实v逆取得，
不从一个未见norm反演。

因a4=lambda_b f4，
$$
f_4-\frac{U_b}{\omega_b}
=\frac{\epsilon_b}{\lambda_b\omega_b}.
\tag{55}
$$
所以(26)(29)的实际分母和差也完整回原。
lambda_c lambda_d的正确未商式是(15)，其Ev号为正。

### 11.4 i自项、原K与四mean

独立Kw、查询和幅度的差仍用
$$
K_w(Z_{\rm phys}-Z_{\rm rec})
=\epsilon_z-\epsilon_KZ_{\rm phys},
$$
其中epsilon_K=Kraw-Kw，
epsilon_z=Kraw Zphys-coef(qrec)。
(42)的递推保Gamma_i的真实付款和全部RNC平方费用。

写epsilon_G=Gphys-Gflat。
N对G一次、对查询二次，
所以完整差为
$$
B_{N,G^\flat}(q,\epsilon_q)+N_{G^\flat}(\epsilon_q)
+N_{\epsilon_G}(q+\epsilon_q),
\tag{56}
$$
其中BN未除2。
四mean用Dphys=Dflat+deltaD、dphys=dflat+deltad、
Fphys=Fflat+deltaF逐项展开；
包含deltaD deltad、deltad²及deltaF deltad，不能省平方项。
这与4226第9、12节同一原差，不添加额外均值。

### 11.5 原m、gamma与完整P/H尺度

s-act永远取原实际m/gamma_w。
明确设置
$$
q_{\rm raw}/s_{\rm act}=q+\epsilon_q,\quad
R_{\rm raw}/\gamma_w=k+\epsilon_R,\quad
G_{\rm raw}/s_{\rm act}^2=G^\flat+\epsilon_G,
$$
并记
$$
\chi_{\rm phys}=\gamma_w^6/m^3,\qquad
\epsilon_\chi=\chi_{\rm phys}-\chi.
$$
在同一权迹下，原P、H的完整缩放差分别为
$$
\begin{aligned}
\frac{P_{\rm raw}}{s_{\rm act}^3}-[P(q)+\chi k^3]
={}&3\mathcal T(q,q,\epsilon_q)
+3\mathcal T(q,\epsilon_q,\epsilon_q)+P(\epsilon_q)\\
&+\chi_{\rm phys}(3k^2\epsilon_R+3k\epsilon_R^2+\epsilon_R^3)
+\epsilon_\chi k^3,
\end{aligned}
$$
$$
\begin{aligned}
\frac{H_{\rm raw}}{s_{\rm act}^4}-[N_{G^\flat}(q)+\chi k^2]
={}&B_{N,G^\flat}(q,\epsilon_q)+N_{G^\flat}(\epsilon_q)\\
&+N_{\epsilon_G}(q+\epsilon_q)
+\chi_{\rm phys}(2k\epsilon_R+\epsilon_R^2)
+\epsilon_\chi k^2.
\end{aligned}
\tag{56a}
$$
原独立权的差另按同一多项式有限差商补回。
原m的定义差按4216/4213既有完整桥返回，
不能把它换成另一个未匹配的矩。
(46)的eta³-chi、m/eta/tau定义均仍保，
因此epsilon_chi也具有明确原来源。
这些式子保全部raw低阶R费用；
不能因已恢复k-hat从z2开始而删掉它们。

每个多项式替换用固定变量顺序的有限差商，
每个有理叶用
$$
A/d-A^*/d^*
=\frac{d^*(A-A^*)-A^*(d-d^*)}{dd^*}.
\tag{57}
$$
所有分母只来自本篇已列实际单位与明确k3开图。
幂零k3分量始终不取其逆。

## 12. 两primitive图和范围

全部推导分别在原两个marked帧
$$
M_0(w)=\begin{pmatrix}w&-1\\1&0\end{pmatrix},\quad
M_\infty(\sigma)=\begin{pmatrix}1&0\\\sigma&1\end{pmatrix}
$$
中成立。
三活动点仍有限，Gamma与所有点差由原射影差付款。

在重叠sigma w=1上，p0商中的头和b1变换为
$$
q_\infty=\sigma^{-4}q,\quad
t_\infty=\sigma^{-6}t+8\sigma^{-5}q,\quad
(b_1)_\infty=\sigma^{-2}b_1+5\sigma^{-1}.
$$
因此
$$
\rho_\infty=\sigma^{-2}\rho+\sigma^{-1},
\quad(f_4)_\infty=\sigma^{-8}f_4.
\tag{58}
$$
未取p/e商时，保377107的(46b)(46c)全部费用，
再对rho定义用(57)。
p=0本身在两图普通相合，不能只覆盖有限w。

本篇不重开整D、旧K0 PID或任何冻结计算。
p0的几何保留基(w,rho)仍开放；
式(51)中的真实高P、全部H、四mean和RNC仍是下一相容输入。
有限48/144只来自完整原模型及Artin纤维，
没有选择单根，没有删除零头或nil，
也没有把必要系统的有限长度冒称原图为空。

## 13. 整个命名 sigma=0 面的非零纯rho必要式

本节只对原第二primitive帧的sigma=0面证明纯rho结果。
一般sigma的norm仍含chi；不能把特殊纤维的结论迁成纯(sigma,rho)关系。
特别不能由本节的空纤维或有限纤维推断一般chi不会逃向无穷。

### 13.1 原帧及全部有限矩

在sigma=0，原帧M_infty(0)是恒等矩阵，
marked零点就是原无穷点，实际固定配对为
$$
K_0=\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix}.
$$
所有活动点仍在此原合法有限帧内。
这里不是把一个自由K替成方便矩阵。

令
$$
a_\rho=(\rho-1)/128.
$$
直接乘回K0得到
$$
n_\rho=(a_\rho,-a_\rho,0,4a_\rho,16a_\rho/5,-112a_\rho-1)^t.
\tag{59}
$$
因此
$$
\det H_\rho=-96a_\rho^3/5.
$$
前向本面a_rho由真实Hankel付款。
但下文泛域回原时仍把全部a_rho分母一并正清，
不丢rho=1等分母头的原厚度。

写
$$
c_\rho=\frac{13}{3}+\frac5{96a_\rho}.
$$
(18)的完整三次为
$$
\boxed{
g(T)=T^3+c_\rho(T+2)^2+\frac{36T+16}{5}.}
\tag{60}
$$
这由三行
g0-g1=-4、-g0+4g2=-16/5、
4g1+16g2/5=112+1/a_rho逐项返回；
不是选取三次的某一根。

此帧
$$
k(T)=-1-T,\qquad k_3=k_2=0.
\tag{61}
$$
故(32)中的j4、j5以及整个Zi都不含chi。
原完整P的常项直接给
$$
\chi=P(q_i(0),q_b(0),q_c(0),q_d(0)).
\tag{62}
$$
其chi头为-1，是旧有理单位。
所以本节没有遗漏一个未消的共同尺度参数；
其余原P/H/mean仍保持(51)。

### 13.2 固定整个24元代数与原norm成员

令F=QQ(rho)。
按第4–6节固定构造：
先整首一三次及有序首一二次，再整v二次，最后整j2二次。
固定24基为
$$
x_b^a x_c^b v^c j_2^d,\qquad
0\le a<3,\quad0\le b,c,d<2,
\tag{63}
$$
按(a,b,c,d)升序。
xd由和式恢复；不选择根、因子或某个嵌入。

对这项纯数学定义，所有泛域逆都固定由乘法矩阵伴随构造。
若b是某一级自由代数的元素，定义
$$
b^\#=\text{乘法矩阵 }\operatorname{adj}(M_b)\text{ 的第0列},
\qquad N_b=\det M_b.
$$
于是
$$
bb^\#-N_b
$$
按已建立的首一关系有完整普通余商。
只有在泛域构造中才写b^{-1}=b^\#/N_b。
第13.3节统一把所有Nb正清回原，
不宣称这些全分裂norm在原支撑上都是单位。

所用逆按正文次序固定为：
Hrho、三根差、omega_b、1-theta²、
原u/r/四权、ell/beta/q，
以及(20)–(33)已出现的实际有理叶。
它们在整个泛代数中的可逆性由第13.4节的全24首层同时证明；
不从单个物理分支推全代数逆。

记完整i-RNC源
$$
\mathcal R_2=(Z_i)_0(Z_i)_2-(Z_i)_1^2.
\tag{64}
$$
它属于同一个原(42)列表，且在(61)后不含chi。
定义
$$
\mathcal N_\infty(\rho)=
\det M_{\mathcal R_2}
\quad\text{在全部24基(63)上}.
\tag{65}
$$
由固定乘法矩阵的伴随第0列得到某个zeta，
并有准确的普通恒等式
$$
\mathcal N_\infty
=\mathcal R_2\,\zeta+\sum_\nu C_\nu T_\nu.
\tag{66}
$$
Tnu是实际有序首一三次、二次、v二次、j2二次，
并保形成系数时的全部普通inverse余商。
固定先降j2、再v、再xc、最后xb，
给(66)的完整有限普通差商。
这里没有运行或计算一个数值矩阵，也不宣称已经输出其展开系数。

### 13.3 所有泛域分母仅正乘

将每次伴随逆与实际旧逆比较，用
$$
b^{-1}-b^\#/N_b=\frac{N_b-bb^\#}{bN_b}.
\tag{67}
$$
b是本面真实已付元素；Nb只是暂用的纯rho泛域分母。
(67)把每次替换的全部原关系费用明确补回。

依固定变量顺序展开(66)、其全部系数恢复和(67)；
将每个QQ(rho)系数写成互素分子/首一分母。
定义Dclr为这个有限列表中全部分母的乘积，
包括最终norm自身的分母，按出现次序计重。
原已付非纯rho单位可留在原系数环中；
任何新泛域纯rho头一律进入Dclr，不在原环中取逆。

于是字面定义
$$
\boxed{\mathscr R_\infty(\rho)=D_{\rm clr}(\rho)
\mathcal N_\infty(\rho)\in\mathbb Q[\rho].}
\tag{68}
$$
(66)(67)给
$$
\boxed{\mathscr R_\infty(\rho)\in I+(p,\sigma)}
\tag{69}
$$
的完整有限普通构造。
所有实际K、Gamma、原P1…P7、RNC、矩、
theta/幅度与尺度定义差均按第11节回原。
Dclr的任意零纤维和原乘法重数留在(68)，没有被删去。

### 13.4 全24分支的普通首层非零见证

以下仅为(65)非零的纯纸面证明，不是数学程序或pilot。
以a_rho趋于无穷读正式Laurent首层。
先在Z_(7)的显式有理系数中取模7；
2、3、5、96、128均为7单位。
(60)的首层为
$$
g_{\rm lead}(T)=T(T-1)(T-4).
$$
三个根全部单且互异，原k在三点均非零。
对顺序(0,1,4)，(20)给
$$
(c_j/a_\rho)_{\rm lead}=(4,1,3),\qquad
(\omega_j/a_\rho)_{\rm lead}=(3,5,6).
\tag{70}
$$
直接复核：
c/a的分子是T²+T+2，分母为g_lead'(T)；
再乘k=-1-T即得第二组三值。

全部六个有序根选择都使
$$
\theta_{\rm lead}=3\text{ 或 }4,\quad
\theta_{\rm lead}^2=2,\quad v_{\rm lead}^2=5
\quad\text{于 }\mathbb F_7.
\tag{71}
$$
5是F7非平方，故保整个F49二次域的两个根。
不选择其中一个根。
u=1+theta v、r=1+2theta v、
2u±3和2v±3在这两个根上全部非零；
否则v会成为F7元素。
因此所有原u/r/权、lambda、omega_b及1-theta²的首层分母非零。

整j2二次的两个根也全部保留。
其
$$
J_{\rm lead}:=(a_\rho j_2^2)_{\rm lead}
=\left(\frac{8\ell}{\beta r(\omega_b/a_\rho)}\right)_{\rm lead}
$$
在每个分支都是非零元素。
形式上可在代数闭包中添a_rho^{-1/2}，
只为同时读取全部24个根值的首项；
这不选择物理解，也不改变norm的原24重数。

rest Gamma、a(z)、b(z)保持有界。
由(12)、(30)(31)，依次有
$$
j_3\sim\frac{\rho j_2}{2},\qquad
j_4\sim-\frac{\rho^2j_2}{8},\qquad
j_5\sim\frac{\rho^3j_2}{16}.
\tag{72}
$$
原因是C6唯一最高层为beta j3²/4；
P7中(t/2)j4的最高层再高于C7，
而t/q~rho/2。
三步都只除正文已经付款的头。
这些阶数同时有特征零的符号上界：
三个rest根及全部权/幅度系数在正式1/a_rho过滤中有界，
j2阶为-1/2，故j3、j4、j5的最高可能阶分别为1/2、3/2、5/2。
上述完整首层代数在Z_(7)上有限且各分母的首层norm为7单位，
所以模7的非零首层也证明特征零的这些最高系数非零。
不是只从一个模7的次数观测排除特征零更高项。

实际
$$
K_0^{-1}e_0=
\frac1{128}(1,-1,0,4,16/5,-112)^t,
$$
故
$$
Q_{01}(K_0^{-1}e_0)=-1/128^2.
\tag{73}
$$
i列唯一最高层为j5 K0^-1 e0。
由rho~128a_rho，
$$
\mathcal R_2\sim -2^{20}J_{\rm lead}\,a_\rho^5.
\tag{74}
$$
每个24分支的该系数都非零。
全部乘回，整norm在a_rho无穷端具有准确极点阶
$$
\boxed{24\cdot5=120.}
\tag{75}
$$

所有generic逆的乘法norm同样是其完整有限首层的乘积；
(70)(71)显示这些乘积均非零。
因此它们确为QQ(rho)中的非零元素，
足以合法定义第13.2节的全部泛域构造。
但它们的原零纤维依然按第13.3节保留。

这里的模7论证只读固定全部单根首层；
整系数关系、两次完整二次扩张和所有24根均未删除。
非零首层经Z_(7)提升，证明QQ上的(65)非零。
因此(68)是一个真正非零的纯rho普通必要多项式。

### 13.5 完整rho与sigma厚度的准确后果

令d_infty=deg R_infty；它由(63)–(68)的有限定义确定，
本篇没有声称计算出其展开系数。
因为(75)，d_infty=120+deg Dclr。
除以非零有理首项可将(68)首一化，保所有因子与原重数。

所以在整个命名p=sigma=0面，
rho落在完整QQ[rho]/(R_infty)中。
结合(61)(62)，chi只贡献一次恢复，
全部有序根、权二次、j2二次及原eta三次给
$$
\ell(A_{\rm phys})\le72d_\infty
$$
的完整Artin纤维界，tau仍作为实际自由单位保留。
这不称该面为空。

若还需原双重sigma层，写(69)为
$$
\mathscr R_\infty=J+pA+\sigma B,\qquad J\in I.
$$
则
$$
\mathscr R_\infty^2-\sigma^2B^2
=(J+pA)(\mathscr R_\infty+\sigma B)
$$
完整给
$$
\mathscr R_\infty^2\in I+(p,\sigma^2).
\tag{76}
$$
故原双重层也不被替成sigma=0的约化层。
在该层k3=0、k0=-1+5sigma仍是有限nil单位，
可沿同一全P一次恢复chi；一个保守全纤维界为288d_infty。
所有次数只针对这里写明的命名厚层。

最后，在一般sigma上仍可形成整24元
$$
\mathcal N(\sigma,\rho,\chi)=
\det M_{\mathcal R_2(A+\chi D)},\qquad \deg_\chi\mathcal N\le48,
$$
并将全部纯(sigma,rho)分母正清。
(70)–(75)只证明这个完整三参数必要式非零。
它仍保同一个实际chi，不能拆各chi系数为零，
也不能把它叫作纯(sigma,rho)约束。
一般p0位置问题仍须继续使用完整(51)。

## 14. 正乘共同尺度后的一般纯位置必要式

本节新增完整正乘桥，才把一般sigma的chi依赖消去。
它不由第13节的特殊纤维直接推断，也不假设chi有界。

### 14.1 不反sigma的真实正乘变量

在第二primitive帧，原固定K给
$$
k_2=\sigma\widetilde k_2,\quad
\widetilde k_2=1+6\sigma-24\sigma^2,
$$
$$
k_3=\sigma^2\widetilde k_3,\quad
\widetilde k_3=(1-2\sigma)(1+6\sigma).
\tag{77}
$$
将(77)代(34)，有字面式
$$
D=\sigma^5B,
$$
$$
K_wB=
\frac{2\widetilde k_3^2}{q^2}
(t\sigma\widetilde k_3-3q\widetilde k_2)e_0
-\frac{2\sigma\widetilde k_3^3}{q}e_1.
\tag{78}
$$
本式不反sigma，不从D中作未知正因子短除。

增添同一点定义
$$
Z=\sigma^5\chi.
\tag{79}
$$
Z不是新单位，sigma也不是新单位。
真实i列为
$$
Z_i=A+ZB.
\tag{80}
$$
若原k2、k3或D尚独立，
(78)的差由
k2-sigma k2tilde、k3-sigma² k3tilde、
原q/t/K定义差的有限多项式差商返回。
其中没有sigma分母，所有nil层保留。

令q_Z为(80)的真实Kw极式，其他三rest极式不变。
固定同一内容泛函W，W(k³)=1，定义
$$
\boxed{
F_Z=Z+\sigma^5\mathcal W(P(q_Z)).}
\tag{81}
$$
它是Z次数至多3的多项式。
在(79)下
$$
F_Z=\sigma^5\mathcal W(P(q)+\chi k^3).
\tag{82}
$$
所以FZ是全原P的正乘来源，绝非新的自由方程。

更精确地，若EZ=Z-sigma⁵chi独立，
则
$$
F_Z-\sigma^5\mathcal W(P(q_\chi)+\chi k^3)
=E_Z\left[
1+\sigma^5\mathcal W
\frac{P(q_Z)-P(q_\chi)}{Z-\sigma^5\chi}
\right].
\tag{83}
$$
右边商是完整三次有限差商，保所有平方、立方项。
i-RNC从q_Z回q_chi也保相同EZ的完整二次差商。
因此整(80)(81)和原P/RNC在任意nil底环上有准确原费。

### 14.2 整24再添首一2的泛域定义

先在F=QQ(sigma,rho)中按全文固定顺序构造整个24元代数：
整三次全部有序根、完整v二次、完整j2二次。
所有泛域逆都仍用乘法伴随，并保全部普通余商。
第14.3节证明这些逆在整个泛代数中有效。

定义实际二次
$$
R(Z)=Q_{01}(A+ZB)=a_2Z^2+a_1Z+a_0.
\tag{84}
$$
a2尚未在原物理环付款。
这里只在泛代数中用
$$
a_2^\#=\operatorname{adj}(M_{a_2})e_0,\qquad
N_2=\det M_{a_2}
$$
定义
$$
T_Z=Z^2+\frac{a_2^\#a_1}{N_2}Z+
\frac{a_2^\#a_0}{N_2}.
\tag{85}
$$
其真正普通来源为
$$
N_2T_Z-a_2^\#R(Z)
=(N_2-a_2^\#a_2)Z^2,
\tag{86}
$$
右边按原24元的首一关系有完整普通余商。
不使用一个未付款的物理a2逆。
N2的零面将在最终纯位置分母正清中完整保留。

整个48元环境是(85)的一次首一二次扩张；
固定基为(63)的每项再乘Z^0、Z^1。
保两个Z根及任意nil，不选择一根或一个域。

定义唯一的纯位置函数
$$
\Omega(\sigma,\rho)=\det M_{F_Z}
\quad\text{在整个48元基上}.
\tag{87}
$$
乘法矩阵的伴随第0列、固定降Z再降原四变量的单首一余商给
$$
\Omega=F_ZW_0+T_ZW_Z+\sum_\nu T_\nu W_\nu.
\tag{88}
$$
用(86)代回TZ，并按每一次泛域逆的伴随普通身份返回。
每个QQ(sigma,rho)系数先写成互素分子/分母，
按rho>sigma的字典序把分母首项系数归一为1。
全部纯(sigma,rho)分母按出现顺序乘积正清，
包括N2、原24元逆的各个norm以及最终det自身分母。
定义这个固定有限乘积为Dpos，最后
$$
\boxed{
\mathscr C(\sigma,\rho)
=D_{\rm pos}(\sigma,\rho)\Omega(\sigma,\rho)
\in\mathbb Q[\sigma,\rho].}
\tag{89}
$$
这里Dpos不在原环取逆。

(81)–(88)及完整EZ/原坐标费用给
$$
\boxed{\mathscr C(\sigma,\rho)\in I+(p).}
\tag{90}
$$
(90)对全部原sigma、chi、a2零面成立。
若泛代数某个分母在原纤维上为零，它仍保留在(89)的正因子中，
不删纤维、不减重数。

这是纯证明的固定有限矩阵定义；
没有运行矩阵、计算det或声称列出其展开系数。

### 14.3 完整两Z根及全部24分支的非零证据

在sigma=0，(78)准确给
$$
B=-6K_0^{-1}e_0/q,\qquad
a_2=Q_{01}(B)=-36/(128^2q^2).
\tag{91}
$$
q在本面是实际单位，故a2在整个第13节的24元泛代数中可逆。
所有旧泛域分母的非零已由第13.4节的完整首层证明，
N2也由(91)的全24乘积非零。
所以(85)在sigma=0保持真正首一二次，
没有同时降度到无穷远的伪分支。

同时
$$
F_Z\big|_{\sigma=0}=Z.
\tag{92}
$$
在首一二次Z²+(a1/a2)Z+a0/a2中，
Z的二阶乘法行列式为a0/a2。
因此完整48元的(87)在sigma=0为
$$
\Omega(0,\rho)
=\operatorname{Norm}_{24}\left(\frac{\mathcal R_2(A)}{a_2}\right).
\tag{93}
$$
这里已包括二次的两个根；
没有只检查Z=0或挑选一个有限根。

沿第13.4节的整个首层，
$$
q^2\sim\beta_{\rm lead}^2J_{\rm lead}/a_\rho,
$$
$$
a_2\sim-\frac{9a_\rho}{2^{12}\beta_{\rm lead}^2J_{\rm lead}},
\qquad
\mathcal R_2(A)\sim-2^{20}J_{\rm lead}a_\rho^5.
$$
所以
$$
\frac{\mathcal R_2(A)}{a_2}
\sim
\frac{2^{32}\beta_{\rm lead}^2J_{\rm lead}^2}{9}\,a_\rho^4.
\tag{94}
$$
全部24分支的首项都非零；
其整乘积给准确极点阶
$$
24\cdot4=96.
\tag{95}
$$
和第13节一样，符号过滤先给上界，
Z_(7)的全单根首层再证明最高系数非零。
因此Omega(0,rho)及Omega(sigma,rho)都非零，
(89)是一个真正非零的纯位置普通必要多项式。

这个证明处理了共同尺度逃逸：
并非直接把chi在sigma0的值固定；
而是先保真实Z=sigma⁵chi及完整两根二次，
然后用正乘全P的FZ。
正是(91)保持二次头、(92)保原正乘来源，
才使(93)成为有效的完整norm证据。

### 14.4 另一primitive图与准确几何边界

在原两图重叠，
$$
\sigma=1/w,\qquad
\rho_\infty=w^2\rho_0+w.
$$
将(89)代入上述同点基变换，
再乘足够的w正幂清除所有分母，得到
$$
\mathscr C_0(w,\rho_0)\in\mathbb Q[w,\rho_0],
\qquad
\mathscr C_0\in I+(p).
\tag{96}
$$
具体原乘子也作同一有限变换与正乘。
w不在整个第一图付款；
其零面和原幂保留在最后正因子中。
该双有理代换可逆，所以C0不是零多项式。
第二图包括整个sigma=0；第一图的w=0也未删除。

因此在两个原primitive保留几何基上，
p0的参数像被一个非零纯二变必要式约束。
这把保留的二维(σ,rho)或(w,rho0)基支撑限制到至多一维。
不由此宣布全部原位置有限、原图排空，
不把该必要曲线的性质直接迁到原物理商。
完整(51)的高P、H、四mean与RNC仍在同一点继续施加。

一般全参数norm N(sigma,rho,chi)的旧范围说明仍然正确；
真正纯位置结论(90)依赖本节新增加的正乘Z、完整48元和全P桥，
不能删去这些步骤后仅引用sigma0特化。
