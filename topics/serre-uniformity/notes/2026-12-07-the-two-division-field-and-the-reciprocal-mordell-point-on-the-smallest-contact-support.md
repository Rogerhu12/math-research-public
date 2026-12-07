# 最小接触支撑 35 的两个二分域与反向 Mordell 点

设 \(u,v\) 是互素、各与 \(6\) 互素的不同正整数，\(U=u+v,\ V=u-v,\ S=UV,\ D=u^2+v^2,\ w=v_2S\)。取原负平方极点族
\[
 C:y^2=x^3-3S^2x+2DS^2,\qquad j(C)=-432 S^2/(uv)^2 .
\]
设此曲线非 CM，\(p>37\) 为本题原异常素数，\(P=p^h\) 为一个实际原异常层（下证只需 \(h=1\)）。取 \(M=\mathbf Q(\sqrt{-3})\)，写 \(A_b:y^2=x^3+b^2\)，其中 \(b\) 是全域比较 \(C[P]\simeq A_b[P]\) 给出的无立方正整数。置
\[
 R=\prod_{\substack{q\ge5\\3\nmid v_q(S)}}q,\qquad t=U/V.
\]

**定理。** 若 \(R=35\)，则原曲线和这个实际 CM 比较曲线的完整二分域满足
\[
 \mathbf Q(C[2])=M(\sqrt[3]{t})=M(\sqrt[3]{b})=\mathbf Q(A_b[2]).
\]
这里 \(w,v_3S\) 任意，端点可以不是平方，各极点可以有不同的乘法约化类型。若再有
\[
 u,v\text{ 均为平方},\qquad w\equiv1\pmod3,\qquad 3\mid v_3 S ,
\]
则上述 \(R=35\) 无点。后一句对全部 \(p>37\) 成立，也包括带分裂乘法极点的输入。

## 1. 十个好素数在原曲线上分出十八条立方线

用 [原有理三挠标记](2026-12-07-a-rational-point-of-order-three-on-the-full-depth-eisenstein-comparison.md)、[两线性因子各有活动素](2026-12-07-a-separate-active-prime-in-each-linear-factor-at-negative-square-poles.md) 及 [原辛号与二分域](2026-12-07-the-symplectic-type-and-the-matched-two-division-field-at-negative-square-poles.md)。原 \(p\equiv2\bmod3\)。每个 \(q\mid uv\) 满足 \(q\equiv\chi_M(q)\bmod P\)。原 \(7,13,37\mid S\)。原 \(v_3 b\equiv v_3S\bmod3,\ v_2 b+1\equiv\pm(w+2)\bmod3\)。在 \(q\ge5\)，\(v_qb\) 模三非零当且仅当 \(v_qS\) 模三非零（含 \(q=p\)）。Cardano 给出 \(C\) 的非零二点横坐标 \(-S(z+z^{-1}), z^3=t\)，其余两根由 \(z\mapsto\zeta_3 z\) 得到。非零 \(A_b[2]\) 的一个横坐标为 \(-\sqrt[3]{b^2}\)。在 \(R=35\) 时两个三次角均非平。

因为 \(\gcd(U,V)\mid 2\)，\(t\) 与 \(b\) 的有理立方线在 \(5,7\) 都真分歧，在其余 \(q\ge5\) 均无分歧。对每条线取唯一的方向使 5 的估值模三为 1，再取正无立方代表。全部候选恰由
\[
 m=2^a3^c5\,7^j,\qquad 0\le a,c\le2,\quad 1\le j\le2
\]
给出。不需要假设每条候选都能由一条原曲线实现。

依次取 \(q=13,19,31,37,43,61,67,73,79,97\)。它们都是 \(M\) 分裂素数，均与 \(p\) 不同。若某 \(q\mid uv\)，则 \(p\mid q-1\)，而这十个 \(q-1\) 均无 \(>37\) 素因子。这十处 \(A_b\) 均好。对 \(C\)，若 \(q\mid S\)，则 \(v_q S=3k>0,\ q\nmid D\)；以 \(x=q^{2k}X,\ y=q^{3k}Y\) 换元，剩余方程是常数项为单位的 \(Y^2=X^3+c\)。若 \(q\nmid S\)，则由判别式 \(-6912S^4u^2v^2\) 也得好约化。原同构给两整数迹模 \(p\) 相同；差的绝对值至多 \(4\sqrt{97}<40\)，故整数迹相等。模 2 的 Frobenius 在两边均为偶置换。恒等的迹为 0，三轮换的迹为 1。因此两条 Kummer 线在这十处有完全相同的立方剩余列。

