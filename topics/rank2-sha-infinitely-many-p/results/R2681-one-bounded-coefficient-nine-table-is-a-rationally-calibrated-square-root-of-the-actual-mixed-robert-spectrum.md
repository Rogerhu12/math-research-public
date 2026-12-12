# R2681 — One bounded coefficient-nine table is a rationally calibrated square root of the actual mixed Robert spectrum

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-bounded-coefficient-nine-table-is-a-rationally-calibrated-square-root-of-the-actual-mixed-robert-spectrum.md)。以下保留全部证明正文。

# One bounded coefficient-nine table is a rationally calibrated square root of the actual mixed Robert spectrum

Write $E_d:y^2=x^3+d$, $A=E_{225}$, $R=E_{5625}$, $D=E_9$, $K=\mathbf Q(\delta)$ with $\delta=\sqrt{-3}$. Use the same Robert marks as for [the positive mixed spectra](../notes/2026-12-12-two-nonnegative-integral-mixed-spectra-and-their-unequal-orders-at-the-actual-ordinary-center.md). At sufficiently large split $p$, for $\eta$ of exact wild order $p^i$, $h=i+1$, write
$$
 X_\eta=-J^2 c_{\eta,A}c_{\eta^{-1},R}/p^h,\qquad
 k_\eta=2-\eta(g)-\eta(g)^{-1}
$$
with compatible cyclic generators $g$. Write star for inversion of group elements alone. In particular it does not conjugate coefficients.

There is one fixed definite integral transfer vector of $D$ with a fixed old cubic marking, giving actual orbit sums $T_n\in\mathcal O_K[C_{p^n}]$ of mass zero, and one positive rational $q$ independent of $p,n$, with
$$
 T_n^*=\overline{T_n},\qquad X_\eta=q\,T_i(\eta)^2.                     \tag{1}
$$
The bar on a group ring acts on coefficients alone. Each orbit coefficient is a sum of at most $C(p-1)$ entries from a fixed finite table. In particular
$$
 L_n=(T_n-T_n^*)/\delta\in\mathbf Z[C_{p^n}],\qquad
 \|L_n\|_\infty\le C'(p-1)
$$
in the group basis. Define $V_n$ by
$$
             (g-1)V_n=L_n,\qquad \operatorname{aug} V_n=0
                   \quad\text{in }\mathbf Q[C_{p^n}].
$$
For $t=v_p U_A'(0)$ on the original physical branch, infinity permitted, **every entry** of the circulant $V_n$ has reduced denominator $p^{(n-t)_+}$. Every entry of $V_n V_n^t$ has reduced denominator $p^{(n-2t)_+}$, where the superscript on a matrix denotes transpose. Thus the actual integer-valued signed orbit, with no choice of a $p$-adic approximation, reads the *unsquared* valuation.

More precisely put $a=a_p(D)$, let $\alpha,\bar\alpha$ be its Frobenius roots with $\alpha$ the ordinary unit, and set
$$
 b=|(\alpha-\bar\alpha)/\delta|,\qquad
 w_j=2p^{j+1}-\alpha^{2j+2}-\bar\alpha^{2j+2}.
$$
For the calibrated minus sign $Y_\eta^-$ in [(2) of the sign determination](../notes/2026-12-12-a-single-cubed-conductor-sign-selects-the-positive-mixed-branch-that-retains-the-original-first-derivative.md), the zero-mass rational circulant with eigenvalues $w_{n-i}Y_\eta^-/k_\eta$ at all orders $p^i$, $1\le i\le n$, equals
$$
                            9q b^2 V_n V_n^t.                         \tag{2}
$$
The factor $9q b^2$ is a $p$-unit. Thus, after clearing a fixed exterior denominator, the mixed Gram matrix has exactly the stated second denominators. The rational constant in (1) works at all primes and levels simultaneously, as opposed to a separate square normalization at each conductor.

## The old vector and a coherent central origin

The ratios $225/9=25$ and $5625/9=625$ give inverse cubic twists, from $K(\sqrt[3]5)/K$. Orient its character $\Omega$ so that $\bar\psi_D\Omega=\bar\psi_A$, $\bar\psi_D\Omega^{-1}=\bar\psi_R$ in the ideal convention of the Robert formula. The two factors of the toric Rankin value for $(D,\Omega\eta)$ are therefore
$$
                   L_K(\bar\psi_A\eta,1)L_K(\bar\psi_R\eta^{-1},1).
$$
This follows by inducing $\bar\psi_D$ and conjugating ideals in the second factor. Both old signs are positive. The cubic character is trivial on the rational ideles. All old primes are among $2,3,5$, so the extra wild character is trivial locally there. At a new split prime its two ramified factors are inverse on the split torus and preserve the product sign.

