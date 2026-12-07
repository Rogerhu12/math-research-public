# R2106 — 正平方 \(c_4\) 的任一接触立方与全部整 \(j\) 分支

## 1. 完整结论

设 \(E/\mathbf Q\) 非CM，\(J=m/n\) 既约、\(n>0\)，且 \(c_4(E)\in\mathbf Q^{\times2}\)。以下任一条件都使 \(\rho_{E,p}\) 对每一个 \(p>37\) 满射：

- 对每个 \(q\ge5\)，\(3\mid v_q(m)\)；
- 对每个 \(q\ge5\)，\(3\mid v_q(m-1728n)\)；
- \(n=1\)，不要求任何立方条件。

\(m\) 的两个符号、任意有理分母以及在 \(2,3\) 的全部指数均包括在内。这两个接触条件择一使用，不要求同时成立。这里的 \(c_4\) 是正的有理平方；负平方类仍按R2101及其后独立结果处理。

特别地，全部非奇异、非CM的本原短式
\[
             y^2=x^3-3w^2x+B,\qquad (3w,B)=1
\]
及其所有有理二次扭，在全部 \(p>37\) 满射，\(w,B\) 的素支撑和指数任意。其 \(q\ge5\) 的正分子估值为 \(6v_q(w)\)。奇 \(B\) 的二赋值使原分子通常不是全局立方，这一行严格超出R2101的正平方消费者。

R2101已排正平方 \(c_4\) 的全部 \(p\equiv1\bmod3\)。因此这一整个平方类剩余的原输入必须同时满足：\(p\equiv2\bmod3\)、\(J\) 非整，以及两个接触分子在6外都不是立方。此处没有证明整个平方类、或所有非CM曲线的绝对一致性。

## 2. 两个辅助系统都来自同一原点

由 \(c_4\) 平方可写
\[
 J=\frac{432(a+b)^2}{ab}=\frac{1728}{1-t^2},\qquad
 t=\frac{a-b}{a+b},\qquad (a,b)=1,
\]
其中 \(a,b\) 为非零带号整数，\(a\ne\pm b\)。原曲线是
\(E_t:y^2=x^3-3x+2t\) 的有理二次扭。

真实二挠号为 \([3ab]\)。原奇素分歧包含律与真Tate极点惯性迫实际 \(K\) 只在 \(2,3\) 分歧，所以四个初始候选是 \(\mathbf Q(\sqrt{-d})\)，\(d=1,2,3,6\)。下列证书检验全部四个候选，不依赖先删除其中某一个。由原极点律，
\[
  v_2(ab)\le4,\quad v_3(ab)\le3,\quad
  p\mid v_q(ab)\ (q\ge5),\qquad
  q\mid ab,\ q\ge5\Longrightarrow q\equiv\pm1\pmod p.
\]
所有辅助素 \(5\le q\le37\) 均不是极点。

第一个接触条件给同一整数等式
\(a+b=Cw^3\)，第二个给 \(a+(-b)=Cw^3\)，其中立方自由 \(C\mid36\)。分别把真实 \(a,b\) 写成具有 \(2,3\) 系数的 \(p\) 次幂后，BVY的两个实际Frey模型只可能降到 \(N\mid972\)。变量与其系数的两两互素、真残特征的权二条件、两项幂变量乘积绝对值大于一等接口逐项保留；单位情形单独处理。

| 接触 | 真原曲线 | 在正常有限参数处的辅助曲线 |
|---|---|---|
| \(a+b\) | \(E_t\) | \(G_t:y^2+3xy+(1+t)y/2=x^3\)，或 \(t\mapsto-t\) |
| \(a-b\) | 同一个 \(E_t\) | \(G_{1/t}\)，或 \(1/t\mapsto-1/t\) |

第二行没有把 \(1728-J\) 当成另一条异常曲线。其 \(t=0\) 时辅助约化为 \(y^2+D y=x^3\)，必须保留所有真非零 \(D\bmod q\) 的迹；\(t=\infty\) 时先在原曲线上作保持剩余次数一的好化，随后比较实际 \(G_0\)。这两个边界均在下列完整有限证书内。

### 2.1 原实际二次商还可缩至两个

