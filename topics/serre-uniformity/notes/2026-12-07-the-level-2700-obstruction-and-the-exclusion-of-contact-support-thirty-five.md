# 支撑 35 在任意端点全排，以及不含 7 的原线性因子的素支撑

取 [原负平方极点族与完整有理三核](2026-12-07-a-rational-point-of-order-three-on-the-full-depth-eisenstein-comparison.md) 的设定。\(u,v\) 是互素、各与 \(6\) 互素的不同正整数，\(U=u+v,\ V=u-v,\ S=UV,\ D=u^2+v^2\)。原曲线与实际模 \(p\) 比较满足
\[
 C:y^2=x^3-3S^2x+2DS^2,\qquad
 C[p]\simeq A_b[p],\qquad A_b:y^2=x^3+b^2 .
\]
这里 \(C\) 非 CM，\(p>37\) 为实际异常素，\(M=\mathbf Q(\sqrt{-3})\)，\(p\equiv2\bmod3\)，\(b\) 是原比较给出的无立方正整数；有 \(7,13,37\mid S\)，\(v_3b\equiv v_3 S\bmod3\)。记 \( {\cal R}(n)=\{q\ge5:3\nmid v_q(n)\},\quad R=\prod_{q\in{\cal R}(S)}q\)。

**定理。** 选 \(F=u+v\) 或 \(u-v\) 中不被 7 整除的唯一因子。若 \(3\mid v_3 F\)，则 \(F\) 有一枚异于 5 的活动素，即 \({\cal R}(F)\setminus\{5\}\ne\varnothing\)。其余线性因子的活动素数和乘法极点的分裂类型均任意。进一步，在全部原端点上
\[
 R\ne35 .
\]
这里允许 \(u,v\) 非平方，对 \(v_2S,v_3S\) 无附加条件。

## 1. 支撑 35 的原二分域确定 3 处的因子

以下根据 \(R=35\) 推出定理第一句需要的局部输入。依 [两条线性因子各有活动素](2026-12-07-a-separate-active-prime-in-each-linear-factor-at-negative-square-poles.md)，5、7 分居 \(u+v,u-v\) 两因子。必要时将 \(v\) 换为 \(-v\)，此后允许 \(v\) 有号，记 \(F=U,\ 7\mid V,\ 5\mid U\)。这一步使 \(u+v\) 与 \(u-v\) 对换，\(C,D,S,A_b\) 均为同一对象；两个有号端点仍各为有号整数的 \(p\) 次幂。置 \(t=U/V\)。[支撑 35 的十八条有理立方线](2026-12-07-the-two-division-field-and-the-reciprocal-mordell-point-on-the-smallest-contact-support.md) §1 由十个固定好素的整数迹给 \([t]=[b]^{\pm1}\) 于 \(\mathbf Q^\times/\mathbf Q^{\times3}\)。换号使 \(t\) 取逆，仍满足同一二择。

在 \(\mathbf Q_7\) 取 \(\sqrt{2D}\equiv2v\bmod7\)，置 \(b'=S\sqrt{2D}\)。因为 \(7\mid V\)，有 \(U\equiv2v\bmod7\)，从而 \(b't=U^2\sqrt{2D}\) 是 \(\mathbf Q_7\) 的单位立方。这里 \(7\) 是真活动素。用同一 \(\sqrt[3]{S}\) 同时缩放两曲线的 \(x,y\) 后，\(C\) 与 \(A_{b'}\) 有相同的好特纤 \(Y^2=X^3+2D\)，线性项的差为 \(-3 S^{2/3}X\)。对每个 \(G_{\mathbf Q_7}\) 元，缩放标架的下降作用也相同；由好约化专化 \(C[p]\simeq A_{b'}[p]\) 在 \(\mathbf Q_7\) 上成立。

