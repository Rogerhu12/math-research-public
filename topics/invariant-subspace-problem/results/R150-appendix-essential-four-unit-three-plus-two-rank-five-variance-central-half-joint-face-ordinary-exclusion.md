# R150：全单位3+2的方差与中央半值共同零面完整普通排除

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**纯证明；零数学执行、零导入、零试算。** 在原rank H=5、准确3+2、同一L两块均为单位的图中，沿已付u单位及完整自由二次扩张的规范化，记
$$
x=p+b+v,\qquad A=x^2-b/2-v.
$$
本篇证明
$$
\boxed{1\in(I_{3+2},A,2x-1).}
\tag{1}
$$
因此第一条原奇jet线性式的两个头 \(2A,1-2x\) 在同一个原商中共同生成单位理想。本篇没有分别反演这两个头，也没有排空一般3+2。

## 1. 同一原模型与真实六列Gram来源

依赖：

- [原3+2模型及整个u0闭面](R150-appendix-essential-four-unit-three-plus-two-rank-five-original-model-and-base-pairing-zero-exclusion.md)，blob **d51149dbee013d4d03ed02ff8f54c88de46865aa**，3972主提交 **f513342b42a74da88332712f20b2e59df1a79504**；
- [一般七参数原恢复与三条奇jet线性式](R150-appendix-essential-four-unit-three-plus-two-rank-five-seven-parameter-original-recovery-and-three-odd-jet-linear-identities.md)，blob **1b39e715cf43c8362f58e21fa7edca657a7eebb4**；
- [固定原K与真实曲线jet](R150-appendix-classification-of-isotropic-length-three-curve-jets.md)，blob **303ee02c675847995792a0c174d2312b88bd181c**。

沿前稿完整自由扩张 \(\rho^2=\kappa\)，保留两基 \(1,\rho\)，并按原u单位规范化。trace与五列Gram为
$$
\tau=(a,0,1;\ b,1),\quad a+b=1,\qquad
G=
\begin{pmatrix}
0&0&p&1&v\\
0&-2p&q&w&r\\
p&q&s&h&j\\
1&w&h&0&0\\
v&r&j&0&k
\end{pmatrix}.
\tag{2}
$$
记 \(I\) 为同一原条件在这完整规范化环中的扩张。P0/P1/P2、两个B最高值，N0/N1及E0/E1/E2等标签均沿前稿的真实jet系数字典。

本篇还用一个与P/N无关的真实几何普通单位：
$$
\boxed{I_4(G)=(1),}
\tag{3}
$$
其中 \(I_4\) 指全部四阶子式理想，不是假定五阶Gram行列式非零。

为完整支付(3)，在第五列 \(B_1\) 后接同一原曲线/同一L的实际 \(B_2\) divided jet，得到六列
\[
A_0,A_1,A_2,B_0,B_1,B_2.
\]
A、B有限时，原有理正规曲线六列的confluent Vandermonde行列式是
\((B-A)^9\) 乘实际参数leading尺度及
\(L(A)^{-3}L(B)^{-3}\)，均为原单位。前稿的参数换元、top权规范化只作可逆三角列运输。包含无穷远的标准图中同一结论由齐次不同点括号及非零图坐标给出；A≠B保持其单位，不删位置面。

因此真实六列矩阵V可逆。令
$$
\widetilde G=u^{-1}V^{\mathsf T}KV
=\begin{pmatrix}G&z\\z^{\mathsf T}&g\end{pmatrix}.
$$
原 \(\det K=-25600\)，故
$$
\det\widetilde G=u^{-6}(\det V)^2\det K
$$
是已付几何单位。未经任何逆G操作的恒等式为
$$
\det\widetilde G=g\det G-z^{\mathsf T}\operatorname{adj}(G)z.
\tag{4}
$$
伴随矩阵的各项都是四阶子式，\(\det G\) 也按任一行展开在其理想内。将(4)除真实非零六列行列式，便给(3)的普通有限线性组合。没有只用残域上的rank下界。

## 2. 准确共同零面上的原恢复

令
$$
J=I+(A,2x-1).
\tag{5}
$$
先在准确商J中计算，最后返回普通标签。前稿P0的多项式恢复直接给
$$
a=b=\tfrac12,\qquad p=v=0.
\tag{6}
$$
E0/N0的完整线性恢复随后给
$$
k=0,\quad D=h+\tfrac12,\quad
j=F-\frac D2,\quad
M=F-\tfrac14=j+\frac h2,\quad s=0,
$$
$$
\ell=q+\frac w2+r.
\tag{7}
$$
这些等式均是原P0/E0/N0及(5)的普通线性或有限差商结果；不取这些关系的根式。

所以五列实际Gram在J商中为
$$
G=
\begin{pmatrix}
0&0&0&1&0\\
0&0&q&w&r\\
0&q&0&h&j\\
1&w&h&0&0\\
0&r&j&0&0
\end{pmatrix}.
\tag{8}
$$
将 \(A_1\) 换成 \(A_1-wA_0\)，将 \(A_2\) 换成
\(A_2-hA_0\)，再按 \(A_0,B_0,A_1,A_2,B_1\) 排列。这是行列式为单位的真实合同变换，给
$$
G\sim
\begin{pmatrix}0&1\\1&0\end{pmatrix}
\oplus J_3,\qquad
J_3=\begin{pmatrix}0&q&r\\q&0&j\\r&j&0\end{pmatrix}.
\tag{9}
$$
Cauchy–Binet的有限式及逆合同变换保持子式理想；在(9)中全部四阶子式理想恰是 \(I_2(J_3)\)。故(3)成为
$$
\boxed{I_2(J_3)=(1)\pmod J.}
\tag{10}
$$

