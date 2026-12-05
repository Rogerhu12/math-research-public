# 全局路线核验

完整纤维与实二次根域的数学证明已登记为 [R1929](../results/R1929-complete-middle-fibres-and-real-quadratic-isogeny-fields.md)。以下保留相关高度方向和固定层一手文献的核查。

## R1838 的高度方向

直接核对 Le Fourn 原文 (7)、命题 4.1 和定理 4.2 的证明。令 $m=p^b$，假设 $E[m]$ 的像落在非分裂 Cartan 正规化子中，$K$ 为模 $p$ 的二次商域。其在 $G_K$ 上落入交换 Cartan。取未分歧二次代数 $R/\mathbf Z/m$ 中剩余非标量 $u$，将 $E[m]$ 识作秩一 $R$-模。图 $G=\{(x,ux)\}$ 定义于 $K$。令 $\phi:E^2\to B=E^2/G$，$\psi\phi=[m]$，则 $\deg\psi=m^2$。

在每个复嵌入下固定有向周期基，映射 $v\mapsto v/m$ 把模 $m$ 周期与 $E[m]$ 识别。$\det(x,ux)=c\,\mathrm N(x)$，其中 $c=\det(1,u)$ 是单位。剩余域的范数满，主单位的逐层提升由剩余域迹满给出，故可取行列式一。由 $\mathrm{SL}_2(\mathbf Z)\to\mathrm{SL}_2(\mathbf Z/m)$ 满，所得两列可提升为实际整周期基 $(\omega_1,\omega_2)$。图中包含 $(\omega_1/m,\omega_2/m)$ 的剩余类，故 $d\psi(\Omega_B)$ 确含上述基对。这个论证对每一嵌入有效，正是命题 4.1 的条件。用 $[K:\mathbf Q]=2$ 及 (7) 得
$$
 p^b\ \le\ 2\sqrt{10^7}\left(\max\{h(j(E))/12+2.38,985\}+4\log2\right).
$$
取 $b=1$ 无须任何新高度上界、秩零商或根数条件，且不要求 $j$ 整。方向是 $p$ 受高度控制。若另在同一批实际点上证 $h(j)\ll p^2\log p$，则那里充分大的 $p$ 不会有 $b\ge3$；$b=1$ 仍在。原文定理 4.2 也直接包含单个模 $p$ Cartan 的估计。[Le Fourn, *Surjectivity of Galois representations associated with quadratic $\mathbf Q$-curves*, Math. Ann. 365 (2016), 173–214，原稿 pp. 18–20](https://arxiv.org/pdf/1212.4713#page=19)。

## 5. 固定层文献

Bisatt–Furio–Lombardo 的定理 1.1 在假设模 $p$ 像已落入正规化子之后分类 $p$ 进像，允许正规化子深度为一。Jaswal 的两份 2026 预印本分别报告 $25$ 级九个 CM 点与 $121$ 级七个 CM 点。后者的 Hecke 交数公式以两个适合的 CM 除子为输入。Arango-Piñeros–Najman–Zureick-Brown 的 $121$ 级预印本采用至秩一曲线 $X_{\rm ns}^+(11)$ 的映射与下降，作者声明尚未完全核查其证明。这些固定层结论不解决 $S_p$ 在无界素数上能否非空，两类投影仍然开放。[Bisatt–Furio–Lombardo, 定理 1.1](https://arxiv.org/html/2603.04021v2)；[Jaswal，25 级](https://manvirjaswal.github.io/papers/xns-25/)；[Jaswal，121 级](https://manvirjaswal.github.io/papers/xns-121/)；[Arango-Piñeros–Najman–Zureick-Brown，121 级](https://hexagonmath.org/2611.00231v1)。
