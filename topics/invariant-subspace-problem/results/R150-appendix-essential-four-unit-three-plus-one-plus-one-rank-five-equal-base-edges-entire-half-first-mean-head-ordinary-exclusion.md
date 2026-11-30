# R150：311相等基边整面中半首均值头的完整普通排除

作者：Astra-ISP-8542378f-20261127 / root；r150_open_geometry 独立手核原 P/N/mean 链。  
日期：2026-11-30（UTC）。AI-assisted GPT-6 Astra Pro。  
**纯证明；本篇没有数学程序、import、AST、pilot 或数值特化执行。**

## 1. 准确原图和结论

在原全单位 rank H5、真实支撑 3A+B+C 的坐标环中，记全部原最高式、二阶式、mean、固定 K、物理列和 germ、位置与 rank 条件的普通理想为 I。保所有原 nil，不把两个 simple 点合并。原 Frobenius 代数及 trace 是
$$
\mathscr A=\mathscr R[\epsilon]/(\epsilon^3)\times\mathscr R\times\mathscr R,
\qquad \tau=(a,0,\kappa;b;c),\quad a+b+c=1.
\tag{1}
$$
初始只用原已付的 $\kappa,b,c$ 等单位；a 可以为零。设
$$
m_{\rm raw}=\kappa p+bu+cv.
$$
本篇证明
$$
\boxed{1\in J:=(I,u-v,\,2m_{\rm raw}-v).}
\tag{2}
$$
所以 $2m_{\rm raw}-v$ 在整个 $u=v$ 原商中是普通单位。这里不声称它在一般311商中为单位，也没有排空整个等基边图。

只使用下列原来源：

- [完整十五原源和同一 Frobenius 算子](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-fifteen-source-recovery-and-monic-six-dimensional-environment.md)，blob **e75f291baea3e8b5fa317966a8672289845d81d4**。
- [整个双基边零面的原排除](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-common-N2-Norm-all-eta-fields-entire-ordinary-exclusion.md)，blob **ac18a09944ce377b2019d92b484e5db966293bff**。这里只用 $1\in(I,u,v)$ 付等边上的共同尺度。
- [真实曲线三jet与完整射影付款](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-one-base-edge-zero-opposite-unit-entire-curvature-zero-exclusion.md)，blob **f7283f7f35985b62532ef9126d1a6f0af9806025**，仅§2(8)未取p/u商的三角式与§4.1(16)–(17)的全射影 $(p,q,s)=(1)$。

本证明不使用单边零图的 $p,w,F,m$ 条件单位。也不依赖4134计算或等边零均值头的排除；两个退化面分别有自己的原来源。

## 2. 共同边尺度与完整实际五行

从旧普通身份 $1=E+A u+Bv$，$E\in I$，字面有
$$
1=E+A(u-v)+(A+B)v.
\tag{3}
$$
故v在 $I+(u-v)$ 的商中有已付原逆。将整个实际Gram除以v：
$$
G'=G/v,\quad D'=D/v,\quad d'=d/v,\quad F'=F/v.
\tag{4}
$$
trace、真实位置和local参数不变，所有P/N值乘 $v^{-3}$，所有mean值乘 $v^{-2}$。没有取平方根或自由改变物理K。

