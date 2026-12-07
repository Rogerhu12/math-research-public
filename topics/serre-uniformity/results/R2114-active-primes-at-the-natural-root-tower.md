# R2114 应用补充：原自然根各层的活动素

设 \(u,v\) 是互素、各与 \(6\) 互素的不同正整数，\(S=u^2-v^2,\ D=u^2+v^2\)。对原非 CM 曲线
\[
 C:y^2=x^3-3S^2x+2DS^2,\qquad j(C)=-432\,S^2/(uv)^2
\]
设 \(p>37\) 是实际异常素。定义
\[
 {\cal R}(n)=\{q\ge5: v_q(n)\not\equiv0\bmod3\},\qquad
 R=\prod_{q\in{\cal R}(S)}q .
\]

**定理。** 设 \(u=a^d,v=c^d\)，其中 \(a,c>0\) 都是有理整数的 \(p\) 次幂。若 \((d,15)=1\)，或 \(d\) 为奇数且 \(5\nmid d\)，则
\[
 {\cal R}(a+c)\ne\varnothing,\qquad {\cal R}(a-c)\ne\varnothing.
\]
无需指定两个端点处的乘法约化类型、\(v_2 S\) 或 \(v_3 S\)。

若 \(u=A^{2^k},v=B^{2^k}\)（\(k\ge0\)），原 Tate 估值条件保证 \(A,B\) 仍是整数的 \(p\) 次幂。因此下列 \(k+2\) 个整数各含一个真活动素，且所取素两两不同：
\[
 A-B,\quad A+B,\quad A^2+B^2,\quad\ldots,\quad
 A^{2^k}+B^{2^k}.
\]
这里的列表对 \(k=0\) 只有 \(A-B,A+B\)。特别地，任何两个平方端点均有 \(\omega(R)\ge3\)，故 \(R\) 只有两枚素（包括 \(R=35\)）的平方端点全排。更精确地，\(A^{2^j}+B^{2^j}\) 中所得的奇素满足 \(q_j\equiv1\bmod 2^{j+1}\)，\(0\le j\le k\)。这给出
\[
 R\ \ge\ 5\prod_{j=0}^{k}(2^{j+1}+1).
\]
同一原数据若 \(u=x^{p^h},v=y^{p^h}\)，则每个 \(1\le t\le h\) 的两条底层线 \(x^{p^t}\pm y^{p^t}\) 各有活动素。这里只从真 \(p\) 次端点使用一次模 \(p\) 降层。

前文[支撑 35 的二分域及反向有理点](../notes/2026-12-07-the-two-division-field-and-the-reciprocal-mordell-point-on-the-smallest-contact-support.md) §1 的任意端点二分域匹配仍有独立内容。该文 §§2–3 在指定二、三局部情况下给出四条固定曲线的另一证明。这里去掉这些局部限制，也处理其它所有两素支撑。

## 1. 固定小素处的原数据

由[实际有理三核](../notes/2026-12-07-a-rational-point-of-order-three-on-the-full-depth-eisenstein-comparison.md)，\(p\equiv2\bmod3\)，有原 \(C[p]\simeq A_b[p]\)，其中 \(A_b:y^2=x^3+b^2\) 为 \(M=\mathbf Q(\sqrt{-3})\) 的 CM 曲线，并且 \(7,13\mid S\)。每个 \(q\mid uv\) 都满足 \(q\equiv\chi_M(q)\bmod p\)。因此 \(5,7,11,13,17\) 全是原端点单位所在的素处，而且都不同于 \(p\)。

在 \(q=5,11,17\)，置 \(s=u/v\bmod q\)。若 \(s\ne\pm1\)，则 \(C\) 好约化，除以尺度 \(v\) 后方程为
\[
 y^2=x^3-3(s^2-1)^2x+2(s^2+1)(s^2-1)^2.
\]
\(q\) 在 \(M\) 惰。其 Frobenius 在原 \(C[p]\) 上迹为零，因而 Hasse 界使整数迹等于零。逐个 \(s\in\mathbf F_q^\times\) 检查方程：在三个域中，所有 \(s\ne\pm1\) 的迹均非零。包括接触后实际可留的 \(s\) 各只有 \(1,-1\)。在 7、13，\(q\mid S\) 直接给 \(s=\pm1\)。

固定两个符号之一，取 \(F=a+\epsilon c,\ \epsilon=\pm1\)。在上列五处，\(r=a/(\epsilon c)\) 满足 \(r^{2d}=1\)。当 \((d,15)=1\) 时，5、13 的 \(r\) 的阶整除 4，7、11 的阶整除 2，因为相应单位群的阶分别是 \(4,12,6,10\)。若 \(d\) 为奇数且 \(5\nmid d\)，则 5、11、17 的 \(r\) 的阶均整除 2。

