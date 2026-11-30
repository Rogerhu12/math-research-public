# R150：rank H=5 全单位 4+1 的整个 p=0 原面排除

日期：2026-11-30 UTC。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。
root 新纯推导；r150_open_geometry 对原 jet、N0、完整 E0、F 比例及最后恒等式独立手核。**零数学程序执行。**

## 1. 结论、原范围和依赖

在原外均值 essential-four、rank H=5、准确支撑 4A+B、A≠B、同一原 L 在全支撑为单位的图上，本篇证明

$$
\boxed{1\in(I_{\rm original},p).}
\tag{1}
$$

因此真实配对 p=K(X0,X2) 在完整原商中是单位。它与已刊整 q0 排除合起来支付 p、q 两个单位。一般 4+1 图尚未由本篇排空；其它长度五分拆和普通 ISP 的状态不因此改变。

使用：

- [原4+1配对与mean单位](R150-appendix-essential-four-unit-four-plus-one-rank-five-base-pairing-mean-and-half-root-units.md)，原 blob 7fe86788180ad10ff36db5a6dafe1a14afdb38f5；
- [整个q0普通排除](R150-appendix-essential-four-unit-four-plus-one-rank-five-entire-q-zero-original-exclusion.md)，最终 blob de6433c3a5e2dbc1493b7f6732651cb6115018dc，已刊3931。

只使用这些原来源已经支付的 κ、u=u0、q、x、2x−1 等单位，保所有真实位置、一般双重 trace、原尺度和厚度。q 也可在 p0 上由前一篇的 (I,p,q)=(1) 条件来源清回；这里直接引用已刊3931的全图 q 单位，缩短最后的有限分母运输。

## 2. 原 trace、P0 和一个显示的单位

原 Frobenius 代数仍是

$$
\mathcal A=\mathscr R[\epsilon]/(\epsilon^4)\times\mathscr R,\qquad
\tau(f_A,f_B)=a(f_A)_0+\kappa(f_A)_3+b f_B,
$$

$$
a+b=1.
\tag{2}
$$

工作于准确 p0 面，记

$$
u=u_0,\quad x=\frac{\kappa q+bu}{u},\quad
Q=\frac{\kappa q}{u}=x-b,\quad A=x^2-\frac b2.
\tag{3}
$$

本篇 Q 只是显示的无量纲原量，不与其它权图的多项式 Q 混用。

原 P0 的准确身份是

$$
f=2x^3-3bx+b=\frac{2P_0}{u^3}.
\tag{4}
$$

直接普通展开给

$$
2(3x-1)A=2x^2(2x-1)+f.
$$

所以取

$$
A^\dagger=\frac{3x-1}{x^2(2x-1)}
$$

有

$$
\boxed{AA^\dagger=1+\frac{f}{2x^2(2x-1)}.}
\tag{5}
$$

(5) 把 A 在原商中的单位来源完全写明，分母都是此前已付单位。后继使用 A 的有限负幂时，最后由(5)清回，不能凭一个点集非零删去 A0 的厚度。

定义

$$
C=\frac{x}{A}-1.
\tag{6}
$$

没有求任何根。以下仍保原 a,b，不把 a 或 b 代成某个新权选择。

## 3. 真 p0 的实际五行和低阶原 jet

准确 p0 上的五行是

$$
\begin{aligned}
T_0&=(q\epsilon^3,u),\\
T_1&=(-q\epsilon^2+r\epsilon^3,u_1),\\
T_2&=(-q\epsilon+s\epsilon^2+t\epsilon^3,u_2),\\
T_3&=(q+r\epsilon+t\epsilon^2+v\epsilon^3,u_3),\\
T_B&=(u+u_1\epsilon+u_2\epsilon^2+u_3\epsilon^3,0).
\end{aligned}
\tag{7}
$$

它们是同一个固定 K 的真实 Gram 行。原局部曲线为
\(\Gamma(\zeta)=T_0+\zeta T_1+\zeta^2T_2+\zeta^3T_3+O(\zeta^4)\)。
只使用原 Pj=[ζj]P(Γ)，0≤j≤3，所以高阶真实物理项完全不影响本证明的系数。

对 \(Z=(z_0+z_1\epsilon+z_2\epsilon^2+z_3\epsilon^3,z_B)\)，置
\(\xi=z_B-z_0\)、\(m=\kappa z_3+b\xi\)。
完整原最高型为

