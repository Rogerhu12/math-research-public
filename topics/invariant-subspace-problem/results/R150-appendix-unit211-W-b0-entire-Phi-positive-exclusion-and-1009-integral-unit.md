# R150：W/b0 整个 Phi 正阶的原 q2、R6、完整 N5 纸面排除

日期：2026-11-29（Asia/Taipei）  
会话：Astra-ISP-8542378f-20261127

**定理。** 在当前正确 W、完整 $b_0=0$ 物理图及已刊 N5 的同一原单位范围内，任意 1009 赋值位置都有
$$
\boxed{v(\Phi)=v(k+4)=0.}
$$
这里原物理点的 $\Phi\ne0$，但此前允许 $v(\Phi)>0$。本篇排除全部正阶，不由正则化擅自把原 $\Phi=0$ 非开图纳入 N5 必要式或宣称该图已闭。若另有既有 exact-zero 排除，仍按其独立原来源引用。

证明只用原 $q_2,R_6$ 与完整 $N5$ 三个必要式。先对 $\mu$ 整的全部剩余参数作明确分支，再对唯一可能的 $\mu$ 极点中心作三个原有理式的一阶展开。没有新数学执行，不重做旧投影、结式、范数、初始理想或 jet 门；尤其不把 $N5$ 的 $f$ 常数系数解释成物理 $f=0$。

## 1. 原范围、权定义及整单位

固定剩余特征 1009；赋值可在任意有限扩张中取值，不要求阶归一为整数。引用已刊原结果：

- [e、k、u 整单位](R150-appendix-unit211-W-b0-entire-positive-e-ray-exclusion-and-e-k-u-integral-units.md)；
- [全 ell 整](R150-appendix-unit211-W-b0-global-ell-integrality-and-Vbar-positive-finite-weight-chart.md)；
- [全 delta 整单位](R150-appendix-unit211-W-b0-entire-delta-positive-exclusion-and-1009-integral-unit.md)；
- [全 Vbar 整单位](R150-appendix-unit211-W-b0-entire-Vbar-positive-exclusion-and-1009-integral-unit.md)。

本篇不需要后来完成的全 $m$、全 $M$ 或全 $A_*$ 整单位结论。原权为
$$
u=e+1,\quad Q=ek,\quad Vbar=uk+2,\quad\delta=1-Q,
$$
$$
\ell=\frac{u((k+2)^2-2ek)}{kVbar},\quad m=u-\ell,\quad
M=\ell^2\delta-m^2,\quad bc=\frac M{4\delta},
$$
$$
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,\quad
C_*=A_*m^2+J\delta\ell^2.
$$
准确权身份是
$$
\Phi=-\frac{2e^2(k+4)}{Vbar},\qquad
T_0=-\frac{ue(k+2)(k+4)}{Vbar}. \tag{1}
$$
因此 $\Phi,k+4$ 已整且正阶等价。假设 $v(\Phi)>0$，则 $\bar k=-4$。置 $U=\bar u$，得到
$$
\bar Q=-4(U-1),\quad \bar\delta=4U-3,\quad
\overline{Vbar}=2-4U,
$$
$$
\bar\ell=\bar m=\frac U2,\quad
\bar M=U^2(U-1),\quad
\overline{A_*}=-12U(U-1),\quad
\overline{C_*}=-4U^4(U-1). \tag{2}
$$
故 $U,U-1,2U-1,4U-3$ 非零；$\ell,m,M,A_*$ 在此图上自动是赋值单位，无须借用其他内部图。

令
$$
\mu=2\lambda-3,\quad
A_2=\frac{\mu^2+4\mu+5}{2},\quad
B_3=\frac{\mu^3+6\mu^2+12\mu+7}{2},
$$
$$
\kappa=\frac{uQ\ell}{A_*},\quad T=\kappa\mu,\quad
D=\ell A_2-T^2,\quad
K=\ell^2B_3-3\ell A_2T+2T^3. \tag{3}
$$
$T=\kappa\mu$ 是原 $b_0$，且 $\bar\kappa=U/6$。

## 2. 三个完整原必要式及一次 Phi 正则化

原必要式为
$$
q_2=2C_*A_2+2M\ell Q(3-4\lambda)
                  -8uQ\delta\ell T^2,\qquad
