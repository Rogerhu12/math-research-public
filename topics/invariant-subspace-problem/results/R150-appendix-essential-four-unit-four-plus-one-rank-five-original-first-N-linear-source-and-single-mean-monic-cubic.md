# R150：全单位4+1的真实N1线性来源与EB首一三次，保完整线性头零面

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**新增范围。** 在原外均值、essential-four、rank H=5、准确支撑4A+B且A≠B、同一L在全支撑为单位的原图中，承接已付p,q单位及同七个原式恢复，本篇给出：

1. 真原N1在同(x,z,w)中是对w的线性式；
2. 完整原EB在同模型中是具有旧单位头的w三次，故可作真正首一源；
3. N1线性头为零的整个闭面普通返回一个固定x三次必要条件，同时保全部w三次及其它原条件。

不把线性头直接付成单位，不选x或w的根，不从必要条件宣称空性。全文纯证明，数学程序执行0次。

## 1. 同一个已完成恢复与准确符号

引用：

- [原4+1基点配对与完整P/N/mean](R150-appendix-essential-four-unit-four-plus-one-rank-five-base-pairing-mean-and-half-root-units.md)，blob 7fe86788180ad10ff36db5a6dafe1a14afdb38f5；
- [原整q0排除](R150-appendix-essential-four-unit-four-plus-one-rank-five-entire-q-zero-original-exclusion.md)，blob de6433c3a5e2dbc1493b7f6732651cb6115018dc；
- [原整p0排除](R150-appendix-essential-four-unit-four-plus-one-rank-five-entire-p-zero-original-exclusion.md)，blob d54a2463d86f0d5f70fb55c408776b718b6c73cd；
- [同七原式完整三参数恢复](R150-appendix-essential-four-unit-four-plus-one-rank-five-seven-original-sources-complete-three-parameter-recovery.md)，blob 6efda0274cf8074c517ea33e7d9a459de4a6dcf2。

最后一篇保全部P0、P1、N0、E0、P2、E1、P3误差与原尺度。本篇先在这七原式的准确商中显示式子，末节按同一有限差商把所有新增源普通返回；不把帽号代入当成新原条件。

沿用
$$
b=\frac{2x^3}{3x-1},\quad a=1-b,\quad Q_b=x-b,
$$
$$
A=\frac{x^2(2x-1)}{3x-1},\quad H=\frac{x}{A},
\quad g=xH,\quad R_c=2H^2-\frac1{2A},
$$
$$
z=\frac{\kappa^2p^3}{u^3},\qquad
w=\frac{\kappa p u_1}{u^2}.
$$
原x,3x−1,2x−1,x−1,z,κ,p,u均已付款；a、w及以下任何新系数未被反演。

为缩短公式，定义
$$
D=\frac x2-\frac H2w+z\frac H A(2g-\tfrac32),\qquad
\Phi=Q_b+xD+w-zR_c,
$$
$$
L=xw-2Hz,\quad
C=a+(H-1)Q_b+2Hw-\frac{4H}{A}(g-1)z,
$$
$$
U=\frac{1-C}{x}
-\frac{2b(1+x-D)w+(4\Phi-4x-2b)L}{4xz}.
\tag{1}
$$
这些都是前篇完整恢复给出的同一量：
$$
\delta=uD,\quad F=u\Phi,\quad
d_1=\frac{u^2}{\kappa p}L,\quad
u_2=pU,\quad d_2=p(xU+C).
\tag{2}
$$
还用
$$
r=\frac{p^2}{u}\mathcal R,\qquad
\mathcal R=\frac{Q_bw}{z}-2H.
\tag{3}
$$
没有改变任何原物理尺度。

## 2. 真实N1的完整原polar展开

