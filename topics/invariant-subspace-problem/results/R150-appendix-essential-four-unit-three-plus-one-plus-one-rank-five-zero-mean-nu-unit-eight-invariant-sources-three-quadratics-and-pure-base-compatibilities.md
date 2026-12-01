# R150：一般311零首均值面在整nu单位后之真实交换不变量、三二次与全部八源纯基呈示

日期：2026-12-01（UTC）。会话 Astra-ISP-8542378f-20261127。  
作者：stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。

本篇为完整原恒等式纯证明。数学程序、import、AST、pilot、因式、resultant求值及FIRST调用均为0。有限行列式、首一余商及其伴随均按字面定义；模7仅作非恒零证明，不选原物理根。

## 1. 当前原范围与确切新增内容

令 $I$ 为 essential-four、rank $H_5$、实际支撑 $3A+B+C$ 的完整普通理想，置
$$
J_m=I+(m_{\rm raw}).
\tag{1}
$$
固定 $K$、真实germ、全部位置及尺度、原P/N的全部高系数、mean与rank条件全部保留。

本篇接以下已经完成的原来源：

- 完整十五源：**e75f291baea3e8b5fa317966a8672289845d81d4**。
- 一般不等两基边真实恢复：**1a017ad5a62b261bcbdd01492a5f1ed74cc11035**。
- 整 $m_{\rm raw}=0$ 五低源、真P2一次F与首一nu三次：**994263f4d08b47b2a48acc3e1e13472f66a1d5e1**，第4178条。
- 三个实际even源的必要曲线 $\mathcal R_{18}(t,c)$：**445b7c41bb3f334603234c3c7ffae0ff5ffd5885**，第4182条。
- 真P5/N5与六列dual给出的整 $X=\kappa\nu^2=0$ 普通排除：第4205条，canonical **d18597051163b6ccac46a8f1b12420d97c91a225**，actual main **2d176c2068d69f078a900a73c3a483a8ec4cddbf**。

第4205条准确给
$$
1=A_\nu+\nu_{\rm raw}^{\,2}B_\nu,\qquad A_\nu\in J_m.
\tag{2}
$$
所以 $\nu_{\rm raw}$ 在整个 $J_m$ 商中有普通逆 $\nu_{\rm raw}B_\nu$。
这里只使用这一新付款；不把先前 $X=0$ 内的 $k_B,\ell,E$、Gram头或 $t^2+t+1$ 移到整个 $J_m$。

新增内容是：

1. 同一原图的真实B/C交换下，构造纯基坐标 $(R,x,Y)$，并完整一次恢复 $f=F(t+1)/t$ 与 $D=\kappa\nu^2/t$。
2. 由两个实际mean组合及完整N2得到三条真实 $Y$ 二次式；只乘 $x,e,e$ 就清全部参数分母。
3. 三系数行列式是非零的纯基必要多项式，且有伴随回原源；不倒该行列式。
4. 将全部八个真实余源保成同一纯基环中的八式，并保忠实两次二次扩张、所有nil与原尺度。
5. 旧4182曲线及其真实交换像，给同一纯基中的两条完整普通必要条件；不假定它们与新行列式独立。

本篇不称这些必要条件有限、约化或为空；没有新FIRST。

## 2. 原五行、算子及完整十五标签

只把同一Gram整体除已付 $u$，写 $u=1,v=t$，原trace不变：
$$
\mathcal A=\mathscr R[\epsilon]/(\epsilon^3)\times\mathscr R\times\mathscr R,
\qquad \tau=(a,0,\kappa;b;c),\quad a+b+c=1.
$$
原五行是
$$
\begin{aligned}
T_0&=(p\epsilon^2;1;t),&
T_1&=(-2p\epsilon+q\epsilon^2;w;r),\\
T_2&=(p+q\epsilon+s_A\epsilon^2;H_B/\kappa;H_C/\kappa),\\
T_B&=(1+w\epsilon+(H_B/\kappa)\epsilon^2;0;\ell),&
T_C&=(t+r\epsilon+(H_C/\kappa)\epsilon^2;\ell;0).
\end{aligned}
\tag{3}
$$
$T_1$ 的曲率项 $-2p\epsilon$ 始终保留。
算子、向量与真实F为
$$
\mathsf DZ=(aZ_0+\kappa Z_2)T_0+\kappa Z_1T_1+\kappa Z_0T_2
+bZ_BT_B+cZ_CT_C,\quad d_{\rm vec}=\mathsf D1,\quad F=\tau d_{\rm vec}/2.
\tag{4}
$$
原形式
$$
P(Z)=\frac12\tau Z^3-\frac32(\tau Z)\tau Z^2+(\tau Z)^3,
$$
$$
N(Z)=\frac12\tau((d_{\rm vec}-F)Z^2)-(\tau Z)\tau(d_{\rm vec}Z)
+F(\tau Z)^2+\frac14\tau(Z\mathsf DZ),
$$
$$
E=aT_0^2+2\kappa T_0T_2+\kappa T_1^2+bT_B^2+cT_C^2
-2\mathsf Dd_{\rm vec}-2d_{\rm vec}^{\,2}+4Fd_{\rm vec}
\tag{5}
$$
不随短记而自由化。

