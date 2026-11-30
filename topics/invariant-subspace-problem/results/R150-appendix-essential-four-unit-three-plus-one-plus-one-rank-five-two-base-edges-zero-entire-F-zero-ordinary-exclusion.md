# R150：全单位3+1+1两基边零面的原F零面普通排除

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**完整纯证明；零数学程序、零试算。** 本篇新增
$$
\boxed{1\in(I_{3+1+1},u,v,F).}
\tag{1}
$$
因此 $F$ 在整个原 $u=v=0$ 条件商中为单位。证明保两个完整曲率分量及所有幂零厚度；没有把本条件单位迁到一般图。

## 1. 同一原模型、已付单位与真实误差

使用：

- [原十五来源与六维环境](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-fifteen-source-recovery-and-monic-six-dimensional-environment.md)，blob **e75f291baea3e8b5fa317966a8672289845d81d4**；
- [曲率厚度及原三边覆盖](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-base-edge-ideal-and-curvature-thickness-cover.md)，blob **1303ea2658629d83f2a7c34c532038f690034524**；
- [真实 $\nu$ 单位](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-first-mean-jet-unit.md)，blob **36eab05e2886598a89f0c99e560df21c74dbe40b**；
- [方差单位与精确 $p$ 消去](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-variance-unit-and-exact-curvature-elimination.md)，blob **95964c60f4ba3a652e1b24ac677a140cf825f606**；
- [两头、三参数与固定K真实关系的修订版](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-three-parameter-recovery-and-fixed-Gram-relations.md)，blob **e85c16d55f074c1fcd04f81d8c80d75be76385d2**。

在原 $u=v=0$ 条件商中已付
$$
p=0,\quad \kappa,b,c,\ell,\nu,q,w,r,\mathcal V_1,w-r,H
\text{ 为单位}.
$$
沿同一实际参数
$$
y=\nu/w,\quad t=r/w,\quad
V=\mathcal V_1/w^2,\quad d_*=b+ct^2=2(y^2-V),
$$
$$
S=1+t,\quad \delta=t-1,\quad
z=y-b-ct=\kappa q/w,\quad Z=2y-S,
$$
$$
H=t-2yS+2y^2+d_*,
\qquad J=S^2-t-2yS+2y^2-d_*,
$$
$$
f=F/\ell,\quad B=B_0/\ell,\quad C=C_0/\ell,\quad
\Lambda=\kappa w^2/\ell^2,
\tag{2}
$$
$y,t,V,\delta,z,H$ 都是已经付款的单位；本证明不倒 $S=t+1$、$Z+z$ 或任何新多项式头。

四个真实原来源记为
$$
R=\frac{2P_{A,3}}{w^3},\quad
E=\frac{E_1}{2w\ell},\quad
N=\frac{2N_2}{w^2\ell},\quad
Q=\frac{2\kappa P_{A,4}}{3w^2\ell}.
$$
前稿的完整 ordinary 身份是
$$
R=2y^3-3d_*y+b+ct^3,\qquad
Z^2=H+J,
$$
$$
\boxed{tz=R-tZ-(S-y)H-2yJ,}
\tag{3}
$$
$$
\boxed{2VfH-bctJ=tQ-(t+2V)N+2VZE.}
\tag{4}
$$
所有 $P_{A,3},P_{A,4}$ 的真实高 jet 误差已由前稿未取商公式保留；原 $p\in I+(u,v)$ 使其完整回填，不需要新的 reduced-point 假设。

以下只增加准确 $f=0$。因 $\ell$ 已付，这就是原 $F=0$ 面。

## 2. 两个真正B/C节点组合给一条线性权来源

由 (4) 及旧 $bct$ 单位，
$$
J=0.
$$
前稿的两行完整恢复给
$$
B_*=\frac{ct}{\delta},\qquad C_*=-\frac b\delta,
$$
$$
\boxed{
\begin{aligned}
b(1-t)(B-B_*)&=N-(2y-t)E,\\
ct\delta(C-C_*)&=N-(2y-1)E.
\end{aligned}}
\tag{5}
$$
记 $\varepsilon_B=B-B_*$、$\varepsilon_C=C-C_*$。这两个差是原 $E_1,N_2$ 的明确倍数，不能把自由 $B,C$ 直接设成一个未经付款的值。

