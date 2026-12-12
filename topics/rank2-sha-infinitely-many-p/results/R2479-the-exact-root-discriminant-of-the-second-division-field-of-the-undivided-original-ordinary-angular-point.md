# R2479 — The exact root discriminant of the second division field of the undivided original ordinary angular point

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-exact-root-discriminant-of-the-second-division-field-of-the-undivided-original-ordinary-angular-point.md)。以下保留全部证明正文。

# The exact root discriminant of the second division field of the undivided original ordinary angular point

Use the fixed old Galois field $F$, the strong split study prime $r=\alpha\rho$ (as ideals), $E_1:y^2=x^3+1$, and the conductor-$r$ orbit field $F_1$ of the [local commutator test](../notes/2026-12-12-an-inert-frobenius-test-for-the-original-ordinary-degree-two-using-the-local-commutator.md). In particular $r$ splits completely in $F$. Fix the original coefficient embedding throughout. Let $U_1=e_1\sum_i d_i(v_*)f_i(P_{\zeta_r})$ be the undivided actual exponent-one $\alpha$-primary point of the $225$ differential. Put
$$
             B_r=F(E_1[r^2]),\qquad M_r=B_r([\alpha^2]^{-1}U_1).
$$
The latter denotes the splitting field over $B_r$ of its second $\alpha$-division torsor. Use any point representative of its class in $E_1(F_1)/[\alpha^2]$; this quotient agrees with that of the $\alpha$-primary completion. Translation by a divisible representative changes no field. The ratio description gives $F_1\subset B_r$. The extension $M_r/B_r$ is cyclic of order dividing $r^2$. It is Galois over $F$ in the sense that $M_r/F$ is Galois: $G_F$ sends the original projected class to a unit scalar multiple in the finite primary module.

At each place $v$ of $F$ over $\alpha$ let $k_v$ be the $\alpha$-division depth of $U_1$ over the local tame field $L=(F_1)_v$. This field is totally tamely ramified of degree $e=r-1$ over $F_v=\mathbf Q_r$ and has one place above $v$. Write $n_0,n_1$ for the numbers of such $v$ with $k_v=0,1$. The other places over $\alpha$ are allowed any depth at least two, including infinity. The coefficient embedding defining the *global point* stays fixed as the local place varies.

**Theorem.** Write $\operatorname{rd}$ for the absolute root discriminant. Then
$$
 \log\frac{\operatorname{rd}(M_r)}{\operatorname{rd}(B_r)}
       =\frac{\log r}{[F:\mathbf Q]}
             \left\{(1+r^{-2})n_0+r^{-1}n_1\right\}.               \tag{1}
$$
At the original marked place $v_*$ one has $k_{v_*}\ge1$. Its contribution to (1) is precisely $\log r/(r[F:\mathbf Q])$ if the genuine ordinary degree is $\lambda_r=2$ and zero if $\lambda_r>2$. More explicitly, for any prime $\mathfrak P$ of $B_r$ above $v_*$,
$$
 \frac{v_{\mathfrak P}(\mathfrak d_{M_r/B_r})}{[M_r:B_r]}
  =
 \begin{cases}
         r-1,&\lambda_r=2,\\
         0,&\lambda_r>2.
 \end{cases}                                                       \tag{2}
$$
Here $\mathfrak d$ is the relative discriminant ideal. The first case has cyclic local degree $r$, is totally ramified and has unique upper and lower break $r-1$. The second case is completely split locally. For large $r$ the absolute number in (1) determines $n_0$ and $n_1$ separately since both counts are bounded by the fixed degree of $F$. Formula (2) refers to the originally prescribed place even if other old embeddings have different depths.

## Ramification outside the chosen CM prime

All primes outside $r$ are unramified in $M_r/B_r$. Indeed $E_1$ has potentially good reduction everywhere. Over its torsion field $B_r$ at a place of residue characteristic different from $r$, the finite inertia action on $T_rE_1$ is trivial modulo $r^2$. The principal congruence subgroup there is torsion-free for large $r$, so the reduction is good by the Néron–Ogg–Shafarevich criterion. Prime-to-residue-characteristic division on the good elliptic scheme is étale and properness extends the point to the integers. This gives the claim. At any place of $F$ over $\rho$ the $\alpha$-primary point completion over $F_1$ is zero. The residue field is $\mathbf F_r$ since this ratio extension is totally ramified, and $r\nmid\#E_1(\mathbf F_r)$ by Hasse and the rational three-torsion. The $\alpha$ endomorphism acts invertibly on the formal group there. Hence $M_r/B_r$ is completely split at every place over $\rho$.

At every $v\mid\alpha$ the logarithm identifies the connected point group over $L$ isometrically with its maximal ideal for $v_L(r)=e$. The boundary at valuation one and the tame eigenspaces are proved in the local commutator test. Thus the exponent-one point after maximal local division has formal coordinate of valuation one, whenever it is nonzero. At $v_*$ the exact Abel formula gives $k_{v_*}=1$ when $\lambda_r=2$ and $k_{v_*}\ge2$ otherwise.

## Two cyclic first-level fields

For a fixed $v\mid\alpha$, let $C$ be the completion of $B_r$ above it. Write $L'$ for the maximal unramified subextension of $C/L$. The residual connected character is equal on $G_L$ to the nontrivial unramified $\bar\Psi_\rho$ by the tame ratio. The first $\alpha$-torsion is rational over $L'$. The inertia on the connected line over $\mathbf Q_r$ is full cyclotomic inertia, and the étale line is unramified. Hence $C/L'$ is cyclic, totally ramified of degree $r$, and is obtained by dividing a primitive first $\alpha$-torsion point by $\alpha$. Also $C/L$ is abelian, by CM.

