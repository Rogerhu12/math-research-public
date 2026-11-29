# R1078 续卷 — 原整 Picard 杯与一次负 Tate 返回

承接[原第二框卷](R1078-e89-physical-second-frame-and-cubic-toric-nonvanishing.md) §§41–56。主目标未完成；本卷继续固定原 E89、原单位及通常全 Selmer 的实际整比较。

## 57. 原固定杯的整 Picard 类与真实范数理想

用 §§49–56 已固定的原物理标号：$K=\mathbf Q(\omega)$，$de=\bar\chi_{\rm cyc}$，$L=(d/e)\xi$。
三二点函数的原单位 $W$ 降为
$w\in H^1(G_{K,\Sigma},L)$；秩零参考原单位 $X$ 降为
$x\in H^1(G_{K,\Sigma},e\xi^{-1})$。定义同一个固定杯
$$
 b^0=w\smile x\in H^2(G_{K,\Sigma},d).
\tag{BP1}
$$
其中 $\Sigma=\{2,3,89,\pi,\beta,\infty\}$，用已经完成的原光滑单位恢复未光滑单位。原分点仅含 $2,3,89,p$，所以 $W,X$ 在该集合外是实际单位；若仍保额外光滑位，则下述论证也可在扩大后的整环进行，不能将两种 Picard 群混为一谈。

### 57.1. 泛纤维杯为零，但整杯仍保 Picard 部分

对充分大的原普通非异常研究 $p$，每个有限旧位都有
$$
 H^2(K_v,d)=H^0(K_v,e)^\vee=0 .
\tag{BP2}
$$
在 $\pi$ 处，$e$ 是未分歧普通轴，原条件 $a_p(E_0)\not\equiv1\pmod p$ 排其不变量；在 $\beta$ 处，它含非平凡的完整惯性角色。在固定的 $2,3,89$ 处，$E_0(K_v)$ 有开 pro-$v$ 子群及有限商，故排有限 $p$ 后无 $p$ 挠；$e$ 为 $E_0[p]|_{G_K}$ 的真直因子，因而也无不变量。这里的 $E_0$ 是原 $E_{89}$，不是秩零伙伴。无穷位的 $H^2$ 为零。在 $\Sigma$ 外，两类未分歧，有限剩余域的 $p$ 上同调维数一给当地杯零。

令 $M=M_1$ 为原全第一标域，包含 $\mu_p$ 及同一固定 Tate 帧；其对 $K$ 的次数素于 $p$。限制并使用这些帧后，(BP1) 是
$\{W,X\}=\kappa(W)\smile\kappa(X)$，系数为 $\mu_p^{\otimes2}$。所有局部 Hilbert 杯都由 (BP2) 及未分歧性为零。Brauer–Hasse–Noether 因而使其在
$H^2(M,\mu_p^{\otimes2})$ 为零；限制的次数素于 $p$，所以原杯在 $H^2(K,d)$ 中也为零。

但整环 $R=\mathcal O_{M,\Sigma}$ 的 Kummer 正合列给
$$
 0\longrightarrow(\operatorname{Pic}(R)/p)\otimes\mu_p
 \longrightarrow H^2_{\mathrm{\acute et}}(R,\mu_p^{\otimes2})
 \longrightarrow\operatorname{Br}(R)[p]\otimes\mu_p
 \longrightarrow0.
\tag{BP3}
$$
因此严格能推出的是
$$
             \operatorname{res}_{M/K}b^0
                \in(\operatorname{Pic}(R)/p)\otimes\mu_p,
\tag{BP4}
$$
并不能将 (BP4) 改写成整杯为零。所有旧位的 Hilbert 值都为零，仍容许这个实际 Picard 类。

### 57.2. 同一类的完整范数理想公式

用原 $W$ 的非 $p$ 幂性，令
$$
 N=M(\alpha),\qquad \alpha^p=W,\qquad
 \sigma\alpha/\alpha=\zeta_p .
$$
每处 $\{W,X\}_v=0$，故 $X$ 每处为 $N/M$ 的局部范数。循环扩张的 Hasse 范数定理给真实 $\gamma\in N^\times$ 满足
$$
                  N_{N/M}\gamma=X .
