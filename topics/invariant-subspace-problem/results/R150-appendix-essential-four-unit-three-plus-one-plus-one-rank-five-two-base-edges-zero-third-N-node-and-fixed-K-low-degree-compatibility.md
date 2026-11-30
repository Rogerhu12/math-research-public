# R150：全单位3+1+1两基边零面的第三N、六节点与两真K的完整低次相容输入

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**完整纯证明；零数学程序、零试算。** 本文只在原 rank H5、全单位支撑 $3A+B+C$ 的条件图 $u=v=0$ 工作。此前已经普通付出的 $p=0$、$F$ 及其余条件单位在本图内使用；没有把它们迁到一般 $3+1+1$。

本篇把尚未使用的真实第三 $N$ 来源与完整六节点、两项固定 $K$ 关系合为一个低次 ordinary 输入。主要内容是：

- 第三 $N$ 与完整 weighted mean 消 $\Lambda$，再以原 $E_1$ 消 $y$，得到真三次；
- 两真 $K$ 给同 $f$ 的二次和旧单位头三次；与该第三 $N$ 合成另一真二次，无需反演 $b+ct$；
- 六节点给完整 $\Lambda t$ 普通消元和同 $f$ 四次，同时保留更强的原 $P_B$ 一次恢复；
- 两个完整双头理想 $(1-3B,1-3C)$、$(1-2B,1-2C)$ 都是单位理想，未付任何单头。

这些式子没有被称作代数独立，也没有被称作整个条件图已空。两个实际曲率分量、原 simple 点、完整更高系数以及全部未付零头仍保留。

## 1. 原来源、条件商与同一实际记号

记完整物理来源理想为 $I$，工作商为
$$
\mathscr R_0=\mathscr R/(I+(u,v)).
$$
原支撑代数、trace 与 Gram 行为
$$
R[\epsilon]/(\epsilon^3)\times R\times R,\qquad
\tau=(a,0,\kappa;b;c),\quad a+b+c=1.
$$
在本图已付 $p=0$ 后，
$$
T_0=0,\quad T_1=(q\epsilon^2;w;r),\quad
T_2=(q\epsilon+s\epsilon^2;h;j),
$$
$$
T_B=(w\epsilon+h\epsilon^2;0;\ell),\qquad
T_C=(r\epsilon+j\epsilon^2;\ell;0).
$$

完整来源引用：

- [真实十五源与六维环境](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-fifteen-source-recovery-and-monic-six-dimensional-environment.md)，blob **e75f291baea3e8b5fa317966a8672289845d81d4**；
- [真实方差单位与精确p消去](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-variance-unit-and-exact-curvature-elimination.md)，blob **95964c60f4ba3a652e1b24ac677a140cf825f606**；
- [完整三参数恢复与两项固定K关系](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-three-parameter-recovery-and-fixed-Gram-relations.md)，canonical blob **e85c16d55f074c1fcd04f81d8c80d75be76385d2**；
- [整个F零面的普通排除](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-entire-F-zero-ordinary-exclusion.md)，canonical blob **144d55cdfb5b639a89f4cceb51ead1a4a097cac9**；
- [物理共同因子、完整高jet与真实第三N](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-physical-common-factor-and-complete-higher-jet-recovery.md)，canonical blob **99f5308b1d1e53076b47d1c593aa6dcdd83b1d61**。

以下始终沿用同一实际归一化：
$$
y=\nu/w,\quad t=r/w,\quad
V=\mathcal V_1/w^2,\quad z=\kappa q/w,
$$
$$
f=F/\ell,\quad B=B_0/\ell,\quad C=C_0/\ell,\quad
\Lambda=\kappa w^2/\ell^2.
$$
并记
$$
m=b+ct,\qquad d_*=b+ct^2,\qquad
W=bB+ctC,\qquad K_2=bB^2+cC^2,
$$
$$
z=y-m,\qquad V=y^2-\frac{d_*}{2}.
\tag{1}
$$
此处小写 $m=b+ct$ 只是 simple 部分的线性和，**不是原 $d$ 的首坐标，也未付为单位**。

