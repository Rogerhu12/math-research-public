# R113. 长柱方案的准确换参根及其局部唯一性

2026-11-29。**已证明。** 取 R112 的材料窗 $S=\operatorname{float}(.36)$、$b=\operatorname{float}(.3)$、$k=1/2$，以及原 R87 已接受的 $\lambda_0=\operatorname{float}(.256)$ 终态的全部 48 个物理支撑系数。将这 48 个数代入 R53 准确材料积分所得的旧子核，在新窗中有一个保持原第一法向支撑系数 $q=\operatorname{float}(.012)$ 的准确换参。其参数 $\lambda_*$ 在 $[\operatorname{float}(.35),\operatorname{float}(.40)]$ 内唯一，并满足

$$
.375079<\lambda_*<.375827,\qquad
|\lambda_*-\operatorname{float}(.3754538333421505)|<.000375 .
$$

后一浮点数是 R112 已生成的 48 模新窗热启动参数。这里唯一的是完整函数空间中所构造的逆规范分支在上述区间内的根。新窗的 $\lambda=1$ 续入、47 个尾模的截断误差与全场验收仍须由实际求解支付。[原接受种子](../scripts/geometry_f9f458c8_short_endpoint_seed.json)；[R112 的有限热启动](../notes/2026-11-29-f9f458c8-math-tall-column-warm-seed.json)。

## 同一实际材料曲率的逆规范

记 $L=\pi/3$，$K(u)$ 为原种子在旧窗 $\operatorname{float}(.675)$、旧 $\lambda_0$ 下的准确子核材料曲率，$u\in[0,L]$。令 $W$ 为新九次窗、$\chi=1-W$、$d=1-\lambda\chi$。R109 的逆公式给

$$
\beta=\frac{\int_0^L\chi(K-k)/d\,du}{\int_0^L W/d\,du},\qquad
B=(K-\lambda k\chi-\lambda\beta W)/d,\qquad
\Phi(u)=\int_0^uB(v)\,dv .
$$

在所验证的盒上 $d>0$ 且分母为正。$B$ 满足 $\int_0^L B=L$，逐点代回 R53 恢复 $K$。下述实际区间运算支付 $B>0$。因此反射、三重延拓及原对称中心规范给出严格凸闭母核。第一支撑系数为
$$
Q(\lambda)=\frac1{4L}\int_0^L\cos(3\Phi(u))\,du .
$$
当 $Q(\lambda)=q$ 时，两个窗口所得子核有相同的完整材料曲率与对称规范，故子核及其材料 jet 相同。以这同一准确子核和同一物理 $\delta$ 为输入的几何表达式取值相同。已存 GL 评价器、48 模截断母核和旧径向离散场须分别检查；准确换参只重新解释真实积分中的输入曲线。[R109 的逆构造及规范](R109-exact-short-window-warm-reparametrization.md)。

## 严格负导数

$K$ 不依赖新参数 $\lambda$。逆公式在该紧盒有连续一阶参数导数，积分可逐项求导。记点为 $\partial_\lambda$，从 $dB=K-\lambda k\chi-\lambda\beta W$ 与 $\int B=L$ 得
$$
T=\partial_\lambda(\lambda\beta)
  =\frac{\int_0^L\chi(B-k)/d\,du}{\int_0^L W/d\,du},\qquad
\dot B=\frac{\chi(B-k)-WT}{d}.
$$
于是
$$
\dot\Phi(u)=\int_0^u\dot B(v)\,dv,\qquad
Q'(\lambda)=-\frac3{4L}\int_0^L\sin(3\Phi(u))\,\dot\Phi(u)\,du .
$$

沿用 R109 的旧法向格及左右端材料坐标区间，每格 $B,d,\chi,W$ 都已在整段新 $\lambda$ 盒上包住。第一遍积出 $T$。第二遍用 $\dot B$ 的整格包围向前累加 $\dot\Phi$。若某格材料长度上界为 $h$，内部导数原函数取值被左端的 $\dot\Phi$ 区间加 $[0,h]\dot B_{\rm cell}$ 包住，即使 $\dot B$ 格内变号也成立。$B>0$ 和 $\int B=L$ 给出整格 $\Phi$ 的左右界，取与 $[0,L]$ 的交；区间交错 Taylor 计算 $\sin(3\Phi)$，并与 $[0,1]$ 取交。乘材料长度累加得到整盒的 $Q'$。所有基本运算均用向外相邻 binary64 数，$\pi$ 与三角余项沿用 R109 的有理验证。

## 实际三层结果

表中界均向外展示。所标 $\lambda$ 端点使用输入字面对应的准确 binary64 值。

| 旧法向格数 | 新 $\lambda$ 盒 | 全盒 $Q'$ | 左端 $Q$ | 右端 $Q$ |
|---:|---|---|---|---|
| 2048 | $[.35,.40]$ | $[-.173698,-.056761]$ | $[.014148,.015428]$ | $[.008413,.009778]$ |
| 8192 | $[.372,.379]$ | $[-.123211,-.104365]$ | $[.012226,.012556]$ | $[.011428,.011760]$ |
| 32768 | $[.3746,.3763]$ | $[-.116172,-.111451]$ | $[.012055849,.012138319]$ | $[.011862215,.011944866]$ |

最粗格已给整个 $[.35,.40]$ 上 $B\in[.781791,1.314690]$、连续严格递减及异号，因此根存在并在此盒唯一。细格在整盒及所有 $u$ 上给 $B\in[.803224,1.295712]$、$\beta\in[.445437,.446881]$。细格左端 $Q-q>.00005584$、右端 $q-Q>.00005512$，结合 $|Q'|<.116172$ 的中值定理，根离左端超过 $.00048$，离右端超过 $.000474$。将 binary64 端点向外展示即得开头的严格参数界及相对实际有限热启动的距离。

公开输入字节的 SHA-256 为 bca71379843ea1bd2a93c6554078b4d962e2b49775ea0d19d2e1010b73cd1bd7，上游接受运行的 SHA-256 为 ab28328112d247e8832ef16cf457609492e6898f6212b25d522bd44342bd56c4。参数化同一 Node 入口，保留旧窗无参数调用。已实际执行下列两个入口，旧窗 stdout 与 R109 原三层 JSON 逐字节相同，新窗 stdout 与本条三层 JSON 逐字节相同。

~~~bash
node topics/visible-flex-held-10pct/scripts/geometry_f9f458c8_short_window_warm_cert.mjs
node topics/visible-flex-held-10pct/scripts/geometry_f9f458c8_short_window_warm_cert.mjs --halfwidth .36
~~~

[区间源码](../scripts/geometry_f9f458c8_short_window_warm_cert.mjs)；[新窗完整标量输出](../notes/2026-11-29-f9f458c8-math-tall-window-warm-cert.json)；[原窗回归对照](../notes/2026-11-29-f9f458c8-math-short-window-warm-cert.json)。
