# A signed Gaussian value for the first Kummer class of the physical Heegner divisor

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

把同一原CM首socle类写成两个指定几何CM除子的有号Gaussian Miller值。所有函数在特征零由整good-Hecke主除子和∞归一确定；其随辅助ℓ改变，不能偷用固定数Chebotarev断言非零。

Let $E=E_{137}$, $I=\mathbb Q(i)$, $k=\mathbb Q(\sqrt{-7})$, and $F=Ik(\sqrt d)$ for the fixed positive discriminant in the primitive genus comparison. Use the same varying prime $p\equiv11\bmod 56$, restricted as in that comparison, and the same proper $X=X_0(M)$, $M=Np^2$, $J=\mathrm{Pic}^0(X)$. Write $f,g$, $v$, $b_1$, $Q_0$, $Y_\chi$, $Q_\chi$ and $t_p$ as in G1--G4, H1--H3 and J1--J3. Thus $b_1=q_0\delta_{1,*}$, $b_1Y_\chi=\chi(\mathfrak p)Q_0$ up to fixed prime-to-$p$ torsion, and $P=t_pQ_\chi$ in the negative Mordell line. Set $y_0=\chi(\mathfrak p)Q_0$. All exclusions below when the auxiliary prime varies are permitted to depend on this varying prime.

**K1. Two prescribed geometric divisors.** Write $G=\operatorname{Gal}(F/\mathbb Q)$, and let $\xi=\chi_{-7}\chi_{-4}$. On $X$ use the actual automorphism $j:z\mapsto z-1/4$. It normalizes $\Gamma_0(M)$: for an integral matrix of this group $16\mid c$ and $a\equiv d\bmod4$, so its conjugate is again integral with lower left entry divisible by $M$. It fixes the cusp $\infty$ and is defined over $I$ by the $q$-expansion principle. Its conjugate by the nontrivial automorphism of $I$ is $j^{-1}$. All nonzero coefficients of the two CM theta newforms $f$ and $g$, and of every coefficient conjugate of $g$, have index $1\bmod4$, since the contributing ideals are prime to 2 in $I$. Thus $j^*$ has eigenvalue $i$ on $f(pz)\,dz$ and $-i$ on $g(z)\,dz$. Consequently
$$
                 b_1j_*=[i]b_1 .
$$
The new quotient is stable under $j_*$ by the same computation on all its conjugate differentials. On that quotient $j_*^2=-1$. These statements concern maps on Jacobians, as equality of their characteristic-zero differentials determines them. In particular $j_*$ acts compatibly on the common residual quotient of J1.

Choose an integral polynomial $H$ in the good Hecke correspondences with the following properties. Its characteristic-zero action kills every eigensystem outside $f$ and the full coefficient orbit of $g$. Modulo $p$ its image in the good Hecke algebra acts as the identity on the entire local factor at $\mathfrak m$ and is zero on the other factors. Here is an integral construction. For every unwanted characteristic-zero orbit its annihilator in the finite Hecke algebra is not contained in $\mathfrak m$, by the full-spectrum theorem and lying-over for its order in the coefficient field. Multiply one annihilator outside $\mathfrak m$ from each orbit. Its residue is a unit in the $\mathfrak m$-factor. Multiply by a lift of its inverse in this finite local algebra and zero in every other mod-$p$ factor, using the product decomposition of the whole finite algebra modulo $p$. Fix an actual polynomial lift for its action on divisors. Its good indices form a finite set. Write $h_f\in\mathbb Z$ for its eigenvalue on $f$, so $h_f\equiv1\bmod p$.

The physical degree-zero divisors used below are
$$
  D^*=x_{-7}-\bar x_{-7},\qquad
  A=\sum_{\sigma\in G}\xi(\sigma)\,\sigma\bigl(Hj_*Y_\chi\bigr).
  \tag{K1}
$$
Here $Y_\chi$ denotes the full unaveraged CM genus divisor. It has no cusp terms because its nontrivial genus character has total mass zero. All operations on $A$ are applied to divisors. The fixed old image of $A$ under $b_1$ is $|G|h_f[i]y_0$ in the $p$-completion. Indeed $y_0$ has the negative quadratic character and $[i]$ has character $\chi_{-4}$. The $\mathfrak m$-component of $D^*$ is twice that of $[x_{-7}]-[\infty]$, since the latter component is negative. All the new and all the surviving old components of the class of $A$ have complex multiplication by $I$.

