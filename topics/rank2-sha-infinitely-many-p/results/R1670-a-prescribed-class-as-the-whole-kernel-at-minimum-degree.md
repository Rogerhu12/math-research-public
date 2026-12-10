# R1670 — A prescribed class as the whole kernel over a minimum-degree field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-a-prescribed-primitive-shafarevich-class-as-the-entire-kernel-over-one-dihedral-ring-class-field-of-minimum-degree.md)。以下保留全部证明正文。

# A prescribed primitive Shafarevich class as the entire kernel over one dihedral ring class field of minimum degree

Let $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$. We first give an integral formula for the complete Heegner trace at several conductor primes. The formula includes every nonzero unit slope at finite $p$-power depth. In a rank-four Selmer group with a primitive cubic it identifies an individual original class with the entire restriction kernel for an explicit type of number field. Throughout $p>5$ is sufficiently large for the fixed curve and parametrization.

## The complete trace and its uniformizer Kummer class

Fix integers $b\ge1$, $v\ge0$ and $s\ge1$. Use one old cyclic ring class direction $D/F$ of degree $p^{v+b}$ and $s$ further cyclic directions $K_h/F$ of degree $p^b$. In this paper take distinct admissible conductor primes for all $s+1$ directions, with the indicated divisibilities of $\ell+1$. They are inert in both $F$ and the CM field. Write $L$ for the product field, $\sigma,\tau_h$ for its respective generators and $U$ for the full Heegner trace to $L$. The joint Galois group is their direct product and $N_\sigma U=N_{\tau_h}U=0$ in $M(L)=E(L)\otimes\mathbf Z_p$. The lower trace $U_b$ is its norm to the subfield in which the old direction too has order $p^b$. The fields have no $E[p]$, and the completed point lattices for their subfields are $p$-saturated.

Write $d=p^v$, $\beta=\sigma^d$, $z=\sigma-1$, $S_d=1+\cdots+\sigma^{d-1}$ (including the constant term). For any units $u_h\bmod p^b$ define $D_{\mathbf u}$ to be the fixed field of the independent elements $h_h=\tau_h\beta^{-u_h}$. This field is cyclic of degree $p^{v+b}$ over $F$, and contains the old degree-$d$ subfield $D_v$. Put $R_{\mathbf u}=\prod_h N_{h_h}U$ and let
$$
 A_{\mathbf u}=\ker\bigl(M(D_{\mathbf u})\xrightarrow{N_\beta}M(D_v)\bigr).
$$
Then the following is an integral point in $A_{\mathbf u}$:
$$
                 Q_{\mathbf u}=
             \frac{R_{\mathbf u}}{(\beta-1)^{s-1}z}.                  \tag{1}
$$
Its uniformizer Kummer class in the relative trace-kernel abelian variety
$\mathcal H_{\mathbf u}=\ker(\operatorname{Res}_{D_{\mathbf u}/F}E\to
\operatorname{Res}_{D_v/F}E)$ satisfies in $H^1(F,E[p^b])$
$$
              \partial_z Q_{\mathbf u}
                =(-1)^s\left(\prod_hu_h\right)
                         \kappa_{\ell_0\ell_1\cdots\ell_s,b}.          \tag{2}
$$
Here $\ell_0$ labels the old direction. On the right is the ordinary descent of the full product of the first Kolyvagin derivatives at precision $p^b$. Generators and signs use $D_1^{(g)}=\sum_{a=0}^{m-1}a g^a$, $(g-1)D_1^{(g)}=m-N_g$. The kernel $\mathcal H_{\mathbf u}[z]$ is the diagonal $E[p^b]$: in split coordinates a fixed tuple is constant, and the relative trace sums exactly $p^b$ of its coordinates. These conventions fix the scalar in (2).

For the proof use the Laurent polynomial quotients
$B_h=(N_{h_h}-N_{\tau_h})/(\beta-1)$ obtained by dividing each geometric difference. Since the shallow norms kill $U$, $R_{\mathbf u}=(\beta-1)^s\prod_hB_hU$. Thus $Q_{\mathbf u}=S_d\prod_h B_hU$ is integral in the old full norm-zero lattice over $L$. Its multiple $zQ_{\mathbf u}$ is killed by $N_\beta$; multiplication by $z$ is injective on the rational full old norm-zero space. Hence $N_\beta Q_{\mathbf u}=0$. On this relative kernel both $z$ and $\beta-1$ are injective, so invariance of $R_{\mathbf u}$ under the slope subgroup implies invariance of $Q_{\mathbf u}$. This proves (1).