Apply the old-vector construction in [the bounded cubic Brandt table, first section](../notes/2026-12-12-one-bounded-cubic-brandt-table-and-the-exact-prime-support-of-a-single-multiplicative-angular-residue.md) to this triple. For precision, toric distinction in the explicit Waldspurger formula of [Cai–Shu–Tian, §3](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf) gives the global definite algebra with $K$ embedded, spherical away from the old support. Choose its rational normalizer $j$ of $K$ integral and invertible away from the old support as in that construction. We can require the product of its old signs to be $+1$. Indeed the tensor of old local functionals transforms by the cubic character or its inverse. Composing with the simultaneous old $j$ interchanges these two distinct characters, so these functionals are independent. The sum of the functional and its $j$-translate is nonzero. Take the old level small enough for a witness and its translate, invariant under $j$. The right action squares to one by the trivial central character. The plus projection and the good Hecke eigenspace of the rational form $D$ are defined over $\mathbf Q$, so there is a rational witness in the plus projection. Scale to an integer-valued function $f$. This is a local test assertion, compatible with zero global period at the empty support.

Fix an old conductor $c$ recording these translates and $\Omega$, with only $\{\pm1\}$ as order units. From the spherical vertex follow a downward ray off the split apartment. At depth $n+1$ take the raw sum
$$
       \sum_{x\in\operatorname{Pic}(\mathcal O_{cp^{n+1}})}
                         \Omega(x) f(xg_{n+1})[x]_{C_{p^n}},
$$
using the label convention of the two displayed Hecke factors. Here $g_{n+1}$ in the argument of $f$ denotes the local translate, not the cyclic generator. The fiber size is the old class number times $p-1$ for all large $p$. At every depth the total mass is zero. The empty period vanishes by $L(A,1)=0$. At depth one the Hecke relation subtracts the two horizontal translates, each a multiple of that period. The subsequent trace relation has back-edge multiplicity $p$ and preserves zero.

For dagger equal to star and coefficient conjugation together the raw sum satisfies $T_{\rm raw}^\dagger=[\gamma_n]T_{\rm raw}$. In fact inversion followed by left multiplication by $j$ interchanges the two horizontal lines and carries the downward path to a downward path. The split unit torus acts transitively on these paths of each length (their endpoints have coordinates $(1,z)$ with $z$ a unit modulo $p^{n+1}$). The transporter has $\Omega$-value one. Its class in the indicated angular quotient is compatible in $n$, because the earlier segment is determined by the endpoint. The old sign is $+1$. Translate the raw array by $[\gamma_n^{1/2}]$, unique in this odd cyclic group. This gives $T_n^\dagger=T_n$ compatibly, without changing any complex absolute value. In particular $T_n(\eta)$ is real. The integral coordinate in $L_n$ follows from $(z-\bar z)/\delta\in\mathbf Z$ for $z\in\mathcal O_K$.

## One global square, including the missing first orbit

For the primitive character at depth $h$, the normalized local toric integral is $p^{2-h}/(p-1)^2$. To recall the calculation in [the repeated split calculation](../notes/2026-12-11-the-repeated-prime-shell-at-its-own-study-prime-and-the-integral-ordinary-point-quotient.md), shells of nonzero torus valuation integrate to zero since the distance between the two vertices is independent of units. At valuation zero the distance for unit ratio $z$ is $2(h-\min(h,v_p(z-1)))$. The primitive character kills the earlier balls. Thus the raw result is $(1-\phi_2)/((p-1)p^{h-1})$ for $\phi_2=(a^2-p-1)/(p(p+1))$. The adjoint normalization in [the split integral, (7)](../notes/2026-12-11-the-split-ring-class-system-of-companion-quotients-and-its-exact-central-value-ratio.md) gives the asserted factor. The fixed cubic twist is unramified at $p$ and has no effect on this computation. Multiplying by the squared index $((p-1)p^{h-1})^2$ leaves exactly $p^h$. All remaining factors in the Waldspurger formula are fixed. It follows that
$$
     T_i(\eta)^2=C p^h L_K(\bar\psi_A\eta,1)L_K(\bar\psi_R\eta^{-1},1),
                   \quad C>0 .
$$
The Robert formula has precisely these terms times $p^h$ with a fixed positive multiplier for $X_\eta$. Hence (1) with a positive constant $q$ holds without dividing by any possibly vanishing special value. To see rationality, take any order $p^2$ character. Its product is nonzero by [the genuine cubed-conductor calculation](../notes/2026-12-12-a-nonzero-conductor-p-cubed-central-norm-with-exact-study-valuation-four-times-the-original-ordinary-weierstrass-degree.md). In $K(\mu_{p^2})$ both $T_2(\eta)$ and $X_\eta$ have conjugates over $K$ given by the same relabeling of $\eta$ (for $X$ the two Robert translation factors cancel). Thus $q$ belongs to $K$ and is real. This proves the assertion also in the case of a vanishing first orbit.

