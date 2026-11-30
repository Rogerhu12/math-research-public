# R150：全单位3+2中央半值整面普通排除与六参数原恢复

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**纯证明；零数学执行、零导入、零试算。** 沿同一rank H=5、准确3+2、同一L全单位的原图，本篇证明
$$
\boxed{1\in(I_{3+2},2x-1).}
\tag{1}
$$
所以 \(2x-1\) 是一般3+2原商中的普通单位。结论用上一共同零面所付的两头覆盖，再由真实P2、N1、E1、EB和PB返回非零有理常数13；没有给方差A全局付款。随后给保所有原误差的六参数恢复，不宣布整个3+2闭合。

## 1. 原依赖、坐标与付款范围

依赖：

- [原模型及整个基点配对零面](R150-appendix-essential-four-unit-three-plus-two-rank-five-original-model-and-base-pairing-zero-exclusion.md)，blob **d51149dbee013d4d03ed02ff8f54c88de46865aa**；
- [七参数原恢复与三条奇jet线性式](R150-appendix-essential-four-unit-three-plus-two-rank-five-seven-parameter-original-recovery-and-three-odd-jet-linear-identities.md)，blob **1b39e715cf43c8362f58e21fa7edca657a7eebb4**；
- [方差与中央半值共同零面普通排除](R150-appendix-essential-four-unit-three-plus-two-rank-five-variance-central-half-joint-face-ordinary-exclusion.md)，blob **145ce0a925a43d4373f03d9e6b2e9b9ab75f7ba0**。

以下沿完整自由扩张 \(\rho^2=\kappa\) 及原u单位的同一规范化：
$$
\tau=(a,0,1;\ b,1),\quad a+b=1,\qquad
G=\begin{pmatrix}
0&0&p&1&v\\
0&-2p&q&w&r\\
p&q&s&h&j\\
1&w&h&0&0\\
v&r&j&0&k
\end{pmatrix}.
\tag{2}
$$
完整原P、N、mean、十五个实际jet来源及其尺度一律沿前稿。记
$$
x=p+b+v,\quad A=x^2-b/2-v,\quad
D=a+h,\quad \ell=q+bw+r,\quad F=\tfrac12\tau d,
$$
$$
d=(x,\ell,M;\ D,e),\qquad
U=\ell-xw,\qquad S=r-vw.
\tag{3}
$$
上篇已返回
$$
1=I_0+A V_A+(2x-1)V_c,\qquad I_0\in I_{3+2}.
\tag{4}
$$
这里只是两头的普通覆盖；以下首先在 \(2x-1=0\) 精确商中使用它。

## 2. 半值面先准确付款p并恢复原偶坐标

令
$$
J=I_{3+2}+(2x-1).
$$
原P0多项式恢复在J中给
$$
x=\tfrac12,\quad a=b=\tfrac12,\quad p=A,\quad v=-p.
\tag{5}
$$
(4)遂成为 \(1=pV_A\) 模J。因此p只在这个准确条件商中为普通单位；以下p逆均以(4)的实际代表回填。

原E0/N0的完整恢复是
$$
\begin{aligned}
D&=h+\tfrac12,\\
e&=F-\tfrac32p-(\tfrac12-p)D,\\
k&=-4p(F-p)+2pD,\\
j&=e+\tfrac p2-k,\\
M&=F-\tfrac14+p(1-h).
\end{aligned}
\tag{6}
$$
此处没有反演h、D、F或j。

第一条原奇jet式准确变成
$$
P_1=3pU.
\tag{7}
$$
故U属于J，且 \(\ell=w/2\)、\(q=-r\) 模J。为保未经取U商的完整误差，以下先把U留在式中。

## 3. 真P2直接恢复F，并保其原倍数误差

令
$$
R_F=F-D(p+\tfrac12).
\tag{8}
$$
在(5)–(6)已恢复、但尚未令U为零的环中，实际第二jet满足
$$
\boxed{
P_2=3pR_F+3U(pw-r)+\frac32U^2.}
\tag{9}
$$
所以
$$
R_F=\frac{P_2}{3p}-\frac{U(pw-r)}p-\frac{U^2}{2p}\in J.
\tag{10}
$$

为核准(9)的原尺度，P2是
\([t^2]P(T_0+tT_1+t^2T_2)\)，其中保留T2。由原P的三个矩直接展开，在U0商中
$$
P_2=3p\{M-(h+3p)/2\}.
$$
配(6)后大括号正是R_F。把
\(\ell=w/2+U\)
代回尚未合并的P2时，新增项恰
\(3U(pw-r)+3U^2/2\)，给(9)。没有把P(T1)代替第二jet。

因此J商中
$$
F=D(p+\tfrac12),\qquad
M=(h+3p)/2.
\tag{11}
$$

## 4. 真N1和E1付 \((h-1)w\)，不先反演h

