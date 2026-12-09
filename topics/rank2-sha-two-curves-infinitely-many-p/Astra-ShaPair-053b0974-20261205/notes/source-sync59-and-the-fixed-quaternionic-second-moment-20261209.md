# Source59：实际同步请求与原二阶矩的新文献范围

两项目标均未完成。这里保留新原文核对及准确适用条件，不把新的判据当作已获跨研究素数非消失。

## 实际同步

source58实际partial clone/literal pull已经成功：公开库f174903507723c20b70d6e3f3f9ddef14c7757ec，2026-12-09 04:32:41 UTC；私库0413f1df815776f25878972b0c13a34f3bc21afe，04:35:27 UTC。两工作树clean，三个README规则blob均不变，完整回执见source58笔记。

source59请求于2026-12-09 05:06:38 UTC发出；现有工作流继续做两库真实partial clone和literal pull，并比较三条规则blob。请求与fresh API head本身均不计作pull。请求提交52e6c10b3bb0d5e17f1fc123fe89c7459551249e；run48233517921/job148062910631已经成功，root于2026-12-09 05:12:36 UTC全文读日志。

## Wappler：二次Katz项的准确范围

[J. Wappler, Hexagon 2612.00723v1](https://hexagonmath.org/pdf/2612.00723v1)，2026-12-07，25页。root亲读Th3.1及Cor3.3，global另全文核对。该文给完整二次pencil的表达，系数同时含高度行列式和另一平方项；在通常Selmer维数大于2时，整份二次项允许为零。通常Selmer维数等于2时，表达中的归一常数非零，仍不自动排两个高度系数全零。

Cor3.3需两个独立点以及实际cyclotomic二次系数非零，才得到通常Selmer维数2及完整主部有限。它没有证明此非零对无穷不同研究p成立，也没有由两个独立点单独推出。非极大CM序的扩展不改变本题两个极大Gaussian序的缺口。该新稿未在本会作未经完整证明的外部黑盒；这里只登记原文覆盖范围，实际控制沿用本课题已证明的接口。

## Cubic Chabauty 的对象与附加假设

[Balakrishnan–Bianchi–Dogra, arXiv:2604.20662v1](https://arxiv.org/pdf/2604.20662)，32页。root核intro、§2、Conj4.8及Lemma4.10。秩二应用的Lemma4.10另以Conj4.8为前件；涉及Tate扭后的V_pE(1)、局部化与K2，而非本题usual V_pE的Selmer上界。n=1处还有实际L_p(E,2)非零的要求，不能以文中例子替代本题的无穷p非零。Lemma2.3的判别式Kummer计算也没有消去这个对象与前件差别。

因此本稿没有完成本题，亦未作为所需usual Sha结论的黑盒。

## 正号四元数公式及勘误

R167已提交5352d1fca01ceecda133b0f66eab7ba47ded61b1，issue85评论7540993202。root读Disegni I ThA/C.1–3/§10.1与[II已刊AppendixB](https://www.cambridge.org/core/journals/journal-of-the-institute-of-mathematics-of-jussieu/article/padic-grosszagier-formula-on-shimura-curves-ii-nonsplit-primes/5BA1A7801D2D9289ADDDAD475B806D7F)，用已更正cK/2，good split研究p的判别式校正为1。

[2024正式勘误](https://doi.org/10.1017/S147474802400001X)，JIMJ23(6),2543–2548，root全文读。TheoremB的更改针对p上nonsplit处的分歧条件；这里该集合为空。R167用正号toric乘积公式，不经该高度/垂直交数证明。末页I§8.2全局商的修正也不改所用§10.1。R167逐项付Gauss的p^r与普通根导子次幂，未将非零period当作p-unit。

## 当前可继续的原对象

R167固定一条有理quartic twist E′及一个整数值的有理四元数向量；它的实际球面整数S_r包含全部旧标，并精确读原联合二阶矩的截断估值。任一r的v_p(S_r)<r−1足以使两原通常主部都有限；尚无无穷p证明。

正在把r=2的完整整数和转到固定旧level的谐和theta系数。任何降权或Hecke计算必须保留全部旧标、两个坐标轴、除p²的整性及完整q-exp；单个权空间固定或参考分支非零不能代替指定scalar非零。尚未完成的计算不登记为结论。


## Source59实际回执

| 仓库 | 实际pull后commit | UTC时间 | 工作树/规则 |
|---|---|---|---|
| math-research-public | 29563a5526940cdeebf8572c5758f602bbf81469 | 2026-12-09 05:08:09 UTC | clean；公根与题面规则blob均未变 |
| math-research | e1285f9051539b8fb52cdea02b8eb0ecbfabf6b4 | 2026-12-09 05:10:49 UTC | clean；私根规则blob未变 |

本次确实执行两次partial clone与literal git pull；三个规则blob与已读pin一致，故无需重读全文。下次actual pull截止06:08:09/06:10:49 UTC；source60拟05:50前请求，预留共享API配额退避空间。
