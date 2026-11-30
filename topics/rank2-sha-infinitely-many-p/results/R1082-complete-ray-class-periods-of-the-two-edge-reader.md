# The complete depth-two cyclic-line reader on genuine CM ray-class periods

**会话核验：2026-11-30。** 接续 [原两旗读者](R1082-two-edge-reader-and-actual-steinberg-tangent.md)、[同完整 signed 积分](R1082-signed-integral-of-the-complete-two-edge-reader.md) 及 [真实群环第一矩](R1082-actual-toric-augmentation-and-full-angle-moments.md)。只固定一个允许的 d 后排除其固定 ray 群阶的有限素因子；不把此排除作成全 d 的统一条件。

Use (A1)–(A5) and the signed integral (S1)–(S7) of the two-edge calculation. Fix one allowed positive squarefree $d>1$, such as the fixed comparison $d_0$. Here $p$ is sufficiently large for this fixed $d$, with $(d/p)=1$, and $L=\mathbf Q(\sqrt{-d})$. In the physical Hamilton module retain $h$ for $E_{137}$ with trivial global toric character, or retain the completely transported norm twist at $137$ on the $E_1$ module. A local embedding coordinate at $p$ will always use the same fixed embedding of $L_p$ in the unramified quadratic field. Roots of unity of order prime to $p$ are specialized at the one fixed extension of the physical place.

## P1. The actual global fiber

To include individual tame frames, take a sufficiently deep fixed compact open level at the marked places, including $2,137$, at which the retained local data are functions. Linear combinations, stabilizer pairings and the reference average are restored at the end. Every oriented optimal-embedding orbit at this level is the quotient of the projective torus adeles by its rational points and the stabilizer of the base marking. In symbols, up to the fixed real compact component, the group at level $i=0,1,2$ is
$$
 G_i=L^\times\mathbf A_{\mathbf Q,f}^\times\backslash
       \mathbf A_{L,f}^\times /
  \left(U^{(p)}\times
           \mathbf Z_p^\times(\mathbf Z_p+p^i\mathcal O_{L,p})^\times\right).
                                                               \tag{P1}
$$
For $i=0$ the local compact is $\mathcal O_{L,p}^\times$. The tame factor $U^{(p)}$ is the actual torus intersection with the fixed stabilizer, including full markings where needed. If that intersection is maximal away from $p$, $G_0$ is the ordinary class group. In general it has the additional finite ray factor. In the untwisted realization a ramified $\chi_{137}\circ N_L$ cannot be substituted as a character of the unramified class group. The formulas below work before losing any of these labels.

For $d$ under discussion the global units of $L$ are just $\{\pm1\}$. In the projective adelic quotient a rational idele that makes an element of $L^\times$ a unit away from $p$ produces no additional projective stabilizer at $p$: all its principal ideal valuations away from $p$ are those of a rational ideal, and at the inert place the uniformizer is the rational $p$. After a rational rescaling the element is a global unit. Thus the kernel $T_2$ of $G_2\to G_0$ is precisely
$$
 \mathcal O_{L,p}^\times/
       \mathbf Z_p^\times(1+p^2\mathcal O_{L,p})
     \simeq \mu_{p+1}\times C_p .                                  \tag{P2}
$$
One can see the actual points of the fiber in the original tree. Identify its starting lattice with $\mathcal O_{L,p}$ using the optimal unramified embedding. Its primitive lines modulo $p^2$ are the units modulo rational units, namely (P2); multiplication by $t$ sends the eigen-coordinate $u$ to $tu$. Hence $r=\bar u/u$ is multiplied by $\bar t/t$. This identifies the entire set of nonbacktracking two-edge endpoints with the single indicated torsor. The stabilizer on the terminal lattice is exactly the unit group of the order $\mathbf Z_p+p^2\mathcal O_{L,p}$, by identifying its lattice with $\mathbf Z_p+p^2\mathcal O_{L,p}$ up to an $L_p^\times$-multiple. Intersections away from $p$ are unchanged. This gives the actual CM points at conductor $p^2$ together with their tame multiplicities.

The finitely many starting orbit types and their $G_0$ have size independent of the study prime, after excluding the primes of the fixed data. In fact at an inert good place the maximal condition is the same one used in the fixed tame class group. Exclude the prime divisors of these orders in this fixed-$d$ assertion. Since the groups are abelian, the prime-to-$p$ subgroup of $G_2$ maps isomorphically to $G_1$ and $G_2=G_1^\sharp\times C_p$. The identifications of $G_1^\sharp$ with $G_1$ below are through this isomorphism. None of this splits a class group of variable order uniformly in $d$.

## P2. The signed moment is a prescribed contraction of the toric character values

Fix one starting orbit and a reference average term. Write $\mathfrak a\in G_0$, $s_{\mathfrak a}$ for the chosen lift in $G_1^\sharp$, and $w_{\mathfrak a}$ for its genuine original tame/stabilizer coefficient. If the actual chosen lifts have a wild component, the translation check below handles it. Write $h(\mathfrak a,\zeta,k)$ for the original endpoint in this chart, $\zeta\in\mu_{p+1}$ and $k\in\mathbf F_p$, with $\bar t/t=\zeta\exp(p\theta k)\bmod p^2$, $\bar\theta=-\theta$ and $\theta$ a unit. These are actual transported values. The base eigen-coordinate at $x_0$ is $u_0=a u+b\bar u$; interchanging its two lines if needed makes $a$ a unit. With $c_{\mathfrak a}=b/a$ the determinant comparison makes $1-N(c_{\mathfrak a})$ a unit. Take $\zeta$ in this chart so that the base is $r=1$, incorporating the choice into $s_{\mathfrak a}$. The nonconstant coefficients of the genuine two-edge logarithmic derivative in (S7) are
$$
 D_j(c)=\theta\,\frac{(-c)^j-(-\bar c)^{p+1-j}}{1-N(c)},
       \qquad 1\le j\le p.                                         \tag{P3}