## 3. 所用原来源的完整低式

在(6)–(7)的准确商中，前稿三奇jet式及直接二阶展开给
$$
\boxed{N_1=-jr,\qquad
P_2=\tfrac32(q^2-r^2),}
\tag{11}
$$
$$
\boxed{\frac{E_1}{2}=(2j+h-1)q+2jr,}
\tag{12}
$$
$$
\boxed{E_2=4j^2-4q^2-6qr-2r^2-3qw.}
\tag{13}
$$
为明确(13)没有省略原 \(\mathsf Dd\) 或 \(d^2\)，本面上
$$
(e_{\rm quad})_2=\frac{w^2}{2}+h+2j+2wr,
$$
$$
(\mathsf Dd)_2=\ell q+\frac{Dh}{2}+Dj+jh,\qquad
(d^2)_2=M+\ell^2.
$$
配 \(F=j+D/2,\ M=j+h/2,\ \ell=q+w/2+r\)，原
\(E_2=(e_{\rm quad})_2-2(\mathsf Dd)_2-2(d^2)_2+4FM\)
完整合并即为(13)。

原P2是
\([t^2]P(T_0+tT_1+t^2T_2)\)，保留T2。此面
\(T_0=(0,1)\)、\(T_1=(q\epsilon^2,w+r\delta)\)、
\(T_2=(q\epsilon,h+j\delta)\)；
完整P2展开后为
$$
\tfrac32\{\ell^2-\ell w-2\ell r+w^2/4+wr\}
=\tfrac32(q^2-r^2),
$$
给(11)。

再令 \(y=h-\tfrac12=D-1\)。两个B块真实最高来源是
$$
\boxed{P_B=y^3-\frac32(1/2+w^2)y-\frac14,}
\tag{14}
$$
$$
\boxed{P_{B,1}
=3\{y^2-(1/2+w^2)/2\}j-3ywr.}
\tag{15}
$$
这里 \(T_B=(1+w\epsilon+h\epsilon^2,0)\)、
\(T_{B,1}=(r\epsilon+j\epsilon^2,0)\)，
而P对公共常数平移不变。减去TB的公共常数1之后，其中心trace为y；一阶中心trace为j，正给(14)–(15)。P_B,1是原first jet，不是单独P(T_B,1)。

## 4. 先完整关闭j0面，不反演未知零头

暂在 \(J+(j)\) 中工作。由(9)–(10)，
$$
I_2(J_3)=(q^2,qr,r^2)=(1).
\tag{16}
$$
而(11)给 \(q^2=r^2\)。若
\(1=A_0q^2+A_1qr+A_2r^2\) 是(16)的实际普通组合，
则
$$
1=r\{(A_0+A_2)r+A_1q\}+\frac23A_0P_2.
\tag{17}
$$
因此r在这个准确条件商中为普通单位。由 \(q^2=r^2\)，q也为普通单位；例如若 \(rR=1\)，则 \(q(qR^2)=1\) 在同商成立。

于是(12)付
$$
h=1.
\tag{18}
$$
此时 \(y=1/2\)，(15)变为
$$
P_{B,1}=-\frac32wr.
$$
原r单位付w=0，随后(14)直接给
$$
P_B=-\frac12.
\tag{19}
$$
非零有理常数普通返回1，故
$$
\boxed{1\in J+(j).}
\tag{20}
$$
(17)的两个条件逆只在本面使用，均已给出原子式普通付款；没有把r或q全局反演。

## 5. 原平方厚度及四次幂完成共同零面

从(20)取得一个普通恒等式
$$
1=J_0+jV,\qquad J_0\in J.
\tag{21}
$$
所以j在J商中为单位。(11)的原N1随后给r=0，原P2给
$$
q^2=0.
\tag{22}
$$
本步保留q的平方厚度，不能把q删为零。

记
$$
R_E=E_2+4q^2+6qr+2r^2=4j^2-3qw.
$$
由已付r=0和(22)，有 \(R_E\in J\)。完整四次普通恒等式是
$$
\boxed{16j^4=R_E(R_E+6qw)+9q^2w^2.}
\tag{23}
$$
因此 \(j^4\in J\)。将(21)的真实单位代表代入
\(1-j^4V^4=J_0\{1+jV+(jV)^2+(jV)^3\}\)，便返回
$$
1\in J.
\tag{24}
$$
这证明(1)，包括所有nil厚度。

以上每个准确取商的式子均来自原有限多项式乘法。未取商误差由前稿的P0/E0/N0三角坐标恒等式和有限差商回填。原四阶子式普通单位则由(4)提供实际系数。因此整个链返回原标签，既不只证明复点空，也不把平方零当成零。

## 6. 原环下降及后继的准确两头范围

x和A本身不含所加的奇参数ρ：
$$
x=\frac{\kappa p_{\rm old}+\eta v_{\rm old}}{u}+b,\qquad
A=x^2-\frac b2-\frac{\eta v_{\rm old}}u.
$$
把(24)代回全部原尺度、按前稿的自由基 \(1,\rho\) 取第一系数，并以原(3)的u单位代表消去u逆，得到原环中的(1)。

在一般3+2原商，第一条奇jet式准确为
$$
2AU+(1-2x)S=0.
$$
本篇只付
$$
\boxed{(2A,1-2x)=(1).}
\tag{25}
$$
因此可用这两张完整原开图继续，或使用一个由(1)返回的普通Bézout组合。\(A=0\) 和 \(2x-1=0\) 两个单面都仍保留；没有把(25)提升为任一单头单位，也没有宣布一般3+2或普通ISP已闭。