若全域 \([b]=[t]\)，则 \([b']=[b]^{-1}\) 在 \(\mathbf Q_7\)，且因 \(3\nmid v_7 b\) 是真惯性三次角。\(7\) 在 \(M\) 分裂，令 \(\pi,\bar\pi\) 为好 CM 曲线 \(A_1\) 的 7-Frobenius 两特征值。在同一 Frobenius 提升上，乘一适当惯性元，使 \(b\) 的扭角取 \(\zeta_3\)，\(b'\) 的扭角必取其逆。两曲线对应迹差为
\[
 \pm(\zeta_3-\bar\zeta_3)(\pi-\bar\pi).
\]
这是非零整数：范数 \(N\pi=7\) 排除 \(\pi=\bar\pi\)。差的绝对值至多 \(4\sqrt7<p\)，违背真实局部模 \(p\) 同构。因此全域 \([t]=[b]^{-1}\)。特别地
\[
 v_3U-v_3V\equiv-v_3b\equiv-v_3U-v_3V\bmod3,\qquad 3\mid v_3U.
\]
此时 \(U\) 在 6 外只有 5 活动。下节证一般形式，立即完成 \(R=35\) 的排除。

## 2. 实际 Frey 曲线的层与五处迹

对定理第一句作反证。仍可通过上述符号约定取 \(F=U,\ 7\mid V\)，假设 \(3\mid v_3U,\ {\cal R}(U)\subseteq\{5\}\)。于是
\[
 U=C_0 Z^3,\qquad |C_0|=2^i5^j,\quad 0\le i,j\le2,\qquad 3\nmid C_0 .
\]
R2 的原极点估值使 \(u,v\) 都是有号整数的 \(p\) 次幂。两项互素，均与 \(C_0Z\) 互素；两者的绝对值不会同时为 1。对 \(u+v=C_0Z^3\) 取 Bennett–Vatsal–Yazdani 的同一 Frey 曲线（允许按原文交换两个有号项或同时换号）：
\[
 {\cal E}: y^2+3 C_0 Zxy+C_0^2 v\,y=x^3,\qquad
 \Delta=27 C_0^8u v^3 .
\]
降层给权二、平凡中心的一个规范新形式，所在精确层 \(N\mid2700=2^2 3^3 5^2\)。具体地，2 导指数至多 2 由 [BVY Corollary 3.3、Lemma 3.4](https://doi.org/10.1112/S0010437X04000983) 的真互素 \(p,p,3\) 模型；\(3\nmid C_0uv\) 给 \(v_3\Delta=3\)，因小于 12 是极小判别式，Ogg 公式给 3 导指数至多 3。5 处椭圆曲线的导指数至多 2。其余整除两项的素由同一 BVY 降层去掉。该论证并未限制 \(v_3Z\)。

下列 \(q=7,11,13,17,37\) 全是两原项的单位处，由原 Tate 同余 \(q\mid uv\Rightarrow q\equiv\chi_M(q)\bmod p\)。它们也与 \(C_0\) 互素。当 \(q\nmid U\)，以 \(C_0Z\) 为尺度给好模型 \(y^2+3xy+j y=x^3,\ j=v/U\)。当 \(q\mid U\)，原方程的好约化为 \(y^2+j y=x^3,\ j\ne0\)。在 7，已知 \(7\mid V\) 且 \(7\nmid U\)，从而 \(j=1/2\)。在 13、37，由 \(q\mid S\) 或取 \(j=1/2\)，或取第二种模型。在惰素 11、17，原曲线若 \(q\nmid S\) 则好且原 \(a_q(C)=0\)，逐个原比 \(s=u/v\bmod q\) 求迹只允许 \(s=\pm1\)（[取根后两因子的素域证书](2026-12-07-active-primes-on-both-linear-factors-at-every-dyadic-root-of-the-original-endpoints.md) §1）。这些 \(q\) 的两类 Frey 模型的确切允许集合为

| \(q\) | \(7\) | \(11\) | \(13\) | \(17\) | \(37\) |
|---:|:---|:---|:---|:---|:---|
| \(T_q\) | \(\{-4\}\) | \(\{0\}\) | \(\{-7,2,5\}\) | \(\{0\}\) | \(\{-10,-1,11\}\) |

交换原两项保持 \(j=1/2\) 的分支和各非零 \(j\) 的集合。下方证书的五组迹可以直接数点：
\[
 a_q(y^2+a_1xy+a_3y=x^3)
 =-\sum_{X\in\mathbf F_q}\left(\frac{(a_1X+a_3)^2+4X^3}{q}\right).
\]

## 3. 全部 125 个规范系统

对层整除 2700 的每个规范系统取
\[
 g_f=\gcd_{q=7,11,13,17,37}\left|
 N_{K_f/\mathbf Q}\!\left(\prod_{t\in T_q}(a_q(f)-t)\right)\right|.
\]
全部非零值只为 \(1,2,3,4,5,6,7,9\)。只有精确层 36 的第 1 轨、675 的第 5 轨、2700 的第 2 轨给零。对这三轨单独执行 PARI 的 \(\mathrm{mfisCM}\)，三个判别式均为 \(-3\)。BVY Proposition 4.3 排除实际 Frey 曲线来自这类形式，因为 2 在 \(M\) 惰且 \(p>37\)。所有非零值也不被 \(p\) 整除，得证。以上只计算固定辅助层的新形式，与待排原素 \(p\) 的大小无关。

以下为 PARI/GP 2.15.2 的完整输入。数域范数用特征多项式的结果式计算。

~~~gp
default(parisizemax,450000000);
qs=[7,11,13,17,37];
sets=[[-4],[0],[-7,2,5],[0],[-10,-1,11]];
absnorm1(z,pol)=abs(polresultant(pol,lift(z),y));
check35()={
  my(L=List(),levels=divisors(2700));
  for(i=1,#levels,
    my(N=levels[i],fs=mfeigenbasis(mfinit([N,2],0)));
    for(j=1,#fs,
      my(a=mfcoefs(fs[j],37),g=0);
      for(k=1,#qs,
        my(z=1);
        for(e=1,#sets[k],z*=a[1+qs[k]]-sets[k][e]);
        g=gcd(g,absnorm1(z,mfparams(fs[j])[4]))
      );
      listput(L,[N,j,g]); if(g==0 && mfisCM(fs[j])!=-3,error("surviving non-CM form"))
    )
  );
  
  if(#L!=125,error("orbit count"));print(Vec(L));print(select(x->x[3]==0,Vec(L)));
  print(Set(vector(#L,i,L[i][3])));
};
check35();
~~~

按每个精确层 \(N\) 列出全部共轭轨的 \(g_f\)，次序与上方程序相同。

| \(N\) | 全部 \(g_f\) |
|---:|:---|
| 15 | 2 |
| 20 | 6 |
| 27 | 3 |
| 30 | 6 |
| 36 | 0 |
| 45 | 2 |
| 50 | 1, 3 |
| 54 | 3, 3 |
| 75 | 1, 2, 1 |
| 90 | 6, 6, 6 |
| 100 | 2 |
| 108 | 9 |
| 135 | 1, 1, 3, 3 |
| 150 | 2, 2, 2 |
| 180 | 6 |
| 225 | 1, 2, 1, 9, 1, 4 |
| 270 | 3, 3, 3, 3 |
| 300 | 2, 3, 1, 2 |
| 450 | 2, 2, 3, 2, 1, 2, 2 |
| 540 | 3, 3, 3, 3, 3, 3 |
| 675 | 1, 1, 4, 5, 0, 1, 1, 1, 1, 1, 1, 1, 1, 7, 1, 1, 1 |
| 900 | 2, 2, 2, 4, 5, 1, 3, 3 |
| 1350 | 3, 3, 3, 3, 1, 1, 1, 1, 1, 3, 1, 1, 1, 1, 1, 1, 1, 3, 1, 1, 1, 1, 1, 1 |
| 2700 | 9, 0, 1, 4, 1, 3, 1, 1, 3, 1, 5, 1, 3, 1, 1, 1, 1, 1, 1, 1, 1, 5, 1 |
