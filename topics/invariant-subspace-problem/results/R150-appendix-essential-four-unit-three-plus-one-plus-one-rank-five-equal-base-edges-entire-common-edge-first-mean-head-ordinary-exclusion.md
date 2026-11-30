# R150：311相等基边整面中首均值等于共同边的普通排除

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。  
日期：2026-11-30（UTC）。  
纯证明：零研究数学执行、零导入、零AST、零pilot。

## 1. 准确原范围和新结论

仍在原全单位rank $H_5$、支撑 $3A+B+C$、实际固定 $K$ 的完整普通理想 $I=I_{311}$ 中。两个simple点真实区分，local块为 $\mathscr R[\epsilon]/(\epsilon^3)$。记
$$
m_{\rm raw}=\kappa p+bu+cv,\qquad \tau=(a,0,\kappa;b;c),\qquad a+b+c=1.
$$
只考虑完整相等基边面 $u=v$。本篇新结论为
$$
\boxed{1\in(I,u-v,m_{\rm raw}-v).}
\tag{1}
$$
即 $m_{\rm raw}-v$ 在整个原 $u=v$ 商中是普通单位，保所有nil和原位置厚度。

不假定 $p,w,r,F$ 或 $2m_{\rm raw}-v$ 为单位。本证明不使用4134单边零面计算，也不占用另一路 $2m_{\rm raw}-v=0$ 面。

已有来源：

1. [原十五源和完整Frobenius环境](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-fifteen-source-recovery-and-monic-six-dimensional-environment.md)，blob **e75f291baea3e8b5fa317966a8672289845d81d4**。
2. [4117整个双基边零面ordinary排除](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-common-N2-Norm-all-eta-fields-entire-ordinary-exclusion.md)，blob **ac18a09944ce377b2019d92b484e5db966293bff**，这里只取 $1\in(I,u,v)$。
3. [全射影三jet的原普通单位来源](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-one-base-edge-zero-opposite-unit-entire-curvature-zero-exclusion.md)，blob **f7283f7f35985b62532ef9126d1a6f0af9806025**，仅使用其§2(8)未取 $p,u$ 商的三角jet运输和§4.1(16)–(17)的全射影 $(p,q,s)=(1)$。不使用该文任何单边条件排除。
4. [相等基边零首均值头的原排除](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-equal-base-edges-entire-zero-first-mean-head-ordinary-exclusion.md)，canonical **eb4e75ca1e3534f0e2bcb69251ea8e48dc7844b9**。本篇证明(1)不需借其新 $m_{\rm raw}$ 单位；第6节仅接其已证明的后继范围。

这与旧 $u=v=0$、$u=0/v$ 为单位、或一般曲率jet分类不同。当前原接口新增的是整个 $u=v,m_{\rm raw}=v$ 厚面。

## 2. 共同边归一和真实五行

由旧 $1=J+A u+B v$，在 $u=v$ 面上有
$$
1=J+A(u-v)+(A+B)v.
\tag{2}
$$
因此共同边 $v$ 有原ordinary逆。只将原Gram乘 $v^{-1}$，取 $u=v=1$；不取平方根，trace和local参数不变。

本节以后 $m=m_{\rm raw}/v$，$p,q,s,w,r,h_{\rm G},j,\ell$ 均指同一Gram除以 $v$ 后的真实项。完整五行为
$$
\begin{aligned}
T_0&=(p\epsilon^2;1;1),\\
T_1&=(-2p\epsilon+q\epsilon^2;w;r),\\
T_2&=(p+q\epsilon+s\epsilon^2;h_{\rm G};j),\\
T_B&=(1+w\epsilon+h_{\rm G}\epsilon^2;0;\ell),\\
T_C&=(1+r\epsilon+j\epsilon^2;\ell;0).
\end{aligned}
\tag{3}
$$
这里 $T_1$ 的 $-2p\epsilon$ 与 $T_2$ 的真实曲率常数都保留。

置
$$
n=b+c,\quad a=1-n,\quad z=\kappa p,\quad m=z+n,\quad
W=bw+cr,\quad \nu=\kappa q+W,
$$
$$
D1=(m+\nu\epsilon+d_2\epsilon^2;B;C),\quad
B=a+\kappa h_{\rm G}+c\ell,\quad C=a+\kappa j+b\ell,
$$
$$
d_2=ap+\kappa s+b h_{\rm G}+cj,\qquad M=bB+cC,\qquad
V=m^2-\frac n2.
\tag{4}
$$
所有 $D1,F$ 均从原 $D$ 和同一trace形成。

写 $H=b h_{\rm G}+cj$。由(4)逐项有
$$
M=an+\kappa H+2bc\ell,
$$
$$
2F=am+\kappa d_2+M
=a(m+z-n)+\kappa^2s+2M-2bc\ell.
$$
因为 $m=n+z$，得到未取任何原源商的精确式
$$
\boxed{F=az+\frac{\kappa^2s}{2}+M-bc\ell.}
\tag{5}
$$
没有在这里假定 $F$ 非零。

## 3. 三个完整原来源，无丢失trace或D项

