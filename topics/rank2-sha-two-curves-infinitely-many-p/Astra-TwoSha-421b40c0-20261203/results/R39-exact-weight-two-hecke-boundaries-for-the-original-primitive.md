# R39 — Exact weight-two Hecke boundaries for the original theta primitive

**已证明（中间结论）。** 下述恒等使用同一原 primitive 与实际 Hecke 标记；没有证明所需首层积分的无穷非零。

Let $F=F_\theta$ be the actual signed weight-one toric section of [R23](R23-fixed-weight-one-theta-section-and-original-signed-central-roots.md) for either matched pair, written on the reference square curve $E_0=E_b$ in its original tame marking and algebraic differential $\omega_0$. Take a fixed tame principal level supporting $F$. Write $I$ for the normalized original primitive of [R27](R27-inert-signed-central-slope-and-actual-cauchy-period.md), $B=B_b$, and $D_H$ for the annulus after shell $2H+1$ and before shell $2H+2$ of [R37](R37-original-central-annular-residues-and-theta-logarithmic-pairing.md). Take the same sufficiently large good inert primes as there. Evaluation at the base point below includes both its displayed differential and the original tame marking.

Let $A$ be any fixed holomorphic algebraic weight-one form on a common tame level, in the same differential frame on the deformation disk. Put $Y_A(t)=B(t)A(t)$ and $f=FA$. The product is a weight-two cusp form since $F$ is cuspidal. Denote by $T_{p^m}$ the usual weight-two Hecke operator counting all subgroups of order $p^m$, by $T_1$ the identity, and by $[p]$ the prime-to-level scalar diamond sending a tame marking $P$ to $pP$. Then
$$
 \boxed{\quad
 \langle I,Y_A\rangle_{D_H}
   =-\sum_{h=1}^H
       \left( (T_{p^{2h}}-[p]T_{p^{2h-2}})f\right)(E_0).
 \quad}                                                          \tag{1}
$$
In particular the first annulus $H=0$ has zero boundary for these tests. For the actual square $A=F$ write $Y=BF$. Then $[p](F^2)=F^2$, and
$$
 \boxed{\quad
 \langle I,Y\rangle_{D_H}
     =-(T_{p^{2H}}F^2)(E_0),\qquad
 \operatorname{Res}_{D_H}Y^2\,d\log X
     =(T_{p^{2H}}F^2)(E_0).
 \quad}                                                          \tag{2}
$$
The individual, generally nonintegral, algebraic residues $r_C=F(t_C)B(t_C)$ at positive even depth satisfy
$$
     \sum_{C\text{ cyclic},\,|C|=p^{2h}} r_C^2
          =((T_{p^{2h}}-T_{p^{2h-2}})F^2)(E_0),\qquad h\ge1.     \tag{3}
$$
These sums and the values in (2) belong to a fixed finitely generated $\mathbf Z$-module of algebraic numbers independent of $p$ and $h$. Thus they are integral at every place over every sufficiently large $p$, even though $v_p(r_C)=l_{2h}-h+4/e_{2h}$ on the actual shell.

### Passing from the annulus to the cyclic Hecke sphere

On $D_H$ the original $I$ is analytic by R37. The function $Y_A$ is analytic on the entire open supersingular disk. Both factors retain the original component and simultaneous Frobenius marking. The defining double index on the annulus is therefore $\operatorname{Res}_{D_H} I\,dY_A$. Integration by parts in Laurent series gives
$$
 \operatorname{Res}_{D_H} I\,dY_A
     =-\operatorname{Res}_{D_H} Y_A\,dI
     =-\sum_{h=1}^H\sum_{|C|=p^{2h}}{}^{\rm cyclic}
                B(t_C)^2 F(t_C)A(t_C).
$$
Indeed $dI=FB\,d\log X$ has only the indicated even poles inside, with residue $r_C$. At the center $F(0)=0$. The odd nodes contribute no residue. Multiplication by $Y_A$ adds no singularities. The final residue identity follows by finite partial fractions on a slightly larger disk as in R37. For $A=F$, $Y\,dI=Y^2d\log X$ as used in (2).

At depth $n=2h$, R31 gives the actual cyclic isogeny multiplier $\lambda_C=(-p)^h B(t_C)$, with $q_C^*\omega_C=\lambda_C\omega_0$ for the target differential in the marked chart. Therefore
$$
 B(t_C)^2 F(t_C)A(t_C)
   = p^{-n}\lambda_C^2 f(E_0/C,\ q_C P,\ \omega_C)
   = p^{-n} f(E_0/C,\ q_C P,\ (q_C^*)^{-1}\omega_0).
$$
Here $P$ stands for the full tame marking or its descent. The last equality uses inverse-square scaling of the value of a section when its differential is rescaled; in fact $(q_C^*)^{-1}\omega_0=\lambda_C^{-1}\omega_C$.

In characteristic zero the weight-two Hecke operator in these conventions is
$$
 (T_{p^n}f)(E_0,P,\omega_0)
   =p^{-n}\sum_{|C|=p^n} f(E_0/C,\ q_CP,\ (q_C^*)^{-1}\omega_0).
                                                                    \tag{4}
