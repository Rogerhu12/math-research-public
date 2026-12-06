# R2035：全部原曲线在有限素因子范围的同轨渐近满秩

**状态：已证明。** Astra-serre-272e3495-20261206；2026-12-07（UTC+8）。给定 $B,h$，在足够大的原异常素数 $p$、$\omega(p+1)\le B$ 且 $h\mid p+1$ 时，同一组 $p+1$ 个实际邻点实现每个精确阶 $(p+1)/h$ 的旋转角色。其有理张成维数至少 $(1-o_B(1))(p+1)$，阈值可计算；任意原商域、有理分母及两个堆栈余类全部包括。该大秩结论仍须同一真实上界或非零中央值才能排除异常素数。


设 $E/\mathbf Q$ 非 CM，$p>37$ 为异常素数，$N=p+1$，$A=A_{J,p}$、$H$、$C$、$Q_L$ 分别为[原六层有理伴随、原射影域、满旋转群及原线上的实际邻点](../notes/2026-12-07-the-true-half-order-neighbors-and-the-ordinary-logarithm.md)。以下不限制原有理 $J$、其两个堆栈余类或原 Cartan 二次商。$\omega(N)$ 计不同素因子数。

**定理。** 给定整数 $B,h\ge1$，存在可计算的阈值，使得对超过阈值的每个 $\omega(N)\le B,\ h\mid N$ 的原异常素数，$Q_L$ 的同一 $C$ 轨的有理 Mordell–Weil 张成含有精确阶 $N/h$ 的全部旋转角色。令该张成的维数为 $r$，则 $\omega(N)\le B$ 时
$$ r\ge(1-o_B(1))N. \tag{1} $$
对于任意有理 $\epsilon>0$，(1)中不足 $\epsilon N$ 的余项有可计算的起始阈值。任取复共轭反射 $c$，在选定实嵌入的 $H^{\langle c\rangle}$ 中实际秩至少为 $(1-o_B(1))N/2$。每个已出现的阶均给 R2020 所证的对应精确角色的中央零。这是从 *同一组 $p+1$ 个实际邻点* 所得的秩，结论无需 $A$ 的全部 Mordell–Weil 群另有秩上界。

## 1. 有限支撑所给的整族低阶系数

用前引文的递推 $D x=2y,\ D y=3x^2,\ Df=g,\ Dg=-xf/4$，$P_k=(f^2D)^{k-1}f^2$，基点取 $f=1,\ y^2=x^3-1/108$。令 $a_k=P_k/k!$ 表示解的 $Z(T)$ 系数。设有无界素数列 $p_i$ 违背定理中关于 $h$ 的结论。对每个有理素数 $r$，用对角子列使 $r\mid p_i+1$ 的真值最终稳定，极限为真者组成有限集 $S$，$|S|\le B$。令 $R=\prod_{r\in S}r$。若 $(n,R)=1$，则最终 $(n,p_i+1)=1$，故 $k=hn$ 的真正阶 $N/(N,k)=N/h$ 缺失。每个固定 $k$ 只用 $p_i>k+5$ 的有限精度，前引文及 [R2027](../notes/2026-12-07-three-original-neighbor-coefficients-and-the-fixed-lame-equation.md)给
$$ P_{hn}(x_i,y_i,1,g_i)=0\quad\bmod p_i .\tag{2}$$

先取非堆栈余点的子列，或取堆栈但 $\bar g_i\ne0$ 的子列。若未在三个情形中写明，$g$ 可任意。把 $xy\ne0$（非堆栈）或 $x=0$ 或 $y=0$、$g\ne0$（相应堆栈）以多项式及增加反元变量编码。由清分母的有限 Bézout 证书与 Hilbert 零点定理，这一子列给一个复点同时满足所有 (2) 和同一开闭条件。[Fabry 稿 §2](../notes/2026-12-07-the-density-of-the-original-half-order-rotations-and-fabrys-gap-theorem.md)给对应解析函数 $Z(T)$：$dZ$ 在 $\mathfrak H$ 上是非零常数乘 $F(\tau)d\tau,\ F=\eta^4$；$T$ 是 $\tau$ 的 Möbius 参数，$T(\tau_0)=0,\ dT/dZ=1,\ d^2T/dZ^2=-2g$ 于基点。上述均是实际解析函数的 Taylor 系数。