原形式为
$$
P(X)=\frac12\tau X^3-\frac32\tau X\,\tau X^2+(\tau X)^3,
$$
$$
N(X)=\frac12\tau((D1-F1)X^2)
-\tau X\,\tau((D1)X)+F(\tau X)^2+\frac14\tau(XDX).
\tag{6}
$$

从真实(3)有
$$
\tau T_0=m,\quad \tau T_0^2=\tau T_0^3=n,\quad
\tau T_1=\nu,\quad \tau(T_0T_1)=\tau(T_0^2T_1)=W.
$$
故完整原常数与一次最高式为
$$
\boxed{P_0=m^3-\frac{(3m-1)n}{2},}
$$
$$
\boxed{\frac23P_1=2V\nu+(1-2m)W.}
\tag{7}
$$
$P_1$ 是原外Taylor的一次系数，没有把local nilpotent次数混作外Taylor阶数。

对真实 $N_0=N(T_0)$，直接保
$$
\tau((D1)T_0)=mz+M,\qquad
DT_0=zT_0+bT_B+cT_C,
$$
$$
\tau(T_0DT_0)=2nz+2bc\ell,\qquad
\tau((D1-F1)T_0^2)=M-Fn.
$$
因此
$$
\boxed{
N_0=\frac{1-2m}{2}M+(F-z)V+\frac{bc\ell}{2}.}
\tag{8}
$$
最后 $bc\ell/2$ 是完整实际 $D$ 项的一部分；不能删去。

## 4. 不取m=1商的完整三条ordinary差

令
$$
e=m-1,\qquad h_m=2m-1,\qquad
\delta=e(2m+1)+z.
$$
由 $n=m-z$，
$$
2V=1+\delta,\qquad
2V+1-2m=e h_m+z.
\tag{9}
$$
这些是字面多项式身份。

首先(7)的 $P_0$ 给
$$
2P_0=(3m-1)z+m e h_m.
$$
因 $3m-1=2+3e$，有
$$
\boxed{z=P_0-\frac e2(3z+m h_m).}
\tag{10}
$$
不需要反 $3m-1$。

再将 $\nu=\kappa q+W$ 代入(7)，用(9)，得到
$$
\boxed{
\frac23P_1-\kappa q
=e[(2m+1)\kappa q+h_mW]+z(\kappa q+W).}
\tag{11}
$$
这条没有反 $2V$、$W$ 或任何odd头。

最后把(5)代入(8)。因为 $F-z=-nz+\kappa^2s/2+M-bc\ell$，有
$$
4N_0=(1+\delta)\kappa^2s
+2(eh_m+z)M-4Vnz-2\delta bc\ell.
$$
准确全误差为
$$
\boxed{
\begin{aligned}
4N_0-\kappa^2s={}&
e[(2m+1)(\kappa^2s-2bc\ell)+2h_mM]\\
&+z[\kappa^2s-2bc\ell+2M-4Vn].
\end{aligned}}
\tag{12}
$$
(10)–(12)未先置 $p,q,s$ 为零，也未把未取商的 $F,M,D1$ 固定成特化值。

令
$$
L_z=-\frac{3z+m h_m}{2},\qquad
M_q=(2m+1)\kappa q+h_mW,\qquad N_q=\kappa q+W,
$$
$$
M_s=(2m+1)(\kappa^2s-2bc\ell)+2h_mM,\qquad
N_s=\kappa^2s-2bc\ell+2M-4Vn.
$$
则三条直接给
$$
\begin{aligned}
p&=\frac{P_0+eL_z}{\kappa},\\
q&=\frac{2P_1/3-P_0N_q-e(M_q+L_zN_q)}{\kappa},\\
s&=\frac{4N_0-P_0N_s-e(M_s+L_zN_s)}{\kappa^2}.
\end{aligned}
\tag{13}
$$
这已经是全厚度普通理想成员式：
$$
(p,q,s)\subset(P_0,P_1,N_0,e).
\tag{14}
$$
唯一出现的非常数逆是原trace单位 $\kappa$。

## 5. 真实全射影三jet单位给普通1

已刊f728的引用范围在取 $p,u$ 商之前。其实际三角运输为
$$
p=\sigma_0\gamma^2\lambda^2 f,\quad
q=\sigma_0\gamma^2\lambda^3q_b-\theta_qp,\quad
s=\sigma_0\gamma^2\lambda^4s_b+2\beta_Aq+\theta_sp,
\tag{15}
$$
其中 $\sigma_0,\gamma,\lambda$ 是同原物理chart中的旧单位。有限位置的原section满足
$$
f(\alpha)=\alpha^2(\alpha-2)(\alpha+6),\quad
q_b=-\frac12f'(\alpha),\quad s_b=54-24\alpha-12\alpha^2,
$$
$$
864=16s_b+(\alpha+2)(16-14\alpha-3\alpha^2)q_b
-2(\alpha+2)(3\alpha+11)f.
\tag{16}
$$
在无穷chart，原第二jet配对常数为 $-8$。该旧文的全射影普通glue已据此给
$$
1=A_p p+A_q q+A_s s
\tag{17}
$$
的同原单位环证书。这里引用整个ordinary证书，而非只列四个曲率根；不会从某一有限chart遗漏无穷或双厚度。

