# R2034：单一 CM 嵌入与无需根号假设的原变化立方窗口

## 2026-12-07 去重更正：原输入早已由 R1318 排空

本条的原点假设包含 $K=\mathbf Q(\sqrt{-3})$ 与 $v_3(J)=0$。但 [R1318 §1](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md) 已对全部 $p>37$ 证明：原 $K$ 的每个奇分歧素数都必须在二挠号域 $k=\mathbf Q(\sqrt{J-1728})$ 分歧，包含野三。$v_3(J)=0$ 给 $v_3(J-1728)=0$，故 $k$ 在三未歧，而 $K$ 在三分歧，立即矛盾。若 $v_3(J)<0$，R2 的潜乘原惯性也直接给 $K$ 在三未歧。

因此本条所写原点范围对**每个** $p>37$ 早已为空；不需要根基窗口、平方分母、根号或所列系数证书。此前将它登记成新增原点排除范围有误，现取消这部分进展计数。历史正文保留以便追踪同一 CM 嵌入、幂等和固定系数计算；这些内容若要消费其他原输入，须重新支付该输入的真实局部型，不能将空支中的条件计算直接移植。R2036 等 $v_3(J)>0$ 原支不由此更正自动撤回。

本更正由 kummer 查重发现，root 亲读本条 §2、R1318 全部奇惯性证明及 Zywina Lemma 2.3 后确认；不新增结论编号。

**状态（历史正文）：条件蕴含成立，但原点假设集合早已为空。** Astra-serre-272e3495-20261206；2026-12-07（UTC+8）。原 $K=\mathbf Q(\sqrt{-3})$，平方既约分母、$J=a u^3$ 的正无立方代表 $a$ 奇且 $a\equiv\pm1\bmod9$，并且 $v_3(J)=0$。对每个固定 $\varepsilon>0$，若 $R=\prod_{q\mid a,\ q\ge5,\ q\ne p}q\le p^{1-\varepsilon}$，则全部原异常素数有仅依 $\varepsilon$ 的上界。不限制原 $J-1728$ 的平方类、$p\mid a$、$p\bmod9$ 或剩余堆栈纤维；仍保留上述二、三局部型及根基窗口。


设非 CM 原 $E/\mathbf Q$ 的异常素数 $p>37$ 有正规化子商域 $K=\mathbf Q(\sqrt{-3})$；于是 $p\equiv2\bmod3$。原 $J=a u^3$，$a>0$ 为无立方整数、$u\in\mathbf Q^\times$，既约正分母为平方。假设 $a$ 奇、$a\equiv\pm1\bmod9$、$v_3(J)=0$。置
$$ R=\prod_{\ell\mid a,\ \ell\ge5,\ \ell\ne p}\ell . $$
对每一固定 $\varepsilon>0$，$R\le p^{1-\varepsilon}$ 时**充分大 $p$ 不存在**。不限制 $\operatorname{sf}(J-1728)$ 大小、$p$ 是否除 $a$、$p\bmod9$ 和三个堆栈/非堆栈纤维。相比只看立方旋转的奇号，这里不须假定 $\prod_{\ell\mid R}(-3/\ell)=1$。使用的三个因子来自同一原 $E[p]$，不曾假定每个须同时与其倒向因子非零。

## 1. 只读一个 CM 嵌入的秩零

$H$ 为原项目 $p$ 域，$C=\operatorname{Gal}(H/K)$ 循环阶 $N=p+1$，$c$ 为一个复共轭，$H^+=H^{\langle c\rangle}$。令 $A=A_{J,p}/\mathbf Q$ 为 R2020 的实际六层 CM 扭，$\mathcal O_K$ 的作用定义在 $K$。固定实现几何 $p$ 进对数的同一嵌入 $\iota:K\hookrightarrow\overline{\mathbf Q}_p$；经一代数闭包标架确定复 CM 方向，$\psi_{A,\iota}$ 为该方向的 Tate 角色对应的代数 Hecke 角色。令
$$ B=\operatorname{Res}_{H^+/\mathbf Q}(A_{H^+}),\qquad
 B_K=\operatorname{Res}_{H/K}(A_H),\quad B(K)=A(H). $$
