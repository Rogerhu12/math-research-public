# Four simultaneous complete ramified class packets on the same two-edge old space

**会话核验：2026-11-30。** 接续[627 的原 h 完整种数单位](R1082-norm627-complete-original-genus-period-is-a-p-unit.md)。根核四个角色在同一真实 Picard 群和物理位中的定义、ramified 理想的端点推送及完整 conductor-p 纤维；不能把这些有权读数的单位性替换成原无此种数权的 middle 消失。

This continues the original fixed $E_{137}$ packet of (I1)–(I5). Write $b=627$, $L=\mathbf Q(\sqrt{-bp})$, and $C=\operatorname{Pic}(\mathcal O_L)$. Use the scalar Brandt vector $h$ of $E_{137}$ with all the original test data, including the genuine toric line at $2$ and the entire $137$ translation sum. One can use its fixed rational normalization throughout. Replace the second congruence of (I1) by $p=1\bmod 3\cdot11\cdot19\cdot d$. This is compatible with the first congruence, even if $d$ shares an odd prime with $627$; the fixed $d$ is prime to $2\cdot7\cdot137$. In particular $(p/137)=-1$, and $p$ remains an original study prime. All integral assertions are at sufficiently large such $p$.

**J1. Four genuine units.** Let $\theta_D=\chi_D\circ N_{L/\mathbf Q}$, in its unramified ideal-class normalization. The four characters used are
$$
 \theta_{33},\quad\theta_{57},\quad
 \theta_{33}\theta_{-4},\quad\theta_{57}\theta_{-4}.
$$
Both $33=(-3)(-11)$ and $57=(-3)(-19)$ divide the fundamental discriminant in the genus sense. The same holds for $-4$. Thus these are honest quadratic characters of $C$. Put
$$
 P_\theta=\sum_{a\in C}\theta(a)h(z_a),\qquad
                     z_a=\iota(a)g
$$
in the same marked model as (I3), with every original test weight included in the evaluation. In addition to the two nonzero factors of (I2), the two factors for $57$ are $L(E_{137\cdot3\cdot19},1)$ and $L(E_{137\cdot11p},1)$. The two uses of Monsky's matrix in (I2) have $(u,v)=(3,19)$ and $(p,11)$, respectively, since $(3/137)=(p/137)=-1$ and $(11/137)=(19/137)=1$. The nullity is zero regardless of $[v/u]$. The same pointwise rank-zero $2$-converse proves both factors nonzero. Multiplication by $\theta_{-4}$ preserves the two central factors up to exchanging isomorphic rational twists: $\pi(E_{137})\otimes\chi_{-4}=\pi(E_{137})$ over $\mathbf Q$.

The actual local vectors in (I3) continue to give nonzero toric integrals. At $2$, $33,57=1\bmod8$, and $\chi_{-4}$ is trivial on the norms from $L_2=\mathbf Q_2(i)$. At $7$, all characters are unramified and trivial on the norms from the unramified quadratic extension. At $137$ their restrictions are at most unramified on the split torus, so the same Kirillov unit annulus works. At $3,11,19,p$ each character is trivial on the units of the ramified quadratic torus and both signs on its uniformizer give the same spherical matrix-coefficient integral $1/2$ as the trace of Frobenius is zero. The remaining local tests are unramified. Thus each unaveraged $P_\theta$ is nonzero by the same Waldspurger formula and
$$
      0<|A P_\theta|\le C_0 h(-4bp)<p
$$
for all large $p$, with $A$ fixed and prime to $p$. In particular all four are units at one and the same study place. This argument uses no identification between different residue-field places. The sources for the exact descent, $2$-converse and local formula are those in (I2)–(I4).

**J2. The two ramified edges and their actual class signs.** At $v=p,3$ denote the ramified ideal of $L$ by $\mathfrak v$. The two neighboring maximal orders containing the optimal copy of $\mathcal O_{L_v}$ are interchanged by a uniformizer of $L_v$. In the lattice model they are $\mathcal O_{L_v}$ and $\mathfrak v$ up to homothety by $\mathbf Q_v^\times$. In particular $z_a\to z_{a\mathfrak v}$ is the unique stable edge, endowed with the originally transported flags. Use finite ideles for both ideals that are one elsewhere. They commute and introduce no independent $2$, $7$ or $137$ change. Their squares are principal in $C$. When the two-sphere model is identified at the endpoints by a rational quaternion, every existing marked factor is transported with it. This yields the four old evaluations $h_{ij}$ at the endpoints of the ordered square attached to $a$, namely $h(z_{a\mathfrak p^i\mathfrak r^j})$, $i,j\in\{0,1\}$; here $\mathfrak r$ means the unique prime above $3$.

Since $(33,57)$ have nonprimitive product $3^2\cdot209$, their product character is $\theta_{209}$. At the primes away from $209$, this gives
$$
 (\theta_{33}\theta_{57})(\mathfrak p)=(209/p)=+1,
 \qquad (\theta_{33}\theta_{57})(\mathfrak r)=(209/3)=-1 .