仍令d=Dop1（此处Dop为原算子，不与(1)的无量纲D混淆），
dA的系数为d0=ux,d1,d2,d3，单点值为delta。真原N1是
$$
\begin{aligned}
N_1={}&\tau((d-F)T_0T_1)
-(\tau T_0)\tau(dT_1)-(\tau T_1)\tau(dT_0)\\
&+2F(\tau T_0)(\tau T_1)+\frac12\tau(T_0DopT_1).
\end{aligned}
\tag{4}
$$
它是N(Γ)的一阶系数，不是N(T1)。

真实五行有限乘法给
$$
\tau T_0=ux,\qquad \tau T_1=d_1,
$$
$$
\tau((d-F)T_0T_1)=-2\kappa p^2(ux-F)+b(\delta-F)uu_1,
$$
$$
\tau(dT_1)=\kappa(uxr-qd_1-2pd_2)+b\delta u_1,
$$
$$
\tau(dT_0)=\kappa(uxq+d_1p)+b\delta u,
$$
$$
\boxed{\tau(T_0DopT_1)=
2\kappa^2p^2q+b\kappa r u^2+b\kappa p u_1^2
-2b\kappa p u u_2.}
\tag{5}
$$
例如DopT1=κ(−2pT2−qT1+rT0)+bu1TB；
τ(T0T2)=buu2，不能丢掉该项。由(4)–(5)，未作恢复前的完整N1是
$$
\begin{aligned}
N_1={}&-2\kappa uxp^2+2\kappa Fp^2+b(\delta-F)uu_1\\
&-\kappa u^2x^2r+2\kappa uxp\,d_2-\kappa p d_1^2
-b\delta(uxu_1+ud_1)+2Fuxd_1\\
&+\kappa^2p^2q+\frac{b\kappa r u^2}{2}
+\frac{b\kappa p u_1^2}{2}-b\kappa p u u_2.
\end{aligned}
\tag{6}
$$

## 3. 同源线性化与全部系数

令
$$
\mathcal N=\frac{\kappa p}{u^4}\widehat N_1.
$$
先仅用(2)–(3)作真实尺度代入，(6)直接成为
$$
\begin{aligned}
\mathcal N={}&
\Phi(2z-bw+2xL)+bD[(1-x)w-L]\\
&+2zAU+2xzC+zQ_b-AQ_bw-L^2+\frac b2w^2.
\end{aligned}
\tag{7}
$$
此中U仍是同一E1恢复式(1)，没有独立选它。

将(1)的U代回，并用
$$
AH=x,\quad \frac bA=2g-2,\quad
3-2g=-\frac1{2x-1},
$$
可逐次消去二次w项。更具体地，U代入后的Phi系数精确化为
$$
2z-bw+2xL-\frac{2L}{H}=2z(3-2g).
$$
D的系数是
$$
b\big[(1-2x+1/H)w+2Hz\big],
$$
而
$$
bH(1-2x+1/H)=-2A
$$
使剩余w2系数恰为0。

全部非零系数及零系数如下：
$$
\begin{array}{c|c}
\text{项}&\text{系数}\\ \hline
w^2&0\\
w&A^2/x\\
wz&5-g\\
z&-x(7x^2+1)/(3x-1)\\
z^2&(4g^2-5g-5)/A\\
1&0
\end{array}
$$
故设
$$
K_0=\frac{x(7x^2+1)}{3x-1},\qquad
K_2=\frac{4g^2-5g-5}{A},
$$
$$
\boxed{\mathcal H=\frac{A^2}{x}+(5-g)z,}
\tag{8}
$$
便有真正新原式
$$
\boxed{\mathcal N=\mathcal H\,w+K_2z^2-K_0z.}
\tag{9}
$$
这些是原恢复后的全部系数；没有只保一个最高项。

其显式x形式可写为
$$
\frac{A^2}{x}=
\frac{x^3(2x-1)^2}{(3x-1)^2},\quad
5-g=\frac{7x-4}{2x-1},
$$
$$
K_2=\frac{(3x-1)(-14x^2+21x-6)}
{x^2(2x-1)^3}.
$$
式(9)没有反mathcalH，也没有反7x−4。

## 4. 线性头零面上的完整三次必要覆盖

