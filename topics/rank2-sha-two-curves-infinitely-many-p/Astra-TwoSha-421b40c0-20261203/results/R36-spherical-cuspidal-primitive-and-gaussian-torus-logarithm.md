# R36 — The spherical weight-one Cauchy primitive and its exact Gaussian torus logarithm

**Proved intermediate result.** The constant below is computed as an exact cuspidal functional. Its value has not been identified with the original R27 Gross–Hopkins primitive.

Use the primitive weight-one newform of [R28](R28-alternate-cm-induction-and-fixed-nonzero-katz-value.md), of tame level $N=4\ell^2$ and character $\eta=\chi_{-4}$, for $\ell=73,137$. Let $p\nmid N$ be inert in $\mathbf Q(i)$, $\alpha=\pm1$, and $\Phi=\Phi_\alpha^-$ a Ferrara minus eigensymbol with $U_p$ root $\alpha$ on $\Gamma=\Gamma_1(N)\cap\Gamma_0(p)$. Put $\Gamma'=\Gamma_1(N)$, $D_0=\{0\}-\{\infty\}$, and fix the symmetric integer representatives $-(p-1)/2,\ldots,(p-1)/2$ of $\mathbf F_p$. Set $D_a=\{a/p\}-\{\infty\}$, including $D_{a=0}=D_0$. Use the Iwasawa logarithm, with $\log_p p=0$. All symbols are linear over the characteristic-zero coefficient field, extended to $\mathbf C_p$ as needed.

There is an explicit spherical projective-line distribution symbol $S$ of character $\eta$ and sign minus at level $\Gamma'$, with original affine restriction $\Phi$ and $T_p S=0$. For $v=(v_1,v_2)\ne0$ define degree minus-one homogeneous tests
$$
 H_z(v)=\frac1{v_2-zv_1},\qquad
 L_{z,z'}(v)=\frac1{v_1}\log_p\frac{v_2-z'v_1}{v_2-zv_1},
 \qquad z,z'\in\mathbf C_p\setminus\mathbf Q_p .
