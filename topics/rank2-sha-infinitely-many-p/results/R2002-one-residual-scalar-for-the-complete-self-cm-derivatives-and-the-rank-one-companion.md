# R2002 — One residual scalar for the complete self-CM derivatives and the rank-one companion

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-residual-scalar-for-the-complete-self-cm-derivatives-and-the-rank-one-companion.md)。以下保留全部证明正文。

# One residual scalar for the complete self-CM derivatives and the rank-one companion

Keep the notation of [the alternating cubic packet](../notes/2026-12-11-two-cubic-twists-alternate-on-the-self-cm-orbit-and-the-exact-parity-of-the-nontorsion-old-sums.md), R1996. In particular
$$
      K=\mathbf Q(\lambda),\quad\lambda=\sqrt{-3},\quad
        A:\ y^2=x^3+225,\qquad B:\ y^2=x^3+2025 .
$$
Use the same old marked orbit, isomorphisms, generators and Kummer classes. Write $\beta_r=\kappa_{1,r}$ and $\gamma_{rs}=\kappa_{2,rs}$ for distinct auxiliary primes. Put
$$
      R=\mathcal O_K/p,\qquad
           S=\operatorname{Sel}_p(A/\mathbf Q),\qquad
           W=\operatorname{Sel}_p(A/K)=S\otimes_{\mathbf F_p}R .
$$
The last equality uses that the invariant part is restriction from $\mathbf Q$ and that multiplication by $\lambda$ identifies it with the anti-invariant part. It holds also at split $p$. Take $p$ sufficiently large throughout, avoiding only fixed primes.

Choose independent rational points $P_1,P_2$ of $A$ once and for all. We construct a single scalar $c_p\in\mathbf F_p$ for the entire family. For each auxiliary, a row $L_r$ on $S$ will use the actual finite values on $A$ and the single fixed rational point
$$
                                Q=(-9,36)\in B(\mathbf Q).
$$
For one fixed $\xi\in K^\times$ depending only on the old test,
$$
          \boxed{\quad
          \beta_r=\xi\, c_p
                  \bigl(L_r(P_1)P_2-L_r(P_2)P_1\bigr).
                    \quad}                                      \tag{1}
$$
The rows in (1) span $S^*$, even after deleting an arbitrary finite list of auxiliary primes. We also prove that $c_p=0$ if and only if **all** $\gamma_{rs}$ vanish. This uses the particular rank-one companion and the genuine three-factor continuation. Nonvanishing of $c_p$ for infinitely many $p$ remains open in this calculation.

## 1. A direct rank-one verification

The conductor of $B$ is $24300$. The only local computation different from $A$ is at three. There $v_3(2025)=4$, the discriminant has valuation eleven, and the equation is minimal since that valuation is below twelve. Tate's algorithm gives type $\mathrm{IV}^*$. In the triple-root step the cubic reduces to $x^3$, and the following quadratic is $y^2-25\bmod3$, with distinct roots. The seven geometric components give conductor exponent $11+1-7=5$. The global sign is $-1$ by Section 1 of R1996.

We include a short lower bound for the central derivative so that no numerical analytic rank table is needed. Write $a_n$ for the normalized newform coefficients of $B$ and
$$
       h=2\pi/\sqrt{24300},\qquad
                 E_1(x)=\int_x^\infty e^{-t}\,\frac{dt}{t}.
$$
Splitting the Mellin integral at the Fricke fixed point and differentiating with the negative functional sign gives
$$
                  L'(B,1)=2\sum_{n\ge1}\frac{a_n}{n}E_1(hn).
                                                                  \tag{2}
$$
For example after $y\mapsto y/\sqrt{24300}$ the differentiated integral on $y\ge1$ uses $2\log y$, and integration by parts of each exponential gives (2).

We have $0.04<h<0.041$. For the elementary estimates use
$$
  -\gamma-\log x\le E_1(x)\le-\gamma-\log x+x,\qquad
               E_1(x)\le e^{-x}/x ,
$$
where $\gamma$ is Euler's constant. The first pair follows by integrating $(1-e^{-t})/t$ from zero to $x$. The first summand of (2) before the factor two is greater than $2.60$. At $2,3,5$ the local factors are one, and CM gives $a_n=0$ unless $n\equiv1\bmod3$. In the range $2\le n\le42$ only $7,13,19,31,37$ remain. Each is prime. By $|a_n|\le2\sqrt n$, successive upper bounds for the absolute values of these five terms before doubling are
$$
                         0.78,\quad0.34,\quad0.22,\quad
                         0.09,\quad0.06.
