# unit211 单 B 余根零均值图：完整三 mean 与原加权迹排除正半权整面

日期：2026-11-30（UTC）。作者：Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；没有数学程序执行。** 在同一固定原 $K$、真实 $2A+B+C$、光滑 $(1,4)$、准确 $e=2$、$H(B)=0$ 及 $x=\tau(g_B)=0$ 的图上，本篇证明
$$
\boxed{2b-1\ \text{为原临界商中的单位}.}
\tag{1}
$$
已刊 B 二 jet 支付的是 $2b+1$，并未支付 (1)。本篇只使用同图完整三 mean、已付 $\Lambda$ 和真实原加权 $P-2N$ 迹。三 mean 的乘积关系通过一个明确普通逆化成线性恢复，保留全部幂零厚度；没有把两因子逐点分支代替原概形。

新位置图仍采用已刊完整有序 $R/Z$ 图及同一点 $A,B,C,S$ 的真实恢复；以下排除由原必要条件直接返回，因而不要求把固定 $K$ 换成自由 Gram，也不向外部 $R$ 或 $S$ 添加 mean。

## 1. 同一原图、恢复来源与完整多项式

原来源为：

- [单 B 余根零均值的 q0 原排除](R150-appendix-unit211-single-B-residual-zero-mean-zero-A-C-pairing-original-immersion-and-dual-jet-exclusion.md)，blob 671832adf19e39cc920a992dbfcfc94c7e70fba2；
- [完整三 mean 支付原 f](R150-appendix-unit211-single-B-residual-zero-mean-complete-three-means-original-total-scalar-unit.md)，blob b1f1743b6e2242862a9e40d7a052d9e249749e1b；
- [正确的原梯度头 Lambda 与真实 B 切向](R150-appendix-unit211-single-B-residual-zero-mean-original-gradient-head-unit-and-true-B-tangent-recovery.md)，修订 blob a364c1bc9af2161cd1ed40bdda5d0f8878e63260，已刊 4022；本文只用此正确版本；
- [真 B 二 jet 与另一余根](R150-appendix-unit211-single-B-residual-zero-mean-true-two-jet-negative-half-weight-and-marked-root-discriminant-units.md)，blob 1b0069b757eb0aefdfa7c5939a9d76d33deb3bd0；
- [完整有序 R/Z 图与真实四位置运输](R150-appendix-unit211-single-B-zero-mean-original-R-Z-bicubic-full-ordered-quadratic-atlas-and-four-position-transport.md)，blob 394ab47f22ba38224dde9e81e7227b3410bb6d2e。

令原临界理想及当前图的定义为 $I$。旧实际缩放已付 $p=d=1$；原活动代数为
$$
\mathcal A=\mathbb Q[\epsilon]/(\epsilon^2)\oplus\mathbb Q\oplus\mathbb Q,
\qquad
\tau=(a,1;b,c),\qquad a+b+c=1 .
$$
Gram 和真实核算子是
$$
G=\begin{pmatrix}
0&0&1&q\\
0&r_G&s&t_G\\
1&s&0&l\\
q&t_G&l&0
\end{pmatrix},\qquad
W_\tau=\begin{pmatrix}
a&1&0&0\\
1&0&0&0\\
0&0&b&0\\
0&0&0&c
\end{pmatrix},\qquad D=GW_\tau .
\tag{2}
$$
$\mathbf d=D1=(u,v,x,y)$，$2f=\tau\mathbf d$。同一原恢复完整给
$$
\begin{gathered}
z=l-1,\quad l=z+1,\quad
a=c(z^2-1),\quad b=1-cz^2,\quad s=-czl,\\
w=cq,\quad u=b+w,\quad t=\frac{2f}{cz},\\
x=0,\quad y=lu-t,\quad v=cl(t-zu),\\
t_G=l(2-z)w-t,\qquad r_G=c[(z+2)t-2lw].
\end{gathered}
\tag{3}
$$
这里 $t$ 不同于矩阵项 $t_G$。已付原单位为
$$
b,c,z,l,q,w,t,f,\Lambda,\qquad
\Lambda=lz(z+3)w+(z+2+bl)t.
\tag{4}
$$
(3) 不是另选的参数模型：前引 671832/b1f174/a364 已列其 $E_B,J_B,x$、定义及真实双点来源的全部普通误差。本文以下每次代入都保这些误差的有限差商。

原最高/第二多项式为
$$
P(h)=\frac12\tau h^3-\frac32\tau h\,\tau h^2+(\tau h)^3,
$$
$$
N(h)=\frac12\tau((\mathbf d-f)h^2)
-\tau h\,\tau(\mathbf d h)+f(\tau h)^2+\frac14\tau(hDh).
\tag{5}
$$
真实原系数为 $P(Q(T))+\rho U(T)^3$、$N(Q(T))+\rho mU(T)^2$，其中 $m=\tau\mathbf U$。全部系数、实际节点及 confluent jets 都保留。

