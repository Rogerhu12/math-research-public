# R1155 — 完整二次模符号和的整数提升与忠实角色一次矩

**已证明，中间结果。** 在每个固定的合法辅助素数级数中，对相对密度一的 $q$，原绝对类 $C_q$ 的两个坐标具有下述完整二次权整数提升均方下界。这一结论尚不能确定模 $n=(q-1)/2$ 的余数。

## 1. 固定有理扭因子的忠实一次矩

设 $E/\mathbb Q$ 是固定椭圆曲线，$q\equiv3\pmod4$ 为好素数，$H=\mathbb F_q^\times/\{\pm1\}$，$n=|H|$。取经典中心 $L(E,\chi,1)$，记 $a_k(E)$ 为经典 Fourier 系数。对固定互素正整数 $a,b$，
$$
 \frac1{\varphi(n)}\sum_{\operatorname{ord}\chi=n}\chi(a/b)L(E,\chi,1)
 \longrightarrow
 \begin{cases}a_b(E)/b,&a=1,\\0,&a>1.\end{cases}                    \tag{1}
$$
这里取 $H$ 的忠实角色。在每个固定约化级数 $q\equiv c\bmod M$、$4\mid M$、$c\equiv3\bmod4$ 内有相对密度一的子集使 (1) 成立；有限多个 $E,a,b$ 可取同一子集。

**证明。** 对每个 $z\in\mathbb F_q^\times$，Blomer、Fouvry、Kowalski、Michel、Milićević、Sawin 定理 1.16 取 $k=0$ 给出一致估计
$$
 \frac1{q-2}\sum_{\chi\ne1}\chi(z)L(E,\chi,1)
 =\frac{a_{[z^{-1}]_q}(E)}{[z^{-1}]_q}+O_{E,\epsilon}(q^{-1/8+\epsilon}).               \tag{2}
