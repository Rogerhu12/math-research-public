# R2537 — Residual orientations fix every actual Brandt moment and the split scalar at full depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-residual-orientations-fix-every-actual-brandt-moment-and-the-split-scalar-at-full-depth.md)。以下保留全部证明正文。

# Residual orientations fix every actual Brandt moment and the split scalar at full depth

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $r$ be a sufficiently large prime of either type. Use the generators, paired rational coordinates, $\rho_i$, $H_S$, $B$, $\Lambda_r$ and $U$ of [the simultaneous CM determinant](../notes/2026-12-12-one-determinant-with-actual-scalars-for-all-inert-cm-moments-and-one-point-pairing-constant.md) at depth $n=r^a$. Use the once-per-class toric normalization, $C_r$, $j$ and $\gamma_r$ of [the split and inert comparison](../notes/2026-12-12-one-split-and-inert-calibration-and-the-factor-three-in-the-actual-toric-pair-up-to-sign.md). Allow a common unramified extension of coefficient integers $O$, with residue field $k$.

For an even subset $S$ of the inert places write $A_S$ for the actual coefficient of $\prod_{i\in S}X_i$ in the toric sum of that conductor, $X_i=\sigma_i-1$. The transverse residual dimension is $m_S$. Include $S=\varnothing$, with usual residual dimension and zero constant moments.

## The sign test

Add a list $T$ of regular split primes with angular variables $Y_v$ of orders (meaning the orders of $1+Y_v$) greater than $2m_S+2$. Choose them so their residual transverse alternating tangents span all alternating forms, possible by [the transverse span theorem](../notes/2026-12-12-alternating-integral-transverse-complexes-and-full-angular-tangents-after-any-even-number-of-inert-changes.md). At each prime use a quotient of order divisible by $r$. Write $F_{S,T}$ and $Z_{S,T}^*$ for the following elements in the extra variables.

* Extract the same mixed coefficient in the inert variables from the toric and the marked CM sums at conductor $S\cup T$, respectively.
* Divide the toric coefficient by $\prod_{v\in T}(a_v-2)$ and the CM coefficient by $\prod_{v\in T}Q_v(1)$, with $Q_v(1)=1-a_v/v+1/v$.

At first perform this modulo $r$. Denote homogeneous terms by square brackets with a degree. Both series start in degree $m_S$. There is a unique $\chi_S\in O^\times$ with
$$
 \chi_S^2=C_r,\qquad
 [F_{S,T}]_{m_S}=(-1)^{m_S/2}\overline{\chi_S}\,[Z_{S,T}^*]_{m_S}
                                                        \quad\text{over }k.       \tag{1}
$$
This prescription is independent of the list and its depths. Then at **every** allowed original depth one has
$$
                A_S=\chi_S H_S\bmod n,\qquad
                \gamma_r=-\chi_\varnothing\Lambda_r/j^2\quad\text{in }O.          \tag{2}
$$
In particular with $\epsilon_S=\chi_S/\chi_\varnothing\in\{1,-1\}$ the actual pair formula is
$$
                  A_{ik}=3\epsilon_{\{i,k\}}\gamma_r\rho_i\rho_k d_{ik}^2
                                                \pmod n,                        \tag{3}
$$
where $d_{ik}$ is the two-point determinant. This specifies the sign even if $d_{ik}$ or the whole scalar vanishes. It need not be obtained by dividing the two original moments.

## Comparison with a prescribed square root

Work with new split orders as deep as necessary and first allow coefficients modulo $n$. In the individual inert norm quotients divide out $\prod_{i\in S}X_i$ from the two sums and set the inert variables to zero. This gives the two mixed coefficients above before their split normalizations. Indeed the constant and linear coefficients of each inert norm are multiples of $n$, and both series are divisible by the product in the norm quotient by [integral division](../notes/2026-12-12-integral-division-at-inert-auxiliaries-and-the-exact-two-place-mixed-cm-moment-at-every-depth.md) and the zero traces on the toric side. For the empty subset use the ordinary [regular comparison](../notes/2026-12-12-an-unsquared-integral-toric-ideal-and-lossless-moments-at-all-regular-angular-conductors.md) directly. The proof of [the unsquared inert comparison](../notes/2026-12-12-the-unsquared-inert-brandt-ideal-and-the-exact-order-of-the-two-logarithm-integer-tensor.md) gives, with inversion $\iota$ on the split labels,
$$
             F^2=V Z^* (Z^*)^\iota,\qquad Z^*=u\,P^2,\qquad
             P=\operatorname{Pf}N,\qquad V(0)=C_r\bmod n,                         \tag{4}
$$
where $V,u$ are units and $N$ is minimal alternating of size $m_S$. Here and below the split primes used at precision $n$ have $v\equiv1\bmod n$. In (4) each inert conductor contributes $-1$ modulo $n$ and each inverted difference contributes $-1$. The regular factors and their squared normalization ratios contribute one at zero, by the split and inert comparison. Translations have augmentation one.

Choose either root $\chi$ of $C_r$. Take the square root $W$ of $V u u^\iota$ with $W(0)=\chi u(0)$ by Hensel lifting in the truncated ring. The leading homogeneous term modulo $r$ of $P$ has degree $m_S/2$ and is nonzero by the tangent choice. Thus that of $W P P^\iota$ equals
$$
                         (-1)^{m_S/2}\bar\chi [Z^*]_{m_S}.