十五标签固定为
$$
[P_0,P_1,P_2,P_B,P_C,N_0,N_1,N_2,N_B,N_C,E_0,E_1,E_2,E_B,E_C].
\tag{6}
$$
在 $m=0$ 中，未恢复坐标反向定义为
$$
\begin{gathered}
a=1-b-c,\quad p=-(b+ct)/\kappa,\quad q=(\nu-bw-cr)/\kappa,\\
H_B=B-a-c\ell,\quad H_C=C-at-b\ell,\quad M=bB+cC,\quad M_2=2F-M,\\
s_A=(M_2-a\kappa p-bH_B-cH_C)/\kappa^2,\qquad
d_{\rm vec}=(\nu\epsilon+(M_2/\kappa)\epsilon^2;B;C).
\end{gathered}
\tag{7}
$$
每次替换都同时重建(3)–(7)。

## 3. 五个已成恢复与nu逆的原费用

沿4178准确恢复顺序
$$
b\longmapsto-ct^3,\quad
C\longmapsto t^2B-\frac{t(t-1)}2,\quad
\ell\longmapsto\frac{t-1}{ct^2}\left(F-z+tB-\frac t2\right),
$$
$$
r\longmapsto tw-(t-1)\nu,\qquad
w\longmapsto\omega\nu,\qquad
\omega=\frac{2F+3z/2+2VB}{V}
\tag{8}
$$
保以下实际当前源的差：
$$
\begin{gathered}
\varepsilon_b=b+ct^3=2P_0,\\
C-C_*=\frac{(1-2B)\varepsilon_b-E_0}{2ct},\qquad
\ell-\ell_*=-\frac{2N_0}{c^2t^4},\\
\varepsilon_P=r-tw+(t-1)\nu=\frac{2P_1}{3ct^2},\\
w-\omega\nu=-\frac{E_1}{2V}+\frac{c(t-C)}V\varepsilon_P.
\end{gathered}
\tag{9}
$$
后几行取各自前置恢复后的当前源，不能与未恢复原值混同；第12节给完整有限运输。

在该准确像中
$$
s=t-1,\quad h=t+1,\quad z=ctsh,\quad V=ct^2s/2,
$$
$$
\rho=t\omega-s,\quad q_0=1-b\omega-c\rho,\qquad
w=\omega\nu,\quad r=\rho\nu,\quad q=q_0\nu/\kappa.
\tag{10}
$$
$\kappa,t,c,s,h,z,V$ 都由旧证普通付款。
(2)的 $\nu_{\rm raw}$ 逆经 $u$ 缩放及(9)有限运输给此处 $\nu$ 逆。
因此此处使用 $\nu^{-1}$ 不删除任何未证明排除的零纤维。

## 4. 真实交换与不变量坐标

定义
$$
\boxed{
R=t+t^{-1},\quad x=cts=z/h,\quad
e=R+2=h^2/t,\quad d=R-2=s^2/t,\quad Y=h(2B-1),}
\tag{11}
$$
$$
\boxed{
f=Fh/t,\quad L=\ell h/t,\quad D=\kappa\nu^2/t,\quad
j=t(\omega-1)/h.}
\tag{12}
$$
$x,d,e$ 为旧单位；$D$ 由(2)也是本整面单位。
$R+1,x+2,1-4x,5-2x,F,\ell$ 及所有新系数头均不付款。