**K2. The auxiliary primes.** There are positive-density sets of rational primes $\ell$ inert in $I$, with $v_p(\ell+1)=1$, for which
$$
           S_\ell=[(\ell+1)/p]\,\bar y_0
                     \ \in E[p](\mathbb F_{\ell^2})
                     \quad\text{is nonzero}.
   \tag{K2}
$$
The bar on a point in this formula is good reduction. For a proof identify the fixed negative point with its rational point on the twist $E_{959}$; the twisting map is defined over $k$. The point is primitive for large $p$. Over $I$ the supersingular inertia acts irreducibly on $W=E_{959}[p]$ through the full fundamental Cartan and contains $-1$. The mod-$p$ torsion group over $I$ has order prime to $p$, so restriction of the nonzero Kummer class to the torsion field is nonzero. Its translation image is all of $W$ by irreducibility. In the Galois closure of the division-point field over $I$ the commutators with $-1$ give the full translation subgroup. Hence these translations are still available after fixing the abelian extension $F I(E_{959}[p^2])$ of $I$. Prescribe a Frobenius outside $G_I$ with determinant $\ell\equiv-1+p\bmod p^2$; these two abelian prescriptions are compatible since $I\cap\mathbb Q(\mu_{p^2})=\mathbb Q$. Its linear mod-$p$ part $\sigma$ has trace zero by CM and has eigenvalues $1,-1$. Changing its lift by $a\in W$ changes the translation on squaring by $(1+\sigma)a$, which can be made nonzero after including the initially fixed translation. Chebotarev gives the asserted primes. Over $\mathbb F_{\ell^2}$ the twist is split and $\mathrm{Fr}_\ell^2=-\ell$ on $T_pE_{959}$. The squared Frobenius Kummer at a point $Y$ is therefore $-[(\ell+1)/p]\bar Y$. This proves (K2), with conjugation and the fixed twist frame affecting no nonvanishing. Exclude the finite set of bad primes and primes used in the fixed divisor correspondences.

**K3. An exact function over a fixed quadratic field.** For all these $\ell$, the operator $T_\ell H$ is zero on $J$ in characteristic zero. Indeed all the retained systems have $a_\ell=0$ and the isogeny criterion for endomorphisms is faithful. It follows that $T_\ell A$ is a principal divisor. Write $\Phi_\ell$ for the unique function with this divisor and $\Phi_\ell(\infty)=1$. The CM support is interior. The automorphisms in $G$ act on $\Phi_\ell$ by $\Phi_\ell^\sigma=\Phi_\ell^{\xi(\sigma)}$ by (K1) and normalization. The value
$$
          u_{p,\ell}=\Phi_\ell(D^*)
            =\frac{\Phi_\ell(x_{-7})}
                    {\Phi_\ell(\bar x_{-7})}
            \in I^\times,\qquad
                 u_{p,\ell}\bar u_{p,\ell}=1
   \tag{K3}
$$
is defined since the two characteristic-zero CM fields are distinct, even after Hecke isogenies and the fixed $j$-translation, which arises from a rational matrix of determinant one. The conjugation in (K3) is complex conjugation. Indeed evaluation has character $\xi\chi_{-7}=\chi_{-4}$.

In characteristic $\ell$ the Hecke cycle is the sum of the Frobenius graph and its transpose. On divisors this is $\mathrm{Fr}_\ell+\ell\mathrm{Fr}_\ell^{-1}$. The whole divisor $A$ has field of definition of exponent two, irrespective of the residue degrees of its individual points. Thus at a fixed place over $\ell$ the exact special-fiber divisor of the normalized function is
$$
           (\ell+1)\mathrm{Fr}_\ell\bar A
                 =(\ell+1)\xi(\ell)\bar A .
$$
There is one vertical component on the smooth proper model, removed by the normalization at $\infty$, whose reduction is disjoint from all the CM points. For fixed $p$ exclude the finitely many auxiliary primes where $D^*$ meets a conjugate of the *fixed* $A$ in reduction. This suffices for every $T_\ell A$ by the cycle formula. In particular $u_{p,\ell}$ is an $\ell$-adic unit and $\bar\Phi_\ell$ is an actual Miller function for
$$
             T=\xi(\ell)[(\ell+1)/p]\,\bar A .