已付的实际单位包括
$$
\kappa,b,c,w,\ell,\Lambda,y,t,t-1,z,V,f.
\tag{2}
$$
后文没有反演 $m$、$d_*$、任何二次头或一个共同零理想中的单个生成元。

原低来源归一为
$$
E=\frac{E_1}{2w\ell}=2fy-W,
$$
$$
N=\frac{2N_2}{w^2\ell}
=bB+ct^2C-2yW+2fV+bct,
$$
$$
M=-\frac{\tau E_{\rm full}}{4\ell^2}
=\Lambda V-\frac{bc}{2}+K_2-2f^2.
\tag{3}
$$
完整第三最高来源仍记
$$
R=\frac{2P_{A,3}}{w^3}
=2y^3-3d_*y+b+ct^3.
\tag{4}
$$
这些式子在未取 $p,u,v$ 商时，均保此前已经列明的真实 Taylor 项与有限专门化差商。

## 2. 六个真实节点；不能删mean交项

在本篇将已除 $\ell^2$ 或 $\ell^3$ 的六节点简记为
$\mathcal E_B,\mathcal E_C,\mathcal P_B,\mathcal P_C,
\mathcal N_B,\mathcal N_C$。完整原式是
$$
\begin{aligned}
\mathcal E_B&=\Lambda(1-2y)+c-2cC-2B^2+4fB,\\
\mathcal E_C&=\Lambda(t^2-2yt)+b-2bB-2C^2+4fC,\\
\mathcal P_B&=B^3-\tfrac32B(\Lambda+c)+\tfrac c2,\\
\mathcal P_C&=C^3-\tfrac32C(\Lambda t^2+b)+\tfrac b2,\\
\mathcal N_B&=cC(\tfrac12-B)-\tfrac{cf}{2}+fB^2
-\Lambda(\tfrac f2+yB-\tfrac{ct}{2}),\\
\mathcal N_C&=bB(\tfrac12-C)-\tfrac{bf}{2}+fC^2
-\Lambda(\tfrac{ft^2}{2}+ytC-\tfrac{bt}{2}).
\end{aligned}
\tag{5}
$$
特别保留 $\mathcal E_B,\mathcal E_C$ 中的 $-2\Lambda y,-2\Lambda yt$。以下所有组合以此 canonical 完整式为起点。

置
$$
S_N=b\mathcal N_B+c\mathcal N_C,\quad
S_P=b\mathcal P_B+c\mathcal P_C,\quad
S_E=\frac{bB\mathcal E_B+cC\mathcal E_C}{2},
$$
$$
L_0=1-2B-2C+2BC,\qquad D_0=2f+L_0-\Lambda t.
$$
直接按 (3)、(5) 合并，得到字面 ordinary 身份
$$
\boxed{bcD_0=S_P+S_E-2S_N+\Lambda N-\Lambda yE.}
\tag{6}
$$
它未先把任何原来源置零。因此完整 $\Lambda t$ 一次恢复是
$$
\boxed{\Lambda t=2f+L_0-D_0.}
\tag{7}
$$
这不是从平方或取值倒推的关系。

例如，由 (6) 可把六节点中的 $\mathcal N_C$ 替换为 $D_0$：其系数 $-2c$ 是旧单位；在保留 $E,N$ 后，替换前后的普通来源理想完全相同。其余五节点仍须保留，不能只取 (6) 代替全部六式。

同时，由 (5) 原 $P$ 节点的常数给
$$
1=\frac{2\mathcal P_B}{c}
-\frac{2B}{c}\left[B^2-\frac32(\Lambda+c)\right],
$$
以及交换 $B,C$ 的同式。因此
$$
B,C\in\mathscr R_0^\times.
\tag{8}
$$
由 $W=2fy-E$ 与 (2)，$W$ 亦在同一实际商中为单位；这里只按原误差付款，不把自由多项式 $W$ 预先处处反演。

