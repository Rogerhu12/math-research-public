# unit211 精确二重 ruling：原 normal 极式消失、六次头与单位截面的三阶接触

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；零数学程序执行。** 本篇接已经给出全部原 $P/N$ 返回的精确二重层，不重算任何有限环境、投影或冻结尾。

新增结论是：完整最高梯度迫原 normal 极式的线性系数 $p_{11}$ 为零；其下一头又迫一个明确标量 $\mathcal E$ 为零。配合此前已成的最高三系数恢复，剩余最高梯度可精确写为这两式及六个较低系数。原 $y^4$ jet 同时给出实际截面的新位置约束
$$
\mathcal U-\zeta\tau a_RF\in
a_R^3H^0(\mathcal O(2)).
\tag{1}
$$
这里所有截面、位置、尺度均为同一个物理模型。余二次可以重根；本篇不声称整二重层已空。

## 1. 既有完整来源与同点记号

引用：

- [同一原根三次与完整 P/N 五次模型](R150-appendix-unit211-one-four-double-contact-same-root-cubic-and-complete-PN-quintic-model.md)，原 blob 3da43c8664ddb71b8362c3e689d868a55fec0ae6；
- [最高三个原系数与整个相位二次代数](R150-appendix-unit211-one-four-double-contact-top-three-original-coefficients-and-whole-quadratic-phase-recovery.md)，原 blob f7dcb25803ce979bbf1f7df535cadb1185810c65；
- [真实单位点投影的 Hankel 接触分离](R150-appendix-unit211-one-four-true-unit-point-projection-quartic-Hankel-contact-separation.md)，原 blob ed6ce1aa16a0e0aa446d2cce4951ddfeb7ad07ac。

在适配 $R=[1:0]$ 的二元参数中，真实五个截面为
$$
q=(XF,YF,XY^2H,Y^3H),\qquad
\mathcal U=Y(\tau F+HL).
\tag{2}
$$
$F,H,L$ 的二元次数分别为 $4,2,2$。写 $z=X/Y$ 后，(2) 是
$$
q=(zF,F,zH,H),\qquad \mathcal U=\tau F+HL.
$$
下文用同一字母表示相应仿射多项式。

最高系数
$$
F_0=[z^4]F,\quad H_0=[z^2]H,\quad l_2=[z^2]L
$$
都已经由原精确二重图支付为单位。$m=m_Z$ 与残余值常数 $\tau$ 也是原单位；$\tau$ 在本篇不是迹符号。

原多项式的实际系数定义
$$
P(q)=\pi F^3+F^2H P_1+FH^2P_2+H^3P_3,
$$
$$
N(q)=\beta F^2+FH A+H^2B,
\qquad
\deg P_i\le i,\quad\deg A,\deg B\le2.
\tag{3}
$$
这些是完整原 $P,N$ 的系数，未以自由 cubic 或自由 Gram 代替。此前已付
$$
\pi=-\tau^3,\quad\beta=-m\tau^2,\quad
M=m\tau,
$$
$$
E_F=\chi F+B+mL^2=0,\qquad
E_H=\chi H-A-2ML=0,
\tag{4}
$$
其中 $\chi$ 是由 $m l_2^2+\chi F_0=0$ 真正支付的单位。

保留整个相位代数
$$
Q_\zeta=\zeta^2+\zeta+1=0,\qquad
H_0l_2=(\zeta-1)\tau F_0.
\tag{5}
$$
它给
$$
a_2=\zeta^2Ml_2,\qquad
l_2=\frac{\zeta a_2}{M},\qquad a_2=[z^2]A\text{ 为单位}.
\tag{6}
$$
全文不选择 $\zeta$ 的一个根。记
$$
u=2\zeta+1,\qquad u^2=4Q_\zeta-3,
\qquad
\delta=\frac{\tau(\zeta+2)}m.
\tag{7}
$$
$u,\zeta+2,\delta$ 都是整个相位代数中的单位；例如
$(\zeta+2)(1-\zeta)=3-Q_\zeta$。

## 2. 全部原最高梯度先给一个二次整除

