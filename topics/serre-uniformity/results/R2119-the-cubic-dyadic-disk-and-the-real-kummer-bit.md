# The cubic dyadic disk and the real Kummer sign

**Theorem (proved).** Retain the hypotheses and notation of [the integral sign theorem](R2119-the-integral-sign-field-and-all-prime-divisors-at-the-gaussian-fibre.md) for $p>73$, $p\equiv1\bmod8$. The following further consequences use the real bit $\epsilon$ of [the two-point theorem](R2119-the-dyadic-kummer-character-of-two-rational-points-and-integral-collisions.md). Assume throughout that the potentially good reduction at two is supersingular, so $v_2(j)>0$.

* If projective inertia at two is trivial then $v_2(j)\ge15$ and is divisible by three.
* If it has order three then $p\equiv17\bmod24$ and either $v_2(j)=4$ or $v_2(j)\ge13$ is not divisible by three. Put $Q_0,Q_{-12}$ for the rational CM marks of invariants $0,54000$, respectively. In the first case $P\equiv Q_{-12}\bmod4$ on the smooth model. In the second $P\equiv Q_0\bmod16$. In particular
$$
       \epsilon_P+\epsilon_{Q_0}
         =\begin{cases}
          (\log_b2)/2\bmod2 &v_2(j)=4,\\
          0 &v_2(j)\ge13
         \end{cases}
$$
for a primitive residue $b$ modulo $p$. The two lines here are asserted on the order-three inertia branch.

For trivial projective inertia take the good twist over $\mathbf Q_2$ as in the integral sign theorem. Its trace is zero. Indeed the only alternatives at a supersingular invariant in characteristic two are $\pm2$, which have split nonzero discriminant $-4$ modulo $p$ and cannot give a nonscalar rotation or a trace-zero reflection. The supersingular trace-zero model is isomorphic over $\mathbf F_2$ to $E_0:y^2+y=x^3$. Indeed a supersingular equation has $a_1=0$ and $a_3=1$. Translating $x$ eliminates $a_2$, and for $y^2+y=x^3+c x+d$ the trace zero condition forces $c=0$. For $d=1$ substitute $x\mapsto x+1$, $y\mapsto y+x$, which gives $d=0$. Thus the universal fine parameter in the deformation
$$
           y^2+txy+y=x^3,\qquad
           j=t^3(t^3-24)^3/(t^3-27)
$$
can be taken in $2\mathbf Z_2$ by framing the reduction over $\mathbf F_2$. For $v_2(t)=1$ one has $v_2(t^3-24)\ge4$ because the residue of $(t/2)^3$ is $1$. For larger valuation $v_2(t^3-24)=3$. This proves the first assertion.

On the order-three branch the marking on the geometric special fibre is the canonical Cartan of the order-three automorphism. Indeed this automorphism is regular nonsplit on $p$-torsion, and order three in the nonsplit normalizer belongs to its Cartan. All such subgroups of the geometric projective automorphism group $A_4$ are conjugate, and the stabilizer of this marking is exactly its $C_3$. It contains that subgroup and is dihedral or cyclic inside the nonsplit normalizer, so cannot be all of $A_4$. No proper intermediate subgroup of $A_4$ contains this $C_3$. Choose the model $E_0$ so that this subgroup acts by $(x,y)\mapsto(\zeta x,y)$.

Over the strict unramified base the action on the fine parameter is $t\mapsto\zeta^{\pm1}t$ by the displayed equation. The marked coarse disk thus has parameter $s=t^3$. To see this directly, add a full odd auxiliary framing of level at least three. The completed local ring of the quotient is the invariant ring under the stabilizer of the framed point. The central sign acts trivially on the parameter and the effective stabilizer is the indicated $C_3$. Thus the invariant power series form exactly the ring in $s$. The normalized subgroup on $E_0$ and this parameter descend to $\mathbf F_2$ and $\mathbf Z_2$ respectively, since the automorphisms are permuted by Frobenius. The special point is the reduction of $Q_0$, for which $s=0$ by the canonical order-three action on the lifted curve.

Here $s(P)$ cannot have valuation divisible by three. Otherwise a cube root $t$ exists over the strict unramified base by Hensel's lemma, giving an unramified good lift with the same invariant. As $j\ne0,1728$, a curve of this invariant differs at most by a quadratic twist, contradicting projective inertia. Consequently the possibilities are $v_2(s)=1$, $2$, or at least four. The middle one gives $v_2(j)=8$, excluded by the integral sign theorem. The remaining two give $v_2(j)=4$ and $v_2(j)=v_2(s)+9\ge13$, respectively. In the latter case $P$ agrees with $Q_0$ modulo sixteen.

For $Q_{-12}$ the same projective inertia is necessary from $v_2(54000)=4$, since a good unramified twist could not have this valuation. The local argument of the integral sign theorem applies to this CM curve as well. Its canonical normalizer is supplied by the CM order of conductor two and $p$ is inert. Alternatively $54000$ belongs to the unique orbit of descending two-isogenies from $Q_0$. It follows that $s(Q_{-12})$ and $s(P)$ in the first case are both in $2\mathbf Z_2^\times$, so the two points agree modulo four. Finally the two-point theorem applies to the congruences, and $T_2Q_0=3Q_{-12}$ because the order-three automorphism permutes all three two-isogenies. The real bit of $(T_2-3)Q_0$ in [the Gaussian collision theorem, §1](R2119-two-independent-characters-at-every-gaussian-mark-and-the-1728-sieve.md) is $(\log_b2)/2\bmod 2$, proving the formula.
