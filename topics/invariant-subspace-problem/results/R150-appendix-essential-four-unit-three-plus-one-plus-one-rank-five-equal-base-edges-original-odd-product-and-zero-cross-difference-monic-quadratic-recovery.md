# R150：311等基边图的原odd乘积恢复及一阶交差零面的首一二次环境

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。  
纯证明；零研究数学执行、零导入、零AST、零pilot。本文不准备或触发新的FIRST。

## 1. 准确原图与结论范围

仍保原全单位rank $H_5$、真实支撑 $3A+B+C$ 的全部物理位置、固定 $K$、germ、P/N/mean及其它原条件，记普通理想为 $I$。本篇仅在整个相等基边图 $u=v$ 上工作。

使用：

- [原十五来源与完整Frobenius环境](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-fifteen-source-recovery-and-monic-six-dimensional-environment.md)，blob **e75f291baea3e8b5fa317966a8672289845d81d4**。
- [双基边零面原普通排除](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-common-N2-Norm-all-eta-fields-entire-ordinary-exclusion.md)，blob **ac18a09944ce377b2019d92b484e5db966293bff**。
- [等基边零首均值头排除](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-equal-base-edges-entire-zero-first-mean-head-ordinary-exclusion.md)，canonical **eb4e75ca1e3534f0e2bcb69251ea8e48dc7844b9**。
- [等基边半首均值头排除](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-equal-base-edges-entire-half-first-mean-head-ordinary-exclusion.md)，canonical **0506c742ae3a09bf9d760d58cac5105d1dc5b322**。
- [等基边首均值等于共同边的排除及曲率付款](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-equal-base-edges-entire-common-edge-first-mean-head-ordinary-exclusion.md)，canonical **b40daba330a53149802f2c7a0dde9a6e3a569fdd**。

依这些完整原证书，共同边 $v$ 可逆。将同一实际Gram除以v后取 $u=v=1$。下文的
$$
m=m_{\rm raw}/v,\qquad g=3m-1,\qquad h_m=2m-1,\qquad e=m-1
\tag{1}
$$
都是此规范下的真实量。当前准确图已付
$$
\kappa,\ b,\ c,\ m,\ g,\ h_m,\ e,\ n=b+c,\ p.
\tag{2}
$$
$a=1-b-c$、$F,w,r,w-r,B-C,\ell$ 均不预先反演。本篇不把(2)移到一般311图。

新增的是两层完整原恢复：

1. 原 $P_0,E_0,N_0,P_1,E_1,N_1$ 化为五个有已付系数的坐标恢复及一个完整乘积条件。乘积两因子都不被倒掉。
2. 在真实整面 $w-r=0$ 内，完整原 $P_2$ 一次恢复F；完整加权simple mean给首一二次，形成相对自由秩二的必要环境，并准确保留其余七个原来源。

这不排空 $w-r=0$，不排空整个等边图，也不把只在必要环境中的参数值当成实际物理位置。

去重记录：已定向检索本题 `three-plus-one-plus-one equal-base odd`，并对照上列原十五源与三个等边头排除。原odd三行是既有来源，本文不把它们重报为新条件；新增的是其完整乘积理想等价、准确 $w-r=0$ 上的P2一次恢复及两根全保的二次环境。

## 2. 原五行和只用旧单位的坐标变化

原代数、trace及五行为
$$
\mathscr A=\mathscr R[\epsilon]/(\epsilon^3)\times\mathscr R\times\mathscr R,
\qquad
\tau=(a,0,\kappa;b;c),\quad a+b+c=1,
$$
$$
\begin{aligned}
T_0&=(p\epsilon^2;1;1),&
T_1&=(-2p\epsilon+q\epsilon^2;w;r),\\
T_2&=(p+q\epsilon+s\epsilon^2;h_{\rm G};j),&
T_B&=(1+w\epsilon+h_{\rm G}\epsilon^2;0;\ell),\\
T_C&=(1+r\epsilon+j\epsilon^2;\ell;0).
\end{aligned}
\tag{3}
$$
所有 $D,\tau,d=D1,F=\tau d/2$ 都来自这一同源模型。令
$$
n=b+c,\quad z=\kappa p=m-n,\quad V=m^2-n/2,
$$
$$
W=bw+cr,\quad \delta=w-r,\quad \nu=\kappa q+W,
$$
$$
B=a+\kappa h_{\rm G}+c\ell,\quad
C=a+\kappa j+b\ell,\quad M=bB+cC,\quad \Lambda=bc\ell.
\tag{4}
$$
以下 $B,C$ 是d的两个simple值，不是支撑位置。