反向为
$$
\begin{gathered}
t^2-Rt+1=0,\quad c=\frac{x}{ts},\quad b=-\frac{xt^2}{s},
\quad a=1+x(R+1),\quad bc=-x^2/d,\\
B=\frac{1+Y/h}{2},\quad C=\frac t2(1+tY/h),\quad
z=xh,\quad V=xt/2,\\
F=tf/h,\quad \ell=tL/h,\quad
\omega=1+hj/t,\quad \rho=t\omega-s.
\end{gathered}
\tag{13}
$$

这里的交换是实际 $B,C$ 位置、权及列交换，随后将同一Gram除旧 $t$：
$$
t\mapsto t^{-1},\quad b\leftrightarrow c,\quad
B\mapsto C/t,\quad C\mapsto B/t,\quad
F\mapsto F/t,\quad \ell\mapsto\ell/t,\quad \nu\mapsto\nu/t.
\tag{14}
$$
$\kappa$ 与原trace的A部分不变，$\omega\mapsto\rho$。
逐式代入(11)(12)，$R,x,Y,f,L,D,j$ 全不变。
原P/N各乘 $t^{-3}$，mean乘 $t^{-2}$。
没有另选物理K、germ或平方根。

## 5. 真N1及P2的一次恢复与完整差

记
$$
\begin{aligned}
f_*&=\frac{(1-4x)Y+2-2x(7R+15)}{18},\\
f_{\flat}&=x(R-\tfrac12)-\frac{(R+1+x)Y}{2e},\\
D_*&=f_{\flat}-f_*\\
&=\frac{e\{x(32R+21)-2\}
-\{10R+11+x(1-4R)\}Y}{18e}.
\end{aligned}
\tag{15}
$$
这些就是4178/4182的 $hF^\sharp/t,hF^\flat/t$ 及其差；
逐项改写，没有新的选择。

完整当前原来源为
$$
\boxed{N_1=\frac{9xt}{2}\nu(f-f_*),\qquad
\kappa P_2=\frac{3zt}{2}(D+f-f_{\flat}).}
\tag{16}
$$
故明确
$$
\delta_f=f-f_*=\frac{2N_1}{9xt\nu},\qquad
\varepsilon_D=D+f-f_{\flat}=\frac{2\kappa P_2}{3zt},
\quad D-D_*=\varepsilon_D-\delta_f.
\tag{17}
$$
反向(16)给全部原乘子，两向普通成立。

令
$$
W=(5-2x)Y+1-x(16R+33).
$$
从(8)(11)(12)字面得到
$$
L=\frac d x(f+Y/2-xe),\qquad j=3+\frac{Y+4f/x}{e},
$$
$$
\boxed{L_*=\frac{dW}{9x},\qquad
j_*=\frac{(x+2)Y+4-x(R+6)}{9xe},}
\tag{18}
$$
$$
L-L_*=\frac d x\delta_f,\qquad
j-j_*=\frac4{xe}\delta_f.
\tag{19}
$$
所有差都保原N1/P2，不能把恢复值先当自由定义后漏费用。
本篇以下“星值”表示同一次 $(f,D)\mapsto(f_*,D_*)$ 及(19)的完整随动像。

## 6. 两个真实mean二次

置
$$
E_+=E_B+E_C/t^2,\qquad
E_-=\frac{2h}{s}(E_C/t^2-E_B).
\tag{20}
$$
由完整原(5)，在五步像中逐项得到
$$
E_+=A_++DB_+,
$$
$$
\begin{aligned}
A_+={}&-1-2f-x(3R+4+Y)+2xL\\
&+\frac{4fY-RY^2/2-xL^2-xLY}{e},\\
B_+={}&2ej^2-R,
\end{aligned}
\tag{21}
$$
$$
E_-=-Y^2+4f+2x(e+Y)
+\frac{2xL}{d}(2R+2+Y-L)+2eD.
\tag{22}
$$
其中 $D$ 头 $2e$ 不是从某个特化点猜得。

定义
$$
Q_1=-Y^2-2Rf+(x-R-1)Y+xe(2R+1)
+\frac{2xL}{d}(2R+2+Y-L).
$$
则完整原费用是
$$
\boxed{E_-=Q_1+2e\varepsilon_D,\qquad Q_1^*=Q_1(f_*,L_*).}
\tag{23}
$$
所以 $Q_1^*$ 对Y至多二次。

