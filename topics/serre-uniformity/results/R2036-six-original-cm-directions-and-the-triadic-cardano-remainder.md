# R2036：原六个 CM 方向的完整符号筛、偶数消去与三处 Cardano 余型

**状态：已证明。** Astra-serre-272e3495-20261206；2026-12-07（UTC+8）。本条把 R2034 的三奇方向连同三个真实偶方向全部接回同一原六层邻点，并给两个此前缺少的固定系数消去。结论是在明确根基窗口内的必要符号条件及若干原全纤维排除；六根全部为负的局部型确实未被这一符号论证排除。以下两部分完整保留同一原点、同一局部取向的证明。R2034 中 $p\equiv5\bmod12$ 的旧范围已经由 R2032 支付，本条不将它重新计作新增覆盖。

## A. 六方向及正侧三进余型


设原 $K=\mathbf Q(\sqrt{-3})$、$J=a u^3$、既约分母为平方，$a>0$ 无立方因子，$R=\prod_{q\ge5,\ q\ne p,\ q\mid a}q\le p^{1-\varepsilon}$，$p$ 充分大。全二、三角稿的有限二扭是 $\eta=\chi_d|_K$，原二扭 $\delta=\chi_D|_K$，$D=\operatorname{sf}(J-1728)$（可乘去 $-3$ 因子）。采用 R2034 的**同一实际** CM 嵌入和射影首标，
$$ \lambda=\delta\eta\,\kappa_m\xi,\qquad \xi^3=\chi,\quad
 \xi_p\text{ 本原 $p+1$ 阶},\quad \xi_2=\tau_2,\quad \xi_3(\sqrt{-3})=-1. $$
其中 $\kappa_m=\psi_{m^{-2}}/\psi_1$ 是同一有理 Kummer 角。这里不设 $2\nmid a$、$a\bmod9$ 或 $v_3J=0$。$\tau_2$ 是 $K_2$ 的非平凡温三次角，对有理 $2$ 和有理单位平凡；因 $K_2=\mathbf Q_2(\zeta_3)$ 未歧，$\varkappa_2$ 对应 $K_2(\sqrt[3]2)$，其在 $\mathbf F_4^\times$ 本原且在有理统一化元上平凡，故唯一一个 $e_2\in\{1,-1\}$ 给 $\tau_2=(\kappa_2)^{e_2}$。以下 $\kappa_2$ 的下标 $2$ 在该恒等式中指 Kummer 根数参数 $2$；$\tau_2$ 与所选 $\xi_p$ 的定向由全局 $\mu_3$ 抵消同时固定。

## 1. 六个符号

对 $i=0,1,-1$ 置
$$ b_{i,2}=a(m2^{e_2})^i,\qquad b_{i,3}=a m^i,\qquad
 S_i=\prod_{\substack{q\ge5,\ q\ne p\\v_q(am^i)\ne0\ (3)}}(-3/q),\qquad
 S_D=\prod_{\substack{q\mid D,\ q\ge5,\ q\ne p}}(-1/q). $$
局部求值只取有理三次方类，故参数可逐处换成立方代表，$w_\ell(x)$ 按原 Mordell 表计算。定义
$$
\begin{aligned}
 O_i&=-w_2(d^3 b_{i,2}^4)\,w_3(-d^3 b_{i,3}^4)\,S_i,\\
 E_i&= w_2(D^3 b_{i,2}^4)\,w_3(D^3 b_{i,3}^4)\,S_i S_D .
\end{aligned}                                                     \tag{1}
$$
实际原例必有 $O_0=O_+=O_-=-1$。若另有 $\prod_{q\ge5,\ q\ne p,\ q\mid aD}q\le p^{1-\varepsilon}$，亦必 $E_0=E_+=E_-=-1$。特别当 $p\equiv5\bmod12$，真 $D$ 可在 $K$ 上取为 $d$，偶筛也无额外判别式成本。