Let $W$ be a local connected point over $L$ with formal coordinate of valuation one. Let $C_W/L'$ be obtained by a first $\alpha$-division of $W$. Its degree is $r$ and it is totally ramified: the distinguished Weierstrass polynomial of $[\alpha]t-t(W)$ is Eisenstein of degree $r$. Here $[\alpha]$ reduces to a height-one isogeny with leading degree $r$. The primitive $\alpha$-torsion formal parameters have $L'$-valuation one, by the same Newton polygon. In the normalization of $C_W$ the division-point parameter is a uniformizer, and its conjugate differs from it by a quantity of valuation $r$, because formal translation by nonzero first torsion has that valuation. Thus $C_W/L'$ is cyclic with unique break $e=r-1$. Applying the same argument to division of a primitive first torsion point gives this break also for $C/L'$.

These two fields are distinct. In fact conjugation by $G_L$ on the translation line $\operatorname{Gal}(C_W/L')$ has the nontrivial character $\bar\Psi_\alpha$ since $W$ is defined over $L$. On the group $\operatorname{Gal}(C/L')$ it is trivial. Their compositum therefore has elementary abelian group of rank two over $L'$. The two quotient lines both have break $e$. Its upper groups for $0\le u\le e$ surject onto each line by the upper-numbering quotient theorem. Since they are stable under conjugation from $G_L$ and the two characters differ, they are the full rank-two group until $e$, and vanish after $e$. In particular the union is totally ramified and the break for $CC_W/C$ is still $e$, by lower numbering on a subgroup.

If $k_v=1$, write $U_1=[\alpha]W$ locally, with $W$ as above. Over $C$ the desired field is precisely $CC_W$, since all second torsion is rational in $C$. Its local different exponent is $r(r-1)$. If $k_v\ge2$, every second division is already rational over $C$.

## The primitive case and its second break

Suppose $k_v=0$ and write $U=U_1$ locally. Let $X$ be a second $\alpha$-division of $U$ and $H=C(X)$. The group of $H/C$ is cyclic of order $r^2$ and equals inertia. Indeed the local closed commutator of $G_L$ fixes the abelian field $C$, lies in inertia, and reads a unit on the first Kummer map for the primitive point, by the local commutator test. Its second-level image is a subgroup of the cyclic translation group which is surjective modulo $r$, hence is the full group. Thus $H/L'$ has degree $r^3$ and is totally ramified.

The formal parameter of $X$ generates a degree-$r^2$ Eisenstein extension $L'(X)/L'$: apply Weierstrass preparation to $[\alpha^2]t-t(U)$ with $v_{L'}(t(U))=1$. It is a uniformizer. The derivative of the isogeny on formal parameters at $X$ is $\alpha^2$ times a unit by the invariant differential. The distinguished polynomial has the same derivative valuation there, since the other factor is a unit. The different exponent is therefore
$$
                     2e r^2 .                                     \tag{3}
$$
The stabilizer of $X$ in $G=\operatorname{Gal}(H/L')$ has order $r$ and maps isomorphically onto $\operatorname{Gal}(C/L')$. Thus $G$ is the semidirect product of the cyclic translation group of order $r^2$ and the order-$r$ torsion action by a generator of $1+r\mathbf Z/r^2$. The subgroup $Z$ of translations by multiples of $r$ is its center and its Frattini subgroup. The quotient by $Z$ gives the two first-level cyclic fields just examined, one from $U$ and one from torsion. Hence the upper ramification groups are all of $G$ up to $e$ by the Frattini property, and after $e$ they are contained in $Z$. Denote their last break by $t$, taking $t=e$ if there were no further jump.

The permutation representation on the $r^2$ roots has invariant dimension one under $G$ and dimension $r$ under $Z$. Its Artin conductor equals the discriminant exponent of $L'(X)/L'$. The upper-numbering conductor formula and (3) give
$$
          (1+e)(r^2-1)+(t-e)(r^2-r)=2er^2,\qquad t=2e.             \tag{4}
$$
These are the standard conductor and discriminant formulas for a permutation representation, as in Serre, *Local Fields*, Chapters IV and VI. Over $C$ the first upper break is $e$, and the second is $\psi_{C/L'}(2e)=e+re=r^2-1$, by the change of upper numbering in a tower. Of the characters of the cyclic group of order $r^2$, exactly $r-1$ have conductor $r$ and exactly $r^2-r$ have conductor $r^2$. Thus the local different exponent is
$$
              (r-1)r+(r^2-r)r^2=r(r-1)(r^2+1).                    \tag{5}
$$

## The global sum

At each $\mathfrak P$ over $v\mid\alpha$ the relative discriminant exponent divided by $[M_r:B_r]$ equals the local different exponent divided by the local ramification index. This follows from the factorization of the discriminant in a Galois extension. The results are respectively
$$
          \frac{(r-1)(r^2+1)}{r},\qquad r-1,\qquad 0
$$
at depths zero, one, and at least two. They are constant above a fixed place $v$ since $M_r/F$ is Galois. The absolute ramification index of $C/\mathbf Q_r$ is $r(r-1)$, and $F_v=\mathbf Q_r$. Therefore the sum of the residue degrees of the $\mathfrak P$ over $v$ is $[B_r:F]/(r(r-1))$. Taking the absolute norm of the relative discriminant and dividing its logarithm by $[M_r:\mathbf Q]$ gives (1) and (2). An infinitude statement for $r$ requires forcing the contribution of the original $v_*$ for infinitely many distinct $r$.