第二个真实mean组合取
$$
E_\sharp=\frac{\kappa E_2+(b/t)E_B+ctE_C}{t}.
\tag{24}
$$
未删原E0时字面
$$
E_\sharp=\frac{\tau E}{t}+xE_+-\frac a t E_0,\qquad
\tau E=aE_0+\kappa E_2+bE_B+cE_C.
\tag{25}
$$
这保完整weighted mean，不把实际Gram自由化。

五步像内 $E_0=0$，全展开给
$$
E_\sharp=A_2+DB_2,
$$
$$
\begin{aligned}
A_2={}&x^2(5e-Y)+\frac{2x^2RL}{d}
-\frac{x^2RL^2}{de}-\frac{xY^2}{2}-2xf\\
&+\frac{8f^2+4xfY-x^2LY}{e},\\
B_2={}&-4-x(3R+2)-4xej\\
={}&-4-x(15R+26+4Y)-16f.
\end{aligned}
\tag{26}
$$
可直接以实际迹核查：
$$
\frac{\tau E}{t}
=x^2(8R+14)+\frac{4x^2L}{d}
-\frac{2x^2L^2}{de}+x-\frac{xY^2}{e}
+\frac{8f^2}{e}+2D(W_2-2),
$$
$$
W_2=b\omega^2+c\rho^2=x-xe(j+1)^2.
\tag{27}
$$
(27)来自 $\operatorname{tr}\mathsf D^2-4\tau d_{\rm vec}^2+8F^2$ 的全部项。

定义
$$
\boxed{Q_2^*=A_2^*+D_*B_2^*.}
\tag{28}
$$
它对Y至多二次；(17)(19)(24)给准确普通来源。

## 7. 完整N2与第三条真二次

从原 $B_N(T_0,T_2)+N(T_1)$，不省任一个交项，置
$$
X_1=b\omega+ct\rho,\quad
J_1=bB\omega+cC\rho,\quad J_2=bB\omega^2+cC\rho^2.
$$
完整4178原表是
$$
\kappa N_2=A_{N2}+tD B_{N2},
$$
$$
\begin{aligned}
A_{N2}={}&-(3F+2z)z^2+b(B-F)H_B+ct(C-F)H_C
+VM_2+K_{02}/2,\\
K_{02}={}&-2V(az+\kappa^2s_A)+z^3
+2z(bH_B+ctH_C)+bc\ell(tH_B+H_C),\\
B_{N2}={}&J_2/2-(F/2+z)W_2+(F+2z)-J_1
+q_0X_1+bc\ell\omega\rho/2.
\end{aligned}
\tag{29}
$$
$q_0X_1$ 是两个原 $q_0X_1/2$ 的和。

先定义两个完整实际偶量
$$
H_\Sigma=H_B+H_C/t=-1-2x(R+1)+Y/2+xL,
$$
$$
H_\Delta=Y/2+xRL/d,\qquad
H_C/t-H_B=(s/h)H_\Delta.
\tag{30}
$$
则
$$
\begin{aligned}
A_N:=hA_{N2}/t^2
={}&-3x^2ef-\frac32x^3e^2
+\frac x4\{YH_\Sigma+(Y+2)H_\Delta\}\\
&-\frac{xf}{2}(H_\Delta-H_\Sigma)
+\frac{x^2}{4}\{(3R+4)H_\Delta-3eH_\Sigma\}
-\frac{x^2L H_\Sigma}{2d}.
\end{aligned}
\tag{31}
$$

下面保N1费用而不是先取其零商。令
$$
\Pi=N_1/\nu=\frac{9xt}{2}(f-f_*).
$$
直接从(29)全收项给
$$
B_{N2}=-Vz\omega^2+V(x-1)\omega+C_0+\Pi\omega,
$$
$$
C_0=cs\{hC/2-sF/2-sz\}+F+2z-x(1+cs).
\tag{32}
$$
再作(11)(12)的有限改写，得到
$$
\frac h tB_{N2}=B_{\rm pure}+\Pi(h\omega/t-1),
$$
$$
\begin{aligned}
B_{\rm pure}={}&-\frac12x^2e^2j^2-\frac12xe(x+1)j\\
&+f\{1+x(R-1)/2\}+xY/4+x(5R+12)/4-x^2/2.
\end{aligned}
\tag{33}
$$
其中非不变量余项的真实收项是
$$
\frac x4\{(1-4x)Y-18f+2-2x(7R+15)\}=-\Pi/t.
\tag{34}
$$
这明确保留了N1，不由特化后相等猜一般表达式。