## 2. 同一 Frey 曲线的四个整数迹

反设 \({\cal R}(F)=\varnothing\)。\(F=C_0 Z^3\)，其中 \(C_0\) 是有号的 \(2,3\) 支撑无立方数，\(|C_0|\mid36\)。记 \(a=x^p,c=y^p\)。原两项 \(a,\epsilon c\) 互素，也各与 \(C_0 Z\) 互素；\(|xy|=1\) 会给 \(u=v=1\)。故可按 Bennett–Vatsal–Yazdani 的同一 \((p,p,3)\) Frey 曲线及降层（[刊本，尤其 Corollary 3.3、Lemma 3.4、Proposition 4.3](https://doi.org/10.1112/S0010437X04000983)），亦见 [原两线性因子降层](../notes/2026-12-07-a-separate-active-prime-in-each-linear-factor-at-negative-square-poles.md) 与 R2106 的 972 证书。\(A=B=1\)（吸收有号 \(p\) 次项后），2 导指数至多 2、3 导指数至多 5，所得的权二新形式具有平凡中心且精确层 \(N\mid972\)。单位边只要求 \(|xy|>1\)，允许其中一个等于 1。

以 \(D_1,D_2\) 记两实际有号项，归一化的 Frey 曲线为
\[
 {\cal E}:\quad y^2+3C_0Zxy+C_0^2D_2 y=x^3,\qquad D_1+D_2=C_0 Z^3.
\]
在所用 \(q\ge5\)，\(q\nmid C_0D_1D_2\)。若 \(q\nmid F\)，以 \(C_0 Z\) 作尺度，模型化为 \(y^2+3xy+j y=x^3,\ j=D_2/F=1/(1+r)\)。交换两项把 \(r\) 取逆；整体换号给同样归一。若 \(q\mid F\)，模型为 \(y^2+j y=x^3,\ j\in\mathbf F_q^\times\)。两类的判别式均为单位；在第一类 \(1-j\) 也是单位。因此每个所列频率均为好处真迹，满足同时的模 \(p\) 特征值同余。

当 \((d,15)=1\) 时，允许的取值集合如下。表中 \(r=-1\) 一行分支允许所有 \(j\ne0\)，只扩大局部集合。
| \(q\) | \(r\) 的范围 | Frey 整数迹集合 |
|---:|:---|:---|
| 5 | \(r^4=1\) | \(-3,0,3\) |
| 7 | \(r^2=1\) | \(-4,-1,5\) |
| 11 | \(r^2=1\) | \(0\) |
| 13 | \(r^4=1\) | \(-7,2,5\) |

对每个规范新形式 \(f\) 的系数域 \(K_f\)，定义真整数
\[
 g_f=\gcd_{q=5,7,11,13}\left|
  N_{K_f/\mathbf Q}\!\left(\prod_{t\in T_q}(a_q(f)-t)\right)\right|.
\]
其中 \(T_q\) 为表中对应行。原同余使 \(p\mid g_f\)，也允许 \(g_f=0\)。下表按 PARI/GP 2.15.2 对每个精确新层给出全部 35 个 Galois 轨。

| \(N\) | 各轨的 \(g_f\) |
|---:|:---|
| 27 | 0 |
| 36 | 0 |
| 54 | 3, 3 |
| 81 | 12 |
| 108 | 0 |
| 162 | 108, 3, 3, 108 |
| 243 | 0, 0, 6, 12, 3, 3 |
| 324 | 6, 3, 6, 3 |
| 486 | 54, 6, 6, 6, 6, 54, 9, 9 |
| 972 | 0, 0, 0, 0, 18, 9, 9 |

九个零轨恰是 R2106 固定 972 证书已识别的九个有理 \(j=0\) 的 \(M\)-CM 系统。BVY Proposition 4.3 对这条真实 Frey 曲线排除它们：其 (a) 需要 2 在 CM 域分裂，(b) 需要 \(p\in\{5,7,13\}\)。2 在 \(M\) 惰且原 \(p>37\)。其余每个非零 \(g_f\) 只含 2 和 3，亦不可能。

在第二个指数条件中，\(r=\pm1\) 于 \(5,11,17\)，所以 Frey 的三个真迹都等于 0。当 \(r=-1\) 时为立方扭 \(j=0\) 在惰素的迹，当 \(r=1\) 时可在 \(j=1/2\) 的归一模型直接验算。此时就是前引两线性因子稿已付的 \(5,11,17\) 三频证书，非零的真范数公因子值为 \(3,6,9,12,18\)，其零轨仍为上述九个系统。两种情况下均与原异常素矛盾。

## 3. 从各条线返回原整数

对 \(u=A^{2^k},v=B^{2^k}\)，R2 迫所有奇素的端点估值被 \(p\) 整除（2、3 原先都是单位），\(p\) 是奇数，故 \(A,B\) 是 \(p\) 次幂。依次对 \(d=2^k,2^{k-1},\ldots,1\) 用两线性因子的结论。列表中的各因子在奇素处互素；它们的乘积恰为 \(S\)。对加号的第 \(j\) 个因子，\(A/B\) 在 \(\mathbf F_{q_j}^\times\) 的阶恰为 \(2^{j+1}\)，从而得到所述同余及乘积界。对于 \(d=p^j\)，原 \(p\equiv2\bmod3\) 且 \(p>37\)，同一证明适用。不同剥 \(p\) 层的活动素未必互异。

## 4. 复演固定证书

素域点数的直接校验如下。

~~~python
from sympy import legendre_symbol

def trace(q,a1,a2,a3,a4,a6):
    return -sum(int(legendre_symbol(((a1*x+a3)**2 +
               4*(x**3+a2*x*x+a4*x+a6)) % q,q)) for x in range(q))

for q in (5,11,17):
    def allowed(s):
        S,D=s*s-1,s*s+1
        return S % q==0 or trace(q,0,0,0,-3*S*S,2*D*S*S)==0
    assert [s for s in range(1,q) if allowed(s)]==[1,q-1]

targets={5:{-3,0,3},7:{-4,-1,5},11:{0},13:{-7,2,5}}
for q,answer in targets.items():
    traces=set()
    # gcd(d,15)=1 implies r^4=1 at 5,13 and r^2=1 at 7,11.
    e=4 if q in (5,13) else 2
    for r in range(1,q):
        if pow(r,e,q)!=1: continue
        if r==q-1:
            traces.update(trace(q,0,0,j,0,0) for j in range(1,q))
        else:
            traces.add(trace(q,3,0,pow(1+r,-1,q),0,0))
    assert traces==answer

~~~

以下用完整新空间计算，不按有理系数预筛。把设置换为 \([5,11,17]\) 和三个单元集合 \(\{0\}\) 可复演第二种指数的证书。

~~~gp
default(parisizemax,450000000);
qs=[5,7,11,13];
sets=[[-3,0,3],[-4,-1,5],[0],[-7,2,5]];
absnorm1(z,pol)=abs(polresultant(pol,lift(z),y));
check35()={
  my(L=List(),levels=divisors(972));
  for(i=1,#levels,
    my(N=levels[i],fs=mfeigenbasis(mfinit([N,2],0)));
    for(j=1,#fs,
      my(a=mfcoefs(fs[j],vecmax(qs)),g=0);
      for(k=1,#qs,
        my(z=1);
        for(e=1,#sets[k],z*=a[1+qs[k]]-sets[k][e]);
        g=gcd(g,absnorm1(z,mfparams(fs[j])[4]))
      );
      listput(L,[N,j,g])
    )
  );
  if(#L!=35,error("orbit count"));
  print(Vec(L));
  print(Set(vector(#L,i,L[i][3])));
};
check35();

~~~


## 根审核与严格适用范围

源为`5105c3c1b2a7cadd1af1c0121194dc67013e9a36`的同名notes，blob`1a7e3a47b738849583b5e75b7ce0ecaf0cbaf96d`。root完整核对原Frey模型、原端点的p次幂、所有小素处的真好约化、原刊BVY Corollary3.3/Lemma3.4/Proposition4.3；原刊所许|xy|>1允许一端为1。两指数条件合起来恰为5∤d且6∤d。

root在PARI/GP2.15.2独立重跑全部35轨的四频与三频证书，所得完整范数公因子分别为{0,3,6,9,12,18,54,108}和{0,3,6,9,12,18}，每轨数值与上表及既有三频证书逐一相同。数域范数在被取范数元素落入Q时仍在完整K_f上计算，不能只取该有理数本身；代码以resultant实现。两证书的九个零轨均沿用R2106已付的逐个M-CM识别，不把旧CM结论再编号。正式代码的mfcoefs上界改为vecmax(qs)，使切换到17的三频时仍直接可运行。素域点数另由独立逐点算法复核。

原p扫描没有重开。本结论只消费指定原端点的真实自然根，不从模p同余虚造整数根；p根塔只给各线非空，不能由此多计互异活动素。任大活动支撑、非平方端点与一般c4输入仍保留，完成标准未达到。