这是 $H^+\otimes_\mathbf Q K=H$ 的自然等式。$K[C]$ 在 $B_K$ 上有理作用，其中 $C$ 的标定是在 $B(K)$ 上按真实域自同构作用。若 $\gamma$ 是 $C$ 上阶 $n$ 的字符，$3\mid n$，则 $K\subset\mathbf Q(\mu_n)$。令 $\mathcal O$ 为固定 $K$ 的系数轨（对 $K$ 的嵌入始终用所选 $\iota$），
$$ e=\frac1N\sum_{\tau\in C}\left(\sum_{\gamma'\in\mathcal O}
                                 \gamma'(\tau)^{-1}\right)\tau\in K[C] . $$
$G_K$ 固定此有理端同态，$c$ 同时在系数上作复共轭、把 $\tau$ 变成 $\tau^{-1}$，故也固定 $e$。清整数分母后像给 $\mathbf Q$ 上阿贝尔簇 $B_e$，只到同源便足够。在 $K$ 点上 $[\sqrt{-3}]$ 交换 $c$ 的正负部，且与 $e$ 对易。因此 $B_e(\mathbf Q)$ 秩零即 $B_e(K)$ 秩零。

为核真正的两个方向，按 $H$ 的 $K$-嵌入 $i\in C$ 标定 $B_{\bar K}$ 的各个因子，$\tau$ 在它们的 Tate 直积上是 $(\tau x)_i=x_{i\tau}$，而 $g\in G_K$ 限域为 $h$ 时作用为 $(gx)_i=\rho_A(g)x_{h^{-1}i}$。$\iota$-部分的 $\gamma'$ 本征向量具有 $x_i=\gamma'(i)v$，故其算术 Tate 角色正是 $\psi_{A,\iota}\,(\gamma')^{-1}$。在另一 CM 嵌入处 $e$ 取 $\mathcal O^{-1}$；复共轭把两侧逐对交换，并不另留一个自由的相反取向。故 $B_e$ 的 $\mathbf Q$-Tate 模由
$$        \mathrm{AI}_{K/\mathbf Q}(\psi_{A,\iota}(\gamma')^{-1}),
                         \qquad \gamma'\in\mathcal O $$
组成（可换任一对角化的辅助 $\ell\ne p$；不同 Tate/算术互反习惯同步取对偶）。这些 CM 权二平凡中心新形式的中央非零由 Shimura 共轭对整轨不变；不固定 $K$ 的嵌入可合成复共轭，诱导的两个复共轭参数仍给同一形式。Faltings 同源及 Kato 的原秩零定理给 $B_e(\mathbf Q)$ 秩零，与 R2020 §6 的模阿贝尔簇比较相同。这里是由 $K[C]$ 的额外幂等确切分出一个方向；从两个中央值的乘积不能逆推此结论。[Kato，Th. 14.2、Cor. 14.3 和 §15](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=120)。

在固定真源标记解扭后，局部对数满足 $\log([b]P)=\iota(b)\log(P)$。若上述单边因子在中央非零，清分母后 $eP$ 挠；加入 $n$ 次单位根再按 $C$ 的个别角色投影，便可对同一实际 $\iota$-对数断言 $\sum\gamma(\tau)^{-1}\log(\tau P)=0$。严格地先对各个带系数点取整基并共同平移到形式群；因 $\gamma$ 非平凡，常数平移项消失。原六层源标记的解扭 isom 对 $K$-CM 是相容的（有理三同源可同时传微分，只给一个非零固定标量）。使用[完整射影首标](../notes/2026-12-07-the-full-dyadic-and-triadic-sign-table-for-the-original-six-level-neighbors.md)的同一 $\lambda:C\to\mu_N$，$L\mapsto\alpha_L$ 与 $\tau\mapsto\lambda(\tau)$ 的乘法相配，在该 $\iota$ 下取 $\gamma=\lambda^k$ 即使惯性只为 $C^3$ 也给真正 $F_k=0$。选择相反人为 CM 命名只交换下文两种 $m$ 类，但不能在单个函数字段中偷换方向。

## 2. 唯一有限三次角与仅在二、$p$ 的本原提升

写 $M=N/3,\ \delta=\chi_{J-1728}|_K$。全二、三角稿已在**所有**原进程证明
$$                   \delta\lambda^3=\eta\chi,\qquad
 \eta=\chi_d|_K,\quad d=1\ \text{或}\ -1,\quad
 \chi\ \text{为 $p$-only 本原 $M$ 阶环类角} . $$
这里 $a$ 奇保证 $J$ 在二进为立方且用实际 $t_2=0,20\bmod32$ 判 $d$。在 $U_p=\mathbf F_{p^2}^\times/\mathbf F_p^\times$ 上取 $\chi_p$ 的一个**本原 $N$ 阶**立方根 $\xi_p$：若 $\chi_p$ 指数为 $3h$，则 $(h,M)=1$，$h,h+M,h+2M$ 中可取与 $N$ 互素者。$2$ 在 $K$ 惰，$U_2=\mathbf F_4^\times$。在 $\mu_3$ 的单位嵌入上取唯一 $U_2$ 字符抵消 $\xi_p$，记为 $\tau_2$。因 $h_K=1$，在导子 $(2p)$、对有理 idèle 平凡的反圆分群 $\left(U_p\times U_2\right)/\mu_3$ 上得到阶 $N$ 的 $\xi$；其立方是 $\chi$。$s=\sqrt{-3}$ 的 $p$ 类阶二，$\xi_p(s)=-1$，且 $s=1+2\zeta_3$ 在 $2$ 剩余为一。因此其未歧三处有 $\xi_3(s)=-1$。定义
$$                 \kappa=\delta\eta\lambda/\xi,\qquad
                       \kappa^3=1 . $$
它是反圆分的，值在 $K$。由 Kummer 理论它来自一个有理 $m\in\mathbf Q^\times/\mathbf Q^{\times3}$：复共轭在 $\mu_3$ 和 $\kappa$ 上两次反演，故对应 $K^\times/K^{\times3}$ 类固定；取 norm 后再平方即给有理代表。以所选 CM 方向统一取 $m$ 使 $\kappa=\psi_{m^{-2},\iota}/\psi_{1,\iota}$（可用逆类调整 convention），平凡时 $m=1$。

在 $q\ge5,\ q\ne p$，$\kappa$ 分歧恰在 $q\mid a$。若 $q\mid a$，由 $q\le R\le p^{1-\varepsilon}$，足够大 $p$ 时 $q$ 不可能整除既约分母（原分母素 $\ge p-1$）；于是 $v_qJ>0$ 且 $3\nmid v_qJ$。好化指数 $12/(12,v_q\Delta)$ 含三，特征大于三时真射影惯性阶三。$\lambda$ 在其上忠实，$\delta,\eta,\xi$ 在此惯性无三部，故 $\kappa$ 必分歧。反之 $q\nmid a$ 而 $J$ 整时，好化指数整除四，$\kappa$ 在此未歧；势乘法的平方分母处一样未歧。所以每个 $q\mid R$ 有 $v_q(a),v_q(m)$ 模三皆非零，在 $a/m,am$ 中恰有一者的 $q$ 赋值为三倍。远处没有新的大导子。

在 $2$，$J$ 为二进立方使三标记的三个分拆值全在 $K_2$，模三的射影作用至多是 Klein 四群。真射影惯性亦无阶三：若有，取一个三阶自同构（必要时先乘 $-1$）；它满足 $\deg(\zeta_3-1)=3$，故不可能在全部三挠上为一（否则度数被九整除），在射影上仍为非平凡三阶。$\delta\eta\lambda$ 在 $2$ 的惯性阶整除三，由此为一。它对有理 idèle 平凡，未歧 $K_2$ 的统一化元 $2$ 有理，所以 $\kappa_2\xi_2=1$ 在整个局部群成立。特别没有假定人工提升的 $\tau_2$ 本身为一。在 $3$，$v_3J=0$ 表示原特纤势好普通（特征三唯一超奇粗 $j=0$），几何自同构仅 $\{\pm1\}$。所以 $\lambda_3$ 未歧，$\delta_3,\eta_3,\xi_3$ 也未歧，$\kappa_3$ 未歧。$K_3/\mathbf Q_3$ 分歧，复共轭在未歧 Frobenius 商上为恒等而在三次角上为反演，故 $\kappa_3=1$。

## 3. 三个符号及每个正号消费的同一轨

$r$ 为正奇数时 $\psi_{A,\iota}\lambda^{-r}=
 \psi_{a^{-2},\iota}\eta\,\kappa^{-r}\xi^{-r}$（按固定 R2020 有理同源）。
若 $r=1$ 或 $r=5,11,17$，固定三次部分的母立方类分别为 $a/m$ 或 $am$。另取旧立方槽 $r=3$ 及 R2027 所需 $9,27$，母立方类就是 $a$。在 $2$，所有真正局部参数都仍是 $E_{a^{-2}}$ 的 $d$ 扭：后两种中 $\kappa_2\xi_2=1$，立方组也清除 $\tau_2$。因 $a$ 奇和 $d=\pm1$，真实二根号为 $-1$。在 $3$，$\kappa_3=1,\xi_3(s)=-1$，所以所有组均取 $E_{a^{-2}}$ 的 $-d$ 二扭；$a\equiv\pm1\bmod9$ 为三进立方，$w_3(-d^3a^4)=+1$。在 $p$，固定 Kummer 角平凡或三阶，实际未歧良好母式的其余有界三次角在迹零线及有理 $p$ 上值一，$\xi_p^{-r}(s)=-1$，导子恰一且新号为 $+1$。无穷位 $-1$ 与二号相消。

记 $S(b)=\prod_{q\ge5,\ q\ne p,\ v_q(b)\not\equiv0\,(3)}(-3/q)$。未歧 $\xi_q$ 对 rational ideal 平凡，在 split 质点一对未歧修正相消；分歧三次角存在时有理六次扭的局部根号为 $(-3/q)$。故这三组的全号分别是 $S(a),S(a/m),S(am)$。每个远处 $q\mid R$ 恰两次出现，于是三者之积为 $+1$，至少一者为正。

对于 $S(a)$ 正，前已证的奇槽三窗即可。对于另两组，对每个所需固定 $r$ 只在所选 $\iota$ 的 $K$ 系数轨上求权二中央均值。$\xi_p^r$ 精确阶为 $n=N/(N,r)$，$3\mid n$；固定 $K$ 的轨为 $t=1\bmod3$ 的所有单位幂，$\kappa^{-r}$ 和 $\tau_2^{-r}$ 均不被同时取幂。生成元 $\beta$ 的固定相位含模二因子；$t=1\bmod3$ 使这一因子固定。$\alpha=\bar\beta/\beta\bmod p$ 上的归一原始群迹如 R1954 分轨式，取线幂 $3(N,r)\le51$、只保三初部分阶至多三；其余 $1/\varphi(o)$ 权及 R2029 的计数直接照用。主标量为 $\chi_{-3}(n')n'$，因所有新反圆分角在有理标量平凡。真实二处仍分歧、三处仍加性、p处仍导子一，其他导子由 $R$ 的某一因子平方给出；热核长度 $\ll pR$ 且 $\gg p$，主项 $\gg1/\log\log(6R)$，总误差仍小于之（以实际有贡献的远处素积取主项）。实际每个正号的指定轨因此中央非零。不须在这一步同时要 $S(a/m)$ 和 $S(am)$ 都为正。由 §1，$S(a/m)>0$ 迫真实 $F_1=0$，与 R2025 第一系数 $F_1\bmod\pi=w_0\ne0$ 直接矛盾。$S(am)>0$ 迫真实 $F_5,F_{11},F_{17}$ 同时为零。

## 4. 固定 $5,11,17$ 槽的精确消去

采用 R2027 的 $P_k(g,X,Y)=[T^k]Z$ 及[偶槽稿的同一递推和可运行源码](../notes/2026-12-07-the-fixed-even-jet-resultant-source-and-output.md)。在 $g=1$, $u=X/g^2,\ v=Y/g^3$，$P_5=A(u)+Bv$，其 $v$ 系数依权数为常数。$L_k=B^{\lfloor(k-1)/3\rfloor}P_k(1,u,-A/B)$。按常数至高次排列，模 $101$ 精确为
$$
 A=[1,50,77],\qquad B=84,\qquad
 L_{11}=[55,7,20,80,65,2,35],\qquad
 L_{17}=[4,76,97,7,64,45,77,28,36,37,89].
$$
欧氏逐余次数和首系数依次 $(5,46),(4,62),(3,42),(2,57),(1,40),(0,26)$。由 $[v^j]P_k$ 的 $u$ 次数 $\le\lfloor(k-1-3j)/2\rfloor$ 及 $\deg A=2$，$\deg L_{11}\le6,\deg L_{17}\le10$，上述首项确保特征零的普通 resultant 非零，也排充分大特征。因此共同零只可能 $g=0$；$P_5(0,X,Y)$ 为 $X^2$ 的非零常数倍（模 $101$ 为 $77$），只余 $j=0$。该盘上 $F_5(\zeta z)=\zeta F_5(z)$ 给整 $F_5=zG(z^3)$；$g=c\bar z$。而 $P_5(g,0,Y)=g(Cg^3+C'Y)$，$C'\bmod101=84$ 且 $Y\ne0$。故整商 $F_5/z$ 在 $\bar z=0$ 为单位，$z\ne0$ 不可能。原 $J=0$ 为 CM，排除。三者任一正号都已消费，得主结论。

把以下代码原样接至上引可运行 JavaScript（使用同一字节的基本运算，无外部依赖），得到本节专用证书。

```js
const [oddA, oddB] = polynomialInV(5);
function oddEliminate(k) {
  const coefficients = polynomialInV(k);
  let result = [];
  for (let j = 0; j < coefficients.length; j++) {
    const multiplier = multiply(power(oddA, j), power(oddB, coefficients.length - j - 1));
    result = add(result, multiply(coefficients[j], multiplier), j % 2 ? -1 : 1);
  }
  return result;
}
const L11 = oddEliminate(11), L17 = oddEliminate(17), oddEuclid = [];
let previousOdd = L17, currentOdd = L11;
while (currentOdd.length) {
  const next = remainder(previousOdd, currentOdd);
  if (next.length) oddEuclid.push([next.length - 1, next.at(-1)]);
  previousOdd = currentOdd;
  currentOdd = next;
}
console.log(JSON.stringify({oddA, oddB, L11, L17, oddEuclid, gZeroX: moment(5, 0, 1, 1)}));
```

实际附加输出：

```json
{"oddA":[1,50,77],"oddB":[84],"L11":[55,7,20,80,65,2,35],"L17":[4,76,97,7,64,45,77,28,36,37,89],"oddEuclid":[[5,46],[4,62],[3,42],[2,57],[1,40],[0,26]],"gZeroX":77}
```


## 已登记的精确接口

同一个实际 $C_N$ 与所有邻线的标定，包括三分惯性时三条局部轨的相对常数，见 [R2030](R2030-all-original-half-order-rotations-and-the-ordinary-logarithm.md) §2。增长导子下原始 $K$-系数轨的均值、全部二三局部型和重叠的 $p$ 导子，见 [R2029](R2029-varying-cubic-twists-square-denominators-and-uniform-three-slot-exclusion.md) 正文与附录。两个堆栈盘中先除真正 deck 因子、再用整商单位的论证见 [R2032](R2032-even-six-twelve-eighteen-neighbors-and-the-second-root-number-window.md) §4；本条对第五槽使用相同原点和精确变换。原完整源与实际证书提交为 5b8a1f1bc54beb3adfc6f1170b40b201877feff0。没有运行新原素数探针。