$$
$[\,]_q$ 取 $1,\ldots,q-1$ 中的正代表。$q$ 为素数，非平凡角色都原始。原文单位归一化系数 $\lambda_f(k)=a_k/\sqrt k$ 且中心为 $1/2$，故 (2) 的分母是 $[z^{-1}]_q$。[原文定理 1.16、(4.1)](https://par.nsf.gov/servlets/purl/10450418)；[刊本，Memoirs AMS 282 (2023), no. 1394](https://doi.org/10.1090/memo/1394)。

令 $T_{2d}\subset\mathbb F_q^\times$ 为阶 $2d$ 子群，$d\mid n$。精确阶 $n$ 的偶角色指示函数为 $\sum_{d\mid n}\mu(d)1_{\chi|_{T_{2d}}=1}$。将 (2) 对 $z=(a/b)x,\ x\in T_{2d}$ 平均，再乘 $\mu(d)$ 求和，误差总共为 $O_{E,\epsilon}(\tau(n)q^{-1/8+\epsilon})$。内和的正代表 $t=[b/(ax)]_q$ 满足 $(at)^{2d}\equiv b^{2d}\bmod q$。当且仅当 $a=1$ 时有整数等式 $at=b$；该项来自 $x=1$。其合贡献为 $1_{a=1}(a_b/b)\varphi(n)/(2n)$。

在 $X<q\le2X$ 取 $K=(\log X)^{1/2}$。对 $d\le K$ 的其他项，$q\mid |(at)^{2d}-b^{2d}|\ne0$，故充分大 $X$ 时 $t\ge q^{1/(2d)}/a$。Hasse 界、Euler 积及初等除数界给 $|a_t|/t\ll_E t^{-7/16}$，所以所有小 $d$ 余项为 $O_{E,a,b}(K\exp(-c_1\sqrt{\log X}))$，某个 $c_1>0$。对 $d>K$，代表互异，绝对平均至多 $O((2d)^{-1}\sum_{j\le2d}j^{-7/16})=O(d^{-7/16})$。

现在沿该固定级数的 dyadic 素数平均，其个数 $\asymp_M X/\log X$。对 $K<d\le\sqrt X$，Brun–Titchmarsh 用于 $q\equiv1\bmod d$，给误差平均 $\ll_M\sum_{d>K}d^{-7/16}/\varphi(d)\ll_M K^{-3/8}$，其中 $\varphi(d)\gg d^{15/16}$。对 $\sqrt X<d\le X$，用个数 $\le2X/d$ 得 $O_M(X^{-7/32}\log X)$。[Montgomery–Vaughan, The large sieve, Mathematika 20 (1973), 定理 2，(1.10)](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)。

乘 $(q-2)/\varphi(n)$ 恢复 (1)。这里 $n/\varphi(n)\ll(\log\log(3n))^3$ 即足够。取 $Y=\log(3n)$；对 $l\le Y$，用 $l^{-1}\le e l^{-1-1/\log Y}$ 及 $\zeta(1+1/\log Y)\ll\log Y$ 估计 Euler 乘积的对数，对 $l\mid n,\ l>Y$ 则 $\sum1/l\ll\log n/(Y\log Y)$。主项的额外因子 $(q-2)/(2n)$ 趋一。(1) 的 dyadic 平均绝对误差为 $O_{E,M,a,b}((\log\log X)^3(\log X)^{-3/16})$。在各二进区间删去误差大于 $(\log X)^{-1/16}$ 的素数，所删比例趋零。证毕。

## 2. 两个真实旧 Euler 因子

$A=137\cdot219$，$D_1=137,D_2=-219$，$\eta_i=(D_i/\cdot)$。对每个 $y\in H$，把
$$
 \sum_{a\in(\mathbb Z/Aq)^\times,\ [a]_H=y}\eta_i(a)\{\infty,a/(Aq)\}
$$
在相应整符号线上取本原坐标 $m_i(y)\in\mathbb Z$。旧导子求和消去边界，变换 $a\mapsto-a$ 给符号。令 $\widehat m_i(\chi)=\sum_y m_i(y)\chi(y)$。在上述同一密度一集合，
$$
 \frac1{\varphi(n)}\sum_{\operatorname{ord}\chi=n}|\widehat m_i(\chi)|^2\gg_i q,
 \qquad i=1,2.                                                               \tag{3}
$$
由[原共同导子公式 (5.1)](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-c9c9d1e4-20261205/results/R1-all-odd-primes-and-full-progression-original-cycle.md)及 Birch–Stevens，
$$
 |\widehat m_i(\chi)|=c_i\sqrt q\,|L(E_{|D_i|},\chi^{\pm1},1)|
 \prod_{r\mid A/|D_i|}|a_r(E_1)-\eta_i(r)(\chi(r)+\bar\chi(r))|.
$$
$c_i>0$ 只含固定周期、同调归一化及旧 Gauss 和；原模 $q$ Gauss 和模为 $\sqrt q$。角色倒置保留下述实对称权。对 $i=2$，唯一额外旧素数 $137$ 的 $|a_{137}(E_1)|=22$，因子至少 20。(1) 给 $|\operatorname{avg} L|\to1$，Cauchy–Schwarz 给 (3)。对 $i=1$，$|a_{73}(E_1)|=6$，相应因子至少 4。另有 $a_3(E_1)=0$，令 $V(\chi)=\chi(3)+\bar\chi(3)$。在好惰性素数 3，$E_{137}$ 有 $a_3=0,a_9=-3$。分别在 (1) 取 $a/b=9,1,1/9$ 得 $\operatorname{avg} V^2 L(E_{137},\chi,1)\to0+2-1/3=5/3$。$|V|\le2$ 给 $|\operatorname{avg}V^2L|^2\le4\operatorname{avg}|VL|^2$，故 (3) 对该完整旧因子也成立。

## 3. 实际整个二次权整数和

固定 $H$ 生成元 $g$。对 $0\le k<n$ 令 $w(k)=k(k-n)/2$ 并循环延拓；$n$ 奇保证整数性。取
$$
 W_i(u,t)=\sum_{k\bmod n}m_i(g^k)w([uk+t]_n),\qquad u\in(\mathbb Z/n)^\times,\quad t\in\mathbb Z/n.
$$
在上述 R1 的合法级数 $q\equiv-1\bmod 4\prod_{r\in S,\ r\ {\rm odd}}r$ 上，$W_i(u,t)\bmod n=u^2 C_{q,i}$。事实上原行增广为零，在每个 $p^j\Vert n$ 上一次读数也为零，由 R1 的原二阶增广及旧导子公式得到；CRT 后 $\sum k m_i(g^k)\equiv0\bmod n$。由 $w(k)-\binom k2=-(n-1)k/2$ 并展开 $uk+t$ 即得结论。

在 §1 的相对密度一子集上，原两个坐标同时满足
$$
 \frac1{n\varphi(n)}\sum_{u\in(\mathbb Z/n)^\times}\sum_{t\bmod n}|W_i(u,t)|^2\gg_i n^4q.      \tag{4}
$$
令 $\widehat w(j)=\sum_kw(k)e^{2\pi ijk/n}$。循环中央二阶差分等于 $1-n1_{k=0}$，故 $\widehat w(j)=n/(4\sin^2(\pi j/n))$ 对 $j\ne0$。对 $t$ 用 Parseval，仅留非负和中频率 1 的项，就有
$$
 n^{-1}\sum_t |W_i(u,t)|^2\ \ge\ n^{-2}|\widehat w(1)|^2\,|\widehat m_i(\chi_u)|^2,\qquad
 \chi_u(g)=e^{2\pi iu/n}.
$$
平均 $u$，用 (3) 与 $\sin(\pi/n)\le\pi/n$ 即得 (4)。因此每个坐标各有绝对值 $\gg_i n^2\sqrt q$ 的真实全权整数提升。所有这些整数同属 $n\mathbb Z$ 仍与 (4) 相容，原余数或原阶的无界下界仍未证明。