## 2. 原三 mean 的准确半权特化

先在待排理想
$$
J=I+(2b-1)
$$
中工作。由 (3)，有
$$
b=\frac12,\qquad c=\frac1{2z^2},\qquad
a=\frac12-\frac1{2z^2}.
\tag{6}
$$
在未施 $2b-1=0$ 前，$c-1/(2z^2)=-(2b-1)/(2z^2)$，故 (6) 的误差已有普通来源。没有倒 $2b-1$。

完整原三 mean 在 (3) 中是
$$
E_A=b(1-2b)-2b(z+3)w+
\left(\frac1c-2(z+2)\right)w^2
+2[(1+cz)w+czb]t,
\tag{7}
$$
$$
\begin{aligned}
E_C={}&l^2b(1-2b)-2bl(z+3)w
+l\left(\frac{3-z}{c}-4\right)w^2\\
&+2b(2z+3+czl)t
+2\left(-\frac1c+z+2+czl\right)wt
-2(1+cz)t^2,
\end{aligned}
\tag{8}
$$
$$
W=\frac{aE_A+E_1+cE_C}{2}
=l(3-z)w^2-2wt-c(1+b)t^2.
\tag{9}
$$
这些不是在外部点评价的 mean。

令实际新比值
$$
\varpi=\frac{t}{2zw}.
\tag{10}
$$
其分母为旧单位，且 $\varpi$ 本身是旧单位的乘积。定义
$$
\mathcal F=\frac{E_A}{w}
=\varpi-z-3+
2\bigl[l(z-2)+(2z+1)\varpi\bigr]w.
\tag{11}
$$
再记
$$
A_z=4z^2+7z+1,\qquad
B_z=l(-2z^3+6z^2-4),\qquad
C_z=-8z^3+4z^2+10z+2 .
$$
同一个完整 $E_C$ 是
$$
\boxed{
E_C=w[-l(z+3)+A_z\varpi]
+w^2[B_z+C_z\varpi-4z(2z+1)\varpi^2].
}
\tag{12}
$$
两个真正线性因子及其原乘积为
$$
\mathcal R_-=\varpi+l,\qquad
\mathcal R_+=3\varpi+z-3,
$$
$$
\boxed{W=-w^2\mathcal R_-\mathcal R_+.}
\tag{13}
$$
同时
$$
\boxed{\frac{\Lambda}{zw}
=l(z+3)+(3z+5)\varpi.}
\tag{14}
$$
(11)–(14) 都由 (6)–(10) 直接普通代入；任何式子都未倒 $z+3$、$z-1$ 或 $2z+3$。

## 3. 第一因子的完整 ordinary 逆，继而取消原乘积

在精确 $\varpi=-l$ 处，(11)、(12) 分别给
$$
\mathcal F(-l)=-2\bigl[z+2+l(z+3)w\bigr],
$$
$$
E_C(-l)=-2l^3w[2+(z+3)w].
\tag{15}
$$
因此
$$
\frac{\mathcal F(-l)}2-\frac{E_C(-l)}{2l^2w}=z.
\tag{16}
$$
为保全部厚度，明确写两个普通差商：
$$
A_\varpi=1+2(2z+1)w,
$$
$$
Q_-=wA_z+
w^2[C_z-4z(2z+1)(\varpi-l)].
$$
有
$$
\mathcal F-\mathcal F(-l)=\mathcal R_-A_\varpi,
\qquad
E_C-E_C(-l)=\mathcal R_-Q_-.
\tag{17}
$$
将 (16)–(17) 合成，得到未取商身份
$$
\boxed{
1=\frac{\mathcal F}{2z}
-\frac{E_C}{2zl^2w}
-\frac{\mathcal R_-}{2z}
\left(A_\varpi-\frac{Q_-}{l^2w}\right).
}
\tag{18}
$$
所以 $\mathcal R_-$ 在原 $J$ 商中为单位，其逆明确是
$$
U_-=\frac{Q_-/(l^2w)-A_\varpi}{2z}.
\tag{19}
$$
(18) 的系数只使用旧 $z,l,w$ 单位。第一因子并非靠逐点分类删除。

现在从完整乘积 (13) 得
$$
\boxed{\mathcal R_+=-U_-W/w^2\pmod{(E_A,E_C)}.}
\tag{20}
$$
于是
$$
\varpi=\varpi_0:=\frac{3-z}{3}
\tag{21}
$$
在整个 $J$ 商中成立，包括 $\mathcal R_-=0$ 与 $\mathcal R_+=0$ 可能相交的非约化厚度。没有使用两因子的 CRT 或假设它们互素。