现在取真正原组合
$$
\boxed{
\mathcal N_\sharp=
\frac{h\kappa N_2}{t^2}
-\frac{\kappa\nu}{t}(h\omega/t-1)N_1
+\frac{x^2e}{4}E_+.}
\tag{35}
$$
这里 $D\Pi=\kappa\nu N_1/t$，所以消去该项本身甚至不需 $\nu^{-1}$。
(21)(29)–(33)给字面
$$
\mathcal N_\sharp=A_N+\frac{x^2e}{4}A_++D B_{\rm low},
$$
$$
\begin{aligned}
B_{\rm low}={}&-\frac12xe(x+1)j
+f\{1+x(R-1)/2\}+xY/4\\
&+x(5R+12)/4-x^2/2-x^2eR/4.
\end{aligned}
\tag{36}
$$
$Dj^2$ 精确抵消；没有反 $j$ 或该项最高头。
因此
$$
\boxed{Q_N^*=A_N^*+\frac{x^2e}{4}A_+^*+D_*B_{\rm low}^*}
\tag{37}
$$
对Y至多二次，且(35)保其实际N2、N1、两simple mean原标签。

## 8. 实际分母、固定三行与非恒零证据

所有星值分母只用非零有理常数与旧 $x,e$；
(18)的d因子消掉(23)(26)(31)中出现的 $L/d$。
更准确地，
$$
\boxed{xQ_1^*,\quad eQ_2^*,\quad eQ_N^*
\ \in\mathbb Q[R,x][Y],\qquad\deg_Y\le2.}
\tag{38}
$$
这不是未知Norm清分母。为直接核字面整除，置
$$
\mathfrak f=18f_*,\quad
D_{\rm num}=18eD_*,\quad
C_{\rm lin}=52+x(23R-6).
$$
则
$$
\begin{aligned}
81xQ_1^*={}&-81xY^2-9xR\mathfrak f
+81x(x-R-1)Y+81x^2e(2R+1)\\
&+18xW(2R+2+Y)-2dW^2,
\end{aligned}
\tag{39}
$$
$$
\begin{aligned}
162eQ_2^*={}&162ex^2(5e-Y)+36xReW-2RdW^2
-81xeY^2-18xe\mathfrak f\\
&+4\mathfrak f^2+36x\mathfrak f Y-18xdWY
-D_{\rm num}\{4(x+2)Y+C_{\rm lin}\}.
\end{aligned}
\tag{40}
$$
第三行直接用
$$
H_\Sigma^*=-1-2x(R+1)+Y/2+dW/9,\qquad
H_\Delta^*=Y/2+RW/9,
$$
$$
\begin{aligned}
36B_{\rm low}^*={}&
\{-2+(R-6)x+2(1-2R)x^2\}Y\\
&-4+x(21R+50)+x^2(-23R^2-32R+24).
\end{aligned}
\tag{41}
$$
可见 $A_N^*,B_{\rm low}^*$ 只余有理常数分母。
$A_+^*$ 的参数分母至多xe，但(37)前有 $x^2e/4$；
最后 $D_*$ 的唯一参数分母是e。因此 $648eQ_N^*$ 已为整系数多项式。
(39)–(41)无需反任何Y头。

按升幂 $(1,Y,Y^2)$ 取三行系数矩阵
$$
\mathsf M=
\operatorname{coef}_{0:2}
\begin{pmatrix}xQ_1^*\\ eQ_2^*\\ eQ_N^*\end{pmatrix},
\qquad \mathcal H(R,x)=\det\mathsf M.
\tag{42}
$$
若 $v_Y=(1,Y,Y^2)^t$，三源列等于 $\mathsf Mv_Y$；
故伴随第一行准确给
$$
\boxed{
\mathcal H=\sum_{i=1}^3\operatorname{adj}(\mathsf M)_{1i}\,C_i,
\quad(C_1,C_2,C_3)=(xQ_1^*,eQ_2^*,eQ_N^*).}
\tag{43}
$$
没有反 $\det\mathsf M$。

