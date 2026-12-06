# R136 supplement. The original angular trace projected onto the two fixed old Legendre orbits

Use the Gaussian pencil $B=Q_\delta$, $C=Q_{\bar\delta}$ of R136, where $\delta=11-4i$, and write $R(z)=C(X(z))/B(X(z))$. All formulas in the old kernel use the period-$\Omega$ curve $E_1$ and $X=1/x^2$, with $E_1:y^2=x^3-x$, $D=d/dz$ for $\omega=dx/(2y)$. Pullback by $[2]$ to the doubled R87 frame is an isomorphism on each odd kernel used below. Let $I=E_1[\delta]$ and choose a nonzero generator $s_0$ of $I$. Put $\chi(as_0)=(a\mid137)$, extended by zero, and $\Theta f(z)=\sum_{s\in I}\chi(s)f(z+s)$. The choice of $s_0$ affects both factors in the next product by the same sign. There is one scalar $\kappa\in\mathbf Q(i,\sqrt{-\delta})$ such that
$$
           \frac{P_{137}(z)}{U(\delta z)}=\kappa\,\Theta R(z),
 \qquad \kappa^2=-1/\delta,\qquad
                \kappa\,\Theta(R^2)(0)=4.                                   \tag{1}
$$
These identities also give a normalized old trace for the entire varying auxiliary table.

## Exact Heisenberg projection

On the degree-$137$ line let $B_0(z)=U(\delta z)$, $C_0(z)=U(\bar\delta z)$. The translations on $I$ that fix $B_0$ are exactly
$$
                 \mathcal T_s g(z)=B_0(z)\frac{g(z+s)}{B_0(z+s)} .
$$
The multiplier extends without a zero or pole because $B_0$ has zero divisor $T_0+I$. The resulting operators multiply by addition on $I$, have order dividing $137$ and reflection $z\mapsto-z$ interchanges $\mathcal T_s$ and $\mathcal T_{-s}$. These conditions identify them with the odd Weyl lifts in the geometric Heisenberg group: two lifts differ by a scalar, and the reflection and odd-order conditions give its square and its $137$-th power equal to one. The identical argument for $E[\bar\delta]$ fixes $C_0$. The two subgroups are dual maximal isotropic subgroups by the perfect Weil pairing. In the finite Schrödinger representation the two invariant lines are the delta vector at zero and the constant vector in either order. Applying $\sum_s\chi(s)\mathcal T_s$ to $C_0$ therefore produces a nonzero multiple of the quadratic Legendre vector. In the model where the translations are modulations this is the ordinary nonzero quadratic Fourier sum; interchanging the two polarizations preserves the same line. Formula (3) of R43 is this very vector at the split old prime. The remaining finite characteristics and the holomorphic line are those of $U^{137}$ as in R43. This identifies the resulting section with a multiple of the actual $P_{137}$; dividing by $B_0$ gives (1) up to the common scalar. This argument keeps the full Weyl multiplier on every translate.

Here are exact computations fixing the scalar. The arithmetic is in
$$
          \mathscr A=K[X]/(X^{34}B(1/X)).
$$
It represents the unshifted $I^\times/\mu_4$: the coordinates in R136 are their reciprocals. Doubling on these coordinates is $X\mapsto16X(1-X)^2/(1+X)^4$, giving two orbits of $17$. For any $v$ in this algebra set $P_{17}(v)=\sum_{j=0}^{16}([2]^*)^jv$. Its trace from the degree-two subfield is $\operatorname{Tr}_{\mathscr A/K}(P_{17}(v))/17$. Four times the difference of its two values is the full signed sum with either choice of $s_0$. Apply this to $R^2$ and $D^4R$. If $u=16X^2(1-X),\ v=12X-20X^2$ and $L f=u f''+v f'$ for differentiation with respect to $X$, then $D^2 f=xLf$ and
$$
 D^4f=(6/X-2)Lf-4(1+X)(Lf)'+16X(1-X)(Lf)''.
