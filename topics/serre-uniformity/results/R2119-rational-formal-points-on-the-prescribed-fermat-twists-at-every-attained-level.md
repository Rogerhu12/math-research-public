# R2119：每个已达整层上预定 Fermat 扭曲的有理非挠点与独立秩下界

**覆盖校准（旧界，不计新增大素数消费者）：** 本文限定的实际二分域 $F=\mathbf Q(\sqrt[3]p)$，对全部原 Cartan 商及全部有理分母，已由 R2087、R1318、R1947/R2065 给绝对异常素数上界。本文必要条件仍成立，但这整个分支不是待关闭的无界 $p$ 余支；[完整前提核对及接续纠正](../notes/2026-12-09-the-prime-only-pure-cubic-field-is-an-already-bounded-branch.md)。

**状态：已证明的必要条件；未给变化 Jacobian 的一致秩上界。** 会话 Astra-serre-272e3495-20261206。原 $E/\mathbf Q$ 无 CM、$p>37$ 异常，实际二分三次域是 $F=\mathbf Q(\theta)$、$\theta^3=p$，在 $p^a$ 上已达非裂正规化子整层；本条假设 $J=j(E)\notin\mathbf Z$。实际 Cartan 商不预设为 Eisenstein 域。以下只使用[已证明的纯三次单位条件](R2119-a-dyadic-unit-test-in-the-true-pure-cubic-two-division-field.md)，先重列其输入以固定全部对象。

令 $n=p^a$，$L=F(\zeta_3)$，$h=h_F$。原条件已给 $p\equiv2\bmod3$、$p\nmid h$，并给实际 $s\in\mathbf Q^\times$ 和范数一、迹三的标记单位
$$
 w=\frac{(1+s\theta)^3}{1+ps^3},\qquad
 J=\frac{6912ps^3}{(1+ps^3)^2}.                                      \tag{A}
$$
$2$ 在 $F$ 的分解型为 $(1,2)$，相应素理想记为 $\mathfrak d_1,\mathfrak d_2$，置 $\mathfrak c_2=\mathfrak d_1^2/\mathfrak d_2$。预先固定范数一的基本单位 $\epsilon$ 及 $(\kappa)=\mathfrak c_2^h$、$N\kappa=1$。实际点满足
$$
             w^h=\kappa^\nu\epsilon^m\beta^n,\qquad
             N\beta=1,\qquad 0\le\nu\le4.                            \tag{B}
$$
这里 $\nu$ 是实际二进制相位。取 $\Lambda=\mathbf Z_p\theta+\mathbf Z_p\theta^2$，$U=\log\epsilon\ne0$、$V=\log\kappa$，$\delta=\max\{d:U\in p^d\Lambda\}$。原自己的 $p$ 进深度给 $mU+\nu V\in n\Lambda$。所有这些单位、格及相位方程在选择实际 $E$ 之前由 $p,a$ 确定；只需把有限个可能的 $\nu,m\bmod n$ 全部保留。

## Rational points of infinite order on the prescribed twists of the Fermat Jacobian

Use the original input and the notation (A), (B) above. For each of the five possible values of $\nu$, solve the finite equation in the rank-two lattice of the theorem

$$
                  m U=-\nu V\pmod {n\Lambda},\qquad m\bmod n.       \tag{11}

$$
The solution set is empty or has cardinality $p^{\min(a,\delta)}$, since $U\bmod n$ has order $p^{\max(0,a-\delta)}$. In particular, if $\delta=0$ there are at most five curves in the following construction, including all nonzero dyadic phases. A change of the generator $\kappa$ by $\epsilon^c$ just relabels $m$. For each surviving $m$, choose $e\in\mathbf Z$ with $3he\equiv1\bmod n$, and set

$$
           D=(\kappa^\nu\epsilon^m)^e,\qquad
           C_D:\quad \operatorname{Tr}_{F/\mathbf Q}(\theta D Z^n)=0
                      \quad\hbox{in }\mathbf P(F)\simeq\mathbf P^2_{\mathbf Q}.
                                                                    \tag{12}

$$
Here $Z=Z_0+Z_1\theta+Z_2\theta^2$. This $D$ is an element of $F^\times$; it is a unit outside 2. Up to rational isomorphism of the displayed plane curve it suffices to know $D$ modulo $\mathbf Q^\times F^{\times n}$: multiplying by a rational number changes the equation by a constant and multiplying by $b^n$ amounts to the rational invertible linear substitution $Z\mapsto bZ$. In particular residue choices of $m,e$ do not matter.

For the actual $m$ in (B) there exist $Z\in F^\times,\ r\in\mathbf Q^\times$ such that

$$
                            1+s\theta=rD Z^n.                        \tag{13}