为证 (1)，在 $\psi_A\lambda^{-k}$ 中取 $i=-k\bmod3$，$k$ 固定。$k$ 奇时的二扭为 $d$、偶时为 $D$；母式的三次角在二处是 $\kappa_m^{-k}\tau_2^{-k}$，在三处是 $\kappa_m^{-k}$。$\xi_3^{-k}$ 对应三处未歧二次号的 $k$ 次幂，故奇侧要加负号在 Mordell 参数内。$p$ 的迹零 Gauss 层给奇侧 $+1$、偶侧 $-1$；若 $p\mid D$，R294 迫 $p\equiv11\bmod12$，额外角在 $s=\sqrt{-3}$ 的值 $(3/p)=1$，若 $p\mid a$ 或 $m$，其三次角也在此阶二类取一。两种总含阶 $\asymp p$ 的真 $p$ 角，导子恰一。无穷号 $-1$。远处 $q\mid D$ 与 $q\mid R$ 不交；$q\mid R$ 的真实三角在 $\kappa_m$ 也分歧，$m,a$ 的非零模三赋值使其中一个 $S_\pm$ 剥掉 $q$，另一个保留，所以
$$                          S_0 S_+ S_-=1.                     \tag{2} $$
没有新大素来自 $m$。未歧 $\xi_q$ 的修正对有理导子素平凡。于是得到 (1)。

六组都能消费。$i=0$ 的奇侧用 $3,9,27$（R2027），偶侧用 $6,12,18$（R2032）。$i=-1$ 奇用 $1$、$i=+1$ 奇用 $5,11,17$，单个 CM 方向与整源标记接口见 R2034。剩下 $i=+1$ 偶用 $2,8$、$i=-1$ 偶用 $4,10,16$。对 $3\nmid k$ 各轨的阶 $n=(p+1)/(p+1,k)$ 仍被三整除，因此 $K[C]$ 单向幂等适用；共轭取 $t\equiv1\bmod3$，$\xi_2^k$ 的相位不变。$n$ 可为奇数（当 $p\equiv5\bmod12$ 且 $k$ 偶）；此时 $t$ 的奇偶不作为条件：$\xi_p^k(s)=1$ 和 $\xi_3^k=1$ 已由 $k$ 偶而对整个轨恒定。Mellin 长度 $\ll p R$ 或 $p\operatorname{rad}_{\ge5,\ne p}(aD)$，固定 $2,3$ 角取有限表。若两、三处有共同分歧的独立符号相消，必须使用**乘积的实际局部 Euler 因子**；在二好时 $(2)$ 是有理惰素理想，标量主项保留偶数 $n'$；三处实际仍加性，因为 $w_3$ 对应一个 $E_{x}$ 加未歧扭，其判别式在三赋值为奇数。其余用 R2029/2034 的本原群迹和所有可见射线计数。

## 2. 尚缺两个偶轨的定阶消去

记 $P_k(g,X,Y)=[T^k]Z$，保 R2027 的统一规范。$P_2=g$ 且 $P_8(0,X,Y)$ 依权数为 $X^2Y$ 的常数倍，在固定 $\mathbf F_{101}$ 上系数 $60$。故 $2,8$ 共同消只余堆栈。在两堆栈 $F_2$ 对 $z$ 都有非平凡 deck 号，且 $\overline F_2$ 是单位倍 $z$，所以整 $F_2/z$ 在 $\bar z=0$ 为单位，排所有真实非零 $z$。

对 $4,10,16$，在 $g\ne0$ 按权数归一 $u=X/g^2,v=Y/g^3$，$P_4=A+Bv$，$B$ 为有理常数。用 R2032/34 的同一 $F'=hF^2,h'=-XF^3/4,X'=2YF^2,Y'=3X^2F^2,Z'=F^2$ 递推和 $L_k=B^{\lfloor(k-1)/3\rfloor}P_k(1,u,-A/B)$，模 $101$ 得
$$ \begin{array}{r|l}
 A&1,25\\ B&21\\
 L_{10}&67,53,40,35,44\\
 L_{16}&60,5,75,50,38,1,98,5 .
 \end{array}$$