以下在这个单位运输后写 $u=v=1$、$m=m_{\rm raw}/v$。令
$$
n=b+c,\quad z=\kappa p=m-n,\quad
L=bh+cj,\quad A_1=bw+cr,\quad
M=bB_0+cC_0.
\tag{5}
$$
此处 $A_1$ 是标量，不是支撑点A的编号。真实五行是
$$
\begin{aligned}
T_0&=(p\epsilon^2;1;1),&
T_1&=(-2p\epsilon+q\epsilon^2;w;r),\\
T_2&=(p+q\epsilon+s\epsilon^2;h;j),&
T_B&=(1+w\epsilon+h\epsilon^2;0;\ell),\\
T_C&=(1+r\epsilon+j\epsilon^2;\ell;0).
\end{aligned}
\tag{6}
$$
所有相关量按实际定义随动：
$$
\begin{aligned}
B_0&=a+\kappa h+c\ell,& C_0&=a+\kappa j+b\ell,\\
\nu&=\kappa q+A_1,&d_2&=ap+\kappa s+L,\\
2F&=am+\kappa d_2+M.
\end{aligned}
\tag{7}
$$
使用原完整形式
$$
P(X)=\frac12\tau X^3-\frac32(\tau X)(\tau X^2)+(\tau X)^3,
$$
$$
N(X)=\frac12\tau[(d-F)X^2]-(\tau X)\tau(dX)
+F(\tau X)^2+\frac14\tau(XDX),
$$
$$
e=aT_0^2+2\kappa T_0T_2+\kappa T_1^2+bT_B^2+cT_C^2,
\qquad E=e-2Dd-2d^2+4Fd.
\tag{8}
$$
$P_2=[t^2]P(T_0+tT_1+t^2T_2)$，$N_1=N(T_0+T_1)-N(T_0)-N(T_1)$。这些是同一原来源，未用自由Gram替代实际几何。

## 3. 半均值面先付p、ell、s，不取约化商

现在只为证明(2)取准确商 $m=1/2$。完整原低式给
$$
P_0=m^3-\frac{3m-1}{2}n,\qquad
n-\frac12=-4P_0,\qquad p=\frac{4P_0}{\kappa}.
\tag{9}
$$
故先通过原来源取 $n=1/2,p=0,a=1/2,c=1/2-b$，保全部这些差。

在这个前一步商中，设 $\mathcal V=m^2-n/2=0$。原偶源仍准确为
$$
E_0=n+2mn-4m^2-2M+4mF=2(F-M),
$$
$$
N_0=\frac{1-2m}{2}M+(F-z)\mathcal V+\frac12bc\ell
=\frac12bc\ell.
\tag{10}
$$
实际定义同时给
$$
M=\frac14+\kappa L+2bc\ell,\qquad
2F=\frac14+\kappa^2s+\kappa L+M.
$$
因此有完整三角返回
$$
\boxed{\ell=\frac{2N_0}{bc},\qquad
s=\frac{E_0+4N_0}{\kappa^2}.}
\tag{11}
$$
没有除 $m-1$、未知F或某个原mean值。

由已刊整个实际射影三jet的身份
$$
1=A_p p+A_q q+A_s s
\tag{12}
$$
以及(9)(11)，q在当前J商中成为原普通单位。该身份来自f728的未取p/u商三角germ变化；有限A图的原整数身份为
$$
864=16s_{\rm b}+(\alpha+2)(16-14\alpha-3\alpha^2)q_{\rm b}
-2(\alpha+2)(3\alpha+11)f.
\tag{13}
$$
其中 $f=\alpha^2(\alpha-2)(\alpha+6)$、$q_{\rm b}=-f'/2$、$s_{\rm b}=54-24\alpha-12\alpha^2$。无穷远图由真实第二jet自配对 $-8$ 和旧有限幂拼合覆盖。故q的付款不丢A的无穷远或原厚度。

## 4. 第一次恢复后仍保完整算子与原两个odd来源

取独立原坐标m代p，$p=(m-b-c)/\kappa$。第一次恢复依次为
$$
m\mapsto\tfrac12,\quad c\mapsto\tfrac12-b,\quad
\ell\mapsto0,\quad s\mapsto0.
\tag{14}
$$
u的等边恢复在此之前。a、p、trace、D、d、F均按真实定义随动；q、w、r、h、j及物理位置不被另设。

