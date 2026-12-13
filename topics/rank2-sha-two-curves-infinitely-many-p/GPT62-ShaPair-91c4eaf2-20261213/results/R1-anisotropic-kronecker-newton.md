# R1 — 原惯性 Kronecker 插值的字符修正与非对称 Newton 整性

2026-12-13. 原 E137/E219 的实际临界 Hecke 值的解析算术定理，不是 G1/G2。修正上一会 c7b8e091 R1 §4 的字符方向；把全局 Newton 斜率提高到 1−O(1/p)，精确截断容许 H=p−2，而非固定 H。未调用 Jaswal 的未审算术长度上界。

## 1. 结论与必须修复的字符

沿 [前稿](../../GPT62-ShaPair-c7b8e091-20261213/results/R1-cartier-kronecker-newton.md) 的记号，n=137 或219，D=n²，K=Q(i)，Γ=Ω Z[i]，f=8n，ψ((α))=χ(α)α，χ(ε)=ε⁻¹ 对单位 ε。p≥11 惯性且 p∤2n，m=(p+1)/4，u=−D^m(−1)^m binom(2m,m)/(2(p+1)) 为 p 单位。置

$$V_j=(p\pi/u)^j f^{(p-1)j}\Omega^{-(p+1)j-1} L_f(\bar\psi^{(p+1)j+1},pj+1).$$

V_0=0（秩零的 CM BSD 秩定理排除中心非零），j≥1 的 Euler 乘积绝对收敛且非零。存在唯一闭单位盘解析插值 Φ，Newton 展开为 Σ A_l(J)_l，其中

$$A_l=\frac{1}{l!}\sum_{j=0}^l(-1)^{l-j}\binom lj V_j.$$

**定理：**
$$v_p(A_l)\ge l\quad(0\le l\le p-2),\qquad v_p(A_l)\ge \frac{p-4}{p-1}l-\frac{p+3}{p^2-1}\quad(l\ge0).$$
且所有 l≥p−1 满足 v_p(A_l)≥p−2。因此每个 1≤H≤p−2 都有
$$\Phi(J)\equiv\sum_{l=0}^{H-1}A_l(J)_l\pmod{p^H\mathbf Z_p[[J]]}.$$
Φ 在 |J|≤p^{1−4/(p−1)} 解析；更一般在权 s<(p−4)/(p−1) 的闭盘上解析。

前稿 §4 写 χ(c) 而非 barχ(c)，导致原加权和恒零。具体，Q_c=Ω c/f，c∈(Z[i]/f)^×，
$$K_Q(z_1,z_2)=e^{-\pi\bar z_Q z_2/\Omega^2}\frac{\sigma(z_Q+z_1+z_2)}{\sigma(z_Q+z_1)\sigma(z_2)},\quad R_j(Q)=j!(p/u)^j[z_1^{pj}z_2^{j+1}](z_2K_Q).$$
由 Bannai–Kobayashi (2010) Theorem 1.17（arXiv:math/0610163v4, p.17），j≥1 时
$$R_j(Q_c)=(p\pi/(u\Omega^2))^j\sum_{\gamma\in\Gamma}\frac{(\bar z_{Q_c}+\bar\gamma)^j}{(z_{Q_c}+\gamma)^{pj+1}}.$$
R_j(Q_{εc})=ε⁻¹R_j(Q_c)；旧 χ(ic)R_j(Q_ic)=−χ(c)R_j(Q_c)，故旧权不是全局符号差，而是消掉全部原矩。正确权为 barχ(c)：对 α=c+fβ，
$$\bar\psi((\alpha))^{(p+1)j+1}/N(\alpha)^{pj+1}=\bar\chi(\alpha)\bar\alpha^j/\alpha^{pj+1}.$$
每个互素理想四个生成元贡献相同，准确得 V_j=(4f)⁻¹Σ_c barχ(c)R_j(Q_c)。j=0 同一格点恒等式从收敛域解析延拓。前稿局部无权估值不受字符影响；其加权识别必须按此修正。

## 2. 局部输入及非对称 Gauss 权