整个正平方 \(c_4\) 类，不加接触或整性条件，也只有
\[
                       K=\mathbf Q(i)\quad\text{或}\quad
                       K=\mathbf Q(\sqrt{-3}).
\]
R2097已排 \(d=6\)。如果 \(d=2\)，其完整实际二表要求 \(v_2J=6,\ J/64\equiv5\bmod8\)。于是 \(v_2(J-1728)=7\)，从而 \(v_2(J(J-1728))=13\) 为奇数。但该乘积的有理平方类正是 \(c_4(E)\)，矛盾。这个推论无分母或接触幂次前提。证书仍保留四个候选，避免使计算依赖这个额外删减。

## 3. 两份已实际执行的精确证书

root 已全文核读固定源、逐字核对程序，并亲自执行两份 PARI/GP 2.15.2 代码；global也独立执行，kummer独审BVY原刊和两个局部标架。没有扫描原异常素数。辅助素集合和全部模形式空间都是证明预先给定的。

| 证书 | 辅助素 | 完整共轭轨数 | 非零范数gcd的全部值 | 零项及边界 |
|---|---|---:|---|---|
| \(m\) 接触 | \(5,7,11,13,17,19\) | 35 | \(3,6,9,12,15,18,72,81\) | 10个零项；10个单位参数无剩余 |
| \(m-1728n\) 接触 | \(5,7,11,13,17,19,23,29,31,37\) | 35 | \(3,6,9,12,18,72,108\) | 18个零项；全部62个整参数无剩余 |

第一个迹集合依次是
\[
 \{0\},\{-4\},\{0\},\{-4\},\{0\},\{8\}.
\]
第二个必须用完整集合
\[
 \{0\},\{-4,-1,5\},\{0\},\{-4\},\{0\},
 \{-7,-1,8\},\{0\},\{-6,0,6\},\{-7,-4,11\},\{-10\}.
\]
只在 \(q\) 对实际 \(K\) 惰时使用相应集合 \(T_q\)。对于每个精确新层、每个有理或非有理新形共轭轨 \(f\)，原 \(p\) 必整除
\[
 \gcd_{q\text{ 惰于 }K}
 \left|\operatorname{Norm}\prod_{s\in T_q}(a_q(f)-s)\right|.
\]
全部非零值的素因子不超过 \(5\)，所以排除所有 \(p>37\)。