R_6=MK^2-4m^2D^3. \tag{4}
$$
完整 $N5$ 引用
[纯 lambda/T 六、四、五次原值等价](R150-appendix-unit211-W-pure-lambda-T-six-four-five-entire-value-equivalence.md)
及其原 source 47281。列出全部必要系数以固定同一点来源：
$$
P_{02}=(2-3u)(2u-\ell Q)-Qu+2u^3,\quad
G=\lambda P_{02}-(1-u)T_0,
$$
$$
P_c=QP_{02}(\ell+T)-GT_0,\quad
t_s=-\frac{P_c}{bcQ\Phi},\quad
V_s=-\frac GQ-\frac{P_c}{Q\Phi},\quad W_s=\frac{T_0}{2},
$$
$$
y_s=\frac{\ell W_s-uV_s}{M},\quad
c_\lambda=-\mu,\quad w=\lambda-1-T,
$$
$$
z_1=-2(\ell c_\lambda+2T)y_s-2\ell w+\frac{mTt_s}{\delta},
\qquad z_2=-\frac{2G}{Q}-4my_s,
$$
$$
Z_0=2(\ell c_\lambda+T)(\ell u w+V_sT)+2bc\,t_sT^2,
$$
$$
\boxed{N5=2mD(Z_0+Dz_2)+MKz_1.} \tag{5}
$$
$Z_0,z_2$ 的简式只是对 source 中完整三系数的准确整理，没有丢掉完整 $N4(V)$ 的常数项。

已刊原身份是
$$
N5=2mD\ell^2NV+Mz_{1,\mathrm{full}}H
       -2mDz_{2,\mathrm{full}}q-\frac{2f}{MQ}C_4.
$$
当前 $b_0/q_2$ 原图上 $C_4=0$，$NV,H,q$ 是同一点原条件，故 $N5=0$。这里不反演 $D$，不把分离 norm 零拼成同根充分性，也不把下标 $s$ 当作物理 $f=0$。

在 (2) 的整局部环中，(5) 除 $\Phi$ 外的权分母均为单位。$t_s,V_s,y_s,z_1,z_2,Z_0$ 对 $\Phi^{-1}$ 至多一次，故
$$
\boxed{\Phi N5\text{ 在整张 }\bar k=-4\text{ 图上正则。}} \tag{6}
$$
这一步沿原 $\Phi\ne0$ 物理点作准确有理恒等式清分母，不需要先证物理 $f,t$ 整，也不声称它在原 $\Phi=0$ 非开图仍是同一未局部化原理想元素。几何参数次数为
$$
\deg_\mu q_2\le2,\quad\deg_\mu R_6\le6,\quad
\deg_\mu(\Phi N5)\le5. \tag{7}
$$

## 3. mu 整时的完整原剩余式

设 $v(\mu)\ge0$。下式均为完整原式的剩余，简明省略 $\mu,T,D,K$ 上横线，记 $e_0=U-1$。由原权与 (4)：
$$
T=\frac{U\mu}{6},\qquad
q_2=\frac{4U^3e_0}{9}\,\widehat q,
$$
$$
\widehat q=4U(U-3)\mu^2-18(U+1)\mu-9(2U+3), \tag{8}
$$
$$
D=\frac U{36}\big((9-U)\mu^2+36\mu+45\big),
$$
$$
K=\frac{U^2}{8}(2\mu^2+7\mu+7)+\frac{U^3\mu^3}{108},
\qquad R_6=U^2(e_0K^2-D^3). \tag{9}
$$
未倒 $U-3$ 或 $\mu$，所有头降次都保留。

本图 $T_0=0$、$P_{02}=-4Ue_0^2$。一次正则化的全部系数是
$$
\overline{\Phi t_s}=\frac83e_0(4U-3)(\mu+3),\quad
\overline{\Phi V_s}=\frac23U^2e_0^2(\mu+3),\quad
\overline{\Phi y_s}=-\frac23Ue_0(\mu+3),
$$
$$
\overline{\Phi z_1}=0,\quad
\overline{\Phi z_2}=\frac43U^2e_0(\mu+3),\quad
\overline{\Phi Z_0}=-\frac1{27}U^4e_0^2\mu^2(\mu+3). \tag{10}
$$
$\Phi z_1$ 的两个二次项恰相消；其 $-2\ell w$ 项乘 $\Phi$ 后为零。将所有项代回 (5)，得到
$$
\boxed{\overline{\Phi N5}
 =\frac{U^4e_0}{27}D(\mu+3)
     \big((9-U^2)\mu^2+36\mu+45\big).} \tag{11}
