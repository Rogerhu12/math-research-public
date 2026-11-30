# R150：rank H=5 精确单五重单位块的全原 P4、E3、E4 普通排除

日期：2026-11-30 UTC。作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。

**纯证明；零数学程序、零导入、零试算。** 本篇在此前准确的单五重物理图中，加入尚未使用的原最高系数 $P_4$ 与完整原 mean 系数 $E_3,E_4$，得到一个非零有理常数的普通返回。因此该图的全部十个原系数
$$
(P_0,P_1,P_2,P_3,P_4,E_0,E_1,E_2,E_3,E_4)
$$
生成单位理想。结论保留整个非约化底环；不只排除几何点，也没有先删去 $q=0$。

范围仍是原 mean catalecticant 为三、$\operatorname{ess}(T_3)$ 维四、mean 在其外、$\operatorname{rank}H=5$，以及**准确单个长度五单位支撑**。不把结论移到其余六个长度五分拆，不声称跨分拆闭包的厚度已分解，也不声称原 ISP 已解决。

## 1. 同一个实际核与已付单位

定义和此前普通来源引用：

- [原 mean 与对角曲率单位](R150-appendix-essential-four-local-five-unit-rank-five-actual-mean-and-diagonal-curvature-units.md)；
- [外 mean 长度五代数与 rank 缺陷](R150-appendix-essential-four-outer-mean-length-five-algebra-and-rank-defects.md)；
- [单五重三角恢复与 mean 双曲线](R150-appendix-essential-four-local-five-unit-rank-five-original-triangular-recovery-and-mean-conic.md)，3914，原 blob 5047b52e9413bd882a041928ec2cf21e09af19fd。

在这些论文的同一原局部化环 $\mathscr R$ 中，
$$
\mathcal A=\mathscr R[\epsilon]/(\epsilon^5),\qquad
\tau1=1,\quad \tau\epsilon=\tau\epsilon^2=\tau\epsilon^3=0,\quad
\tau\epsilon^4=\kappa,
\tag{1}
$$
且 $\kappa,p,h$ 均已由原普通证书付为单位。真实核为
$$
G(x,z)=X(x)^{\mathsf T}KX(z),\qquad X=u/L,\qquad G(z,z)=0.
$$
这里 $K,X,L$ 保持原来的物理含义；下列字母都是此核的实际系数：
$$
\begin{aligned}
T_0&=p\epsilon^2+q\epsilon^3+h\epsilon^4,\\
T_1&=-2p\epsilon-q\epsilon^2+r\epsilon^3+s\epsilon^4,\\
T_2&=p-q\epsilon-2(h+r)\epsilon^2+j\epsilon^3+t\epsilon^4,\\
T_3&=q+r\epsilon+j\epsilon^2+k\epsilon^3+w\epsilon^4,\\
T_4&=h+s\epsilon+t\epsilon^2+w\epsilon^3+v\epsilon^4.
\end{aligned}
\tag{2}
$$
记此前已登记的七原来源
$$
\mathcal I_7=(P_0,P_1,P_2,E_0,E_1,P_3,E_2).
$$
本篇新增的原条件只有 $P_4,E_3,E_4$；最终证明
$\mathcal I_7+(P_4,E_3,E_4)=\mathscr R$。

原中心立方和完整 mean 为
$$
P(Z)=\frac12\tau Z^3-\frac32(\tau Z)(\tau Z^2)+(\tau Z)^3,
$$
$$
d=T_0+\kappa T_4,\qquad
F_{\mathrm{phys}}=\kappa h+\frac{\kappa^2v}{2},\qquad
\mathcal E=e-2\mathsf Dd-2d^2+4F_{\mathrm{phys}}d.
\tag{3}
$$
仍取 $P_i=[z^i]P(G(\epsilon,z))$、$E_i=[\epsilon^i]\mathcal E$。此前完整原向量及最高梯度的恢复已给这些实际系数的普通来源。本篇只使用 $i\le4$，故只需要(2)显示的真实五列，既不任意延长物理曲线，也不添加其它点的 mean。

本篇恒等式可在显示系数的多项式环中逐项证明，再沿实际系数映射拉回 $\mathscr R$。这种普通身份的拉回不要求这些系数彼此独立；尤其不以一个自由 Gram 的解空间替代原 $K$。

