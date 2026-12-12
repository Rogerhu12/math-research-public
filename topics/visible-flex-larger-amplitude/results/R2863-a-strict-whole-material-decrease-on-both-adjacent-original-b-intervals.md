# R2863. 原 B 两相邻时段的整球真实误差与七场严格下降

固定 R2787 初面、$g_B$ 与材料坐标。令 $E$ 为 $10^9\sup_{t,p,\,g_B(v,v)=1}|\,|dY_tv|^2-1|$。在 $[5/8,31/48]$、$[31/48,2/3]$（原档端点）各用局部 $u\in[0,1]$。$P$ 是 R2151 有理本体，$A_i=Y_i-P(t_i)$ 是原 434 档真端姿差。以九点 Lobatto 算子 $I_8$ 和 R2731 两段控制 $C$，旧路为 $I_8P+(1-u)A_i+uA_{i+1}+I_8C$。第36段加 $10^{-9}\sum_{h,j=1}^7 l_h(u)T_{hj}\mathcal B Z_j$，$l_h$ 为内部基数函数，$\mathcal B$ 为原 $(434,284,83)$ 全球位置样条，$(T,Z)$ 取 R2807 末态。第37段沿用旧路。两段在同一实际 $Y_{31/48}$ 相接，整条路径在空间 $C^2$ 拓扑中时间连续。

|整段全材料、全方向（ppb）|第36段|第37段|
|---|---:|---:|
|旧四次实物下界|59.2772|28.97178|
|八次实物上界|.73135|.338249|
|恢复同一有理 $P$ 后的上界|.735781|.344099|

R2787 旧第36段八次峰 $>.7815204$；恢复 $P$ 后旧峰 $>.78152009$。故在**整个** $[5/8,2/3]$、同初面同端姿上，新八次路径的真实上确界至少下降 .050170 ppb，恢复有理本体后至少下降 .045739 ppb。第37段的 $>.3074258$ 下界已在左端 $x=\operatorname{float}(1.9660873090711375)-2^{-40}$ 真肩圈取到，故两种本体同样有此下界。R2867 在第36段继续三轮得到独立两网 $.552169/.552558$；表中严格上界对应 R2807。

证明。取 $u=(1-\cos\theta)/2$，逐段在 $\theta=k\pi/64$ 的 65 个节点，以 640 位 Arb 构造初面及真位置的三项 Gram，逐个 $1234$ 肩、$802$ 帽径胞证 $g_B\pm M(g_Y-g_B)\succ0$。方法含极点缩放、全角全径插值误差和 $2\cdot10^{-5}$ 舍入余量。两段的 $\min M/10^9$ 分别为 1.48 与 3.20；扣完余量后肩、帽的最小正界分别大于 $(9.74\,10^{-7},.61817)$ 与 $(7.49\,10^{-7},.6158)$。任意固定单位材料向量的误差是度数至多 16 的偶三角多项式。强 Bernstein 不等式 $|p'|^2\le16^2(\|p\|_\infty^2-p^2)$ 和距离峰最近节点 $\le\pi/128$ 给出连续时间界 $10^9\sec(\pi/8)/\min M$。见 J. G. van der Corput、G. Schaake《[Ungleichungen für Polynome und trigonometrische Polynome](https://www.numdam.org/item/CM_1935__2__321_0/)》（1935，定理 8）。R2835 的有号一喷尾在两段代回 $P$ 的谱代价分别 $<.00443028,.005849435$，所用切向长度上界由表中八次界满足。

程序按不可变提交的唯一工作流复算：[R2807](https://github.com/Rogerhu12/math-research-public/commit/e6553c25a2d50dcb852f2880cf9885570a208b93) run 48988929496 实物 NPZ `c219a537baeed3a45236774f785b4ee85ee246c9f20c861aa9b4e13d0f7b96e0`；[R2863](https://github.com/Rogerhu12/math-research-public/commit/9e83f0ef19065d8d3e0faac3be1d55b0ae1bd0cb) run 48999728526 与 [R2907](https://github.com/Rogerhu12/math-research-public/commit/0653668b6fabf083b7fbaf4108f458b6ef4672b8) run 49008360322。依序八片、四片原 JSON SHA256：

```
b0c449f6e02f9f60967a46cc5d3fe8dec10a152a121329aa91046e45a7c56161
74e1fdbdddc500847b5fef95fb118a9336b415323facb40d1e9aa940d8516aba
65c9506f03748bd7b192913f380c1d708541505e7c205fe0d6627fdc6727a20a
3a0e75ec41950e018f0b30421c460b67dbf89e2ae23fcab5af592b4cb1386d3a
d8f5d5ec39b951fb22f168d5d6c33ea2816329d837dd0bb96a1e2b87d5cb878b
201e5b39351d222d0d7c505226154e6db15f77aeea10dc9277921d49fe03402e
8e5bf720b38cb64de07689d982db9d919e75ef2282d56c41543b5643f832f57e
9bbe88ef6bed101dc555b6b385b90df5d336a0371e1f61eb0bfba11fd200ff64
13dad3e6163bd3423f0f0b01d4a293d7dc8fd27ec0e44ebea8b1d2aa3226245d
aa0936a986008e97f650d6abb60887f7ef7e87db7bc026bd0ab45eac5b4e7938
13d27b7fd79bbf8e8e38914ed8deb2d9d138c18615967a18530afc7afa3451c1
bce739297ef0709789f92beaf1bf6a934694e7673f875487a58a589112b36eb8
```

[R2779](https://github.com/Rogerhu12/math-research-public/commit/904cef19f0cff9cdc591d076b6fd190b81ee5f15) run 48984121354 第37段腰、肩报告 `56f6eb95f5772a35efb7619445baac08b2e04d690f6aadfec139baf67989f7ac`、`24d10a45097ed993a7892d6736db8604a3317685b321db70abfd5d83561909a2`；[R2835](https://github.com/Rogerhu12/math-research-public/commit/5a4b04d9d01666b8b9e075540d425485071d8094) run 48995874588 第37段 `f25582fe7575a0910f11cacae82bd57ec58412f20c3ab3610e4955ceff492b0f`；[R2867](https://github.com/Rogerhu12/math-research-public/commit/4e3ceeca1695efb2bfa24192603d995bdc23a152) run 48999994165 分片 0，NPZ `fc77023afc0c2f606f56b76ea752788ff03669b931c2ebe811a3dd997d9e9993`、报告 `8e63d0ef2256cec9dc0bdee7a221d8c2298b4a0164e1c92802285b6147bd2929`。
