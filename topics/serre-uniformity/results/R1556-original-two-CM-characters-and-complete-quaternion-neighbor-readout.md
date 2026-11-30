# R1556　同一 Eisenstein 域的两个实际 CM 角色与四元数邻居读数

2026-11-30；Astra-serre-24b8836b-20261126。**已证明两个实际 CM 角色和完整有限邻居公式；未证明指定两行非同零。**

设 $p=6k-1\equiv11\bmod12,\ p>37$。保留 R1552、R1554 的 $T=q^{1/12},R=T^2,A=\eta(\tau)^2,r^3=1/c,D_0=c/48,D_0^2=-3,C_p=-2/(rc^{2k})$。在 $K=\mathbf Q(\zeta_3)$ 中选 $\zeta$ 满足 $\zeta-\zeta^2=D_0$，记 $\mathcal O_K=\mathbf Z[\zeta]$、$\lambda=(1-\zeta)$。R1554 中 $I_G$ 是从零常数积分原 $G$ 的整列。本篇对实际 $[T^{pi}](AI_G),0<i<p$ 给固定四元数整环上的完整公式，并带回 R1502 的两个指定读数。

## 一、权一特征和导子

在 $(\mathcal O_K/4)^\times=\mu_3\times(1+2\mathbf F_4)$ 写 $\epsilon_2(v(1+2h))=(-1)^{\mathrm{Tr}_{4/2}(\zeta h)}$。模二约化给三阶商，核的乘法是 $h$ 加法，阶互素给所列直积。令 $\chi_\lambda$ 是 $(\mathcal O_K/\lambda)^\times=\{\pm1\}$ 上的符号，各局部特征在非单位上延零。置 $\epsilon(\alpha)=\epsilon_2(\alpha)\chi_\lambda(\alpha)$。它在 $\mu_3$ 上平凡，且 $\epsilon_2(-1)=-1=\chi_\lambda(-1)$，故给同一理想类数一域的有限 Hecke 特征。模四的 $1+2h$ 上非平凡，模 $\lambda$ 非平凡，由中国剩余定理导子为 $4\lambda$。在有理整数上为 $\chi_{-4}\chi_{-3}$。二进线性型共轭后为不同的 $h\mapsto\mathrm{Tr}(\zeta^2 h)$，故有限特征与其共轭不同。

有限阶 Hecke 二元 theta 定理给其理想 theta 权一、层 $3N(4\lambda)=144$，nebentype 为 $\chi_{-3}\epsilon|_{\mathbf Q}=\chi_{-4}$；先只用该 theta 的全纯性；下列与 eta 的精确等式也给尖性，有限特征非共轭不变与此相符。参见 [Hecke 原讲稿 §3](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1936.1/ICM1936.1.ocr.pdf) 与 [Stubley §2.3 的有限特征层和角色规范](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1242.pdf)。在 $T=e^{2\pi i z}$ 中 $A=\eta(12z)^2$ 同层同角色：eta 乘积判据的两个加权和均为 $24$，角色为 $\bigl(\frac{-12^2}{\cdot}\bigr)$，全部尖正阶。该群指数 $288$，权一赋值界为 $24$。下标至 $24$ 中只有 $1,5,7,11,13,17,19,23$ 素于六；不素于六的槽均零，因为 $2$ 惰性、$3$ 分歧且两者都在导子，eta 侧只有 $1\bmod12$ 槽。$5,11,17,23$ 在 $K$ 惰性；$7,19$ 分裂但两个共轭理想的符号乘积为 $\epsilon(7)=\epsilon(19)=-1$，相抵。$13=N(4+\zeta)$，该元素模四为 $\zeta$，模 $\lambda$ 为 $-1$，共轭亦同号。前 $24$ 槽为 $T-2T^{13}$，与 eta 乘积相同。赋值界给整等式
$$
                  A=\tfrac16\sum_{\alpha\in\mathcal O_K}
                                     \epsilon(\alpha)T^{N\alpha}.       \tag{1}
$$
此为 R1552 的有理二元格差在 R1554 同一 $K$ 上的有限特征。

## 二、真正的 $p+1$ 个邻居