零项则逐一在其真实导子上，与九条 \(j=0\) 有理CM曲线的全部展开系数比到Sturm界。原程序核了实际导子及 \(j=0\)，没有根据几个小迹便断言CM。剩下的系统都由 \(M=\mathbf Q(\sqrt{-3})\) 的CM给出。root直接核读 [BVY Proposition 4.3，原刊第1407页](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/02082230C74B8B61E7F5916E85643E76/S0010437X04000983a.pdf/ternary_diophantine_equations_of_signature_p_p_3.pdf#page=9)：其第一分支要求 \(2\) 在该CM域分裂，第二分支只容许指数 \(5,7,13\)。因为 \(2\) 在 \(M\) 惰，两分支都排除。这一CM域是辅助新形的域，不与原 \(K\) 混同。

程序用 \(\mathrm{mfinit}([N,2],0)\) 的全新空间和 \(\mathrm{mfeigenbasis}\) 的全部共轭轨，未设维数截断。零项双方都在相同精确新层，故相应空间的精确Sturm界可用于比较。[PARI官方模形式接口](https://pari.math.u-bordeaux.fr/dochtml/html-stable/Modular_forms.html) 对这些参数和代数精确性有明确说明；root已直接核读。完整源码及实际输出在下附证明中，任何非零gcd遗漏或未识别零项都会使断言失败。

## 4. 整边界与原二挠标记

\((a+b,ab)=1\) 使 \(J\) 整当且仅当 \(|ab|\mid432\)。同时反号及交换后取 \(a>0,\ |b|<a\)，恰有62个参数，两个CM端点已排除。全部四个初始 \(K\) 和上表十个固定辅助素的原 \(E_t\) 迹零检验没有剩余。因 \(2\sqrt{37}<p\)，每个使用的模 \(p\) 迹零都是整数迹零。这个有限核查不假设 \(a+b\) 或 \(a-b\) 在6外为立方，也不在单位解上套用层下降。

此外，第一个辅助族具有原位的全局二挠同构。若 \(z\) 为 \(E_t\) 的非零二挠横坐标，则
\[
 x_z=-\frac{(z+1)^2}{4},\qquad
 z=2+\frac{1+t}{2x_z}
\]
双向识别 \(G_t\) 的三个非零二挠点；两式在 \(\mathbf Q\) 上定义。它得到 \(E_t[2]\simeq G_t[2]\)，与任何异常素数无关。没有把一个模 \(p\) 同余擅自搬成新形的二挠同构；第二个辅助族 \(G_{1/t}\) 使用的是另行核过的原局部迹条件。

## 5. 冻结源与全文程序

固定源为提交 `a053bb1c811dfba34895d4827b25874e2e9514a1`，blob `4b5f51d354b1cbafd388860dea3a5a3fb3958ca1`，[双接触完整note](../notes/2026-12-07-the-level-972-certificate-for-square-c4-and-a-numerator-cube-away-from-six.md)。root从该提交取回的15701字符与已读本地全文逐字一致。第一份程序实际退出0；第二份实际会话11402、最终输出chunk3c289b也退出0，35轨、18零项、62整参数及空余集均吻合。旧primitive正平方稿180e9bdd的覆盖由本条完整包含，不再另编号。

### A square $c_4$ and a numerator which is a cube away from two and three

Let $E/\mathbf Q$ be non-CM and write $j(E)=m/n$ in lowest terms with $n>0$. If $c_4(E)$ is a rational square and
$$
                  3\mid v_q(m)\qquad\text{for every prime }q\ge5,
$$
then $\bar\rho_{E,p}$ is surjective for every prime $p>37$. Both signs of $m$ and arbitrary denominators are allowed. The exponents at two and three are unrestricted. The condition on $c_4$ is invariant under rational coordinate changes and quadratic twists.

The [previous square-$c_4$ theorem](../notes/2026-12-07-the-positive-square-c4-locus-and-the-frey-curve-at-three.md) covers a signed cube numerator at all primes and already settles $p\equiv1\bmod3$. The present extension applies also when the numerator fails to be a cube at either two or three, including at once all [primitive positive-square short equations](../notes/2026-12-07-a-square-c4-on-every-primitive-short-equation.md). For the primitive model $A=-3w^2$, every positive valuation of $J$ at $q\ge5$ equals $6v_q(w)$.

#### The primitive power equation

Write $J=j(E)$. The identity $[J(J-1728)]=[c_4(E)]$ in $\mathbf Q^\times/\mathbf Q^{\times2}$ gives coprime nonzero signed integers $a,b$, $a+b\ne0$, $a\ne b$, such that
$$
     S=a+b,\qquad t=\frac{a-b}{S},\qquad
     J=\frac{432 S^2}{ab}=\frac{1728}{1-t^2}.
$$
The original curve is a quadratic twist of $E_t:y^2=x^3-3x+2t$. If a prime $p>37$ is exceptional, let $K$ be its actual imaginary quadratic Cartan quotient. The two-division sign has squareclass $[J-1728]=[3ab]$. By the original odd ramification inclusion R1318, a prime $q\ge5$ ramified in $K$ would divide $ab$. But such a prime is a true pole of $J$. On its Tate model the projective inertia is unipotent and is trivial in the prime-to-$p$ projective normalizer. The residual prime itself is unramified in $K$ by the original local theorem. It follows that
$$
                      K=\mathbf Q(\sqrt d),\qquad d\in\{-1,-2,-3,-6\}.
$$
We will test all four fields, allowing $-6$ even though R2097 independently excludes it.

By R2 every pole has order divisible by $p$ and every denominator prime is $\pm1\bmod p$. In particular none of $2,3,5,7,11,13,17,19$ is a pole. Since $(a,b)=(S,ab)=1$, the exponents of all $q\ge5$ in $a,b$ are multiples of $p$. Also $v_2(ab)\le4$ and $v_3(ab)\le3$, since if the relevant prime divides $ab$ it does not divide $S$. The numerator hypothesis is precisely $3\mid v_q(S)$ for $q\ge5$. Therefore the actual signed equality of integers is
$$
                    a=A X^p,\quad b=B Y^p,\quad
                    A X^p+B Y^p=C w^3,\qquad C\mid36,                 \tag{1}
$$
where $A,B,C>0$, $C$ is cube-free, and $A,B$ have support in $\{2,3\}$. Signs reside in $X,Y,w$. The integers $AX,BY,Cw$ are pairwise coprime. The two power coefficients are $p$-th-power-free. A simultaneous sign change and an exchange of the two terms achieve the normalization at three of Bennett, Vatsal and Yazdani (BVY).

For $|XY|>1$, use the true Frey curve
$$
                   F:\quad y^2+3Cw xy+C^2 BY^p y=x^3 .
$$
By BVY Corollary 3.3 and Lemma 3.4 its mod-$p$ representation arises from a newform of weight two and trivial character at an exact new level $N\mid972=4\cdot3^5$. At two the exponent is at most one when a power coefficient is even, at most two when $C$ is even, and these cases cannot occur together. At three the exponent is at most five. The residual prime divides none of $ABC$, so no factor of $p$ is restored in the level. The two exceptional low-exponent solutions of BVY Lemma 3.4 have exponents five and seven. [BVY, §§2–4](https://doi.org/10.1112/S0010437X04000983)

#### Six fixed auxiliary primes

Use $q=5,7,11,13,17,19$ only when $q$ is inert in the actual $K$. Since $q$ is not a pole, $q\nmid ab$. For $q\nmid S$, the reduction of $t$ is finite and distinct from $\pm1$. The model $E_t$ is good, and its Frobenius trace is zero modulo $p$ because the Frobenius lies outside the Cartan. Twisting changes only its sign. Hasse gives exact zero since $2\sqrt{19}<p$. The auxiliary model is good at $q$ as well. Scaling by $Cw$ gives the true curve
$$
                   G_t:\quad y^2+3xy+\frac{1+t}{2}y=x^3
$$
or the same expression with $-t$. Here $BY^p/(Cw^3)$ is one of $(1+t)/2,(1-t)/2$. The trace-zero condition for $E_t$ is unchanged by $t\mapsto-t$, since $E_t,E_{-t}$ are quadratic twists. Thus it suffices to take the union over all the indicated finite reductions of $t$.

For $q\mid S$ we have $n_0=-v_q(t)>0$. Over the totally ramified extension with $s^6=q$, the original $E_t$ acquires the good equation with coefficients $-3s^{4n_0},2tq^{n_0}$. Its special fibre over $\mathbf F_q$ has $j=0$. A degree-one Frobenius of this field is still outside the Cartan, so the integer trace is zero and $q\equiv2\bmod3$. In the auxiliary equation $Cw$ is divisible by $q$ and $C^2 BY^p$ is a unit, giving good reduction with $j=0$ and hence trace zero at such a $q$. This accounts for $t=\infty$ as well.

The exact list of possible $a_q(F)$, in the displayed order of the six primes when inert, is
$$
                           \{0\},\{-4\},\{0\},\{-4\},\{0\},\{8\}.
$$
For each newform orbit $f$ at every divisor $N$ of $972$, write $s_q$ for the displayed singleton. An exceptional $p$ must divide
$$
                       g(f,d)=\gcd_{(d/q)=-1}
                          \left|\operatorname{Norm}(a_q(f)-s_q)\right|.
$$
The norm is taken from the coefficient field of the form. Using the norm from the subfield generated by the coefficient has the same prime divisors. In particular this test applies to all embeddings of nonrational systems.

The exact computation below covers $35$ Galois orbits. All nonzero gcds belong to $\{3,6,9,12,15,18,72,81\}$. At every zero gcd the form is exactly the modular form of one of the nine $j=0$ elliptic curves in the certificate. Their conductors and complete coefficient agreement through the weight-two Sturm bound of each actual level are checked in the code. Each has CM by $\mathbf Q(\sqrt{-3})$. BVY Proposition 4.3 applies to the original primitive solution of (1) with $|XY|>1$. Its first possibility requires two to split in that CM field, whereas two is inert. Its second possibility requires $p=5,7,13$. Hence all zero-gcd cases are excluded too. [BVY, Proposition 4.3](https://doi.org/10.1112/S0010437X04000983)

#### Unit boundary

If $|XY|=1$, neither $a$ nor $b$ has any prime factor outside six and $|ab|\mid432$. By simultaneous negation and exchange, choose $a>0$ with $|b|<a$. Equality in absolute value would give a CM invariant or a forbidden zero. Removing the two- and three-parts of $S$ must leave a cube. This gives exactly
$$
 (2,-1),(2,1),(3,-2),(3,-1),(3,1),(4,-3),(4,-1),(8,1),(9,-8),(9,-1).
$$
The original $E_t$ trace tests at the same six primes leave none for any of the four fields. This test uses only $E_t$ and its $t=\infty$ good reduction, without applying level lowering to a unit solution.

#### Exact certificate

The following PARI/GP 2.15.2 code was executed on the fixed spaces. The six auxiliary finite fields are independent of the residual prime. The nine integer coefficient tuples for the Sturm checks can also be found in [Cremona's elliptic-curve data](https://github.com/JohnCremona/ecdata). In the output each zero entry records $d,N$, the PARI orbit index at $N$, and the witness index in the list of CM models.

```gp
Q=[5,7,11,13,17,19]; fields=[-1,-2,-3,-6];
trE(q,t)= -sum(x=0,q-1,kronecker(x^3-3*x+2*t,q));
trF(q,t)= -sum(x=0,q-1,kronecker((3*x+lift(Mod(1+t,q)/2))^2+4*x^3,q));
realnorm(u)=if(type(u)=="t_POLMOD",abs(norm(u)),abs(u));
{
tests=vector(#Q); 
for(j=1,#Q,
  q=Q[j]; V=List();
  if(q%3==2,listput(V,0));
  for(t=0,q-1, if(t!=1 && t!=q-1 && trE(q,t)==0,listput(V,trF(q,t))));
  tests[j]=Set(Vec(V))
);
print("tests=",tests);
D=divisors(972); W=Set([]); zero=List(); count=0;
cm=[[0,0,1,0,-7],[0,0,0,0,1],[0,0,0,0,4],[0,0,1,0,-1],[0,0,1,0,2],[0,0,0,0,-12],[0,0,0,0,-3],[0,0,0,0,9],[0,0,0,0,36]];
E=vector(#cm,h,ellinit(cm[h])); levels=vector(#cm,h,ellglobalred(E[h])[1]);
if(vecmax(vector(#E,h,abs(E[h].j)))!=0,error("CM table"));
for(z=1,#D,
  N=D[z]; basis=mfeigenbasis(mfinit([N,2],0));
  for(i=1,#basis,
    f=basis[i]; count++; coeff=mfcoefs(f,19);
    for(k=1,#fields,
      g=0;
      for(j=1,#Q,
        q=Q[j]; if(kronecker(fields[k],q)!=-1,next);
        t=coeff[q+1]; P=prod(v=1,#tests[j],t-tests[j][v]);
        g=gcd(g,realnorm(P))
      );
      if(g==0,
        found=0; bound=mfsturm(mfinit([N,2],0)); V=mfcoefs(f,bound);
        for(h=1,#E,if(levels[h]==N && Vec(V)[2..#V]==ellan(E[h],bound),found=h));
        if(!found,error("unidentified zero"));
        listput(zero,[fields[k],N,i,found]),
        W=setunion(W,[g])
      )
    )
  )
);
print("orbits=",count,"; nonzero gcds=",W,"; zeros=",Vec(zero));
U=List(); survivors=List();
for(a=1,432,for(b=-a+1,a-1,
  if(!b || gcd(a,b)!=1 || 432%abs(a*b),next);
  S=a+b; c=S/2^valuation(S,2)/3^valuation(S,3);
  if(!ispower(c,3),next);
  listput(U,[a,b]);
  for(k=1,#fields,
    ok=1;
    for(j=1,#Q,q=Q[j];if(kronecker(fields[k],q)!=-1,next);
      if(S%q==0,if(q%3==1,ok=0),
        if(trE(q,lift(Mod(a-b,q)/S))!=0,ok=0))
    );
    if(ok,listput(survivors,[a,b,fields[k]]))
  )
));
print("unit pairs=",Vec(U),"; survivors=",Vec(survivors));
}
```

The computation returned the following integers.

```text
tests=[[0], [-4], [0], [-4], [0], [8]]
orbits=35; nonzero gcds=[3, 6, 9, 12, 15, 18, 72, 81]; zeros=[[-3, 27, 1, 1], [-1, 36, 1, 2], [-3, 36, 1, 2], [-3, 108, 1, 3], [-3, 243, 1, 5], [-3, 243, 2, 4], [-3, 972, 1, 7], [-3, 972, 2, 9], [-3, 972, 3, 6], [-3, 972, 4, 8]]
unit pairs=[[2, -1], [2, 1], [3, -2], [3, -1], [3, 1], [4, -3], [4, -1], [8, 1], [9, -8], [9, -1]]; survivors=[]
```

#### The other contact and all integral invariants

The same surjectivity conclusion holds if
$$
              3\mid v_q(m-1728n)\qquad(q\ge5),
$$
with arbitrary reduced denominator. It also holds for every integral $J$ on this square-$c_4$ locus, without any cube condition. Indeed the two reduced contact numerators outside six have the prime exponents of $(a+b)^2$ and $(a-b)^2$, respectively. For the second contact apply BVY to the true equation $a+(-b)=Cw^3$. The field $K$, the original curve $E_t$, the modulus $972$ and the coprimality proof above all remain applicable. For $q\ge5$, $q\le37$ is always smaller than $p-1$, so $q\nmid ab$.

For $t$ finite and nonzero at a test prime distinct from $\pm1$ in the residue field, the auxiliary ratio is now $(a+b)/(a-b)=1/t$. The two possible coefficients of the normalized auxiliary equation are $(1\pm1/t)/2$. The union over both signs follows by replacing $t$ with $-t$ inside the original trace-zero condition. For $q\mid a+b$ we have $t=\infty$ and the same original degree-one Frobenius computation forces $q\equiv2\bmod3$. In this case $a-b$ is a unit and the auxiliary good curve reduces to $G_0$. For $q\mid a-b$, the original $t=0$ curve has $j=1728$ and must be supersingular at an inert test prime. The Frey curve has good reduction $y^2+D y=x^3$, where $D$ is its nonzero $a_3$ coefficient. Including all $D\in\mathbf F_q^\times$ accommodates both term orderings and rational changes of coordinates. These reductions give the lists in the calculation below. For a list $T_q$, the appropriate norm is the norm of $\prod_{s\in T_q}(a_q(f)-s)$. The same Sturm and BVY CM checks exclude every orbit.

The integral case admits a separate finite proof using only the original curve. Since $(a+b,ab)=1$, the condition $J\in\mathbf Z$ is precisely $|ab|\mid432$. This yields $62$ parameters after exchange and simultaneous sign, including both signs of $J$ and excluding the CM endpoints $a=\pm b$. For every one of these parameters and every candidate $K$, one of the ten fixed test primes violates the original trace-zero condition, including its $t=\infty$ version when needed. This also treats $|XY|=1$ in either BVY equation. All $q\ge5$ in the test are fixed and Hasse's bound is $2\sqrt{37}<p$.

The following second independent PARI/GP 2.15.2 computation includes the integral check with no cube filter. The physical parameters, squareclasses and normalization are shared with the first computation.

```gp
Q=[5,7,11,13,17,19,23,29,31,37]; fields=[-1,-2,-3,-6];
trE(q,t)= -sum(x=0,q-1,kronecker(x^3-3*x+2*t,q));
trF(q,t)= -sum(x=0,q-1,kronecker((3*x+lift(Mod(1+t,q)/2))^2+4*x^3,q));
realnorm(u)=if(type(u)=="t_POLMOD",abs(norm(u)),abs(u));
{
tests=vector(#Q); 
for(j=1,#Q,
  q=Q[j]; V=List();
  if(q%3==2,listput(V,trF(q,0)));
  for(t=0,q-1, if(t!=1 && t!=q-1 && trE(q,t)==0,if(t,listput(V,trF(q,lift(Mod(t,q)^-1))),for(b=1,q-1,listput(V,-sum(x=0,q-1,kronecker(b^2+4*x^3,q)))))));
  tests[j]=Set(Vec(V))
);
print("tests=",tests);
D=divisors(972); W=Set([]); zero=List(); count=0;
cm=[[0,0,1,0,-7],[0,0,0,0,1],[0,0,0,0,4],[0,0,1,0,-1],[0,0,1,0,2],[0,0,0,0,-12],[0,0,0,0,-3],[0,0,0,0,9],[0,0,0,0,36]];
E=vector(#cm,h,ellinit(cm[h])); levels=vector(#cm,h,ellglobalred(E[h])[1]);
if(vecmax(vector(#E,h,abs(E[h].j)))!=0,error("CM table"));
for(z=1,#D,
  N=D[z]; basis=mfeigenbasis(mfinit([N,2],0));
  for(i=1,#basis,
    f=basis[i]; count++; coeff=mfcoefs(f,37);
    for(k=1,#fields,
      g=0;
      for(j=1,#Q,
        q=Q[j]; if(kronecker(fields[k],q)!=-1,next);
        t=coeff[q+1]; P=prod(v=1,#tests[j],t-tests[j][v]);
        g=gcd(g,realnorm(P))
      );
      if(g==0,
        found=0; bound=mfsturm(mfinit([N,2],0)); V=mfcoefs(f,bound);
        for(h=1,#E,if(levels[h]==N && Vec(V)[2..#V]==ellan(E[h],bound),found=h));
        if(!found,error("unidentified zero"));
        listput(zero,[fields[k],N,i,found]),
        W=setunion(W,[g])
      )
    )
  )
);
print("orbits=",count,"; nonzero gcds=",W,"; zeros=",Vec(zero));
U=List(); survivors=List();
for(a=1,432,for(b=-a+1,a-1,
  if(!b || gcd(a,b)!=1 || 432%abs(a*b),next);
  S=a+b;
  listput(U,[a,b]);
  for(k=1,#fields,
    ok=1;
    for(j=1,#Q,q=Q[j];if(kronecker(fields[k],q)!=-1,next);
      if(S%q==0,if(q%3==1,ok=0),
        if(trE(q,lift(Mod(a-b,q)/S))!=0,ok=0))
    );
    if(ok,listput(survivors,[a,b,fields[k]]))
  )
));
print("all integral parameters=",#U,"; survivors=",Vec(survivors));
if(#U!=62 || #survivors,error("integral check"));
}
```

The actual output was

```text
tests=[[0], [-4, -1, 5], [0], [-4], [0], [-7, -1, 8], [0], [-6, 0, 6], [-7, -4, 11], [-10]]
orbits=35; nonzero gcds=[3, 6, 9, 12, 18, 72, 108]; zeros=[[-1, 27, 1, 1], [-3, 27, 1, 1], [-1, 36, 1, 2], [-3, 36, 1, 2], [-1, 108, 1, 3], [-3, 108, 1, 3], [-1, 243, 1, 5], [-3, 243, 1, 5], [-1, 243, 2, 4], [-3, 243, 2, 4], [-1, 972, 1, 7], [-3, 972, 1, 7], [-1, 972, 2, 9], [-3, 972, 2, 9], [-1, 972, 3, 6], [-3, 972, 3, 6], [-1, 972, 4, 8], [-3, 972, 4, 8]]
all integral parameters=62; survivors=[]
```

#### The original two-torsion on the first auxiliary curve

For the curve $G_t$ above there is a $G_{\mathbf Q}$-equivariant isomorphism $E_t[2]\simeq G_t[2]$ at every nondegenerate rational parameter, before imposing a prime or a power equation. If $z$ is an $x$-coordinate of a nonzero point of $E_t[2]$, set $x_z=-(z+1)^2/4$. Using $2(1+t)=(2-z)(z+1)^2$ gives
$$
 (3x_z+(1+t)/2)^2+4x_z^3=0,\qquad
 z=2+\frac{1+t}{2x_z}.
$$
Both maps are rational and $x_z\ne0$ since $t\ne-1$. They identify the two sets of three distinct nonzero two-torsion points. Any such identification, extended by zero, is linear over $\mathbf F_2$ and preserves the Weil pairing. Rational quadratic twisting leaves two-torsion unchanged, so the formula includes the opposite term ordering using $z\mapsto-z$. The complementary calculation uses $G_{1/t}$ and the separately proved original trace conditions at $t$. No identification of $E_t[2]$ with $G_{1/t}[2]$ was used.