可用
$$
(m,n,M,\Lambda,F,B,b,\kappa,W,\delta,\nu)
\tag{5}
$$
作为原等边规范环的坐标；其反向全部是
$$
c=n-b,\ a=1-n,\ z=m-n,\ p=z/\kappa,\quad
C=(M-bB)/c,\quad \ell=\Lambda/(bc),
$$
$$
w=(W+c\delta)/n,\qquad r=(W-b\delta)/n,\qquad q=(\nu-W)/\kappa,
$$
$$
h_{\rm G}=(B-a-c\ell)/\kappa,\quad
j=(C-a-b\ell)/\kappa,
$$
$$
d_2=(2F-am-M)/\kappa,\qquad
s=(d_2-ap-bh_{\rm G}-cj)/\kappa.
\tag{6}
$$
分母仅(2)中的单位；没有除 $\delta,B-C,F$ 或其它新头。

## 3. 三个偶低源的准确三角恢复

原完整身份为
$$
P_0=m^3-\frac{g n}{2},
$$
$$
\frac{E_0}{2}=\frac{n(1+2m)}2-2m^2-M+2mF,
$$
$$
2N_0=-h_m M+2V(F-z)+\Lambda.
\tag{7}
$$
定义
$$
n_*=\frac{2m^3}{g},\quad
z_*=-\frac{mh_me}{g},\quad
V_*=\frac{m^2h_m}{g},
$$
$$
M_*=2mF+V_*(m-2),
$$
$$
\Lambda_*=\frac{2mh_m^2}{g}F+
\frac{m^2h_m^2(m^2-5m+2)}{g^2}.
\tag{8}
$$
这里F仍是原自由坐标，不被当成单位。

设 $\delta_n=n-n_*,\delta_M=M-M_*,\delta_\Lambda=\Lambda-\Lambda_*$。未取这三项商的完整差为
$$
\boxed{\delta_n=-\frac{2P_0}{g},\qquad
\delta_M=\frac{1+2m}{2}\delta_n-\frac{E_0}{2},}
$$
$$
\boxed{
\delta_\Lambda=2N_0+h_m\delta_M
-\delta_n(2V_*-F+z_*-\delta_n).}
\tag{9}
$$
最后一式保 $\delta_n^2$，因为
$$
V=V_*-\delta_n/2,\qquad z=z_*-\delta_n.
$$
它们也反向给三个原来源，所以是普通理想等式
$$
(P_0,E_0,N_0)=(\delta_n,\delta_M,\delta_\Lambda).
\tag{10}
$$

下面 $\sigma_0$ 严格按 $n,M,\Lambda$ 的顺序恢复到(8)。a,c,p,trace、D、d、F和五行都按(6)随动。所有原源的 $\sigma_0$ 差由第8节有限规则回填。

## 4. 原odd三行化为两次一次恢复和完整乘积

原三条odd行仍是
$$
\frac23P_1=2V\nu-h_mW,
$$
$$
\frac12E_1=(2F+2z-3m)\nu+(m+1)W-(bBw+cCr),
$$
$$
\begin{aligned}
N_1-\frac{\nu E_0}{2}={}&
2zm\nu-e(bBw+cCr)
+(-F-z/2+V)W+\frac{\Lambda}{2}(w+r).
\end{aligned}
\tag{11}
$$
原 $\nu E_0/2$ 始终保在未恢复式中。

置
$$
\alpha=\frac{g}{2m^2}=\frac{h_m}{2V_*},\qquad
\delta_\nu=\nu-\alpha W.
$$
完整P1差为
$$
\boxed{\frac23P_1=2V_*\delta_\nu-\delta_n\nu.}
\tag{12}
$$
所以 $\delta_\nu$ 的原普通来源只需旧 $V_*$ 逆。

