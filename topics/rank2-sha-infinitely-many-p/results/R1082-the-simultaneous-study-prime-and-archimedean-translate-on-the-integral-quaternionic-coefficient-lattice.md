# The simultaneous study-prime and archimedean translate on the integral quaternionic coefficient lattice

**已证明。** 在两条真实研究素数射线上，同一 norm-$p$ 有理四元数的 $p+1$ 个顶点和全部无穷处权可在一个整系数格中比较。约化后各单项都是同一顶点数组的有限傅里叶系数。与原 Gaussian $q$ 展开同余的各个配对权只读取其中一个系数。全角、全权合成另有精确的 $p^m$ 矩阵消去。这里 $m$ 是无穷处对称幂次数。所得公式保留全部公共尺度，分别适用于两个 $7$ 处标记。

Use either of the actual transports in [the principal study ray](R1082-a-study-prime-principal-generator-realizes-the-complete-marked-cubic-by-a-global-translate-with-only-tame-study-angles.md) and [the ray with the Gaussian right divisor](R1082-a-gaussian-prime-above-five-removes-the-extra-local-angle-from-the-negative-genus-study-ray.md). Let $B=(-1,-7)$, $I=\mathbf Q(i)$, and write $g$ for that rational quaternion of norm $p$. Fix either of the finite data at $7$, all the prescribed tame components, and one algebraic definite automorphic form of weight $\operatorname{Sym}^m$. In the Gaussian application $m=\kappa-1$. All statements also hold separately for the dual coefficient representation in its own basis and normalization. No integral normalization is silently identified between different eigenforms.

Choose one algebraic splitting of $B$ in the model of the two transport papers. Use it at infinity and at the chosen $p$-adic embedding. Enlarge the $p$-adic valuation ring $\mathcal O$ to contain its necessary units, the two embeddings of the unramified $I_p$, and the values of the finite characters in use. The two Gaussian eigenvectors $e_1,e_2$ are an integral basis at every sufficiently large $p$, since the change to this basis splits the prime-to-$p$ quadratic étale algebra. The matrix $G$ of $g_p$ is integral with determinant $p$. Both its columns are nonzero after reduction: in the principal case the Gaussian diagonal and off-diagonal coefficients are units by the norm formulas for $28i+(3+4i)j$, and in the other case the right Gaussian divisor at $5$ just rescales these two columns by $p$-units. Over the residue field $k$ there is consequently a $\lambda\in k^\times$ with
$$
 \overline G e_2=\lambda\overline G e_1.
$$
The kernel of $\overline G$ is defined over $\mathbf F_p$ in the underlying rational two-dimensional model. It is neither of the Gaussian eigenlines over $\mathbf F_{p^2}$.

### Algebraic coefficient normalization

In the function convention write $F(y)(P)$ for the value at a finite marking $y$ and a polynomial $P\in\operatorname{Sym}^m$. Strip the common determinant normalization at infinity, and use $F(\delta y)(P)=F(y)(\delta^{-1}P)$ for rational left translation. Define
$$
 \mathcal A(y)(P)=F(y)(\operatorname{Sym}^m(y_p)P).
$$
Thus $\mathcal A$ has rational left invariance in these coordinates. An original local spherical right action $y\mapsto yk$ gives $\mathcal A(yk)(P)=\mathcal A(y)(\operatorname{Sym}^m(k)P)$ when the rest of the marking is fixed. Any central norm character stripped in making this convention can be restored as the same prescribed scalar of each fixed-norm calculation.

Keep the fixed components away from $p$ in $y$. Write $T=\mathbf F_{p^2}^{\times}/\mathbf F_p^\times$ and take Teichmüller representatives $t$. With $y_t$ given at $p$ by $tG^{-1}$, choose a single scalar such that every $\mathcal A(y_t)$ maps the integral symmetric power to $\mathcal O$. This exists from the finite list of integral basis vectors and finitely many arguments, even without a global primitive normalization. One can also work inside the customary definite integral algebraic forms lattice after one common scaling. The chosen scalar is kept in both sides of each formula. In particular this operation gives no lower bound for its value as $\ell$ or the form varies.