$$
Equation (4) gives exactly one choice in (1), since up through degree $2m_S$ the residual comparison is in a polynomial ring. This also proves the assertion for lists just satisfying the stated order bound by using (4) at precision $r$.

To see independence, enlarge two lists to their union, using the deeper quotient at common primes. Reduction to smaller quotients preserves these degrees, using compatible generators. Changes of generators are invertible substitutions at degree one. On removing an added prime the Hecke or Euler factor can involve all remaining labels. In each inert variable all omitted faces of the CM element are zero modulo $n$ since the missing factor is $1+1/q_i$. For the toric sum they vanish identically. Consequently the mixed coefficient uses only the constant in the inert variables of any multiplying factor. In the split variables the two normalized projection factors have constant one, so preserve the first form after restriction whenever the restricted series has order $m_S$. The target lists have this order, and their union still spans. This proves independence and also compatibility on reducing the original inert quotient orders.

## No loss of digits

Fix a desired total degree $b$ (zero or two will suffice). Truncate the new split polynomial ring above total degree $L>b+(a+2)(m_S+1)$. Choose their orders $r^h$ with $h\ge a+1+\lfloor\log_r L\rfloor$, so the cyclic relations vanish modulo $n$ in these degrees. Put $D=W P P^\iota$ with root selected by (1). Then $(F-D)(F+D)=0$, and $F+D$ has a nonzero initial form in degree $m_S$ modulo $r$. Inductively $F-D$ through degree $L-i m_S$ lies in $(r^i)$ for $0\le i\le a$. Indeed after reduction in $r^i/r^{i+1}$ its first possible nonzero form through degree $L-(i+1)m_S$ would give a nonzero product with the initial form of the sum, a contradiction. This proves $F=D$ through degree $b$.

At zero the split normalizations give exactly $A_S,H_S$, since the inert lower faces vanish as just shown. The constant term of $D$ is $\chi_S Z^*(0)$, proving the first equality of (2). For the second, take $S=\varnothing$ and include one regular split variable of depth at least $a$ whose rational obstruction on the point plane is a unit. We may choose this prime of the full large depth, by the same residual prescription. The constant of $P$ vanishes by the compact rational point kernel before reduction. Thus through degree two the quadratic term of $D$ is $-\chi_\varnothing$ times that of $Z^*$. **Here the inversion sign must be retained.** Project to that one variable. The other normalized factors have constant one and the lower terms are zero. By the actual split formulas the quadratic terms are $\gamma_r D_{u,a}(P_0,Q_0)^2$ and $\Lambda_r D_{u,a}(P_0,Q_0)^2/j^2$, respectively, writing $P_0,Q_0$ for the two points. Hence
$$
                   \gamma_r=-\chi_\varnothing\Lambda_r/j^2
$$
at every depth.
Taking the inverse limit proves the second equality of (2). Substitution gives (3) since $j^2=-3$.

## Relative signs from the rational graph

No marked analytic coefficients are needed to determine the relative signs. At residue precision take an inert list containing the reference core $U$ and all tested subsets. Take a single split list with the tangent property for each, by union. In the simultaneous determinant proof extend scalars by these split variables, and at the inert augmentation after reduction take the same relaxed basis $f_U,s_{I\setminus U}$, normalizing the evaluation rows by $\xi_i,\psi_i$. This basis exists by residual invertibility. The relaxed differential at this augmentation is zero even with the extra variables, by the exact local rows there, since the split directions restrict trivially at every inert place. Denote the graph of the remaining rows by $B(Y)$, with $B(0)=B\bmod r$. In the local trivializations one can use the same constant rational projections as at zero. Only the graph modulo the square of the split augmentation ideal is needed below.

Removal before reduction in that proof gives simultaneously
$$
              Z_{S,T}^*=v(Y)\left(\prod_{i\in S}\rho_i\right)
                         \det B(Y)_{S\triangle U}
$$
with the same unit $v(Y)$ for every even subset. Indeed the omitted inert rows contribute $-q_i^2=-1$ modulo $r$, and the other rows and the source basis are common. The corank of each constant principal block is $m_S$, since switching coordinates imposes exactly the transverse zero conditions on $S$. Thus its degree-$m_S$ determinant uses only its constant and first-order matrices, by choosing a basis starting with the kernel columns. Write $L_S$ for this nonzero degree-$m_S$ form. As $L_U=1$ and $m_U=0$, (1) gives
$$
       \frac{\overline{\chi_S}}{\overline{\chi_U}}
          =(-1)^{m_S/2}\,
            \frac{[F_{S,T}]_{m_S}\prod_{i\in U}\rho_i}
                 {[F_{U,T}]_0\,L_S\prod_{i\in S}\rho_i}
                                   \quad\text{over }k .
$$
The quotient of forms means comparing any nonzero coefficient in the denominator with the corresponding numerator coefficient. This uses residual toric coefficients, the first-order relaxed graph and the local evaluations. Taking the ratio with the empty subset determines $\epsilon_S$ exactly since $r$ is odd. The formula supplies orientation but does not ensure nonvanishing of the original scalar at infinitely many primes.