令
$$
A_F=2F+2z-3m,\qquad A_F^*=2F+2z_*-3m,
$$
$$
D_E=\delta_n[\alpha(A_F^*-2n_*-2\delta_n)+m+1]-\delta_M.
$$
由字面二点恒等式
$$
n(bBw+cCr)-MW=bc(B-C)(w-r)
$$
及(8)，有未取偶低源商的完整返回
$$
\boxed{
\mathcal E:=bc(B-C)\delta+h_mV_*W
=nA_F\delta_\nu+D_EW-\frac n2E_1.}
\tag{13}
$$
没有反 $B-C$ 或 $\delta$。

现在在准确 $\sigma_0$ 环内写原标签，令 $n=n_*,z=z_*,V=V_*,\Lambda=\Lambda_*$。设
$$
T_\nu=2zm-eA_F^*.
$$
直接从(11)减去E1和P1的上述误差，得到
$$
\boxed{
\mathcal N:=\Lambda(c-b)\delta+2z^2W
=2n\left(N_1-\frac e2E_1-T_\nu\delta_\nu\right).}
\tag{14}
$$
为核常数消去，减源后W系数为
$$
\frac{h_m^2(m-2F)}{2m^2}.
$$
乘 $2n$ 并与 $\Lambda(w+r)$ 合并时，
$$
2\Lambda+\frac{nh_m^2(m-2F)}{m^2}=2z^2
\tag{15}
$$
由(8)字面成立，F项完全消去。

定义未付的新头
$$
\Psi=g\ell(c-b)-2e^2(B-C).
\tag{16}
$$
因为 $2z^2/(h_mV)=2e^2/g$，完整正反身份是
$$
\boxed{
\Psi\delta=\frac{g}{bc\,h_mV}
\left(h_mV\,\mathcal N-2z^2\mathcal E\right),}
$$
$$
\boxed{
\mathcal N=\frac{2z^2}{h_mV}\mathcal E+\frac{bc}{g}\Psi\delta.}
\tag{17}
$$
全部系数仅使用(2)的旧单位。

由(12)–(17)，在 $\sigma_0$ 环中
$$
\boxed{
(P_1,E_1,N_1)=(\delta_\nu,\mathcal E,\Psi\delta).}
\tag{18}
$$
令
$$
W_*=-\frac{bc(B-C)}{h_mV}\delta,\qquad \nu_*=\alpha W_*.
\tag{19}
$$
$\mathcal E/(h_mV)=W-W_*$，而
$\nu-\nu_*=\delta_\nu+\alpha(W-W_*)$。因此原六个低来源严格化为五个有已付系数的一次恢复和 $\Psi\delta$。

(18)保乘积的整个交厚度。它不把 $\Psi$ 或 $\delta$ 付成单位，也不把两个零面仅按reduced点集拼接。原full15的其余九个来源继续由同五行运输。

## 5. delta=0整面的真实P2一次恢复

现只研究准确整面 $\delta=w-r=0$，不预先排除该面。

由(13)、旧 $h_mV,n$ 与(6)(12)，普通得到
$$
W=\nu=w=r=q=0.
\tag{20}
$$
特别真实 $T_1=-2p\epsilon$ 仍保留；不能因simple一次值为零就删去整行。

在(20)及三偶低源商内，设
$$
H=b h_{\rm G}+cj,\qquad d_2=ap+\kappa s+H.
$$
完整外Taylor二次系数满足
$$
\boxed{
\frac{2\kappa}{3}P_2
=-h_m\kappa H+2V\kappa d_2-6mz^2.}
\tag{21}
$$
其中 $DP(T_0)[T_2]$ 的曲率项为 $-3m\kappa p^2$，
$\tfrac12D^2P(T_0)[T_1,T_1]$ 另给 $-6m\kappa p^2$；
两项合并才给(21)中的 $-6mz^2$。未将后者漏掉。