## 2. 此前的六步恢复，连同真实原头

为使后续返回可直接读出，先列出此前已证明的完整身份：
$$
\frac{2P(Z)}{\kappa}
=3a_1^2a_2-6\kappa a_1a_3a_4-3\kappa a_2^2a_4+2\kappa^2a_4^3,
\quad Z=\sum_{i=0}^4a_i\epsilon^i,
\tag{4}
$$
以及
$$
\begin{aligned}
\mathcal E={}&-T_0^2-2\kappa T_0T_4-2\kappa^2T_4^2
+2\kappa T_1T_3+\kappa T_2^2\\
&-2\kappa(q+\kappa w)T_1-2\kappa(p+\kappa t)T_2
-2\kappa^2sT_3+2\kappa^2(h+\kappa v)T_4.
\end{aligned}
\tag{5}
$$
特别
$$
\begin{aligned}
E_0&=-\kappa p^2-2\kappa^2(pt+qs)+2\kappa^3hv,\\
E_1&=2\kappa^2\{2pw+qt+s(\kappa v-h-r)\},\\
E_2&=\kappa\{q^2-2p(h+2r)\}\\
&\hspace{12mm}+2\kappa^2\{t(h+2r+\kappa v)+qw-sj-s^2\}.
\end{aligned}
\tag{6}
$$

令
$$
\rho=\frac rh,\qquad \chi=\frac{q^2}{ph},\qquad
\kappa_*=\frac{3p^2}{2h^2}.
\tag{7}
$$
$\rho,\chi$ 均是原量的定义，此时没有除 $q$ 或 $\chi$。

以下使用带负号的无量纲恢复值
$$
\begin{aligned}
T&=-\left(\frac{10}3+4\rho+5\chi\right),&
J&=-\left(\frac{23}3+\frac92\rho+\frac{11}2\chi\right),\\
W&=-\left(\frac{13}3+\frac{11}2\rho+\frac{19}2\chi\right),&
V&=-\frac23(3+4\rho+8\chi).
\end{aligned}
\tag{8}
$$
这里的 $T,J,W$ 与3914第6节采用的正号辅助量相差一个负号；实际恢复式完全相同：
$$
s_*=-\frac{3hq}{p},\quad
t_*=\frac{h^2}{p}T,\quad
v_*=\frac{h^3}{p^2}V,\quad
w_*=\frac{h^2q}{p^2}W,\quad
j_*=\frac{hq}{p}J.
\tag{9}
$$

按 $P_0,P_1,P_2,E_0,E_1,P_3$ 的固定顺序，真实头依次为
$$
\kappa^2h^3,\quad
3\kappa_*^2p^2,\quad
3\kappa_*^2p^2,\quad
2\kappa_*^3h,\quad
4\kappa_*^2p,\quad
3\kappa_*^2hp.
\tag{10}
$$
这些头均为此前已付单位。第一步未取商身份及第二步来源为
$$
P_0=\kappa^2h^3(\kappa-\kappa_*),\qquad
P_1-\frac{3s}{h}P_0=3\kappa^2p^2(s-s_*).
\tag{11}
$$
其余四步的全部原 $P_2,P_3,E_0,E_1$ 展开及差幂来源已在3914第4–5、8节给出；第9节下面还会给统一的逐序普通回填，故这里不把任何“模前面来源”理解为根理想。

在上述六个恢复值代入后，
$$
E_2^*=\kappa_*ph\,\mathscr F,
$$
$$
\mathscr F=
24\rho^2+69\rho\chi+42\chi^2+40\rho+2\chi+18.
\tag{12}
$$
这是原完整 $E_2$，不是另加的 mean 条件。

## 3. P4 的四个实际乘积及完整展开