Write $t,\bar t$ for the two Gaussian eigenvalues of this Teichmüller representative, use $P_e=e_1^{m-e}e_2^e$, and use the coefficient $\alpha(t)^{-1}$ for the projector onto $\alpha$. Then exactly
$$
 F(y_t)(P_e)=(t^{-m})(t/\bar t)^e
     \mathcal A(y_t)(\operatorname{Sym}^m(G)P_e).
$$
Set $B_t=\overline{t^{-m}\mathcal A(y_t)((G e_1)^m)}$. Taking another representative differing by a central Teichmüller unit does not change this expression, by the transformation of $\mathcal A$. Consequently the genuine normalized $\alpha,e$ coordinate has reduction
$$
 \frac{\lambda^e}{p+1}\sum_{t\in T}
       \overline{\alpha(t)}^{-1}(t/\bar t)^e B_t.                    \tag{1}
$$
Here the signed $7$ marking, all automorphic data, and the same $B_t$ are held fixed as $e,\alpha$ vary. This follows by reducing the symmetric power of the rank-one matrix on each monomial; it uses no semisimplicity of an automorphic Hecke algebra. The finite Fourier decomposition uses only the unit $p+1$.

For the Gaussian form of exponent $m-2e\ge1$ with a factor $N^e$, the uncorrected ideal coefficient relative to exponent $m$ is $(\bar\psi/\psi)^e$. The correcting finite character on ideals prime to $p$ is the Teichmüller lift of $(\psi/\bar\psi)^e$ modulo $p$. With the usual convention that the product of the finite idelic character on a principal element is trivial, its tame local component at $p$ on units is $(\bar t/t)^e$. If the local toric integral tests a vector against this character, it uses its inverse isotypic vector, hence $\alpha_e=\alpha_0(t/\bar t)^e$, allowing an unchanged initial tame twist $\alpha_0$. Formula (1) on these pairs is just $\lambda^e$ times the $\alpha_0$ Fourier coefficient of $B_t$. Reversing both the test convention and all character labels gives the identical conclusion. A lower angular type with this genuine coefficient congruence supplies a new value of $e$ and the same Fourier mode. Nonmatching modes have the other weights in (1). The formula imposes no vanishing on them. The coefficientwise $p$-adic error after the tame correction is controlled by the principal-unit factor $(\bar\psi/\psi)^e/[(\bar\psi/\psi)^e]$, which is $1\bmod p^{1+v_p(e)}$ on $p$-units for $e>0$. A modulo-$p$ argument alone does not identify the higher-precision coordinates.

### Reassembling the original archimedean vector

Use the determinant-normalized real matrix of $g^{-1}$ on $e_1$, namely $p^{-1/2}\operatorname{adj}(G)e_1$ transported by the chosen common algebraic splitting. Before the unit-order torus average, its full binomial expansion at $y_t$ has the exact value
$$
 p^{-m/2}\mathcal A(y_t)\left(
     \left(G\,t^{-1}\operatorname{adj}(G)e_1\right)^m\right).       \tag{2}
$$
Here $t^{-1}$ in the matrix product denotes the entire diagonal Gaussian matrix and the outer power is taken in the symmetric algebra. For $t=1$ the inside matrix is $p\,\mathrm{Id}$, and the expression is $p^{m/2}\mathcal A(y_1)(P_0)$. This is also the value obtained from the sum over all $\alpha$ of the $\alpha$-projections, since $\sum_\alpha \alpha(t)^{-1}/(p+1)$ selects the identity in $T$; choose its representative to be $1$. In particular the integral numerator of (2) on the full translate has a literal factor $p^m$ before the displayed normalization. The intervening individual archimedean coefficients include their true binomial factors, including any divisible by $p$.

For $t\ne1$ in $T$, the matrix $G t^{-1}\operatorname{adj}(G)$ has rank one modulo $p$. Indeed $\operatorname{im}(\overline{\operatorname{adj}(G)})=\ker(\overline G)$ is a rational line, and a noncentral element of the nonsplit finite torus fixes no rational line. This is a statement on the actual matrices; the subsequent automorphic evaluations may still vanish. Formula (2) compares the two support patterns with their exact factors and does not infer any valuation of a particular global toric period. In particular one cannot cancel the common normalization and extrapolate from only the linked entries of (1) to the original double sum.