设
$$
J_3(x)=49x^3-42x^2+28x-10.
$$
直接有
$$
K_2\frac{A^2}{x}+(5-g)K_0
=\frac{xJ_3(x)}{(3x-1)(2x-1)}.
$$
所以(9)给出未取mathcalH商的普通原组合
$$
\boxed{
\mathcal H[(5-g)w+K_2z]-(5-g)\mathcal N
=\frac{zx}{(3x-1)(2x-1)}J_3(x).
}
\tag{10}
$$
右侧prefactor是原单位。因此整个mathcalH=0面普通得到J3(x)，没有选三次根或删除其厚度。

在这个闭面，5−g才可由
$$
1=\frac{x}{A^2}\mathcal H
-\frac{xz}{A^2}(5-g)
\tag{11}
$$
付款，进而z=−A²/[x(5−g)]的恢复有显示误差。
这个条件单位不能移到一般图。J3本身也没有被当成单位；当前仅得到准确必要三次覆盖，未排空mathcalH0。

## 5. 完整EB及其旧单位三次头

原EB不是一个新极化，直接取原完整mean在单点的实际值。由同一五行，
$$
e_B=au^2+2\kappa uu_3+2\kappa u_1u_2,
$$
$$
(Dop\,d)_B=a d_0u+
\kappa(d_0u_3+d_1u_2+d_2u_1+d_3u).
$$
另由2F=a d0+κd3+bdelta，
$$
\frac{(Dop\,d)_B}{u^2}
=Q_bD+LU+(xU+C)w+2\Phi-ax.
$$
因此原恢复后的全部EB精确为
$$
\boxed{\begin{aligned}
\mathcal E_B:=\frac{\widehat E_B}{u^2}
={}&a(2x-1)+2(1-Q_b)D-2D^2+4\Phi(D-1)\\
&+2[(1-2x)w+2Hz]U-2Cw.
\end{aligned}}
\tag{12}
$$
(12)保完整Dd、d2、Fd和单点trace权b，没有由较短代理式替代。

由(1)，U关于w至多二次。其分子w2项为
$$
bH+4x(1-g/2)=2x,
$$
所以
$$
[w^2]U=-\frac1{2z}.
\tag{13}
$$
D、Phi、C都至多一次。因此(12)的唯一w3来源是
2(1−2x)wU，严格给
$$
\boxed{[w^3]\mathcal E_B=\frac{2x-1}{z}.}
\tag{14}
$$
它是旧原单位，不需要N1、mathcalH或任意新头付款。

故
$$
\boxed{\mathcal B_3(w)=\frac{z}{2x-1}\mathcal E_B
=\frac{z}{u^2(2x-1)}\widehat E_B}
\tag{15}
$$
是真正的首一w三次；其全部系数由(1)、(12)的有限公式显式确定。该式保整个原图，包括mathcalH0和7x−4=0，不只在可解N1的开图上成立。

## 6. 普通来源、整呈示和边界

若需要继续完整原输入，可在基环
$$
\mathbb Q[x,z,1/(xz(3x-1)(2x-1)(x-1))]
$$
上使用单首一三次B3，保整个秩3代数，而把N1的完整线性式(9)作为另一个原源。不能在定义中反mathcalH后只保它的单根。

帽号来源的普通运输完全由前篇固定七源误差支付：对R=N1、EB逐变量作完整有限差商
$$
R-\widehat R=\sum_j(Y_j-Y_{j*})\Delta_jR,
$$
每个Yj−Yj*已经有P0、P1、N0、E0、P2、E1、P3的原标签。先清真实单位分母，再作有限幂差即可。式(9)、(15)因此是同一个原理想中的完整有理普通来源；它们不是只在约化点上成立的拟合条件。

mathcalH0上的J3也是(10)加上述同源回代给出的普通必要式。其余原mean、N/最高系数、固定物理核位置、rank和essential条件仍保。本篇没有新数学执行、字段分解、根选择、旧目标重放或一般空性断言。