由(2)，对(4)中四个乘积直接取四次系数，得到
$$
\begin{aligned}
\mathcal A_4=[z^4]T_1^2T_2
&=-8p^2h-12p^2r-3pq^2,\\
\mathcal B_4=[z^4]T_1T_3T_4
&=-2pqw-(2pr+q^2)t-2pjs-2hpk\\
&\quad-hqj+hr^2+hqs,\\
\mathcal C_4=[z^4]T_2^2T_4
&=p^2v-2pqw+(q^2-2ph-4pr)t\\
&\quad+2pjs+4q(h+r)s-2hqj+4h(h+r)^2,\\
\mathcal D_4=[z^4]T_4^3
&=3h^2v+6hsw+3ht^2+3s^2t.
\end{aligned}
\tag{13}
$$
因此未施任何新恢复时，
$$
\frac{2P_4}{\kappa}
=3\mathcal A_4-6\kappa\mathcal B_4-3\kappa\mathcal C_4+2\kappa^2\mathcal D_4,
$$
即
$$
\begin{aligned}
\frac{2P_4}{\kappa}={}&12\kappa hp\,k
 +(6\kappa^2h^2-3\kappa p^2)v
 +18\kappa pqw+12\kappa^2hsw\\
&+(6\kappa ph+24\kappa pr+3\kappa q^2)t
 +6\kappa^2ht^2+6\kappa^2s^2t\\
&+6\kappa psj+12\kappa hqj
 -18\kappa hqs-12\kappa rqs\\
&-6\kappa hr^2-12\kappa h(h+r)^2
 -24p^2h-36p^2r-9pq^2.
\end{aligned}
\tag{14}
$$
原 $P_4$ 对 $k$ 的头恰为 $6\kappa^2hp$，已经是单位。

令 $K_0=pk/h^2$。在前六步恢复后，(14)准确化为
$$
\begin{aligned}
\frac{2P_4^*}{\kappa_*p^2h}
={}&18K_0+9V-54\chi W
 +(9+36\rho+126\chi)T+\frac{27}2T^2-9\chi J\\
&-42-72\rho-27\rho^2+72\chi+54\rho\chi\\
={}&18K_0+60+108\rho+45\rho^2
 +312\chi+\frac{495}2\rho\chi+270\chi^2.
\end{aligned}
\tag{15}
$$
故第七步恢复是
$$
\begin{aligned}
K_*={}&-\frac{10}3-6\rho-\frac52\rho^2
-\frac{52}3\chi-\frac{55}4\rho\chi-15\chi^2,\\
k_*={}&\frac{h^2}{p}K_*,
\end{aligned}
\tag{16}
$$
且
$$
P_4^*=6\kappa_*^2hp\,(k-k_*).
\tag{17}
$$
这里仍没有除 $q$。所有可能的 $q=0$、$r=0$ 或 $k=0$ 纤维都随原式保留。

## 4. E3、E4 的完整原展开

从整个(5)而非其 trace 部分取系数，得到
$$
\boxed{
E_3=
2\kappa[-ps+q(h+r)-2pj]
+2\kappa^2[(\kappa v-h-r)w-2st-tj-sk].
}
\tag{18}
$$
为核对其各项，二次乘积的三次系数依次为
$$
[z^3]T_0^2=0,\quad [z^3]T_0T_4=ps+qh,\quad
[z^3]T_4^2=2hw+2st,
$$
$$
[z^3]T_1T_3=-2pj,\qquad
[z^3]T_2^2=2pj+4q(h+r).
$$
再保(5)全部四个线性列，正给(18)。

同样，完整四次系数是
$$
\boxed{
\begin{aligned}
E_4={}&-p^2+
2\kappa[h^2+4hr+3r^2-pt-qs-2pk-2qj]\\
&+2\kappa^2[\kappa v^2-hv-4sw-2t^2].
\end{aligned}}
\tag{19}
$$
这里使用的五个乘积系数是
$$
\begin{aligned}
[z^4]T_0^2&=p^2,&[z^4]T_0T_4&=pt+qs+h^2,\\
[z^4]T_4^2&=2hv+2sw+t^2,&
[z^4]T_1T_3&=-2pk-qj+r^2+qs,\\
[z^4]T_2^2&=2pt-2qj+4(h+r)^2.
\end{aligned}
$$
(18)、(19)因此使用同一真实 mean 的全部项，没有追加外部均值。

## 5. 七步恢复后的两个真实余式

此节的星号表示已按上述七步代入 $\kappa_*,s_*,t_*,v_*,w_*,j_*,k_*$。