$$
P(Z)=\frac{\kappa z_1^3}{2}-3\kappa m z_1z_2
+m^3-\frac{3b}{2}m\xi^2+\frac b2\xi^3.
\tag{8}
$$

将(7)代入，低三阶为

$$
z_0=q\zeta^3,\quad z_1=-q\zeta^2+r\zeta^3,\quad
z_2=-q\zeta+s\zeta^2+t\zeta^3,
$$

$$
z_3=q+r\zeta+t\zeta^2+v\zeta^3,\qquad
\xi=u+u_1\zeta+u_2\zeta^2+(u_3-q)\zeta^3.
\tag{9}
$$

这保证所有系数都来自真实原 jet；没有把 N(T1) 当作 N1 或加入任意参数偏导。

## 4. P1、P2、P3 的完整三角普通来源

定义实际误差

$$
\Delta_r=r-\frac q u u_1,\qquad
\Delta_t=t-\frac q u u_2,\qquad
\Delta_v=v-\frac q u u_3-\frac{q^2}{u}C.
\tag{10}
$$

写 m=xξ+e。由(9)，

$$
e=\kappa\Delta_r\zeta+\kappa\Delta_t\zeta^2+
\kappa\left(\Delta_v+\frac{q^2x}{uA}\right)\zeta^3+O(\zeta^4).
$$

完整普通三次展开是

$$
m^3-\frac{3b}{2}m\xi^2+\frac b2\xi^3
=\frac f2\xi^3+3A\xi^2e+3x\xi e^2+e^3.
\tag{11}
$$

而 z1z2=q²ζ³+O(ζ4)，z1³ 无三阶以下项。因此准确未取商身份为

$$
\boxed{
P_1=\frac32 f u^2u_1+3\kappa A u^2\Delta_r,
}
\tag{12}
$$

$$
\boxed{
\begin{aligned}
P_2={}&\frac32f(u^2u_2+uu_1^2)
+3\kappa A(u^2\Delta_t+2uu_1\Delta_r)\\
&+3xu\kappa^2\Delta_r^2 ,
\end{aligned}}
\tag{13}
$$

$$
\boxed{
\begin{aligned}
P_3={}&\frac f2[3u^2(u_3-q)+6uu_1u_2+u_1^3]\\
&+3\kappa A[u^2\Delta_v+2uu_1\Delta_t
 +(u_1^2+2uu_2)\Delta_r]\\
&+3x\kappa^2[2u\Delta_r\Delta_t+u_1\Delta_r^2]
+\kappa^3\Delta_r^3 .
\end{aligned}}
\tag{14}
$$

(14) 中 \(3\kappa Au^2\cdot q^2x/(uA)\) 与(8)的
\(-3\kappa uxq^2\) 完整相消，没有漏掉一个三阶项。

三条对角头均为同一个 \(3\kappa Au^2\)，由(5)合法支付。
逐次把(12)、(13)、(14)解作 Δr、Δt、Δv 的原乘子，得

$$
\Delta_r,\Delta_t,\Delta_v\in(P_0,P_1,P_2,P_3)
\tag{15}
$$

在只添已给普通单位 A 的环中。这里平方、立方项也保实际有限来源：例如 Δr²=Δr·Δr，由已经返回的 Δr 乘子递推；没有把它当作 radical 零而直接删除。

## 5. 完整原 N0 和 E0 的两个准确身份

记原均值元素 d=𝒟1、原 F=τd/2，置

$$
\delta=d_B=au+\kappa u_3,\qquad d_{A,0}=ux.
$$

从原 trace 直接有

$$
\boxed{F=aux+\frac{\kappa^2v}{2}+b\kappa u_3.}
\tag{16}
$$

完整原二次型仍是

$$
N(Z)=\frac12\tau((d-F)Z^2)-(\tau Z)\tau(dZ)
+F(\tau Z)^2+\frac14\tau(Z\mathcal DZ).
$$

对真实 T0，逐项为

$$
\tau T_0=ux,\qquad \tau(T_0^2)=bu^2,
$$

$$
\tau(dT_0)=\kappa qux+bu\delta,\qquad
\tau(T_0\mathcal DT_0)=2b\kappa qu^2.
$$

所以未取 P0 商时已经有

$$
\boxed{\frac{N_0}{u^2}
=A(F-\kappa q-x\delta)+\frac f2\delta.}
\tag{17}
$$