$$
The value of $L$ at $v_1=0$ is $(z-z')/v_2$. Write $C_D(z)=S(D)(H_z)$. Then
$$
 \sum_{a\bmod p} C_{D_a}((z-a)/p)+p\eta(p)C_{D_0}(pz)=0.          \tag{1}
$$
For either choice $i^2=-1$ put
$$
 K(z)=\sum_a S(D_a)(L_{(z-a)/p,i})
              +\frac{\eta(p)}p S(D_0)(L_{pz,i}).
$$
This is a constant, and it has the following expression in a single rational cuspidal divisor and a single test on the Gaussian torus:
$$
 \boxed{\quad
 D_*=\sum_a D_a+\frac{\eta(p)}p\,D_0,\qquad
 K(z)=K(i)=S(D_*)\left(
    \frac1{2v_1}\log_p\frac{v_2-i v_1}{v_2+i v_1}\right).
 \quad}                                                           \tag{2}
$$
At $v_1=0$ the test in (2) equals $-i/v_2$. At $z=i$ the poles $(i-a)/p,pi$ are exactly the $p+1$ true Hodge–Tate quotient positions of [R35](R35-nonzero-hodge-tate-cauchy-trace-on-the-actual-quotients.md), with $a$ relabeled by $-a$. Every moving pole in (1) retains its indicated cuspidal divisor; the exceptional line also has its indicated Hecke coefficient. The proof will identify (2) entirely through $S(D_0)$ if desired.

### From the affine ordinary symbol to a genuine spherical symbol

Take as tests on $\mathbf P^1(\mathbf Q_p)$ the locally analytic functions of nonzero rational vectors $v$ satisfying $H(tv)=t^{-1}H(v)$ for $t\in\mathbf Q_p^\times$. The right action of $g$ on their dual tests against $(gH)(v)=H(vg)$. The two compact open charts are $U=(1,x)$ for $x\in\mathbf Z_p$ and $V=(u,1)$ for $u\in p\mathbf Z_p$. A homogeneous test is locally analytic if its two values in these frames are locally analytic. On the $U$ chart the test action is exactly the weight minus-one action of [Ferrara, §3.2](https://arxiv.org/pdf/1904.10561v2), including the factor $(a+cx)^{-1}$ for $g=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$. This model has an action of all $\mathrm{GL}_2(\mathbf Q_p)$. Extend each distribution $\Phi(D)$ by zero from $U$, obtaining a symbol $v_0$ invariant under $\Gamma$. For the ordinary finite-slope distributions here, the restrictions to these charts are bounded measures by [R30](R30-original-theta-real-structure-and-fixed-stark-cusp-period.md), using its argument for all divisors. Applying a fixed matrix to such a distribution preserves boundedness on the compact projective space, since the change of frame in either clopen partition has bounded multiplier. All logarithmic tests displayed here are locally analytic on the charts. In particular the removable value at $v_1=0$ follows by expanding the logarithm at $v_1/v_2=0$.

Choose $A,B\in\mathbf Z$ with $pA-NB=1$, and set
$$
 W=\begin{pmatrix}pA&B\\Np&p\end{pmatrix},\quad
 \delta_a=\begin{pmatrix}1&a\\0&p\end{pmatrix},\quad
 k_a=W^{-1}\delta_a=\begin{pmatrix}1&a-B\\-N&pA-Na\end{pmatrix}.
$$
The determinant of $W$ is $p$. It normalizes $\Gamma$ and $\Gamma_0(Np)$, preserving their tame diamond modulo $N$. At $p$ it exchanges the two ends of the Iwahori edge, as may also be checked by writing it as $\left(\begin{smallmatrix}0&1\\p&0\end{smallmatrix}\right)$ times an invertible upper-Iwahori matrix. At the primes dividing $N$ it is invertible, upper triangular modulo the local $N$-part, and conjugation preserves the diagonal of any upper-triangular matrix there. Elsewhere it is integral invertible. Directly,
$$
 W^2/p=\begin{pmatrix}pA^2+NB&B(A+1)\\Np(A+1)&NB+p\end{pmatrix}
$$
has lower-right entry $p\bmod N$, so $W^2$ acts on $v_0$ as the scalar $Z=\eta(p)/p$. This uses the central $pI$ acting on degree minus-one tests by $p^{-1}$. Moreover $W\iota W^{-1}\iota^{-1}$ for $\iota=\operatorname{diag}(1,-1)$ has diagonal $pA+NB\equiv1\bmod N$, upper right $2AB$ and lower left $2Np$. Thus $v_0|W$ retains the same sign. Choices of $A,B$ satisfying the relation give the same action: $W'W^{-1}$ has determinant one, lower left zero, and diagonal entries one, with upper right integral since $A'-A$ is a multiple of $N$ and $p(A'-A)=N(B'-B)$.

Each $k_a$ lies in $\Gamma'$. Their bottom rows modulo $p$, together with the bottom row of $1$, give all $p+1$ projective rows. They are precisely the left $\Gamma$-coset representatives in $\Gamma'$ (the reduction of $\Gamma'$ modulo $p$ is all $\mathrm{SL}_2(\mathbf F_p)$). Let $\operatorname{Tr}$ be the unnormalized right-symbol trace. Since each $\delta_a$ preserves $U$ on vectors, $U_p v_0=\alpha v_0$ also on the projective coefficient space. Hence
$$
 \operatorname{Tr}(v_0|W)=\alpha v_0+v_0|W,\qquad
 S=v_0+\alpha^{-1}v_0|W .
$$
This proves $\Gamma'$-invariance of $S$. The trace is equivariant under $\Gamma_0(Np)$, which normalizes both subgroups, so $S$ has character $\eta$ there. Since $\Gamma_0(N)=\Gamma_0(Np)\Gamma'$ (reduce $\Gamma'$ at $p$), it has this character at $\Gamma_0(N)$ also. The two terms defining $S$ have disjoint chart supports: $(1,x)W=(p(A+Nx),B+px)$ has second coordinate a unit and first divisible by $p$, and $W$ maps $U$ bijectively to $V$ since $W^2/p$ preserves the charts. Thus $S|_U=\Phi$ and $S\ne0$. Taking the trace of $S$ gives $\operatorname{Tr}v_0=pS$.

The spherical $T_p$ double coset, represented by $W$ or equivalently $\delta_a$, acts on $S$ by $\operatorname{Tr}(S|W)$. Indeed $W,\delta_a=Wk_a$ are the $p+1$ representatives, or directly $\Gamma'\cap W^{-1}\Gamma'W=\Gamma$. It follows that
$$
 T_pS=\operatorname{Tr}(v_0|W)+\alpha^{-1}Z\operatorname{Tr}v_0
     =(\alpha+pZ/\alpha)S=0.
$$
For the two possible $\alpha$ this is a construction separately from each affine eigensymbol. It proves neither equality nor proportionality of the two projective spherical lifts.

### Moving poles, Hodge-line factors, and normalization of the primitive

As $W=\left(\begin{smallmatrix}A&B\\N&p\end{smallmatrix}\right)\operatorname{diag}(p,1)$ with the determinant-one first factor of diamond $p$, the full spherical identity is
$$
      \sum_a S|\delta_a+\eta(p) S|\operatorname{diag}(p,1)=0.
$$
For an upper triangular $g=\left(\begin{smallmatrix}a_0&b\\0&d\end{smallmatrix}\right)$ put $z_g=(a_0z-b)/d$. The identities
$$
       gH_z=d^{-1}H_{z_g},\qquad
       g L_{z,z'}=a_0^{-1}L_{z_g,z'_g}
$$
follow from the homogeneous definitions (and at $v_1=0$ by continuation). Evaluating the spherical identity at $D_0$ on these two tests gives (1) and the exact primitive identity
$$
 \sum_a S(D_a)(L_{(z-a)/p,(z'-a)/p})
       +\frac{\eta(p)}p S(D_0)(L_{pz,pz'})=0.                    \tag{3}
$$
No choice of an unspecified integration constant is used in passing to (3). Since $L_{w,i}-L_{w',i}=L_{w,w'}$, it shows $K(z)=K(i)$ for all $z$ in the stated domain. Before spherical extension the $U_p$ identity on the affine symbol is
$$
 \sum_a \Phi(D_a)(h_{(z-a)/p})
       =p\alpha\,\Phi(D_0)(h_z),\qquad h_z(x)=1/(x-z).
$$
Here both sides use all of $\mathbf Z_p$. If the right measure is restricted to the units, the left sum uses just $a\ne0$, each with its original full-domain distribution, because $a+px$ is a unit exactly then.

There is a separate geometric check on the two types of Hodge frame in R35. Under the canonical principal polarizations the Hodge–Tate map on $T_p E$ takes values in $\omega_{E^\vee}=\omega_E$. For an isogeny $q:E\to E/C$ of degree $p$, functoriality uses $(q^\vee)^*$ on its target. Composing with $q^*$ gives $q^*\operatorname{HT}_{E/C}(qv)=p\operatorname{HT}_E(v)$ since $q^\vee q=[p]$ in these identifications. Thus the target first-basis-vector Hodge frames in R35 pull back to $p$ times the center frame on the $p$ outside charts, and to the center frame on the one inside chart, whose first target vector corresponds to $e_1/p$. Equation (3) was proved directly with its projective-line coefficient action.

### Computing the spherical constant

Define the homogeneous frame $\lambda(v)$ to be $v_1$ on $U$ and $v_2$ on $V$, and put
$$
   A_z(v)=-v_1^{-1}\log_p((v_2-zv_1)/\lambda(v)).
$$
This is a degree minus-one locally analytic test, with value $z/v_2$ at infinity. One has $A_z-A_{z'}=L_{z,z'}$. For the upper triangular $g$ above,
$$
    g A_z=a_0^{-1}A_{z_g}+c_g,\qquad
    c_g(v)=\frac1{a_0v_1}\log_p
                  \frac{\lambda(vg)}{d\lambda(v)}.
$$
Near infinity the correction is regular, either by this identity or by the logarithmic series (the frame is $v_2$ there before and after $g$). Under $v\mapsto v\iota$ the frame changes only by a sign and $\log_p(-1)=0$. Thus $c_{\iota g\iota}=\iota c_g$. The involution permutes $\delta_a,\delta_{-a}$ and their divisors, and fixes the exceptional matrix and its divisor. Since $S|\iota=-S$, the sum of all correction terms in $(T_p S)(D_0)(A_i)$ is zero. We use the fixed symmetric representatives here for exact equality of divisors. Changing representatives also changes the origins in the normalized moving primitives; no invariance of the constant under such a change is assumed. The resulting spherical equation expresses the sum of the moving $A$-terms as zero. Subtraction of the fixed-base $A_i$-terms gives $K(i)=-S(D_*)(A_i)$. Now $\iota D_*=D_*$, so only the odd part $(A_i-\iota A_i)/2$ contributes. Taking the logarithm of the ratio removes $\lambda$ and proves (2), including its limit at infinity.

If $t=(v_2-i v_1)/(v_2+i v_1)$, the same test equals $\frac{i}{v_2+i v_1}\frac{\log_p t}{1-t}$ with the removable value at $t=1$. Here $t$ has norm one from $\mathbf Q_{p^2}$; $\log_p t/(1-t)$ reduces to $-1$ on its trivial residue class and to zero on the other residue classes. On the affine chart the test in (2) is $\frac12\log_p((x-i)/(x+i))$, which lies in $p\mathcal O_{\mathbf Q_{p^2}}$. On $V$ it is $(2u)^{-1}\log_p((1-iu)/(1+iu))$, with constant term $-i$. These are actual two-chart expressions for this arithmetic divisor.

### Folding the divisor and the complementary chart back to the cusp

For a homogeneous test $G$ let $G_U,G_V$ be its clopen pieces. Define $\sigma G_U$ supported on $U$ by $(\sigma G_U)(1,x)=G(1,(x-a(x))/p)$, where $a(x)$ is the fixed representative of $x\bmod p$. There is an exact single-divisor identity
$$
 S(D_*)(G)=S(D_0)\left[
 \alpha\,\sigma G_U+
 \frac{\eta(p)}{\alpha}\sum_a (p\delta_a^{-1})G_V+
 \frac{\eta(p)}p G\right].                                      \tag{4}
$$
For the $U$-parts apply the ordinary $U_p$ formula at $D_0$ with the test $\sigma G_U$ and use the right-vector convention $(1,x)\delta_a=(1,a+px)$. For the $V$-parts use
$$
 S(D_a)(G_V)=\alpha^{-1}S(WD_a)(W G_V)
            =\eta(p)\alpha^{-1}S(D_0)((p\delta_a^{-1})G_V).
$$
The first equality holds since $W G_V$ is supported on $U$. For the second, $W\delta_a=p\gamma_a$ with $\gamma_a=(W^2/p)k_a\in\Gamma_0(N)$ of diamond $p$, while $\gamma_a^{-1}W=p\delta_a^{-1}$. The scalar $pI$ has trivial action on cusp divisors. This proves (4).

A further identity identifies every polynomial moment in the complementary chart without changing the rational divisor. Put $\mu=\Phi(D_0)|_{\mathbf Z_p^\times}$. For a locally analytic $g$ on $p\mathbf Z_p$, let $G_g$ be supported on $V$ with $G_g(u,1)=g(u)$ and put $\nu(g)=S(D_0)(G_g)$. Since $\operatorname{diag}(p,1)D_0=D_0$ and $W$ differs from this matrix by a determinant-one factor of diamond $p$,
$$
 \alpha\nu(g)=S(WD_0)(WG_g)
          =\eta(p)\left[\mu(x^{-1}g(p/x))+\nu(g(pu))\right].
$$
Indeed $(1,x)\operatorname{diag}(p,1)=(p,x)$ is in $V$ exactly for affine units and its homogeneous factor there is $x^{-1}$. On the complementary chart $(u,1)$ goes to $(pu,1)$. In particular
$$
   (\alpha-\eta(p)p^j)\nu(u^j)
          =\eta(p)p^j\mu(x^{-j-1}),\qquad j\ge0.                 \tag{5}
$$
For $\alpha=+1$ this gives $\nu(1)=-\mu(x^{-1})/2$, nonzero on the R35 progression. For $\alpha=-1$ it gives $\mu(x^{-1})=0$. Formula (5) by itself does not evaluate (2), which also uses the nonconstant and affine parts of the test.

### The remaining comparison

Equations (1)–(5) concern the spherical extension of the primitive cuspidal eigensymbol. They retain the actual change of cuspidal divisors and the two Hodge–Tate types in the first Hecke fiber. The original R27 primitive instead uses the marked Gauss–Manin differential of the given toric section and a center-to-quotient path on the de Rham deformation disk. R30 exhibits its determinant support: an inert degree-$p$ isogeny changes the finite determinant component, so the coefficient and tame marking transported by Frobenius in R27 must be retained in any comparison. The primitive newvector in this result is obtained by R30's finite projection; a section on the other component has not been silently identified with the source section. A comparison with R27 must also identify the coefficient map between its de Rham primitive and the logarithmic test (2). Neither the value nor the nonvanishing of the R27 constant is inferred by the spherical trace identity alone.