设
$$
A_*=A+2ML,\quad B_*=B+mL^2,
$$
$$
P_A=P_1+3\tau^2L,\quad
P_B=P_2+3\tau L^2,\quad P_C=P_3+L^3.
$$
原最高梯度精确为
$$
P(q)+\mathcal U^3=H\mathcal P,\qquad
\mathcal P=F^2P_A+FH P_B+H^2P_C.
\tag{8}
$$
$H$ 的最高系数是单位，故可从原系数普通除去这个多项式因子。这不反演参数值 $H(z)$。

原无基点条件已保证 $F$ 在整个二次代数 $\mathscr R[z]/(H)$ 中为单位，包含 $H$ 重根时的全部厚度。取其实际平方 inverse 的普通代表 $I_F,J_F$，使
$$
I_FF^2+J_FH=1.
$$
则完整普通身份为
$$
P_A=I_F\mathcal P+
H[J_FP_A-I_FF P_B-I_FH P_C].
\tag{9}
$$
因此对 $H$ 作首一短除，$P_A$ 的余式由原 $\mathcal P$ 返回。由于 $\deg P_A\le2$，其商是标量
$$
d=\frac{3\tau^2l_2}{H_0},
$$
所以
$$
\boxed{E_P=P_A-dH=0.}
\tag{10}
$$
$d$ 也是旧单位之比。这里没有取二次的一个根，也未把只在 reduced 根上消失的余式当作零。

## 3. 商标量与原 phase 的普通相容

由 (4)–(6)，
$$
\chi H_0=a_2+2Ml_2=(\zeta^2+2)Ml_2
$$
准确给
$$
\boxed{d=\delta\chi.}
\tag{11}
$$
为了记录完整原误差，令
$$
E_2=a_2-\zeta^2Ml_2,\quad
E_{NH}=\chi H_0-a_2-2Ml_2,\quad
E_{PH}=3\tau^2l_2-dH_0.
$$
未取相位商前就有
$$
\boxed{
H_0(\delta\chi-d)
=\delta E_2+\delta E_{NH}+E_{PH}
+\tau^2(\zeta+1)l_2Q_\zeta.
}
\tag{12}
$$
$E_2$ 的原普通来源在前篇式 (7)，其余均为 (4)、(10) 的实际最高系数。因此 (11) 没有漏掉任何原头的误差。

