# A study-prime principal generator realizes the complete marked cubic by a global translate with only tame study angles

**已证明。** 可以先取正密度的研究素数 $p$，再在每一预定深度选 regular 环类素数 $\ell$，使完整标记除子的三次单位坐标使用同一个范数为 $p$ 的有理四元数。对两个 $7$ 标记的真实自守值，$\ell$ 处该平移等于 $2,p,\infty$ 三处的一次同步平移。$2$ 处恰换到共轭的环面特征线，$p$ 处只出现 $p+1$ 个温和角，$\infty$ 处系数可显式给出。

Keep $K=\mathbb Q(\sqrt{-959})$, $I=\mathbb Q(i)$, the two signed maximal flags and $B=(-1,-7)$. Use the maximal order and the two definite vectors of [the paired Gaussian comparison](R1082-two-full-hilbert-genera-on-the-same-definite-gaussian-test.md). The argument applies to the regular type at each nontrivial angular specialization.

### A fixed study ray and a marked embedding

Use the maximal embedding
$$
 \sqrt{-959}\longmapsto A=28i+(3+4i)j,\qquad j^2=-7,\quad ij=-ji .
$$
Here $28^2+7\cdot25=959$ and $(1+A)/2\in\mathcal O_B$. In a ray of ideals of $K$, prescribe a principal generator equal to $(1,-1)$ at the two split $2$-coordinates modulo a sufficiently large fixed power of $2$, and equal to $1$ at the primes above $7,137$ to fixed large levels. The Chinese remainder theorem gives one invertible residue class $b$ with these properties. By Chebotarev the ideal class of $(b)$ in the ray class field has positive density of degree-one primes $\mathfrak p$; the primes of residue degree two have density zero among prime ideals of $K$. Passing to the underlying rational primes loses multiplicity at most two. For each choose the actual generator $(\pi)=\mathfrak p$ with $\pi\equiv b$ in the ray. Its positive norm is $p$. This gives $p\equiv7\bmod 8$ and $p\equiv1\bmod7,137$, hence $(137/p)=(-7/p)=1$. All fixed exceptions in the original Selmer results may be omitted.

Write $g=\iota_A(\pi)$. It is a unit in $\mathcal O_{B,v}$ for every finite $v\ne p$, with $\operatorname{nrd}(g)=p$ globally. At $p$ the optimal split quadratic order gives a direct sum of two integral eigenlines, on which $g$ has valuations $1,0$. Its displacement of the maximal vertex on the projective tree is one.

At $\ell$ the two horizontal $i$-lines in the reciprocal marking have angular difference $k=d_A(v_0)$, where $v_0$ carries the second to the first in the simply transitive nonsplit torus. Its norm-one ratio is
$$
 \rho_{28}=(28+\sqrt{959})/(28-\sqrt{959}).
$$
At the two primes of the real quadratic field over $5$ the valuations are $2,-2$ since $28^2-959=-175$ and $5\nmid56$. As $5$ splits in $KI$ and the study torsion and cyclotomic base is unramified there, the two readings over the same $K$-prime of a relation with arbitrary $K$-radicals give $4n=0\bmod p^a$ for the exponent of $\rho_{28}$. Thus the argument of [the simultaneous prime prescription](R1082-the-primitive-horizontal-endpoint-and-the-full-usual-selmer-prescription-at-one-regular-prime.md) applies unchanged to this primitive coordinate; its commutators preserve the added radical. Take any resulting regular prime $\ell$ at depth $d=p^a$. In the same torus $g_\ell$ has a **different, already prescribed** angular label $t=d_A(g_\ell)=1$ up to the single reciprocity convention. Indeed the ring class of the prime $\mathfrak p=(\pi)$ is represented in the local-unit kernel at $\ell$ by $\pi$ or its inverse: its full invertible $\mathcal O_\ell$-ideal becomes principal over $\mathcal O_K$, and the sole lattice gluing occurs at $\ell$. Its Artin value was normalized to one. At $-A$ the common projective torus and $g_\ell$ remain the same while both $k$ and $t$ change sign.

The $137$ kernel line of $A$ again singles out $\pm A$ among all maximal embeddings. If $a'i+(b'+c'i)j$ gives the same line, the two regular nilpotents are proportional modulo $137$; all minors of $(a'/7,b',c')$ with $(4,3,4)$ involving the first coordinate have magnitude at most $88<137$. The equal norms finish the argument. Its off-diagonal entries are nonzero modulo $137$. Thus the two $32$ flags and the equality of the genus signs are exactly as in [the complete marked cubic](R1082-a-third-angular-coefficient-in-the-full-marked-cm-divisor-with-both-slots-in-the-genuine-cuspidal-type.md). With the genuine translated input $(M(g_\ell)-1)w$ in place of $(M(v_0)-1)w$, multiply the quadratic coefficient $-(h^2-1)k^2$ by $-ht$. Including both flags gives
$$
 2\gamma(A)\,h(h^2-1)k^2t
$$
at $X^3$, up to the same unit mass. It is a unit at $h=2$. All true Artin offsets multiply terms already starting in degree three.

### Transport on both genuine definite evaluations

Let $\Phi$ be the specified pure tensor, and $x$ either $1$ or the adele $\jmath_7$. In the following formula $R_v$ denotes right translation only at $v$. Left $B^\times(\mathbb Q)$-invariance gives the **exact** identity
$$
  (R_\ell(g_\ell)\Phi)(x)
  =\bigl(R_2(g_2^{-1})R_p(g_p^{-1})R_\infty(g_\infty^{-1})\Phi\bigr)(x).