$$
For clarity, the first three use $\gamma>0.57$ and
$-\log(0.28)<1.28,\ -\log(0.52)<0.66,\ -\log(0.76)<0.28$.
The last two use $e^{-1.24}<0.30,\ e^{-1.48}<0.23$. For the lower bound at one use $\gamma<0.58,\ -\log(0.041)>3.18$. These bounds follow for instance by the positive exponential series with its geometric remainder and the harmonic sum bounds for Euler's constant.

For the tail use $|a_n|\le d(n)\sqrt n$, $d(n)\le2\sqrt n$, and $n\equiv1\bmod6$. Its absolute value is at most
$$
           \frac{2e^{-1.72}}{1.72(1-e^{-0.24})}<1,
$$
using $e^{-1.72}<0.18$ and $e^{-0.24}<0.79$. The five displayed bounds plus one are less than $2.60$. Hence $L'(B,1)>0$. Gross–Zagier and Kolyvagin give rank one and finite Tate–Shafarevich group, for example in the form stated in [W. Zhang, Theorem 1.4](https://math.mit.edu/~wz2113/math/online/CDM2013%20final.pdf).

The point $Q$ is nontorsion. The good inert primes eleven and seventeen give group orders twelve and eighteen. Reduction bounds rational torsion by their greatest common divisor, six, using the other prime for each residue characteristic. There is no rational two-torsion since $2025$ is not a cube. The point is not of order three by the division polynomial $3x(x^3+4\cdot2025)$. Thus after a fixed finite exclusion
$$
                 \operatorname{Sel}_p(B/K)=R\,Q
$$
by the same conjugation argument as for $W$.

## 2. The genuine rows

The zero-factor $B$ class is zero by (16) of R1996, since the rational rank of $A$ is two. Formula (14) there gives zero singular value of every $\beta_r$ at $r$. Hence $\beta_r\in W$.

For each auxiliary $r$, choose a place with $\bar u\in\mathbf F_r$. This is possible because cubing is bijective on $\mathbf F_r^\times$. At this place the isomorphism $\tau_{d_{2,r}}$ of R1996 is defined over $\mathbf F_r$. Use the singular coordinate $H^1_s(K_r,B[p])\simeq B[p]$ by the same inertia generator as in (14), and use evaluation at arithmetic $r^2$-Frobenius for the finite coordinates. Write
$$
          a_r(z)=\operatorname{loc}_{r,f}z,\qquad
                             b_r=\operatorname{loc}_{r,f}Q.
$$
For rational points this means precisely $-[(r+1)/p]$ times their reductions. Let $\langle\, ,\,\rangle_r$ denote the local Tate pairing of the singular and finite coordinates, with the singular one first. Define $L_r$ on $S$ by
$$
              L_r(z)=\big\langle
                     \tau_{d_{2,r}}F_r a_r(z),\ [\lambda]b_r
                                  \big\rangle_r,                 \tag{3}
$$
where $F_r$ is arithmetic Frobenius on the reduced curves. This definition retains the local generator unit of the singular comparison.

These coordinate pairings are nonzero scalar multiples of the Weil pairing after identifying its value group with $\mathbf F_p$. Indeed $V=B[p]$ is trivial on the local Galois group of $K_r$, and so is $\mu_p$. The local cup product on $H^1(K_r,\mathbf F_p)\otimes V$ separates into the scalar cup product and the Weil pairing. The unramified and tame coordinates give a perfect scalar pairing. For $z\in S$, its value is in the positive Frobenius line. The same holds for $b_r$, and $\tau_{d_{2,r}}F_r$ takes positive line to positive line. Multiplication by $\lambda$ takes the latter to the negative line. It follows that (3) is nonzero exactly when both $a_r(z)$ and $b_r$ are nonzero.

In particular the rows outside every finite set span $S^*$. For a nonzero $z\in S$ the simultaneous rational Chebotarev argument in Section 7 of R1996 detects $z$ and $Q$ at one fresh prime. The place with the indicated cube root can be used simultaneously since the prescribed complex conjugation on $H_c$ fixes the real $u$.