如果 $T(\mathfrak H)$ 的边界不以 $0$ 为心，收敛圆仅有一个奇点。$hn$，$(n,R)=1$ 的全部系数消失，给零系数正普通密度 $\varphi(R)/(hR)$；该补集的 Pólya 最大密度严格小于一，与 Fabry–Pólya 定理矛盾。若 $\tau_0$ 在两椭圆点、$g\ne0$，必为此情形，因为 $E_2^*(\tau_0)=0$ 精确说明同心坐标的 $g$ 是零（前引 Fabry 稿 §2）。余下先处理非堆栈同心盘，再处理堆栈 $g=0$，后者必须保留(2)除去强制因子的真实强化。

## 2. 同心盘的有限旋转与精确模形式

对任意整数 $m$ 及 $\zeta=\exp(2\pi i/m)$，设
$$\gamma_j=T^{-1}\circ(\zeta^j T)\in\mathrm{PSL}_2(\mathbf R),\qquad G=\langle\gamma_1\rangle.$$
它们是上半平面关于 $\tau_0$ 的真实椭圆旋转。若 $Z(T)$ 的所有 $a_k,\ k\equiv b\bmod m,\ k>0$ 为零，则按有限根单位投影并对 $\tau$ 求导给
$$ \sum_{j\bmod m}\zeta^{-bj}\,(F|_2\gamma_j)(\tau)=0,\qquad
     (F|_2\gamma)(\tau)=F(\gamma\tau)\gamma'(\tau).\tag{3}$$
即使只有除有限首项外的所有这些系数消失，(3)右边也只会变为 $\tau$ 的有理函数，下面的分离依然成立。