## 4. Lambda 付款后，全部 mean 只剩 z=3/2

不先倒 $2z+3$。由 (14) 和 $\mathcal R_+$ 的定义，精确有
$$
\boxed{
8(2z+3)=\frac{3\Lambda}{zw}-(3z+5)\mathcal R_+.
}
\tag{22}
$$
故
$$
1=\frac{8zw}{3\Lambda}(2z+3)
+\frac{zw(3z+5)}{3\Lambda}\mathcal R_+
$$
支付 $2z+3$ 的条件单位，全部系数仍为 (4) 的旧单位。

在 $\varpi=\varpi_0$ 时，
$$
\mathcal F_0=\frac23
\bigl[(z+3)(z-1)w-(2z+3)\bigr],
$$
$$
E_{C,0}=-\frac{2(z-1)w}{9}
\bigl[3(z-1)(2z+3)+(z+3)(z^2-3)w\bigr].
\tag{23}
$$
直接相加得
$$
\boxed{
9E_{C,0}+3w(z^2-3)\mathcal F_0
=-4zw(2z-3)(2z+3).
}
\tag{24}
$$
本式没有倒 $z-1$。

为保 (21) 的实际误差，取
$$
Q_+=wA_z+w^2[C_z-4z(2z+1)(\varpi+\varpi_0)].
$$
则
$$
E_C-E_{C,0}=\frac{\mathcal R_+}{3}Q_+,
\qquad
\mathcal F-\mathcal F_0=\frac{\mathcal R_+}{3}A_\varpi.
$$
完整原返回是
$$
\boxed{
4zw(2z-3)(2z+3)
=-9E_C-3w(z^2-3)\mathcal F
+\mathcal R_+\,[3Q_++w(z^2-3)A_\varpi].
}
\tag{25}
$$
使用 (18)–(22) 支付的逆后，(25) 给
$$
\boxed{z=\frac32,\qquad \varpi=\frac12.}
\tag{26}
$$
在该值下 $\mathcal F=(3/2)w-4$，所以同一个原 $E_A$ 普通给
$$
\boxed{w=\frac83,\qquad t=2zw\varpi=4.}
\tag{27}
$$
从 (3)、(6) 继续恢复全部真实数据：
$$
\begin{gathered}
l=\frac52,\quad b=\frac12,\quad c=\frac29,\quad a=\frac5{18},
\quad q=12,\quad f=\frac23,\\
u=\frac{19}{6},\quad v=-\frac5{12},\quad x=0,\quad y=\frac{47}{12},
\quad s=-\frac56,\quad t_G=-\frac23,\quad r_G=\frac4{27}.
\end{gathered}
\tag{28}
$$
所有减去这些常数的误差，都沿 (18)、(20)、(22)、(25) 和固定次序的有限差幂回原 $J$。没有在求出常数后重新选择物理 Gram 或改变原 germ 尺度。

## 5. 真实加权 P−2N 迹的完整原标签

为了明确原来源，定义
$$
S_3=\tau_S\tau_T(G(S,T)^3),\quad
C_3=\operatorname{tr}D^3,\quad
A_2=\tau\mathbf d^2,\quad A_3=\tau\mathbf d^3,\quad
A_D=\tau(\mathbf dD\mathbf d).
$$
$S_3$ 是全双和。准确压缩式为
$$
T_0=\frac{S_3}{2}-3A_D-4A_3+12fA_2-8f^3-\frac{C_3}{2}.
\tag{29}
$$
由完整原 (5) 直接展开，既刊 a364c1 §4 已给
$$
\tau(P(g))-2\tau(N(g))
=T_0+\tau((f-\tfrac52\mathbf d)E_{\rm act}),
\tag{30}
$$
其中 $E_{\rm act}=(E_A,E_1,E_B,E_C)$。活动双点的迹保真实一阶项：
$$
\tau(P(g))=aP(g_A)+DP(g_A)[g_1]+bP(g_B)+cP(g_C),
$$
$N$ 及原 $F_P,F_N$ 同理。不能只使用三个约化节点值。