Extend $L_r$ by $R$-linearity to $W$. To see the exact relation to both rational coordinates, put $z=x+[\lambda]y$ with $x,y\in S$, and $v=v_0+v_1\lambda\in R$. Complex multiplication conjugates through the Frobenius in (3), and its adjoint for the Weil pairing is its conjugate. Thus
$$
 \begin{split}
   \big\langle\tau_{d_{2,r}}F_r a_r(z),[v]b_r\big\rangle_r
             &=v_1L_r(x)+v_0L_r(y)\\
             &=\operatorname{coeff}_\lambda\bigl(vL_r(z)\bigr),
 \end{split}                                                       \tag{4}
$$
where the last line extracts the $\lambda$-coefficient in the basis $1,\lambda$. For instance the $-\lambda$ on the first argument contributed by $y$ moves to $+\lambda$ on the second. Pairing two positive lines gives zero. As $v$ varies, (4) detects both coordinates also at split $p$.

## 3. The alternating map on the actual rational Selmer space

Apply global reciprocity to $\gamma_{rs}$ paired with $[v]Q$ for every $v\in R$. Only $r,s$ can contribute, by the local conditions. Formula (14) of R1996 and (4) give
$$
                      L_r(\beta_s)+L_s(\beta_r)=0
                                          \qquad(r\ne s).       \tag{5}
$$
This is an identity with the actual chosen generators and the actual marked classes. There is no independent choice of an angular normalization for each pair.

The assignments $L_r\mapsto\beta_r$ define a well-defined $R$-linear map
$$
                            D:W^\vee\longrightarrow W.
$$
Indeed for any finite relation $\sum c_rL_r=0$, test the vector $\sum c_r\beta_r$ against all $L_s$ outside its support. Equation (5) gives zero, and those remaining rows span. The same spanning property outside a single prime extends (5) to a skew relation on all pairs of arguments, hence $D$ is alternating since two is a unit. Thus $D$ is an element of $\bigwedge_R^2W$.

If $\dim S>2$, (17) of R1996 gives $\beta_r=0$ for every $r$. If $\dim S=2$, $P_1,P_2$ are a basis of $S$ outside a fixed finite set of primes by their independence and the rational rank. Consequently there is always one $\theta_p\in R$ such that
$$
                 \beta_r=\theta_p
                  \bigl(L_r(P_1)P_2-L_r(P_2)P_1\bigr)
                                                    \quad\forall r . \tag{6}
$$
In particular the dependence on the two simultaneous rational reductions in (3) is forced by reciprocity.

## 4. A fixed conjugation line, including split study primes

We determine the coefficient field of (6). In the notation of Sections 3–4 of R1996 let $J=\operatorname{diag}(-1,1)$ at the old primes and identity away from them. It acts on the reference period basis $(-\lambda,1)$ by complex conjugation of its two entries. Let $Z=Z_1$, and let $Z^\iota$ be the conjugate morphism.

We claim that in the rational homomorphism space of the fixed old modular curve to $A$, with all cusps sent to zero,
$$
                              R(J)Z^\iota=mZ                   \tag{7}
$$
for a single $m\in K^\times$ with $m\bar m=1$. The action $R(J)$ means precomposition by the change of basis. Indeed $t_1$ is real, and conjugation replaces the cubic coefficients in (4) of R1996 by their inverses. The identity
$Jm(t)=m(\bar t)J$ for the multiplication matrices there and the substitution $t\mapsto\bar t$ restore the original cubic projection. Consequently on differentials both sides before the scalar use the same local torus characters. The two test paths are related by $J$ and the places away from the old ones are untouched. By local torus multiplicity one and compactness modulo the center at all three old places, the projected local lines are one-dimensional. The two nonzero differentials are therefore proportional on the **full** old curve.

Here the proportionality is a CM scalar even though it was first obtained on complex differentials. On any component with nonconstant $Z$, the homomorphism of its Jacobian onto $A$ has a right inverse up to isogeny. Composing this rational right inverse with the second homomorphism gives an element of $\operatorname{End}^0(A)=K$ with the prescribed scalar on the invariant differential. Subtracting it gives zero differential on every component. Clearing the fixed denominator, the constant on every component is zero since both maps vanish on every cusp. This proves (7). Conjugating again gives $m\bar m=1$, since $J$ is a rational change of ordered basis and $J^2=1$.

