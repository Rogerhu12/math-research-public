# R1650　整个原权 \(p+3\) 标记块的一次除 \(p\) Hecke 同构及全偏置的逆

2026-12-01。令 \(p=6k-1\equiv11\bmod12,\ p>37,\ n=k-1,\ a=2k\)，保持 R1646、R1648 的全部实际短模型及 Tate 框。置 \(e=\eta^2,\ R=q^{1/6},\ B=b^3,\ X=s^3=1-B,\ Z=BX,\ A=XP,\ h=bsP,\ P_0=P(0)=-A_1,\ \omega_F=dB/(bs)^2\)，\(g=-2(2B-1)P+6ZP'\)。不取原 CM 自配对的逆。以下的 \(\sigma\) 是未分歧系数 Frobenius，绝不作用于 Hecke 测试的外标量。

## 一、两个整格及全域算子

在包含标记的有限未分歧完备整环 \(\mathcal O\) 上，以 \(\mathcal I=[x^{p-1}](x^3+3bsx+1-2B)^{(p-1)/2}=bs\widehat P\) 为字面整 Hasse 系数，\(\deg\widehat P\le n,\ \bar{\widehat P}=P\)。置 \(H_1=(d_\infty e)^{p-1}\mathcal I,\ j_b=e^4b\)。取
\[
 {\sf X}_D=H_1 j_b D(B)/\widehat P(B)
          =d_\infty^{p-1}e^{p+3}b^2s D(B),\qquad
 {\sf Y}_E=e^{p+3}(b^{[\sigma]})^2 E(B^{[\sigma]}),\qquad
 \deg D,\deg E\le n.                                                \tag{1}
\]
右式先对基底 \(b,B\) 作用 \(\sigma\)，固定 \(E\) 的各系数，是通常线性整格。在 \(E\in\mathbf F_p[B]\) 时其约化等于 R1646 的 \(\Phi_E^{[\sigma]}\)。实因 \(c^2=-6912,\ c^\sigma=-c,\ E_6=c(2B-1)\eta^{12}/2\)，有 \(B^{[\sigma]}=1-B\)，\(b^{[\sigma]}=\xi s,\ \xi=-r_\infty^\sigma/r_\infty\in\mu_3\)，由当前尖首项锁定。两块也就是 \(e^{p+3}b^2s\mathcal O[B]_{\le n}\) 与 \(e^{p+3}s^2\mathcal O[B]_{\le n}\)。

同级整 \(T_p\) 的全部 \(p+1\) 子群作用在这些角色上来回交换。确如 R1562 §3，两个三阶 deck 生成元分别作用 \((b,s)\mapsto(\zeta b,\zeta^{-1}s)\)、\((\zeta^{-1}b,\zeta^{-1}s)\)，公共 eta 幂在第二个给 \(\zeta\)。\(\mathrm{diag}(p,1)\) 在二级角色恒等，在三级取逆，Klein 核保持。于是 \(b^2s\) 对应 \(s^2\)，反向亦然。此论在特征零的泛纤维先用；在有良好模型的 \(p>3\) 上可由原尖的整系数式定其整格。除以 eta 幂后各块分别为所列单项乘 \(D(B)\)：有限处分歧三，外 \(b,s\) 指数皆小于三，不容有有限极；三个 Fermat 尖的总阶界分别为 \(3k+1-3-3\deg D>0,\ 3k+1-2-3\deg E>0\)，均给界 \(n\)。在一个原尖按次数从高到低取消，每个单项有不同的首阶及单位首系数，故整 \(q\) 展开即迫全部系数整。这也给两个整格及其约化的饱和性。标准宽六系数式 \(T_p=U_p+p^{p+2}V_p\)（偶权的中心标记）在这些整格的尖上成立。对 \({\sf X}_D\)，R1610 的 Igusa 抽 \(p\) 次因子后，\(b^2s h\omega_F=bP\,dB=b^{-p}B^aP\,dB\)。乘 \(D\) 后 \(B\) 多项式次数至多 \(a+2n=4k-2<p-1\)，Cartier 全零，因而 \(U_p{\sf X}_D\equiv0\bmod p\)。故 \(p^{-1}T_p:{\sf X}\to{\sf Y}\) 确为整同态，约化与 \(p^{-1}U_p\) 相同，且与 \(D\) 的整提升无关。这里不把单向 \(U_p\) 当作特征零同级算子。

定义素域上的线性算子
\[
 w_D(0)=0,\qquad w_D'=-B^aP D/3,\qquad
 \mathscr S(D)=\operatorname{rem}_A\big(g(B)\,w_D(B^p)/B\big).
                                                                    \tag{2}
\]
\(\deg w_D\le 2a-1<p\)。一般系数时 \(w_D(B^p)\) 只移动自变量；等价于先在素域证明再对系数线性延拓。主公式为
\[
 \boxed{\quad \overline{p^{-1}T_p{\sf X}_D}
       = A_p\,\overline{{\sf Y}}_{\mathscr S(\bar D)},\qquad
 A_p=\kappa_F^{p-1}d_\infty^{p^2+p-2}/2 .\quad}                    \tag{3}
\]
当 \(\bar D=P\) 得 R1646 丝毫不变的实际整母。以下证明该式在每一列同时成立。

## 二、靶导数在全部输入上的唯一 Cartier 槽

在 R1648 任取 \(\deg d\le n\)，记 \(L=\operatorname{rem}_A(d/g),\ t=sP,\ F=L/t,\ J=L'-L(P'/P-1/(3X))\)。其完备的尖伴随 \(C_d=\kappa_F e^{-(p+1)}F\) 由 \(L\) 在 \(n+1\) 个不同标记的值遍历整个对偶。证明 (3) 只须这些 \(d\) 的常项。整数上取 \(\widehat w_D(0)=0,\ \widehat w_D'=-B^a\widehat P D/3\)，分母 \(\le2a-1<p\)。R1648.(2–6) 的整计算完全保持：唯一变化为 \(H_1j_b\) 乘 \(D/\widehat P\)，因而 \(b\mathcal I^2(D/\widehat P)\omega_F=-3b^{-p}d\widehat w_D\)。整数分部后的乘子仍为 \(Q=(\upsilon/b)^p(\upsilon/\mathcal I)\widehat F_t,\ \upsilon=p/\lambda_F\)。故当输入取 \({\sf X}_D\)，归一后的实际输出 \(E_{\rm out}\) 对任意素域 \(d,D\) 满足
\[
 -P_0\sum_{A(\beta)=0}\frac{E_{\rm out}(\beta)d(\beta)}{g(\beta)A'(\beta)}
 =6P_0\operatorname{Res}_\infty
  \left\{w_D L^p(d\log t-d\ell_{\rm phys})
           +J^p w_D Z^{2a-2}dB/P^2\right\}.                          \tag{4}
\]
这里 \(E_{\rm out}\) 指 \(A_p\) 及 (1) 的整几何基底已提出；若先不知其系数落在素域，可对 \(\Phi\) 基底取逆系数 Frobenius 读 (4)，随后由所有素域 \(d\) 得系数确在素域。\(B=0,1,\infty\)、全部内部 SS 与真实 \(K_p/P=\ell_{\rm phys}\) 沿 R1648 保留。因 \(P\mid dw_D/dB\)，(4) 中 \(-w_D L^pd\ell_{\rm phys}\) 的留数仍等于多项式微分 \(\ell_{\rm phys}L^pdw_D\) 的留数，逐点为零。

需重新核任意 \(D\) 的靶修正。设 \(\psi_D=w_D Z^{2a-2}dB/P^2\)。有限处惟可能有位于 \(P\) 根的双极。每个内点 \(w_D'(\beta)=0\)；Jacobi 方程给 \(P''(\beta)/P'(\beta)=-(a+1)Z'(\beta)/Z(\beta)\)，而 \(2a-2=-(a+1)\bmod p\)。故双极的简单留数全部为零，包括 \(w_D(\beta)=0\) 的情形（按乘积求导，无需除该值）。无穷多项式部次数至多
\[
 (2a-1)+2(2a-2)-2n=5a-3<2p-1.
\]
因此除各有限恰当项、以及可逐项积分的多项式外，只可能保 \(B^{p-1}dB\) 一项。它系数 \(\kappa_D\) 由 \(-\operatorname{Res}_\infty \psi_D/B^p\) 准确给出。在 \(B=0\) 乘 \(B^{-p}\) 后指数至少 \((a+1)+(2a-2)-p=0\)，在 \(B=1\) 正则，内点因 \(B^{-p}\) 是 \(p\) 次保持零留数。全残数定理给 \(\kappa_D=0\)。故 \(\psi_D\) 在全域恰当，乘 \(J^p\) 后仍恰当。另一明确原函数来自 R1604 的任意低 \(Z_0\) 恒等式。取
\[
 {\cal L}=BX\partial_B^2+(4/3-2B)\partial_B-1/4,\qquad
 Z_D=-{\cal L}^{-1}D/9 ,
\]
其在次数 \(\le n\) 对角 \(-(i+1/2)^2\) 全单位。由
\(W_Z=B^{a+1}\{3X(PZ'-ZP')+PZ\},\ W_Z'=3B^aP{\cal L}Z\)
及 \(B=0\) 值，\(w_D=W_{Z_D}\)，于是 \(\psi_D=(3/P_0) Z^p\,d(Z_D/H)\)，其中此处 \(Z=BX,\ H=X^aP/P_0\)。这给上述唯一槽消去的独立核验，不把母 \(D=P\) 的特例套给其它输入。

现在 (4) 只余 \(w_D L^p(d\log P+d\log X/3)\)。\(B=0\) 留数零，在内根与附加端 \(1\) 的留数分别为 \(w_D(\beta)L(\beta)^p,\ w_D(1)L(1)^p/3\)。全和内用 \(\beta\mapsto\beta^p\) 置换，及 \(g(\beta)=6K_\beta,\ K_\beta=\beta X_\beta P'(\beta)\in\mathbf F_p^\times,\ g(1)=2P_0,\ A'(1)=P_0\)，即得 (2) 的准确输出。各测试在这些点上遍历全评价空间，故证明 (3)。

## 三、双向整性和全偏置

若 \(\mathscr S(D)=0\)（先在素域或采用 (2) 的线性延拓），则目标全标记及其 Frobenius 置换给 \(w_D(\beta)=0\) 在 \(XP\) 的全部根。因 \(P\mid w_D'\)，每个内点至少二重；在 \(B=0\) 又至少 \(a+1\) 重。故 \(B^{a+1}XP^2\mid w_D\)，此积次数 \(a+2+2n=2a\) 大于上述 \(2a-1\)。于是 \(w_D=0,\ D=0\)。两个整格均自由秩 \(k\)。由 (3) 其行列式在未分歧 DVR 是单位；用伴随矩阵除行列式给同一整格上的逆。因此是整同构且特征零非零行列式 \(\det(T_p|_{{\sf X}\to{\sf Y}})\) 的赋值恰为 \(k\)，无须假 Hecke 代数半单。

给出 (2) 的有效逆，非只按秩回代。输入素域 \(E\)，置
\[
 \Theta=\operatorname{rem}_{XP^2}[(BE/g)^p],\quad
 W=\Theta-XP^2\left[\frac{\Theta}{XP^2}\right]_{B\le a},\quad
 \mathscr S^{-1}(E)=-3\,W'/(B^aP).                                 \tag{5}
\]
这里分母 \(g\) 与 \(XP^2\) 互素；方括号是 \(B=0\) 的截断。全部内点 \(\Theta(\beta)=(\beta E(\beta)/g(\beta))^p,\ \Theta'(\beta)=0\)；后一式因差被 \(P^2\) 整除。附加端也保同一值，没有索取其导数。\(W\) 保全部这些 Hermite 数据，次数 \(\le2a-1\)，在零点有至少 \(a+1\) 阶零；故 (5) 最后式是次数 \(\le n\) 的多项式。由 \(w_{\mathscr S^{-1}(E)}=W\)、\(\beta^{p^2}=\beta\) 复得 \(E\)。一般系数按整个素域基公式线性延拓，不能将外参数当作 \(p\) 次。若采取保外系数的写法，将 \(BE/g\) 在第一个余式内改为 \((BE/g)(B^p)\) 即可。

原仿射输入为 \(r=[H^{-3}]_{<k}+u_1B^k+u_2B^{k+1}\)，\(\ell_r(d)=[B^a]rX^{a-1}d\)，适用时取 R1575 的两个实际固定槽。令 \(E=D(r)\) 是 R1589.(1–2) 的完整 Bézout 输出，R1607.(1) 中 \(U_E=N_r\)。对于 (2) 的一般 \(E=\mathscr S(D)\)，由 \(w_D=W_{Z_D}\) 的内点/端值
\[
 w_D(\beta)=-3\beta^a K_\beta Z_D(\beta),\qquad
 w_D(1)=A_1 Z_D(1)
\]
以及 \(K_\beta,\beta^a\in\mathbf F_p^\times\)，(1607.1) 恰给 \(U_E=Z_D\)，无自由标量。因此在同一个全 \(r\) 上
\[
 \boxed{\quad\mathscr S^{-1}D(r)=-9{\cal L}N_r,\qquad
  {\rm P3}\ \Longleftrightarrow\
       \mathscr S^{-1}D(r)=\chi P,\quad\chi\in\mathbf F_p^\times .\quad}     \tag{6}
\]
其中原 \(B=1\) 与输入归一保持。于是原 P3 的逆向整 Hecke 源约化为 \(\chi\) 倍字面 \(H_1j_b\)；在一般候选 \(D(r)\) 上是明确的 \({\sf X}_{-9{\cal L}N_r}\)。R1604 的 (9) 已付右侧原 Lamé 判据，本文新增的是该算子确为**全部**有标记除 \(p\) Hecke 的实际逆与 (5)，并没有由同构推出偏置失配。

特别 (5) 也直接给原 P2 的一个与 \(E\) 同源的检验：对任意测试 \(d\) 取 \(L_d=\operatorname{rem}_A(d/g)\)。应用 (4) 于刚构造的 \(W\)，
\[
 \ell_r(d)=-6P_0\left\{\sum_{P(\beta)=0} W(\beta)L_d(\beta)^p+
                 W(1)L_d(1)^p/3\right\}.                            \tag{7}
\]
若 \(d_{\rm P2}=\delta_2\Pi+C_H d_2\) 取 R1648 的完整原测试，则 (7) 对其必须为零，且 \(\ell_r(d_2)=\delta_2\) 保留。更直接不合并时，P2 为 (7) 在 \(\Pi\) 等于 \(-C_H\)；这是 R1593 的完整高尾，不把 \(\Pi\) 换成裸 \(H\) 的低截断。式 (7) 在每个给定 \(r\) 上成立，无需先作 \(W=\chi w\) 或母自配对非零的假设。一般 \(p\) 下原指定 \(r\) 同时符合 (6) 与 P2 的矛盾仍待证明。全文纸证。

来源：R1506、R1562、R1575、R1589、R1593、R1604、R1607、R1610、R1641、R1646、R1648。


## 独立复核

主会话逐式复核全文，重读 R1562 §3 的完整角色/三尖次数、R1604 的任意低次 Wronskian、R1607.(1) 的节点与端点尺度以及 R1610.(1) 的 Igusa 框。O2 独立复核同一整格、全部残数及有效逆，结果一致。泛纤维先证明真实 T_p 的块类型，再由不同尖首阶和单位首系数证明目标格饱和；因此整性不只来自一个约化矩阵。靶修正的内部双极零留数、B=0 在乘 B^{-p} 后的恰零阶和无穷唯一潜在槽都逐项核过。式 (5) 的截断同时保内根双数据、端点单值和零点 a+1 阶零，最后除以 B^aP 后次数确实至多 n。外系数固定，只有自变量作 p 次；原输入与输出的三个尺度 A_p、−9、−6P₀ 均保持。本文完成全块同构及原偏置的实际逆，原 P2/P3 不相容仍未证明，O0–O6 继续 OPEN。
