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