Write $n=p^{v+b}$. On the full old norm-zero lattice, $D_1^{(\sigma)}=n/z$. The point $p^bQ_{\mathbf u}/z$ is integral: on the relative kernel the endomorphism $p^b/z$ is the product of $S_d$ and $D_1^{(\beta)}$. More precisely
$$
 \frac{p^bQ_{\mathbf u}}{z}
      = d^{-1}D_1^{(\sigma)} S_d \prod_h B_hU
      \equiv D_1^{(\sigma)}\prod_h B_hU \pmod {p^b M(L)} .          \tag{3}
$$
The exact difference is integral and divisible by $p^b$ because, on this lattice,
$D_1^{(\sigma)}(S_d-d)=n\sum_{r=0}^{d-1}(\sigma^r-1)/z$.
Likewise $D_1^{(\sigma)}(\beta-1)=nS_d$, so in (3) every occurrence of $\beta$ in $B_h$ can be replaced by $1$. The value at $1$ is $-u_hD_1^{(\tau_h)}$, by taking each Laurent derivative. Finally, modulo $p^b$ the coefficients of $D_1^{(\sigma)}$ are constant on residues modulo $p^b$. Thus the right member in (3) reduces to $(-1)^s(\prod u_h)D_1^{(\sigma_b)}\prod_hD_1^{(\tau_h)}U_b$, where $\sigma_b$ is the generator of the order-$p^b$ old quotient. This step retains its entire fiber trace. There is no constraint comparing $v$ with $b$.

In a split relative kernel, a division $zY=Q_{\mathbf u}$ has in each elliptic coordinate an ordinary $p^b$-division of the point on the left of (3), since the endomorphism identity $(p^b/z)z=p^b$ holds. On the diagonal kernel the coordinate map is the identity. Restricting the two Kummer classes in (2) to $L$ therefore gives identical classes by (3). Restriction is injective because $E(L)[p]=0$. This proves the full identity.

## Integral generation in a three-prime tower

Take $s=2$ and assume that the residual three-prime Kolyvagin class $X$ is nonzero and the genuine three-place switched residual Selmer group has total dimension one. Both conditions hold for the triples chosen below. In the three directions replace $b$ by $c=1,\ldots,b$, keeping $v$ fixed and using the compatible reductions of $u_1,u_2$. Denote the corresponding slope fields, points, groups and lattices by $D(c),R_c,Q_c,G_c,A_c$; put $D(0)=D_v$. Each field is contained in the next. The trace of $R_c$ to $D(c-1)$ equals $R_{c-1}$ for $c>1$: one can first trace the complete point down the three separate fields and then take the smaller slope trace. The product of the smaller kernel with the kernel of this trace is exactly the full subgroup fixing $D(c-1)$. The same trace relation holds for $Q_c$, by (1) and injectivity of the same factor $(\beta-1)z$ on the lower relative norm-zero lattice. In particular the coefficient $d$ in this factor stays fixed.

At level one $A_1$ is a torsion-free module over $\mathcal O_{v+1}=\mathbf Z_p[\zeta_{p^{v+1}}]$. The point $Q_1$ is primitive there, since (2) has nonzero residual class. Its cyclic orbit modulo $p$ thus has length $\varphi(p^{v+1})$ as a module in the nilpotent variable $z$. More generally $A_c$ is saturated in $M(D(c))$, and the inclusions of the field lattices preserve nonzero residues. The relative norm to $D(c-1)$ for $c>1$ is $z^{p^{v+c}-p^{v+c-1}}$ in $\mathbf F_p[G_c]$. Induction on $c$ using the nonzero lower residue yields the exact cyclic length
$$
           \dim_{\mathbf F_p}\mathbf F_p[G_c](Q_c\bmod p)
                             =p^{v+c}-p^v .                          \tag{4}
$$