$$
Also $\theta_{-4}(\mathfrak p)=\theta_{-4}(\mathfrak r)=-1$. These computations avoid evaluating $\chi_{33}$ or $\chi_{57}$ as a Dirichlet function at the integer $3$, which would give zero instead of the ramified local class sign. Consequently the four ordered pairs $(s_\theta,t_\theta)=(\theta(\mathfrak p),\theta(\mathfrak r))$ run through all of $\{\pm1\}^2$.

Let $D_\theta^\square$ be the sum of these marked ordered squares with coefficients $\theta(a)$. The definition is by evaluation, so repeated double-coset vertices are counted with their proper ideal multiplicities and the original finite mark weights. Each of its four endpoint pushforwards is $s_\theta^it_\theta^j D_\theta$, with $D_\theta=\sum_a\theta(a)[z_a]$. This follows just by the bijection $a\mapsto a\mathfrak p^i\mathfrak r^j$ of $C$. Hence the full pairing matrix with columns in order $(00,10,01,11)$ is
$$
    \big(P_\theta(1,s_\theta,t_\theta,s_\theta t_\theta)\big)_\theta .
$$
Its determinant is $\pm16\prod_\theta P_\theta$, a $p$-unit. Equivalently the four evaluations on the actual two-prime degeneracy span can be separated integrally by the four complete packets. With counting rather than probability at the two edge fibers, the Gram matrix of those old vectors is $4(p+1)\langle h,h\rangle I_4$. At each prime, the endpoint lifts have the same square length $v+1$ times the vertex length and cross product $\langle h,T_v h\rangle=0$; the two correspondences commute, so the double cross terms vanish as well. The norm of the fixed scalar vector only introduces a fixed finite set of exceptional primes. No projector on a complementary new subspace has been divided by this norm.

**J3. A full second endpoint and its wild group-ring unit.** For each square end $z_{a\mathfrak p}$ consider the $p$ children $w(a,k)$ other than the reverse $z_a$ of the ramified edge. At the other marked places leave the square end unaltered. The spherical relation $T_p h=0$ gives the exact identity
$$
                 \sum_k h(w(a,k))=-h(z_a).
$$
Geometrically these are the new local lattices of endomorphism order $\mathcal O_{p,L}=\mathbf Z+p\mathcal O_L$. For example, start with $\mathcal O_{L_p}$: among its $p+1$ neighbor directions the unique stable one is $\mathfrak p$, and the other $p$ are permuted simply transitively by
$$
 U=\mathcal O_{L_p}^\times/
    \big(\mathbf Z_p^\times(1+p\mathcal O_{L_p})\big)
        \simeq(\mathbf F_p,+).
$$
Indeed $\mathcal O_{L_p}/p\simeq\mathbf F_p[\epsilon]/\epsilon^2$ and its units modulo scalars are $1+t\epsilon$. At the other maximal-order endpoint use the identical description after homothety by a local ramified uniformizer. Globally the order class exact sequence identifies $U$ with the kernel of $C' =\operatorname{Pic}(\mathcal O_{p,L})\to C$; all global units are $\pm1$. Since $|C|<p$, the finite abelian group $C'$ has a canonical prime-to-$p$ subgroup mapping isomorphically to $C$. The preimage of $a\mathfrak p$ in $C'$ indexes exactly the $p$ children above the maximal-order class $a\mathfrak p$. This gives the labeling $k\in U$ after fixing the original base endpoints (an initial change of origin translates the group ring).

Putting $M_\theta=\sum_{a,k}\theta(a)h(w(a,k))[k]$, its augmentation is exactly $-P_\theta$. Thus $M_\theta$ is a unit in $\mathbf Z_p[U]$ in the fixed rational integral model: the group ring of a finite $p$-group over $\mathbf Z_p$ is local with maximal ideal $(p,I_U)$. At every character $U\to\mu_p$, its specialization is still a unit in $\mathbf Z_p[\zeta_p]$, since all such values reduce to one. These specialize to the actual unaveraged ring-class periods at conductor $p$ with the prescribed wild character and the indicated genus; using $\theta(a\mathfrak p)$ instead only multiplies all coefficients by $s_\theta$. This proves nonvanishing at *all* wild characters at their one common residual place. It comes from the complete sphere trace, without dividing by $p$ or averaging a character table of order $p$.

The original necessary middle coefficient has the untwisted genus, the physical quadratic weight on these children, the finite mark factors and the common good-prime projector on all its imprimitive norm transforms. The density-one lower bound for its valuation does not assert the same vanishing for these four genus weights. The determinant and the wild units above give nondegeneracy on the old two-prime endpoint tests. An implication for the original weighted middle sum requires an additional comparison with that complete global source.