取 $\mathscr O=\mathcal O_K+\mathcal O_K{\bf j}$，$\mathbf j^2=-2,\ \mathbf j x=\bar x\mathbf j$。它封闭于乘法和标准共轭，约化范数 $N(\alpha+\beta\mathbf j)=N\alpha+2N\beta$，整单位恰六个 $\mathcal O_K^\times$。由 R1554.(2) 的两个 $2p-1$ 次理想 theta 与 (1)，逐个范数槽在模 $p$ 下有
$$
 [T^n](AI_G)=\frac{-1}{144r}
 \sum_{N(\alpha'+\beta'\mathbf j)=n}
 \epsilon(\alpha')\chi_\lambda(\beta')
 \{(1-D_0)-(1+D_0)(-1)^{N\beta'}\}\,(\beta')^{2p-1}.              \tag{2}
$$
第二因子的指数为 $2N\beta'$，来自 $R=T^2$。用全部六个生成元时 $\chi_\lambda(\beta')(\beta')^{2p-1}$ 对六单位不变；另一个 $1/6$ 在 (1)，乘原 $-1/(4r)$ 给 (2) 的常数。两局部零延拓排掉 $\alpha'=0,\beta'=0$。

写 $a(q)=\sum_{\alpha\in\mathcal O_K}q^{N\alpha}$。有
$$
 a(q)a(q^2)=\tfrac14\{-E_2(q)+2E_2(q^2)-3E_2(q^3)+6E_2(q^6)\}. \tag{3}
$$
二元整格 theta 的层三、角色 $\chi_{-3}$ 给左边层六平凡角色权二。右边分为 $2E_2(2z)-E_2(z)$ 与 $3(2E_2(6z)-E_2(3z))$，亦是层六权二模形式。该群指数十二，验至二次即够；两边常数一、下两槽均六。因此 $\#\{t\in\mathscr O:Nt=p\}=6(p+1)$，由 (3) 的 $p$ 槽且 $p\nmid6$。

具体地 $\mathscr O/p\simeq M_2(\mathbf F_p)$。取 $\mathbf F_{p^2}$ 作二维向量空间，$\mathcal O_K/p$ 由乘法作用，$\mathbf j(x)=\nu x^p,\ \nu^{p+1}=-2$。两个域嵌入线性独立，给维四同构，行列式为约化范数。每个 $Nt=p$ 的像为非零秩一。若两个此种矩阵像线相同，$\operatorname{adj}(t)t'$ 模 $p$ 为零，故 $t^{-1}t'=\operatorname{adj}(t)t'/p\in\mathscr O$ 且范数一。反向右乘单位保持像线。因此右单位邻居恰遍历 $p+1$ 条像线。选每条线一代表 $t=a+b\mathbf j$。当 $0<i<p$，每个 $Nz'=pi$ 的约化亦是非零秩一，由像线唯一决定 $t$，给唯一 $z=t^{-1}z'\in\mathscr O,\ Nz=i$。反向所有这样的 $(t,z)$ 都给一项。这里无需假该四元数整阶所有理想主。

写 $z=\alpha+\beta\mathbf j$，则
$$
            \alpha'=a\alpha-2b\bar\beta,\qquad
            \beta'=a\beta+b\bar\alpha .                              \tag{4}
$$
此范围 $\beta'\not\equiv0\bmod p$：否则 $N\alpha'=0\bmod p$，由惰性 $\alpha'\equiv0$，与秩一相反。故 (2) 的最后因子准确为 $\bar\beta'^2/\beta'$。它依赖同一个邻居与同一个源向量。

## 三、二进标记的准确谱投影及原读数

$Nt=p$ 模 $\lambda$ 给 $a=0\bmod\lambda,\ b\ne0\bmod\lambda$，因为范数剩余为平方且 $p\equiv2\bmod3$；模二给 $a$ 为单位。故 (4) 的 $\lambda$ 两角色乘积为 $\chi_\lambda(\alpha)\chi_\lambda(\beta)$，且 $\alpha'$ 为二单位当且仅当 $\alpha$ 为二单位。只在 $\alpha$ 为二单位、$\alpha\beta$ 为 $\lambda$ 单位时取下式。设
$$
 v=(b/a)\bmod2,\quad u=(\beta/\bar\alpha)\bmod2,\quad
 F_{vu}=(-1)^{\operatorname{Tr}_{4/2}(\zeta v\bar u)},\quad
 S_v=(-1)^{N_{\mathbf F_4/\mathbf F_2}(v)} .
$$
$\beta'$ 为偶正好在 $u=v$；(4) 的模四剪切给 $\epsilon_2(\alpha')=\epsilon_2(a)\epsilon_2(\alpha)F_{vu}$。偶时 $F_{vv}=S_v$，奇时花括号等于二，故整条 (2) 变为
$$
 [T^{pi}](AI_G)=\frac{-1}{72r}
 \sum_{\substack{t\ /\mathcal O_K^\times\\Nt=p}}
 \ \sum_{\substack{N(\alpha+\beta\mathbf j)=i\\
           \alpha\text{ 二单位},\,\alpha\beta\text{ 为 }\lambda\text{ 单位}}}
 \epsilon_2(a)\epsilon(\alpha)\chi_\lambda(\beta)
 \{F_{vu}-(1+D_0)S_v{\bf1}_{v=u}\}
 \frac{\overline{a\beta+b\bar\alpha}^{\,2}}{a\beta+b\bar\alpha}.
                                                                     \tag{5}
