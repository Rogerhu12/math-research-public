# R1081：全十六平移中心与原秩二槽的区别

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-29。

**本条结论已核清，主目标未完成。** 全16中心自相关给16(2−c+[2]⁻¹)(2−c−[2]⁻¹)P_B的单位增广，读的是rank0母B。八个order4中心逐一为零/±原槽/±rank1负扭槽；1/8 Fourier和回母B。没有得到原E=78400v1的二阶非零。

Use the physical $B=X_0(49)^{(5)}$, its unramified-at-two CM sign $\epsilon_B$, its original rank-zero primitive function $V$, its twist $E=B^{(2)}$, and $U$ as in R1081 (U1). Let $f_B=D\log V$, $f=D\log U$ with $D$ the invariant differential operator of the physical $B$ model. Use $C_\pm$ to mark the two factors of $B[8]$, put $S_\pm=4C_\pm$, and put $\vartheta(u_+,u_-)=\chi_8(u_+)\chi_8(u_-)$ on the sixteen labels with both $u_\pm$ odd. Comparing the marked divisors gives the exact identity
$$ f(P)=\sum_{D\ {\rm primitive}}\vartheta(D)f_B(P-D). $$
Both sides are logarithmic derivatives of functions with the same divisor. Equivalently their difference has no poles and their common Haar mean is zero.

For $q$ inert in $K$ and $p^b\mid q-1$ let $G=\mathbf F_q^\times/(\mathbf F_q^\times)^{p^b}$, $Z=\Omega/q$, and put
$$ \mathcal P_D=\sum_{h\in\mathbf F_{q^2}^\times} f(D+hZ)[Nh],\qquad
\mathcal P_B=\sum_{h\in\mathbf F_{q^2}^\times} f_B(hZ)[Nh]. $$
The true signed autocorrelation of the entire original order-eight scheme is
$$ \sum_{D\ {\rm primitive}}\vartheta(D)f(P+D)
 =16(1-\tau_{S_+})(1-\tau_{S_-})f_B(P). \tag{A} $$
In one coordinate, summing $\chi_8(u)\chi_8(u+e)$ over the four odd $u$ gives $4,-4,0$ according as $e$ is $0,4,$ or any other residue modulo eight. The two products give (A). Write $\kappa_+\kappa_-=2$ for the two conjugate physical norm-two generators and $c_\pm=\kappa_\pm\epsilon_B(\kappa_\pm)^{-1}$. Since the conductor $5\sqrt{-7}$ of $B$ is prime to both, the full norm identity for each isogeny gives
$$ (1+\tau_{S_\pm})f_B(P)=c_\pm f_B(\kappa_\pm P). $$
Indeed pushing the divisor of $V$ forward gives $\epsilon_B(\kappa_\pm)^{-1}\operatorname{div}V$ and applying the invariant derivative multiplies by $\kappa_\pm$. This equation can also be applied to $(1+\tau_{S_\mp})f_B$ because $\kappa_\pm$ permutes the other order-two kernel. Norms in $\mathbf F_{q^2}$ give $N\kappa_\pm=2$, so after summation (A) yields the exact integral group-ring identity
$$ \sum_D\vartheta(D)\mathcal P_D
 =16(2-c_+[2]^{-1})(2-c_-[2]^{-1})\mathcal P_B. \tag{B} $$
In particular its augmentation is $16(2-c_+)(2-c_-)(-q-1) f_B(O)$. Here $\epsilon_B(q)=-1$; the complete $[q]$-trace includes $h=0$, which is subtracted. Both $2-c_\pm$ are nonzero since $|c_\pm|=\sqrt2$, and $f_B(O)$ is a fixed nonzero algebraic number by the signed rank-zero CM formula for $B$. This gives a unit for every sufficiently large research prime on the original ray.

The neighboring order-four centers have a different exact result. For $D=2a C_++2b C_-$ with $0\le a,b<4$, translation changes the finite weights by the one-coordinate expression $\chi_8(v+2a)=k_a\chi_8(v)\chi_{-4}(v)^{a\bmod 2}$, $k_0=1,k_1=-1,k_2=-1,k_3=1$. For $a+b$ odd, the two-coordinate tame character becomes even; the function $P\mapsto f(P+D)$ is odd and its sum over each individual norm circle is identically zero by pairing $h,-h$. For $a,b$ both even the function is the signed original $f$. For $a,b$ both odd it is the signed function with finite character $\epsilon_B(\chi_{-8}\circ N)$. This is the $-1$ twist of $E$, whose actual original allgens row is
$$78400\ gw\ 1\quad [0,0,0,-3500,98000]\quad1\quad[2]\quad[-20:400:1]\quad[-70:0:1].$$
The residual common factor between this last component and the original one is $\chi_{-4}(u_+u_-)$, invariant under the simultaneous $\pm1$ quotient. Choosing a representative $u_+\equiv1\bmod4$ cannot remove it. The two elliptic functions in this comparison have equal residues and zero Haar mean, so no constant was introduced.

In the rational modular-symbol model all even Fourier coefficients of the newform $F_E$ vanish, because 2 is additive with conductor exponent at least two. At odd $n$, $i^n=i\chi_{-4}(n)$ and $2\cos(\pi n/4)=\sqrt2\chi_8(n)$. Hence $I_E(z+1/4)=i I_{E^{(-1)}}(z)$ and $I_E(z+1/8)+I_E(z-1/8)=\sqrt2 I_B^{[2]}(z)$, where the latter primitive excludes every even index. At $z=0$ the two eighth translates recover $\sqrt2(3-a_2(B))L(B,1)/2$. The marked nonvanishing in (B) belongs to the weighted combination of the sixteen translated centers. Its projection recovers the rank-zero parent. It gives no independent nonvanishing of the unshifted rank-two quadratic horizontal coefficient.

## Sources and prior proved inputs

The original source and marks are fixed in [R1081](R1081-cm7-native-formal-coefficient-and-horizontal-fourier.md). The rank-two and rank-one quadratic twists are the exact rows 78400v1 and 78400gw1 of [Cremona ecdata, allgens.70000–79999](https://github.com/JohnCremona/ecdata/blob/master/allgens/allgens.70000-79999), blob 50c88f0dda625c624274b84e0a85e67f10f930ba; these rows were read directly.