$$
由于 $X$ 是 $R$ 单位，其整除子范数为零。对各素轨的自由除子模逐轨应用循环增广正合列，可写
$$
          \operatorname{div}_{R_N}(\gamma)=(1-\sigma)\mathfrak C
\tag{BP5}
$$
为一个真实 $\Sigma$ 外分式理想除子 $\mathfrak C$。允许 $\gamma$ 本身在 $\Sigma$ 外有零极；此点正是 Picard 部分不能丢掉的原因。

[McCallum–Sharifi, Theorem 2.4](https://www.math.ucla.edu/~sharifi/publ/pairing.pdf)
应用于 $a=W,b=X,n=p$，因 $p$ 奇且 $X$ 的旧整理想为单位，给
$$
 \boxed{\quad
 \operatorname{res}_{M/K}b^0
       =[N_{N/M}\mathfrak C]\otimes\zeta_p
       \quad\text{于 }(\operatorname{Pic}(R)/p)\otimes\mu_p .
 \quad}
\tag{BP6}
$$
左右使用同一 $\sigma$、同一 $\zeta_p$ 和同一对原 Tate 帧。改变范数解或 (BP5) 的除子不改变 (BP6) 的类。若能选择 $\Sigma$ 单位范数解，则 $\mathfrak C=0$；现有局部范数证明只给 $N^\times$ 中的解，未给这种整性。

所以，要使后续实际相对符号返回原 $b^0$，必须控制 (BP6) 的整理想类或等价的整 étale 杯。泛纤维符号为零以及所有 Hilbert 值为零，已经在本节发生，二者都不能替代所需的原整比较。

## 58. 原两轴乘积比与一次负 Tate 的实际返回

保持 §57 的原射线、未光滑原函数及全部 Tate 帧。$A\in E_1[\pi]$、
$B\in E_1[\beta]$ 是真实非零轴标，$E_1:y^2=x^3+1$；$p=\pi\beta$。
本节确定 (BD5) 在未平移二次行的一项具体整杯分量，不删除其它分量。

### 58.1. 两个全轴乘积的确切值

定义
$$
     Y_A=\prod_{a\in\mathbf F_p^\times}y(aA),\qquad
     Y_B=\prod_{b\in\mathbf F_p^\times}y(bB).
$$
Galois 分别置换完整两轴标签，故 $Y_A,Y_B\in K^\times$。有
$$
                   \frac{Y_A}{Y_B}
                      \in\mu_6\left(\frac{\beta}{\pi}\right)^3.
\tag{BP7}
$$

为核所有固定坏位，取任意 $v\nmid p$，在同一个有限扩张上使 $E_1$ 好约化。不能把原 $y$ 随意改成新模型坐标；在该光滑整模型上，它的除子是
$$
          \sum_{S\in E_1[2]\setminus\{O\}}[S]-3[O]
                    +m_v[\text{特殊纤维}].
$$
每个非零 $p$ 点的约化保持真实阶 $p$，与 $O$ 及二挠闭包均不相交。即使剩余特征为二、二挠支相碰，此分离仍成立。故每个 $y(aA)$、$y(bB)$ 都有相同估价 $m_v$，两个各含 $p-1$ 项的积之比估价严格为零，再按扩张指数下降。

在 $\pi$ 处，$E_1[\pi]$ 是形式轴，
$v_\pi(t(aA))=1/(p-1)$；$t=-x/y$ 及原 $y$ 的 $O$ 首项是单位，故
$v_\pi(Y_A)=-3$。另一轴有限 étale，非零约化仍为阶 $p$，所以
$v_\pi(Y_B)=0$。$\beta$ 处交换两式。$K$ 的类数为一、单位为 $\mu_6$，因而得到 (BP7)，没有剩余的其它素理想因子。

### 58.2. 真实两点剩余中的固定 Tate 位移

在 (BD5) 的同一构造取 $Z_0=O$：三个 $S_s$ 均非 $O$，所以相同的 prime-to-$p$ Miller 修边合法。两真实端点仍给原
$4U(aA-bB)([-aA]-[-bB])$，其中 $U=V_{\bar\epsilon}$ 为秩二原函数。
其 $a^{-1}b^{-2}$ 行在两端 $y$ 测试下的具体杯为
$$
 4\sum_{a,b}a^{-1}b^{-2}
       \left\{U(aA-bB),\frac{y(-aA)}{y(-bB)}\right\}.
\tag{BP8}
$$
乘法张量仍用加法记号，所有权在指定模 $p$ 研究嵌入下理解。

只对第二槽施两轴的平凡 Teich 分量，完整均值是
$$
 \frac1{p-1}\bigl([Y_A]-[Y_B]\bigr)
           =-3[\beta/\pi]\quad\text{于 }M_1^\times/(M_1^\times)^p.
\tag{BP9}
$$
这里 $p-1\equiv-1\pmod p$，$\mu_6$ 是 $p$ 次幂；两负点的符号也在完整比中相消。没有选择一个标记代替全乘积。

记原第一槽乘法张量
$$
              U_{1,2}=\sum_{a,b}a^{-1}b^{-2}U(aA-bB).
$$
它在原物理帧下的乘法角为 $de^2$。经 Kummer 及真帧下降，其同调系数是
$$
       \bar\chi_{\rm cyc}/(de^2)=e^{-1}=d(-1).
$$
将下降类记作 $u_{1,2}\in H^1(G_{K,\Sigma},d(-1))$。于是 (BP8) 的这个准确分量下降为
$$
                   -12\,u_{1,2}\smile\kappa(\beta/\pi)
                       \in H^2(G_{K,\Sigma},d).
\tag{BP10}
$$
(BP10) 是第二槽平凡分量的等式，其余 Teich 分量及完整 Miller 补偿都仍在原式中。它们没有被本节宣布为零。

### 58.3. 实际一维环面扩张及连接映射

置 $t=\beta/\pi$。由 $u^p=t^n$ 的对 $(u,n)$、模去
$(u,n)\sim(ut^k,n+pk)$，得到实际扩张
$$
       0\longrightarrow\mu_p
        \longrightarrow\mathcal M_t[p]
        \longrightarrow\mathbf Z/p\longrightarrow0.
$$
这是一动机 $[\mathbf Z\to\mathbf G_m,\ 1\mapsto t]$ 的 $p$ 挠，扩张类为
$\kappa(t)$。张量 $d(-1)$ 后成为
$$
 0\longrightarrow d\longrightarrow
     \mathcal M_t[p]\otimes d(-1)
       \longrightarrow d(-1)\longrightarrow0.
\tag{BP11}
$$
按上述 cocycle 规范，其连接映射是
$u\mapsto\kappa(t)\smile u$。一次杯的反交换性因此将 (BP10) 精确写成
$12\,\partial_t(u_{1,2})$。这付清了 degree、Tate 扭和原有限角色，尚未把原通常坏条件转移到 $u_{1,2}$。

在最小 $\Sigma$ 下，且只新增原反射惰性素时，
$$
       H^1(G_{K,\Sigma},\mu_p)^{c=-}
                       =\mathbf F_p\,\kappa(\beta/\pi).
\tag{BP12}
$$
确实，类数一使该群来自 $\Sigma$ 单位；$2,89$ 及新增惰性素的理想共轭固定，$3$ 分歧，单位 $\mu_6$ 无模 $p$ 商。唯一反向的素理想对为 $\pi,\beta$。若另留一个分裂光滑素，必须保它增加的反向单位，不能使用 (BP12) 的一维结论。

最后，$t$ 在原 $M_1$ 中非 $p$ 幂，其 $\pi$ 估价为 $-(p-1)$ 乘固定 prime-to-$p$ 次数。限制到 $M_2$ 仍非零：原
$\operatorname{Gal}(M_2/M_1)$ 的 $\Delta$ 共轭作用平凡，故 Kummer 限制核的乘法角是 $\bar\chi_{\rm cyc}$；$t$ 的乘法角为平凡角，两者不同。本节具体第二槽不能通过仅升原第二层消掉。但原通常 Selmer 控制的 native 角与 $d(-1)$ 仍须由真实整对应连接。


## 59. 原 Picard 杯的严格评价等价于真实双范数障碍

**已证明。** 继续 §57 的同一个 $M=M_1$、$W,X$、
$N=M(\sqrt[p]{W})$、$\sigma$、$\gamma$ 和实际 $\Sigma$ 外除子
$\mathfrak C$：
$$
 N_{N/M}\gamma=X,\qquad
 \operatorname{div}_{\Sigma}(\gamma)=(1-\sigma)\mathfrak C,\qquad
 \operatorname{res}b^0=[N_{N/M}\mathfrak C]\otimes\zeta_p.
\tag{BN1}
$$
取任一原严格类
$P\in H^1_c(\mathcal O_{K,\Sigma},e)$，用其在普通 $H^1$ 中的像。
若该像非零，限制到素于 $p$ 次数的 $M/K$ 后，以原帧得到循环
$p$ 扩张 $J=J_P/M$。它在所有有限位未分歧，并在每个
$\Sigma$ 位完全分裂。设 $L=NJ$，则
$$
 \boxed{\quad
      \langle b^0,P\rangle_{\mathrm{AV}}=0
           \quad\Longleftrightarrow\quad
                       X\in N_{L/M}(L^\times).
        \quad}
\tag{BN2}
$$
右端是实际全局范数，不是局部范数，更不是 $\Sigma$ 单位范数。
若 $P$ 的普通像为零，两端按 $J=M$ 理解，均自动成立。

### 59.1. 真双循环扩张和已经满足的局部范数条件

$W$ 的 Kummer 类在 $\Delta=\operatorname{Gal}(M/K)$ 下属于
$L_0=(d/e)\xi$ 的原同调角，而 $P$ 属于 $e$；
两角在充分大的研究 $p$ 上不同。因此 $J\ne N$，
$\operatorname{Gal}(L/M)\simeq C_p\times C_p$。
这里暂以 $L_0$ 记同调系数，避免与域 $L$ 混淆。

在 $\Sigma$ 位，$J/M$ 分裂，故 $L/M$ 的当地非平凡部分就是
$N/M$。§57 已知 $X$ 为这一循环扩张的局部范数。
在 $\Sigma$ 外，$N/M$ 和 $J/M$ 都未分歧，而 $X$ 为单位；
未分歧局部扩张的单位范数满射。因此 $X$ 已在每一处是
$L/M$ 的局部范数。所有分解群都是循环的。
(BN2) 精确保留从这些局部事实到全局范数的剩余障碍。

Artin–Verdier 对偶在 Picard 部分的类域描述，以及
restriction/corestriction 的相容性，把
$\langle b^0,P\rangle$ 的零性等价为
$$
            \operatorname{Art}_{L/N}(\mathfrak C)=0.
\tag{BN3}
$$
确实，原 $J/M$ 角色在 $N_{N/M}\mathfrak C$ 上的值等于
其限制角色在 $\mathfrak C$ 上的值。
$[M:K]$ 素于 $p$，故下降不会改变零性。
(BN1) 已经固定原帧和 $\zeta_p$；这一步没有把整 Picard 类
降到泛纤维 Brauer 群。无须引用更一般的双循环 knot-group 公式；
下面直接证明 (BN3) 与右端范数等价。

### 59.2. Artin 值零给真正全局双范数

$L/N$ 未分歧且 $\Sigma$ 处全裂，故包含在 $N$ 的
$\Sigma$-Hilbert 类域中。若 (BN3) 成立，Chebotarev 在这个
实际类域中给一个素于 $\Sigma$ 的素理想 $\mathfrak D$，它代表
$\mathfrak C$ 的完整 $\Sigma$ 理想类，并在 $L/N$ 分裂。
于是可选 $\delta\in N^\times$ 使
$$
          \mathfrak C-\mathfrak D=\operatorname{div}_{\Sigma}(\delta).
$$
令
$$
             \gamma'=\gamma/\delta^{\,1-\sigma}.
$$
则 $N_{N/M}\gamma'=X$，且
$\operatorname{div}_{\Sigma}\gamma'=(1-\sigma)\mathfrak D$。

$L/M$ 阿贝尔，所以 $\mathfrak D$ 的全部 $\sigma$ 共轭也在
$L/N$ 分裂。$\gamma'$ 在 $\Sigma$ 外的零极只在这些分裂位；
其它位是未分歧扩张中的单位，因而当地均为范数。
$\Sigma$ 位本身完全分裂，亦无当地障碍。
对循环扩张 $L/N$ 用 Hasse 范数定理，得到真正
$Y\in L^\times$ 满足
$$
                N_{L/N}Y=\gamma',\qquad N_{L/M}Y=X.
\tag{BN4}
$$
$Y$ 无须是 $\Sigma$ 单位；本证明没有作这项加强。

### 59.3. 真正双范数迫原 Artin 值零

反过来，若 $X=N_{L/M}Y$，可在 (BN1) 选
$\gamma'=N_{L/N}Y$。这不改变由原杯决定的 (BN3) 的值。
在 $L/N$ 不分裂的 $\Sigma$ 外素理想处，未分歧度恰为 $p$，
故 $\operatorname{ord}_v\gamma'$ 是 $p$ 的倍数。

考察 $\sigma$ 在 $N$ 素理想上的轨道。
若轨道长一，该素在 $N/M$ 惰性。此处两扩张均未分歧；
唯一的度 $p$ 未分歧局部扩张已经包含 $J$ 的当地扩张，
故 $L/N$ 在这里分裂，Artin 值为零。
在 Artin 值非零的轨道上，轨道长度因此必为 $p$。
由
$\operatorname{div}\gamma'=(1-\sigma)\mathfrak C$ 以及每个差为
$p$ 的倍数，$\mathfrak C$ 的系数模 $p$ 在整条轨道上常值。
又因 $L/M$ 阿贝尔，这条轨道上的 Artin 元相同，
所以其完整贡献为 $p$ 倍而归零。逐轨相加即得 (BN3)。

这完成 (BN2)。原问题的剩余任务现在可以具体表述为：
控制同一原 $X$ 在由全部原严格 $P$ 给出的这些实际双循环域中的
全局范数性，或其障碍如何张成原严格对偶。
仅有所有当地 Hilbert 值零、每个域各自的循环范数性，
都还不能作此结论。

## 60. 两槽紧类的真实 Eisenstein 比较及原 Robert 返回

**结论。** 本节把 §53 的同一两槽符号、全部 Miller 修边和真实 $[p]_*$ 一起比较。按下面明确的正向两轴及全标签规范，
\[
 z_0^{\mathrm{raw}}=-\frac23\,\mathcal U_\beta^{\mathrm{raw}}
 \quad\text{于 }H^1(K,T),\qquad
 T=T_\pi(E_0)\langle\chi_{\mathrm{cyc}}\rangle .
 \tag{ER1}
\]
这里 $E_0$ 是 §53 的原秩二曲线，右端是原 $\beta$ Robert 源的主圆分特化，不是另一条独立的 Euler 系统。若保留辅助投影 $D=\sum\widetilde u^{-1}[n_u]_*$，左端另乘其真实单位 $d_\pi(D)$。与 §2.2 已归一的 JLK 基元比较，仍须保留该节的全部整体单位。

### 60.1. 固定紧类和全标签源

在 §53 的真实 $E_1$ 模型上，保留 $m_0=1068$、$Z_0=S_1+R=(2,-3)$、$F_\eta$、$V_*$ 以及原秩二函数
\[
 U=V_{\bar\epsilon},\qquad \operatorname{div}U=\sum_Tu_T[T].
\]
$C_{ab}$ 表示 §53 从 $\{F_\eta(Z+Z_0+bB),V_*(Z+aA)\}$ 加上**两组完整规范 Miller 修边**所得的符号。其仅余边界为
\[
 \partial C_{ab}
 =4U(aA-bB-Z_0)([-aA]-[-bB]).
\]
取 $a,b\in\mathbf F_p^\times$，外权为
$\widetilde a^{-1}\widetilde b^{-1}$。$[p]$ 把每一对端点都送到同一个 $O$，且两项的系数相反，所以
\[
 [p]_*\sum_{a,b}\widetilde a^{-1}\widetilde b^{-1}C_{ab}
\]
在紧曲线上无边界；这一步没有除 $p$，也不依赖原通常 Sha 的坏条件。再取 $(1-[-1]^*)/2$、原 $\pi$ 轴、有限等型 $\widetilde r'$，并按原驯标下降，定义 $z_0^{\mathrm{raw}}$。有限角色计算给出的系数确为上列 $T$；这里的圆分尖括号是主单位角色。

为固定右端的规范，令 $M$ 含原全部驯标和 $E_1[p]$。固定**正向**相容轴
\[
 [p]A_{r+1}=A_r,\quad [p]B_{r+1}=B_r,\quad
 A_1=A,\ B_1=B,\quad Q_{uv}=uA_{r+1}+vB_{r+1}.
\]
在 $M$ 上定义
\[
 \mathcal U_{\beta,r}^{\rm raw}
 =\epsilon'(p)^r\operatorname{pr}_{\widetilde r'}
 \sum_{\substack{(u,v)\in
 G_M\backslash((\mathbf Z/p^{r+1})^\times)^2}}
 \widetilde u^{-1}\widetilde v^{-1}
 \operatorname{Cor}_{M(Q_{uv})/M}
 \bigl(\kappa_{p^r}(U(Q_{uv}))\otimes uA_r\bigr).
 \tag{ER2}
\]
每条真实 Galois 轨只取一次 corestriction。$uA_r$ 是实际整 $\pi$ 标签，不是再次取 Teichmüller 权；两个幂等分量都可由 $Q_{uv}$ 恢复。这里没有把同时几何 $\mu_6$ 标签作商。$\operatorname{pr}_{\widetilde r'}$ 仅是两边共同的有限 Galois 等型投影；其阶素于当前 $p$，不得把它另作平移轨平均。

原范数 $[p]_*U=\epsilon'(p)^{-1}U$ 至常数，和 $[p]A_{r+1}=A_r$ 使 (ER2) 相容。常数由完整逆权杀掉；所有 $[p]$ 逆纤维仍在两个本原坐标集合内。其逆限及原下降即 $\mathcal U_\beta^{\rm raw}$。

### 60.2. Schappacher–Scholl 的唯一反演和 $N^2$

令 $N=m_0p$、$P=E_1[N]$。对现场的通常 Steinberg 符号 $\{F(Z),G(Z)\}$，Schappacher–Scholl §1.1 的第零函数必须取 $F(-Z)$。因此输入为
$([-1]_*\operatorname{div}F,\operatorname{div}G)$，而不是两个未经反演的除子。

写通常 diamond 为
$\beta_\diamond=\sum_{P_0,Q_0}\operatorname{ord}_{P_0}F\,
\operatorname{ord}_{Q_0}G[P_0-Q_0]$。真实符号进入其 Eisenstein 构造时用的是
$[-1]_*\beta_\diamond$。本处逐项卷积及 §53 的原函数恒等给
\[
 \beta_\diamond
 =-4\sum_{a,b,T}\widetilde a^{-1}\widetilde b^{-1}u_T
       [T+aA-bB-Z_0].
 \tag{ER3}
\]
故实际 Eisenstein 标签是 $-T-aA+bB+Z_0$。

这正符合原刊 **1991 年勘误**：其第零坐标规范在 $K_2$ 中不同于通常 Steinberg 规范，Prop. 3.2 的差坐标须改成和坐标。这里只作一次反演；不能在使用 (ER3) 后再添第二个负号。

用 $\alpha_P=N^2[O]-\sum_{t\in P}[t]$ 作平移平均。它在增广理想上作用为 $N^2$；两槽的平均按和坐标卷积。因此紧负部为
$N^{-2}\mathcal E_P^1([-1]_*\beta_\diamond)$。Miller 修边的一槽是常数；其另一槽的全 $P$ 平均由零度的 $P$ 支撑除子成为常数，剩下的基域杯在负部为零。这里先用真实修边紧化，之后才用挠点平移在有理紧 $h^1$ 上恒等，未对原开符号删边。

Kings 的 motivic 比较按该规范给
$\mathcal E_P^1=N^2\operatorname{Eis}^1$，两处 $N^2$ 抵消。阶一收缩沿 Huber–Kings 与 Kings 的原定义一致，不另引入一个 2 或 3。紧 $h^1$ 上 $[p]_*$ 仍准确乘 $p$，故此时是
\[
 z_0^{\rm raw}=p\,\operatorname{Eis}^1([-1]_*\beta_\diamond)
 \tag{ER4}
\]
再取前述真实投影。

### 60.3. 整 moment、平滑和六个原平移

取原平滑 $c=1069$。Kings 的阶一公式为
\[
 c^2\operatorname{Eis}^1(t)-c^{-1}\operatorname{Eis}^1(ct)
 =-N^{-1}e_c^1(t).
 \tag{ER5}
\]
$e_c^1(t)$ 的有限层是全部 $[p^r]Q=t$ 上
$\kappa_{p^r}(\vartheta_c(Q))\otimes[N]Q$ 的真实有限 étale 转移，
$\operatorname{div}\vartheta_c=c^2[O]-\sum_{E[c]}[S]$。
此处底上 $p$ 可逆，$p\mid N$ 不妨碍该纤维和整 moment 的定义；不能先把 $[N]Q$ 替成除过 $N$ 的标签。

对 (ER3) 反演后的标签，在该逆纤维写
\[
 u\bmod p=-a,\quad v\bmod p=b,\quad
 Q=[p^{-r}](-T+Z_0)+uA_{r+1}+vB_{r+1}.
\]
于是外权改写贡献一个负号，把 (ER3) 的 $-4$ 变为 $+4$；(ER5) 的显式负号再给 $-4$。$[p]_*$ 的 $p$ 与 $N^{-1}$ 合为 $m_0^{-1}$，而 $[N]Q$ 的 $\pi$ 标签恰为 $m_0uA_r$；一次 $p$ 成本和这个 $m_0$ 全部保留后抵消，未把 $p$ 当单位。

重标 $T'=[p^{-r}]T$ 给出 (ER2) 的 $\epsilon'(p)^r$。原完整除子逐点给
\[
 \sum_{T'}u_{T'}\vartheta_c(X-T')
       =(c^2-[c]^*)U(X)
 \quad\text{至常数}.
\]
常数由全权消去。$c\equiv1\bmod f$ 固定驯平移；在两个本原标签同时重标 $c$，真平滑标量为
$c^2-c^{-1}\widetilde c^2\equiv c^2-c\bmod p$，排固定有限素后为单位。两边除同一平滑标量。

还必须计算原 $Z_0$ 平移，不能把它直接置零。其完整 $\mu_6$ 轨恰为六个本原 $E[2\delta]$ 平移。同步转动两个标签时，外 Teich 权乘 $N(j)=1$，$\pi$ 标签乘 $\iota_\pi(j)$，而 $U(jP)$ 的原角色乘 $\iota_\pi(j)^{-1}$；故六个整 moment 相同。原 $[2]$ 与 $[\delta]$ 的完整纤维范数均为常数，原非平凡驯角色杀它们。全纤维容斥于是给“六个本原平移之和＝零平移”，所以本处单个平移准确贡献 $1/6$。连同上面的 $-4$ 得 (ER1)。

这个 $1/6$ 来自六个真实**平移**，先于共同的有限等型投影。§2.2 将 JLK primitive-ray 代表换成全标签时另有已记的原整体单位；必须先按那一节把源换到 (ER2)，不能机械再乘一个 $1/6$。

### 60.4. 辅助投影及整性

若使用 $D=\sum_{u\in\mathbf F_p^\times}\widetilde u^{-1}[n_u]_*$，
其在紧负 $\pi$ 分量上的实际标量为
\[
 d_\pi(D)=\sum_u\widetilde u^{-1}\iota_\pi(n_u)
       \equiv p-1\pmod p.
\]
因此
\[
 z_0(D)=-\frac23\,d_\pi(D)\mathcal U_\beta^{\rm raw}.
\]
$n_u$ 的 CRT 规定只保证上述同余，不允许把 $d_\pi(D)$ 写成 1。

上述比较先在有理 motivic/étale 实现中成立。两边已由完整推前和 (ER2) 构造成同一个整 $T$ 格中的类；$H^0(K,T/p)=0$ 使 $H^1(G_{K,\Sigma},T)$ 无 $p$ 挠，故有理相等给整相等。原坏条件对同一 Robert 源已有 $I^3$ 系数消失；这项主圆分特化因而不提供新的模 $p^2$ 非零门。后续继续 §59 的整 Picard/双范数障碍。

原典核对：Schappacher–Scholl [原文 §1.1](https://irma.math.unistra.fr/~schappa/NSch/Publications_files/1991e_AJSNSch.pdf)及 [1991 勘误 p.815](https://link.springer.com/content/pdf/10.1007/BF01459273.pdf)；Kings [Thm.1.2.5 的证明及式 (9)](https://arxiv.org/pdf/math/0003113)；Huber–Kings [Lemma 2.2.3、Thm.2.2.4](https://arxiv.org/pdf/math/9712295)；Kings [Defs.2.2.5/2.2.7/4.2.2、Thm.4.7.1 与 Lemma 4.7.2](https://arxiv.org/pdf/1304.7161)。