完整的原 mean 在本面仍是
$$
\overline E_B=\Lambda(1-2y)+c-2cC-2B^2,
$$
$$
\overline E_C=\Lambda(t^2-2yt)+b-2bB-2C^2.
\tag{6}
$$
特别保留 $-2\Lambda y,-2\Lambda yt$ 两项。

以 $\overline P_B=P_B/\ell^3$、
$\overline N_B=N_B/\ell^3$ 等同源归一，完整原 $P/N/E$ 展开给字面身份
$$
\boxed{
\begin{aligned}
R_B&:=2\overline N_B-B\overline E_B-2\overline P_B\\
&=c(C+2B-1)+\Lambda(2B+ct),\\
R_C&:=2\overline N_C-C\overline E_C-2\overline P_C\\
&=b(B+2C-1)+\Lambda(2t^2C+bt).
\end{aligned}}
\tag{7}
$$
$y$ 的交项在这个真实组合中抵消；它们没有从原 mean 中被删掉。

令
$$
\Omega=3ct-3b-2\delta.
$$
将 (5) 的两个差完整保留，有
$$
\boxed{
\Omega=
\delta\left(\frac{R_B}{c}+\frac{R_C}{b}\right)
-\delta\left[
\left(3+\frac{2\Lambda}{c}\right)\varepsilon_B+
\left(3+\frac{2\Lambda t^2}{b}\right)\varepsilon_C
\right].}
\tag{8}
$$
所以 $\Omega$ 是本 $F=0$ 面的原普通来源。式 (8) 不反演 $t+1$。

## 3. 固定K的两整曲率分量

定义前稿的两个真实 Gram 组合
$$
X=t(B-c)-(C-b),\qquad
Y=t(B-c)+(C-b),\qquad
L=f-bB-cC+bc.
$$
在本 $f=0$ 面，(5) 给 $L=0$，误差是
$-b\varepsilon_B-c\varepsilon_C$。同样
$$
X_*=\frac{t(b+c)}{\delta},\qquad
Y_*=\frac{t(c-b)}{\delta},
$$
$$
X-X_*=t\varepsilon_B-\varepsilon_C,\qquad
Y-Y_*=t\varepsilon_B+\varepsilon_C.
\tag{9}
$$

前稿固定 $K$ 的两整曲率关系给
$$
\boxed{Y_*=k_Az,\qquad X_*^2=\rho_Az^2}
\tag{10}
$$
模全部已显示的原来源误差，其中
$$
\begin{array}{c|cc}
\text{原曲率分量}&k_A&\rho_A\\ \hline
A=2&-2491/2821&961/36673\\
A=-6&525937/72625&52441/2905
\end{array}
\tag{11}
$$
例如 $A=2$ 的第二原 Gram 关系是
$2821(2tL-zY)-2491z^2=0$，所以用旧 $z$ 单位而非新头反演得到 (10)；另一分量同理。平方关系保全部厚度，未选择 $X/z$ 的一个根。

这两个分量来自已付的完整曲率 CRT；$A=0,\infty$ 的双厚度和其它无穷远面早已通过普通来源排除。本篇没有另行选择二次根或删一条曲率支。

## 4. 只用旧单位的单参数普通归约

固定 (11) 的任一整分量，置两个有理常数
$$
\eta=12k_A-6,\qquad \rho=\rho_A,
$$
以及实际参数
$$
\xi=\frac Zz.
\tag{12}
$$
只倒旧 $z$，不倒 $\xi$、$1+\xi$ 或 $S$。