## 3. 同源四次及原PB更强的一次恢复

另一条完整组合是
$$
S_N=2f^3-3\Lambda fy^2
+bc\left[\frac{B+C}{2}-2BC-\frac f2+\Lambda t\right]
+fM+\Lambda yE.
$$
结合 (6)，定义
$$
C_0=8f^3-12\Lambda fy^2+bc(1-6BC+3\Lambda t).
$$
则
$$
\boxed{C_0=4S_N+bcD_0-4fM-4\Lambda yE.}
\tag{9}
$$
令
$$
\begin{aligned}
Q_f={}&8tf^4+6bctf^2\\
&+\bigl[bct(4-6B-6C)-6W^2\bigr]f
-3L_0W^2.
\end{aligned}
$$
不用遗漏 $E$ 或 $D_0$ 的平方差，准确有
$$
\boxed{
Q_f=ft\,C_0+3\Lambda t\,E(2W+E)
+3D_0(bcft-W^2).}
\tag{10}
$$
因此 $Q_f$ 是来自真实来源的四次，最高系数 $8t$ 为旧单位。这里未将它称作最佳可能次数。

事实上原 $\mathcal P_B$ 保留更强的一次式。置
$$
P_f=-6Bf+2tB^3-3BL_0-3ctB+ct.
$$
由 (5)、(7) 直接得
$$
\boxed{P_f=2t\mathcal P_B-3BD_0.}
\tag{11}
$$
故
$$
f_*=\frac{2tB^3-3BL_0-3ctB+ct}{6B},
\qquad
\boxed{f-f_*=\frac{D_0}{2}-\frac{t\mathcal P_B}{3B}.}
\tag{12}
$$
分母 $B$ 已由 (8) 在同一原图付款。(10) 是完整同源兼容式，(12) 则表明不能把该四次误报为已经必须保留的最高纤维次数。

## 4. 真实第三N：完整消Λ，再消y

设 $N_{A,3}$ 是原物理第二变量的第三系数。前稿已完整证明
$$
N_{A,3}=B_N(T_0,T_3)+B_N(T_1,T_2).
$$
为回未专门化的原环，令 $\sigma$ 只在原 Gram/trace 多项式呈示上置 $p,u,v=0$，其余原坐标保留，$D,d,F$ 同步评估，并置
$$
e_{N,3}=B_N^{\rm actual}(T_1,T_2)
-\sigma B_N^{\rm actual}(T_1,T_2),
$$
$$
\mathcal E_{N,3}=B_N(T_0,T_3)+e_{N,3}.
$$
所有这些误差都由有限 $p,u,v$ 差商给出；已付
$p\in I+(u,v)$，没有只保 Taylor 的 $T_0$ 项而漏梯度中的 $p$ 费用。

定义真来源
$$
T=\frac{\Lambda}{w^3}
\left(N_{A,3}-\mathcal E_{N,3}
-\frac{d_2E_1}{2}\right).
$$
前稿的完整原 $N$ 展开给
$$
\begin{aligned}
T={}&-\Lambda zV
+b(B-c)[(1-y)B-f]\\
&+c(C-b)[(t-y)C-ft]
+\frac{bc}{2}Y,
\end{aligned}
\tag{13}
$$
其中
$$
Y=t(B-c)+(C-b)=tB+C-m.
$$
表中的 $E_1$ 若在原环读取，采用同一 $\sigma E_1$，原差仍保留。

置
$$
A_y=bc(B+C-\tfrac12)-2f^2,
$$
$$
\begin{aligned}
C_y={}&b(1-m)B^2+c(t-m)C^2\\
&+bc[(t/2-1)B+(1/2-t)C]\\
&-fW+fbc(1+t)+2mf^2.
\end{aligned}
$$
按 (1)、(3)、(13) 字面相加，得到
$$
\boxed{T+zM=A_y y+C_y.}
\tag{14}
$$
$\Lambda$ 在此确实全部消去；没有将任何未付头倒掉。再以真实 $E=2fy-W$ 合并：
$$
\boxed{N_f:=2f(T+zM)-A_yE=A_yW+2fC_y.}
\tag{15}
$$

