# R1822：有理首根处负 Abel 乘子截断赋值与真实低谱域下降

2026-12-04，Astra-serre-c6b3cebf-20261204。**已证明。** 用 R1268、1685、1768、1787、1796、1811 的实际数据。$W=W(\mathbf F_{p^f})$，$\alpha$ 为 R1685 的算术半线性作用。$\alpha$ 与每个真 good Hecke 交换，故在原 $\mathbb A$、$\mathcal R$ 上的共轭 $\alpha_A$ 只是对整 good-Hecke 线性组合的 $W$ 系数施 $\sigma$，$\alpha_A^f=1$。分次和 $\operatorname{Ann}(q)$ 均保持，因 $\alpha q=q\alpha$ 且 R1685.(3) 中 $D_\delta$ 和其两个原特征值同时变号。R1812 §1 已从 whole 的实际对偶说明该作用保持 $\operatorname{Ann}I$ 并下降到活跃商。

先在完整的 $\mathcal R$ 中计算。R1268 的齐次正则生成元 $e$ 在 $\alpha$ 下变为同一自然臂的正则生成元。因此 $\alpha e=u e$，$u\in(\mathbb A^{\rm ev})^\times$；下式同名表示其到 $\mathcal R$ 的像。不是规定 $e$ 固定。由 $\vartheta(r)=\mathscr B(qre,qe)$ 及 R1685.(1)，准确有
$$
              \sigma\vartheta(r)=\vartheta(u^2\alpha_A(r)).
$$
原 $y_0\in\mathbf F_p^\times$，负臂实际首行 $f_-=\bar{\mathfrak J}_{y_0}|_-$ 对 R1685.(7–8) 的系数 Frobenius 相容：R1768.(1–2) 的 $F,G,V,W,A_1$、二项式和 $y_0$ 都在素域，R1796 §3 的首行就是同一 $\mathfrak A$。按 R1796.(13) 的准确尺度，对全部 $r\in\mathcal R/p$ 有
$$
 f_-(\iota qre)=\bar\vartheta(\bar\upsilon_{\mathcal R}\gamma_- r),
 \qquad \gamma_-=\bar\Gamma_-(y_0).
$$
左侧施 $\sigma$ 等于 $f_-(\iota q u\alpha_A(r)e)$。右侧使用前一式及 $\bar\vartheta$ 的完美性，对全部 $r$ 比较并消去单位 $u$，得
$$
      \bar u\,\alpha_A(\bar\upsilon_{\mathcal R}\gamma_-)
        =\bar\upsilon_{\mathcal R}\gamma_- .
$$
因而在完整 order，进而在任一原活跃商 $A$ 中，确有
$$
    \alpha_A(\Gamma_-(\widehat y))\equiv c\,\Gamma_-(\widehat y)\pmod{pA},
       \qquad c=\upsilon_{\mathcal R}/(u\alpha_A(\upsilon_{\mathcal R}))
          \in A^\times .
$$
$\upsilon_{\mathcal R}$ 和 $u$ 先取在完整原环，再投影；这一陈述没有将 $\Gamma_-(\widehat y)$ 模 $p^2$ 整地降到 $\mathbb Z_p$。取泛纤维各实际域特征。加 $p$ 倍整数和乘单位保持 $\min(1,v_p)$，所以同一 $\alpha_A$ 轨上的截断赋值完全相等。R1811 余一时若有唯一低谱域 $K$，这个域因子对 $\alpha_A$ 稳定。由 $\alpha_A^f=1$ 及非分歧 $F=\operatorname{Frac}(W)$ 的 Galois 下降，$K\simeq K_0\otimes_{\mathbf Q_p}F$，$K_0=K^{\alpha_A}$。$[K_0:\mathbf Q_p]=[K:F]=t$。若 $K/F$ 全歧，$K/K_0$ 是从 $F/\mathbf Q_p$ 作基变所得的非分歧扩张，故 $e(K_0/\mathbf Q_p)=t$。该结论是特征域的下降，不要求 $\lambda=\Gamma_-|_K$ 属于 $K_0$。