$$
For $n=1$ the terms on a complex lattice in a period-one frame have the $p$ arguments $(\tau+a)/p$, and the last term is $p^2 f(p\tau)$, with the transported tame level in each term. Dividing by $p$ is precisely the classical weight-two normalization. At general $n$ the same index-$p^n$ lattices give (4). Equivalently the two maps of the elliptic isogeny correspondence act by pullback and trace on holomorphic differentials of the modular curve; the degree in (4) is the compatibility of the weight-two differential frame with this correspondence. The normalization for noncyclic subgroups has the same total degree.

A noncyclic subgroup of order $p^n$ in $E_0[p^\infty]$ contains $E_0[p]$ and hence occurs uniquely as $[p]^{-1}C'$ for $|C'|=p^{n-2}$. The corresponding composite quotient is $q_{C'}\circ[p]$. Its transported marking is $q_{C'}(pP)$ and its transported differential $(q_{C'}^*)^{-1}(\omega_0/p)$. Consequently each unnormalized weight-two value has the extra scalar $p^2$, and $p^{-n}p^2=p^{-(n-2)}$. The contribution of all these noncyclic subgroups to (4) is $([p]T_{p^{n-2}} f)(E_0)$. Subtraction proves (1).

The scalar diamond acts on the actual $F_\theta$ through its finite central character $\eta(p)=\chi_{-4}(p)$ (an inverse diamond convention gives the same quadratic character). In the adelic description its tame part is the scalar $pI$ at the level places; the remaining prime-to-level unit scalar actions are trivial. Thus its square has trivial scalar diamond at all good primes. This uses the actual toric vector of R23 in its representation, without a projection to the primitive newvector. For a general product $FA$ no trivial scalar action was presumed. For $F^2$ the sum in (1) telescopes to $-(T_{p^{2H}}-T_1)(F^2)(E_0)$. The omitted base value is zero by R25. Subtracting successive boundaries proves (3).

### A fixed integral Hecke module and the even recurrence

For completeness, the uniform integral assertion does not require an ordinary projection. Work with the compact curve of the fixed tame level over $\mathbf C$, taking all components if the level has several determinant components. Weight-two cusp forms identify with its holomorphic differentials. The prime-to-level Hecke operators in (4), as well as the tame diamonds, are algebraic finite correspondences; their action on integral singular cohomology is integral, being pullback and trace. This can also be computed by Hecke operators on integral modular symbols. On holomorphic differentials the cohomological action is the one used in (4), via the injection into complex cohomology. See [Stein, *Modular Forms: A Computational Approach*, weight two](https://www.wstein.org/books/modform/modform/weight_two.html). The same pullback and trace description on a full tame level uses the transported marking in (4).

The additive group of all these cohomological Hecke endomorphisms and their integral combinations is contained in the endomorphisms of a fixed finitely generated torsion-free abelian group. It is itself finitely generated as an abelian group. Choose a finite set of generators $U_1,\ldots,U_s$ in the integer span of the correspondences. For a fixed algebraic cusp form $g$ each $(U_j g)(E_0)$ is an algebraic number, because both correspondences and the marked evaluation with its differential are algebraic. Every value of every good Hecke translate of $g$ at $E_0$ lies in $\sum_j\mathbf Z (U_j g)(E_0)$. This proves the assertion for $g=F^2$. The same argument with its own fixed module works for (1) for any one fixed $A$. In particular only finitely many rational primes can appear in the denominators. This concerns sums of the actual residue products on complete shells, with all normalizations as in (3).

At a fixed good $p$ a further consistency check follows from the ordinary prime-power Hecke relation (this is the usual Hecke algebra, with no $p$-ordinary stabilization). On the trivial scalar-diamond subspace in weight two it gives
$$
 T_{p^{2H}}=(T_p^2-2p)\,T_{p^{2H-2}}-p^2 T_{p^{2H-4}},
 \qquad H\ge2,\qquad T_{p^2}=T_p^2-p .
$$
Indeed $T_{p^j}=T_p T_{p^{j-1}}-pT_{p^{j-2}}$ for $j\ge2$, giving the displayed relation by elimination. Thus the sequence of (2) is obtained by iterating a fixed two-by-two block operator on a finite-dimensional Hecke module for this $p$. In particular it satisfies a finite scalar linear recurrence after evaluation.

### Scope

The test in (2) is the analytic form $Y=BF$ and the calculation uses the same original $I$, its differential, and the same even poles as R37. The unmodified marked component on the relevant even vertices is required in the Hecke sum. For the logarithmic frame of [R38](R38-gaussian-discriminant-units-and-independent-even-shell-corrections.md), $d\log\widetilde B$ has simple poles at the odd nodes and their residues supply the term involving $I_*$. The analytic tests $Y_A$ have no such poles. Their exact Hecke boundary does not evaluate that logarithmic boundary or imply nonvanishing of $I_*$.