非恒零证据仅在定义环境取 $t=2,c=1$ 并模7。
此时
$$
R=6,\quad x=2,\quad e=1,\quad d=4,
$$
所有实际旧分母非零，且 $R+1=0$，说明本篇没有迁移X0中的该头付款。
原公式逐项给
$$
f_*=3,\quad L_*=j_*=Y+2,\quad D_*=1-Y,
\quad H_\Sigma^*=6Y+3,\quad H_\Delta^*=6.
$$

| 实际表达式 | 模7完整Y多项式 |
|---|---|
| $A_+^*$ | $2Y+5$ |
| $B_+^*$ | $2Y^2+Y+2$ |
| $A_2^*$ | $3Y^2+3$ |
| $B_2^*$ | $6Y+3$ |
| $A_N^*$ | $4Y+6$ |
| $B_{\rm pure}^*$ | $5Y^2+2$ |
| $B_{\rm low}^*$ | $Y+4$ |
| $Q_1^*$ | $6Y^2$ |
| $Q_2^*$ | $4Y^2+3Y+6$ |
| $Q_N^*$ | $6Y^2+3Y+1$ |

于是(42)为
$$
\begin{pmatrix}0&0&5\\6&3&4\\1&3&6\end{pmatrix},
\qquad \det=5\ne0\pmod7.
\tag{44}
$$
因此 $\mathcal H\not\equiv0$。
本表不是原物理解，也不说明其零面为空或与其它曲线相交有限。

## 9. 全八个实际余源均落同一纯基

(16)恢复N1/P2后，仍保八个实际来源：
$$
[Q_1^*,Q_2^*,Q_N^*,E_+^*,P_B^*,P_C^*,N_B^*,N_C^*].
\tag{45}
$$
四个simple PN不是只取某个头；它们由(3)–(7)的完整原P/N评估，
再施(8)、(15)–(19)得到。
等价地可用4178全(35)(36)，其中 $X=\kappa\nu^2=tD_*$，
$F=tf_*/h,\ell=tL_*/h,\omega=1+hj_*/t,\rho=t\omega-s$，
连所有 $\ell\omega\rho$、$q_0\omega$、$q_0\rho$ 项一并保留。

取实际四个组合
$$
\begin{aligned}
P_+&=P_B^*+P_C^*/t^3,&
P_-&=(h/s)(P_C^*/t^3-P_B^*),\\
N_+&=N_B^*+N_C^*/t^3,&
N_-&=(h/s)(N_C^*/t^3-N_B^*).
\end{aligned}
\tag{46}
$$
(14)使这些函数逐项不变。它们全为
$$
P_\pm,N_\pm\in\mathbb Q[R,x,Y,(xde)^{-1}],
\qquad \deg_Y\le4.
\tag{47}
$$
下面给(47)的完整有限含义，不借未知范数逆。

令 $q_t=t^2-Rt+1$。对每个实际表达式先用
$$
t^{-1}=R-t,\qquad
s^{-1}=s/(dt),\qquad h^{-1}=h/(et)
\tag{48}
$$
的准确 $q_t$ 费用，再按首一q_t作普通余除。
例如
$$
t^{-1}-(R-t)=q_t/t,\quad
s^{-1}-s/(dt)=-q_t/(dts),\quad
h^{-1}-h/(et)=-q_t/(eth).
\tag{49}
$$
故余式准确形为 $A(R,x,Y)+tB(R,x,Y)$，系数仅旧xde支持。
真实交换是 $t\mapsto R-t$；不变性与自由基 $1,t$ 迫 $B=0$。
也可正乘使用
$$
(2t-R)^2=de+4q_t
$$
及已付de得到同一普通消项；不反未知头。
(48)(49)及每步乘法差指定完整实际余商。

反向原源明确为
$$
P_B^*=(P_+-(s/h)P_-)/2,\quad
P_C^*=t^3(P_++(s/h)P_-)/2,
\tag{50}
$$
N两行同式。
mean反向为
$$
E_B=(E_+-(s/(2h))E_-)/2,\qquad
E_C=t^2(E_++(s/(2h))E_-)/2.
\tag{51}
$$
(24)的 $E_2$ 头为 $\kappa/t$，(35)的N2头为 $h\kappa/t^2$，
全是旧单位；(17)(19)保其它恢复费用。
所以在同一原单位环中，完整剩余八源与
$$
\boxed{Q_1^*,\ Q_2^*,\ Q_N^*,\ E_+^*,\ P_+,\ P_-,\ N_+,\ N_-}
\tag{52}
$$
双向普通等价。$E_+^*$ 对Y至多三次，四个PN至多四次。
任何原高系数、实际K与位置条件仍另行完整附加，不能把(52)当作已实现物理图。