For clarity the residual local conditions of every relative primitive layer
$H_c=\ker(\operatorname{Res}_{D(c)/F}E\to\operatorname{Res}_{D(c-1)/F}E)$ are the actual three transverse conditions. At the old prime the extension is totally ramified. At either other prime the decomposition group is its entire inertia of order $p^c$; the remaining individual ring class fields split there because that prime is rational inert and principal. Thus the old degree-$p^v$ field splits at this prime. On each of its $d$ blocks the reduction of the relative norm is multiplication by $p$, and $H_c(F_\ell)\otimes\mathbf Z_p$ has one $E[p]$ per block, permuted cyclically by $\sigma$ (when $v=0$ there is just one block). Its quotient by $z$ has size $p^2$. Over the ramified field of this slope all these points admit a $z$-division in the split relative kernel; in the two copies of $\mathcal O_{v+c}/p$ each is killed by $z^d$, and $\varphi(p^{v+c})-d\ge1$. At the old prime use one diagonal $E[p]$ and the same argument with one block. The inflation image from the ramified cyclic field in $H^1(F_\ell,E[p])$ has this same size, proving equality with the transverse condition. Away from the conductor one uses the ordinary finite condition, also at the study prime by the finite flat unramified descent of [the primitive-layer calculation](../notes/2026-12-10-the-primitive-layers-and-the-cyclic-integral-mordell-weil-lattice-in-deep-ring-class-fields-of-the-original-curve.md).

Each $H_c$ therefore has residual Selmer dimension one. For $c>1$, applying $\sigma^{p^{v+c-1}}-1$ to $Q_c\bmod p$ leaves a nonzero vector by (4), and gives a point of $H_c$; for $c=1$ use $Q_1$. Consequently each primitive layer has rank one over $\mathcal O_{v+c}$, and its entire usual primary group is zero. Since the rational decomposition of $A_c$ into the first $c$ primitive layers has total $\mathbf Z_p$-rank $p^{v+c}-p^v$, equation (4) and Nakayama prove
$$
     A_c=\bigl(\mathbf Z_p[G_c]/(N_{\langle\beta\rangle})\bigr)Q_c .
                                                                         \tag{5}
$$
The action on the generator is free over the indicated quotient by equality of integral ranks.

## One cyclic field for each prescribed original class

We give the application when $\operatorname{Sel}_p(E/\mathbf Q)$ has dimension four, the cubic scalar in [the full exponent and cubic calculation](../notes/2026-12-10-the-full-exponent-of-the-original-primary-group-from-the-rational-scalar-when-a-cubic-heegner-class-is-primitive.md) is a unit, and the original usual primary group is infinite. Its positive part over $F$ is then $(\mathbf Q_p/\mathbf Z_p)^2$. The negative twist has zero usual primary group at the retained primes. For each $b\ge1$ let $\xi\in\Sha(E/\mathbf Q)$ have exact order $p^b$. There exist three admissible primes and a cyclic ring class field $D/F$ of degree $p^b$, dihedral over $\mathbf Q$, such that
$$
 \ker\left(H^1(F,E)[p^\infty]\longrightarrow H^1(D,E)[p^\infty]\right)
                      =\langle\operatorname{res}_F\xi\rangle.        \tag{6}
$$
The equality holds with $\mathbf Q$ and any reflection subfield of $D$ in place of $F$ and $D$. The reflection subfield has degree $p^b$ over $\mathbf Q$, the smallest possible for any extension killing $\xi$ by restriction and corestriction.

Indeed choose a pair of admissible primes of depth at least $b$ whose positive rows on the rational Mordell–Weil plane are independent modulo $p$, and with primitive negative-twist localization. By (3) of the cited cubic calculation their positive strict plane over $\mathbf Z/p^b$ maps isomorphically to the original $\Sha[p^b]$. On this plane the map from the weighted third row to the cubic class is an alternating isomorphism with unit scalar. The cited row prescriptions allow the third row to be arbitrary on this summand, with the finite values of $T$ and of the normalized negative class $u_{12,b}$ both units (and specified in the normalization). Thus the triple can be chosen with cubic giving the prescribed primitive line of $\xi$. In particular the third positive row is nonzero on the strict plane modulo $p$. After switching the first two places the residual signs have dimensions two positive and one negative. The nonzero finite images of both signs at the third place reduce these dimensions to one positive and zero negative by the one-place self-dual Selmer comparison. This proves the hypotheses used in (4) and (5). All row choices may avoid any fixed finite set of other primes.