$$
This point is killed by $p$. It lies in the original $\mathfrak m$-block. To see the last assertion, use the annihilator followed by the integral Hecke lift in K1. On the abelian subvariety given by the annihilator's image, $\mathrm{Fr}_\ell^2=[-\ell]$, by Eichler--Shimura and the zero $T_\ell$. The other mod-$p$ blocks of the second factor are multiples of $p$. Their contributions to $T$ vanish since $\ell+1$ already kills rational points of this subvariety over $\mathbb F_{\ell^2}$.

**K4. Pairing and residual index.** Use the Weil convention $e_p(T,Y)=f_T(D_Y)/f_Y(D_T)$ for disjoint arguments. The finite Tate evaluation for $\operatorname{div} f_T=pD_T$ reads
$$
       f_T(D)^{(\ell^2-1)/p}
          = e_p\bigl(T,(\mathrm{Fr}_\ell^2-1)\widetilde D\bigr),
          \qquad [p]\widetilde D=[D].
$$
Indeed choose a divisor $D'$ for $\widetilde D$ and a function with divisor $pD'-D$. Weil reciprocity gives a $p$-th root of $f_T(D)$ by dividing $f_T(D')$ by this function evaluated at $D_T$. Its Frobenius quotient gives the displayed Weil pairing. All points and pairs in the following formula are in the special fiber at the chosen prime. The component in $J[p]_{\mathfrak m}$ of the second argument for $D^*$ is
$-2\varepsilon\,\overline{t_p/p}\,[(\ell+1)/p]\bar e$, with the matched pair $e=(y_0,Q_\chi)$ in (J2). The endpoint old components of $D^*$ vanish $p$-adically.

The Rosati transpose of $u_1$ is $b_1$. On the middle gluing lattice, $\varepsilon y=p y-u_1(y_0/(d_E(p+1)))$ for $y=(y_0,y_1)$ by the middle Gram value $p d_E(p+1)$. Transposing $u_1$ in the Weil pairing and applying (K1) gives the full signed readout
$$
   u_{p,\ell}^{(\ell^2-1)/p}\bmod\ell
      = e_p^E([i]S_\ell,S_\ell)^{
        2\,\xi(\ell)|G|h_f\,\overline{t_p/p}/(d_E(p+1))}.
   \tag{K4}
$$
Scalars in this exponent are taken modulo $p$, with the common polarization and the Weil convention above. As $i^2=-1$ is nonsplit modulo $p$, $[i]S_\ell,S_\ell$ are independent. Their Weil pairing has exact order $p$. In the norm-one group the test can equally use exponent $(\ell+1)/p$ since $\ell-1$ is a $p$-unit. This supplies two prescribed geometric divisors and a normalized characteristic-zero Hecke function for the socle of the original CM class. The remaining question is whether this Gaussian norm-one number has nontrivial residue for infinitely many varying primes, at one of the actual auxiliary primes in (K2). The function itself varies with $\ell$, so Chebotarev for a single fixed Gaussian number cannot decide it.

References. For the good reduction correspondence as an equality of cycles see H. Darmon, *Rational points on modular elliptic curves*, §2.5, p.19, https://www.math.mcgill.ca/darmon/pub/Articles/Research/36.NSF-CBMS/chapter.pdf . The remaining inputs are the full spectrum on this proper Jacobian, its old Gram matrix, the primitive genus point, and the integral lattice and Kummer formulas J1--J3.

The actual prerequisites are the [full spectrum](R1082-full-localized-proper-jacobian-spectrum.md), [middle Gram and common quotient](R1082-proper-jacobian-exact-middle-congruence.md), [primitive genus comparison](R1082-primitive-genus-heegner-comparison.md), and [integral fibre product with the first socle Kummer class](R1082-actual-jacobian-fiber-product-socle-kummer.md). The root and geometry_recovery independently audited K1--K4 in full. The root directly read the cited Eichler--Shimura equality of correspondences at Darmon, printed p. 19, and checked the stated finite Tate convention by Weil reciprocity.