$$
This follows by $Dx=2y$, $Dy=3x^2-1$. First take these derivatives of the rational function $C/B$, then pass to the finite algebra. The [exact Gaussian certificate](../scripts/r136-old-legendre-projection.mjs) gives
$$
 (\Theta D^4R(0))^2=-\delta\,32640^2,\qquad
        32640\,\Theta(R^2)(0)=4\,\Theta D^4R(0).                            \tag{2}
$$
The origin value and first three derivatives of $P_{137}$ vanish, its fourth derivative is $32640$, and $B_0(0)=1$. Thus $\kappa=32640/\Theta D^4R(0)$ with the selected generator, proving all normalizations in (1).

## The separable auxiliary trace

Let $Q$ be sufficiently large in the plus progression of R133. At the place of $i_0=i\bmod\bar\pi$, the endomorphism $[\bar\pi]$ specializes to Frobenius and $[\pi]$ is separable. Define over $K$
$$
       B_\pi(X(z))=U(\pi z)/U(z)^Q,\qquad n=(Q-1)/4 .
$$
Both characteristics agree ($\pi$ odd, $\pi\equiv1\bmod 2$) and this is a degree-$n$ polynomial for the same divisor reason as R136. Its divisor is $[\pi]^*[T_0]-Q[T_0]$. At the chosen place $[\pi]$ is étale, so the $Q$ translated kernel points are distinct after reduction. The value one at $O$ fixes the vertical divisor to be zero. In particular $B_\pi$ reduces to a polynomial of degree $n$, and is a unit on $E[\pi]$. For points $t$ of this kernel write the true arithmetic unary values as $U_{\rm ar}(t)$. The rigidified ratio from R85 gives $U_{\rm ar}(t)^Q B_\pi(X(t))=1$. In the residue field every element has a unique $Q$-th root, so
$$
 U_{\rm ar}(t)\equiv \frac1{B_\pi(X([u]t))},
 \qquad u\bar\pi\equiv1\bmod(\pi).                                         \tag{3}
$$
Here an ordinary integer representative for $u$ suffices; Frobenius acts by $[\bar\pi]$ on the actual kernel. In particular the congruence is independent of all such lifts.

Use the opposite orientation of R132 to compute $H_{i_0}(x)=H_{-i_0}(x^{-1})$ at the present place. Now its opposite kernel is exactly the separable $E[\pi]$. After replacing the generator by the entire kernel as in R133, its second argument is $[b]t$ with $b=\delta_0 x\bmod Q$, up to the unit from $\mu_4$ which fixes the unary. Pick $\beta\in\mathbf Z[i]$ satisfying $\beta\equiv b\bmod\pi$ and $\beta\equiv0\bmod\delta$. Since the two ideals are coprime this is always possible. The following rational function on the full reduction of $E$ is invariant under $I$:
$$
 w_b(Z)=\frac{1}{B_\pi(X([u\delta]Z))B_\pi(X([u\beta]Z))}.
$$
Indeed *both* endomorphisms annihilate $I$ as morphisms on this good reduction. Its values on $E[\pi]$ are exactly $U_{\rm ar}(\delta t)U_{\rm ar}(bt)$ by (3), and the same values occur on every translate $t+s$. Thus the Chinese-remainder lift proves whole-function invariance without requiring invariance of the original theta section. All the evaluation points in the sums are regular: their orders are odd, and the arguments of the two $B_\pi$ factors at $t+s$ lie in $E[\pi]$. For a rational function $f$ write $\operatorname{Tr}_\pi f(v)=\sum_{[\pi]t=v} f(t)$. Then
$$
 H_{i_0}(x)\bmod\bar\pi
          =-\frac{\kappa}{\pi}\sum_{s\in I}\chi(s)
                             (\operatorname{Tr}_\pi(w_b R))(s).               \tag{4}