Use $v=0$, so that the full trace-kernel lattice $A=\ker N_{D/F}$ is the module of (5). The Kummer of its genuine generator $Q$ is the selected cubic up to a unit by (2). Over $D$ this Kummer becomes an ordinary elliptic Kummer by (3); its Weil–Châtelet class therefore vanishes there. Since $[F:\mathbf Q]=2$, the restriction of $\xi$ to $F$ still has exact order $p^b$. On the other hand inflation–restriction identifies the entire kernel on the left of (6) with the $p$-part of $H^1(\operatorname{Gal}(D/F),E(D))$. By cyclic cohomology and finite generation its completed form is $A/zM(D)$, a quotient of $A/zA=\mathbf Z/p^b$. The line already found has exactly this order. This proves (6), gives $zM(D)=zA$, and hence the integral splitting $M(D)=M(F)\oplus A$. If an original class restricts to zero over a reflection field then it vanishes over $D$ and belongs to the indicated line after restriction to $F$; restriction to $F$ is injective on these primary classes. Conversely the line already vanishes over $D$ and $[D:D^{\rm reflection}]=2$ is a $p$-adic unit. This proves the assertion over $\mathbf Q$.

For these same fields the full trace-kernel variety $\mathcal H_{\mathbf u}$ has zero usual $p$-primary group. At the three totally ramified primes the $z$-condition on its diagonal $E[p^b]$ is transverse. The relative trace there is the full norm, so reduction gives the diagonal $E[p^b]$; division over the split field uses the successive multiples in the $p^b$ coordinates, whose sum is zero since $\binom{p^b}{2}$ is divisible by $p^b$. At unramified places the $z$-condition is the original finite one, including the finite flat condition at $p$. Indeed the diagonal kernel scheme over the unramified integer ring is the original $E[p^b]$ and the finite flat Kummer sequence over the good abelian scheme identifies the local images. The switched conditions on $E[p^j]$ for $1\le j\le b$ are cartesian. At the ramified primes $E[p^b]$ is rational and the transverse condition is the kernel of restriction to the same totally ramified degree-$p^b$ field, with the finite and transverse coordinates separately identifiable at every precision. At all other good places use the ordinary Kummer condition; intersecting with a lower level is justified by the usual map to $H^1(F_v,E)$, and the fixed bad places are acyclic for the retained primes. The global $H^0(F,E[p^b])$ vanishes. The order of the switched Selmer group at precision $p^b$ is therefore at most $p^b$ by induction from its one-dimensional residual group. Its $z$-Kummer subgroup is already $A/zA=\mathbf Z/p^b$ by (5). Thus $\Sha(\mathcal H_{\mathbf u}/F)[z]=0$, which excludes every nonzero primary class: the order-$p$ subgroup of a nonzero primary group contains a nonzero vector killed by the nilpotent action of $z$ modulo $p$.

The splitting fields in (6) depend on the original class and on its order. Their existence describes the consequences of the infinite-primary branch for the actual curve under the stated cubic hypothesis.

## Prescribing an original Selmer vector, including a rational point

In the infinite-primary case above, (6) has a simultaneous norm counterpart. Fix any primitive $x$ in the positive original $p^b$-Selmer group $S_b$ and let $\xi$ be its image in the usual primary group. Write $p^c$ for the order of $\xi$, allowing $c=0$. One can choose three primes and an equal-depth field $D/F$ as above with
$$
 \begin{split}
  \ker\bigl(H^1(F,E)[p^\infty]\to H^1(D,E)[p^\infty]\bigr)
      &=\langle \operatorname{res}_F\xi\rangle,\\
  N_{D/F}M(D)/p^b M(F)
      &=\langle p^c\operatorname{res}_F x\rangle
                        \quad\text{in }M(F)/p^b .                    \tag{7}
 \end{split}
$$
Here the right side of the second line uses the inverse of the ordinary Kummer injection on its image: $p^cx$ maps to zero in the usual group. The two cyclic groups have orders $p^c$ and $p^{b-c}$. In particular every fixed primitive rational Mordell–Weil class $P\bmod p^b$ occurs as the complete norm line modulo $p^b$ while the original Weil–Châtelet primary group injects into that of the field. The rank, integral generation, and vanishing of the new usual groups proved above hold for these choices as well.

