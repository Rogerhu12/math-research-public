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


## 6. 应用补充：任一接触在六外四次

令 \(J=m/n\) 既约，\(n>0\)，并假设原非 CM 曲线的 \(c_4\) 为非零有理平方。若下列任一条件成立，
\[
 4\mid v_q(m)\quad\text{对所有素数 }q\ge5,
 \qquad\text{或}\qquad
 4\mid v_q(m-1728n)\quad\text{对所有素数 }q\ge5,
\]
则原曲线对每个 \(p>37\) 的模 \(p\) 表示满射。两处条件任选一处即可；二、三处指数及分母均任意。这里的四次条件是本节新应用，不能与前文三次条件互相替换。

使用本页同一带号互素参数 \(a,b\)，两接触为 \(432(a\pm b)^2/(ab)\)。选中接触在六外四次，正好使选中的 \(a\pm b\) 等于带号的 \(Cz^2\)，其中 \(C\in\{1,2,3,6\}\)。原实际异常表示迫 \(a=A x^p,\ b=B y^p\)，且仅留下下面五个精确 Bennett–Skinner 水平。符号调整只选择辅助曲线，所有局部迹仍来自原 \(E_t\)。

| 精确水平 \(N\) | \(g(X_0(N))\) | 全新空间维数 | 已识别有理系统数 |
|---|---:|---:|---:|
| 96 | 9 | 2 | 2 |
| 128 | 9 | 4 | 4 |
| 384 | 49 | 8 | 8 |
| 768 | 105 | 16 | 8 |
| 1152 | 161 | 20 | 20 |

有理系统的完整性由明确曲线、互异迹和总维数共同证明，不依赖数据库声称已列全。768 的其余八维在 \(T_5\) 和 \(T_7\) 上分别有同一个特征多项式
\[
 (X^2-8)^2(X^2-12)^2.
\]
原 \(K=\mathbf Q(i)\) 用七处零迹排除；原 \(K=\mathbf Q(\sqrt{-3})\) 用五处允许迹平方 \(0,4,16\) 排除。无须匹配两个算子的特征向量。

在额外的 \((ab,6)=1\) 支，选中 \(a+b\) 或 \(a-b\) 的绝对值只要平方自由核属于
\[
 \{1,2,3,5,6,10,11,13,17\},
\]
同样全排 \(p>37\)。这是 Bennett–Skinner Theorem 1.1 的同一原参数应用。相等根与 \(|xy|=1\) 归于前文已经排完的整 \(J\)，并未遗漏平凡解。

### 6.1 根复核与四元数完整性

冻结源为 commit 67cf74ea4cf85b607407c1bdfb48e9397399ffe8、blob 79a751eb9913771b4c154b375e639b4567c96ceb，见[原完整稿](../notes/2026-12-07-the-fourth-power-contact-at-either-end-of-the-square-c4-parameter.md)。root 全文阅读并实际执行下列全部 JavaScript；global、kummer 各自独立核对。输出为空幸存集、五层有理系统数 \(2,4,8,8,20\) 和上述两个八次多项式。42 个模型逐个与 Cremona ecdata 的原 blob baab5801d7f81e1d5c44f5eb5acf4f1e100bc90b 相等。另独立从指数、椭圆点、尖点及旧重数 \(\tau(N/d)\) 计算表中全部新维数。源末 GP 为另一复演方式；本节不把未运行的 GP 计作执行证据。