$$
Indeed R132 with $A=-2$ first gives $-s_Q/\pi$ times the sum of $P_{\rm ar}(t)U_{\rm ar}(bt)$. R85 and R43 identify $P_{\rm ar}(t)/U_{\rm ar}(\delta t)=A(X(t))/B(X(t))$. Insert (1) and use the invariance just proved. Grouping the mixed $t+s$ over the $[\pi]$ fibres first gives $\operatorname{Tr}_\pi(w_bR)([\pi]s)$. On reindexing $s$, $\chi(\pi\bmod\delta)=s_Q$: at $\delta=11-4i$ the old root is $i=37\bmod137$, and the two old Legendre signs agree on the plus progression. This cancels the prefactor sign. The choice of $\kappa$ and $\chi$ in (4) is made together in the old division field; their product descends. Formula (4) is independent of the CRT lift and includes all original angular labels.

## The norm family and its endpoint

Let
$$
 \mathscr N_b(h)=
 \prod_{s\in I^\times}
 \left((\operatorname{Norm}_{[\pi]}(1+h\,w_bR))(s)\right)^{\chi(s)}
       \quad\text{in }\overline{\mathbf F}_Q(h)^\times .
$$
Then $\mathscr N_b(0)=1$ and $H_{i_0}(x)=-(\kappa/\pi)\,\partial_h\log\mathscr N_b(0)$ in the residue field. The leading coefficient quotient at infinity is exactly $1$. To see this, in the leading products the $w_b$ factors cancel between the two equally sized old groups. The divisor of $R$ is the difference of $T_0+E[\bar\delta]$ and $T_0+E[\delta]$ (the common $T_0$ cancels), so $\operatorname{Norm}_{[\pi]}R$ is a constant times $R$ because $[\pi]$ preserves these two translated sets. None of the finite factors vanishes on the odd mixed kernel. Finally the certificate computes that the product of $R$ on *each* of the two unshifted $17$-orbits is $(1-i)/512$. The constants and the four $\mu_4$ lifts thus cancel exactly.

The original function and endpoint determine different information here. The old trace of $R$ on the whole $I$ is constant because it descends and can have at most one simple pole on the elliptic quotient. At the origin its value is $-\delta$ by the same certificate. Since $\chi*\chi=137\,1_{\{0\}}-1$ for additive convolution on $I$, the inverse identity is $\Theta(P/U(\delta z))=\kappa(137R+\delta)$. On the original signed torus component, for every $s\ne0$ the projection of $\mathcal T_sP$ is $-P/136$: conjugation by old unit scalings averages the nonzero shifts and the full Heisenberg shift sum kills $P$. This follows either from mean zero of the Legendre vector or from its vanishing at position zero in the dual polarization. Consequently projecting the inverse identity to the original toric character gives zero on both sides.

One may replace $R$ by $R+g$ for a constant $g$ without changing $\Theta R$ or (4), because $w_b$ is $I$-invariant. Already on the old unshifted fibre the signed product $\prod_s(g+R(s))^{\chi(s)}$ is a nonconstant rational function of $g$: its first inverse-power coefficient at infinity vanishes and its second logarithmic coefficient is $-\Theta(R^2)(0)/2\ne0$ by (1). The R136 non-torsion period instead uses the actual numerator $A$ on $T_0+I$. The calculations above retain the complete varying source at $h=0$ and determine the endpoint for the original choice $g=0$. They do not turn the separate old endpoint into a nonvanishing assertion for $B_{\Im,Q}$.

## Status and provenance

All displayed identities are proved for the stated original section and normalization. The fixed R43 source, the R85 coherent rigidification, the R132–R133 original opposite-kernel trace, and the fixed R136 Gaussian pencil are the registered inputs. The separable-auxiliary trace formula (4) in this version is an identity after reduction at the indicated auxiliary place; no conversion of those characteristic-$Q$ values into study-prime exponents is inferred. Root and global independently regenerated the pencil from the original source and executed the complete finite Gaussian algebra certificate. The original full angular-product nonvanishing remains open.