把 (10) 与 (4) 合并，得到
$$
\boxed{E'=P_1-\delta A-\tau^2uL=0.}
\tag{13}
$$
若记 $E_d=d-\delta\chi$，完整身份是
$$
E'=E_P+\frac d\chi E_H+\frac{E_d}{\chi}A_*.
\tag{14}
$$
所以此处每个系数都真回原最高梯度、第二梯度与相位；仅除旧 $\chi$。

在整个相位代数中，(13) 等价于
$$
\boxed{
L=\frac{\zeta}{m\tau}A+\frac{P_1}{\tau^2u}.
}
\tag{15}
$$
等价用到 $-\!(\zeta+2)/u=\zeta$，没有倒 $P_1$ 或其任一系数。

## 4. 第二次普通除法给准确的 quartic 表达式

由 (8)、(10)，
$$
\mathcal P=F^2E_P+
H[dF^2+FP_B+HP_C].
$$
因此同样按 $H$ 的单位最高系数普通短除，全原最高梯度继续给
$$
\mathcal I=dF^2+FP_B+HP_C=0.
\tag{16}
$$
定义
$$
\mathcal R=
\delta B_*^2-B_*P_B+A_*P_C.
\tag{17}
$$
保全部原误差，有
$$
\boxed{
\chi\mathcal I-\mathcal R
=E_F[\delta(\chi F-B_*)+P_B]+E_HP_C+\chi E_dF^2.
}
\tag{18}
$$
这给 (16) 与 (17) 在已保原来源下的双向普通运输。

把 (17) 按 $L$ 展开：
$$
\begin{aligned}
\mathcal R={}&[A+M(\zeta+1)L]L^3
+(\tau uB-mP_2)L^2\\
&+(A+2ML)P_3+\delta B^2-BP_2.
\end{aligned}
\tag{19}
$$
利用 (13)，定义较低参数次数的表达式
$$
\begin{aligned}
\mathcal R_{\rm low}={}&(P_1/\delta)L^3
+(\tau uB-mP_2)L^2\\
&+(A+2ML)P_3+\delta B^2-BP_2.
\end{aligned}
\tag{20}
$$
其完整差式仍在普通环中：
$$
\boxed{
\mathcal R-\mathcal R_{\rm low}
=-\frac{E'}{\delta}L^3+
\frac{M}{\zeta+2}Q_\zeta L^4.
}
\tag{21}
$$
故以下取头没有隐含丢去任何最高项或 phase 误差。

## 5. 唯一七次头迫原 $p_{11}=0$

写
$$
P_1=p_{11}z+p_{10},\quad
P_2=p_{22}z^2+p_{21}z+p_{20},\quad
B=b_2z^2+b_1z+b_0.
$$
在 (20) 中，除第一项外的参数次数至多六：
第二项至多六，第三项至多五，末两项至多四。因此
$$
\boxed{
[z^7]\mathcal R_{\rm low}
=\frac{p_{11}}{\delta}l_2^3.
}
\tag{22}
$$
$\delta,l_2$ 已经是原单位，所以
$$
\boxed{p_{11}=0.}
\tag{23}
$$
这个结论来自完整最高梯度的普通系数，不是任一活动节点的额外 mean，也不是一个选择的投影子式。

(9)、(12)、(14)、(18)、(21) 明确给出 (22) 的全部原标签。原始最高梯度系数中需要消掉的 $H$ 因子只经单位首项的普通多项式除法运输，因此 (23) 对全部幂零增厚也成立。

## 6. 六次头迫第二条原标量关系

现在 $P_1=p_{10}$ 为常数。(20) 的六次系数是
$$
[z^6]\mathcal R_{\rm low}
=l_2^2\left[
\frac{p_{10}}{\delta}l_2+\tau u b_2-mp_{22}
\right].
\tag{24}
$$
在整个相位代数中，用 (6) 与 $u^2=-3$，得到
$$
\boxed{
[z^6]\mathcal R_{\rm low}
=\frac{l_2^2u}{3\tau^2}\mathcal E,
\qquad
\mathcal E=a_2p_{10}+m\tau^2u\,p_{22}+3\tau^3b_2.
}
\tag{25}
$$
因此
$$
\boxed{\mathcal E=0.}
\tag{26}
$$
没有反演 $p_{10},p_{22},b_2$。$a_2$ 的单位来源是 (6)，现在可准确恢复
$$
p_{10}=-\frac{m\tau^2u\,p_{22}+3\tau^3b_2}{a_2},
$$
$$
\boxed{
L=\frac{\zeta}{m\tau}A+
\frac{\tau u\,b_2-mp_{22}}{a_2}.
}
\tag{27}
$$
原 $F,H$ 随后仍由完整第二梯度
$$
F=-\frac{B+mL^2}{\chi},\qquad
H=\frac{A+2m\tau L}{\chi}
\tag{28}
$$
普通回填，所有值、jet、原固定 $K$ 尺度同时运输。

## 7. 两条新原式与六个低系数精确保全最高梯度

本段先保前篇最高三系数给出的完整恢复
$\widehat l_2,\widehat l_1,\widehat l_0$，不重新运行或重建任何有限模型。

由其显示公式，在整个相位代数中，
$$
\widehat l_1-\frac{\zeta a_1}{m\tau}
=-\frac{\zeta p_{11}}{\tau^2u}.
$$
施 (23) 后，前篇的 $\widehat l_0$ 精确满足
$$
\boxed{
\widehat l_0-\frac{\zeta a_0}{m\tau}
-\frac{p_{10}}{\tau^2u}
=\frac{\zeta^2\mathcal E}{\tau^2a_2u}.
}
\tag{29}
$$
所以在 $p_{11}=\mathcal E=0$ 上，前篇三个系数恢复恰是本篇 (27)，并无第二组不同的 $L$。

将 (27) 代入 (20)，保 (23)、(26) 后，七次与六次系数都已精确消失。定义
$$
S_j=[z^j]\mathcal R_{\rm low},\qquad 0\le j\le5.
\tag{30}
$$
完整最高梯度等价于
$$
\boxed{p_{11}=0,\quad\mathcal E=0,\quad S_0=\cdots=S_5=0}
\tag{31}
$$
并保原第二梯度、phase 与上述恢复。

正向已逐式给出。反向由 (29) 先得 (13)，进而 $P_A=\delta\chi H$；(25)、(30) 给 $\mathcal R_{\rm low}=0$，(21)、(18) 给 $\mathcal I=0$，最后乘回两次 $H$ 即回 (8)。因此 (31) 不是只留必要的最高两个头。

若把恢复值代入任何其它原式，其误差均由固定差幂
$F(X)-F(Y)=(X-Y)\sum X^iY^j$
返回。全部反代只用本篇已经逐一说明的单位，不借未知系数 norm。

(31) 的八式都在同一完整二次代数中。后续若作理想呈示，仍须保每式与其 $\zeta$ 倍；本篇没有生成这些列，也没有执行新的有限运算。

## 8. $p_{11}=0$ 给真实单位截面的三阶接触

在 $R$ 处用局部坐标 $y=Y/X$，按原次数平凡化，写
$$
F^\circ(y)=F(1,y),\quad H^\circ(y)=H(1,y),
\quad L^\circ(y)=L(1,y).
$$
真实原列和单位截面为
$$
q^\circ=(F^\circ,yF^\circ,y^2H^\circ,y^3H^\circ),
$$
$$
\mathcal U^\circ=y(\tau F^\circ+H^\circ L^\circ).
\tag{32}
$$
$F^\circ(0)=F_0$ 为单位，故在普通形式幂级数环中可定义
$$
\frac{\mathcal U^\circ}{F^\circ}
=u_1y+u_2y^2+O(y^3),\qquad u_1=\zeta\tau.
\tag{33}
$$
这里只用常数项为单位的形式 inverse；所取有限 jet 都有有限普通差商返回。

从原 (3) 直接取次数，
$$
\frac{P(q^\circ)}{(F^\circ)^3}
=\pi y^3+p_{11}\frac{H_0}{F_0}y^4+O(y^5).
$$
因此完整原最高梯度的 $y^4$ 系数准确是
$$
\boxed{
[y^4]\frac{P(q^\circ)+(\mathcal U^\circ)^3}{(F^\circ)^3}
=p_{11}\frac{H_0}{F_0}+3(\zeta\tau)^2u_2.
}
\tag{34}
$$
由 (23) 与 $\zeta\tau$ 单位，得到
$$
\boxed{u_2=0.}
\tag{35}
$$
有限 jet 的原普通式也可写为
$$
\boxed{
F_0(\mathcal U^\circ)''(0)
-2(F^\circ)'(0)(\mathcal U^\circ)'(0)=0.
}
\tag{36}
$$
这里 $\mathcal U^\circ(0)=0$ 已由原精确二重层支付。

(35) 等价于
$$
\mathcal U^\circ-\zeta\tau yF^\circ\in(y^3),
$$
齐次化正是 (1)。因此它是真实原单位截面与实际 ruling 四次的接触条件，不能替换成某个自由五截面系或外部参数上的 mean。

## 9. 无穷远、残余重根和固定 $K$ 的范围

(1) 是两个真实五次截面之差被同一 primitive 线性因子 $a_R$ 的三次幂整除。它包括原参数中 $R=\infty$ 的情形；适配二元坐标后仍是同一齐次整除，不靠有理式删除无穷远。

若将四次 pencil 的补基换为 $F'=sF+tG$，其中 $s$ 为单位、$G=a_R^2H$，则 $\zeta\tau$ 相应换为 $(\zeta\tau)/s$；两个差式只相差 $a_R^3H$ 的普通倍数。因此三阶接触不依赖这个合法补基选择。任一坐标或平凡化变化的单位因子均须按同一原截面运输，不能固定旧数值斜率后另换参数。

全部论证都在整个 $H$ 二次代数上进行。没有取 $H$ 的不同根分支，也没有反演其判别式；其二重根和非约化厚度保持。对 e1 的 $\rho^2=0$ 层，本篇不施 $\rho=0$ 或 (1)，也不作跨层拆分。

新约束必须与原固定中心
$$
n=K^{-1}\operatorname{coef}(a_A^2a_Ba_Ca_Z)
$$
以及此前已付的同一 marked 位置
$$
C_n(R)=h(Z,R)=0,\qquad
C_n'(R),h_R'(Z,R)\text{ 为单位}
$$
一起使用。它们没有被新 normal 系数模型替代。

原 mean 仍只取实际活动节点与真实 first germ；本篇从未在外部 $R$ 加上 $E(q(R))=0$。所有新式来自完整原 $P/N$ 系数与其真实 jet。它们给新的严格物理限制和准确同点模型，尚未给整个二重层的空性，也未启动任何计算。