root 直接读 [Bennett–Skinner](https://doi.org/10.4153/CJM-2004-002-2) 的 Theorem 1.1、§2 的两种实际归一化、Lemmas 2.1、3.2、3.3；特别保留乘积中的二因子及 \(p\nmid ABC\)，所以确为所列精确水平、权二、平凡 Nebentypus。又直接读 [Dembélé–Voight](https://jvoight.github.io/articles/hmf-crm-bcn-053024.pdf) Theorem 3.9 的全 \(3\)-new 对应以及 §4、pp.15–16 的 \(\Gamma\backslash\mathbf P^1(\mathbf Z/2^e)\) 和左单位范数元素作用。

为使类数一不只依赖一个质量公式数值，可给下列自足检验。写
\[
 \mathcal O=\mathbf Z[\omega]\oplus\mathbf Z[\omega]j,\quad
 \omega^2+\omega+1=0,\quad j^2=-1,\quad j\omega=\bar\omega j.
\]
范数为 \(N(x)+N(y)\)。每个复数到 Eisenstein 格子的平方距离至多 \(1/3\)，所以此阶的范数除法余项至多原除数范数的 \(2/3\)。对任意非零整右理想取最小正范数元 \(b\)，将 \(b^{-1}a\) 舍入到 \(\mathcal O\)，余项 \(a-bu\) 仍在原右理想且范数更小，故为零；于是每个右理想主。同理左理想主。迹配对行列式为 \(9\)，此阶约化判别式为 \(3\)，已为在 \(3,\infty\) 歧化代数的极大阶。由此 norm-\(q\) 左单位类的 \(q+1\) 个元素恰覆盖全部 Hecke 邻点。取 \(e=6,7,8\) 后，以 \(P_8P_6/P_7^2\) 消去全部二处旧重数；常数 Eisenstein 系也消去。以上没有忽略高维系、非有理系或依赖 GRH。

本节完成的只是所述三次、四次及指定平方自由核接触支。一般正平方 \(c_4\) 的两个接触都不满足这些条件时仍须保留；不能由 \(p^h\mid v_q(\cdot)\) 推出这里的 \(4\mid v_q(\cdot)\)。

### 6.2 冻结全文及可复演程序

### A fourth-power condition at either contact of square \(c_4\)

Let \(E/\mathbf Q\) be non-CM and let \(c_4(E)\) be a rational square. Write \(J(E)=m/n\) in lowest terms, \(n>0\). If either
\[
 \forall q\ge5,\quad 4\mid v_q(m),
 \qquad\text{or}\qquad
 \forall q\ge5,\quad 4\mid v_q(m-1728n)                         \tag{1}
\]
(the indices \(q\) are primes), then every \(p>37\) has full residual image. The denominator is arbitrary. This complements the two conditions with exponent three in R2106. Neither contact is required to be a fourth power at two or three.

#### The two power equations

Use the signed, coprime coordinates from the [two cubic-contact calculation](../notes/2026-12-07-the-level-972-certificate-for-square-c4-and-a-numerator-cube-away-from-six.md) and the [two Cartan fields and all-depth pole calculation](../notes/2026-12-07-the-gaussian-or-eisenstein-pole-and-fixed-supersingular-reductions-for-square-c4.md):
\[
 S=a+b,\quad D=a-b,\quad t=D/S,\qquad J={432S^2\over ab},\qquad
 J-1728={432D^2\over ab}.
\]
Here \(abSD\ne0\); \(S=0\) and \(D=0\) are the excluded CM values \(0,1728\). At every \(q\ge5\) the two reduced contact numerators have exponents \(2v_q(S)\) and \(2v_q(D)\). A hypothetical exceptional prime \(p>37\) forces the true Cartan field to be \(I=\mathbf Q(i)\) or \(M=\mathbf Q(\sqrt{-3})\). If \(2\mid ab\), then \(v_2(ab)=1\) and \(K=I\). Every prime \(q\ge5\) dividing \(ab\) is a pole with \(p\mid v_q(ab)\) and \(q\equiv\pm1\bmod p\). Also \(v_3(ab)\le3\).

Consequently \(a=A x^p,\ b=B y^p\), where \(A,B>0\) are their coprime positive two- and three-parts and \(xy\) is odd and prime to three. Depending on (1) take \(S\) or \(D\), using \(-y\) for the difference and simultaneous negation of the two signed \(p\)-th powers if the selected contact is negative. The resulting primitive equation is
\[
                   A x^p+B y^p=Cz^2,\qquad C\in\{1,2,3,6\}.
\]
Term order is free. These signs choose the auxiliary equation; the original local tests always use the same \(E_t:Y^2=X^3-3X+2t\) up to quadratic twist. The three integers \(Ax,By,Cz\) are pairwise coprime. The case \(|xy|=1\) has \(|ab|\mid432\), hence \(J\) is integral and R2106 applies. When \((ab,6)=1\), \(A=B=1\), and Bennett–Skinner Theorem 1.1 itself rules out both equations for \(p>37\). More generally, on this same residual branch either signed contact can have positive squarefree kernel in \(\{1,2,3,5,6,10,11,13,17\}\) with the same conclusion.

For the others use Bennett–Skinner's curve
\[
 F:\quad Y^2=X^3+2CzX^2+C B y^p X.
\]
Only cases (i) and (ii) of their Section 2 occur. In (i), the two signed odd summands are opposite modulo four, so one can be chosen to satisfy their normalization. In (ii), select the even coefficient as \(B\) if the coefficient pair is even. Lemmas 2.1, 3.2 and 3.3 give a newform of trivial character and weight two of **exact** level
\[
       N=2^\alpha\prod_{r\mid C}r^2\prod_{r\mid AB}r
\]
with \(\alpha=5\) in the all-odd case and \(\alpha=6\) when \(2\parallel AB\) or \(2\parallel C\). The displayed products include two. All coefficients are \(p\)-power free and \(p\nmid ABC\). Thus the remaining levels and admissible fields are

| Original parameter | Auxiliary levels | Original field |
|---|---|---|
| \(2\mid ab\) | \(128,384,1152\) | \(I\) |
| \(2\nmid ab,\ 3\mid ab\) | \(96,768\) | \(I\) or \(M\) |

See [Bennett–Skinner, *Ternary Diophantine Equations via Galois Representations and Modular Forms*, Theorem 1.1 and Sections 2–3](https://doi.org/10.4153/CJM-2004-002-2).

#### The original and the auxiliary trace at the same prime

Take \(q=5,7,11,13,17,19,23,29,31,37\) which is inert in the **original** \(K\). There is no pole at these primes since \(q<p-1\). When \(S\) is a unit at \(q\), the good model \(E_t\) has trace zero by the outer Cartan sign and Hasse. The possible \(t\bmod q\) thus avoid \(\pm1\) and satisfy the explicit trace test below. When \(q\mid S\), the original potentially good reduction has \(j=0\). Over a totally ramified good-reduction extension, Frobenius of the unchanged residue field is still outside the Cartan because \(K_q\) is unramified quadratic. Its trace is therefore zero and \(q\equiv2\bmod3\). This also covers those \(S\) whose valuation is a multiple of three.

When \(Cz\) is a \(q\)-unit, \(F\) is the quadratic twist by \(Cz\) of a good curve
\[
     Y^2=X^3+2X^2+\frac{1+u}{2}X.
\]
For the first contact \(u=\pm t\) and for the second \(u=\pm1/t\). Both signs are already covered by iterating the original \(t\)'s: changing \(t\) to \(-t\) preserves the trace-zero condition by quadratic twisting. At \(q\mid Cz\), necessarily \(q\mid z\); the \(X\) coefficient is nonzero, giving one of the good quartic twists \(Y^2=X^3+dX\). For the first contact this is at \(t=\infty\), allowed only at \(q\equiv2\bmod3\); for the second it is at \(t=0\), when the original \(j=1728\) must be supersingular. At the opposite endpoint the auxiliary finite formula has \(u=0\). Taking absolute traces permits all quadratic twists. In particular both orientations give the singleton zero at \(q=7\); the respective absolute lists at \(5\) are \(\{2,4\}\) and \(\{0\}\).

#### Verification at the five exact levels

The dimensions of the new spaces, in increasing order \(96,128,384,768,1152\), are \(2,4,8,16,20\). For example compute the genus of \(X_0(N)\) from its index, its elliptic points and its cusps, then subtract the old multiplicities \(\tau(N/d)\) for proper divisors \(d\). The 42 elliptic curves below are one original Cremona representative per rational isogeny class at those levels. The ten displayed primes distinguish all their systems within each level. Every one fails at least one required trace list for each possible field and contact. For rational coefficients, incongruent absolute traces here exclude every \(p>37\) because \(4\sqrt{37}<37\). This accounts for the *entire* spaces away from \(768\). The input equations come from Cremona’s allcurves table (Git blob identifier `baab5801d7f81e1d5c44f5eb5acf4f1e100bc90b`; a [branch link](https://github.com/JohnCremona/ecdata/blob/master/allcurves/allcurves.00000-09999) is also available).

For the remaining eight dimensions we compute the characteristic polynomials on the whole complement, independently for \(T_5,T_7\). The definite algebra of discriminant three has the class-number-one maximal order \(\mathcal O=\mathbf Z[\omega]+\mathbf Z[\omega]j\), with \(\omega^2+\omega+1=0,\ j^2=-1,\ j\omega=\bar\omega j\). Its twelve units are exactly the norm-one elements (the norm is \(N(x)+N(y)\)). The order has reduced discriminant three; its one unit orbit accounts for the full mass \((3-1)/12=1/6\) with units modulo signs. At \(2^e\), let \(P_e(Z)\) be the characteristic polynomial of the indicated good Hecke operator on the functions on \(\mathcal O^\times\backslash\mathbf P^1(\mathbf Z/2^e)\). These functions carry the weight-two Brandt action with Eichler level \(2^e\), and the matrix for \(T_q\) counts each left unit class of norm-\(q\) elements once, acting on the projective point; no vertex stabilizer is divided out in this action on functions. The definite Jacquet–Langlands correspondence identifies its nonconstant systems with the \(3\)-new forms of level \(3\cdot2^e\). Locally at three the maximal order allows exactly unramified twists of Steinberg under transfer; there is no \(3\)-old term. The sole Eisenstein constant system has the same multiplicity one at all these levels. At two a cuspidal new system at conductor exponent \(j\le e\) occurs with multiplicity \(e-j+1\). Therefore the exact-level-\(768\) polynomial is
\[
                        P_8P_6/P_7^2 .
\]
The constant cancels and each lower exponent has net multiplicity zero. For the explicit projective-line and norm-element method see [Dembélé–Voight, *Explicit methods for Hilbert modular forms*, definite method](https://jvoight.github.io/articles/hmf-crm-bcn-053024.pdf).

The computation represents \(\omega\) by multiplication on the basis \(1,\omega\), and \(j\) by \(x\mapsto\beta\bar x\) with \(N(\beta)=-1\bmod 2^e\). These operators give the full matrix algebra over \(\mathbf Z/2^e\): modulo two, multiplication on \(\mathbf F_4\) and multiplication followed by conjugation are linearly independent two-dimensional spaces; lift by Nakayama. The norm bound gives \(|a|,|b|\le2\sqrt q\) for each Eisenstein pair. The two projective charts are \((x:1)\) and \((1:2y)\).

After exact division by the eight known rational linear factors at \(768\), each of \(T_5,T_7\) has polynomial \((Z^2-8)^2(Z^2-12)^2\). For \(K=I\) the trace at seven must reduce to zero, incompatible with either square \(8,12\). For \(K=M\) the squares of the allowed traces at five are \(0,4,16\), all distinct modulo \(p>37\) from \(8,12\). These are separate one-prime exclusions; no pairing of the two characteristic polynomials or of their eigenvectors is used. This finishes (1), including all signed parameters and all residual primes under consideration.

#### Fixed computation

The JavaScript below was executed with exact integer matrices; its small finite-field point counts are also exact. It uses only the five fixed levels and ten auxiliary primes.

```javascript
const rows = [[96,"a",[0,1,0,-2,0]],[96,"b",[0,-1,0,-2,0]],[128,"a",[0,1,0,1,1]],[128,"b",[0,1,0,3,-5]],[128,"c",[0,-1,0,1,-1]],[128,"d",[0,-1,0,3,5]],[384,"a",[0,1,0,-3,-3]],[384,"b",[0,-1,0,2,-2]],[384,"c",[0,1,0,2,2]],[384,"d",[0,-1,0,-3,3]],[384,"e",[0,1,0,-6,-18]],[384,"f",[0,-1,0,-6,18]],[384,"g",[0,-1,0,-35,-69]],[384,"h",[0,1,0,-35,69]],[768,"a",[0,-1,0,-23,51]],[768,"b",[0,-1,0,1,3]],[768,"c",[0,1,0,-23,-51]],[768,"d",[0,1,0,-7,5]],[768,"e",[0,-1,0,-3,-9]],[768,"f",[0,-1,0,-7,-5]],[768,"g",[0,1,0,-3,9]],[768,"h",[0,1,0,1,-3]],[1152,"a",[0,0,0,-9,-10]],[1152,"b",[0,0,0,-6,-4]],[1152,"c",[0,0,0,-81,-270]],[1152,"d",[0,0,0,-6,4]],[1152,"e",[0,0,0,15,38]],[1152,"f",[0,0,0,6,20]],[1152,"g",[0,0,0,-21,34]],[1152,"h",[0,0,0,-21,-34]],[1152,"i",[0,0,0,-318,2180]],[1152,"j",[0,0,0,-318,-2180]],[1152,"k",[0,0,0,-57,-430]],[1152,"l",[0,0,0,-54,108]],[1152,"m",[0,0,0,-9,10]],[1152,"n",[0,0,0,-54,-108]],[1152,"o",[0,0,0,-81,270]],[1152,"p",[0,0,0,-30,52]],[1152,"q",[0,0,0,-30,-52]],[1152,"r",[0,0,0,15,-38]],[1152,"s",[0,0,0,6,-20]],[1152,"t",[0,0,0,-57,430]]];
const levels = [96,128,384,768,1152];
const primes = [5,7,11,13,17,19,23,29,31,37];
const mod = (x,n) => ((x % n) + n) % n;
function inverse(x,n) {
  for (let k = 1; k < n; k++) if (mod(x*k,n) === 1) return k;
  throw Error("nonunit");
}
function symbols(q) {
  const v = Array(q).fill(-1);
  v[0] = 0;
  for (let x = 1; x < q; x++) v[mod(x*x,q)] = 1;
  return v;
}
function trace(curve,q) {
  const [a1,a2,a3,a4,a6] = curve, chi = symbols(q);
  let total = 0;
  for (let x = 0; x < q; x++) {
    const disc = (a1*x+a3)**2 + 4*(x**3+a2*x*x+a4*x+a6);
    total -= chi[mod(disc,q)];
  }
  return total;
}
function traceLists(q) {
  const result = [new Set(),new Set()];
  function put(row,value) { result[row].add(Math.abs(value)); }
  function finite(t) { return trace([0,2,0,mod((1+t)*inverse(2,q),q),0],q); }
  function quartic(row) {
    for (let d = 1; d < q; d++) put(row,trace([0,0,0,d,0],q));
  }
  for (let t = 0; t < q; t++) {
    if (t === 1 || t === q-1 || trace([0,0,0,-3,2*t],q) !== 0) continue;
    put(0,finite(t));
    if (t) put(1,finite(inverse(t,q))); else quartic(1);
  }
  if (q % 3 === 2) { quartic(0); put(1,finite(0)); }
  return result.map(s=>[...s].sort((a,b)=>a-b));
}
const lists = Object.fromEntries(primes.map(q=>[q,traceLists(q)]));
const signatures = new Map(levels.map(n=>[n,new Set()]));
const misses = [];
for (const [n,label,curve] of rows) {
  const signature = primes.map(q=>trace(curve,q)).join(",");
  signatures.get(n).add(signature);
  const fields = [128,384,1152].includes(n) ? [-1] : [-1,-3];
  for (const field of fields) for (let side = 0; side < 2; side++) {
    const found = primes.some(q=>symbols(q)[mod(field,q)] === -1 &&
      !lists[q][side].includes(Math.abs(trace(curve,q))));
    if (!found) misses.push([n,label,field,side]);
  }
}
console.log("lists",JSON.stringify(lists));
console.log("distinct rational systems",levels.map(n=>signatures.get(n).size));
console.log("survivors",JSON.stringify(misses));
if (misses.length || levels.map(n=>signatures.get(n).size).join()!=="2,4,8,8,20")
  throw Error("rational verification");
function brandt(n,q) {
  const residue = x => mod(x,n);
  function product(a,b) {
    return [a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],
            a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]].map(residue);
  }
  const norm = (a,b) => a*a-a*b+b*b;
  const eisenstein = (a,b) => [a,-b,b,a-b].map(residue);
  let beta;
  for (let a=0; a<n && !beta; a++) for (let b=0; b<n && !beta; b++)
    if (residue(norm(a,b))===n-1) beta = [a,b];
  const j = product(eisenstein(...beta),[1,-1,0,-1]);
  function elements(m) {
    const found=[], bound=2*Math.floor(Math.sqrt(m))+2;
    for (let a=-bound;a<=bound;a++) for (let b=-bound;b<=bound;b++)
      for (let c=-bound;c<=bound;c++) for (let d=-bound;d<=bound;d++) {
        if (norm(a,b)+norm(c,d)!==m) continue;
        const x=eisenstein(a,b), yj=product(eisenstein(c,d),j);
        found.push(x.map((v,i)=>residue(v+yj[i])));
      }
    return found;
  }
  const units=elements(1), seen=new Set(), reps=[];
  for (const a of elements(q)) {
    if (seen.has(a.join())) continue;
    reps.push(a);
    for (const u of units) seen.add(product(u,a).join());
  }
  if (units.length!==12 || reps.length!==q+1) throw Error("Hecke cosets");
  function action(m,t) {
    const x=t<n?t:1, y=t<n?1:2*(t-n);
    const u=residue(m[0]*x+m[1]*y), v=residue(m[2]*x+m[3]*y);
    return v%2 ? residue(u*inverse(v,n)) : n+residue(v*inverse(u,n))/2;
  }
  const orbit=Array(3*n/2).fill(-1), points=[];
  for (let t=0;t<orbit.length;t++) {
    if (orbit[t]>=0) continue;
    const k=points.length;
    points.push(t);
    for (const u of units) orbit[action(u,t)] = k;
  }
  return points.map(t=>reps.map(a=>orbit[action(a,t)]));
}
function charpoly(adj) {
  const n=adj.length, coeff=[1n];
  let matrix=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(i===j)));
  for (let k=1;k<=n;k++) {
    const next=adj.map(row=>Array.from({length:n},(_,j)=>
      row.reduce((s,i)=>s+matrix[i][j],0n)));
    const tr=next.reduce((s,row,i)=>s+row[i],0n);
    if (tr%BigInt(k)) throw Error("trace denominator");
    const c=-tr/BigInt(k);
    coeff.push(c);
    for (let i=0;i<n;i++) next[i][i]+=c;
    matrix=next;
  }
  return coeff;
}
function multiply(a,b) {
  const c=Array(a.length+b.length-1).fill(0n);
  for (let i=0;i<a.length;i++) for (let j=0;j<b.length;j++) c[i+j]+=a[i]*b[j];
  return c;
}
function divide(a,b) {
  const rem=a.slice(), c=[];
  for (let i=0;i<=a.length-b.length;i++) {
    const value=rem[i]; c.push(value);
    for (let j=0;j<b.length;j++) rem[i+j]-=value*b[j];
  }
  if (rem.some(v=>v!==0n)) throw Error("polynomial remainder");
  return c;
}
for (const q of [5,7]) {
  const polys=[64,128,256].map(n=>charpoly(brandt(n,q)));
  let poly=divide(multiply(polys[0],polys[2]),multiply(polys[1],polys[1]));
  for (const [n,label,curve] of rows) if (n===768)
    poly=divide(poly,[1n,-BigInt(trace(curve,q))]);
  const factor=multiply([1n,0n,-8n],[1n,0n,-12n]);
  if (poly.join()!==multiply(factor,factor).join()) throw Error("new quotient");
  console.log("residual",q,poly.join(","));
}
```

The execution returned

```text
lists {"5":[[2,4],[0]],"7":[[0],[0]],"11":[[0,6],[0,6]],"13":[[2],[2]],"17":[[2,8],[6]],"19":[[2],[0]],"23":[[0],[0]],"29":[[4,8,10],[0,4]],"31":[[0,8],[0,10]],"37":[[2],[6]]}
distinct rational systems [2,4,8,8,20]
survivors []
residual 5 1,0,-40,0,592,0,-3840,0,9216
residual 7 1,0,-40,0,592,0,-3840,0,9216
```

The following independent PARI/GP reproduction runs through the five complete new spaces directly, using field norms. The preceding JavaScript supplies the reported executed certificate.

```gp
Q=[5,7,11,13,17,19,23,29,31,37];
trE(q,t)=-sum(x=0,q-1,kronecker(x^3-3*x+2*t,q));
trF(q,t)=abs(sum(x=0,q-1,kronecker(x^3+2*x^2+lift(Mod(1+t,q)/2)*x,q)));
tr4(q)=Set(vector(q-1,d,abs(sum(x=0,q-1,kronecker(x^3+d*x,q)))));
anNorm(t)=if(type(t)=="t_POLMOD",abs(norm(t)),abs(t));
{
T=matrix(2,#Q);
for(i=1,#Q,
  q=Q[i]; a=[]; b=[];
  for(t=0,q-1,
    if(t==1 || t==q-1 || trE(q,t)!=0,next);
    a=setunion(a,[trF(q,t)]);
    if(t,b=setunion(b,[trF(q,lift(Mod(1,q)/t))]),b=setunion(b,tr4(q)))
  );
  if(q%3==2,a=setunion(a,tr4(q)); b=setunion(b,[trF(q,0)]));
  T[1,i]=a; T[2,i]=b
);
Nlist=[96,128,384,768,1152];
for(z=1,#Nlist,
  N=Nlist[z]; basis=mfeigenbasis(mfinit([N,2],0)); dims=0;
  D=if(N==96 || N==768,[-1,-3],[-1]);
  for(fno=1,#basis,
    f=basis[fno]; dims+=poldegree(mfparams(f)[4]); v=mfcoefs(f,37);
    for(k=1,#D,for(side=1,2,
      g=0;
      for(i=1,#Q,
        q=Q[i]; if(kronecker(D[k],q)!=-1,next);
        u=v[q+1];
        g=gcd(g,anNorm(prod(j=1,#T[side,i],u^2-T[side,i][j]^2)))
      );
      if(g==0 || vecmax(factor(max(2,g))[,1])>37,error("survivor",[N,fno,D[k],side,g]))
    ))
  );
  print(N," dimension ",dims," all excluded")
)
}
```