将(18)按原 $q$ 正因子收集，所得是一个**多项式因式身份**
$$
E_3^*=2\kappa_*hq\,R_3,
$$
其中
$$
\begin{aligned}
R_3={}&4+\rho-2J\\
&+\frac32\left[
\left(\frac32V-1-\rho\right)W-T(J-6)+3K_*
\right]\\
={}&3\rho^2+\frac{69}8\rho\chi+\frac{21}4\chi^2
-56\rho-88\chi-38.
\end{aligned}
\tag{20}
$$
定义
$$
\mathscr L=244\rho+353\chi+161.
\tag{21}
$$
由(12)逐系数比较，
$$
R_3=\frac{\mathscr F}{8}-\frac{\mathscr L}{4},\qquad
\boxed{E_3^*=\frac{\kappa_*hq}{4}(\mathscr F-2\mathscr L).}
\tag{22}
$$
特别(22)不是仅模 $\mathscr F$ 的表述，也没有先反演 $q$。

(19)的代入则给
$$
\begin{aligned}
\frac{E_4^*}{p^2}
={}&-1+3[1+4\rho+3\rho^2-T+3\chi-2K_*-2\chi J]\\
&+\frac92\left[\frac32V^2-V+12\chi W-2T^2\right]
=-\mathscr G,
\end{aligned}
\tag{23}
$$
其中
$$
\boxed{
\mathscr G=
72\rho^2+96\rho+32+192\chi+\frac{711}2\rho\chi+423\chi^2.
}
\tag{24}
$$
为完整显示这一步的算术，两行分别为
$$
32+60\rho+174\chi+24\rho^2+\frac{219}2\rho\chi+123\chi^2
$$
和
$$
-64-156\rho-366\chi-96\rho^2-465\rho\chi-546\chi^2.
$$
它们的和确为 $-\mathscr G$。

## 6. 在不除 q 的前提下支付 χ 与 q

取真正的两原组合
$$
\mathscr J=2\mathscr G-6\mathscr F
=594\chi^2+297\rho\chi+372\chi-48\rho-44.
\tag{25}
$$
令
$$
a=\frac{\rho}{2}+\frac38,\qquad
\mathcal B=69\rho+42\chi+2+
a(297\rho+594\chi+372).
$$
一个完整普通恒等式是
$$
\boxed{\mathscr F+a\mathscr J=\frac32+\chi\mathcal B.}
\tag{26}
$$
其不含 $\chi$ 的部分直接为
$24\rho^2+40\rho+18+a(-48\rho-44)=3/2$。
所以 $\chi$ 在原商中成为单位，继而由 $q^2=ph\chi$ 支付 $q$，而不是在 $q=0$ 之外先计算。

更强地，不必给最终普通返回添加 $q^{-1}$。在已有 $p,h$ 局部化内定义
$$
q^\dagger=-\frac{2q\mathcal B}{3ph},\qquad
\mathcal H=\mathscr F+a\mathscr J.
$$
由定义(7)和(26)，有
$$
\boxed{qq^\dagger=1-\frac23\mathcal H.}
\tag{27}
$$
这就是原 $q$ 的普通条件逆证书。

把(27)乘入(22)，得完整身份
$$
\boxed{
\mathscr L=
\left[\frac12-\frac{\mathscr F-2\mathscr L}{3}\right]\mathscr F
-\frac{a(\mathscr F-2\mathscr L)}3\,\mathscr J
-\frac{2q^\dagger}{\kappa_*h}E_3^*.
}
\tag{28}
$$
右端出现 $\mathscr L$ 只作为明确多项式乘子的一部分；(28)是可直接展开的普通身份，不是用 $\mathscr L=0$ 反推自身。因此它直接给
$\mathscr L\in(\mathscr F,\mathscr J,E_3^*)$，全程只除已付的 $\kappa_*,p,h$ 及有理常数。

## 7. 两个二次式和一个非零有理常数