$$
前置权因子非零，因此只需以下三个完整分支，允许相交。

### 3.1 D=0

由 $R_6$、$e_0\ne0$，有 $K=0$。准确原整理
$$
q_2=8uQ\delta\ell D+
        2M\big(\ell Q(3-4\lambda)-A_*A_2\big)
$$
在该支给
$$
3\mu^2+14\mu+18=0. \tag{12}
$$
$D=0$ 还给 $\mu\ne0$ 及
$U\mu^2=9(\mu^2+4\mu+5)$；$K=0$ 则给
$$
2\mu^3+14\mu^2+31\mu+21=0. \tag{13}
$$
(13) 对 (12) 的普通余式为 $-(25\mu+63)/9$。于是 $\mu=-63/25$，但 (12) 的值为 $1107/625$，其分子模 1009 等于 98，矛盾。没有反演 $D$。

### 3.2 mu=-3

(8) 化成 $9(2U-1)(2U-3)=0$。已付 $2U-1\ne0$，故 $U=3/2$。此时
$$
D=\frac3{16},\quad K=\frac9{32},\quad
e_0K^2-D^3=\frac{135}{4096}\ne0. \tag{14}
$$
因此原 $R_6$ 矛盾。本分支包含并准确排除 $\bar\lambda=0$，未预先删除它。

### 3.3 B0=0

令 $B_0=(9-U^2)\mu^2+36\mu+45$。完整多项式身份为
$$
(U+3)\widehat q+4UB_0
 =-9(U-1)\big(2(U-3)\mu+2U-9\big). \tag{15}
$$
故 $2(U-3)\mu+2U-9=0$。$\mu=-1$ 会给 $-3=0$，所以
$$
U=\frac{3(2\mu+3)}{2(\mu+1)}.
$$
代回 $B_0$ 得
$$
\frac{4(\mu+1)^2}{9}B_0
 =(4\mu+5)(3\mu+2)(\mu+2). \tag{16}
$$
只剩三个准确参数。下面始终使用 (9) 的同一个 $D,K$：

| $U$ | $\mu$ | $D$ | $K$ | $e_0K^2-D^3$ |
|---|---|---|---|---|
| $-3$ | $-5/4$ | $-25/16$ | $521/256$ | $-208941/16384$ |
| $15/2$ | $-2/3$ | $325/72$ | $18575/864$ | $4348085625/1492992$ |
| $3/2$ | $-2$ | $1/8$ | $1/32$ | $-3/2048$ |

三个分子模 1009 分别是 $-78,916,-3$，分母均为单位。故全与 $R_6=0$ 矛盾。(15) 从未倒 $U+3$ 或 $U-3$，表中的 $U=-3$ 和全部头零点都未丢。

所以整个 $\mu$ 整图排除。

## 4. mu 极点只可能在 U=3

若 $v(\mu)<0$，由原 $A_*$ 单位，$T=\kappa\mu$ 没有额外未知极点。$q_2$ 的二次最高系数由 (8) 迫
$$
4U(U-3)=0.
$$
$U$ 单位，故唯一 $U=3$。原 $R_6$ 的六次头在此也恰为零，不能单凭最高项排除，也不能把 $U-3$ 付为单位。下节保留全部三原式同时展开。

## 5. 唯一极点中心的三个正则一阶式

令
$$
E=u-3,\quad B=k+4,\quad x=\mu^{-1}.
$$
三者均为正阶，允许 $E$ 或 $B$ 恰为零。使用正则原缩放
$$
\mathcal Q=x^2q_2,\qquad
\mathcal F=x^5\Phi N5,\qquad
\mathcal R=x^6R_6. \tag{17}
$$
(6)–(7) 保证三式属于中心 $(E,B,x)=(0,0,0)$ 的
$\mathbb Z_{(1009)}$ 正则局部环。记 $\mathfrak n=(E,B,x)$，
$O_2$ 严格指 $\mathfrak n^2$ 中的正则有理函数。

完整一阶式是
$$
\boxed{\mathcal Q=288E+\frac{792}{5}B-1728x+O_2,} \tag{18}
$$
$$
\boxed{\mathcal F=-18E-\frac{81}{10}B+108x+O_2,} \tag{19}
$$
$$
\boxed{\mathcal R=\frac94E+\frac{99}{80}B+0x+O_2.} \tag{20}
$$
以下给出全部权导数和完整 $N5$ 五次头的推导。