令不含 $f$ 的表达式
$$
C_*=
b(1-m)B^2+c(t-m)C^2
+bc[(t/2-1)B+(1/2-t)C].
$$
则 (15) 完整展开为
$$
\boxed{
N_f=4mf^3+[2bc(1+t)-4W]f^2
+2C_*f+bc(B+C-\tfrac12)W.}
\tag{16}
$$
头 $4m$ 不被反演。反向由 $f$ 旧单位，(15) 亦把 $T$ 从
$N_f,E,M$ 普通恢复，所以在这些来源全部保留时它没有只给单向必要替代。

## 5. 两个真实K分量给同f的二次和首一三次

沿原固定 $K$ 的两个完整曲率分量定义
$$
X=t(B-c)-(C-b),\qquad
\mathcal D=bB+cC-bc.
$$
两项真实必要关系可统一写为
$$
\mathcal K_1=X^2-\rho z^2,\qquad
\mathcal K_2=2t(f-\mathcal D)-zY-kz^2,
\tag{17}
$$
其中
$$
\begin{array}{c|cc}
 & A=2&A=-6\\ \hline
\rho&961/36673&52441/2905\\
k&2491/2821&-525937/72625
\end{array}
$$
这是前稿两项实际 $K$ 关系除以非零有理常数后的同一原来源。没有挑两个 simple 位置的其中一个根，也没有把两个曲率分量混进一个自由参数环。

由 (3) 精确有
$$
W-2mf=2fz-E.
$$
因此两项变成如下完整 ordinary 多项式：
$$
\boxed{
\begin{aligned}
K_f={}&4(X^2-\rho m^2)f^2+4\rho mWf-\rho W^2\\
={}&4f^2\mathcal K_1+\rho E(4fz-E),
\end{aligned}}
\tag{18}
$$
$$
\boxed{
\begin{aligned}
H_f={}&8tf^3+(-8t\mathcal D+4mY-4km^2)f^2\\
&+(-2WY+4kmW)f-kW^2\\
={}&4f^2\mathcal K_2+2fEY+kE(4fz-E).
\end{aligned}}
\tag{19}
$$
$H_f$ 的头 $8t$ 是旧单位；$K_f$ 的二次头
$4(X^2-\rho m^2)$ 未付，不能反演。由 $f$ 旧单位，(18)–(19) 与 (17) 在保留 $E$ 后双向普通等价。

现在以固定乘子降第三 $N$ 的次数：
$$
\boxed{Q_{NK}=2tN_f-mH_f.}
\tag{20}
$$
两个三次头准确消去，且
$$
Q_{NK}=q_2f^2+q_1f+q_0,
$$
$$
\begin{aligned}
q_2={}&4tbc(1+t)-8tW+8tm\mathcal D-4m^2Y+4km^3,\\
q_1={}&4tC_*+2mWY-4km^2W,\\
q_0={}&tbc(2B+2C-1)W+kmW^2.
\end{aligned}
\tag{21}
$$
这里完全没有 $m^{-1}$。由 $2t$ 为旧单位，
$$
(N_f,H_f,K_f)=(Q_{NK},H_f,K_f)
\tag{22}
$$
是同环中的真实普通理想等式；全零二次头、重根和幂零结构均未删除。

(16)、(18)–(21) 是同一实际 $f$ 上的三条来源，不是三个独立来源。实际使用时还可用 (12) 的原一次恢复替换 $f$，所有差保原标签。

## 6. 两个完整双头cover

### 6.1 $(1-3B,1-3C)$

只在本小节增加两个原头
$$
1-3B=1-3C=0.
$$
由于这是线性关系，得到整个商中的 $B=C=1/3$，没有取 reduced 点。两个原 $P$ 节点给
$$
\Lambda=2/27,\qquad t^2=1.
$$
$t-1$ 已付，故 $(t-1)(t+1)=0$ 普通给 $t=-1$。

