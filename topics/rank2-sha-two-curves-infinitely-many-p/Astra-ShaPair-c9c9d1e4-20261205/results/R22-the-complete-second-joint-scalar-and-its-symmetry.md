# R22. The exact second joint scalar after cancellation of the chart and the local intertwiner

**Status. Proved intermediate result.** With the conventions and hypotheses of [R21](R21-full-second-correction-and-nondegenerate-affine-logarithm-kernel.md), the full scalar has the symmetric formula (5) below. In particular the two study embeddings, which exchange the two old eigenvalues, do not supply two independent second-order equations.

Use the oriented marked R17 transports $J=H J_* H^{-1}$, retaining any class-sum multiplicities, with old genus sign $\eta(J)$ and colour $c(J)$ on $V_0$. For the three nontrivial dyadic characters $\psi$ put $\theta_{\psi J}=24^{-1}\eta(J)\psi(c(J))$. Indeed the Fourier coefficient on the four-element group of the vector with three entries $-1$ and one entry $3$ at $c(J)$ is $\psi(c(J))$. The R17 vector vanishes identically at augmentation; hence $\sum_J\theta_{\psi J}=0$. Put
$$
 L_J(X)=\lambda F_J(r(X)),\quad t_\psi(X)=\sum_J\theta_{\psi J}L_J(X),
 \quad m_\psi(X)=\tfrac12\sum_J\theta_{\psi J}L_J(X)^2,\quad
 M_\psi=\sum_X m_\psi(X).
$$
All these sums are in the residue field. Use $f^0$ for R19's two-chart section with chart value one, and $f_\nu$ for R21's invariant section. We have
$$
               \sum_X t_\psi(X)=\sum_X u_\psi(X)t_\psi(X)=0.           \tag{1}
$$
The first equality is the fixed-discriminant product over the full line in R17. For the second, R17 proves its sum over $\psi$ is zero by evaluating the genuine first jet. The three individual sums are equal. To see this, $X\mapsto Xg$ for $g\in\Gamma$ conjugates the unique canonical representative to $g^{-1}\beta_Xg$: its real coordinate is unchanged and the imaginary coordinates undergo a signed permutation. Thus $h_{Xg}=\sigma_g(h_X)$ for the induced permutation $\sigma_g:v\mapsto g^{-1}vg$ on $V_0$. Meanwhile $T_\eta$ is invariant under the simultaneous $W(g)\otimes I_\nu(g)$ by the full $\Gamma$-average. In the invariant section its coefficient at $Xg$ is $W(g^{-1})$ of its coefficient at $X$. On the dyadic fibre the latter sends the function $t(v)$ to $t(\sigma_g^{-1}v)$, by left multiplication by $g$ in the argument $(1+2v)g^{-1}$. Thus the same permutation sends $\psi$ to $\psi\circ\sigma_g$ in both factors. These permutations act transitively on the three nontrivial characters by R3. Since $p>3$, each sum is zero.

Write $n_{\psi,X}$ for the characteristic-zero chart coefficient of $T_\eta(r(X))/\varpi$ **before** division by $f_\nu(r(X))$. It is exactly $\sum_J\theta_{\psi J}\zeta_p^{L_J(X)}/\varpi$ by R31(5), where the exponents are lifted to $\{0,\ldots,p-1\}$. There are no other auxiliary-row scalars because $F_J=\det(X;XJ)$ is the normalized determinant transport. The occurrence of both orientations does not affect the calculation as $\nu(-1)=1$. Define
$$
 a_0^0=\sum_{\psi,X}(u_\psi(X)-A)n_{\psi,X}/(B-A)
$$
over the characteristic-zero local ring. Each $n_{\psi,X}$ is integral by $\sum_J\theta_{\psi J}=0$. Its first term using the integer lifts of the logarithms is a rational with denominator dividing $24$. Both sums of these first terms against $1$ and against $u_\psi$ are individually divisible by $p$ in $\mathbf Z_{(p)}$ by (1). Since $v_\varpi(p)=p-1>2$, they contribute zero even after one further division by $\varpi$ and reduction, independently of the unramified eigenvalue lifts. In the next term $\binom{L_J}{2}=(L_J^2-L_J)/2$ the linear contribution again disappears by (1). Thus
$$
       \overline{a_0^0/\varpi}
            =(B-A)^{-1}\sum_{\psi,X}(u_\psi(X)-A)m_\psi(X).            \tag{2}
$$
For the invariant section's carry in R21(4), multiplication by $f_\nu(r(X))^{-1}=\zeta_p^{-h(X)}$ adds $-(B-A)^{-1}\sum_{\psi,X}(u_\psi(X)-A)h(X)t_\psi(X)$ to (2).

Here is the full cancellation of this extra term. Use $\alpha_X=\lambda(a_X)=\lambda(a_{\iota X})$ and $a=A+B$. In the one-body part of R21(1) the regular phase is $L_D-h(X)$ with $L_D=2\alpha_D+h(\iota D)$; in R21(2) the exceptional phase is $h(Y)-2\alpha_X-h(X)$. Write $t_X$ for the whole dyadic vector. After the child sums in R21(4), the regular one-body contribution to $H_1H_2 s_2$ is
$$
 -A(B^2-1)\phi_0\sum_D L_Dt_D+
 A\sum_X(B l_X-\phi_0)(t_X)(L_X-h(X)).
$$
Indeed $\sum_Dt_D=0$, $\sum_X l_X=a\phi_0$, and $Q=1$ in the residue field. The exceptional contribution is
$$
 B\sum_X(\phi_0-A l_X)(t_X)h(\iota X)
  +B\sum_X(B l_X-\phi_0)(t_X)(2\alpha_X+h(X)).