前稿的原三行身份使用
$$
B=x^2-\frac x2-\frac v2+(1-x)D-F.
$$
在本面有
$$
B=-ph-R_F,\qquad S=r+pw.
\tag{12}
$$
所以实际N1/E1、保U和R_F误差时是
$$
N_1=pU-phS-R_FS+2p^2w,
$$
$$
\frac{E_1}{2}=(2p-\tfrac32+2F)U+(1-h)S.
\tag{13}
$$
定义实际普通组合
$$
N^\flat=\frac{N_1-pU+R_FS}{p}=-hS+2pw,
$$
$$
E^\flat=\frac{E_1}{2}-(2p-\tfrac32+2F)U=(1-h)S.
\tag{14}
$$
两者都在J中，并且
$$
S-2pw=E^\flat-N^\flat.
$$
从而
$$
\boxed{
(1-h)w=\frac{E^\flat-(1-h)(E^\flat-N^\flat)}{2p}
\in J.}
\tag{15}
$$
不需S、h或w的逆；p的条件单位已有(4)。

## 5. 完整B块mean的真实比例

原B常数mean的三个项可直接写成
$$
(e_{\rm quad})_B=\tfrac12+2h+w^2,\qquad
(\mathsf Dd)_B=\tfrac14+\tfrac h2+\ell w+M.
$$
因此
$$
E_B=h+w^2-2\ell w-2M-2D^2+4FD.
\tag{16}
$$
代(6)、\(\ell=w/2+U\)、(8)，得到未经再取商的精确式
$$
\boxed{
E_B=p(4D^2-3)+(4D-2)R_F-2Uw.}
\tag{17}
$$
所以实际原普通组合
$$
Q=\frac{E_B-(4D-2)R_F+2Uw}{p}=4D^2-3
\tag{18}
$$
属于J。

因 \(D=h+1/2\)，还有完全普通的非零常数身份
$$
\boxed{Q-(h-1)(4h+8)=6.}
\tag{19}
$$
它支付h−1在这个条件商中的单位。结合(15)，得到
$$
w=0\pmod J.
\tag{20}
$$
这里没有先把h−1假设为非零；其真实逆由(19)给出。

## 6. 原PB与非零有理常数13

记 \(y=D-1\)。在本面上，原B最高值准确为
$$
P_B=y^3-\frac32(1/2+w^2)y-\frac14.
\tag{21}
$$
故
$$
P_B^\flat=P_B+\frac32yw^2
=y^3-\frac34y-\frac14
$$
属于J，且
$$
4P_B^\flat=(D-2)(2D-1)^2.
\tag{22}
$$
没有反演这两个新因子，平方也保持原厚度。

令
$$
L=4P_B^\flat-(D-3)Q.
$$
由(18)、(22)，精确得到
$$
L=12D-11.
\tag{23}
$$
最后是完整普通常数返回
$$
\boxed{36Q-(12D+11)L=13.}
\tag{24}
$$
右端为非零有理单位，故 \(1\in J\)，完成(1)。本步没有使用根式或选取D的某一个二次根。

(5)–(6)的恢复误差由前稿P0/E0/N0的三角多项式恒等式回填；(9)、(13)、(17)保留了本篇再消元的所有真实误差。p及h−1的逆只用已经给出的普通代表。因而(24)返回同一个原理想，不是点集层面的矛盾。

## 7. 原环付款和六参数完整恢复

按完整自由基 \(1,\rho\) 取第一系数，并以原u单位的真实代表代回，(1)降回原坐标环。特别
$$
c=2x-1
$$
不含奇根ρ，因
\(x=(\kappa p_{\rm old}+\eta v_{\rm old})/u+b\)。
于是整个一般3+2原商都有一个普通身份
$$
1=I_c+cV_c,\qquad I_c\in I_{3+2}.
\tag{25}
$$

回到原七参数模型。第一条奇jet式
$$
\frac23P_1=2AU-cS+fw,\qquad f=2P_0
$$
与已付c单位给全图准确新参数
$$
t=U/c,\qquad U=ct,\qquad S=2At
\quad\pmod{(P_0,P_1)}.
\tag{26}
$$
未取商误差为
$$
S-2At=\frac{fw-\frac23P_1}{c}.
\tag{27}
$$
因此可用
$$
\boxed{(x,A,D,F,t,w)}
\tag{28}
$$
给整个同一原图的六参数恢复，所有余源均保留(27)的实际普通误差，不能漏掉P1标签。

令
$$
\mathcal H=pxc+AB,\qquad
\mathcal L=c(2p-3x+2F)+2A(1+x-D).
$$
另两条原奇jet式在已恢复商中准确为
$$
\boxed{
\mathcal Ht+pAw=0,\qquad
\mathcal Lt+(2px-A)w=0.}
\tag{29}
$$
具体它们分别是 \(N_1/2\) 与 \(E_1/2\) 的恢复值。没有给(29)的行列式、A、p或其它头付款，\(A=0\) 仍是完整待处理面。

本篇关闭整个中央半值面并付c单位，保原κ/η/u尺度和所有位置条件。一般3+2及普通ISP继续开放。