On the actual point $x_r$ the conjugated line is another line in the same inert torus orbit. Thus $x_r^\iota=x_r^\rho J$ for an auxiliary Artin translation $\rho$ fixing $H_c$. To verify this with the old basis retained, conjugate the reference basis as above and quotient by the conjugate auxiliary line. A local unit supported at $r$ carries the chosen line to the conjugate line. CM reciprocity for that unit preserves the transported old basis, and $J$ supplies exactly the change of the reference basis. The isomorphisms in $Z$ are defined over $H_c$. Equation (7) gives $Z(x_r)^\iota=m\,Z(x_r)^\rho$ up to its fixed denominator, which is invertible for the primes under consideration.

Conjugation inverts the auxiliary generator, so the first derivative changes sign modulo $p$. The Artin translation disappears on the invariant point quotient of (12) of R1996. Restricting the resulting Kummer identity and using injectivity therefore gives
$$
                                  \iota\beta_r=-m\beta_r .
$$
The rows and the two points in (6) are rational. Since the rows span, this forces $\bar\theta_p=-m\theta_p$. Choose
$$
       \xi=1-\bar m \quad (m\ne1),\qquad \xi=\lambda\quad(m=1).
$$
Then $\bar\xi=-m\xi$. Outside the fixed denominators and norm of $\xi$, it is a unit in $R$ and $\theta_p/\xi$ belongs to $R^{\iota}=\mathbf F_p$. This proves (1). In particular a nonzero coefficient in (6) is a unit even for split $p$. Proportionality on only one of the CM eigenspaces would not have given that conclusion.

## 5. The equivalence with the full two-factor system

We use a local observation valid for either curve. At $r\mid n$, if the singular value of $\kappa_{i,n}$ vanishes, its whole localization is zero. In fact restriction to the completion of $H_{cn}$ is represented by the Kummer point of the derivative. On reduction at $r$ all the $r$ quotients in a transported orbit coincide, and their derivative weights sum to $r(r+1)/2$, divisible by $p$. Thus the reduced point lies in $p$ times the reduced group and the entire local point is divisible by $p$, since the residue characteristic differs from $p$. The extension from $K_r$ is totally ramified by the principal splitting at the other conductors and the degree at the fresh factor. Restriction therefore detects an unramified class, proving the assertion.

If $c_p=0$, every $\beta_r$ is zero. The finite–singular rule puts $\gamma_{rs}$ in the finite Selmer space $R Q$, and it is strict at both rows by the last observation. If either $b_r$ or $b_s$ is nonzero, the corresponding finite value and its $\lambda$-multiple are independent. Hence $\gamma_{rs}=0$.

To include the remaining pairs suppose $\gamma_{rs}\ne0$. Choose a fresh $t$ detecting $Q$ and a fixed nonzero rational $A$ class in $S$. Then $\gamma_{rt}=\gamma_{st}=0$ by the preceding paragraph. The class $\kappa_{1,rst}$ has zero singular values at $r,s$. At $t$ its singular value is nonzero by (14) of R1996, because evaluation on the free $R$-line $R Q$ is injective at $t$. The chosen rational class and its multiple by $\lambda$ have finite values at $t$ spanning the full local space on $A$. Pairing with one of them contradicts global reciprocity, since the other places have no contribution. This proves that every $\gamma_{rs}$ is zero.

Conversely suppose some $\beta_r\ne0$. The detection argument of Section 7 of R1996 gives infinitely many fresh $s$ at which it has nonzero finite value. The singular value at $s$ of $\gamma_{rs}$ is nonzero by (14) there. We have proved
$$
   c_p\ne0
      \quad\Longleftrightarrow\quad
          \text{some }\beta_r\ne0
      \quad\Longleftrightarrow\quad
          \text{some }\gamma_{rs}\ne0 .                         \tag{8}
$$

For example if $c_p\ne0$, all primes detecting $Q$ and either one of $P_1,P_2$ give nonzero $\beta_r$. For a pair the singular value at $s$ is nonzero exactly when $b_r\ne0$ and the two rational rows of $A$ at $r,s$, restricted to the plane of $P_1,P_2$, are independent. In this last assertion each row is the finite value with its one-dimensional rational target identified with $\mathbf F_p$ by any nonzero coordinate. It follows from (1) and (14), since $L_r$ on this plane is a nonzero multiple of that rational row when $b_r\ne0$ and the row is nonzero.

The equivalence (8) concerns the complete alternating cubic system, with no individual-line freedom remaining. Its unknown scalar is defined by (1). This calculation does not identify it with the scalar of another Euler system, nor prove its nonvanishing for infinitely many $p$.