令
$$
A_2=40095\chi^2+59895\chi-3008,\qquad
B_2=112995\chi^2+827205\chi-30598.
\tag{29}
$$
以下不是仅在 $\mathscr L=0$ 上的值，而是完整普通运输：
$$
\boxed{244\mathscr J-(297\chi-48)\mathscr L=A_2,}
\tag{30}
$$
$$
\boxed{
244^2\mathscr F-(5856\rho+8364\chi+5896)\mathscr L=-4B_2.
}
\tag{31}
$$
例如取 $\rho_*=-(353\chi+161)/244$，则
$\rho-\rho_*=\mathscr L/244$；
$\mathscr J$ 的一次差商为 $297\chi-48$，
$\mathscr F$ 的差商为 $24(\rho+\rho_*)+69\chi+40$。
分别清 $244$ 与 $244^2$ 即得(30)、(31)。这样连未取商的误差也全部保留。

两式的最高次项在以下固定组合中恰相消：
$$
11B_2-31A_2=30(U\chi-V_0),\qquad
U=241417,\quad V_0=8111.
\tag{32}
$$
置
$$
M(\chi)=40095U\chi+(40095V_0+59895U).
$$
二次式的实际带余乘法为
$$
\boxed{
U^2A_2-M(\chi)(U\chi-V_0)=R,
}
\tag{33}
$$
其中显示的整数常数是
$$
R=40095V_0^2+59895UV_0-3008U^2.
\tag{34}
$$
只需手核它非零。模 $7$，
$$
U\equiv1,\quad V_0\equiv5,\quad
40095\equiv6,\quad59895\equiv3,\quad3008\equiv5,
$$
所以
$$
R\equiv6\cdot5^2+3\cdot1\cdot5-5\cdot1^2
=160\equiv6\pmod7.
\tag{35}
$$
这里(33)、(34)本身是特征零的整数恒等式；模 $7$ 只证明这个**已显示整数常数**非零。没有从一个模素数空性结果跳到有理空性，也没有任何未报告的程序、gcd、结果式或抽样。

由(32)、(33)已得 $R\in(A_2,B_2)$，而 $R\in\mathbb Q^\times$。结合(28)、(30)、(31)，即得
$$
1\in(\mathscr F,\mathscr J,E_3^*).
\tag{36}
$$

## 8. 一个可直接合并的普通常数返回

为避免把(36)仅当作存在性说法，给出合并乘子的完整读法。记
$$
B_{\mathrm{lin}}=5856\rho+8364\chi+5896,\qquad
C_A=U^2+\frac{31}{30}M.
$$
定义
$$
C_F=\frac{11\cdot244^2}{120}M,\qquad
C_J=244C_A,\qquad
C_L=-C_A(297\chi-48)-\frac{11}{120}M B_{\mathrm{lin}}.
\tag{37}
$$
把(30)–(33)普通合并，准确得到
$$
R=C_F\mathscr F+C_J\mathscr J+C_L\mathscr L.
\tag{38}
$$
再取
$$
\begin{aligned}
R_F&=C_F+C_L\left[\frac12-\frac{\mathscr F-2\mathscr L}{3}\right],\\
R_J&=C_J-\frac{C_La(\mathscr F-2\mathscr L)}3,\\
R_E&=-\frac{2C_Lq^\dagger}{\kappa_*h}.
\end{aligned}
\tag{39}
$$
由(28)，有完整普通返回
$$
\boxed{R=R_F\mathscr F+R_J\mathscr J+R_EE_3^*.}
\tag{40}
$$
最终换回 $\mathscr J=2\mathscr G-6\mathscr F$、
$E_2^*=\kappa_*ph\mathscr F$、
$E_4^*=-p^2\mathscr G$：
$$
\boxed{
R=
\frac{R_F-6R_J}{\kappa_*ph}E_2^*
+R_EE_3^*
-\frac{2R_J}{p^2}E_4^*.
}
\tag{41}
$$
所有显示乘子只含既有 $\kappa,p,h$ 的单位逆及非零有理常数；特别(41)没有 $q^{-1}$、$\chi^{-1}$、新线性头逆或判别式逆。除以实际非零常数 $R$ 后，就是归一化余式的字面 $1$ 证书。

## 9. 从星号值逐序回到十个原系数

最后把(41)完整运输回(2)的真实十个原系数，保所有差幂与幂零厚度。