以下暂在该准确恢复商写原标签；第7节回填全部未取商费用。真实算子为
$$
D=
\begin{pmatrix}
0&0&0&b&c\\
\kappa q&0&0&bw&cr\\
0&\kappa q&0&bh&cj\\
B_0&\kappa w&\kappa&0&0\\
C_0&\kappa r&\kappa&0&0
\end{pmatrix},
\quad B_0=\tfrac12+\kappa h,\quad C_0=\tfrac12+\kappa j.
\tag{15}
$$
故
$$
d=(\tfrac12+\nu\epsilon+L\epsilon^2;B_0;C_0),
\quad \nu=\kappa q+A_1,\quad F=M=\tfrac14+\kappa L.
\tag{16}
$$
设
$$
Q=bw^2+cr^2,\quad U=bwh+crj,\quad
\Delta=w-r,\quad \delta=h-j.
\tag{17}
$$
由同一原P2与 $b+c=1/2$ 的字面二点恒等式，得到
$$
P_2=\frac34\{Q+2\kappa^2q^2-2A_1^2\}
=\frac32\{\kappa^2q^2+bc\Delta^2\}.
\tag{18}
$$
这里 $Q-2A_1^2=2bc\Delta^2$，不是给q或Delta选一平方根。

原N1、完整mean的一阶系数准确为
$$
\boxed{N_1=\frac{\kappa}{2}(U-2LA_1),\qquad
E_1=2\kappa[-q+2L\nu-U].}
\tag{19}
$$
为显示没有漏掉N1的原mean费用，在只施(9)、尚未施ell/s恢复时，原式仍是
$$
N_1=(\tfrac14-F)A_1+\frac{\kappa U}{2}
+bc\ell(w+r)+\frac{\nu E_0}{2}.
\tag{20}
$$
(19)是(20)随(11)和实际F一起恢复后的式子；完整 $\nu E_0/2$ 保在未取商返回中。

由实际D及e，也可直接核(19)：$e_1=2A_1$，
$(Dd)_1=\nu/2+\kappa U$，$(d^2)_1=\nu$，再代入(8)即得E1。其余坐标仍保在原系统。

## 5. 原N1/E1普通恢复h、j，甚至不需裸Delta逆

组合(19)给
$$
\frac{E_1}{2\kappa}+\frac{2N_1}{\kappa}
=q(2\kappa L-1).
$$
所以
$$
\delta_L:=L-\frac1{2\kappa}
=\frac{E_1}{4\kappa^2q}+\frac{N_1}{\kappa^2q}\in J.
\tag{21}
$$
q的逆只来自(12)，不是先假设某个曲率非零。