两原 mean 和 $E$ 依次给
$$
c-b=8y/9,\qquad b+c+8f=8/9,
$$
$$
E=2y(f+4/27)=0.
$$
$y$ 为旧单位，故
$$
f=-4/27,\qquad b+c=56/27.
$$
原 $R$ 由 (4) 给
$$
R=2y(y^2-32/9),
$$
于是
$$
y^2=32/9,\qquad
bc=\frac{(b+c)^2-(c-b)^2}{4}=\frac{272}{729},
\qquad V=\frac{68}{27}.
$$
最后原 $N$ 精确返回
$$
N=\frac{2040-544-272}{729}
=\frac{136}{81}\ne0.
$$
所有除数仅有非零有理常数、$y$、$t-1$ 与原 $\Lambda$，故
$$
\boxed{1\in(I,u,v,1-3B,1-3C).}
\tag{23}
$$

### 6.2 $(1-2B,1-2C)$

现在只增加 $B=C=1/2$ 的两个线性头。原 $P$ 节点给
$$
c=\frac12-3\Lambda,\qquad
b=\frac12-3\Lambda t^2.
$$
两 mean 之差为
$$
\mathcal E_B-\mathcal E_C
=\Lambda(1-t)(1+t-2y).
$$
由旧 $\Lambda,t-1$ 得 $2y=1+t$。此时
$$
W=\frac{b+ct}{2}
=\frac{1+t}{2}\left(\frac12-3\Lambda t\right).
$$
原 $E=2fy-W$ 与 $y$ 旧单位给
$$
2f=\frac12-3\Lambda t.
$$
回代原 $\mathcal E_B$，得到
$$
\mathcal E_B=-4\Lambda t,
$$
右边为旧单位。因此
$$
\boxed{1\in(I,u,v,1-2B,1-2C).}
\tag{24}
$$
(23)–(24) 只付两个整头理想，没有支付 $1-3B$、$1-3C$、$1-2B$ 或 $1-2C$ 中任一个单头。

## 7. 原误差回填、两曲率合并与准确范围

(6)、(9)–(12)、(14)–(21) 是显示的字面多项式身份。它们依次回到原
$$
P_B,P_C,N_B,N_C,E_B,E_C,\ E_1,N_2,\tau E,\ N_{A,3},
$$
以及同一完整固定 $K$ 的两项关系。(4) 及原 $P_{A,4}$、其余高物理系数仍保持在原理想中，未被这些新组合删除。

所有归一用的是此前本条件图实际支付的单位。具体把 (12) 或前稿的
$b,c,f,B,C,\Lambda$ 恢复代入任意一个实际多项式 $F_0$ 时，按固定顺序使用
$$
Z^d-Z_*^d
=(Z-Z_*)\sum_{j=0}^{d-1}Z^{d-1-j}Z_*^j
$$
的单项式线性扩展；有理式先乘其完整实际旧分母，再作相同差商。这样得到的每个误差都是已显示来源的普通倍数，而非仅比较一个解的值。

表 (23)–(24) 的每个常数替换也使用同一有限差商。$t^2=1$ 只在已付 $t-1$ 上返回 $t+1$，没有删另一个非约化分量；所有其他头均为线性，所以两 cover 保全原厚度。

未取 $p,u,v$ 商时，§4 的 $\sigma$ 差、原 $T_0$ Taylor 项、前稿的 $p$ 普通来源全部代回。两个曲率分量 $A=2,-6$ 仍按原差单位 $8$ 的完整 CRT 处理。二次 simple 点代数、全部 $L$ 与尺度无改动。

本篇因此得到一组完整的新实际相容输入和两个整双头cover。没有证明新低式与旧式独立，没有证明其二参数或三参数共同支撑有限，也没有宣称 $u=v=0$、整个 $3+1+1$ 或普通 ISP 已排空。没有执行数学程序、准备一个旧冻结目标的替代尾，或反演任何未付头。