## Stabilization and the signed branch

Write $m=p^n$ and $N_n=\sum_{j=0}^{m-1}g^j$. In the chosen ordinary embedding the centered arrays give an integral bounded measure $\mathscr T$ by
$$
  \alpha^{n+1}\mathscr T_n
     =T_n-\alpha^{-1}\operatorname{Ver}_{n-1}^n T_{n-1},\quad n\ge1,      \tag{3}
$$
where transfer sums all $p$ lifts. The value at depth zero is zero. Indeed projection of $T_{n+1}$ is $aT_n-\operatorname{Ver}_{n-1}^n T_{n-1}$ by the adjacency relation at depth $n+1\ge2$. A back edge carries the same old weight, as $\Omega$ is trivial on the local units. The rational central homothety also has weight one. Each earlier class at depth $n$ occurs with its $p$ lifts at depth $n+1$, and the centering translations respect projection. Projection of transfer is $p$ times its input. These identities and $a-p/\alpha=\alpha$ prove the compatibility. At a primitive test $\mathscr T(\eta)=\alpha^{-h}T_i(\eta)$.

The two ordinary unit roots for $A,R$ have product $\alpha^2$ by the inverse cubic twists. Thus (1) gives $q\mathscr T^2=F$ as bounded series for the branch $F$ in [the mixed primitive identity, (4)](../notes/2026-12-12-denominator-free-positive-integer-traces-of-the-mixed-robert-product-recover-the-original-ordinary-central-derivative.md). This follows at the primitive characters and then by Weierstrass uniqueness. In the common marks of the sign determination, $F=c_p Z^2$ with $c_p$ a scalar unit and $Z=U_A U_R^*$, where $U_R$ is a unit. Thus $\mathscr T$ is a constant unit times $Z$, by factoring the difference of the squares in a coefficient extension. As $\mathscr T(0)=0$, we have
$$
                  v_p(\mathscr T'(0))=t.
$$
In addition $q\mathscr T\mathscr T^*=c_p ZZ^*$. Consequently the calibrated minus sign is exactly
$$
 Y_\eta^-=q\big(T_i(\eta)-T_i(\eta^{-1})\big)^2
         =3q\,|L_i(\eta)|^2 .                                         \tag{4}
$$
Here the final absolute value is complex, since $L_i$ is an antisymmetric integer array. There is no undetermined sign left at higher conductors.

## The integral first difference

Identify the measure variable with $g-1$. For any zero-mass array $H$ let $d_n(H)$ be its linear coefficient modulo $p^n$. This is well defined by $g^{p^n}=1$. Since transfer multiplies this coefficient by $p$ on zero-mass arrays, (3) gives
$$
 d_n(T_n)\equiv\alpha^{n+1}\mathscr T'(0)+\bar\alpha\, d_{n-1}(T_{n-1})
       \equiv\frac{\alpha^{n+2}}{\alpha-\bar\alpha}\mathscr T'(0)
                         \pmod {p^n}.
$$
The second congruence is induction starting modulo one, using $v_p(\bar\alpha)=1$. Inversion negates this coefficient, so $d_n(L_n)=2d_n(T_n)/\delta$ modulo $p^n$. The multiplier has unit valuation at every prime considered. Thus $d_n(L_n)$ has truncated valuation $\min(t,n)$.

Choose an integral solution $(g-1)V=L_n$ by zero mass, and put $z=\operatorname{aug} V$. Then $z\equiv d_n(L_n)\bmod m$ and
$$
              V_n=V-z N_n/m,\qquad
              V_n V_n^*=V V^*-z^2 N_n/m.
$$
This proves both exact common denominators, including when $t=\infty$. On a character of order $p^i$ the unstabilized array at depth $n$ evaluates to $s_{n-i}T_i(\eta)$, where
$$
 s_j=(\alpha^{j+1}-\bar\alpha^{j+1})/(\alpha-\bar\alpha).
$$
This follows at once from (3), with transfer zero at the primitive level and multiplier $p$ thereafter. The same formula holds for $L_n$ since $s_j$ is a rational integer. Now $w_j=3b^2s_j^2$ and $b$ is an integer prime to $p$ by ordinarity. Applying (4) character by character proves (2), including the zero constant eigenvalue. The [full usual-primary comparison](../notes/2026-12-11-the-ordinary-physical-first-derivative-detects-finiteness-in-both-directions-and-its-mixed-point-height-fixes-the-scale.md) shows that some nonintegral entry at some depth is equivalent to finiteness of the whole original usual primary at this $p$. It remains to force such entries for infinitely many different primes.