$$
Indeed $g^{-1}xg_\ell$ has the displayed coordinates; at $7$ the extra multiplier on the right of $x$ is $x_7^{-1}g_7^{-1}x_7$. The fixed local unit groups at $7,137$ have sufficiently deep normal congruence subgroups in the stabilizers of the prescribed vectors, uniformly for unramified twists. At $7$ use a normal subgroup of the division algebra units preserved by its uniformizer. The study ray was chosen inside them. At all other finite places outside $2,p,\ell$ an integral unit fixes the spherical vector. This argument also holds on the dual, with its own genuine vectors and scalars.

At $2$ write $\mathcal O_{B,2}=\operatorname{End}_{\mathbb Z_2}(\mathbb Z_2[i])$ by taking $i$ as multiplication and $j(z)=\sqrt{-7}\,\bar z$. The stated integral maximal order acts on this lattice since $(1+j)/2$ acts integrally, and maximality gives equality of the orders. The toric vector of the principal series at $2$ is fixed by $1+4\operatorname{End}(\mathbb Z_2[i])$. In fact represent a rational line by a primitive $z$ in this lattice, so $v_{1+i}(z)\le1$. For $k_2$ in that congruence group, the torus multiplier $t=(k_2z)/z$ belongs to $1+(1+i)^3\mathcal O_{I,2}$. The primary finite Gaussian character and its powers are trivial there; the remaining factors of the torus character are unramified. The norm of $t$ is $1\bmod4$, since it is the odd norm of a Gaussian unit. The stabilizer multiplier $t^{-1}k_2$ fixes $z$ and has determinant $1\bmod4$, so on the associated Borel character line it acts trivially: its two diagonal entries are $1$ and this determinant, and the sole ramified inducing unit character is $\chi_{-4,2}$. This proves the asserted invariance in the induced toric model at every line.

In the split $K_2$ torus the pair $(1,-1)$ is $\sqrt{-959}$ divided by a rational $2$-adic square root of $-959$, up to sign. The ray precision can be fixed so that $g_2$ agrees modulo $4\mathcal O_{B,2}$ with a rational scalar unit times $A$. Since $A\equiv3j\bmod 4\mathcal O_{B,2}$, it follows that $R_2(g_2^{-1})$ sends the prescribed torus character line to the conjugate character line. Its nonzero scalar can be kept as the literal value of this translation in the original induced model. The line is unique there because $I_2^\times/\mathbb Q_2^\times$ acts simply transitively on rational lines. Since $\xi_2$ is unramified, twisting the local Gaussian character from $\Psi_2$ to $\Psi_2^c$ gives precisely this character, with central character convention unchanged.

### The two remaining factors

At $p$ the unramified torus $I_p^\times$ fixes the original maximal vertex, and the translated spherical vector is fixed by the conjugate compact at the neighboring vertex. More intrinsically it is the translate of the original $K_p^0=\mathrm{GL}_2(\mathbb Z_p)$-fixed vector by a matrix of elementary divisors of difference one. The action of $\mathcal O_{I,p}^\times$ on its orbit factors through $T=\mathbb F_{p^2}^\times/\mathbb F_p^\times$: $1+p\mathcal O_{I,p}$ fixes that vertex and conjugates back into the original compact group, and central units act trivially. For every character $\alpha$ of $T$ set
$$
 w_\alpha=(p+1)^{-1}\sum_{t\in T}\alpha^{-1}(t)\,R_p(t)R_p(g_p^{-1})v_{\rm sph}.
$$
These are genuine toric vectors, and their sum is exactly the translated vector, including any zero projections. The denominator is a $p$-unit. This decomposition has no positive-conductor character on $1+p\mathcal O_{I,p}$.

At infinity put $m=\kappa-1$ for the $\operatorname{Sym}^m$ line of $\tau^B$. Write $\pi=u+v\sqrt{-959}$, $z=u+28vi$, and $w=v(3+4i)$. In the model $g_\infty=\left(\begin{smallmatrix}z&\sqrt7\,w\\-\sqrt7\,\bar w&\bar z\end{smallmatrix}\right)$ its determinant is $p$. On the extreme line $e_1^m$, with the determinant-normalized action, $g_\infty^{-1}$ has the explicit vector
$$
  p^{-m/2}\sum_{r=0}^m\binom mr\,\bar z^{m-r}(\sqrt7\bar w)^r
                    e_1^{m-r}e_2^r .
$$
The other extreme and the dual use their actual conjugate matrices. The fixed $p$-adic embeddings of $z,w$ are units for large $p$: $u,v$ are $p$-integral and both units by $u^2+959v^2=p$, and $z\bar z=p-175v^2$. Therefore after the one displayed common scalar, every entry is integral. This formula does not drop its $p^{-m/2}$ in a valued comparison.

Tensor the displayed $p$- and archimedean decompositions with the conjugate $2$-line. This expresses the translated value at each of the two $7$ markings as the full sum of its genuine tame $p$ characters and its actual archimedean weights. In general the two indices in this double sum are independent. A theorem comparing only linked indices for one holomorphic Gaussian family does not yet evaluate the double sum, and the single marked coordinate continues to require its global spectral identification.