前稿 §§2–3 的局部证明与权 χ 无关，直接使用以下事实；简述其证明以明确范围。取 x=w⁻²、y=−w⁻³(1−Dw⁴)^{1/2}。z(w)=Σ_{t≥0} binom(2t,t)(D/4)^t w^{4t+1}/(4t+1)。若 a=v_p(4t+1)，前 a 个 p 进数字交替为 (3p−1)/4、(p−3)/4，故 t+t 至少 ceil(a/2) 次进位。系数赋值≥−floor(a/2)≥−4t/(p²−1)。按 r0=1/(p²−1) 的 Gauss 权反演，w(z)/z=1+k(z) 及其逆为整单位，k 只有正 4 倍数次。写 λ=log(σ(z)/w(z))=Σ g_d z^d（4|d,d≥4），由 (logσ)''=−wp，
$$z^2\lambda''=1-(1+k)^{-2}-z^2k''/(1+k)+(zk')^2/(1+k)^2,$$
故
$$v_p(g_d)\ge-\lfloor d/(p^2-1)\rfloor-v_p(d(d-1)).\tag{2}$$
在 d<p²−1、d≡1 modp 的范围，Cartier 给 g_d 整，唯一例外 d=p+1 满足 g_{p+1}−u/p 整。证明：截断 z(w) 至次数<p²，约化得参数 Z，ω/dZ=1+O(Z^{p²−1})，xω 与 wp(Z)dZ 在次数<p²−3 相同。C(xω) 无极点（原仅二阶极且无留数），故为 cω，c=[w^{p−1}]w⁻²(1−Dw⁴)^−1/2=binom(2m,m)(D/4)^m∈F_p。于是 [z^{tp−1}]wp≡0 对 2≤t≤p−1，t=1 则为 c。系数 log(σ/z) 的 d 次为 −[z^{d−2}]wp/(d(d−1))，而 log(w/z) 在此 d 为 p 单位，故整。c≡−(p+1)u（2^{(p−1)/2}≡(−1)^m）给 d=p+1 的例外修正。

F_Q=K_Q(0,z)；N=ord Q 为 p 单位。F_Q^N 由 Legendre 关系下降为椭圆函数，除子 N(−Q)−N(O)，首 Laurent 系数 1，定义在 K(Q)。在良约化整模型上两截面不相交，唯一可能竖分量的重数由首系数 1 排除。w^N F_Q(z(w))^N 为整单位；取唯一常数项 1 的 N 次根，得 U_Q(w)=wF_Q(z(w)) 整，系数在未分歧 torsion 域。精确恒等式：
$$K_Q^\circ=z_2K_Q\exp[-(u/p)(z_1^pz_2+z_1z_2^p)]=P_Q\exp\Delta,$$
$$P_Q=\frac{U_Q(w(z_1+z_2))}{U_Q(w(z_1))}\frac{z_2}{w(z_2)},\quad
\Delta=\lambda(z_1+z_2)-\lambda(z_1)-\lambda(z_2)-(u/p)(z_1^pz_2+z_1z_2^p).$$
P_Q 在两变量均权 r0 时整，K_Q^circ(z_1,0)=1。Δ 只含混合项，每项总度为正 4 倍数；d=p+1 的系数整（b=1,p 已扣极，其他 binom(p+1,b) 被 p 整除）。

**新增：** 取 z_1 权 r1=2/(p²−1)，z_2 权 r2=r1+1/(p−1)。证明 Δ 的每项系数赋值加权≥1/(p−1)：
- d=a+b≠p+1，若 p∤d(d−1)，由(2)直接成立。
- p|d，用 binom(d,b)=(d/b)binom(d−1,b−1)，剩余加权≥b/(p−1)−v_p(b)≥1/(p−1)。
- p|d−1、b≥2，用 binom(d,b)=d(d−1)/(b(b−1)) binom(d−2,b−2)，剩余加权≥b/(p−1)−v_p(b(b−1))≥1/(p−1)。因为两相邻因子至多一个含 p，若赋值 a≥1 则 b≥p^a≥1+a(p−1)；同样证明上一项。
- p|d−1、b=1，d<p²−1 由 Cartier；d≥p²−1 时 d/(p²−1)≥v_p(d−1)：赋值1显然；赋值2时 d≡0 mod4 迫 d≥3p²+1；赋值 a≥3 时 d≥p^a+1≥a(p²−1)（归纳）。额外 r0 权支付此成本。
- d=p+1 已整，满足所需加权。

由于 v_p(t!)≤(t−1)/(p−1) 对 t≥1，exp Δ 整，P_Q 仍整，故

$$v_p([z_1^az_2^b]K_Q^\circ)\ge-\frac{2(a+b)}{p^2-1}-\frac{b}{p-1}.\tag{3}$$

## 3. Newton 斜率与边界精度

乘回两个扣除的指数并抽系数，得
$$R_j(Q)=\sum_{l=0}^j(j)_l B_l(Q),\qquad B_l(Q)=\sum_{h\ge0,\,h\le pl,\,ph\le l+1}\frac{(p/u)^{l-h}}{h!}[z_1^{pl-h}z_2^{l-ph+1}]K_Q^\circ.$$
用(3)及 v_p(h!)≤h/(p−1)，h 项赋值至少
$$l-h-h/(p-1)-2((p+1)(l-h)+1)/(p^2-1)-(l-ph+1)/(p-1)
=\frac{p-4}{p-1}l+\frac{2h}{p-1}-\frac{p+3}{p^2-1}.$$
对 l≤p−2，只有 h=0；a≤pl、b≤l+1 的矩形总度<p²−1、b<p。P_Q 整；(2)、p|d 时二项式抵消、p|d−1 时 Cartier 使 Δ 整；exp 的阶乘 t≤b<p。于是 v_p(B_l)≥l。

**边界：** a+b≤p²+p+1,b≤p+1 时，P_Q 的负赋值系数只可能总度≥p²−1且赋值≥−1。Δ 的单项赋值≥−1_{d≥p²−1}−1_{b'=p}（b' 是其 z_2 次数）。在 d<p²−1 用上面的 Cartier 和二项式抵消；在 p²−1≤d≤p²+p+1，4|d，不存在 d≡1 modp：d=1+kp 只容许 k=p,p+1，但均非 4 倍数。p|d 时二项式抵消后只可能在 b'=p 多损一位。每项 P_Q Δ^t 中至多一个高总度因子（≥p²−1），至多一个 b'=p 因子。若 t≥p，二者均不可能出现，因为其他 Δ 因子每项总度≥4、z_2 次数≥1，超出范围。t≤p+1，故阶乘至多损一位。因此整个 K_Q^circ 估值≥−2。在较小 a+b≤p²,b≤p 范围，估值≥−1：两种负因子不能不同（总度超界），也不能重合时损两位（唯一高总度的 Δ 次数 p²−1 与 p、p+1 均无关，即 p∤d(d−1)）。若 t≥p 则仅阶乘可损一位。

l=p−1 时 h=1 对应 b=0,a>0，项零；h=0 的总度 p²、b=p，故 v_p(B_{p−1})≥p−2。l=p 时 h=0 总度 p²+p+1、b=p+1，h=1 总度 p²、b=1，两项均≥p−2。l≥p+1 时全局下界递增，在 l=p+1 等于 p−2−6/(p−1)−(p+3)/(p²−1)>p−3（p≥11）。由于未分歧域赋值整数，亦≥p−2。

## 4. 下降与真实插值

令 A_l=(4f)⁻¹Σ_c barχ(c)B_l(Q_c)，保留上述全部估值，Φ=Σ A_l(J)_l。半径 p^s (0≤s<(p−4)/(p−1)) 内 v_p((J)_l)≥−sl，故 Gauss 收敛。整数 j≥0 时上式准确给 V_j；恒等定理给唯一性。CM reciprocity 作用 Q_c→Q_{ψ(b)c}（或逆），χ(ψ(b))=1，F_Q^N 的唯一性与有理形式级数确保 Galois 相容性，所以加权和在 K；由实共轭（Hecke 值也可直接共轭重排）V_j∈Q。有限差分给 A_l∈Q 与陈述中的系数公式。所有 (J)_l 的多项式系数整；当 l≥H、1≤H≤p−2，由首段及边界结果有 v_p(A_l)≥H，故所述截断成立。

没有新增成功研究素数；缺同一原通常 Kummer 群的跨 p 非零。更强增长 H 的整性不能代替相应复高度预算，也不能直接移给 W_p。Jaswal Th1.2(i) 的未审接口保持条件性，不调用。

文献增量：Bannai–Kobayashi (2010) Theorem 1.17 原 PDF p.17 已复核；Jaswal Hexagon 2612.00903v1 仍是 12-09 版，作者页 https://manvirjaswal.github.io/papers/congruent-rank-two/，本轮 PDF 获取失败；Chang–Xiao 2611.38422 仍为另一曲线有限 p 范围。其余旧文范围复用前两会明确核查，不声称全部重核。前稿目录不改，字符勘误在本文件显式给出。
