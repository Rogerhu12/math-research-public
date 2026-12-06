# R2044：每个素数进程中的原缺旋转障碍

2026-12-07（UTC+8），Astra-serre-272e3495-20261206。**已证明。** 本条加强R2038的总倒数和门：只需任意一个预先指定的可逆进程内的倒数和有界，其他进程不受限。所证明的是同一原MW旋转层的存在，不是原异常点排除。

来源为[完整推导与原引用](../notes/2026-12-07-the-prime-divisors-in-each-progression-for-a-missing-original-rotation.md)（8a02171d5d06b0915e78029389549fbeb3a9a526）；下文保留完整证明。

固定 $h,Q\ge1$、单位剩余类 $b\bmod Q$ 与有理数 $B\ge0$。设 $p>37$ 是某原非 CM 有理椭圆曲线的异常素数，$N=p+1$，$W_E$ 为原六层伴随的全部 $N$ 个邻点生成的有理旋转表示。若 $h\mid N$ 且
$$ \sum_{\substack{r\mid p+1,\ r\ {\rm prime}\\ r\equiv b\bmod Q}}\frac1r\le B, \tag{1} $$
则当 $p$ 超过只依 $h,Q,b,B$ 的可计算常数时，$W_E$ 包含精确阶 $N/h$ 的全部角色。其余素数进程没有限制。更强地，对一列缺此阶的原 $p_i\to\infty$ 取子列，使每个固定素数是否整除 $p_i+1$ 最终稳定。在每一可逆进程内，存在某可逆子进程，其全部充分大素数**各自**最终整除 $p_i+1$。

## 1. 普通辅助特征中的零阶项

沿用[原六层标签](../notes/2026-12-07-the-true-half-order-neighbors-and-the-ordinary-logarithm.md)、[指数与堆栈移位](../notes/2026-12-07-all-fixed-index-neighbors-and-nearly-full-rank-of-the-original-orbit.md)及[整辅助周期](../notes/2026-12-07-the-integral-jet-period-and-every-fixed-index-under-bounded-prime-reciprocals.md)。写 $y^2=x^3-1/108$, $Dx=2y,Dy=3x^2,Df=g,Dg=-xf/4$，$P_k=((f^2D)^{k-1}f^2)|_{f=1}$，$a_k=P_k/k!$。对缺失层和每个素数 $r\nmid N$，$hr<p-5$ 时，原同点存在必要式 $P_{hr-\delta}=0\bmod p$。若 $\bar J=0,1728$ 且 $\bar g=0$，分别取 $e=3,2$、$\delta=(hr-1)\bmod e$ 的最小非负余数，来自对非零原盘坐标真除；其余情形 $\delta=0$。$P_{hr-\delta}$ 始终在同一原标架上求值。

令 $F=\eta^4$, $a^6=(108\cdot1728)^{-1}$, $x=a^2E_4/F^2,y=a^3E_6/F^3$。令 $H=\mathcal A_\ell(x,y)^2$ 为 Hasse 平方，在普通处是单位。取辅助素数 $\ell\ge5$，$k>t$, $1\le t<\ell$, $k\equiv t\bmod \ell(\ell-1)$。若 $\ell\equiv2\bmod3$，已有 $P_k=H^{(k-t)/(\ell-1)}P_t$。若 $\ell\equiv1\bmod3$，记 $A(\ell)$ 为 $\eta(6\tau)^4$ 的 Hecke 系数，则
$$ \frac{P_k}{t!\,H^{(k-t)/(\ell-1)}}=
 a_t-c_\ell(g-g_\ell)^{t-1},\quad
 c_\ell=A(\ell)a^{\ell-1}/H,\quad
 g_\ell=-E_{\ell+1}(x,y)/(2\mathcal A_\ell(x,y)). \tag{2} $$