$$
Indeed in $F^\times/(\mathbf Q^\times F^{\times n})$ equation (A) gives $[w]=[1+s\theta]^3$, and (B) gives $[w]^h=[\kappa^\nu\epsilon^m]$. Inverting $3h$ gives (13). As $\operatorname{Tr}\theta=\operatorname{Tr}\theta^2=0$, the point $P=[Z]$ lies on (12). With $\mathcal H$ the rational hyperplane class of this embedding,

$$
                    R=n[P]-\mathcal H\in\operatorname{Jac}(C_D)(\mathbf Q)
                                                                    \tag{14}

$$
has infinite order and reduces to zero at every true pole of $J$. Moreover,

$$
 \operatorname{rank}\operatorname{Jac}(C_D)(\mathbf Q)\ \ge\
             \sum_{j=1}^a \frac{(p-2)p^{j-1}+3}{6}.                  \tag{15}

$$
There are this many independent projections of (14), all rational after integral multiplication. The fields and the finite list of curves are specified before the choice of the original $E$. The result includes twists for which $w$ is not known to be a global $p$-th power. It is a necessary Mordell–Weil condition. No dimension bound for the Mordell–Weil group as $p$ varies is assumed.

### Splitting and the true pole

Use the embeddings of $F$ into $L$, with $\theta_i,D_i,Z_i$ their images. The last notation also gives the three linear forms in the rational plane coordinates. They are independent by the Vandermonde determinant, and the curve is the smooth diagonal Fermat curve

$$
                    A_1 Z_1^n+A_2 Z_2^n+A_3 Z_3^n=0,\qquad
                                A_i=\theta_iD_i
                                                                    \tag{16}

$$
over $L$. A true pole $q$ satisfies $q\ne2,3,p$: the first two are excluded by $p\mid q^2-1$, and $v_pJ>0$. The field $L$ is unramified at $q$ (its generators have discriminants supported on $3p$). The matrix of the three forms has a unit determinant at $q$, and all $A_i$ are units. Thus the indicated plane model has good reduction over $\mathbf Q_q$ and its Jacobian has good reduction there. At a fixed place $v\mid q$ one has $v_qs=0$, $v_q(1+p s^3)>0$, and precisely one of $1+s\theta_i$ has positive valuation: the three $\theta_i$ are distinct and nonzero in the residue field. By (13), after integral projective normalization, just that $Z_i$ reduces to zero. The reduction of $P$ is a coordinate flex of (16). The tangent line at any such flex cuts out exactly $n$ times that point, as is seen by fixing the ratio of the other two coordinates in (16). Thus (14) reduces to zero. Over characteristic zero none of the $Z_i$ vanish. The Hessian determinant in the diagonal coordinates is a nonzero scalar times $(Z_1Z_2Z_3)^{n-2}$. Hence $P$ is not a flex. In particular $n[P]$ cannot be linearly equivalent to $\mathcal H$: all sections of this complete linear system are plane linear forms, by the restriction exact sequence on $\mathbf P^2$. Consequently $R\ne0$; the formal subgroup at $q$ over the unramified completion is torsion-free. For instance the formal logarithm is an isomorphism on the maximal ideal when its absolute valuation is $1>1/(q-1)$. This already proves the infinite order in (14).

### The fixed quotients and their primitive components

Over $L(\mu_n)$ the projective diagonal automorphisms form
$G_n=\mu_n^3/\mu_n^{\rm diag}$. Although $C_D$ is a twist, its rational-plane description shows the exact Galois action on this group. On the three specified linear forms Galois permutes the embeddings of $F$, and on the diagonal multipliers it acts by the cyclotomic character. Equivalently, after an additional scaling by roots of the $A_i$ to obtain the bare Fermat equation, the descent matrices acquire diagonal multipliers; conjugating a diagonal automorphism cancels these. There is no additional action of a Kummer character on its subgroup idempotents.

At the chosen true pole order the three embeddings so that $Z_1$ vanishes after reduction. For $M=p^j$, $1\le j\le a$, and $k\bmod M$ such that $k,1+k$ are units modulo $p$, use the representative $1\le k\le M-2$. The following quotient map is defined over $L$:

$$
 x=-\frac{A_1}{A_3}(Z_1/Z_3)^n,\qquad
 y=(Z_1/Z_3)^{n/M}(Z_2/Z_3)^{kn/M},\qquad
 y^M=c x(1-x)^k,\qquad
 c=(-A_3/A_1)(-A_3/A_2)^k .                                      \tag{17}

$$
The equality uses $1-x=-(A_2/A_3)(Z_2/Z_3)^n$. The cyclic cover on the right is its normal smooth projective model $B_{M,k}$. The three branch points are fully ramified because $1,k,1+k$ are all prime to $p$. Riemann–Hurwitz gives genus $(M-1)/2$. Over $L(\mu_n)$, the kernel of the deck action on $x,y$ is $H=\ker(\chi)$, with primitive character of order $M$ represented by the row $(1,k,-1-k)\bmod M$. The fixed field of $H$ is exactly $L(\mu_n)(x,y)$: $x$ is the quotient function for all of $G_n$, and $y$ has an orbit of size $M$. Write the quotient morphism as $f$.