代入实际
$$
\kappa H=M-an-2\Lambda,\qquad
\kappa d_2=2F-am-M
$$
时，a的系数为
$$
a(h_m n-2Vm)=a(gn-2m^3)=0
$$
于原 $P_0$ 商。余式为
$$
4VF-(h_m+2V)M+2h_m\Lambda-6mz^2.
$$
使用(8)后，其F系数为 $6mh_m^2e/g$，常数为
$-m^2h_m^2e(4m^2+13m-6)/g^2$。故准确有
$$
\boxed{
\frac{2\kappa}{3}P_2=
\frac{mh_m^2e}{g}
\left[6F-\frac{m(4m^2+13m-6)}g\right].}
\tag{22}
$$
定义
$$
F_\delta=\frac{m(4m^2+13m-6)}{6g}.
$$
一次恢复差是
$$
\boxed{F-F_\delta=\frac{\kappa g}{9mh_m^2e}P_2}
\tag{23}
$$
在前述准确恢复商中成立。所有未取该商的误差由(9)(12)(13)(20)和第8节回填。没有反 $F$、$4m^2+13m-6$ 或任何新的m头。

随后全部已恢复偶量为
$$
n=\frac{2m^3}{g},\quad a=1-n,\quad
z=-\frac{mh_me}{g},\quad V=\frac{m^2h_m}{g},
$$
$$
M=n x_0,\qquad x_0=\frac{5m-1}{3},
\qquad
\Lambda=\frac{m^3h_m^2(7m-2)}{3g^2}.
\tag{24}
$$
$7m-2$ 和 $\Lambda$ 可以为零；未删这些纤维。

## 6. 两simple真实mean给首一二次，保两个根

置
$$
X=B-C,\quad d_b=c-b,\quad c=n-b,\quad
B=x_0+\frac c n X,\qquad C=x_0-\frac b n X,
\quad \ell=\frac{\Lambda}{bc}.
\tag{25}
$$
旧 $n,b,c$ 支付这个准确可逆坐标变化；没有反X或 $c-b$。两个真实simple位置始终区分。

其余真实Gram恢复为
$$
p=z/\kappa,\quad q=w=r=\nu=0,
$$
$$
h_{\rm G}=(B-a-c\ell)/\kappa,\qquad
j=(C-a-b\ell)/\kappa,
$$
$$
d_2=(2F_\delta-am-M)/\kappa,\qquad
s=(d_2-ap-bh_{\rm G}-cj)/\kappa.
\tag{26}
$$

同一实际trace和D全部随这些式子恢复，$\kappa$仍保为原top权，不选平方根。

由完整 $e-2Dd-2d^2+4Fd$ 的B、C坐标，字面得到
$$
\boxed{
E_B=-2B^2+(4F_\delta-2e)B+ah_m+2M-4F_\delta
+c\ell(\ell+2e-2C),}
$$
$$
\boxed{
E_C=-2C^2+(4F_\delta-2e)C+ah_m+2M-4F_\delta
+b\ell(\ell+2e-2B).}
\tag{27}
$$
例如 $(Dd)_B=m(B-c\ell)+\kappa d_2+c\ell C$；
这保完整simple交项。

定义仅由(24)及 $F_\delta$ 给定的标量
$$
E_{\rm cst}
=n[-2x_0^2+(4F_\delta-2e+2n)x_0+ah_m-4F_\delta]
+4\Lambda(e-x_0).
\tag{28}
$$
用
$$
bB^2+cC^2=nx_0^2+\frac{bc}{n}X^2,\qquad
B+C=2x_0+\frac{d_b}{n}X
$$
相加(27)，得
$$
bE_B+cE_C
=-\frac{2bc}{n}X^2-\frac{2\Lambda d_b}{n}X
+2\Lambda\ell+E_{\rm cst}.
$$
因此真正原首一二次为
$$
\boxed{
Q_X=X^2+\frac{\Lambda d_b}{bc}X
-\frac{n\Lambda\ell}{bc}
-\frac{nE_{\rm cst}}{2bc}
=-\frac n{2bc}(bE_B+cE_C).}
\tag{29}
$$
它只使用原已付单位，不反任何norm或判别式。

在
$$
\mathcal B=
\mathbb Q[m,b,\kappa,(mgh_me\,b\,c\,\kappa)^{-1}],
\qquad c=2m^3/g-b,
\tag{30}
$$
中，$Q_X$ 真首一二次。因此
$$
\mathcal B[X]/(Q_X)
$$
在基 $(1,X)$ 上自由秩二。这是保全全部X根、$X=0$、$c-b=0$、
$\Lambda=0$ 和全部nil的必要环境，不是选根或只保generic点。