We first justify the required row choices when all three rows annihilate the same primitive rational point. The complete four-prime reciprocity formula (2) in the full exponent calculation uses the negative class with singular coordinates $+1,-1$. Its construction needs only the individual primitive localizations of $T$, by the negative two-place Poitou–Tate comparison. If the positive rows $L_i,L_j$ are independent modulo $p$ on $S_b$, their strict plane is a free summand of rank two. On this plane the varying weighted rows $t_h^{ij}L_h$ span its full dual by finite Kummer translation and an independent prescription on $T,u_{ij,b}$, including at fresh primes of any prescribed extra conductor depth. The proof of the alternating map from the four-prime relation therefore applies also when the two restrictions to the rational plane are dependent. Its expression has a scalar $C_{ij,b}$ relative to the same full volume form. To identify this scalar when $L_i$ is nonzero on the rational plane modulo $p$, take a further prime $h$ such that $(L_i,L_h)$ are independent already there, the three positive rows are independent on $S_b$ modulo $p$, and $t_h^{ij}$ is a unit. These are independent prescribed finite rows with a finite number of proper residual subspaces to avoid. Interchanging $j,h$ in the true three commuting derivatives, and using $t_h^{ij}=-t_j^{ih}$, identifies $C_{ij,b}=C_{ih,b}$ by cancellation of a primitive determinant. The latter is the previously established unit $C_b$. This extends the needed determinant formula without invoking any assertion about the quotient of the strict plane by rational points.

For the given $x$ its annihilator in $S_b^\vee$ is a free summand of rank three. Its residual image on the rational point plane is nonzero: a two-dimensional plane cannot lie in the line spanned by $x\bmod p$. Choose a basis of the annihilator with each row nonzero on that plane modulo $p$; over the residue field one can add a row with nonzero restriction to any basis row with zero restriction, then lift. Select the three primes with these rows, with primitive $T$ at each and unit $t_k^{ij}$ at the third. The unit scalar now gives precisely the line of $x$ from the three-prime derivative. Multiplication of a primitive lift by any fixed unit only changes its generator. Residual transverse comparison gives the one-dimensional group as before, since the new row is nonzero on the two-dimensional strict plane. Formula (2) identifies the uniformizer Kummer of $Q$ with a generator of the line of $x$.

We spell out the integral group calculation for $v=0$. The map
$$
    A/zA\xrightarrow{\partial_z}H^1(F,E[p^b])\longrightarrow H^1(F,E)
$$
is, up to sign, the natural projection to $A/zM(D)$ followed by cyclic inflation. To see this choose split coordinates indexed by $r\bmod p^b$, so that a point of $A$ is $(Q_r)$ with $Q_r=\sigma^rQ_0$ and a relative division satisfies $Y_{r+1}-Y_r=Q_r$. For a lift of $\sigma^t$, coordinate zero of its diagonal Kummer cocycle is
$gY_0-Y_0-\sum_{j=0}^{t-1}\sigma^jQ_0$, with the empty sum for $t=0$. After mapping into elliptic cohomology this is minus the inflated cyclic cocycle with generator value $Q_0$. One may check the calculation after reduction modulo $p^b$ on the finitely generated point lattices. Formula (5) makes $Q$ a generator of $A/zA$; its image has the exact order of $\xi$. This proves the first equality of (7).

The map $zM(D)/zA\to NM(D)/p^bM(F)$ sending $zY$ to $NY$ is an isomorphism. A change of $Y$ by an invariant changes its norm by $p^b M(F)$; a norm which is $p^b$ times a rational point allows one to subtract that point and enter $A$. The source is the subgroup generated by $p^cQ\bmod zA$. If $p^cQ=zY$, a division of $p^cQ$ in the norm-zero variety is obtained from the invariant tuple for $Y$ by subtracting the constant tuple given by an elliptic $p^b$-division of $NY$. Its diagonal Kummer is $-\operatorname{Kum}_{p^b}(NY)$. This proves the second equality in (7), including its exact line within the original Mordell–Weil group. For $c=0$ the norm claim over the degree-$p^b$ reflection subfield of $\mathbf Q$ also follows: average the norm-producing point with its reflection, using that $2$ is a unit and the target class is rational. Conversely every such reflection-invariant point gives the same trace by its cyclic conjugates in $D/F$.