欧氏余式的次数/首系数依次 $(3,46),(2,94),(1,15),(0,47)$。由权及 $\deg A=1$，总次数至多 $\lfloor(k-1)/2\rfloor$，即四、七，模 $101$ 首项证明等号，故特征零 resultant 非零。$g=0$ 时 $P_4=CY$，$C\bmod101=21$，只余 $1728$；该处 $P_4(g,X,0)=g(C'g^2+C''X)$，$C''\bmod101=25$。反射使真 $F_4$ 为奇函数，$F_4/z$ 于 $\bar z=0$ 为单位。结合真实全 $C$ 标号，即使分歧源也排完。

## 3. 符号表可以免去什么

对任一原数据，若
$$        \prod_i w_2(d^3 b_{i,2}^4) w_3(-d^3 b_{i,3}^4)=-1 , $$
由 (2) 知 $O_0O_+O_-=+1$，不需知道 $S_i$ 的具体分配便排除。若乘积为 $+1$，三奇根的乘积为 $-1$；此时只能按各个真实 $S_i$ 检查，不能从乘积断言非零。$R_D$ 超出窗口时任何偶侧正号也没有由此一阶矩支付。

对 $p\equiv5\bmod12$，二与远处三向小因子在两种奇偶轨相同（可取 $D=d$, $S_D=1$），所以
$$ \frac{E_i}{O_i}=
 -\frac{ w_3(d^3 b_{i,3}^4)}{w_3(-d^3 b_{i,3}^4)} .          \tag{3} $$
$d$ 在三为单位。$v_3b_{i,3}\not\equiv0\bmod3$ 时两 $w_3$ 相反；$v_3b_{i,3}\equiv0\bmod3$ 时，将其缩为单位，表给两 $w_3$ 相等恰在该单位三进立方。因此若 $[a]\in\langle[m]\rangle$ 于 $\mathbf Q_3^\times/\mathbf Q_3^{\times3}$，则有某个 $E_i=-O_i$，真六根至少一个正，原例排除。这包括 $3\mid a$ 且 $m$ 在三也有合宜赋值/单位方向的情形。反之若没有这个三进包含，则三个 $E_i=O_i$；六根此时并没有给六个独立符号。准确的剩余条件是所有三个 $O_i=-1$。

## 4. 五模十二的实际正侧

设 $p\equiv5\bmod12,\ J>1728$。R1927 §1 对平方分母给 $J-1728=3w^2$，$w\in\mathbf Q^\times$，在 $K$ 上的真实 $\delta=\chi_{-1}$，故 $d=-1$。$3$ 不整除分母，所以 $w\in\mathbf Z_3$。因 $\delta$ 在 $K_3$ 是非平凡**未歧**二次号，Frobenius 对三个非零二挠为换位。若潜好惯性在 $K_3$ 有三部，其三阶自同构在 $E[2]$ 亦有三阶（$\deg(\zeta_3-1)=3$，二在此为单位）。原模 $p$ 像在 $G_{K_3}$ 的可交换 Cartan 中，故该 Frobenius 中央化此惯性：在模 $p$ 上可见的交换关系，因实际有限惯性在 $E[p]$ 忠实，亦对实际惯性成立，再见于二挠。这与换位不中央化三循环矛盾。故此处绝无三惯性，$\kappa_{m,3}$ 未歧且反圆分，从而平凡。最小好化分歧指数无三因子（$K_3/\mathbf Q_3$ 只有二分歧），判别式缩放强制 $3\mid v_3 J$。令 $l=v_3w$。若 $l=0$ 则 $J=1728+3w^2$ 有赋值一，已排；若 $l\ge1$，则
$$             J=1728(1+(w/24)^2),\qquad v_3J=3 $$
（$-1$ 非三处平方）。若 $l\ge2$，$a$ 在三是立方，已由 (3) 排。若 $l=1$，则 $\delta$ 在 $\mathbf Q_3$ 分歧，$E[2]$ 的三分支没有三循环惯性，故其二挠分裂域在 $\mathbf Q_3$ 的投射群含换位而不含三惯性；惯性的换位所在子群正规，故全群正規这一换位，必含一个 $\mathbf Q_3$ 有理非零二挠点。等价地用 R1956 §1 的局部**阶四判别证明**（与该文的 $p\equiv1\bmod3$ 全表假设不同，这里只用其对有理 $j$ 的二挠三次式有根计算），在 $v_3J=v_3(J-1728)=3$ 时有理根迫 $J/27\equiv2\bmod9$。也可在模型 $y^2=x^3-3c x-2c,\ c=J/(J-1728)$ 直接验证：此 $c$ 为三进单位且 $c\equiv2\bmod3$，有根 $x\in\mathbf Z_3^\times$ 则 $x\equiv1\bmod3$，$x^3\equiv1\bmod9$，于是 $5c\equiv1\bmod9$、$c\equiv2\bmod9$。由 $J/27=64c/(c-1)$ 即给上述必要同余。故正侧的小 $R$ 余支必有
$$ v_3J=v_3(J-1728)=3,\quad J/27\equiv2\bmod9,\qquad \kappa_{m,3}=1 . $$
此时 $a$ 的三进单位立方类为 $\pm2$，三组 $w_3(-d^3 b_{i,3}^4)$ 全负，三组 $w_2(d^3 b_{i,2}^4)$ 亦全负（$d=-1$ 代两表）。所以 $O_i=E_i=-S_i$。必须再有 $S_0=S_+=S_-=+1$；若各远处惰素的三次分配有一组奇数就已排掉。若所有 $q\mid R$ 都在 $K$ 分裂，三个 $S_i$ 的确恒正，六根则全部负。这个局部签型有同一有理数据的例证 $J=3456=2\cdot12^3,\ J-1728=3\cdot24^2,\ R=1$，其三处上述赋值、单位都符合；不声称该曲线具有异常 $p$。这个例证说明六个符号本身可以全负，作为全体小 $R$ 原例的统一排除还需要另外的输入。

## 5. 专用固定系数的可运行复算

将下段接在[已经刊出的完整基础程序](../notes/2026-12-07-the-fixed-even-jet-resultant-source-and-output.md)末尾；它也与[单方向奇窗附录](../notes/2026-12-07-one-cm-embedding-and-the-three-original-cubic-root-numbers.md)使用同一递推。第二槽在输入 $g=7$ 时回出 $7$，一般公式 $P_2=g$ 由一次微分直接成立。

```js
const [fourA, fourB] = polynomialInV(4);
function eliminateFourth(k) {
  const coefficients = polynomialInV(k);
  let result = [];
  for (let j = 0; j < coefficients.length; j++) {
    const multiplier = multiply(power(fourA, j), power(fourB, coefficients.length - j - 1));
    result = add(result, multiply(coefficients[j], multiplier), j % 2 ? -1 : 1);
  }
  return result;
}
const L10 = eliminateFourth(10), L16 = eliminateFourth(16), fourthEuclid = [];
let previousFourth = L16, currentFourth = L10;
while (currentFourth.length) {
  const next = remainder(previousFourth, currentFourth);
  if (next.length) fourthEuclid.push([next.length - 1, next.at(-1)]);
  previousFourth = currentFourth;
  currentFourth = next;
}
console.log(JSON.stringify({
  gIsP2: moment(2, 7, 1, 1), P8atGZero: moment(8, 0, 1, 1),
  fourA, fourB, L10, L16, fourthEuclid, P4atGZero: moment(4, 0, 1, 1)
}));
```

本版程序的实际附加输出为

```json
{"gIsP2":7,"P8atGZero":60,"fourA":[1,25],"fourB":[21],"L10":[67,53,40,35,44],"L16":[60,5,75,50,38,1,98,5],"fourthEuclid":[[3,46],[2,94],[1,15],[0,47]],"P4atGZero":21}
```


## B. 负侧的实际二挠 Cardano 参数


取[六向符号稿](../notes/2026-12-07-the-six-oriented-central-signs-and-the-remaining-positive-three-adic-type.md)的量词，另设 $p\equiv5\bmod12,\ J<1728$。既约分母为平方，且 $R=\prod_{\ell\mid a,\ \ell\ge5,\ \ell\ne p}\ell\le p^{1-\varepsilon}$。本稿以同一原二挠把之前还依赖 $\kappa_m$ 的三进**直线**写成原 $J$ 的显式式，再由实际三偶三奇符号给原全纤维排除。它与直接查某个 $p$ 或某条曲线不同。

R1927 §1 给 $J-1728=-3w^2$，$w\in\mathbf Q^\times$，$\delta$ 在 $K$ 上平凡；于是 $d=D=1$ 可同时用于全部六组，无大 $D$ 成本。令 $v=w/24$，则
$$                       J=1728(1-v^2). $$
$3$ 不除分母，所以 $v_3w\ge0$。以 $a\sim_3 b$ 表示在 $\mathbf Q_3^\times/\mathbf Q_3^{\times3}$ 的类相同。下列精确关系只声称三处的方向集合，不把不同素上的取向任意拼成同一全局角色：
$$             a\sim_3 1-v^2,\qquad
 \langle m\rangle_3=\left\langle\frac{v-1}{v+1}\right\rangle_3 .          \tag{1} $$

**同一惯性与显式二挠。** 在 $K$ 上二挠分裂域为至多三次的循环域，因其置换判别式号正是 $K$。在 $K_3$ 的惯性中，原 $p$ 项目像是循环且在 $\operatorname{Aut}(\widetilde E)/\{\pm1\}$（特征三后者阶至多六）。阶二自同构的提升是阶四，在二挠上给换位（若为恒等则平方不可能是 $-1$ 模四），而 $\delta|_{K_3}=1$，故惯性只可能为平凡或三阶。三阶部分在 $E[p]$ 和 $E[2]$ 上都忠实，来自同一实际势好惯性商；对二挠因 $\deg(\zeta_3-1)=3$ 并不会丢掉三循环。在 $\kappa_m=\delta\eta\lambda/\xi$ 中三处 $\delta,\eta,\xi$ 均未歧，因此 $\kappa_m$ 与这个二挠三角的限制在同一惯性上相同，或彼此为逆。选定这一个取向消去惯性后，商为未歧三次角色；它对 $K_3/\mathbf Q_3$ 的非平凡自同构仍是反圆分，未歧 Frobenius 却在该 ram 二次下固定，所以商恒等。两 Kummer 类的三处直线因此相同。由于二次扩张的限制在模立方的有理群上单射，在 $K_3$ 确认的关系也就是 (1) 的有理局部关系。

以 $c=J/(J-1728)$ 的同 $J$ 短式 $Y^2=X^3-3cX-2c$ 算二挠，$\sqrt{1-c}=24/w$。Cardano 参数 $u$ 满足 $u^3=c(1+24/w)$，另一根数是 $c/u$，三个二挠横坐标是 $\zeta^j u+\zeta^{-j}c/u$。三个根在 $K(u)$，反向用离散三项 Fourier 和（除 $3$ 在特征零域中合法）也能恢复 $u$，故实际二挠分裂域恰 $K(\sqrt[3]{c(1+24/w)})$。由 $J=3(24-w)(24+w)$，
$$  c(1+24/w)=-\frac{J(w+24)}{3w^3}
        \ \sim\ (w-24)(w+24)^2\ \sim\ (v-1)/(v+1). $$
$w$ 的另一符号只将此类取逆，因而 (1) 确定方向而无歧义。

**二处的乘积。** 原 $a$ 奇时，真二进立方源的三个分拆保存在 $K_2$，见 R2034，故净三角 $(\kappa_m\xi)_2$ 平凡。此时三个母式在二均给 $w_2=-1$。若 $2\mid a$，$3\nmid v_2J$，最小好化度含三；特征二的真正惯性在非裂 Cartan 中且二角已由 $d=D=1$ 清掉，因此 $\kappa_m\xi$ 在二惯性恰阶三。其当地为 $\kappa_{m 2^{e_2}}$，在 $\mathbf Q_2^\times/\mathbf Q_2^{\times3}$ 的类由赋值模三唯一决定，故三个 $b_{i,2}=a(m2^{e_2})^i$ 的赋值模三各取一次。$d=1$ 时 $w_2(b_{i,2}^4)$ 两个负、一个正。因此，记 $P_2=\prod_i w_2(b_{i,2}^4)$，有
$$                        P_2=\begin{cases}-1,&2\nmid a,\\+1,&2\mid a.\end{cases} $$
此前真三进立方条件是某 $b_i\sim_3 1$（它使偶、奇反号）。若不成立，六奇偶号逐一相等，但若 $P_2P_3=-1$ 仍排，$P_3=\prod_i w_3(-b_{i,3}^4)$。以下直接用 (1) 与这两个准则。

* 若 $v_3(v)=-1$，则 $v_3J=1$。$m$ 为单位三次类而 $a$ 有赋值一，三者 $b_{i,3}$ 的赋值全 $\equiv1\bmod3$。三表给 $w_3(-b_{i,3}^4)=-1$（参数赋值模六为四、单位模三为二），故 $P_3=-1$。$2\mid a$ 时全部排；$a$ 奇时均实为 $O_i=E_i=-S_i$，须三组 $S_i$ 全正。
* 若 $v_3(v)>0$，$a\sim_3 1-v^2\sim_3 1$，已排；此时 $v_3J=3$。
* 若 $v_3(v)=0$，改 $w$ 的符号使 $v=1+t,\ h=v_3(t)\ge1$。此时 $v_3J=3+h$，(1) 给
$$        [a]=[-t(2+t)],\qquad [m]^{\pm1}=[t/(2+t)] . $$
所以三个三进方向（不区分后两个的标签）正是 $-t(2+t),-(2+t)^2,-t^2$。
  
  1. 当 $3\nmid h$ 时，唯一单位方向为 $-(2+t)^2$；另两者的赋值模三分别一、二，真实 $w_3$ 异号。$h=1,\ t\equiv6\bmod9$ 时 $2+t\equiv-1\bmod9$，单位方向为立方，全部排。$h=1,\ t\equiv3\bmod9$ 时单位方向类为 $\pm2$，其 $w_3=+1$，故 $P_3=-1$；此时 $2\mid a$ 全排。$h\ge2$ 时 $2+t\equiv2\bmod9$，单位方向类为 $\pm4$，其 $w_3=-1$，故 $P_3=+1$；此时**所有奇 $a$** 排除。
  2. 当 $3\mid h$，三个方向都可先缩为三进单位。若 $m$ 非立方，其三次幂类生成全部单位模立方群，必有 $b_i$ 为立方，全排。若 $m$ 为立方，$a\sim_3-(2+t)^2$ 属于 $\pm4$，三组 $w_3$ 均负；$P_3=-1$，故 $2\mid a$ 全排。此时奇 $a$ 若仍存在，三个远处的 $S_i$ 必须全部为正。

于是特别得到两条无 $m$ 前提的整段排除：$a$ 奇且 $v_3J\ge5,\ 3\nmid v_3J$；或者 $a$ 偶且 $v_3J\in\{1,4\}\cup3\mathbf Z$。各支均作用于同一原 $E$、全部 $p$-堆栈标记与所有满足窗口的 $p$。逐行可排至多者以 (1) 的三进精度和原 $S_i$ 作额外判定。若三个实际奇号仍全负，则符号本身没有产生非零中央值。

## C. 来源与范围

六方向完整源程序和实际固定输出见 `896b7f0cff3c91fbd222d506f87e7a14d546c9c7`；Cardano 证明见 `b2af211280d7834a7b4decf0646f3bb57c998525`。固定模数 $101$ 验证有理消去恒等式，不是原异常素数探针。局部表用 A. Várilly-Alvarado，*Density of rational points on isotrivial rational elliptic surfaces*（2011），[Lemma 4.1、Proposition 4.3](https://msp.org/ant/2011/5-5/ant-v5-n5-p04-s.pdf#page=11)。真实单 CM 嵌入和原 MW 槽的接口见 [R2034](R2034-one-cm-embedding-and-a-root-number-free-original-cubic-window.md)，实际均值及根基误差见 [R2029](R2029-varying-cubic-twists-square-denominators-and-uniform-three-slot-exclusion.md)。负根号不提供非零中央值，窗口外与变化原商域仍需处理。