由定义 $\Omega$ 与 $z$，有完整字面关系
$$
ct=\frac{y-z}{2}+\frac{\delta}{3}+\frac{\Omega}{6},
\qquad
b=\frac{y-z}{2}-\frac{\delta}{3}-\frac{\Omega}{6},
$$
$$
d_*=\frac S2(y-z)+\frac{\delta^2}{3}
+\frac{\Omega\delta}{6}.
\tag{13}
$$
因而
$$
\boxed{12Y_*=S-3Z+6z+\frac{2S}{\delta}\Omega.}
\tag{14}
$$
沿 (10)，可普通回填
$$
E_S:=S-3Z-\eta z
=12(Y_*-k_Az)-\frac{2S}{\delta}\Omega.
\tag{15}
$$

下面两条从 $J$ 和 (13) 直接展开，保留 $\Omega,J$，不是仅对一个点成立：
$$
\boxed{
\delta^2=-3SZ+6Z^2+6Sz-2\Omega\delta-12J,}
\tag{16}
$$
$$
\boxed{
6\delta X_*=3Z^2-\delta^2+6t-2\Omega\delta-6J.}
\tag{17}
$$
定义固定多项式
$$
D_\eta(\xi)=-3\xi^2+(18-3\eta)\xi+6\eta,
$$
$$
T_\eta(\xi)=3\xi^2+\frac{9\eta-18}{4}\xi
+\frac{\eta(\eta-6)}4.
\tag{18}
$$
(15)–(16) 给完整误差
$$
\delta^2-z^2D_\eta(\xi)
=(-3Z+6z)E_S-2\Omega\delta-12J.
\tag{19}
$$
又因 $S^2-\delta^2=4t$ 是字面身份，
$$
\begin{aligned}
4[t-z^2T_\eta(\xi)]
={}&E_S[S+(3Z+\eta z)]\\
&-[\delta^2-z^2D_\eta(\xi)].
\end{aligned}
\tag{20}
$$
因此 (18) 没有反演 $D_\eta$ 或 $T_\eta$，也没有补一个未知根。

由完整 (3) 及 $H=Z^2-J$，
$$
\boxed{
2t(z+Z)+Z^2(S-Z)=2R+2(S-3y)J.}
\tag{21}
$$
代 (19)–(20)，并只清旧 $z$，得到真正普通的三次来源
$$
\boxed{
P_\eta(\xi)=
16\xi^3+(11\eta-6)\xi^2
+(\eta^2+3\eta-18)\xi+\eta(\eta-6).}
\tag{22}
$$
具体地，(21) 左边在 $S=3Z+\eta z$、$t=z^2T_\eta$ 时等于
$z^3P_\eta(\xi)/2$。其差分别为
$2[t-z^2T_\eta](z+Z)$ 和 $Z^2E_S$，故 (22) 的全部 ordinary 误差均已显示。

再令
$$
B_\eta(\xi)=16\xi^2+(11\eta-30)\xi+\eta(\eta-10).
$$
从 (18) 有字面
$$
3\xi^2-D_\eta+6T_\eta=\frac32B_\eta.
$$
因此 (17)、(19)、(20) 把 $6\delta X_*$ 普通恢复成
$3z^2B_\eta/2$。平方后使用真实
$X_*^2-\rho z^2$，只清旧 $z$，得第四次来源
$$
\boxed{
Q_{\eta,\rho}(\xi)=B_\eta(\xi)^2-16\rho D_\eta(\xi).}
\tag{23}
$$
若记上述恢复差为 $E_X$，则平方误差就是
$E_X(6\delta X_*+3z^2B_\eta/2)$；
另保 $36\rho z^2[\delta^2-z^2D_\eta]$。
这给 (23) 的字面回乘，不是从平方等式择根。完整三个原误差的系数为
$$
\boxed{
\begin{aligned}
\frac{9z^4}{4}Q_{\eta,\rho}
={}&36\delta^2(X_*^2-\rho z^2)
+36\rho z^2(\delta^2-z^2D_\eta)\\
&-E_X(6\delta X_*+3z^2B_\eta/2).
\end{aligned}}
$$

## 5. 两分量同一个固定7列 ordinary 终端

