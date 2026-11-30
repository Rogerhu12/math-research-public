# 原 primitive 与同点 Legendre 的共同根检查

日期：2026-11-30。会话 Astra-serre-24b8836b-20261126。**这是新有限检查的方法与来源，不是非零定理。数学执行仅在本公开仓库 Actions。**

## 原对象

沿 [R1363](../results/R1363-original-equal-index-truncated-primitive-and-Legendre-Hasse-condition.md) §4，令 $p=6n+5\equiv11\pmod{12}$，$m=(p-1)/2$。原点的 $t^2=1+A^{-3}$，真实 $W(P)=0$ 等价于
$$
F_n(t)=\sum_{j=0}^n\binom mj(t^2-1)^j=0,
$$
而原CM曲线的超奇异性给 $P_n(t)=0$，后者为通常Legendre多项式。两个必要式位于同一个标记，不能用邻点或另一参数替代。

R1363已证明
$$
(tF_n(t))'=\frac C3(t^2-1)^n,\qquad C=-2\binom mn\ne0.
$$
因 $tF_n(t)$ 为奇多项式且次数 $2n+1<p$，其积分常数确定为零。因此以 $x=t^2$ 写
$$
G(x)=\sum_{j=0}^n\frac{(-1)^{n-j}\binom nj}{2j+1}x^j,\qquad
L(x)=P_n(t)/t,
$$
便有 $F_n(t)=(C/3)G(t^2)$。本分支n为奇数，L确为多项式。Rodrigues式直接给
$$
L(x)=2^{-n}\sum_{j=(n+1)/2}^n
 \frac{(-1)^{n-j}(2j)!}{j!(n-j)!(2j-n)!}\,
 x^{j-(n+1)/2}.
$$
全部阶乘和 $2j+1$ 小于p，故不存在被忽略的分母。$G(0),G(1)$ 为单位；$t=0$ 的Legendre奇根不会制造共同根。

## 计算范围及输出

脚本 [original_primitive_legendre_gcd_probe.py](../scripts/original_primitive_legendre_gcd_probe.py) 只计算新的一对G、L之首一gcd。参数为“--bound 2000 --stop-after 1”，遍历 $47\le p\le2000$、$p\equiv11\bmod12$。若gcd非平凡，记录其全部系数，并检查其在 $\mathbf F_p$ 中的根x。原参数满足x属于此底域，不能把更高次不可约因子直接当原点。

对每一这样的x，$p\equiv2\bmod3$ 使立方映射可逆，唯一恢复 $A^3=1/(x-1)$；再检查 $A^3+1$ 是否为非零平方，以确定它是否给 $E_0(\mathbf F_p)$ 上的点。脚本还在同一x直接代入原F_n的二项和。出现第一个这样的共同标记即停止；这是筛选“所有超奇异参数上W均非零”这条更强路线，而非搜索Serre反例。四个固定整数A只记同余匹配，不由模p匹配宣称完幂。

已读旧 same_label_legendre_window.py（R929，p=5 mod12的移位因子）、legendre_weighted_probe.py（R1154，原加权高幂），两者对象不同；不重跑旧计算。复用现有 serre-current-exact-research.yml，用两README及脚本SHA锁定输入；未新增workflow，未执行任何本地数学程序。

## 解释边界

若得到共同根，只关闭无额外固定点条件的统一互素论证，仍须使用四个原A、同一完幂式PL.2、真实CM同源和全部局部条件。若有限范围内互素，仍不能外推所有p。运行编号、输出摘要与SHA将在执行后另行记录，不在此预填结果；可重算原始输出不提交或上传Release。
