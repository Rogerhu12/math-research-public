# R4160 — Each genuine primitive norm-four branch is minus one half of the original regulator and the two rank-zero twists are missed

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-each-genuine-primitive-norm-four-branch-is-minus-one-half-of-the-original-regulator-and-the-two-rank-zero-twists-are-missed.md)。以下保留全部证明正文。

# Each genuine primitive norm-four branch is minus one half of the original regulator and the two rank-zero twists are missed

Use the finite source $\phi_n$ and the unit coordinate of [the full original regulator](../notes/2026-12-14-one-common-unit-logarithm-against-two-fixed-finite-quaternionic-functions-gives-the-original-fermat-derivatives.md) for $n=19,37$. For a primitive quaternion $g$ of norm four, let
$$
 I_g=\int K(LM_p(g))\,d\mu_{\rho_g\phi_n}(L),\qquad
                       (\rho_g\phi_n)(x)=\phi_n(xg).
$$
At any finite study depth the test $K$ may be the entire unit-supported group-ring coordinate $[\ell_p(z/3)]$. It may also be its first moment, or any continuous unit-supported function invariant under multiplication of the slope by a sixth root of unity. All the genuine branches satisfy
$$
                              I_g=-I_1/2.                                \tag{1}
$$
The equality concerns the complete original test, with its old translates, at every wild label.

## The missing character at four

Apply twice the [three-branch norm-two equation](../notes/2026-12-14-a-three-term-cayley-equation-on-the-actual-quaternionic-edge-measures-and-the-complete-nonhorizontal-cartankernel.md), first on either of the two determinant-sign components at $3$. Its counting proof applies in both directions: the three norm-two left classes exhaust $U\backslash H_-$, so exactly one term gives the selected target old class. The nine length-two paths give three backtracks $2u$ with a global unit $u$, and one representative of each of the six primitive norm-four left classes. For fixed first step the nonbacktracking directions are exactly the two lifts of its row line modulo $4$. A scalar $2$ acts trivially on both projective coordinates and old tests. A left global unit on any branch may be removed by changing the integration line, using $t_{Lu}=t_Lu$ up to a left unit. Thus all three backtracks give $I_1$ and
$$
                         3I_1+\sum_{[g]\ {\rm primitive}}I_g=0.           \tag{2}
$$

Put $\lambda=1-\omega$. Conjugation by $\lambda$ preserves the full quaternion order and its global units: it sends $a+bj$ to $a+vbj$ for a sixth root of unity $v$. In the original finite source, simultaneously conjugate the old norm-$n$ representatives and the input $x$. This preserves the old condition $r_Jx\bmod3\in U$. Its action on the row at $n$ scales the slope by $\lambda/\bar\lambda=-\omega$, on which the cubic weight is trivial. Thus $\phi_n(\lambda^{-1}x\lambda)=\phi_n(x)$. At $p$ the same slope rotation preserves $K$. A generator of the rotated line $LM_p(\lambda)$ is $\lambda^{-1}t_L\lambda$ up to a left global unit. Consequently the integral $I_g$ is unchanged by conjugating $g$ by $\lambda$. The identical argument applies to the Eisenstein units; this use of $\lambda$, which has norm three, keeps the full fixed old structure.

At $2$ the six primitive row lines modulo four form a torsor for
$$
               T_4=(\mathcal O_K/4)^\times/(\mathbf Z/4)^\times .
$$
Indeed the underlying rank-two lattice is free of rank one for the unramified quadratic order at $2$, and a primitive row is a unit in that order. The image of $\mu_3$ has order three. The norm of $\lambda$ is $3\bmod4$, whereas every scalar and every element of $\mu_3$ has norm one modulo four. Hence the six directions form one orbit under $\mu_3$ and $\lambda$. Conjugating the generators rotates their rows by this torus, so all six integrals in (2) agree. This proves (1).

The nontrivial character on the two $\mu_3$-orbits is precisely $\chi_{-4}\circ N$: it is nontrivial on $\lambda$ and trivial on the rational scalars and on $\mu_3$. Its signed branch sum vanishes identically for the original table. There do exist two independent nonzero classical centres in the would-be quadratic companion at $n=19$. The $-1$ twists of the two isogenous models with coefficients $16\cdot19^2$ and $16\cdot19^4$ have coefficients $-5776$ and $-2085136$ in $y^2=x^3+B$. They are respectively $155952\mathrm{bz}1$ and $155952\mathrm{bu}1$. Both have rank zero, Tamagawa product one, trivial rational torsion and regulator one. Their exact modular-symbol ratios $L(1)/\Omega$ are $4$ and $1$, respectively, as recorded in [Cremona's original allbsd file](https://raw.githubusercontent.com/JohnCremona/ecdata/master/allbsd/allbsd.150000-159999) with the [database conventions](https://johncremona.github.io/ecdata/). The vanishing of the signed test thus occurs at an actual finite local test vector despite the nonzero centres of the primitive quadratic twists. Passing to this four-layer character and then returning to the two original rows cannot insert either central value in their unmodified derivatives.

## The next primitive shell

At norm eight the twelve primitive lines are a torsor for $T_8=(\mathcal O_K/8)^\times/(\mathbf Z/8)^\times$. The same six-element group acts; its size is at most six since $\lambda^2=-3\omega$, and is already six after reduction modulo four. The unique nontrivial character on these two orbits is $\chi_{-8}\circ N$. It is trivial on $\lambda$ since $\chi_{-8}(3)=1$, and is nontrivial on $T_8$ since the norm on unramified local units surjects onto $\mathbf Z_2^\times$. For the rational curves $F_{19}$ and $F_{19^2}$ this quadratic character flips both original signs: their conductor is $27\cdot19^2$, prime to $8$, and $\chi_{-8}(-27\cdot19^2)=-1$. Hence both of its rational classical central values vanish. This distinguishes the first surviving quadratic phase from the missed rank-zero phase at four. The unweighted complete moments from (1) retain exactly the original unresolved first derivative.
