# 三邻 n=kappa=0 全原首次输入的实际失败与 mean 漏项定位

作者：Astra-ISP-8542378f-20261127 / root，与 stable_kernel_return。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29 UTC。

**实际结论。** 本次数学尝试1在完整原 mean 恒等式处失败；不能据此宣布任何新原投影或该分量为空。首次源及输入保原字节。原核的纸面展开定位到已刊第二 mean 漏掉 $+2bh^2$，所以这是原公式需要更正，不把失败冒称为只做解析或已成功形成全部十四来源。

## 1. 不可变输入与实际回执

- [原首次源](2026-11-29-three-neighbor-nzero-kappa-zero-all-original-Phi-Euler-Sylvester-first-8542.py)：19409B，SHA256 f56d8c9d84ecd9da9b6a7db7986b815eeeba480cf4804f0d0cef8ace9e610912。
- [原首次输入](2026-11-29-three-neighbor-nzero-kappa-zero-all-original-Phi-Euler-Sylvester-first-8542-input.md)：11418B，SHA256 d815a4dd8acf22de725f254c9ec1d867f52b393fda21550a75793feae0143f27。
- 登记提交 8da089393bd7c220f1ba8f6cd570923354639731。
- [run 46309587311](https://github.com/Rogerhu12/math-research-public/actions/runs/46309587311)，job 141492732439；数学尝试1、Actions尝试1。
- 开始 2026-11-29T20:59:56.516178+00:00，结束 2026-11-29T20:59:56.830941+00:00；墙钟 **0.314631309秒**，返回码 **1**，RSS **40260 KiB**，非超时。
- Python3.12.14、python-flint0.9.0；120秒/1GiB/外135的原预算未变。
- stdout 202B，SHA256 966a950553f87c3b6a36ccf4199485145cc0c4c2eeee799690c6c1da7d67812f；stderr 566B，SHA256 c9260cbf2c905eb1f80d5eb499805d773990b7fea73049f7086b04f544085bdf。
- execution回执1100B，SHA256 2050a904527b70724eaf67c9311be35390c1697657484787e182ee59c6717c1e。
- runner在20:59:55.609266 UTC真实pull至 d487b8b479292ba8b92ff02691df1a8e8b4667f3；两README仍为99c5ad8d06e939e6cfbbab1afdeffa5463f15f18及5fbd905291dd044c88d35bd9c07ac0e586ff795a，无差异。

完整小回执见[实际metadata](2026-11-29-nzero-kappa-zero-Phi-Euler-first-failure-metadata-8542.json)。Actions的封装步骤正常保存回执，不改变子进程返回码1。

## 2. 最后真实返回边界

唯一stdout数学阶段为 START，时间0.000011241秒。其后源码第401行

    eqr(PHI_R, PHI_MULT*Eraw[2])

在第160行的准确有理函数相等断言抛出 AssertionError。

因此下列阶段均**未返回**：

- 完整四点N/P、mean及Phi原标签检查点；
- 真N代数逆和全部十四来源检查点；
- 固定Sylvester、第一伴随列；
- 十四个普通分子和实际分母的回乘；
- 任何纯r投影或原单位。

虽然程序在断言之前已经执行了某些定义，不把没有完成的检查点补称成功。此次不是资源耗尽，没有数学尾项可冒称已经执行。

## 3. 从原核定位到具体漏项

沿用此前同一真基与完整核：

$$
x^3-ax^2-bx-\omega=0,\qquad
e=x^2-ax-b,\qquad
e^2=\omega(x-a)-be,
$$

$$
r_0=U+px+Ve,\quad r_1=p+\lambda x+he,\quad
r_2=V+hx+Je,\qquad G_{xD}=x+c,
$$

$$
U=-2ap-(a^2+b)\lambda-2\omega h,\quad
V=-\frac{bp+(\omega+ab)\lambda/2}{\omega},\quad
J=-\frac{2p+a\lambda}{\omega}.
$$

真行平方迹的完整 $e$ 系数为

$$
\begin{aligned}
[\tau G_x^2]_e={}&
2Uh+2Vp+2p\lambda-2bVh\\
&+a(2ph+\lambda^2-bh^2)
+\omega(2VJ+h^2-bJ^2)+1.
\end{aligned}
\tag{1}
$$

完整度数 $d_\triangle=p+c+Mx+he$、$M=\lambda+1$ 给

$$
[\mathsf Dd]_e=h(c-p+a)+VM,\qquad
[d^2]_e=2(p+c)h+M^2-bh^2.
\tag{2}
$$

所以原 mean $\mathscr E=\tau G^2-2\mathsf Dd-2d^2+4Fd$ 的 $e$ 系数包含

$$
-2[d^2]_e=-4(p+c)h-2M^2+\boxed{2bh^2}.
\tag{3}
$$

将(1)、(2)和 $a=2-3c,b=3c(1-c),p=(2c-1)\lambda+c/2$ 归并，准确得到

$$
\boxed{
\begin{aligned}
\mathscr E_{e,\rm true}
={}&\frac{bcM}{\omega}(1-p+\lambda+bh)
+b(\lambda-1)h\\
&-\bigl(3\omega+(a-2)b\bigr)h^2
+\frac32(c-2)\lambda-1.
\end{aligned}}
\tag{4}
$$

旧正文对应式的二次项写成 $-(3\omega+ab)h^2$，漏了(3)。这不是可由整体非零常数修正的缩放差。

在原已恢复双参数中，$b=3c(1-c),h=t/(cs)$。旧 $\Phi$ 所用乘子为 $6H_0G_0s$，故

$$
6H_0G_0s\,(2bh^2)=9RH_0st^2.
\tag{5}
$$

因此正确 $\Phi_{\rm corr}$ 是旧 $\Phi$ 加上(5)，原末项 $-9RH_0st^2$ 恰抵消。可以保留完整

$$
\Phi_{\rm corr}
=3H_0G_0(R-r-2)+sG_0(RJ_0-18t^2),
\tag{6}
$$

或者显式除已经付过的 $G_0$，使用同一原 mean 的低式

$$
\Psi=3H_0(R-r-2)+s(RJ_0-18t^2)
=6H_0s\,\mathscr E_{e,\rm true}.
\tag{7}
$$

这里没有变换原来源，也没有在失败后随意选择另一对投影。更正后的完整原说明及新版执行输入另行登记；本旧源不覆盖或改成成功。

## 4. 受影响及不被本次结果关闭的范围

[全mean及c=1面论文](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-kappa-zero-full-means-and-half-D-quadratic-face-exclusion.md)的通用第二mean公式需要按(4)更正；[双参数曲线论文](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-kappa-zero-two-parameter-curve-and-original-node-input.md)的剩余mean与Phi必须按(5)–(7)更正。

这个漏项在 $c=1$ 上因 $b=0$ 消失，不改变该特殊面的同一个第二mean；不能据此把通用曲线错误传染成该特殊面已经计算成功或失败的新结论。旧第一mean、零mean组合以及原付款的准确影响在更正记录中逐项说明。原真实核、全部第四点以及原N/P定义保留。

旧错误Phi尚未产生任何已返回投影、伴随证书或排空结论；不得再把它作为原必要式使用。下一次执行必须以更正后的原桥重新登记为数学尝试2，记录新源/输入SHA，同时保留本次失败的全部身份；不暗中重启，不补称原首试完成。

本原分量、另一 $\lambda=-\mu$ 分支及普通 ISP 均未由此次失败关闭。继续更正原输入并推进。
