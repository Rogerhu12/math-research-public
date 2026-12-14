# R3798 — The original weight-three Rankin period against a cyclic reference with an exact single study-prime denominator

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-original-weight-three-rankin-period-against-a-cyclic-reference-with-an-exact-single-study-prime-denominator.md)。以下保留全部证明正文。

# The original weight-three Rankin period against a cyclic reference with an exact single study-prime denominator

Let $q=19$ or $37$, $K=\mathbf Q(\sqrt{-3})$, $\epsilon=\epsilon_K$ and $N=3q^2$. Keep the two fixed weight-one forms $W=\theta_K(1)$ and $w=\theta_K(\nu)$, where $\nu$ is the rank-two cubic label. Write $f=\theta(D\nu^{-1})$ for the rank-zero weight-two companion, $M=27q^2$ for its level and $\sigma=\operatorname{Ind}\nu$. At both $3$ and $q$ the elliptic form $f$ has additive reduction and local Euler factor one. The cubic twist is locally trivial at $3$ since $q\equiv1\bmod 9$. At $q$ it has nontrivial tame cubic inertia with zero invariants. Thus $a_{3n}(f)=a_{qn}(f)=0$.

Let $p$ be sufficiently large and inert. Take the characteristic-zero weight-three primary block $eS_3(\Gamma_0(Np),\epsilon)$ for the residual representation $\omega_{\rm cyc}\sigma$ in [the four-dimensional newspace calculation](../notes/2026-12-14-the-original-supersingular-artin-coefficient-on-a-four-dimensional-weight-three-newspace-with-a-primitive-reference-at-both-steinberg-roots.md). Denote by $g$ any normalized complex eigenform in this block for a fixed embedding into $\overline{\mathbf Q}_p$. All such forms are new at $p$. They are new at the entire tame level, because the conductor of the residual system there is already $N$. Each has $a_p(g)^2=-p$. The statements below on individual forms and on cyclicity use no clean-unit assumption. In the clean case the space has dimension four.

Put $V_t h(z)=h(tz)$, including the usual arithmetic normalization of the old maps. We use the following single weight-one input:
$$
 W^\#=\frac{V_9(V_{q^2}W-q^{-1}V_qW)}{1-q^{-1}} .
 \tag{1}
$$
Let $H^\#$ be the normalized tame trace to level $Np$ of $f\,V_pW^\#$ from level $Mp$. The trace is divided by its fixed index. This is a particular genuine old test in the original $H=f V_pW$ construction: the $f$ and outgoing Artin arguments are minimal, while the Eisenstein argument is (1). All operations on (1) have fixed prime-to-$p$ degree. In the geometric comparison one applies the inverse degree multipliers of the semilinear map there to specify its source test. The coefficients of (1) are rational, and $V_t(W^p)=(V_tW)^p$ on the Fourier expansion. Thus the construction supplies the supersingular Artin coefficient for this marked test. Other previously specified rows still use their own old operators.