### 5.1 权表及 q2/R6

中心 $u=3,k=-4$ 有
$$
Q=-8,\ \delta=9,\ \ell=m=\frac32,\ M=18,\ bc=\frac12,\
A_*=-72,\ \kappa=\frac12,\ P_{02}=-48,\ T_0=\Phi=0.
$$
固定 $u$ 对 $k$ 求导：

| 权函数 | 中心值 | $\partial_k$ |
|---|---:|---:|
| $\ell$ | $3/2$ | $9/40$ |
| $m$ | $3/2$ | $-9/40$ |
| $M$ | $18$ | $9/4$ |
| $bc$ | $1/2$ | $25/144$ |
| $\kappa$ | $1/2$ | $13/120$ |
| $P_{02}$ | $-48$ | $12/5$ |
| $T_0$ | $0$ | $-6/5$ |
| $\Phi$ | $0$ | $4/5$ |

固定 $k=-4$ 时 $\ell=m=u/2$、$\kappa=u/6$、$M=u^2(u-1)$，可直接求 $\partial_u$。记
$$
d_2=[\mu^2]D=\ell/2-\kappa^2,\quad
k_3=[\mu^3]K=\ell^2/2-3\ell\kappa/2+2\kappa^3.
$$
中心及导数为
$$
d_2=\frac12,\quad k_3=\frac14,\quad
\partial_ud_2=\frac1{12},\quad\partial_kd_2=\frac1{240},
$$
$$
\partial_uk_3=\frac14,\qquad \partial_kk_3=\frac7{80}.
$$
因此 $[\mu^6]R_6=Mk_3^2-4m^2d_2^3$ 的两个权导数分别为 $9/4,99/80$。中心 $[\mu^2]K=9/4$、$[\mu]D=3$，所以
$$
[\mu^5]R_6
=2\cdot18\cdot\frac14\cdot\frac94
 -4\left(\frac32\right)^2\,3\left(\frac12\right)^2\,3=0.
$$
这给 (20) 的完整 $x$ 系数。将同一权表代入
$[\mu^2]q_2=C_*-8uQ\delta\ell\kappa^2$，
两个权导数为 $288,792/5$；中心 $[\mu]q_2=-1728$，得到 (18)。

### 5.2 完整 Phi N5 五次头

定义纯权系数
$$
S=[\mu](\Phi t_s)
 =-\frac{P_{02}(Q\kappa-T_0/2)}{bcQ},
$$
$$
V=[\mu](\Phi V_s)
 =-P_{02}\left(\kappa+\frac12+\frac2k\right),\qquad
Y=[\mu](\Phi y_s)=-\frac{uV}{M}.
$$
由完整 (5)：
$$
Z_{2,1}=[\mu](\Phi z_2)
 =-\frac{P_{02}\Phi}{Q}-4mY,
$$
$$
Z_{1,2}=[\mu^2](\Phi z_1)
 =2(\ell-2\kappa)Y+\frac{m\kappa S}{\delta},
$$
$$
Z_{0,3}=[\mu^3](\Phi Z_0)
 =2(\kappa-\ell)\kappa V+2bc\kappa^2S.
$$
准确五次头为
$$
F_5=[\mu^5](\Phi N5)
=2md_2(Z_{0,3}+d_2Z_{2,1})+Mk_3Z_{1,2}. \tag{21}
$$
完整权表直接给

| 系数 | 中心值 | $\partial_k$ |
|---|---:|---:|
| $S$ | $48$ | $-238/15$ |
| $V$ | $24$ | $-2$ |
| $Y$ | $-4$ | $5/6$ |
| $Z_{2,1}$ | $24$ | $-67/5$ |
| $Z_{1,2}$ | $0$ | $3/5$ |
| $Z_{0,3}$ | $-12$ | $-3/5$ |

中心 $Z_{0,3}+d_2Z_{2,1}=Z_{1,2}=0$，且
$$
\partial_k(Z_{0,3}+d_2Z_{2,1})=-\frac{36}{5}.
$$
于是
$$
\partial_kF_5
=\frac32\left(-\frac{36}{5}\right)
 +\frac92\left(\frac35\right)=-\frac{81}{10}.
