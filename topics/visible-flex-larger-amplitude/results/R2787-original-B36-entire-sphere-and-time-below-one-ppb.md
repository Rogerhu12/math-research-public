# R2787. 固定 B 初面第 36 段的全时空八次位置

**已证明。** 设 $u=(t-a)/(b-a)$，$[a,b]=[5/8,31/48]$ 按 R2731 存档端点。令 $P$ 为原 R2151 有理位置，$Y_a,Y_b$ 为 B 的真实端姿，$C_j$ 为同一份 434 径向肩、284 径向帽、83 角模的九张位置控制。取 Lobatto 基数插值 $I_d$，$h=\min(8,d)$，令
$$
Y_d=I_dP +(1-u)(Y_a-P(a))+u(Y_b-P(b))+I_h C,\qquad C_0=C_8=0.
$$
$d=4$ 取偶数控制。以真实 B 初度量相对谱峰为 $E$（ppb），整球整段 $E(Y_4)>59.2772$，而
$$
.7815204<E(Y_8)<.86592.
$$
将 $I_8P$ 换回同一有理 $P$，整球整段仍有 $.78152009<E<.87035$。端姿及初度量一致。

先在 $x=2^{-40}$ 和 $x=\operatorname{float}(1.6409703524926336)-2^{-40}$ 两个材料圈，将两切向的原生有理与样条系数用 640 位球提取，卷积成角 Fourier、时 Chebyshev 的三项 Gram。两种符号的 $g_B\pm (g_d-g_B)/\tau$ 在全角全时间格上用最小特征值、两轴二阶系数绝对和乘格宽平方除八及舍入余量证正。反号点给下界。两圈四次分别落在 $(59.27720,61.06446),(14.39302,14.82699)$，八次在 $(.3120625,.3214717),(.7815204,.8050840)$。第二圈十六次下界 $.7815201$。

整球的 1234 个肩、802 个帽径段并入初面、两端与全部控制的结点。65 个时间余弦节点上逐段精算 $g_B\pm M(g_8-g_B)$，公开程序保留两真实半正定条件的正余量、极点归一、量化与径角舍入账。所有节点 $M\ge 1.25\times10^9$。固定单位材料方向的误差是时间余弦次数 $\le16$ 的偶三角多项式。由 Bernstein 强导数不等式，从绝对峰至最近节点至多 $\pi/128$，全时峰至多节点界乘 $\sec(\pi/8)$。R2835 对同一原生位置的插值余项先消去有理分子，盘 Jacobi 移到 Chebyshev 后再定界。八、十六次转回有理 $P$ 的谱代价各 $<.00443028,\ 3.759\,10^{-12}$ ppb。后者结合十六次圈下界给原生下界。

不可变程序见 [R2779](https://github.com/Rogerhu12/math-research-public/blob/904cef19f0cff9cdc591d076b6fd190b81ee5f15/.github/workflows/larger-6b811939-certify-whole-material-rings-and-every-time-of-full-cartesian-position-bridges.yml)、[R2787](https://github.com/Rogerhu12/math-research-public/blob/57307e23f8472b2c05a713727ef6bf44ab5c8aa0/.github/workflows/larger-6b811939-certify-original-b-on-its-whole-material-sphere-through-hard-time-interval-36.yml)、[R2835](https://github.com/Rogerhu12/math-research-public/blob/5a4b04d9d01666b8b9e075540d425485071d8094/.github/workflows/larger-6b811939-signed-zernike-and-native-bernstein-errors-of-the-true-hard-b-bridge.yml)。原报告 SHA256 依次为 run 48984121354 的腰圈及肩圈、48984766984 的分片 0 至 7、48995874588 的第 36 段。

```
47e2c1d9e79542466e7a315f6b4e534c349f21b721c5ddbbf4eda3c46b83d454
7f9a360b4d43c5b8d4fa2634f8c6d9e50128886eed408c70ba6b16a6591745a7
52aa21e3f3b87cf6fc9350eed0bb27e3c182336883e3ae12c4a1957e7bfb35d8
cb1fe7330fbe5a173af43f32f450d63e1320e94de436356f5c505585df62cf95
c4ca631b17106b73f481d16bd253802830739acbc35f6ecc2cc03e7308746eb2
ea74635c48ff64fd0a0f7a14b968583bd16926afd6b22e8404e6eab514b6b300
6ba7f56b082421dcbcd839b84bb2947c6e92cb1f4931fcba20371a524eb54a9c
e3c634d79dbec633bda0e5debb433f05eddb62c340ee6c14b4ad4030fe8fadcf
6183fbef34a549141219377bc85e0fb2de5d91d2afd7fdeb6d4fcb117c6e65f4
6ed898a4dae190a2403fc6c93b657534ac914a810132805a9c48f4f4903b1fba
860ecaae0d5404848b547012c5e1979896f697b15821e871b552b7e2c917eb04
```
