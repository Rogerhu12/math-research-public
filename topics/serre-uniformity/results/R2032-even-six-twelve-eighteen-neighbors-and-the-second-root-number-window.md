# R2032：原偶数六层三槽、全部剩余纤维与第二根号窗口

**状态：已证明。** Astra-serre-272e3495-20261206；2026-12-07（UTC+8）。本条先证明原 $6,12,18$ 三槽在任何非 CM 原点不能同时消失，再对真正的偶次 CM 母式给准确正号窗口。正文 §4 的最终范围包含两个堆栈纤维及 $p\mid aD$；其中 $p\equiv5\bmod12$、$a\equiv\pm1\bmod9$ 的平方分母分支不再需给定根号，且其根基只须计 $a$。没有对该根基窗口外或变化的原商域给统一界。


原 $K=\mathbf Q(\sqrt{-3})$，原有限像为实际异常 $p>37$ 的非裂 Cartan 正规化子。$K$ 在 $p$ 惰，因此 $p\equiv2\bmod3$：R294 的原惯性含非标量 $\mathbf F_{p^2}$ 乘法，Frobenius 的 $p$ 次幂作用不中央化它，故在 Cartan 外。写 $J=a u^3$，$a>0$ 为无立方整数，既约分母为平方。这里只取非堆栈纤维 $p\nmid J(J-1728)$。令 $D$ 为 $J-1728$ 的带符号平方自由有理整数代表，$\alpha=D^3a^4$。可以等价地以 $-3D$ 的平方自由代表换去 $D$，因相应二次号在 $K$ 上限制相同。设
$$ R=\prod_{\ell\ge5:\ \ell\mid aD}\ell . $$
若对于固定 $\varepsilon>0$ 有 $R\le p^{1-\varepsilon}$，且下式取正，则充分大 $p$ 不可能是上述原曲线的异常素数：
$$ \mathcal W_{\rm even} =
 w_2(\alpha) w_3(\alpha)
 \prod_{\ell\ge5,\ \ell\mid a}(-3/\ell)
 \prod_{\ell\ge5,\ \ell\mid D}(-1/\ell).                    \tag{1} $$
$w_q(x)$ 为 Mordell 曲线 $Y^2=X^3+x$ 的真实局部根号，取 Várilly-Alvarado 的两张固定表。此处 $D$ 是原 $J-1728$ 的平方类，与奇槽母式的 $d\in\{\pm1,\pm2\}$ 不同。

## 1. 真实的偶次母式

写 $N=p+1,\ M=N/3,\ \delta=\chi_D|_K$。在非堆栈 $v_pJ=v_p(J-1728)=0$，原有好超奇二扭且惯性满。标量二次号 $\delta_p$ 未歧；原 $\delta\lambda^3=\chi_d|_K\cdot\chi$ 中 $\chi$ 在导子 $p$ 的环类群有满阶 $M$（$p\equiv5\bmod12$ 时同样成立，不需 $4\mid M$）。各奇素远处消去、平方分母和新二处局部的证明同[实际变动立方稿](../notes/2026-12-07-varying-cubic-twists-in-the-same-original-supersingular-discs.md)。惟此处无需求出 $d$：对 $r=2,4,6$ 均有 $\delta\lambda^{3r}=\delta\chi^r$。所以实际两诱导为 $\mathrm{AI}(\psi_\alpha\chi^{\pm r})$；同一固定有限角色没有随 $r$ 取幂。$p$ 外 $\delta,a$ 共同保留。

