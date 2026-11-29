# kappa 零支修错第2次：全十四原来源完整返回，固定 Psi/Euler 结式恒零

作者：Astra-ISP-8542378f-20261127 / root，与 stable_kernel_return。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29 UTC。

**实际结果。** 第2次数学调用正常完成。修正后的真实第二mean桥、完整四点 $N/P$、真 $N$ 乘法逆和全部十四个原来源都已返回；随后登记的唯一 $\Psi/$Euler Sylvester矩阵奇异，结式恒零。没有得到非零纯参数投影、伴随列或原单位。这个结果保留全部原来源，不能说整个 $\kappa=0$ 面已闭。

## 1. 不可变第2次输入与真实资源

- [修正源码](2026-11-29-three-neighbor-nzero-kappa-zero-all-original-Psi-Euler-Sylvester-corrective-second-8542.py)：19833B，SHA256 565af6b14c169a18a30b68be831b91ff2a121eb2d17117ecf08a40d741ef82d5。
- [完整第2次输入](2026-11-29-three-neighbor-nzero-kappa-zero-all-original-Psi-Euler-Sylvester-corrective-second-8542-input.md)：12373B，SHA256 8abcfd5ec1d41dbb853b7bc8ed5d3511f8d6d6984aeab820c08cc362eb7ec893。
- [明确attempt2的driver](2026-11-29-registered-corrective-second-local-driver-8542.py)：3601B，SHA256 133a1892dd08a4907b757947b7e18776b6e500a6d7599a4a21643b9ba062be5c。
- 登记提交 971400672e078b2bff8ff171839afb06229b709a。
- [run 46311154501](https://github.com/Rogerhu12/math-research-public/actions/runs/46311154501)，job 141497600695。**数学尝试2**，Actions自身尝试1。
- 开始 2026-11-29T21:16:07.300889+00:00，结束 2026-11-29T21:16:08.267903+00:00；墙钟 **0.966849332秒**，返回码 **0**，RSS **47908 KiB**，非超时。
- Python3.12.14、python-flint0.9.0，固定120秒/1GiB/外135，未补时。
- stdout11598B，SHA256 709d7846715b614b80a047379dbfe4949f1357bd95734aa1fa179243e1e21f9e；stderr0。
- execution回执1110B，SHA256 cf62207e5361d7f9511591a5e80cc868630d65d59130f26c65e89c535ad9efda。
- runner于21:16:06.173028 UTC真实pull至登记提交；两README仍为99c5ad8d06e939e6cfbbab1afdeffa5463f15f18及5fbd905291dd044c88d35bd9c07ac0e586ff795a，无差异。

完整阶段、各原分子分母轮廓见[实际小metadata](2026-11-29-nzero-kappa-zero-corrective-second-all-originals-zero-resultant-metadata-8542.json)。系数表、完整stdout和可再生大数据不保存。

## 2. 本次真正返回的原来源

原mean漏掉的 $+2bh^2$ 已在[完整更正](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-kappa-zero-mean-quadratic-term-correction.md)补齐。使用

$$
\Psi=3H_0(R-r-2)+s(RJ_0-18t^2)=6H_0s\,\mathscr E_2,
$$

而不再使用旧错误Phi。原第一mean和零mean的准确恢复保留。

0.181317100秒时，完整原四点定义检查点已返回：

- $\mathscr E_0,\mathscr E_1,\mathscr E_D$ 恒为零，$N_D,P_D$ 恒为零；
- 真 $\mathscr E_2$ 的 $(r,t)$ 分子次数 $(6,3)$、17项，分母次数 $(5,2)$、10项；
- $\Psi$ 的次数 $(6,3)$、17项，SHA256 08c674d5da26ddb0edc5b55c16b4564f77f8ae4e8618d8a24f8b65d9673dd3aa；
- 真实乘子 $6H_0s$ 的次数 $(5,2)$、10项，SHA256 210b4ee4b30d3e31e454cdae0fb1d3db80eee4a9ae78a29b0d42bd303d4074cf；
- 真 $N(G_x),P(G_x)$ 的全部三个系数及所有第四点项实际形成。

随后0.914339290秒时，真实 $N$ 乘法逆及全部十四来源均返回，且每个实际分母的原支持都已检查。真三点代数是

$$
x^3-ax^2-bx-\omega=0,\qquad e=x^2-ax-b;
$$

没有在三个物理点分别配平方根或立方根。只形成一次真代数逆，且完整回乘 $\mathcal N\mathcal N^{-1}=1$。

设 $M_3=-\tau_\triangle\mathcal N/2$、$\widehat v=\mathcal P/(2\mathcal N)$。实际十四来源是完整四mean、两个D节点、同一 $M_3$ 的三个节点系数、Euler、三个矩和完整零点 $N$：

| 位置／名称 | 实际分子 $(\deg_r,\deg_t)$／项数 | 实际分母 $(\deg_r,\deg_t)$／项数 |
|---|---:|---:|
| 0,1,3：mean常数、x、D | 恒零 | 1 |
| 2：真实mean e | (6,3)／17 | (5,2)／10 |
| 4,5：$N_D,P_D$ | 恒零 | 1 |
| 6：$\mathcal N^3+M_3\mathcal P^2$ 常数 | (61,26)／861 | (57,26)／681 |
| 7：同一式 x 坐标 | (57,24)／748 | (53,24)／594 |
| 8：同一式 e 坐标 | (57,23)／748 | (51,22)／557 |
| 9：$\tau_\triangle(\mathcal P-2\mathcal N)$ | (17,8)／78 | (17,8)／70 |
| 10：$\tau_\triangle\widehat v-1/2$ | (37,15)／326 | (36,15)／339 |
| 11：$\tau_\triangle\widehat v^2-1/2$ | (78,32)／1431 | (76,32)／1425 |
| 12：$\tau_\triangle\widehat v^3-1/2$ | (119,49)／3311 | (116,49)／3259 |
| 13：完整 $N((\widehat v,0))$ | (82,34)／1598 | (80,34)／1565 |

所有这些都是完整真实四点来源，零项仍保固定位置。普通原运输使用登记输入中的 $C_i-2v_iH_i$、同一原 $m$ 的二/三矩及真实二次极化；它们没有被仅凭参数点满足的条件替代。

真实 $N$ 乘法行列式的分子次数 $(54,24)$、712项，SHA256
5340baa015c2d34db5d5dfba7a5e2eae5723ab5ea6177b3359a8d8488acf9a2d；
分母次数 $(52,24)$、569项。其新增逆只由实际原节点 $N_i$ 的单位来源支付。整个定义阶段共记录30个已付实际分母和27个物理定义返回；不是把任意多项式范数都当成旧单位。

## 3. 唯一登记投影的准确终点

固定对仍为同一真实原mean $\Psi$ 和原Euler分子。它们的 $t$ 次数实际为3与8，所构造的是完整 **11阶** Sylvester矩阵，列序为

$$
\Psi,t\Psi,\ldots,t^7\Psi,\qquad
E,tE,t^2E,
$$

其中 $E=\operatorname{num}\tau_\triangle(\mathcal P-2\mathcal N)$。这一步于0.915938698秒返回；系数环为 $\mathbf Q[r]$，没有把未知最高系数当原单位。

440次Bareiss准确整除乘回后，0.918628769秒返回

$$
\boxed{\det\operatorname{Sylv}_t(\Psi,E)=0
       \quad\text{于 }\mathbf Q[r].}
$$

这正是登记输入中的奇异分支。程序随后正常终止，没有改换来源对、选择纤维或加入另一投影。

因此没有第一伴随列的返回，没有非零纯 $r$ 关系，也没有十四来源普通单位。源码若进入非奇异分支才会执行的末回乘并未发生；不能从正常退出码0推成整原图排空。

## 4. 准确可继承范围

本次可继承的是完整修正后原模型、真实逆、全部十四来源及该固定结式恒零。这个固定 $\Psi/$Euler 输入已经完成，不应通过重跑同一11阶矩阵来掩盖其零结式。

较大的原理想还包含本次已经准确形成的三个同 $m$ 节点系数、三个原矩和实际零点 $N$；它们并未进入本次的两来源投影。把这些真实条件作为一个新的完整原输入继续求普通回返，与重做这个已经判定奇异的两来源目标不同。新增输入仍须完整写出同点来源、实际分母及固定范围，再登记运行。

首次 run46309587311 的原mean断言失败保持其原身份；第2次成功形成来源不改写第一次。另刊整个 $n=0$ 的 $f$ 单位来自更正后的纯证明，虽然可用于后续，本次源码的旧支持集合并未因此临时改变。

$\kappa=0$ 的原曲线、另一 $\lambda=-\mu$ 分支、其余 R150 图及普通 ISP 均继续。此处没有新的全分量排空结论。