$$
In deriving this, extend the $h(Y)$ sum to all $Y$ and subtract the inverse edge. The extended sum vanishes by (1), since $l_{XY}(t_X)=\sum_\psi u_\psi(Y)u_\psi(X)t_\psi(X)$. Now $AB=1$. The coefficients of $h(\iota X)$ cancel. The coefficient of $h(X)$ is $B(B-A)(l_X-A\phi_0)(t_X)$ and cancels exactly the invariant-section correction following (2), since $H_1H_2=B(B-A)^2$. The remaining weight of $\alpha_X$ is $2B(a l_X-2\phi_0)(t_X)$. Using R21(6), the **complete** second scalar has become
$$
 \begin{split}
 (B-A)^2s_2
  ={}&(B-A)\sum_\psi\langle u_\psi-A,m_\psi\rangle\\
     &+2\sum_\psi \langle t_\psi,
             (D_\psi-A)K u_\psi+
                 \alpha\,((A+B)u_\psi-2)\rangle .                     \tag{3}
 \end{split}
$$
In particular neither an auxiliary homogeneous section nor an unevaluated carry occurs. The entries $\alpha_X$ are elementary old sphere coordinates: when $X,\iota X$ are finite in the two charts, $a_X$ is the upper-right matrix entry of $\beta_X$ by its rank-one formula. At the two chart exceptions use the original R21 definition.

There is a further exact identity between the first and second row moments. The finite intertwiner of old R31 §3 gives
$$
 \sum_{X\ne Y}\nu(F_J(r(X)))\,\nu^{-2}(\det(r(Y),r(X)))
                         =m_\nu\,\nu^{-1}(F_J(r(Y))).
$$
Its scalar $m_\nu$ is independent of $J$: all $F_J$ are the determinant-normalized $\mathrm{GL}_2(\mathbf F_Q)$ transports of the R17 fixed quadratic, the operator intertwines the two actual actions including the determinant, and the inverse-character vector is transported by the same matrix. The line is one-dimensional for the nonsplit torus. Using any row on the right shows $m_\nu\in\mathbf Z[\zeta_p]$ and it reduces to $Q=1$. In $\mathbf Z_p[\zeta_p]/\varpi^3$ use the parameter $\tau=\varpi-\varpi^2/2$, so $\zeta_p^x=1+\tau x+\tau^2 x^2/2$ there; the coefficient ring is $\mathbf F_p[\tau]/(\tau^3)$ for $p\ge5$. Put $m_\nu=1+c\tau+O(\tau^2)$. Sum the identity over $J$ with weights $\theta_{\psi J}$. The constant disappears, and comparison at $\tau^2$ gives
$$
               2(K t_\psi)(Y)
                         =M_\psi-2m_\psi(Y)+c\,t_\psi(Y).              \tag{4}
$$
Indeed on the left the quadratic terms are $\sum_{X\ne Y}m_\psi(X)-2\sum_X K(Y,X)t_\psi(X)$. On the right they are $m_\psi(Y)-c t_\psi(Y)$. Comparing the analogous linear terms recovers the first equality of (1). Formula (4) applies to the genuine local test, not an arbitrary vector on the projective line.

Using $\sum_X u_\psi(X)=a$ and (1), (4) yields $\langle u_\psi-A,m_\psi\rangle=-\langle t_\psi,K u_\psi\rangle+(B-A)M_\psi/2$. Substitution in (3) proves
$$
 \boxed{\displaystyle
 (B-A)^2s_2=\sum_{\psi\ne1}\left[
       \tfrac12(B-A)^2 M_\psi+
       \left\langle t_\psi,\,
          (2D_\psi-a)K u_\psi+
                   2\alpha(au_\psi-2)\right\rangle\right].}          \tag{5}
$$
Everything on the right is unchanged under $A\leftrightarrow B$. The two study embeddings cannot separate the two determinant contractions by subtracting their second equations.

For clarity one may also kill every $M_\psi$ on a compatible positive-density subfamily for each sufficiently large split $p$. Require all of the finitely many fixed nonzero Gaussian numbers $F_J(1,0)$ to be $p$th powers modulo the chosen auxiliary place. If the leading coefficient of $F_J(x,1)$ is $b_J$, then by translating and scaling $x$ its $Q$ affine values are the multiset $b_J^{-1}(z^2-\Delta/4)$ with common discriminant $\Delta$. Its infinity value is $b_J$. Thus on this subfamily the complete line second moment of $L_J$ is the same for all $J$, so $M_\psi=0$. Compatibility with R21's simultaneous requirement $\lambda(p)\ne0$ follows over $K_0(\zeta_p)$ by Kummer theory: $p$ has valuation $p-1$ at the primes above $p$, whereas all these fixed Gaussian numbers have valuation zero there for sufficiently large $p$. The Kummer class of $p$ is independent of their span, so choose a Frobenius killing their radicals and moving a $p$th root of $p$. Over $K_0$ the Kummer kernel is an elementary abelian $p$-group with cyclotomic conjugation (all radicands lie in $K_0$), hence contained in the commutator. The maximal abelian quotient is cyclotomic, giving compatibility with the same R17 ray by R21's Chebotarev argument.

On this subfamily the problem for the second scalar is reduced to the displayed *specified* bilinear sum in (5) including its moving rank-one coordinate $\alpha_X$. Neither (8) of R21 nor the nonvanishing of its individual coefficient vectors establishes nonvanishing of (5).