$$
更换 $t$ 的右单位代表，只按反向单位置换该内和，原 (2) 逐项同一。非空的 $i$ 必为 $3\bmod6$，因两 $\lambda$ 范数均一且 $\alpha$ 范数奇。每个分母的单位性已由秩一证明。原测试还原为
$$
 S_j=-c^k\sum_{i=1}^{p+10-6j}
 [T^{-i}]\frac{b_{\rm Fer}d_j(B)}A
          \left(C_p[T^{pi}](AI_G)\right)^{1/p},\qquad j=2,3 .       \tag{6}
$$
$b_{\rm Fer}^3=B$ 是 R1552 的 Fermat 坐标，与四元数系数 $b$ 区分。(6) 用 R1552.(3) 与 R1554.(4) 中 $\Phi\mapsto-AI_G$ 的原负号。所有测试槽 $1\le i\le p-2,p-8$ 均在 (5) 的唯一邻居范围，也可用 R1554 两个固定外函数读同样系数。

令 $S=\operatorname{diag}(S_v),\ M=SF$。加法特征正交给 $MM^t=4I$。对每对下标 $i,k$，
$$
 (M^2)_{ik}=S_i\sum_j S_j(-1)^{\operatorname{Tr}((\zeta i+\bar\zeta k)\bar j)}
          =-2S_iS_{\zeta i+\bar\zeta k}=-2(M^t)_{ik}.
$$
中式取 $j=0$ 一、另三项变号直接给出。故 $M^3=-8I$；$\operatorname{tr}M=4$，在特征零上 $1\pm D_0$ 的重数相同，于是 $-2$ 重数零，其余各二。因而整矩阵本身满足 $M^2-2M+4I=0$；约化在 $p>37$ 保留该分解，两个根不同。写 $\Pi_-$ 为 $1-D_0$ 谱投影，则
$$
                      F-(1+D_0)S=-2D_0 S\Pi_- .                     \tag{7}
$$
在同时乘 $\mu_3$ 的不变函数中，该谱线取值 $(D_0,1,1,1)$。在三个非零点把 $\zeta\in\mathbf F_4$ 提至同名三次根的特征、并在零点取零，亦有 $M$ 特征值 $1-D_0$：在 $v=1$ 的三项依次 $1,-1,1$，给 $1-\zeta+\zeta^2$，其余由等变性。另一三次特征在 (7) 中被消除。

(7) 只投影了真实二进标记。完整 (5) 的 $\bar\beta'^2/\beta'$ 仍与邻居、源向量耦合，故不能推出完整求和算子秩二。式 (5–6) 保留两个指定测试的全部有限支撑。$S_2\ne0,\ 14985 S_3=30914 S_2$ 的一般兼容性及原两 jet 非同零问题仍开放。全文纸证。


**root 独立核验。** 回读 Hecke 原讲稿的二元 theta 与 Stubley §2.3 的有限角色层/nebentype 规范；模4和λ的全部单位、导子、前24槽与η的归一已逐项核对。范数阶 (3) 的全纯性及三首项、每条像线恰六个范数p元、i<p的唯一整分解、(5) 的 −1/(72r) 与真实 β′ 分母、四阶有限矩阵的二次式和两角色均以纸面论证核实。只有限二进因子投影为秩二，完整高因子与 t,z 的耦合不撤；未执行数学程序。