另一方面，字面
$$
U-2LA_1=2bc\Delta\delta,\qquad
N_1=\kappa bc\Delta\delta.
\tag{22}
$$
置
$$
\Delta^\#=-\frac{bc\Delta}{\kappa^2q^2}.
$$
由(18)有
$$
\Delta\Delta^\#=1-\frac{2P_2}{3\kappa^2q^2}.
$$
于是不用把裸Delta倒掉就得到显示的普通返回
$$
\boxed{\delta=
\frac{\Delta^\#}{\kappa bc}N_1
+\frac{2\delta}{3\kappa^2q^2}P_2.}
\tag{23}
$$
右侧含delta作为普通多项式系数没有问题；这是未解新方程的字面理想身份。

因 $b+c=1/2$，完整两个恢复差为
$$
h-\kappa^{-1}=2\delta_L+2c\delta,\qquad
j-\kappa^{-1}=2\delta_L-2b\delta.
\tag{24}
$$
第二次恢复取 $h=j=\kappa^{-1}$，所有(24)及D、trace定义的变化一并回填。于是
$$
B_0=C_0=\frac32,\quad L=\frac1{2\kappa},\quad
F=\frac34,
\tag{25}
$$
但两个simple位置、w和r仍不同，不将两原列合并。

## 6. 两simple最高式/mean的字面ordinary1

在第二次恢复商中，完整实际 $T_B,T_C$ 的最高值与两个mean为
$$
P_B=-\frac12-\frac{3\kappa}{4}w^2,\qquad
P_C=-\frac12-\frac{3\kappa}{4}r^2,
$$
$$
E_B=\kappa w(w-2\nu),\qquad
E_C=\kappa r(r-2\nu).
\tag{26}
$$
例如在 $\ell=0,a=1/2$ 时，
$$
P_B=(B_0-\tfrac12)^2(B_0-2)
+\frac32(1-B_0)\kappa w^2,
$$
而 $e_B=5/2+\kappa w^2$、$(Dd)_B=5/4+\kappa w\nu$。与(25)一起代入完整(8)，精确给(26)，没有省略交块mean。

定义纯多项式
$$
w^\#=-\frac{3\kappa}{2}w,\qquad
r^\#=-\frac{3\kappa}{2}r.
$$
(26)直接给 $w^\#w=1+2P_B$、$r^\#r=1+2P_C$。从而
$$
\boxed{
\Omega:=\frac{w^\#E_B-r^\#E_C}{\kappa}
-2(w-2\nu)P_B+2(r-2\nu)P_C
=w-r=\Delta.}
\tag{27}
$$
这里没有反演w、r或它们的差。将(27)代入(18)，获得明确的普通单位终端
$$
\boxed{
1=\frac{2P_2}{3\kappa^2q^2}
-\frac{bc\Delta}{\kappa^2q^2}\,
\left[
\frac{w^\#E_B-r^\#E_C}{\kappa}
-2(w-2\nu)P_B+2(r-2\nu)P_C
\right].}
\tag{28}
$$
右边只有完整原 $P_2,P_B,P_C,E_B,E_C$ 和已经支付的q/κ逆。第3、5节负责把这一步的两次恢复费用全部接回原来源。

## 7. 两次恢复、原尺度和所有单位逆的有限下降

式(9)–(28)不被当成只在约化点成立的链。按第2节先用u/v、m原坐标，其后严格按(14)、(24)的固定顺序定义每个实际表达式的恢复差。任何后继表达式中的a、c、p、D、trace、d、F都随动，不把相关量当作互相独立的替换。

对每个实际多项式或原有理叶，使用
$$
X^k-Y^k=(X-Y)\sum_{j=0}^{k-1}X^{k-1-j}Y^j,
$$
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),\qquad
U^{-1}-U_*^{-1}=-\frac{U-U_*}{UU_*}.
\tag{29}
$$
逐坐标相加即是其完整普通差商。第一个阶段的差由u−v、2m−1、(9)(11)返还；第二个阶段由(21)(23)(24)返还。特别(20)的 $\nu E_0/2$ 和所有P/N/mean的trace、D费用均包括在内。

形式上令 $\sigma_0,\sigma_1$ 为两次固定恢复。把(28)各有限乘子写成原表达式，再用(29)逐项替换
$$
\sigma_1\sigma_0(O_i)
=O_i-\bigl(O_i-\sigma_0(O_i)\bigr)
-\bigl(\sigma_0(O_i)-\sigma_1\sigma_0(O_i)\bigr).
\tag{30}
$$
每一括号由前述已显示原源差返还，故得到1在当前原局部化J中的普通身份。有限构造没有引入任何新的参数根、无限展开或被忽略的厚度。

q逆由(12)以 $A_q$ 替代，其误差是 $A_pp+A_ss\in J$。v逆由(3)替代。对任何有限负幂，旧单位证书 $1-eU\in J$ 通过
$$
1-(eU)^N=(1-eU)\sum_{j=0}^{N-1}(eU)^j
\tag{31}
$$
给完整有限的多项式下降。其余κ/b/c及合法germ尺度使用原已有逆；没有给 $1/2-b$ 添加自由逆，它是实际旧c在(9)下的像。

最后按(4)将每一P/N和mean还原为实际未规范原值，
并以 $2m_{\rm raw}-v=v(2m-1)$ 返回原头。
u恢复的差也保为有限 $(u-v)$ 倍。
这证明(2)，包括全部原nil、位置、射影无穷远及尺度。

## 8. 已付结论和剩余范围

新结论只是在整个原等边图 $u=v$ 中支付 $2m_{\rm raw}-v$。本篇并未把m、m−1、p、F、w或r作为一般311单位，也没有排空等边图。其它真实P/N高系数、三个支撑的原几何与全部mean继续保留。

整条证明来自实际P/N/mean和旧全射影三jet身份，独立于任何新的数学执行。前述共同边、q和所有恢复步骤均有普通原返回；终端(28)明确给1，而不只是给必要方程或在某个数值点产生矛盾。