另一方面，真实零列 $\mathbf U$ 和实际 $Z$ mean 给
$$
\boxed{
\tau(P(g))-2\tau(N(g))
=\tau(F_P)-2\tau(F_N)-2\rho P(\mathbf U)-\rho mE_Z,
}
\tag{31}
$$
$$
E_Z=\tau\mathbf U^2-2m^2,\qquad
\tau\mathbf U^3-2m\tau\mathbf U^2=2P(\mathbf U)+mE_Z .
$$
$P(\mathbf U)$ 是原实际 $Z$ 的最高源，因为自极值在那里为零；$E_Z$ 也是原零点 mean。于是
$$
\boxed{T_0\in I}
\tag{32}
$$
有 (30)–(31) 的完整普通标签。未对外部 $R/S$ 施加任何 mean。

## 6. 常数数据的五个真实迹

(28) 的实际矩阵是
$$
G_*=
\begin{pmatrix}
0&0&1&12\\
0&4/27&-5/6&-2/3\\
1&-5/6&0&5/2\\
12&-2/3&5/2&0
\end{pmatrix},
$$
$$
D_*=
\begin{pmatrix}
0&0&1/2&8/3\\
4/27&0&-5/12&-4/27\\
-5/9&1&0&5/9\\
8/3&12&5/4&0
\end{pmatrix}.
\tag{33}
$$
它们仍满足 $D_*=G_*W_{\tau_*}$，其中 $\tau_*=(5/18,1;1/2,2/9)$。直接有
$$
\mathbf d_*=(19/6,-5/12,0,47/12),\qquad
D_*\mathbf d_*=(94/9,-1/9,0,31/9).
\tag{34}
$$

先保双点贡献，得到
$$
A_2=\frac5{18}\left(\frac{19}{6}\right)^2
+2\frac{19}{6}\left(-\frac5{12}\right)
+\frac29\left(\frac{47}{12}\right)^2
=\frac{32}{9},
$$
$$
A_3=\frac5{18}\left(\frac{19}{6}\right)^3
+3\left(\frac{19}{6}\right)^2\left(-\frac5{12}\right)
+\frac29\left(\frac{47}{12}\right)^3
=\frac{8327}{864},
$$
$$
\begin{aligned}
A_D={}&\frac5{18}\frac{19}{6}\frac{94}{9}
+\frac{19}{6}\left(-\frac19\right)
-\frac5{12}\frac{94}{9}
+\frac29\frac{47}{12}\frac{31}{9}\\
={}&\frac{202}{27}.
\end{aligned}
\tag{35}
$$
全双和的半值可直接分为 AB、AC、BC 三对：
$$
\frac{S_3}{2}
=b(a+3s)+c(aq^3+3q^2t_G)+bcl^3
=-\frac{10}{9}+\frac{128}{3}+\frac{125}{72}
=\frac{1039}{24}.
\tag{36}
$$
AA 的三次贡献为零：该核在双变量局部代数中是 $r_G\epsilon\epsilon'$，其立方为零。式 (36) 已包含其它对的双点导数贡献。

最后由 (33) 的三周期，
$$
C_3=3br_G+3cr_Gq^2+6bcl(aq+t_G+qs)
=\frac{2}{9}+\frac{128}{9}-\frac{110}{9}
=\frac{20}{9}.
\tag{37}
$$
因此原压缩迹的精确值是
$$
\begin{aligned}
T_0
&=\frac{1039}{24}
-3\frac{202}{27}
-4\frac{8327}{864}
+12\frac23\frac{32}{9}
-8\left(\frac23\right)^3
-\frac12\frac{20}{9}\\
&=\boxed{\frac{196}{27}}.
\end{aligned}
\tag{38}
$$
这里的非零数来自原完整 $P/N$ 和真实 $D$，不是自由 Gram 的另一个目标。

## 7. 整面普通排除与后继范围

把 (28) 的全部恢复差按固定次序代入 (29)，以
$$
X^m-Y^m=(X-Y)\sum_{j=0}^{m-1}X^{m-1-j}Y^j
$$
回乘每个差，得到 $T_0-196/27\in J$。所有定义分母在 (4) 已付；两个后取逆的因子只按 (18)、(22) 的明确原单位身份使用，因而可以全部回代为原乘子。由 (32) 随即
$$
1=\frac{27}{196}\left[T_0-(T_0-196/27)\right]\in J.
\tag{39}
$$
再将 (6) 的差 $c-1/(2z^2)=-(2b-1)/(2z^2)$、以及全部原恢复差回填，(39) 是
$$
1\in I+(2b-1)
$$
的普通身份，故 (1) 成立。没有把支集上的常数恢复提升成无来源的 nil 删除。

已刊 $2b+1$ 和本篇 $2b-1$ 现在都可在同一 HBx0 原图使用。实际 $B$ 的三阶及更高 jets、四位置相容、全部原 $P/N$ 和活动/confluent mean 仍保留，当前整个 HBx0 图并未由本文排空。本篇没有调用、修改或重跑任何既有数学首算或冻结尾。