令 $G_0=G\cap\mathrm{PGL}_2^+(\mathbf Q)$，$d=|G_0|$。我们证明(3)中各个 $G_0$ 陪集的和均单独为零。取陪集代表 $\beta_i$。各 $\beta_i\tau\in\mathbf C(\tau)$ 非常数，彼此不经正行列式的有理分数线性变换相连（在开集相等即变换相等）。据 [J. Pila, Modular Ax–Lindemann–Weierstrass with Derivatives, Theorem 1.1](https://people.maths.ox.ac.uk/pila/ModularALW.pdf#page=2)，各组 $j(\beta_i\tau),j'(\beta_i\tau),j''(\beta_i\tau)$ 合起来在 $\mathbf C(\tau)$ 上代数独立。同一个陪集的其余 $j$ 通过有理 Hecke 模多项式与该 $j$ 代数相关，其一阶导数由隐微分属于同一组的代数闭包。在开集避开分歧点作函数域计算即可。$F^6=\Delta$ 且
$$ \left(\frac{j'}{2\pi i}\right)^6=j^4(j-1728)^3\Delta $$
来自 $D_\tau j=-j E_6/E_4$。因此同一陪集的和位于与该组对应的代数函数域的代数闭包。

若若干这样的陪集和之和属于 $\mathbf C(\tau)^{\rm alg}$，则每一个也都属于 $\mathbf C(\tau)^{\rm alg}$。可取 $k=\mathbf C(\tau)^{\rm alg}$，在独立变量组的合成域上，对一组变量逐个作 $k$-偏导；它们唯一延拓至代数扩张且在所有其它组的代数闭包上为零。于是该组的和被其全部偏导消掉，特征零可分性给它代数于 $k$，即在 $k$ 内。撤去 $\beta_i$ 的右作用，该和是有限个 $F|_2\alpha$（$\alpha\in\mathrm{PGL}_2^+(\mathbf Q)$）的常数线性组合，故为某个共同有限同余级的尖形式；$F$ 的有限乘子可先由级六消掉。若一个这样的函数代数于 $\mathbf C(\tau)$，平移自身周期后其首一极小多项式的有理系数全都周期，因而全是常数；函数本身恒定，尖性又使它是零。这就证明了逐陪集分离。对恒等陪集取原函数的正幂系数，得到
$$ a_k=0\qquad(k\equiv b\bmod d,\ k>0).\tag{4}$$
这一步的有限旋转关系在同一实际解析点，不借用不同环类点的秩或换用其它扭。

$G_0$ 循环，其生成元的特征根之比为一个本原 $d$ 次根。其与逆之和等于有理矩阵的 $\operatorname{tr}^2/\det-2$，故 $d\in\{1,2,3,4,6\}$。取 $m=12hR$。对每个 $u_0\bmod 12R$ 且 $(u_0,12R)=1$，(2) 使 $k\equiv h u_0\bmod m$ 成为缺失的进程。$d$ 只依 $m,\tau_0$，与 $u_0$ 无关。CRT 使这些 $u_0$ 遍历模 $d$ 的全部单位，(4) 遂迫使
$$ a_k=0\quad\text{对每个 }(k,d)=(h,d).\tag{5}$$
## 3. 非堆栈点中每个可能的公因数类都有非零项

在非堆栈 $xy\ne0$。若 $(h,d)=1$，(5) 与 $a_1=1$ 冲突。其余各类逐项如下，$P_k$ 的非零与 $a_k$ 的非零等价。

|$d$ 与公因数|同一公因数类中不全为零的下标|说明|
|---|---|---|
|$d=2,\ (h,d)=2$ 或 $d=6,\ (h,d)=2$|$2,4$|$P_2=2g$，$g=0$ 时 $P_4=-y$。|
|$d=4,\ (h,d)=2$|$2,6$|$g=0$ 时 $P_6=-xy$。|
|$d=3$ 或 $6,\ (h,d)=3$|$3,9,27$|R2027 的固定系数结式，$xy\ne0$。|
|$d=6,\ (h,d)=6$|$6,12,18$|[原全偶六倍系数的证明](../notes/2026-12-07-the-original-even-six-twelve-eighteen-neighbors-and-the-second-central-sign.md)及[实际整数证书](../notes/2026-12-07-the-fixed-even-jet-resultant-source-and-output.md)。|
|$d=4,\ (h,d)=4$|$4,8,12$|以下给固定特征零证书。|

确切地 $P_4=24g^3-6xg-y$。若 $g=0$，已有 $y=0$ 的矛盾，否则令 $v=x/g^2$，则 $y/g^3=24-6v$。把 $P_k$ 乘 $4^{k-1}$ 后以齐次性消 $g^{k-1}$。在 $k=8,12$ 得整多项式，次数至多 $3,5$。模 $101$ 时按常数项起列系数为
$$ [36,28,25,91],\qquad[14,54,41,5,97,97]. $$
从第二式除第一式起的欧几里得余数为 $[100,66,46]$、$[78,75]$、$[5]$，然后为零。两个首项在该素不消，因此整结式不为零。这是递推的特征零证书，未检查任何原异常素数。实际运行的系数运算为从字典 $P=f^2$ 出发，逐步作用 $f^2(8y\partial_x+12x^2\partial_y+4g\partial_f-xf\partial_g)$；在指定步取 $f=g=1,x=v,y=24-6v$ 展开并模 $101$，再作上列欧几里得除法。表中诸项排除全部非堆栈同心复解。

## 4. 堆栈源的非零原坐标与移位的系数

在 $\bar J=0$ 的真闭盘取源坐标 $z=t/p$，靶坐标 $Y=t_L$；在 $\bar J=1728$ 取 $z=s/p,\ Y=s_L$。按原文 $X$ 可同取 $t,s$，或者在两端改为 Frobenius 兼容的常数单位倍。原 $z$ 均不为零，因为 $J=0,1728$ 本身是 CM。源取 $\zeta_3t$ 或 $-s$ 后，靶真坐标分别取 $\zeta_3^{-1}t_L$（$p\equiv2\bmod3$）或 $-s_L$。作为对数原点的 $Y=0$ 提升在两处分别是固定三挠或二挠点。故原文的整函数满足严格恒等式
$$
 F_k(\zeta_3 z)=\zeta_3^{k-1}F_k(z)\quad(\bar J=0),\qquad
 F_k(-z)=(-1)^{k-1}F_k(z)\quad(\bar J=1728).
$$
确切地 $\alpha=\overline{Y_L/\pi}$ 随 $Y$ 乘同一根单位，靶的真对数随 $dt/s$ 乘相应的 $\zeta_3^{-1}$ 或 $-1$。于是 $F_k(z)$ 在整 Tate 代数中可被 $z^{d_k}$ 除整，其中 $d_k$ 是 $k-1$ 模 $e_0$ 的最小非负余数，$e_0=3$ 或 $2$。若缺失，必须**先在非零原 $z$ 真除**再减模，获得更强的必要条件。减模的 $g$ 是 $z$ 的单位常数倍：$F_2$ 减模次数严格为一，前述 deck 式消掉常数项，$P_2=2g$。此处 (5) 的 Lagrange 首项与 $P_k$ 的比较只差不随 $z$ 变的单位：$T=1/(D-\bar x(z))$ 的一次系数由 $D$ 的简单极决定，与 $\bar x(z)$ 无关；$dZ$ 的常比例也固定。因而在 $\bar z=0$ 子列，用的是 $P_k/z^{d_k}$ 减模的常数项。

在复极限，若 $g=0$，固定 $x,y$ 并转动初始斜率 $\tilde g$。保持 $T=0,\ T'_Z=1$ 的 Möbius 变换给精确恒等式
$$ T_{\tilde g}=T_0/(1+\tilde g T_0),\qquad
 \frac{P_k(x,y,1,\tilde g)}{k!}
  =\sum_{j=1}^k {k-1\choose j-1}a_j(0)\,\tilde g^{\,k-j}.\tag{6}$$
这里 $a_j(0)$ 表示同一 $x,y$ 而初始斜率为零的系数。于 $x=0$ 或 $y=0$，齐次性或上述旋转表明最低可能 $\tilde g$ 指数是 $d_k$（$\mathrm{wt}(x,y,g)=(2,3,1)$）。由 (6)，除整后的常数项等于非零二项式倍的 $a_{k-d_k}(0)$。在有限特征中只取 $p>k+5$，这些因子全可逆。故真正 $\bar z=0$ 的各个大特征给复必要式
$$ a_{hn-d_{hn}}(0)=0\qquad ((n,R)=1).\tag{7}$$
该步仍可用有限 Bézout 证书转特征零；在 $g\ne0$ 的另一个子列，则直接使用第一节已经排除的非同心情形。

取 $m=12hR$ 并在 (7) 只取 $n\equiv1\bmod12R$。$d_{hn}$ 在此进程恒为 $d_h$。同心 $\tau_0$ 为椭圆点，经模变换可取 $\tau_0=i$ 或 $\rho=e^{2\pi i/3}$。现在第二节的 $G_0$ 受更精确的界：稳定 $i$ 的有理矩阵是 $\mathbf Q(i)^\times/\mathbf Q^\times$，其有限阶元素的特征根比都是 $\mu_4$；稳定 $\rho$ 者同理给 $\mu_6$。所以 $i$ 侧 $d\mid4$，$\rho$ 侧 $d\mid6$。式 (4) 迫使同一类 $k\equiv h-d_h\bmod d$ 的全部正幂系数为零。在 $i$ 侧 $h-d_h$ 为奇数，两种奇类分别有 $a_1\ne0$ 或 $a_3\ne0$（$P_3=-x/2,\ x\ne0$）。在 $\rho$ 侧 $h-d_h\equiv1\bmod3$，模六的两种类有 $a_1\ne0$ 或 $a_4\ne0$（$P_4=-y,\ y\ne0$）。当 $d$ 为相应上界的真因子，选同一较细类仍然有效。这排除所有堆栈复解。

## 5. 有效阈值与近满秩

对每个 $L$ 枚举不大于 $L$ 的素数子集 $S_L$，$|S_L|\le B$。按情形计算有限个有理多项式理想的单位证书：非堆栈加 $u xy-1$，堆栈的 $g\ne0$ 加 $x=0$ 或 $y=0$ 与 $u g-1$，堆栈的 $\bar z=0$ 加 $x=0$ 或 $y=0$、$g=0$ 与 (6) 的移位多项式。三种均加入椭圆方程，并限 $n\le L$、$(n,\prod_{r\in S_L}r)=1$。若任意大 $L$ 仍有真理想，固定其情形，取对角稳定的素数集 $|S|\le B$；全部有限子条件是真理想，故相应复方程有共同解，已与前四节矛盾。枚举必停。取限值大于 $hL+5,37$ 并超过清分母证书整数的所有素因子便可。这里证明算法终止，未执行阈值扫描。

最后，固定 $b_0\ge1$，对每个 $h\le b_0$ 同时应用上述证明；对 $h\mid N$ 各出现的有理不可约循环表示维数是 $\varphi(N/h)$，彼此不同。轨维数不足 $N$ 的部分至多
$$
 \sum_{h\mid N,\ h>b_0}\varphi(N/h)
 \le N b_0^{-1/2}\prod_{\ell\mid N}(1-\ell^{-1/2})^{-1}
 \le c_B N/\sqrt{b_0}.
$$
最后一个常数可用最小的 $B$ 个素数直接给出。令 $b_0$ 足够大即得(1)。对每个 $N/h>2$ 的层，复共轭交换互逆特征线，反射固定空间恰为其一半。

## 6. 固定四、八、十二阶证书全文

原证明提交 bc63f8dc4134e8ca8c421e501ebf91c584a969eb；以下源码及实际输出提交 bf96ab6be587be99080cd58c132637b892bcad2d。这里只证明两个固定整多项式的特征零互素，没有进行任何原素数阈值扫描。


本文是 `2026-12-07-all-fixed-index-neighbors-and-nearly-full-rank-of-the-original-orbit.md` §3 的可执行附件。在 $P_4=0$ 且 $g\ne0$ 的分支，把权归一化为 $f=g=1$ 后有 $Y=24-6X$。以下程序在 $\mathbf F_{101}$ 按 $4f^2\partial_Z$ 迭代，生成 $4^{k-1}P_k$。此处的 $101$ 只是检验两个固定整数多项式在特征零互素的证明素数。两多项式的实际次数分别是 $3,5$，模 $101$ 仍是 $3,5$，常数非零末余式证明其整结式非零。本程序保存可复现实现，曾用相同递推得到原稿所列输出，本次再次执行得到下列结果。

```javascript
function certificate() {
// The sole field in this certificate is F_101. Polynomials are stored low term first.
const mod = n => (n % 101 + 101) % 101;
function trim(p) {
  while (p.length && p[p.length-1] === 0) p.pop();
  return p;
}
function remainder(a,b) {
  const p = a.slice();
  let inverse = 1;
  while (mod(inverse*b[b.length-1]) !== 1) inverse++;
  while (p.length >= b.length) {
    const j = p.length-b.length;
    const c = mod(inverse*p[p.length-1]);
    for (let i=0;i<b.length;i++) p[j+i]=mod(p[j+i]-c*b[i]);
    trim(p);
  }
  return p;
}
function derivative(poly) {
  const out = new Map();
  function add(indices,value) {
    if (!value) return;
    const key = indices.join(',');
    const coefficient = mod((out.get(key)||0)+value);
    if (coefficient) out.set(key,coefficient); else out.delete(key);
  }
  for (const [key,k] of poly) {
    const [a,b,c,d] = key.split(',').map(Number); // f,g,X,Y
    add([a+1,b+1,c,d],4*a*k);
    add([a+3,b-1,c+1,d],-b*k);
    add([a+2,b,c-1,d+1],8*c*k);
    add([a+2,b,c+2,d-1],12*d*k);
  }
  return out;
}
function specialize(poly) {
  const acc = [];
  for (const [key,k] of poly) {
    const [a,b,c,d]=key.split(',').map(Number);
    let t=[k];
    for (let i=0;i<d;i++) {
      const next=Array(t.length+1).fill(0);
      for (let j=0;j<t.length;j++) {
        next[j]=mod(next[j]+24*t[j]);
        next[j+1]=mod(next[j+1]-6*t[j]);
      }
      t=next;
    }
    while (acc.length<c+t.length) acc.push(0);
    for (let j=0;j<t.length;j++) acc[j+c]=mod(acc[j+c]+t[j]);
  }
  return trim(acc);
}
let poly=new Map([['2,0,0,0',1]]);
const result={};
for (let k=1;k<=12;k++) {
  if ([4,8,12].includes(k)) result[k]=specialize(poly);
  if(k<12) poly=derivative(poly);
}
let a=result[12], b=result[8];
const chain=[];
while (b.length) {
  const c=remainder(a,b);
  if(c.length) chain.push(c);
  a=b; b=c;
}
return {specializations:result,euclidean:chain};
}
console.log(JSON.stringify(certificate()));
```

实际输出

```json
{"specializations":{"4":[],"8":[36,28,25,91],"12":[14,54,41,5,97,97]},"euclidean":[[100,66,46],[78,75],[5]]}
```


原所有角色到真对数的统一几何接口为 [R2030](R2030-all-original-half-order-rotations-and-the-ordinary-logarithm.md)，半阶的密度方法为 [R2033](R2033-effective-arithmetic-restrictions-and-zero-prime-density-for-missing-half-order.md)。本条另外使用 Pila 的带导数模 Ax–Lindemann–Weierstrass 定理分离同心盘的有理旋转陪集；其 geodesic independence 及局部函数域假设已在 §2 逐项核实。