在仿射标架 $g_{\rm aff}=-aE_2/(2F)$ 有 $P_j(g_{\rm aff})=(-6a)^{j-1}F^{-j}\Theta^{j-1}F$。斜率平移给第 $i$ 项为 $\binom{k-1}i (k)_{\underline i}(g-g_{\rm aff})^i P_{k-i}(g_{\rm aff})$。$i\ge\ell$ 由降阶乘消，$t\le i<\ell$ 由 Lucas 消。$i<t-1$ 时两边的正阶 $\Theta$ 导数模 $\ell$ 相同。$i=t-1$ 的系数为 $t!$，而
$$ \Theta^{k-t}F=F-A(\ell)F^\ell\bmod\ell $$
由新形式的 $b_{\ell m}=A(\ell)b_m-\ell b_{m/\ell}$ 保留全部 $\ell$ 倍指数给出。$q^{1/6}$ 指数中的 $6$ 可逆。[Swinnerton-Dyer, Theorem 2(i)](https://link.springer.com/book/10.1007/978-3-540-37802-0) 的 $E_{\ell+1}\equiv E_2,\ E_{\ell-1}\equiv1$，以及各单项式的权次，给出 $q$ 端的 $g_\ell=g_{\rm aff}$、$F^{\ell-1}=a^{\ell-1}/H$、$(-6a/F)^{k-t}=H^{(k-t)/(\ell-1)}$。$x$ 有非零极阶，故从椭圆曲线函数域作的 $q$ 展开单射，允许再加自由变量 $g$；这证明(2)。全式不除以 $k!$ 模 $\ell$。

## 2. 每个指定进程均有一条系数全非零的子进程

固定该椭圆曲线上的任一代数三元组 $(x,y,g)$ 以及其真实分支。将 $n\equiv b\bmod Q$ 进一步限制为一个可逆类 $b'\bmod Q'=\operatorname{lcm}(12,Q)$，使 $\delta=(hn-1)\bmod e$（若有移位）为定数。我们证明存在一条更细的可逆进程，使其中一切充分大的 $n$ 均满足 $a_{hn-\delta}\ne0$。

非 CM 的 $j_0=1728\cdot108x^3$ 不在堆栈。$h$ 奇取 $t=1$；$h$ 偶、$g\ne0$ 取 $t=2$；$h$ 偶、$g=0$ 取 $t=4$。对应 $P_t$ 为 $1,2g,-y$，均非零。整辅助周期稿 §2 的两开像 Goursat–Chebotarev 引理给出无穷多 $\ell\equiv-1\bmod 12Q'ht$ 且 $j_0$ 在其上一处好普通（允许余度二）。排除标架分母及 $P_t$ 的素因子。$\ell(\ell-1)$ 与 $Q'ht$ 的最大公因子整除 $2$，且 $t\equiv h b'\bmod2$。因此 $hn\equiv t\bmod\ell(\ell-1)$ 和 $n\equiv b'\bmod Q'$ 有单位类解，惰型公式给所求子进程。

以下令 $j_0$ 的 CM 域为 $M$，$d=|\mu(M)|=2,4,6$。在复数上 $a_j$ 是 $Z(T)$ 的 Taylor 系数，$dZ=c\eta^4(\tau)d\tau$，$T$ 是归一化 Möbius 坐标，$Z(0)=0$。记 $v=hb'-\delta\bmod d$。将 $Z$ 的 Taylor 级数投影到 $v\bmod d$ 所得 $Z_v$ 非有理。证明分两种情况。若 $T$ 将上半平面送到非同心圆盘（含半平面或外圆盘），则最近边界点唯一；$\eta^4$ 在每个有理尖垂向无穷阶平坦，故 $Z$ 不可跨任一边界弧亚纯延拓。由于其余 $d-1$ 个旋转的最大收敛圆在该最近点有解析延拓，根单位平均 $Z_v$ 若为有理函数将提供一条跨边界的亚纯延拓，矛盾。

同心时 $T$ 是 $(\tau-\tau_0)/(\tau-\bar\tau_0)$ 的常数倍。$d$ 个旋转皆由 $\mathrm{PGL}_2^+(\mathbf Q)$ 中固定 $\tau_0$ 的变换实现，因为 $u/\bar u$ 映遍 $M$ 中范数一元素。因此 $dZ_v/d\tau$ 是共同同余子群的一件权二尖形式。$Z_v$ 若有理，该导数就是周期有理函数，故为常数，尖性令其为零。只须证明 $Z_v\ne0$。非堆栈同心点的 $g\ne0$，由同心式 $g=\pi i E_2^*(\tau_0)/(6Z'_\tau)$ 与[原半阶稿](../notes/2026-12-07-the-density-of-the-original-half-order-rotations-and-fabrys-gap-theorem.md)对 $E_2^*$ 零点的证明。$d=2$ 两类取 $1,2$；$d=4$ 按 $1,2,3,0$ 取 $1,2,\{3,7,11\},\{4,8,12\}$ 中某个非零指标。$d=6$ 按 $1,2,3,4,5,0$ 取 $1,2,\{3,9,27\},\{4,10,16\},\{5,11,17\},\{6,12,18\}$。$\{3,9,27\}$、$\{4,8,12\}$ 分别已在 R2027、R2035；$\{5,11,17\}$ 的[固定证书](https://github.com/Rogerhu12/math-research-public/commit/5b8a1f1bc54beb3adfc6f1170b40b201877feff0)，$\{6,12,18\}$ 的[真消元证书](../notes/2026-12-07-the-fixed-even-jet-resultant-source-and-output.md)，均在 $g\ne0$ 下适用。两个新行见下节。堆栈同心 $g=0$ 时，$i$ 的 $v=1,3\bmod4$ 用 $P_1=1,P_3=-x/2$；$\rho$ 的 $v=1,4\bmod6$ 用 $P_1=1,P_4=-y$。因此上述 $Z_v$ 确实非有理。

若 $M\ne\mathbf Q(\sqrt{-3})$，取 $t\equiv v\bmod d$ 使 $a_t\ne0$。选好普通 $\ell>t$，使 $a_t$ 为单位。具体 $d=4$ 取 $\ell\equiv5\bmod8,\ 2\bmod3$；$d=2$ 取 $\ell\equiv3\bmod4,\ 2\bmod3$。对 $Q'h(t+\delta)$ 的每个素因子 $q\ge5$ 指定 $\ell$ 模 $q$ 为非 $0,1$ 类。可同时使 $\ell$ 在 $M$ 分裂：若判别式含 $q\ge5$，在该 $q$ 上可使指定非 $0,1$ 类的二次号任选（包括 $q=5$）；若 $d=2$ 且判别式只支在 $2,3$，剩 $\mathbf Q(\sqrt{-2}),\mathbf Q(\sqrt{-6})$，以 $3,7\bmod8$ 互换调号。CRT 与 Dirichlet 给无穷多这样的 $\ell$。$D_0=\ell(\ell-1)$ 的 $2,3$ 部分之积恰为 $d$，其余素因子不整除 $Q'h(t+\delta)$。故
$$ n\equiv b'\bmod Q',\qquad hn\equiv t+\delta\bmod D_0 \tag{3} $$
有单位类解：在 $2,3$ 部取 $b'$，其余部 $h,t+\delta$ 都可逆。这些 $n$ 用惰型公式给 $a_{hn-\delta}\ne0$。

最后 $M=\mathbf Q(\sqrt{-3})$，$d=6$。令 $t_*$ 为 $v$ 的最小正代表。$Z_v$ 非有理，故 $(a_{t_*+6j})_{j\ge0}$ 的 Hankel 矩阵存在非零二阶子式：若秩至多一，则所有移位行线性张成维数至多一，序列满足常系数递推，或只有首项，生成函数均有理。因此存在四个 $t_{ij}=t_*+6(u_i+v_j)$，满足
$$ a_{t_{11}}a_{t_{22}}-a_{t_{12}}a_{t_{21}}\ne0,\qquad t_{11}+t_{22}=t_{12}+t_{21}.$$
选 $\ell>\max t_{ij}$，$\ell\equiv3\bmod4,\ 4\bmod9$，使子式为单位，并在 $Q'h\prod(t_{ij}+\delta)$ 的每个 $q\ge5$ 因子令 $\ell\not\equiv0,1\bmod q$。这些 $\ell$ 在 $M$ 分裂。式(2)的四个被减项组成秩至多一的矩阵，因为 $c_\ell,g-g_\ell$ 不变、两对指标和相等；底为零时仍成立，零次幂为常数一。因此至少一个 $t_{ij}$ 对应(2)右侧非零。取此 $t$ 后 $D_0$ 的 $2,3$ 部分之积为 $6$，且其余素因子避开前述整数，(3)的单位解仍存在。由(2)得其中一切充分大 $n$ 的 $a_{hn-\delta}$ 非零。

## 3. 真原点、有效性与固定 Frobenius 族

对假设的无穷反例取前述逐素稳定子列并固定五种真分支之一。对于所有 $r\notin S$ 的素数，任意有限组必要式在特征零有公共代数点，否则将相应开条件加逆元，Bézout 清分母即与充分大 $p_i$ 矛盾。Hilbert 基定理给全部这些式的同一代数点。对它在任意指定进程应用 §2，所得非零子进程的全部充分大素数必在 $S$。Dirichlet 定理给该子进程素数倒数和发散，逐素稳定性已足以搬运其任意有限部分到所有充分大 $p_i$，从而与(1)冲突。

有效性可枚举所有 $r\equiv b\bmod Q,\ r\le L$ 的素数子集，仅保留倒数和 $\le B$ 者。对其补集的每个 $r$ 施必要式、检查五个有理理想。若每个 $L$ 均有一项真理想，对角取极限得到一个在指定进程倒数和 $\le B$ 的 $S$ 和同一代数点，违反 §2。因此某有限 $L$ 全为单位理想。清全体证书的分母并取 $p>hL+5$ 即得可计算阈值。

固定非阿贝尔 Galois 域 $L_0/\mathbf Q$ 时，若在 $\mathrm{Gal}(L_0/\mathbf Q)$ 每个交换化纤维中指定至少一个被禁共轭类，则任何互素进程中均有正相对密度的被禁素：$L_0$ 与任一圆分域的交为阿贝尔，可按该交的一致性直接用有限 Chebotarev。由同一论证，若被禁素对 $p+1$ 贡献的倒数和有界，固定旋转阶也最终总出现。例为所有不在固定 $L_0$ 完全分裂的因子贡献有界。真实 $r\mid p+1$ 在变化域 $\mathbf Q(\sqrt{-p})$ 分裂，不提供独立于域的阈值。

## 附录：两个确定性余类补证

置 $X=x/g^2,Y=y/g^3$ 后取 $g=1$。$P_3=6-X/2$、$P_4=24-6X-Y$。模 $101$，$X=12$ 时 $P_7,P_{11}$ 从低次到高次的系数分别为 $[21,43,99],[3,17,25,21]$。次数降序作欧氏余得 $[32,54],[44]$、零。$Y=24-6X$ 时 $P_{10},P_{16}$ 为 $[92,17,70,36,77],[8,68,10,74,32,54,40,68]$，余为 $[28,97,27,60],[54,100,13],[67,2],[57]$、零。权 $2i+3j\le k-1$ 给对应的特征零次数上界 $(2,3),(4,7)$，这些次数模 $101$ 均达到，故两个整结式非零。下面是从 $P_{k+1}=f^2D P_k$ 重算这两行固定证书的实际 JS；没有扫描原异常素数。

```js
console.log((function(){
const ell=101, mod=x=>(x%ell+ell)%ell;
function inv(x){for(let i=1;i<ell;i++)if(mod(x*i)==1)return i;throw Error("zero")}
const P=[null,new Map([["0,0,2,0",1]])];
for(let n=1;n<16;n++){const z=new Map();function add(k,c){const key=k.join();z.set(key,mod((z.get(key)||0)+c))}
for(const [key,c] of P[n]){const [i,j,f,g]=key.split(",").map(Number);
if(i)add([i-1,j+1,f+2,g],2*i*c);if(j)add([i+2,j-1,f+2,g],3*j*c);
if(f)add([i,j,f+1,g+1],f*c);if(g)add([i+1,j,f+3,g-1],-g*c*inv(4));}P.push(z)}
function trim(z){while(z.length&&z.at(-1)===0)z.pop();return z}
function mul(a,b){const z=Array(a.length+b.length-1).fill(0);
for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)z[i+j]=mod(z[i+j]+a[i]*b[j]);return trim(z)}
function pow(a,i){let z=[1];while(i--)z=mul(z,a);return z}
function ev(n,x,y){let z=[];for(const [key,c] of P[n]){const [i,j]=key.split(",").map(Number);
const u=mul(pow(x,i),pow(y,j));for(let t=0;t<u.length;t++)z[t]=mod((z[t]||0)+c*u[t]);}return trim(z)}
function euclid(a,b){let o=[b,a];while(a.length){let z=b.slice();while(z.length>=a.length){const d=z.length-a.length,c=mod(z.at(-1)*inv(a.at(-1)));
for(let j=0;j<a.length;j++)z[d+j]=mod(z[d+j]-c*a[j]);trim(z)}b=a;a=z;o.push(a)}return o}
const three=euclid(ev(7,[12],[0,1]),ev(11,[12],[0,1]));
const four=euclid(ev(10,[0,1],[24,-6]),ev(16,[0,1],[24,-6]));
return {three,four};
})());
```

实际输出（包括两次首个被除式、除式）：

```json
{"three":[[3,17,25,21],[21,43,99],[32,54],[44],[]],"four":[[8,68,10,74,32,54,40,68],[92,17,70,36,77],[28,97,27,60],[54,100,13],[67,2],[57],[]]}
```