实际germ和固定K的其它旧单位及原关系可继续作基扩张或附加条件；
本结论不把物理位置自由化，也不声称完整来源商本身自由秩二。

## 7. 完整十五来源的反向标签与N2两项

在上述恢复模型中，实际零标签是
$$
P_0,\ P_1,\ P_2,\ N_0,\ N_1,\ E_0,\ E_1.
\tag{31}
$$
其余八原值
$$
P_B,P_C,N_2,N_B,N_C,E_2,E_B,E_C
$$
都必须由(3)(26)及完整原P/N/mean重新形成；不能用短必要式替换。

(29)有明确反向原标签
$$
E_B=-\frac{2c}{n}Q_X-\frac c b E_C.
\tag{32}
$$
所以准确原剩余理想为
$$
\boxed{
(Q_X,P_B,P_C,N_2,N_B,N_C,E_2,E_C),}
\tag{33}
$$
在首一二次环境中仍保七个实际来源
$P_B,P_C,N_2,N_B,N_C,E_2,E_C$ 的两个完整余式坐标。

特别在(20)的准确图中，
$$
N_2=B_N(T_0,T_2)+N(T_1),\qquad
N(T_1)=2\kappa p^2(n-F).
\tag{34}
$$
若记 $J=bB h_{\rm G}+cCj$，直接保完整D项给
$$
\boxed{
\begin{aligned}
N_2={}&3(m-F-z/2)\kappa p^2-eJ+(V+z-F)H\\
&+[-V-2mz-M+2Fm]d_2+\frac{\Lambda}{2}(h_{\rm G}+j).
\end{aligned}}
\tag{35}
$$
这里 $H=b h_{\rm G}+cj$。例如
$$
\tau(T_0DT_2)=nd_2+(2z-n)H+z\kappa p^2+\Lambda(h_{\rm G}+j),
$$
$$
\tau(dT_2)=(m+z)d_2-mH+J.
$$
与完整二次polar一起展开才得到(35)。这保(34)的两项，未借此前任何 $u=0$ 或 $u=v=0$ 图中的条件公式。

## 8. 未恢复原环的有限ordinary费用与剩余范围

固定恢复顺序为：

1. 共边规范 $u=v=1$；
2. (9)恢复n、M、Lambda；
3. (12)(13)恢复nu、W，保完整 $\Psi\delta$；
4. 在当前整面另加 $\delta=0$，由(6)恢复w、r、q；
5. (23)恢复F；
6. (25)只是旧n单位下的可逆B/C坐标变化。

每一步a,c,p,q,s、trace、D、d、F和所有原行均按定义随动。
尤其(11)的 $\nu E_0/2$ 并不因写出后继星值而遗漏。

对任一有限原表达式，用逐坐标telescoping
$$
H-H^*=\sum_i(H^{(i-1)}-H^{(i)}),
$$
$$
X^k-Y^k=(X-Y)\sum_{j=0}^{k-1}X^{k-1-j}Y^j,
$$
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),\quad
U^{-1}-U_*^{-1}=-\frac{U-U_*}{UU_*}
\tag{36}
$$
返回完整有限差商。前五次的差分别由已显示原来源返还；
没有反任一差或未付头。

旧单位的星值也有准确付款：实际单位U与恢复U*的差属于先前原来源，
故将原逆证书按(36)回填即可，不把某个新参数分母暗作一般单位。
任何有限负幂最终以
$$
1-(e_UU)^N=(1-e_UU)\sum_{j=0}^{N-1}(e_UU)^j
\tag{37}
$$
返回原ordinary式。

统一Gram除以v时，所有P/N原值乘 $v^{-3}$，mean乘 $v^{-2}$，
trace和local参数保持。实际 $u-v$ 的差按(36)返回，故上述结论确属同原等基边图。无穷位置、原germ尺度和其余物理K关系始终保留。

本篇的两个新增接口是完整odd乘积(18)以及整 $\delta=0$ 面的首一二次与七个原剩源(29)(33)。尚未证明两乘积因子任一为单位，尚未排空 $\delta=0$ 或整个等基边图。任何后继若使用这个新必要环境，仍须保全部七源、原物理K关系和所有原厚度。