下表每位 1 表示 \(m^{(q-1)/3}=1\bmod q\)，素数按前文次序。十八行互异。
| \(m\) | 剩余列 | \(m\) | 剩余列 |
|---:|:---|---:|:---|
| 35 | `0010100000` | 70 | `1010111101` |
| 105 | `1001000001` | 140 | `0111100010` |
| 210 | `0100011110` | 245 | `0001010011` |
| 315 | `0100000010` | 420 | `0000000000` |
| 490 | `0000000100` | 630 | `0001011100` |
| 735 | `0000110000` | 980 | `1100001000` |
| 1260 | `1000000001` | 1470 | `1101100100` |
| 2205 | `1110010000` | 2940 | `0000101011` |
| 4410 | `0010000111` | 8820 | `0011001000` |

由此两条有理立方线相等，同时得到所断完整二分域相等。这一比较只在固定好素数处取整数迹，没有从 \(p\) 挠同构直接推出二挠同构。

## 2. 四个反向正号点

从现在起加上定理第二部分三个假设。则 \(b\) 的二估值恰 2，三估值为零，从而实际正标只有
\[
 b\in\{140,700,980,4900\}=4\{35,175,245,1225\}.
\]
奇数平方均为 \(1\bmod8\)，所以 \(v_2U=1,\ v_2(t)=2-w\equiv1\bmod3\)。比较二估值确定方向 \([t]=[b]^{-1}\) 于 \(\mathbf Q^\times/\mathbf Q^{\times3}\)。令 \(B\) 是该反向类的唯一正无立方代表。全部反向正模型为
\[
 B\in\{70,350,490,2450\}.
\]
具体配对 \(140\leftrightarrow2450,\ 700\leftrightarrow490,\ 980\leftrightarrow350,\ 4900\leftrightarrow70\)。在此四元集合，13、19 两处的立方剩余已经分别给 \(10,11,00,01\)（按 \(70,350,490,2450\) 次序）。

置 \(d^3=BV/U\)，允许 \(d<0\)。由 \([B]=[t]\) 有 \(d\in\mathbf Q^\times\)，且
\[
 Q=\left(-d^2,\frac{2B\sqrt{uv}}{U}\right)\in A_B(\mathbf Q).
\]
恒等式 \(U^2-V^2=4uv\) 直接验证方程。下面对 \(Q\) 用 \(A_B(\mathbf Q)\) 的完整群；原 \(p\) 挠同构始终是到 \(A_b\)。

原 \(7\mid S\) 且 \(7\nmid uv\)。因 \(-1\) 在 \(\mathbf F_7\) 非平方，\(u,v\) 都是平方迫 \(7\mid V\)。两个线性因子各有一个活动素数，故 \(5\mid U\)。写 \(e_q=v_qB\)，在 \(5,7\) 都是 1 或 2。由
\[
 v_5d=(e_5-v_5U)/3\le0,\qquad
 v_7d=(e_7+v_7V)/3>0,\qquad v_7y(Q)=e_7
\]
可知 \(Q\in A_B^0(\mathbf Q_5)\)（负赋值时约化至无穷远，零赋值时横坐标为单位），且 \(Q\notin A_B^0(\mathbf Q_7)\)。所示方程在这两处的判别式赋值为 \(4e_q\in\{4,8\}\)，为极小方程；Tate 算法给型 IV 或 IV*，几何分量群阶 3。\(T=(0,B)\) 在两处特化到奇点，故均给非零分量。

Cremona 的全部有理点生成元资料在下表。项目坐标 \([X:Y:Z]\) 的仿射坐标为 \((X/Z,Y/Z)\)。四行扭点生成元均为 \(T\)，扭群阶均为 3。Cremona 在 Table Two 说明逐曲线验证了全群生成性。[数据格式及生成元验证说明](https://johncremona.github.io/ecdata/#table-two-generators)；[44100 段原始记录](https://github.com/JohnCremona/ecdata/blob/6fedd3ab463a70e52061ebc0b04832ad19fd2e01/allgens/allgens.40000-49999)；[132300 段原始记录](https://github.com/JohnCremona/ecdata/blob/6fedd3ab463a70e52061ebc0b04832ad19fd2e01/allgens/allgens.130000-139999)。

| \(B\) | Cremona 曲线 | \([a_1,a_2,a_3,a_4,a_6]\) | 秩 | 自由生成元 \(G\) |
|---:|:---|:---|---:|:---|
| 70 | 132300di1 | \([0,0,0,0,4900]\) | 1 | \([21:119:1]\) |
| 350 | 44100s1 | \([0,0,0,0,122500]\) | 1 | \([56:546:1]\) |
| 490 | 132300y1 | \([0,0,0,0,240100]\) | 0 | 无 |
| 2450 | 132300dj1 | \([0,0,0,0,6002500]\) | 1 | \([716772:116785718:27]\) |

特别地，秩零行原始文本为

~~~text
132300 y 1 [0,0,0,0,240100] 0 [3] [0:490:1]
~~~

三条秩一行的 \(x(G)\) 都是 5 单位。写 \(Q=mG+kT\)，先由 5 的分量得 \(k=0\bmod3\)，再由 7 的分量得 \(3\nmid m\)。秩零行在 5 处已迫 \(Q=O\)，与其有限横坐标矛盾。

## 3. 用原 \(p\) 比较决定一个好素数落在哪个因子

对 \(B=70,350\) 取 \(\ell=37\)，对 \(B=2450\) 取 \(\ell=13\)。三个 \(B\) 在各自 \(\ell\) 都非立方，且 \(\ell\mid S,\ \ell\nmid 6uvB,\ 3\mid v_\ell S\)。若 \(\ell\mid U\)，在 \(\mathbf Q_\ell\) 选 \(\sqrt{2D}\equiv2v\bmod\ell\)，置 \(b'=S\sqrt{2D}\)。前述共同缩放给 \(C\) 与 \(A_{b'}\) 完全相同好特纤方程。又 \(b'/t=V^2\sqrt{2D}\equiv(2v)^3\bmod\ell\)，为单位立方。因此 \(A_{b'}\) 在 \(\ell\) 属于 \(B\) 角，而原 \(A_b\) 属其非平的反角。二者整数迹不同：以 \(A_1\) 在这个分裂素处的 Frobenius 为 \(\pi,\bar\pi\)，差为 \(\pm(\zeta_3-\zeta_3^{-1})(\pi-\bar\pi)\)；\(N\pi=\ell\) 排除 \(\pi=\bar\pi\)。原同构要求此差为 \(p\) 的倍数，且 Hasse 给 \(|\mathrm{差}|\le4\sqrt{37}<p\)，矛盾。由此必有 \(\ell\mid V\)。\(v_\ell d=v_\ell V/3>0\)，从而 \(Q\) 约化为横坐标 0 的点，即 \(\pm T\)。

