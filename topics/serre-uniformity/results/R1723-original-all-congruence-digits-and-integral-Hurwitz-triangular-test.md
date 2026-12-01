# R1723　原权二同余长度的全部整数位及裸 Hurwitz 系数的有限三角判定

2026-12-01。保 R1698、R1708、R1713、R1714、R1720 的同一固定例外集及原 $p\equiv11\bmod12$。写 $e=p^2-1,\ d=p-1,\ j_*=d^2$，$E:y^2=x^3+1$、物理微分 $dx/(2y)$，$\wp$ 用其对数坐标 $z$。令 $U^e=p$、$P=\phi(U)$ 为原严格整 Lubin–Tate 坐标的 $p$ 挠点，$x(\phi(Z))=\sum_{j\ge-2}c_j Z^j$ 为整 Laurent 级数。R1708 的实际 $S_p=\sum_{b\ge0}c_{j_*+be}p^b$ 是非零 $p$ 进整数；R1714 给原权二 good-Hecke 同余长度 $t=v_p(\eta)=v_p(S_p)$。下证这个完整长度有只用固定 $\wp$ 的有理系数的有限判定，第二位在原浅支简化为单个槽。

## 原 CM 对数及有限系数恒等

再次固定 R1698.(2) 的 $f(Z)=\pi Z+Z^{p^2},\,\pi=-p$。规范对数满足 $L(f)=\pi L$、$L'(0)=1$，且 Teich 作用线性；在特征零形式展开写
$$
 L(Z)=Z\,l(Z^e/p),\qquad
 l(T)=(1-T)l\!\left(p^eT(1-T)^e\right),\qquad l(0)=1.            \tag{8}
$$
对 $T^n$ 比系数，未知 $l_n$ 的右端倍数为 $p^{en}$，故逐阶消去 $1-p^{en}$ 证明 $l\in\mathbf Z_p[[T]]$；(8) 还给 $l(T)\equiv1-T\bmod p^e$。以下只在特征零作**形式系数**比较；没有在非零挠点代入解析对数再读 $\wp(0)$。

置 $G_i=[z^{j_*+ie}]\wp(z),\ A_i=p^iG_i$，$i\ge0$。由 $x(\phi(Z))=\wp(L(Z))$，且 $j_*-e<-2$，有逐个有限系数恒等
$$
 p^b c_{j_*+be}
   =\sum_{i=0}^b A_i[T^{b-i}]l(T)^{j_*+ie},\qquad b\ge0.        \tag{9}
$$
对角系数一、所有其它乘子 $p$ 整，故逐阶先得 $A_i$ 在原未分歧整数环中。固定有理短式的每个 $G_i\in\mathbf Q$，与 $\mathbf Q_p$ 相交即得 $A_i\in\mathbf Z_p$，包括原 $G_i$ 自身可有分母的情形。对 $1\le N\le e$，R1708.(10) 仅截取 $b<N$；余项整除 $p^N$。用 (8) 与有限二项交错前缀和，得到
$$
 S_p\equiv\sum_{i=0}^{N-1}(-1)^{N-1-i}
     \binom{j_*+ie-1}{N-1-i}\,p^i G_i \pmod {p^N}.             \tag{10}
$$
约定 $t=v_p(S_p)=v_p(\eta)$ 为 R1714 的真实同余长。R1720 已给 $t\le(1/8+o(1))p$，所以对所有充分大的 $p$，$1\le t+1\le e$；依次用 (10)，最小非零剩余出现于 $N=t+1$，读到的是完整 $t$。两个最低测试具体为 $S_p\equiv G_0\bmod p$、$S_p\equiv(1-j_*)G_0+pG_1\bmod p^2$。因此在 $t\ge1$ 的分支，$G_0\in p\mathbf Z_p$ 且 $pG_1\in p\mathbf Z_p$，所以 $G_1$ 本身整。又 $1-j_*=2p-p^2$，从而
$$
 \frac{S_p}{p}\equiv G_1=[z^{\,2p(p-1)}]\wp(z)\pmod p
       \quad\text{当 }t\ge1 .                                    \tag{11}
$$

这给出 $t\ge2$ 的严格检验：先检验 $G_0$ 模 $p$ 为零，再在该分支检验此时已 $p$ 整的 $G_1$ 模 $p$ 为零。更深时 (10) 的所有二项系数、$G_i$ 的可能分母及低槽进位必须保留。R1721 的原靶三挠有理留数亦给同一 $G_0\bmod p$，没有把 $G_1$ 当作新的必然非零值。R1699/1701 的实际 $\mathfrak L_{\hat y}$ 仍须在整个饱和输入合计后除 $p$、取野层范数及指定的深坐标。