We construct one rational integral-at-$p$ cusp form $\mathcal P$ on the same classical curve such that its projection to **every** $g$ is nonzero. For forms $A$ at this level put $A_g=\langle A,g\rangle/\langle g,g\rangle$ with Petersson pairing linear in the first argument. Use the unitary automorphic representations $\pi_g,\pi_f,\pi_w$ and omit Euler factors at $3,q$ in the following quotient. Then there is a single fixed nonzero scalar $C_q$, independent of $g$ and $p$, such that
$$
 \frac{H^\#_g}{\mathcal P_g}
 =\frac{C_q}{p}\left(1-\frac{\overline{a_3(g)}}9\right)
 \frac {L^{(3q)}(1/2,\widetilde\pi_g\times\pi_f)}
        {L^{(3q)}(1,\widetilde\pi_g\times\pi_w)}.                       \tag{2}
$$
These two values are both at $s=2$ in the arithmetic normalization. The factor at $3$ is a $p$-unit with residue $2/3$. The factor $C_q$ includes the fixed archimedean and Eisenstein period normalization. In particular $C_q$ times the displayed $L$-ratio is algebraic, and its valuation is $1+v_p(H^\#_g/\mathcal P_g)$, including infinity for zero. No valuation of a complex period alone is used.

## A reference nonzero on each eigenform

Set $D=(2\pi i)^{-1}d/dz$. For $t\mid\operatorname{rad}(N)$ put $d=N/t$, $c_d=\mu(t)/(t^2d)$, and define
$$
 P_d=Dw-\frac{pd}{12}E_2(pd z)w,\qquad
 P_d^*=pV_pDw-\frac d{12}E_2(dz)V_pw,\qquad
 \mathcal P=\sum_d c_dP_d,\quad \mathcal P^*=\sum_dc_dP_d^*.
 \tag{3}
$$
These are holomorphic cusp forms of the claimed level. Indeed apply the Serre derivative to $w$ or $V_pw$ and use the holomorphic weight-two difference $E_2(z)-mE_2(mz)$. Their $p$-integrality follows from the Fourier expansions and the fixed denominators. Since $Uw=V_pw$ and $UE_2=(p+1)E_2-pV_pE_2$, termwise
$$
 UP_d=pP_d^*,\qquad UP_d^*=-P_d+(p+1)(Dw-dE_2(dz)w/12).
$$
The last parenthesized vector has level $N$ and has zero $e$ projection. Moreover $\overline{\mathcal P}=c\,\Theta w$, where $c=N^{-1}\prod_{\ell\mid N}(1-1/\ell)$ is a unit. The weight-three level-$Np$ and tame weight-$(p+2)$ Hecke actions here agree modulo $p$ as in the four-dimensional calculation. Therefore $e\mathcal P=\mathcal P\bmod p$ in the sense of equal reductions. At both $\alpha^2=-p$, $e(\mathcal P-\alpha\mathcal P^*)$ is primitive after extension of scalars and is a $U=\alpha$ vector.

To compute its characteristic-zero support write $E_2^*(z)=E_2(z)-3/(\pi y)$ with $y=\operatorname{Im} z$. The Maass raising of $w$ is $Dw-w/(4\pi y)$ and is orthogonal to a holomorphic cusp form $g$ by integration by parts. Thus the Petersson coefficient of $P_d$ equals that of $-pd\,w E_2^*(pd z)/12$. For $L=Np$ the constant-one almost holomorphic Eisenstein series attached to the infinity cusp and weight two is
$$
 E_{2,L,\infty}=\prod_{\ell\mid L}(1-\ell^{-2})^{-1}
  \sum_{t\mid\operatorname{rad} L}\frac{\mu(t)}{t^2}E_2^*((L/t)z).
 \tag{4}
$$
For a proof impose primitivity on pairs $(c,b)$ with $L\mid c$ by Möbius inversion on their common divisor. In the unrestricted sum the condition on $c$ changes to $L/(L,t)\mid c'$. The Euler factors prime to $L$ give the Riemann zeta factor in the normalization of the level-one Eisenstein series. This argument first holds in the absolutely convergent real-analytic Eisenstein family and continues to weight two at its regular value. The terms in (4) with $p\mid t$ have level dividing $N$. Even with the nonholomorphic summand their product with $w$ pairs to zero by the trace of the $p$-new $g$ to level $N$. Consequently
$$
 \langle\mathcal P,g\rangle
 =-\frac p{12}\prod_{\ell\mid Np}(1-\ell^{-2})
             \langle w E_{2,Np,\infty},g\rangle .
 \tag{5}
$$
Unfolding at infinity gives the Dirichlet series with coefficients $\overline{a_n(g)}a_n(w)/n^2$. For index-normalized Petersson integrals the additional local volume at $p$ is $1/(p+1)$. This follows also from the compact model: the infinity section has value one on $B I$ on restriction to the maximal compact and zero elsewhere, where $I=K_0(p)$ has this measure. At $q$ the Dirichlet Euler factor is one. At $3$ it is $(1-\overline{a_3(g)}/9)^{-1}$: the ramified prime of $K$ squares to the principal ideal $(3)$, so its cubic anticyclotomic value is one and $a_{3^j}(w)=1$. Purity and the one-dimensional unramified constituent give $|a_3(g)|=3$, hence this factor is finite. At $p$ the odd terms vanish and $a_{p^{2j}}(w)=1$, giving $(1+p^{-3})^{-1}$, exactly the new local $L$-factor at the stated point. Off $3qp$, the series is $L^{(3qp)}(1,\widetilde\pi_g\times\pi_w)/\zeta^{(3qp)}(2)$, by the unramified Euler identity. The identities at the edge of convergence are obtained by continuation from the absolutely convergent unfolding. Shahidi's nonvanishing theorem on the line $\Re(s)=1$ applies to the two unitary cuspidal representations. There is no diagonal pole, since their archimedean weights differ. This proves $\mathcal P_g\ne0$ for each $g$. Strong multiplicity one and separation of finitely many characters in characteristic zero give cyclicity of $e\mathcal P$ under the characteristic-zero good Hecke algebra over the chosen local coefficient field on this primary block. The block need not contain the full global Galois orbit of each of its eigenforms. In particular each separate $U$-root reference above also meets every eigenline of that root.

[Shahidi, *On nonvanishing of $L$-functions*, theorem on p.462](https://www.math.purdue.edu/~fshahidi/articles/Shahidi%20%5B1980%2C%203pp%5D---On%20nonvanishing%20of%20L-functions.pdf)

## The fixed tame marking and the Steinberg prime of the numerator

Use the normalized local principal series $\operatorname{Ind}(1,\epsilon_v)$ for the Eisenstein input, with first inducing character trivial. Its spherical vector $v$ at an unramified place is one on the maximal compact. With this convention $V_{\ell^j}$ on a weight-one form corresponds to $\ell^{-j/2}$ times right translation by $\operatorname{diag}(\ell^{-j},1)$. If $k$ is integral invertible with lower row $(c,d)$ and $r=v_\ell(c)$, Iwasawa decomposition, using the size of the lower row $(c/\ell^j,d)$, gives
$$
     (V_{\ell^j}v)(k)=(\epsilon(\ell)/\ell)^{\max(j-r,0)}.             \tag{6}
$$
At $q$ we have $\epsilon(q)=1$. The difference in (1) is exactly the infinity cell $1_{BK_0(q^2)}$ in the compact model. At $3$ the local minimal vector is the infinity section at $K_0(3)$, with value $\epsilon_3(d)$ on that subgroup. For $V_9$ the primitive lower row of $(c/9,d)$ has first coordinate divisible by $3$ exactly when $v_3(c)\ge3$. In that case $d$ is a unit, the two absolute-value factors cancel, and the value is $\epsilon_3(d)$. Thus (1) gives the full infinity section at $M$ with precisely the prescribed right character. This also proves directly that it is a genuine fixed-level translate.

These old vectors keep the rank-zero reference in [the two-Eisenstein evaluation](../notes/2026-12-14-an-absolute-unit-in-the-original-six-period-matrix-from-the-supersingular-residue-pairing-and-two-genuine-weight-one-eisenstein-sections.md). Indeed $\langle W W^\#,f\rangle$ unfolds with both old Dirichlet factors equal to one because $f$ has zero bad-prime coefficients. Its good Rankin numerator is $L(f,1)L(f\otimes\epsilon,1)=L(f,1)^2\ne0$. The elementary good Dirichlet correction has $L(1,\epsilon)$ in the denominator, finite and nonzero. The fixed projection is algebraic and nonzero, hence a unit at all sufficiently large $p$ in the same boundary lattice argument. Meanwhile the pairing against $w$ in the boundary for the original $b=1$ lift still contains $L(f_\nu,1)=0$ for these fixed old tests. The change only specifies the previously free vector in this construction. It does not identify the new vector with three individually prescribed open balls.

For the moving numerator take Haar measure one on the maximal compact at $p$. By (6) at the inert prime, the section $V_pW$ restricted to that compact is
$$
       (1+p^{-1})\,1_{BI}-p^{-1}v .
$$
At the spherical summand the entire local functional is zero: the first fixed input $f$ and $v$ are both spherical and the Steinberg newvector has zero spherical average. On $I$, the other inputs have their new Whittaker values. Consequently the factor $(1+p^{-1})\operatorname{vol}(I)=1/p$ multiplies the actual Whittaker sum. Its odd terms are zero, while
$$
 a_{p^{2j}}(f)=(-p)^j,\qquad \overline{a_{p^{2j}}(g)}=(-p)^j .
$$
Thus this local factor including the section equals
$$
  \frac1p\sum_{j\ge0}p^{-2j}
     =\frac1p(1-p^{-2})^{-1}
     =\frac1pL_p(1/2,\widetilde\pi_g\times\pi_f).                    \tag{7}
$$
The computation uses both actual Steinberg roots. At $v\mid3q$ the infinity cell reduces the compact integration to $K_0(M_v)$; the characters of the integrand on this subgroup multiply to one. The remaining newform Dirichlet integrals each equal one because the positive $v$-power coefficients of $f$ vanish. The volumes and trace normalization are fixed and nonzero. The archimedean integrations for (5) and (7) use holomorphic inputs and the weight-three test; in the classical unfolding the common integral of $y\,e^{-4\pi n y}$ gives $\Gamma(2)/(4\pi n)^2$. The normalizations of the two fixed inducing Eisenstein series contribute fixed nonzero constants. This argument can be unfolded first where the Eisenstein family converges, then continued to the holomorphic weight-one value. The two inducing characters are globally distinct so the family here has no residual pole.

To track every factor depending on $p$, write $S=\{3,q,p\}$. The unramified Dirichlet series away from $S$ are respectively
$$
  \frac{L^S(1/2,\widetilde\pi_g\times\pi_f)}{L^S(1,\epsilon)},
  \qquad
  \frac{L^S(1,\widetilde\pi_g\times\pi_w)}{\zeta^S(2)}.
$$
This follows at each prime by multiplying the degree-four Satake series by the two-determinant Euler polynomial. In the numerator the unitary determinant product is $\epsilon$, in the reference it is $1$. On restoring the two moving local $L$-factors the section ratio from (5) and (7), up to the fixed $-12$, is
$$
 \frac{1/p}{p(1-p^{-2})/(p+1)}=\frac1{p-1}.
$$
Deleting $p$ from the auxiliary ratio $\zeta^{(3q)}(2)/L^{(3q)}(1,\epsilon)$ introduces the factor $(1-p^{-2})/(1+p^{-1})=(p-1)/p$. Their product is exactly $1/p$. This proves (2). Its coefficient $C_q$ consists solely of the indicated fixed volume, archimedean and Eisenstein normalizations, the factors at $3,q$ of (5), and $\zeta^{(3q)}(2)/L^{(3q)}(1,\epsilon)$. The numerator and reference are algebraic forms. Since $g$ occurs with multiplicity one, the ratio of their projected coordinates is algebraic, including the case of a zero numerator.

At $3$ the unramified inertia line remains a direct summand on reduction: the two inertia characters $1$ and $\epsilon_3$ are distinct and have prime-to-$p$ order. The normalized arithmetic Frobenius eigenvalue of $g$ on that line reduces to $3a_3(w)=3$. Complex conjugation of $g$ gives its quadratic twist by $\epsilon$ as a primitive eigenform, by equality of its good eigenvalues and strong multiplicity one. This twist has the same residual system. Thus $\overline{a_3(g)}\equiv3$ as well. The old factor in (2) is a unit; indeed $\overline{a_3(g)}/9=a_3(g)^{-1}$.

## An invariant algebra of half the dimension

Let $\mathcal A$ be the generic fiber of the good Hecke algebra on the block. Each eigenform occurs once, so $\mathcal A$ is finite étale and $a\mapsto a(e\mathcal P)$ identifies its regular module with the space by the cyclicity just proved. The operation $g\mapsto g^\epsilon$ taking the primitive twist preserves the level and the residual block: at $3$ it exchanges the unramified and ramified inertia lines in a conductor-one principal series, at $q$ it is unramified, and at $p$ it is the unramified quadratic twist of Steinberg. It has no fixed system as $a_p(g^\epsilon)=-a_p(g)$. It gives an involution $\iota$ on $\mathcal A$, rational over the coefficient base. On good Hecke generators it multiplies $T_\ell$ by $\epsilon(\ell)$. Both $\pi_f$ and $\pi_w$ are selftwists by $\epsilon$, coming by induction from $K$. Formula (2) therefore gives a single element of the invariant algebra:
$$
      t\in\mathcal A^\iota,\qquad
      (1-U_3^{-1})^{-1}eH^\#=t(e\mathcal P).                         \tag{8}
$$
This is an equality on all eigensystems at once. The factor on the left is an invertible endomorphism of the integral block. The two normalized ratios at $g$ and $g^\epsilon$ agree exactly, even at the ramified study prime. The algebra has the decomposition $\mathcal A=\mathcal A^\iota\oplus U_p\mathcal A^\iota$, since $U_p$ is invertible in characteristic zero and $\iota(U_p)=-U_p$. In the clean case $\mathcal A^\iota$ has dimension two. With $K_1^\#$ denoting the same tame trace of $(V_pf)W^\#$, the exact relations $U_pK_1^\#=H^\#$ and $U_p\mathcal P^*=-\mathcal P$ on $e$ give
$$
     (1-U_3^{-1})^{-1}eK_1^\#=-t(e\mathcal P^*).                     \tag{9}
$$
Both values of $t$ in (8) and (9) on these integral vectors are integral. The rational cyclicity has a genuine lattice limitation. The reductions of the good Hecke translates of $e\mathcal P$ span just $k\Theta w$ since $\Theta w$ is an eigenform. The bad operators preserve this same line: $U_q$ vanishes, $U_3$ acts by $3$, and $U_p$ vanishes, by the coefficient recursions for $w$. Thus in the clean unramified coefficient lattice the cyclic sublattice has a cokernel with three nonzero elementary divisors. A componentwise nonzero reference in (2) cannot alone give an integral bound for the marked numerator.

## The four semistable local invariants

Independently every $g$ above satisfies, with $v_p(p)=1$,
$$
                v_p(\mathcal L_g-1)>1/2.                              \tag{10}
$$
Here $\mathcal L_g$ is the Fontaine--Mazur invariant in the semistable normalization of Chitrao and Ghate. Twist locally by an unramified unit character so that its Steinberg eigenvalue becomes their chosen $+\sqrt p$. Such a scalar twist changes neither the monodromy filtration parameter nor the two filtered basis-line coordinates defining $\mathcal L_g$. The normalized residual representation is still a scalar unramified twist of $\omega_{\rm cyc}\sigma$ at $p$. On division by $\omega_{\rm cyc}$ its inertia is trivial and Frobenius has trace zero (a reflection in $\sigma$), also for the scalar twist. In Theorem 1.1 of Chitrao--Ghate take $r=1$. Their two harmonic numbers are $0$ and $1$. The branch below $v_p(\mathcal L_g-1)=1/2$ is irreducible and so is excluded. In the remaining branch the residual characters are $\omega_{\rm cyc}\mu_\lambda$ and $\omega_{\rm cyc}\mu_{\lambda^{-1}}$, with sum of unramified eigenvalues the residue of $-(\mathcal L_g-1)/\sqrt p$. Trace zero makes that residue zero, giving the strict inequality, including $\mathcal L_g=1$. This proves that the local invariant of each individual root is a unit. A positive valuation of the original ratio in (2) still depends on the central Rankin value, the integral lattice in (8), or both.

[Chitrao and Ghate, *Reductions of semi-stable representations using the Iwahori mod p Local Langlands Correspondence*, Theorem 1.1 and footnote 1, p.2](https://arxiv.org/pdf/2311.03740)