特别保留 fδ/2；它是普通 P0 误差，不能在未取商身份里省去。

完整原 mean 元素为

$$
\mathcal E=e-2\mathcal Dd-2d^2+4Fd,\qquad
e=aT_0^2+2\kappa T_0T_3+2\kappa T_1T_2+bT_B^2.
$$

其实际常数系数满足

$$
e_{A,0}=bu^2,\qquad
(\mathcal Dd)_{A,0}=\kappa qux+bu\delta.
$$

故

$$
\boxed{
\frac{E_0}{u^2}
=b-2Qx-2b\frac{\delta}{u}-2x^2+4x\frac Fu.
}
\tag{18}
$$

这里 E0 是完整 mean 元素的实际代数系数，已经由真实五列左逆和非退化 trace 普通回到原 mean；不是某个替代行的自极值。

## 6. 未取商的非零单位组合

定义

$$
R=F-\kappa q-x\delta
=\frac{N_0}{Au^2}-\frac{f\delta}{2A},
\qquad
Z=\frac{\delta}{u}-\frac x2.
\tag{19}
$$

因 \(2xA-b(2x-1)=f\)，(18)准确等价于

$$
\boxed{\frac{E_0}{u^2}=4AZ+f+\frac{4x}{u}R.}
\tag{20}
$$

用(10)的 v 表达式代(16)，没有先令 Δv=0，得到

$$
R=\frac{\kappa q}{2}\left[QC-\left(2+\frac{\kappa u_3}{u}\right)\right]
+\frac{\kappa^2}{2}\Delta_v.
\tag{21}
$$

另外两个都是纯普通身份：

$$
2+\frac{\kappa u_3}{u}=Z+\frac x2+1+b,
$$

$$
xQ-A(1-x)=\frac f2,\qquad
QC-\left(\frac x2+1+b\right)=-\frac{5x}{2}+\frac{f}{2A}.
\tag{22}
$$

所以(21)变成

$$
R=\frac{\kappa q}{2}
\left(-Z-\frac{5x}{2}+\frac{f}{2A}\right)
+\frac{\kappa^2}{2}\Delta_v.
\tag{23}
$$

从(20)、(23)消去 Z，得到完全未取商的关键身份

$$
\boxed{
10Ax=
3f-\frac{E_0}{u^2}
+\left(\frac{4x}{u}-\frac{8A}{\kappa q}\right)R
+\frac{4A\kappa}{q}\Delta_v.
}
\tag{24}
$$

(19)、(15)、(4)将右端全部回到六条真实原来源

$$
P_0,P_1,P_2,P_3,N_0,E_0.
$$

左端 10Ax 是有显示原付款的单位，故在准确 p0 面得到 ordinary1。
本链没有使用某个约化根的矛盾、额外位置特殊值或未知矩阵头。

## 7. 全部有限分母和 p 厚度的原返回

(12)–(15)、(19)、(24)给具体的有限加乘/非负幂 DAG。
其分母只含非零有理常数、κ、u、q、x、2x−1 及 A；前六项都是已付原单位，A由(5)支付。

令 J=I+(p)。以一个有限 A 幂清掉此 DAG 的所有 A 分母后，得到 A^N∈J。
N 按和取最大、乘积取和的明确分母指数递推即可确定，不需运行数学程序或展开巨大乘子。
设

$$
U_A=-\frac{f}{2x^2(2x-1)},\qquad 1=U_A+AA^\dagger.
$$

若 N>0，用完整有限身份

$$
\boxed{
1=U_A\sum_{j=0}^{N-1}(AA^\dagger)^j
+A^N(A^\dagger)^N
}
\tag{25}
$$

回到原已付环，得到 1∈J。若 N=0，则前一步已经直接给 1∈J。

进入 p0 的全部代入也保普通误差：实际原表达式减去 p=0 代入值等于 p 乘其逐幂有限差商。原 I 在模 p 的映像由同一原 P/N/mean 生成，不需删去任何 p-adic 幂零。
所以(1)是完整普通理想结论，等价于

$$
1=I_0+pV_0,\qquad I_0\in I,\qquad
\boxed{p\in(\mathscr R/I)^\times.}
\tag{26}
$$

q0 与 p0 各有独立普通证书后，一般全单位 4+1 图可合法使用 p、q 两个单位。
其余完整原来源、真实活动位置和一般分支仍须继续处理；本篇没有把它们视作完成。