| \(B\) | \(\ell\) | \(G\bmod\ell\) | 阶 | \([m]G\bmod\ell\) 横坐标为 0 的 \(m\) 模该阶 |
|---:|---:|:---|---:|:---|
| 70 | 37 | \((21,8)\) | 9 | 3，6 |
| 350 | 37 | \((19,28)\) | 13 | 空 |
| 2450 | 13 | \((4,10)\) | 3 | 空 |

这与 \(Q=mG,\ 3\nmid m\) 全部矛盾，完成四个实际正标的排除。对任意端点但所有乘法极点非分裂的原 Heegner 消费另见 [同一严格极点的 Heegner 点 §7](2026-12-07-the-order-of-an-original-heegner-point-at-a-strict-negative-square-pole.md)。这里的完整二分域与反标有理点允许不同的极点约化类型。

## 4. 固定证书

以下 JavaScript 检查十八行互异、受限四行的两素试验以及三个固定好素数群。编程操作均在小有限域内。

~~~javascript
function mod(a,q) { return ((a%q)+q)%q; }
function power(a,n,q) {
  let r=1;
  while(n>0) {
    if(n%2) r=mod(r*a,q);
    a=mod(a*a,q);
    n=Math.floor(n/2);
  }
  return r;
}
const qs=[13,19,31,37,43,61,67,73,79,97];
const mask=(m,primes)=>primes.map(q=>Number(power(m,(q-1)/3,q)===1)).join("");
const lines=new Map();
for(let a=0;a<3;a++) for(let c=0;c<3;c++) for(let j=1;j<=2;j++){
  const n=2**a*3**c*5*7**j, key=mask(n,qs);
  if(lines.has(key)) throw Error("collision");
  lines.set(key,n);
}
if(lines.size!==18) throw Error("missing line");
const two=[70,350,490,2450].map(n=>mask(n,[13,19]));
if(two.join()!=="10,11,00,01") throw Error("two-prime test");
function add(P,Q,q) {
  if(!P) return Q;
  if(!Q) return P;
  const [x,y]=P,[u,v]=Q;
  if(x===u && mod(y+v,q)===0) return null;
  const m=x===u?mod(3*x*x*power(2*y,q-2,q),q)
               :mod((v-y)*power(u-x,q-2,q),q);
  const h=mod(m*m-x-u,q);
  return [h,mod(m*(x-h)-y,q)];
}
const data=[[70,37,21,119,1,9,"3,6"],
            [350,37,56,546,1,13,""],
            [2450,13,716772,116785718,27,3,""]];
for(const [B,q,X,Y,Z,n,hit] of data) {
  if(power(B,(q-1)/3,q)===1) throw Error("cube");
  const iz=power(Z,q-2,q), G=[mod(mod(X,q)*iz,q),mod(mod(Y,q)*iz,q)];
  if(mod(G[1]**2-G[0]**3-B**2,q)!==0) throw Error("generator");
  let P=null, hits=[];
  for(let i=1;i<=n;i++) {
    P=add(P,G,q);
    if((i===n)!==(P===null)) throw Error("order");
    if(P && P[0]===0) hits.push(i);
  }
  if(hits.join()!==hit) throw Error("unexpected multiple");
}
~~~