## 10. 4182旧必要曲线的完整原桥与纯基两式

保旧字面 $\mathcal R_{18}(t,c)$，不重算其九列。
其来源定义如下：原4182在
$X=\kappa\nu^2$、$G=h(F^\flat-F^\sharp)$、$Q_X=X^2-GX$ 下，
从真实 $\mathcal E=E_C-t^2E_B$ 与 $\mathcal P=P_B$ 作完整余除
$$
\mathcal E=a_E+b_EX+Q_EQ_X,\qquad
\mathcal P=a_P+b_PX+Q_PQ_X.
$$
定义 $\mathcal N=a_E(a_E+Gb_E)$、$\mathcal C=a_Eb_P-a_Pb_E$。
完整普通恒等式是
$$
\begin{aligned}
\mathcal N={}&(a_E+Gb_E-b_EX)\mathcal E\\
&+\{b_E^2-(a_E+Gb_E-b_EX)Q_E\}Q_X,\\
\mathcal C={}&b_P\mathcal E-b_E\mathcal P
+(b_EQ_P-b_PQ_E)Q_X,
\end{aligned}
\tag{53}
$$
$$
Q_X=\kappa^2\nu
\left(\frac{2\nu P_2}{3z}-\frac{2hN_1}{9\kappa z}\right).
\tag{54}
$$
令旧支持 $S=ctsh$，
九列是 $S^{20}\mathcal N$ 的五倍和 $S^{24}\mathcal C$ 的四倍；
伴随给
$$
\mathcal R_{18}=A_9(Y_{\rm old})S^{20}\mathcal N
+B_9(Y_{\rm old})S^{24}\mathcal C.
\tag{55}
$$
这里 $Y_{\rm old}=B$；没有以本篇Y偷偷改旧矩阵。
4182已经证明 $\mathcal R_{18}\ne0$，且(53)–(55)含完整实际原标签。
本篇只作新坐标运输，不重做旧九列或任何旧执行。

令 $n_c=\deg_c\mathcal R_{18}$，定义真正多项式
$$
\mathcal W(t,x)=[t(t-1)]^{n_c}
\mathcal R_{18}\left(t,\frac{x}{t(t-1)}\right)\in\mathbb Q[t,x].
\tag{56}
$$
它非零，并在 $J_m$ 中有(53)–(55)的完整正乘来源。
按首一 $q_t$ 字面唯一除得
$$
\mathcal W(t,x)=A_{18}(R,x)+tB_{18}(R,x)+q_tQ_{18}(R,x,t).
\tag{57}
$$
该有限余商是定义，未计算大系数，也不反最高头。

对同一完整原图作(14)，以 $v$ 规范的4182证明给
$\mathcal W(t^{-1},x)\in J_m$；原P/N和mean的 $t^{-3},t^{-2}$ 全为旧单位。
其全部标签是(53)–(55)真实B/C交换像，特别PB变PC，不能只凭变量对称性省略这条来源。

因 $q_t(t^{-1})=q_t/t^2$，
$$
\begin{aligned}
\mathcal W(t,x)-\mathcal W(t^{-1},x)
={}&(t-t^{-1})B_{18}\\
&+q_t\{Q_{18}(t)-t^{-2}Q_{18}(t^{-1})\}.
\end{aligned}
\tag{58}
$$
$t-t^{-1}=sh/t$ 是旧单位。因此(58)、再(57)准确返回
$$
\boxed{A_{18}(R,x),\ B_{18}(R,x)\in J_m.}
\tag{59}
$$
(59)保两次t恢复和所有nil，不取一根。
至少一个多项式非零：若两者都零，(57)在 $R=t+t^{-1}$ 下使非零
$\mathcal W(t,x)$ 恒零，矛盾。

