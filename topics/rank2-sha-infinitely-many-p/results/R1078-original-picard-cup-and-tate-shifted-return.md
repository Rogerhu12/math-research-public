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