将(13)逐项代入(17)，给显式组合
$$
\begin{aligned}
1={}&
P_0\left(\frac{A_p-A_qN_q}{\kappa}-\frac{A_sN_s}{\kappa^2}\right)
+\frac{2A_q}{3\kappa}P_1+\frac{4A_s}{\kappa^2}N_0\\
&+e\left[
\frac{A_pL_z-A_q(M_q+L_zN_q)}{\kappa}
-\frac{A_s(M_s+L_zN_s)}{\kappa^2}\right].
\end{aligned}
\tag{18}
$$
所以规范 $u=v=1$ 图中有
$$
1\in(I,e).
\tag{19}
$$
所有项是完整普通乘子，允许系数本身含 $p,q,s$；不需要因此逆某个低变量，也不作根或约化点选择。

## 6. 原u−v误差、v尺度和后继边界

在未归一原环，完整原 $P_0$ 还有一个可直接显示的全差：
$$
\boxed{
\begin{aligned}
2P_0={}&v(3m_{\rm raw}-v)\kappa p
+m_{\rm raw}(m_{\rm raw}-v)(2m_{\rm raw}-v)\\
&+bu(u-v)(u+v-3m_{\rm raw}).
\end{aligned}}
\tag{20}
$$
这由原 $T_0=(p\epsilon^2;u;v)$ 的完整三矩直接展开，未取 $u=v$。

其它原式从 $u=v$ 商升回未取商原环，采用字面有限差商：
$$
H(u,\ldots)-H(v,\ldots)
=(u-v)\sum_{j\ge1}H_j(\ldots)\sum_{k=0}^{j-1}u^{j-1-k}v^k
\tag{21}
$$
对每一个有限多项式；乘积与原单位逆的差依次用
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),\qquad
U^{-1}-U_*^{-1}=-\frac{U-U_*}{UU_*}.
\tag{22}
$$
这同时运输trace、$D1$、$D$ 和 $F$，不只改变五行。

原Gram除以 $v$ 后，$P_0,P_1,N_0$ 均乘 $v^{-3}$；
$p,q,s$ 各乘 $v^{-1}$，trace $\kappa$ 不变；
$e=(m_{\rm raw}-v)/v$。用(2)的原逆将这些有限负幂全部清回。若
$1=e_vv+J_v+A_v(u-v)$，则以 $e_v$ 替换 $v^{-1}$，
任意幂的误差由
$$
1-(e_vv)^n=(1-e_vv)\sum_{k=0}^{n-1}(e_vv)^k
\tag{23}
$$
有限返回。对(17)的其它原旧单位同样处理。

于是(18)完整下降为(1)，没有只在域上或点集上成立的步骤。

在已刊零首均值头结果的准确等基边范围中，
$m_{\rm raw}$ 和 $3m_{\rm raw}-v$ 已付；本篇再付
$m_{\rm raw}-v$。因此(20)模原源及 $u-v$ 给
$$
v(3m_{\rm raw}-v)\kappa p
=-m_{\rm raw}(m_{\rm raw}-v)(2m_{\rm raw}-v).
\tag{24}
$$
两侧已付系数说明
$
(p)=(2m_{\rm raw}-v)
$
在这一等基边原商中成立。单独的(1)尚不支付另一整头；下一节明确接入其独立原证书。

整个 $u=v$ 的其余mean、P/N、高阶系数及同K位置仍保留。
本篇未改变任何既登记FIRST来源、支持、目标或预算，亦未增加数学调用。


## 7. 接整半均值头的独立证书，支付整个等边曲率

[整半首均值面原ordinary排除](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-equal-base-edges-entire-half-first-mean-head-ordinary-exclusion.md)，canonical **0506c742ae3a09bf9d760d58cac5105d1dc5b322**，由完整两simple的P/mean和原P2给
$$
1\in(I,u-v,2m_{\rm raw}-v).
$$
其证明不使用本篇的mraw−v付款，因此没有循环依赖。

现于整个等边原商，零首均值稿、本篇(1)、整半均值稿分别支付
$$
m_{\rm raw},\qquad m_{\rm raw}-v,\qquad 2m_{\rm raw}-v.
$$
置实际已付单位
$$
U=m_{\rm raw}(m_{\rm raw}-v)(2m_{\rm raw}-v),\qquad
H_{\rm eq}=bu(u-v)(u+v-3m_{\rm raw}),
$$
以及
$$
p^\#=-\frac{v(3m_{\rm raw}-v)\kappa}{U}.
$$
完整未等边的原(20)字面给
$$
\boxed{1=p\,p^\#+\frac{2P_0-H_{\rm eq}}{U}.}
\tag{25}
$$
U的逆按三份原普通证书的有限负幂规则下降；Heq保完整u−v倍。因此
$$
\boxed{p\text{ 在 }I+(u-v)\text{ 的整个原商中为普通单位。}}
$$
这里仍不支付一般311中的p，也不从p非零推出q、s、F、w或r的逆。真实曲率、所有位置及nil都保留，完整等边图的其余原相容继续。