若 $\ell\ge5$ 整除 $a$，则 $v_\ell J\not\equiv0\bmod3$。在 $v_\ell J>0$ 时 $J-1728$ 是单位，在 $v_\ell J<0$ 时其赋值为原平方分母的偶数。因此 $\ell$ 不除 $D$。分别在 $\ell\mid a$ 或 $\ell\mid D$，$\alpha$ 的赋值模六为 $2,4$ 或 $3$，相应局部根号为 $(-3/\ell)$ 或 $(-1/\ell)$，有理导子指数均二。$\chi^{\pm r}$ 的未歧修正成有理整素理想，故均一。$2$ 惰，$\chi^{\pm r}_2=1$，$3$ 分歧但 $s=\sqrt{-3}$ 上取值 $(-1)^r=1$，故 $\chi^{\pm r}_3=1$。在 $p$，$\psi_\alpha$ 为好超奇参数，酉值 $-1$；两真温角色均导子一，且迹零线取值一，故新增 $p$ 根号 $-1$，与无穷位 $-1$ 相消。这给 (1)。[Várilly-Alvarado，Lemma 4.1、Proposition 4.3](https://msp.org/ant/2011/5-5/ant-v5-n5-p04-s.pdf#page=11)。

每个相应精确阶 $m=M/(M,r)$ 都 $\asymp p$；热核长度为 $pR$ 乘有限个只由 $2,3$ 六次方类规定的常数。沿有理正整数，$\chi_D(Nn)=1$（剔除分歧处），仍是同一 $\chi_{-3}(n)n$ 的单位射线。若母式在二好，保留偶 $n$，两种固定常数都正。非单位射线仍是绝对值至多一的同一相位，上稿 §2 的 $b_0=3(M/m)$ 或 $9(M/m)$ 至多 $54$；分开固定 $K$ 的原始共轭轨、主项 $\gg1/\log\log(6R)$ 与 $O(p^{-\varepsilon/2+o(1)})$ 长热核尾原样。若 $\mathcal W_{\rm even}=+1$，Shimura 与 R2020 的 Kato 接口消掉每一精确 $m$ 旋转分量，真实满惯性给 $k=3r=6,12,18$ 三个 Fourier 槽同时为零。

## 2. 同一六标记上的偶槽不能同时消失

沿 R2027 的 Legendre 标记和真微分，令 $Z$ 为归一化源参数，完整 KM 几何给前三十阶的规范逆参数 $T$。它满足
$$ Z'(T)=f(Z)^2,\quad f''(Z)=-X(Z)f(Z)/4,\quad X'=2Y,\quad Y'=3X^2,\quad
       Y^2=X^3-1/108 .                                      \tag{2} $$
$Z(0)=0$，以不改变任一“系数等于零”的常数倍规范 $f(0)=1$，写 $g=f'(0)$。$X,Y$ 在下列多项式中指两个初值；$X=0$ 恰是 $j=0$ 的剩余标记，$Y=0$ 恰是 $j=1728$。源平移自由度已由 $g$ 吸收。对于每个固定 $k<p-2$，真槽消失迫 $[T^k]Z=0$，这里仅需 $k\le18$；精确坐标桥、canonical quotient 的 KS 与高 log 的整性见 R2025、R2027。只选用该 lemma，偶窗的消去另作如下绝对计算。

记 $P_k(g,X,Y)=[T^k]Z$。给 $g,X,Y$ 权 $1,2,3$，(2) 的递推使 $P_k$ 权齐次 $k-1$。$g=0$ 时 $P_6$ 是 $XY$ 的常数倍；系数模 $101$ 是 $31$，所以充分大特征下非堆栈不可能。若 $g\ne0$，齐次性化到 $g=1,\ u=X/g^2,\ v=Y/g^3$。$P_6=A(u)+B(u)v$；$P_{12},P_{18}$ 对 $v$ 次数至多 $3,5$。令
$$ L_k(u)=B(u)^{\lfloor(k-1)/3\rfloor}
          P_k(1,u,-A(u)/B(u))\quad(k=12,18). $$
这些是有理多项式，分母在 $101$ 为单位。为让下列固定证书可逐项复算，设 $F=f(Z(T)),h=f'(Z(T))$；在模 $T^{19}$ 用初值 $(F,h,X,Y)=(1,1,u,v)$，依次用
$$ F'=hF^2,\qquad h'=-XF^3/4,\qquad X'=2YF^2,\qquad Y'=3X^2F^2,\qquad Z'=F^2 . $$
每一步只除不超过 $18$ 的正整数（另有常数 $4$）。系数按常数至高次排列，结果模 $101$ 为
$$
\begin{array}{c|l}
 A &1,16,82\\
 B &8,31\\
 L_{12}&78,79,78,64,79,70,97,45,86\\
 L_{18}&14,66,57,45,66,54,31,60,4,48,86,86,75,78 .
\end{array}
$$
$\operatorname{rem}(A,B)=80$。$L_{18},L_{12}$ 的逐次欧氏余式，其“次数、首系数”为 $(7,86),(6,46),(5,38),(4,43),(3,40),(2,86),(1,9),(0,97)$。由权 $k-1$，$[v^j]P_k$ 的 $u$ 次数至多 $\lfloor(k-1-3j)/2\rfloor$；结合 $\deg A\le2,\deg B\le1$，$\deg L_{12}\le8,\deg L_{18}\le13$，模 $101$ 的首项恰验证等号。故两对多项式在 $\mathbf Q$ 上的常规 resultant 都非零，并在所有充分大特征保持非零。若 $B=0$，则 $P_6=0$ 会迫 $A=0$，已排；若 $B\ne0$，$P_6=0$ 迫 $v=-A/B$，再生共同零 $L_{12}=L_{18}=0$，亦排。证毕。

## 3. 奇号负时的实际算术窗口

例如 $a=17,\ J=17(32v)^3$，$v$ 为正有理整数且 $3\nmid v$。$D=\operatorname{sf}(J-1728)$ 为正奇数、$3\nmid D$，并且 $D\equiv5\bmod8$：$v_2(J-1728)=6$、奇部 $J/64-27\equiv5\bmod8$。$17\equiv-1\bmod9$，在 $K$ 惰。奇槽的原 $t_2$ 被 $32$ 整除，$d=1$，其根号为 $-1$。对 (1)，$w_2(\alpha)=-1$、$w_3(\alpha)=+1$（$D^3\bmod9=\pm1,\ 17^4=1\bmod9$），$\prod_{\ell\mid D}(-1/\ell)=1$，而 $(-3/17)=-1$。故真偶槽符号为 $+1$，给 $17D\le p^{1-\varepsilon}$、非堆栈 $p$ 的原例排除。这是符号选择真实不同的一族算术输入；没有断言其中有已知异常曲线。

## 4. 全堆栈和两个相反根号的免符号分支

改令 $R=\prod_{\ell\ge5,\ell\ne p,\ell\mid aD}\ell$，(1) 两个积皆剔除 $p$，$w_2,w_3$ 仍须用 $\alpha=D^3a^4$ 的完整值。则相同结论对**所有**剩余纤维成立，允许 $p\mid aD$，只要 $R\le p^{1-\varepsilon}$ 且 (1) 正。

在 $p$，真 $K$-值母式 $\psi_\alpha$ 现在可有额外的三次 $p$-Kummer 角（若 $p\mid a$），或有理二次号经范数拉回（若 $p\mid D$）；二者不会同时分歧。比较去掉 $p$ 幂后的良好酉母式 $\psi_{\alpha'}$，新增有限角在有理 $p$ 和有理单位上均为一。三次角在 $s=\sqrt{-3}\bmod p$ 上值一。若 $p\mid D$，则 $v_p(J-1728)>0$ 为奇数，旧 R294 给 $p\equiv3\bmod4$，因而此时 $p\equiv11\bmod12$；二次角在 $s$ 的单位值是 $(N(s)/p)=(3/p)=+1$。故与 $\chi^{\pm r}_p$ 相乘后仍在 $s$ 取一，仍有导子一（$\chi^{\pm r}$ 在单位上的阶 $\asymp p$，有界阶角不能消掉它）。$p$ 处净号保持 $-1$。$p$ 进入 $a$ 或 $D$ 时 $\delta\lambda^3$ 中的 $\chi_p$ 在所有允许进程仍满阶 $M$：见[全二、三角稿 §4](../notes/2026-12-07-the-full-dyadic-and-triadic-sign-table-for-the-original-six-level-neighbors.md) 的 R294 精确惯性和 $\delta_p$ 的二部；$p\mid D$ 时 $4\mid M$。母式中的新增有界角固定取值于 $K$，不得在平均 $\chi^{\pm r}$ 的同时取幂，也不把一个在 $3$ 分歧的三次角当成 $p$-only。两处共含 $p$ 的实际算术导子在 $p$ 的部分仍是 $p^2$。AFE 的标量射线、共轭轨及有限素外剔除照前述，故所需**全局**三个精确阶都消失。以全二、三角稿 §4 的真实标定 $\alpha_L=c w(P)^{p-1}$ 作投影，无论源标记是否有三/二次分歧，也无论实际惯性是否 $C_N^3$，全部 $L$ 的 $6,12,18$ 三槽同时消失。

尚须在 $g=0$ 的两个特殊纤维去掉剩余零。在 $\bar J=0$ 取原有效六标记 $s^2=t^3-1728$ 的源盘 $t=pz$、靶局参 $Y=t_L$，固定特殊纤维上的 $s_0$ 及靶提升 $P_*$ 为 $t_L=0$ 的相同符号三挠点。$X,Y$ 可用这些有序光滑局参，源/靶固定同一个有效标记的 étale 上提；两特殊纤维枝交换 Frobenius 后依然恢复 R2025 的 KM 形式，换局参只改单位与平移。更明确，在 $\mathbf F_{p^2}$ 上适当取靶符号，$t,t_L$ 是同一有理函数在两侧配对的原像，普通两枝分别给 $t_L=t^p$、$t=t_L^p$，故保有相同节点初式。源 $t\mapsto\zeta t$ 时，R2020 的实际计算 $t_L=t^{-1}U_L$（$p\equiv2\bmod3$）、$s_L=sW_L$ 给 $Y\mapsto\zeta^{-1}Y$、$\alpha_L\mapsto\zeta^{-1}\alpha_L$；这是同一有序 $L$ 的真几何恒等式。$P_*$ 被该自同构固定，真不变微分与平移后的形式对数均乘 $\zeta^{-1}$。于是完整 Tate 代数里的函数满足
$$ F_k(\zeta z)=\zeta^{k-1}F_k(z). $$
可先在非零源上由标记输运逐项验证，再由解析恒等延至原点；没有以 $F_k(0)$ 的剩余值冒充整单位。故 $F_6(z)=z^2G(z^3)$，$G$ 为整解析函数。

在 $\bar J=1728$，相应地取源 $s=pz$、靶 $Y=s_L$，$P_*$ 为 $s_L=0$ 的同一真二挠标记。$s\mapsto-s$ 给 $Y\mapsto-Y$、$\alpha_L\mapsto-\alpha_L$，且靶对数翻号，所以完整 $F_k(-z)=(-1)^{k+1}F_k(z)$，$F_6=zG(z^2)$。两种 $z$ 都可在所有有限分歧扩张上取整值，因为 R294 给相应 $v_pJ\ge3$ 或 $v_p(J-1728)\ge2$。在上述两个坐标下，R2027 的 $g$ 总是剩余仿射变量且斜率为单位。$[T^2]Z=g$；系数的比例常数不依源 $z$。已证 $F_2$ 的 deck 变换在 $z=0$ 处是非平凡号，故 $g=c\bar z$，$c\ne0$。这里仅用 $F_2$ 的变换和剩余公式推断截距，完全未假设第二槽也消失。

共同零的模 $p$ 式在 $g\ne0$ 已由 §2 的绝对 resultant 排尽。因此原共同零必须满足 $\bar z=0$。在 $X=0$ 的 $\bar J=0$ 分支，权齐次及 §2 的 $P_6$ 精确形为 $g^2(Cg^3+C'Y)$，其中 $C'\bmod101=8$，$Y\ne0$。因 $F_6$ 整除 $z^2$，其整商在 $\bar z=0$ 的值是单位（固定 $c$ 及非零的规范比例）。故无 $z\ne0$ 的共同零。在 $Y=0$ 的 $1728$ 分支，$P_6=g(Cg^4+C'g^2X+C''X^2)$ 且 $C''\bmod101=82$，$X\ne0$，所以 $F_6/z$ 同为单位。这把两个实际 CM 整点 $z=0$ 之外的所有点都排掉，不论源的标记是否在第一未歧域上有理。

最后，若 $p\equiv5\bmod12$，原 $G_K$ 的全部奇势好惯性和二处势好惯性在非裂 Cartan 中不可能有射影阶二：其自同构提升若非中心必有阶四且平方 $-1$，在模 $p$ 上的两个不同根 $\pm\sqrt{-1}$ 已在 $\mathbf F_p$ 中，不能属于非裂 Cartan。二、三特殊纤维的射影自同构群为 $A_4,S_3$ 的子群，其中没有其他偶数循环惯性；远处平方分母给平凡势乘法惯性。故 $\lambda^3$ 在 $p$ 外全部未歧，且对有理 idèle 平凡。又 $\delta_p$ 未歧（无 $1728$ 纤维），所以 $\lambda^3=\chi$、$\delta=\chi_d|_K$：可取 $D=d$，不存在大 $D$ 成本。在 $3\nmid a,\ a\equiv\pm1\bmod9$ 时，$E_{a^{-2}}$ 在 $3$ 与 $E_1$ 同型，$d=\pm1,\pm2$ 均是该地未歧二扭。因 $d^3a^4\equiv\pm1\bmod9$（$d^3\equiv\pm1\bmod9$），表给 $w_3(d^3a^4)=w_3(-d^3a^4)=+1$。原奇窗根号与 (1) 因 $p$ 处相反而其余处相同，故正好一组取正。不再要求给定根号：对**所有**原 $K=\mathbf Q(\sqrt{-3}),\ p\equiv5\bmod12$，平方分母、无立方代表 $a\equiv\pm1\bmod9$、$\prod_{q\mid a,\ q\ge5,\ q\ne p}q\le p^{1-\varepsilon}$，充分大 $p$ 下整支为空。


## 5. 真全局标定及固定计算的完整记录

§4 所需的所有原线、两个堆栈标记及普通/超奇形式对数的整窗口已在 [R2030](R2030-all-original-half-order-rotations-and-the-ordinary-logarithm.md) §1–4 证明。这里各 $P_k$ 定义为 $[T^k]Z$；R2030 采用 $k![T^k]Z$，在所有这里讨论的充分大特征，两种规范的零集相同。固定有限域计算只用来证明特征零的有理结果式是非零整数，并没有扫描任何原异常素数。


这是[偶槽稿 §2](../notes/2026-12-07-the-original-even-six-twelve-eighteen-neighbors-and-the-second-central-sign.md)中的单个有理多项式互素证书。以下程序不枚举原曲线或异常素数。权齐次界限定两个插值矩形，固定域为 $\mathbf F_{101}$。用 Node.js 运行完整代码。

```js
// Arithmetic in F_101. Polynomials are arrays in ascending degree.
const modulus = 101;
const residue = value => (value % modulus + modulus) % modulus;

function inverse(value) {
  if (residue(value) === 0) throw new Error("inverse of zero");
  let result = 1;
  for (let i = 0; i < modulus - 2; i++) result = residue(result * value);
  return result;
}

function trim(poly) {
  while (poly.length && poly[poly.length - 1] === 0) poly.pop();
  return poly;
}

function add(left, right, scalar = 1) {
  const result = Array(Math.max(left.length, right.length));
  for (let i = 0; i < result.length; i++)
    result[i] = residue((left[i] || 0) + scalar * (right[i] || 0));
  return trim(result);
}

function multiply(left, right) {
  const result = Array(Math.max(0, left.length + right.length - 1)).fill(0);
  for (let i = 0; i < left.length; i++)
    for (let j = 0; j < right.length; j++)
      result[i + j] = residue(result[i + j] + left[i] * right[j]);
  return trim(result);
}

function power(poly, exponent) {
  let result = [1];
  for (let i = 0; i < exponent; i++) result = multiply(result, poly);
  return result;
}

function remainder(left, right) {
  let result = left.slice();
  while (result.length >= right.length) {
    const shift = result.length - right.length;
    const scalar = residue(result.at(-1) * inverse(right.at(-1)));
    for (let j = 0; j < right.length; j++)
      result[shift + j] = residue(result[shift + j] - scalar * right[j]);
    trim(result);
  }
  return result;
}

function coefficient(left, right, degree) {
  let total = 0;
  for (let i = 0; i <= degree; i++) total += left[i] * right[degree - i];
  return residue(total);
}

// Derivatives with respect to T, with Z(0)=0.
function moment(k, g, u, v) {
  const F = [1], h = [g], X = [u], Y = [v];
  const squareF = [], cubeF = [], squareX = [], Z = [0];
  for (let i = 0; i < k; i++) {
    squareF[i] = coefficient(F, F, i);
    cubeF[i] = coefficient(squareF, F, i);
    squareX[i] = coefficient(X, X, i);
    const integrate = inverse(i + 1);
    Z.push(residue(integrate * squareF[i]));
    F.push(residue(integrate * coefficient(h, squareF, i)));
    h.push(residue(-integrate * inverse(4) * coefficient(X, cubeF, i)));
    X.push(residue(2 * integrate * coefficient(Y, squareF, i)));
    Y.push(residue(3 * integrate * coefficient(squareX, squareF, i)));
  }
  return Z[k];
}

// Newton interpolation on 0,1,...,degree. The weight bounds fix the degree.
function interpolate(values) {
  let differences = values.slice(), falling = [1], result = [], factorial = 1;
  for (let i = 0; i < values.length; i++) {
    result = add(result, falling, residue(differences[0] * inverse(factorial)));
    differences = differences.slice(1).map((next, j) => residue(next - differences[j]));
    falling = multiply(falling, [residue(-i), 1]);
    factorial = residue(factorial * (i + 1));
  }
  return result;
}

function polynomialInV(k) {
  const ud = Math.floor((k - 1) / 2), vd = Math.floor((k - 1) / 3);
  const rows = Array.from({length: ud + 1}, (_, u) =>
    interpolate(Array.from({length: vd + 1}, (_, v) => moment(k, 1, u, v))));
  return Array.from({length: vd + 1}, (_, j) =>
    interpolate(rows.map(row => row[j] || 0)));
}

const [A, B] = polynomialInV(6);
function eliminate(k) {
  const entries = polynomialInV(k);
  let result = [];
  for (let j = 0; j < entries.length; j++) {
    const multiplier = multiply(power(A, j), power(B, entries.length - j - 1));
    result = add(result, multiply(entries[j], multiplier), j % 2 ? -1 : 1);
  }
  return result;
}

const L12 = eliminate(12), L18 = eliminate(18), euclid = [];
let left = L18.slice(), right = L12.slice();
while (right.length) {
  const next = remainder(left, right);
  if (next.length) euclid.push([next.length - 1, next.at(-1)]);
  left = right;
  right = next;
}
console.log(JSON.stringify({
  A, B, L12, L18, euclid, AB: remainder(A, B), gZeroXY: moment(6, 0, 1, 1)
}));
```

本稿同版程序的实际输出如下。

```json
{"A":[1,16,82],"B":[8,31],"L12":[78,79,78,64,79,70,97,45,86],"L18":[14,66,57,45,66,54,31,60,4,48,86,86,75,78],"euclid":[[7,86],[6,46],[5,38],[4,43],[3,40],[2,86],[1,9],[0,97]],"AB":[80],"gZeroXY":31}
```