The unique point $O$ above $x=0$ is defined over $L$. The hyperplane $Z_1=0$ cuts out $n$ geometric points, each of multiplicity one, and all have image $O$. Therefore

$$
                     f_*R=n([f(P)]-[O]).

$$
At every $v$ under consideration $c$ is a unit, the cover has good reduction, and $f(P)$ reduces to $O$. One can see good reduction either directly from the three disjoint branch sections and the cyclic Kummer equations at $0,1,\infty$, or from the smooth quotient of (16) over the maximal unramified extension by the tame diagonal subgroup $H$. In the latter argument the local stabilizers act faithfully on a residue parameter and can be linearized by averaging, since their orders are units, so the quotient has a smooth local parameter. The value of $x$ at $P$ has positive valuation, proving the stated reduction at the unique point above zero.

Let $v_0\in G_n/H$ have order $p$. It acts by multiplication on $y$, fixes $O$, and does not fix $f(P)$ in characteristic zero. Both $f(P)$ and $v_0 f(P)$ reduce to $O$ after adjoining $\mu_n$, which is unramified at $q$. The divisor $[f(P)]-[v_0f(P)]$ is nonzero in the Jacobian, since the two points differ and $B_{M,k}$ has positive genus. It lies in the torsion-free formal subgroup. Thus

$$
                         (1-v_0) f_*R
                    =n([f(P)]-[v_0f(P)])\quad\hbox{has infinite order}.
                                                                    \tag{18}

$$
In particular this class has a component of exact order $M$ for the character action, in the sense that it lies in the new part for the last subgroup of order $p$. This is not an inference from a lower-conductor projection.

To give integral independent rational elements, take the normalized averages $e_H=|H|^{-1}\sum_{h\in H}h\in\mathbf Q[G_n]$. If $H^+$ is the preimage in $G_n$ of its order-$p$ subgroup modulo $H$, put $e_H^{\rm new}=e_H-e_{H^+}$. Over $\mathbf C$ this idempotent has precisely the characters whose kernel is $H$, since $G_n/H$ is cyclic. Consequently distinct such idempotents, including those with different $j$, are orthogonal. On the Jacobian $f^* f_*=|H|e_H$, and $f^*$ has finite kernel on $\operatorname{Jac}(B_{M,k})$ by $f_* f^*=[\deg f]$. Equation (18) gives $e_H^{\rm new}R\ne0$ in the Mordell–Weil group tensored with $\mathbf Q$.

At fixed $M$ there are $(p-2)p^{j-1}$ slopes. Their set is preserved by permuting the three coordinates of the row and scaling it by a unit to restore the first coordinate to 1. Galois acts through the full permutation group $S_3$ of the three embeddings on these kernels; the cyclotomic scaling fixes each kernel. Every transposition has exactly one fixed slope modulo $M$: for a transposition swapping the first two coordinates, the fixed projective slope satisfies $k^2=1$, and $k=-1$ is inadmissible. All three transpositions have the same count. A three-cycle would require a nontrivial cubic root of unity modulo $p$, equivalently a root of $X^2+X+1$, impossible for the necessary $p\equiv2\bmod3$. Burnside's lemma gives the summand in (15). For each orbit take the sum of $e_H^{\rm new}$ over its kernels. It is fixed by the full rational Galois action just described, hence belongs to $\operatorname{End}_{\mathbf Q}^{0}\operatorname{Jac}(C_D)$. Its value on $R$ is nonzero by orthogonality and (18). Different orbits and levels give independent points over $\mathbf Q$ after clearing the common $p$-power denominators. Each resulting class reduces to zero at every true pole, since $R$ does and the diagonal automorphisms act on the good models over unramified completions. This proves (15).

In the untwisted Legendre-power case, [R1375](R1375-original-nonhyperelliptic-Fermat-six-point-traces.md) already proves rational nonhyperelliptic traces on the **bare** Fermat Jacobian from the six actual conjugate points; that conclusion is retained. The present rational curve $C_D$ has its specified descent and may be a nontrivial rational twist even when $\nu=0$. The construction above includes the surviving nonzero dyadic phases, every exact $p$-power character level up to the attained layer, and the simultaneous formal reduction of its actual rational classes at every original pole. The unit-line comparison in R1287 concerns only its five fixed CM fields and $p\equiv1\bmod3$; it supplies no extra hypothesis in the present moving pure-cubic branch. No uniform upper bound on the ranks of these varying Jacobians, and no vanishing of a particular factor, has been proved here.