$$
In particular $D_1=D_p=0$ and the mean vanishes. For $c$ a unit, changing the input eigen-coordinate to its conjugate while retaining the same reference eigen-coordinate gives $c\mapsto1/c$, $r\mapsto r^{-1}$. Directly $D_{p+1-j}(1/c)=-D_j(c)$; also $\sum\zeta^{p+1-j}k h$ in the opposite chart becomes $-\sum\zeta^j k h$. Thus the product is preserved. If $c$ is a nonunit then all the reduced $D_j(c)$ are zero. After conjugating the input in that case also exchange the reference eigen-coordinate so that its new leading coefficient remains a unit; its new ratio is again a nonunit and the same zero statement applies. No inverse of a zero residue has been used. A global conjugation must transport the remaining tame data and physical embedding as well. This local identity alone makes no two global CM orbits identical.

Let $\chi$ run over the characters of $G_1^\sharp$ with restriction $\zeta^j$ on the indicated $\mu_{p+1}$. For each such $\chi$ set
$$
 \Theta_2(\chi,\zeta_p)
     =\sum_{b\in G_1^\sharp}\sum_{k\in\mathbf F_p}
                \chi(b)\zeta_p^k\,h(b,k).                           \tag{P4}
$$
Here $h(b,k)$ means the full function on this marked torus orbit relative to the fixed global base. Take $k$ with integer representatives in $0,\ldots,p-1$. This is the actual **unnormalized** period of $h$ on the orbit for that finite torus character, including its genuine tame conductor and its nontrivial final conductor-$p^2$ character. In particular it is not an arbitrary local torus line in the same representation. Write $\varpi=\zeta_p-1$. For $j\ne0$ one has $\Theta_2(\chi,1)=0$ as an exact equality: for every one of the first edges the whole second fiber sum is $-h(z_{\mathfrak a})$, by $a_p(h)=0$, and the subsequent sum over $\zeta$ is zero. Thus (P4) is divisible by $\varpi$ in the integers, and
$$
 \frac{\Theta_2(\chi,\zeta_p)}{\varpi}\bmod\varpi
        =\sum_{\mathfrak a,\zeta,k}
               \bar\chi(s_{\mathfrak a})\,\zeta^j k\,
                      \bar h(\mathfrak a,\zeta,k).                 \tag{P5}
$$
A bar on $\chi(s_{\mathfrak a})$ in (P5)–(P6) denotes reduction, not inverse or complex conjugation. This equality uses $(1+\varpi)^k=1+k\varpi\bmod\varpi^2$ after the exact zero. If the chosen lift of a starting point has wild translation $k_0$, the extra multiple of $k_0$ is zero since $\sum_{\zeta,k}\zeta^j h=0$. A change of its prime-to-$p$ local component multiplies the local moment and its coefficient by inverse phases when the chart and the character value are expressed in the new coordinate.

Inverting finite Fourier only on the fixed quotient $G_0$ gives the following exact reduction of the *original* correlated moments, for $2\le j\le p-1$:
$$
 \begin{split}
 &\sum_{\mathfrak a} w_{\mathfrak a}D_j(c_{\mathfrak a})
          \sum_{\zeta,k}\zeta^j k\,\bar h(\mathfrak a,\zeta,k)\\
 &\qquad=\frac1{|G_0|}
    \sum_{\chi|_{\mu_{p+1}}=(\cdot)^j}
       \left(\sum_{\mathfrak a}
          w_{\mathfrak a}D_j(c_{\mathfrak a})
                             \bar\chi(s_{\mathfrak a})^{-1}\right)
       \left(\frac{\Theta_2(\chi,\zeta_p)}{\varpi}\bmod\varpi\right).
                                                                    \tag{P6}
 \end{split}
$$
Indeed the extensions of the prescribed character form a torsor under $G_0^\vee$. Orthogonality in that group returns $\mathfrak a'=\mathfrak a$ with coefficient $|G_0|$. No division by $p$ occurs here. Formula (P6) is applied on every original orbit and linearly under every starting reference average. Together with the scalar Teichmüller resultant term of the signed integral (equivalently its normalized finite-log term after the true torus-coordinate transformation), and the original sign of (A2), it is the complete two-edge trace. The weights in the first parentheses in (P6) need not select one character. Nonvanishing of an individual period (P4), or even of its reduction (P5), does not settle that prescribed contraction.

## Geometric reference and scope

For the tree/optimal-embedding terminology compare Chan-Ho Kim, [Overconvergent quaternionic forms and anticyclotomic p-adic L-functions](https://arxiv.org/pdf/1705.01712), §§3.3--4.2, especially Proposition 3.12 and Remark 4.2. The identification (P1)--(P2) above is proved with the actual compact subgroup at every tame place. It does not replace the deeper fixed 2-type by an Eichler test, nor use a general interpolation theorem to discard the correlated coefficients in (P6).