作为无需第二交换像的核对，令 $\bar P=A_{18}+(R-t)B_{18}$；
还存在字面普通范数桥
$$
A_{18}^2+RA_{18}B_{18}+B_{18}^2
=\bar P\,\mathcal W+
q_t\{B_{18}^2-\bar P Q_{18}\}.
\tag{60}
$$
它只正乘，不把范数当单位。
本篇不假定(59)中的两式或它们与 $\mathcal H$ 独立。

## 11. 完整二次扩张、交理想与准确边界

初始纯基为
$$
\mathscr B_0=\mathbb Q[R,x,Y,(xde)^{-1}].
$$
真实 $D$ 已付且 $D-D_*$ 的原差为(17)；
因 $18eD_*=D_{\rm num}$，按该差运输旧D逆，准确支付
$D_{\rm num}$，没有倒未知norm。
令 $\mathscr B=\mathscr B_0[D_{\rm num}^{-1}]$。

整个初始扩张是
$$
\boxed{
\mathscr E=\mathscr B[\kappa,\kappa^{-1},t,\nu]/
(t^2-Rt+1,\ \nu^2-tD_*/\kappa),}
\tag{61}
$$
对 $\mathscr B[\kappa^{\pm1}]$ 忠实自由四，基 $1,t,\nu,t\nu$。
两根和所有允许nil完整保留；$\nu$ 的逆由
$\nu\cdot\kappa/(tD_*)$ 给，恰接(2)(17)，不是选非零平方根。

(52)全部是纯基元素，故由唯一自由基直接有
$$
((52))\mathscr E\cap\mathscr B[\kappa^{\pm1}]
=((52))\mathscr B[\kappa^{\pm1}].
\tag{62}
$$
这只是选定十五源恢复后的交理想；完整物理高源、位置与germ继续附加。
纯基中同时保
$$
\mathcal H(R,x)=0,\qquad A_{18}(R,x)=B_{18}(R,x)=0
\tag{63}
$$
及全部八个实际源。
不从(63)的数量推有限性，不反其任何单头，也不称整个m0排空。

## 12. 未取恢复商的有限普通回填及原尺度

(9)、(17)、(19)给每一个实际坐标差。
对本篇(21)–(60)每个明确的多项式/有理表达式，逐运算用
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),
$$
$$
A^r-A_*^r=(A-A_*)\sum_{j=0}^{r-1}A^{r-1-j}A_*^j,\qquad
U^{-1}-U_*^{-1}=-(U-U_*)U^{-1}U_*^{-1}.
\tag{64}
$$
每个 $U,U_*$ 都是实际操作数，逆只来自列明旧支持与(2)的nu付款。
$\tau,\mathsf D,d_{\rm vec},F$ 全按(3)–(7)随动，不以旧D配新F。

若当前源列 $R^{(j)}=T_jR^{(0)}$、当前差 $\delta_j=d_jR^{(0)}$，
则由实际差商列 $Q_j$，
$$
R^{(j+1)}=(T_j-Q_jd_j)R^{(0)}.
\tag{65}
$$
这给(43)、(52)、(58)全部具体表达式的有限原十五标签。
(49)另保每个首一t余商；实际回代 $R=t+t^{-1}$ 时 $q_t=0$ 字面成立。
两nu平方关系的原差直接是(17)，不把自由扩张关系无来源加入原理想。

旧逆若是 $1-Ue_U=E_U$，准确运输为
$$
1-U_*e_U=E_U+(U-U_*)e_U,
$$
$$
1-UV e_Ue_V=(1-Ue_U)+Ue_U(1-Ve_V);
\tag{66}
$$
有限幂同用几何和。特别 $D_{\rm num}$ 的付款必须接(2)(17)，
不能仅因模型写了局部化就宣它是原单位。

最后回到未规范Gram：$t=v/u$、$\nu=\nu_{\rm raw}/u$，
P/N乘 $u^3$、mean乘 $u^2$，$\kappa$不变。
(14)的第二规范只乘旧v/u，不改实际K或trace。
本篇每一有理恒等正乘有限旧单位乘积、再代已有普通逆见证，
得到真正 $I+(m_{\rm raw})$ 内的普通表示。

由此得到完整新的必要环境：三条真二次及其非零纯基伴随关系、
全部八源的纯基双向呈示、4182两交换像的完整纯基返回，
以及(61)的全根/全nil恢复。
整个m0及一般311仍未完成；本篇不作新的计算或空性预报。