取固定顺序
$$
z_1,\ldots,z_7=(\kappa,s,t,v,w,j,k),\qquad
H_1,\ldots,H_7=(P_0,P_1,P_2,E_0,E_1,P_3,P_4).
$$
相应的 $z_i^*$ 由(7)、(9)、(16)定义，全部只依赖未消去的原 $p,h,q,r$；尤其 $v_*=h^3V/p^2$ 已把 $\kappa_*$ 明确代入。

令 $\sigma_i$ 为依次代入前 $i$ 个恢复值的实际有限代入算子，$\sigma_0$ 为恒等。对多项式 $H$，若将已代入前 $i-1$ 个变量后的多项式按 $z_i$ 写成 $\sum_{\ell\ge0}c_\ell z_i^\ell$，定义有限差商
$$
Q_{i,H}=
\sum_{\ell\ge1}c_\ell\sum_{j=0}^{\ell-1}z_i^{\ell-1-j}(z_i^*)^j.
\tag{42}
$$
则普通恒等式是
$$
\sigma_{i-1}H-\sigma_iH=(z_i-z_i^*)Q_{i,H}.
\tag{43}
$$
原 $H_i,E_i$ 本来就是(4)–(6)、(14)、(18)、(19)的多项式；代入所产生的分母只来自旧单位 $p,h$。所有差商均有限，未使用极限、近似或仅取首项。

前六步的单位头由(10)给出，第七步由(17)给出。准确地，
$$
\sigma_{i-1}H_i=a_i(z_i-z_i^*),
$$
$$
(a_1,\ldots,a_7)=
(\kappa^2h^3,\,
3\kappa_*^2p^2,\,
3\kappa_*^2p^2,\,
2\kappa_*^3h,\,
4\kappa_*^2p,\,
3\kappa_*^2hp,\,
6\kappa_*^2hp).
\tag{44}
$$
因此从 $i=1$ 到 $7$ 逐序定义
$$
\delta_i=a_i^{-1}
\left(H_i-\sum_{j<i}\delta_jQ_{j,H_i}\right).
\tag{45}
$$
由(43)、(44)归纳，$\delta_i$ **准确等于** $z_i-z_i^*$。这给了每一个恢复误差在前 $i$ 个真实原 $H_j$ 中的明确普通乘子，未把恢复变量先当作独立自由参数。

再对 $E_2,E_3,E_4$ 用同一有限公式，
$$
E_\ell-E_\ell^*=\sum_{i=1}^7\delta_iQ_{i,E_\ell},
\qquad \ell=2,3,4.
\tag{46}
$$
把(46)代入(41)，然后按(45)逐层展开，便得到
$$
\boxed{
R=\sum_{i=0}^4 A_i^{\mathrm{orig}}P_i+
  \sum_{i=0}^4 B_i^{\mathrm{orig}}E_i
}
\tag{47}
$$
的完整有限普通表达。乘子由(37)、(39)、(42)、(45)唯一按所列顺序确定；无需计算或存储一份巨大可再生系数展开。它们位于原已付 $\kappa,p,h$ 的局部化中。最后乘 $R^{-1}$ 即是同一原图的普通 $1$ 返回。

由于(42)–(47)是理想身份，这个结论包含所有重根和幂零底环。没有把 $q=0$ 先删掉，没有选取 $\rho$ 或 $\chi$ 的某一个根，也没有用点集排空代替方案上的单位理想。

## 10. 精确结论及保留范围

**定理。** 在第1节固定的 R150 原物理范围内，$\operatorname{rank}H=5$ 的准确单个长度五单位块不存在临界解；其原条件理想在该完整图上为单位理想。已刊3914的必要双曲线在加入真实 $P_4,E_3,E_4$ 后被(47)整体排除，先前保留的 $q=0$ 也在(26)、(27)中原样处理。

本篇没有改变3914的历史范围或任何已冻结 FIRST。其余长度五分拆
$4+1,\ 3+2,\ 3+1+1,\ 2+2+1,\ 2+1+1+1,\ 1+1+1+1+1$
继续保留为开放分支，不由本定理处理；rank $H=4$ 的剩余图和原 ISP 总问题同样不由本结论结束。

全文仅使用真实核系数、此前普通单位、有限原乘法、差幂运输和一个显示非零整数常数。没有运行任何数学程序。