$$
沿 $k=-4$，完整 (11) 还给
$$
F_5(U,-4)=\frac{U^4(U-1)}{27}
              \frac{U(9-U)}{36}(9-U^2),
$$
其 $U=3$ 导数为 $-18$。同样 (11) 在 $U=3$ 恰等于
$$
6\left(\frac{\mu^2}{2}+3\mu+\frac{15}{4}\right)
          (\mu+3)(36\mu+45),
$$
四次头为 $108$，即 (19) 的 $x$ 系数。故 (19) 三项都由完整原 $N5$ 推出，没有无证替换或删除完整 NV 项。

## 6. 原单位一阶矩阵排除全部深层

(18)–(19) 对 $(E,B)$ 的系数行列式为 $2592/5$，是 1009 单位。设 $a=v(x)>0$。若 $\min(v(E),v(B))<a$，两式同一最低阶中二次余项严格更高，单位矩阵迫两个最低系数同时为零，矛盾。故
$$
v(E),v(B)\ge a.
$$
此后每个 $O_2$ 项的阶至少 $2a$。把 (18) 除以 $288$，把 (19) 除以 $-18$，原零式给
$$
E+\frac{11}{20}B-6x=O(x^2),\qquad
E+\frac9{20}B-6x=O(x^2),
$$
其中 $O(x^2)$ 仅表示阶至少 $2a$，不假设收敛幂级数、离散阶或形式解存在。相减、回代得
$$
v(B)\ge2a,\qquad v(E-6x)\ge2a. \tag{22}
$$
再代入原 (20)：
$$
0=\mathcal R=\frac{27}{2}x+O(x^2).
$$
$27/2$ 为 1009 单位；首项阶 $a$，余项阶至少 $2a>a$，不可能相消。因此唯一 $\mu$ 极点中心也全部排除，含所有相对趋近阶和更深 $\Phi$ 层。

## 7. 全覆盖及来源边界

§3 覆盖全部 $\mu$ 整；§4–6 覆盖全部 $\mu$ 极点。故在当前原 W/b0、已刊 N5 的同一物理图内，不存在 $v(\Phi)>0$。由 (1) 得 $v(\Phi)=v(k+4)=0$。

**推论（T0 整单位）。** 再结合已经独立完成的
[整个 m 正阶排除及三个整单位](R150-appendix-unit211-W-b0-entire-m-positive-exclusion-and-three-1009-integral-units.md)，
$k+2$ 是 1009 单位。由 (1) 以及已付 $u,e,Vbar,k+4$ 单位，
$$
\boxed{v(T_0)=0.}
$$
此推论才使用全 $m$ 结论；上面的整个 $\Phi$ 正阶排除本身不依赖它。


本文不宣称当前所有 W/b0 原解不存在，不增加规范点数或 scheme 长度界，不由 (6) 把原 $\Phi=0$ 非开图纳入当前必要理想。后者若需独立恢复，必须引用其自身完整原来源，不能由本估值定理代替。

原 N5 纸证 blob 为 06b542520dffe06fac601f892a9508ad51ce31eb，7517 字节，规范 leaf 为
[R150 原纯值等价](R150-appendix-unit211-W-pure-lambda-T-six-four-five-entire-value-equivalence.md)。
必要定义可对照已刊
[47281 原 N5 源](../notes/2026-11-28-unit211-W-entire-b0-new-full-N5-two-low-original-scalars-8542.py)，
blob 47281af16fdd0ad7500ecda377c3cb9f9d65e725，
SHA-256 e356e79c8570b34ef3d041f828a3906006d82bc813b3719ef606e7ce068cbfe8。
本篇只静读其 6749 字节必要定义前缀，SHA-256
53a8d55ef6bcc8dd0eb233ef387420f5e2d40c04c0418ff493d82aa605b1eef9；
不运行旧两个 scalar、全 gcd 或后续动作。

原一般完整 N4 三系数与低 D 来源还见
[原 odd N/P 与 NV 压缩](R150-appendix-unit211-W-original-odd-NP-full-NV-lower-D-ideal-compression.md)、
[一般缩放 N4 三恒等式](R150-appendix-unit211-general-scaled-entire-N4-three-compact-identities.md)。

全部结论是显示有理身份、完整原剩余分支与估值比较。未创建或运行新计算门，未修改任何已执行源、预算或回执。
