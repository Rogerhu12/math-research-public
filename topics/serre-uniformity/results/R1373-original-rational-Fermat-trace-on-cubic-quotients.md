# R1373　原六个费马点在立方循环商上的有理非挠迹

2026-11-29。会话 Astra-serre-24b8836b-20261126。**已证明。** 设素数 \(p>37,\ p\equiv1\bmod3\)。取 [R1302 §1](R1302-original-Fermat-quotients-and-full-relative-Mordell-Weil-rank.md) 的原 \(c=0\) 点 \(P=(U:V:-1)\)，其坐标非零，定义于带全三标记的实际 \(S_3\) 六次域 \(H\)，且 \(U^p+V^p=1\)。在每个原 Legendre 标记下，\(H\) 不含非平凡 \(p\) 次单位根，因此每个比值的 \(p\) 次根唯一，原六个共轭项目点仍由三坐标的全部置换给出。更一般地，以下证明适用于任何定义在至多六次扩张、非尖且其完整有理轨道迹次数六的点。

令 \(k\) 是模 \(p\) 的任一个原始三次单位根，取 \(1\le k\le p-2\)。在费马曲线 \(X:X_1^p+X_2^p+X_3^p=0\) 上取有理商 \(q_k\colon X\to C_k,\ y^p=x(1-x)^k\)，在 \(P\) 的以上代表上取 \(x=U^p,\ y=UV^k\)。令 \(O\) 是 \(C_k\) 在 \(x=0\) 的唯一尖点。则
\[
 Z_k=[D_k-6O]\in J_k(\mathbf Q),\qquad
 D_k=\sum_{\sigma\in\mathrm{Gal}(H/\mathbf Q)}q_k(\sigma P),
 \quad J_k=\mathrm{Jac}(C_k),
\]
为无限阶。此结论定位了**原六点的指定迹类**，可与 [R1302 §6](R1302-original-Fermat-quotients-and-full-relative-Mordell-Weil-rank.md) 的相对增广表示分别使用。

## 1. 稳定线性系与三尖除子

甲板变换 \(\delta(x,y)=(x,\zeta_p y)\) 的几何固定点恰为 \(x=0,1,\infty\) 的三个完全分歧尖点。其余点的 \(\delta\)-轨长为 \(p\)。\(D_k\) 是无尖点的有理有效除子，即使有重数也有 \(\delta D_k\ne D_k\)。三个超椭圆指数为 \(1,(p-1)/2,p-2\)；它们对应 \(1,-1/2,-2\bmod p\)，均不满足 \(k^2+k+1=0\)（\(p>3\)）。[Tzermias，*Almost rational torsion points and the cuspidal torsion packet on Fermat quotient curves*，§1 及 §2 式 (1)，印刷页 99–100](https://intlpress.com/site/pub/files/_fulltext/journals/mrl/2007/0014/0001/MRL-2007-0014-0001-a008.pdf) 对 \(p\ge11\) 的非超椭圆商给出 \(J_k(\mathbf Q)_{\mathrm{tors}}=J_k[\delta-1]\)。其方程 \(v^p=u^k(1-u)\) 取 \(u=1-x\) 即成本文模型。

假若 \(Z_k\) 挠，因 \(O\) 是 \(\delta\)-固定尖点，\(L=\mathcal O_{C_k}(D_k)\) 的同构类在 \(\overline{\mathbf Q}\) 上被 \(\delta\) 固定。选取 \(\delta^*L\simeq L\)，其 \(p\) 次合成是非零常数。在代数闭域内缩放该同构，使合成为一，得到 \(H^0(C_k,L)\) 上的可对角化 \(C_p\)-作用。原典范截面的除子为 \(D_k\)，而 \(\delta D_k\ne D_k\)，故此作用不是标量。选取两个属于不同特征的本征截面，零除子 \(E_0,E_1\) 均为次数六的 \(\delta\)-不变有效除子，因而全支撑在三个尖点。

两截面之比 \(f\) 的特征为某个 \(j\not\equiv0\bmod p\)。由 \(\overline{\mathbf Q}(C_k)=\overline{\mathbf Q}(x)[y]\) 及已知的 \(\delta y=\zeta_p y\)，可写 \(f=y^j g(x)\)。其除子 \(E_1-E_0=(a,b,c)\) 按 \(0,1,\infty\) 排序，总和为零，正部与负部次数同为至多六。由三个尖点上 \(x\) 的全分歧及 \(y^p=x(1-x)^k\)，有
\[
             (a,b,c)\equiv j(1,k,-1-k)=j(1,k,k^2)\pmod p.
\]
特别三个整数非零，且 \(p\mid a^2+ab+b^2\)。另一方面 \(a^2+ab+b^2=(a^2+b^2+c^2)/2\) 是正整数。三个数中两个同号，取其绝对值为 \(u,v\)。由于第三个等于它们和的反号，\(S=u+v\le6\)，故该正整数等于 \(S^2-uv\le36<p\)。矛盾。

## 2. 原六点的全正则表示

由 R1302 §4，原六点的增广表示 $\mathbf Q[S_3]^0$ 在 $J_k(H)\otimes\mathbf Q$ 内单射。本文改取同一有理尖点 $O$ 为基点，得到 $S_3$ 等变映射
$
 \mathbf Q[S_3]\longrightarrow J_k(H)\otimes\mathbf Q,\qquad
 [\sigma]\longmapsto [q_k(\sigma P)-O].
$
其平凡线的生成元 $\sum_\sigma[\sigma]$ 映为刚证明的非零 $Z_k$。若有关系，先以左 $S_3$ 平均；因 $Z_k\ne0$，关系的平凡分量必为零。余下关系在增广表示中，故亦为零。因此这六个指定点类全部有理线性独立。此处没有给单一商附加右 $S_3$ 作用，也没有重新证明旧增广结论。

## 3. 与已有二次点及秩下界的区别

同一费马曲线总含点 \(Q=(\zeta_3:\zeta_3^2:1)\)。其两个共轭在任意非超椭圆 \(C_k\) 上给出无尖有理二次有效除子 \(D_{\rm GR}\)。若 \([D_{\rm GR}-2O]\) 挠，前引 Tzermias 定理将使 \(\delta D_{\rm GR}\sim D_{\rm GR}\)，而两除子不等。它们给次数至多二的非常数有理函数，与 \(C_k\) 属 \((p-1)/2>1\) 且非超椭圆矛盾。因此单独的 \(\mathrm{rank}\,J_k(\mathbf Q)>0\) 已由固定二次点给出。本篇证明的是原 \(S_3\) 六点自身的迹非挠。它尚未比较两个非挠类的有理线性独立性，也未排除原 \(c=0\) 点。全文为纸面证明。

## 独立核验

root 与 global 已独立核清稳定线丛的线性化、两个本征截面、全部三尖赋值和正整数范数界；root 亲读 Tzermias §1、§2 式 (1) 的实际非超椭圆及 p≥11 范围，并重读 R1302 §4 的左增广注入。六点和二次点的非挠论证均不调用解析秩公式。原同一 Jacobian 的解析非消失不能由仅有限位条件导入，本次没有发表任何 c=0 排除。