(11) 给
$$
\begin{array}{c|cc|cc}
&\eta&\rho&\eta\bmod11&\rho\bmod11\\ \hline
A=2&-46818/2821&961/36673&4&7\\
A=-6&5875494/72625&52441/2905&3&4
\end{array}
\tag{24}
$$
所有显示分母在 $11$ 处为单位。$P_\eta$ 的三次头是 $16$，
$Q_{\eta,\rho}$ 的四次头是 $256$，均在模 $11$ 保度。

### 5.1 $A=2$ 整分量

模 $11$，
$$
P=5\xi^3+5\xi^2+10\xi+3,
$$
$$
Q=3\xi^4+8\xi^3+6\xi^2+9\xi.
$$
完整短除为
$$
Q-(5\xi+1)P=6(\xi^2+\xi+5),
$$
$$
P-5\xi(\xi^2+\xi+5)=7\xi+3.
\tag{25}
$$
最后的线性余式为 $7(\xi-9)$，且
$$
(\xi^2+\xi+5)|_{\xi=9}=7\ne0\pmod{11}.
$$
这只是固定多项式 Euclid 的常数余式，不是对原物理参数选择 $\xi=9$。

### 5.2 $A=-6$ 整分量

模 $11$，
$$
P=5\xi^3+5\xi^2+2,
$$
$$
Q=3\xi^4+8\xi^3+2\xi^2+2\xi+4.
$$
完整短除为
$$
Q-(5\xi+1)P=8(\xi^2-\xi+3),
$$
$$
P-(5\xi+10)(\xi^2-\xi+3)=6\xi+5.
\tag{26}
$$
最后为 $6(\xi-1)$，而
$$
(\xi^2-\xi+3)|_{\xi=1}=3\ne0\pmod{11}.
$$
故两整分量的 $P,Q$ 都在 $\mathbb Q[\xi]$ 互素。

为明确 ordinary 而非只点集结论，对每个分量固定七列
$$
P,\ \xi P,\ \xi^2P,\ \xi^3P,\
Q,\ \xi Q,\ \xi^2Q
$$
按次数 $0,\ldots,6$ 取系数，形成真实有理 $7\times7$ 矩阵 $\mathsf S$。两式保度且 (25)、(26) 证明其模 $11$ 行列式非零，因此
$$
\det\mathsf S\in\mathbb Q^\times.
$$
准确的伴随矩阵身份
$$
\mathsf S\,\operatorname{adj}(\mathsf S)e_0
=(\det\mathsf S)e_0
$$
给 $\deg U\le3,\deg V_0\le2$ 的有理多项式，满足
$$
U(\xi)P_\eta(\xi)+V_0(\xi)Q_{\eta,\rho}(\xi)
=\det\mathsf S.
\tag{27}
$$
该固定伴随矩阵是有限普通乘子，不需要运行求系数。除以非零有理常数后，(27) 返回 $1$，保留原参数环中的全部幂零厚度。

## 6. 回原来源与完整曲率拼合

(27) 经 (22)、(23) 的已列差商回到
$R,E,N,Q,R_B,R_C$ 与真实两项 $K$ 关系；(8) 回到原
$P_B,P_C,N_B,N_C,E_B,E_C$，(5) 回到原 $E_1,N_2$，
(4) 回到真 $P_{A,4}$。

所有归一分母仅来自此前已付的
$\kappa,b,c,w,\ell,t,\delta,z,V,H$ 和非零有理常数。
没有反演 $t+1$、$\xi+1$、$\eta$ 或任何对 $y,t,V$ 的新多项式。

最后按原曲率 $A=2,-6$ 的完整 CRT 合并两个普通单位证书；其差 $8$ 是单位，两边的原二次 simple-point 商全部保留。此前真正的 $p\in I+(u,v)$ 把 (4) 的所有原 $T_0$ 高 jet 误差普通回填。因此得到
$$
1\in I+(u,v,f)=I+(u,v,F),
$$
即 (1)。

本篇只关闭该条件图的 $F=0$ 面。整个两基边零面、一般 $3+1+1$ 与普通 ISP 继续开放；没有执行数学程序、预因式或更换任何既冻目标。
