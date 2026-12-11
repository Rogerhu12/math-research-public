# A lower-level meromorphic differential for the last additive difference

Use [the high additive test](R2119-the-high-additive-selmer-test-and-restriction-from-one-level-lower.md) and [the full filtration](R2119-the-entire-upper-ramification-filtration-above-every-noncyclic-second-projective-level.md) throughout, in the noncyclic case at the second level. Let $m\ge3$, $n=p+1$, $s=p^{m-1}$, $a=s/p$, $t=s^2$, $t'=a^2$, $L=L_m$, $H=L_{m-1}$, with all fields taken locally over $K$ as there. Write
$$
 \begin{split}
 b&=n(s-1)/(p-1),\qquad b'=n(a-1)/(p-1),\\
 B_2^*&=j+(n-j)p^2,\qquad B'=B_2^*(a^3-1)/(p^3-1),\\
 J_*&=B'+j a t',\qquad B=B'+B_2^* a t'.
 \end{split}
$$
In particular $J_*$ and $B$ are the two relative lower jumps of $L/H$. Here $J$ without subscript denotes the axis matrix of the high additive test. Put $T=\tau-1$, $\Delta=T^a$.

For each vertex $u$ at distance $m-1$ choose an arbitrary child $v=v(u)$, writing $x=x(u)$ for the initial line. Fix a path of auxiliary isogenies and a last sibling pair. The local marked curve at $u$ is denoted by $E_u$, with deformation coordinate $X_u$ in $H$, measured in a fixed chart of the common special endpoint. Then
$$
                        v_H(X_u)=t'.
$$
This follows from the noncanonical Hasse valuation, or from the transverse equation below. We may use a fine unramified prime-to-$p$ marking throughout to distinguish the deformation chart.

**Theorem.** There is a Laurent series $R$ over the residue field, depending on the special marked chart and the sibling input, with at most a simple pole. For some input the pole is simple. Set
$$
        R_c=\sum_u c_u\ell_{x(u)}(J)R(X_u),\qquad c_u\in\mathbf F_p.
$$
For the additive class $\sum_u c_u\Delta\lambda_{v(u)}$ the $q$-finite test at $p$ amounts exactly to
$$
              {\rm wt}_H dR_c>p a t'-(1-1/p^2)J_* .                        \tag{1}
$$
The criterion is applied for every input and transport required in the high additive test. We use logarithmic weights of ordinary differentials of Laurent expansions in characteristic $p$, truncating strictly below $v_H(p)-2t'$. This precision suffices in (1). Terms in $\Delta^2 B_m$ pass automatically by the integral marking relation of that test, so (1) covers the remaining quotient of the possible finite space.

## 1. The meromorphic ratio

Let $F$ be the field of the chosen leaf $v$, with $v_F(p)=ns$, $v_L=t v_F$. Extend the valuations without rescaling on adjoining the scalar frame as in the high additive test. Let $P$ be the transverse generator on $E_u$ toward $v$, $Q$ the reverse point added by $\tau^a$, and $w,y$ their formal parameters. Write $z=w^{p-1}$, $\rho=2/(p-1)$. Then
$$
          v_F(w)=1/(p-1),\qquad v_F(z)=1,\qquad v_F(y)=b+1/(p-1).
$$
We transport the common pairing root $\zeta$ with the fixed auxiliary path, so that $e_p(P,Q)=\zeta^{\ell_x(J)}$ in the normalized frame. This is the dual-isogeny identity for the pairing, since the composite dual sends $P$ to the initial generator $P_x$ and $Q$ is the forward image of $JP_x$.

Choose a formal parameter with Teichmüller scalar action on the universal deformation, and a deformation coordinate $X$ lifting a Hasse parameter. In characteristic $p$, multiplication by $p$ factors through Frobenius. Its series divided by $w^p$ is a series in $X$ and $z^p$, by the scalar action. At $z=0$ its constant coefficient has a simple zero in $X$. At $X=0$ the coefficient of $z^p$ is nonzero by height two. Hence the transverse branch is
$$
                         X=\psi(z^p),\qquad \psi'(0)\ne0,\quad\psi(0)=0.
$$
For the actual point we have
$$
                     X_u=\psi(z^p)+O_F(ns-p/(p-1)),                       \tag{2}
$$
using arbitrary unramified coefficient lifts. This follows by evaluating the series for multiplication by $p$ and dividing by $w^p$ before the implicit substitution. The discarded coefficients are divisible by $p$ before the division.

Use the ratio of pointed units for the last sibling pair in [the pointed unit identity](R2119-one-and-the-same-pointed-modular-unit-for-every-cyclic-derivative.md) and [the rational unit test](R2119-a-one-dimensional-rational-unit-test-on-the-pointed-auxiliary-curve.md). Normalize its multiplicative representative $f$ by taking the diamond projection of weight two with integer lifts of the exponents. It is a formal unit at the identity, since the orders of the two pointed factors there agree. On the characteristic-$p$ transverse branch put
$$
  G(w)=\left.\partial_y\log f(P+Q)\right|_{y=0},\qquad
  D_0(w)=\left.\partial_y e_p(P,Q)\right|_{y=0},
$$
where $\partial_y\log$ means the logarithmic derivative. For the second expression lift the finite flat Weil pairing to a formal series in the two coordinates, equal to $1$ at $y=0$. Its first derivative there is well defined on the branch in characteristic $p$. Indeed the ambiguity from the $p$-series of the second variable has derivative divisible by $p$, and the $p$-series of the first variable vanishes on the branch.

Under $w\mapsto h w$ for $h\in\mathbf F_p^\times$, both expressions transform by $h$. For $G$ the diamond projection supplies $h^2$ and the tangent variable scales by $h^{-1}$. For $D_0$ this follows from bilinearity. Thus $G$ starts in degree at least one, with nonzero linear coefficient for some sibling input by the path test of [rooted independence](R2119-independent-rooted-derivatives-over-every-projective-level-without-a-good-twist-assumption.md), §§2–3.

The order in $w$ of $D_0$ is exactly $p$. Indeed Taylor expansion of the actual pairing gives
$$
                \zeta^{\ell_x(J)}-1=D_0(w)y+O_F(2b+\rho),                 \tag{3}
$$
where (2) permits the use of the branch since the substitution error in the coefficient has order at least $ns-p/(p-1)>b+1/(p-1)$. The left side has order $ns/(p-1)$ as $\ell_x(J)\ne0$. Subtraction of $v_F(y)$ gives $p/(p-1)$. A series on the branch evaluates at $w$ with this order exactly when its order in the variable is $p$.

Consequently $G(w)/D_0(w)=U(z)$ is Laurent with at most a simple pole, attained for the indicated input. Define $R$ by
$$
                              R(\psi(z^p))=U(z)^p .                        \tag{4}
$$
It exists uniquely and has the same pole order since $\psi$ is an invertible change of parameter.

## 2. Linearization at the required precision

The normalized cutoff for the additive test is
$$
                     D=\frac{2pst}{p-1}=v_L(\zeta-1)+st .
$$
For the Kummer unit of the last difference, Taylor expansion gives
$$
   \frac{f(P+Q)}{f(P)}=1+G(w)y+O_F(2b+\rho)
                    =1+\ell_x(J)(\zeta-1)U(z)+O_F(>D/t).                 \tag{5}
$$
Indeed multiplication of (3) by $U$ loses at most one unit of $F$-order and
$$
                       2b+\rho-1-D/t=2(s-p)/(p-1)-1>0.
$$
Replacing $\zeta^{\ell_x(J)}-1$ by its linear part is valid since $2ns/(p-1)-1>D/t$. Products of two changes in (5) have order beyond the cutoff, even with arbitrary integer lifts of the scalar exponents. Thus the product for the linear combination has representative
$$
                      1+(\zeta-1)\sum_u c_u\ell_{x(u)}(J)U(z_v)
                                     \pmod{\text{orders }>D} .            \tag{6}
$$
An overall fixed nonzero scalar coming from the choice of the additive identification does not affect the criterion. We have used that the same pairing identification works on the entire fixed path.

## 3. An approximate root of the lower uniformizer

Write $e=v_L(p)=nst$, $e'=v_H(p)=na t'$. By the full filtration the relative logarithmic different is
$$
               W=(p^3-p)J_*+(p-1)B=e-B_2^* .
$$
For uniformizers $\pi_H,\pi_L$ one therefore has
$$
                    {\rm wt}_L d\pi_H\ge \min(e,W+p^3).
$$
Indeed differentiating the Eisenstein equation of $\pi_L$ over $H$ gives a unit coefficient of $d\pi_H$, and the coefficient of $d\pi_L$ has different order $W+p^3-1$. This only uses the identity modulo $p$ with logarithmic differentials, so if the order exceeds the truncation one obtains the lower bound. In particular $\operatorname{wt}_L d\zeta\ge\min(e-p^3,W)$ by expanding in a tame uniformizer $\pi_H^{1/(p-1)}$ after an unramified enlargement. This suffices to ignore the differential of $\zeta$ in (6), even with the pole of order $t$.

In the residue-characteristic expansion in $\pi_L$ all exponents of $\pi_H$ below $W$ are divisible by $p$. Choose a series $P_*$ of order $p^2$ in $\pi_L$ with
$$
                          P_*^p=\pi_H\pmod{\text{orders }\ge W}.
$$
For a Laurent series $g=\sum d_i\pi_H^i$ in $H$ of order at least $-t'$ write $g^\flat=\sum d_i^{1/p} P_*^i$. We use this operation only through weight $st$. In this range it is independent of the truncations above. Indeed
$$
                     W-p^3(t'+1)>pst,\qquad p^3(e'-2t')>pst .
$$
The first inequality accounts for replacing $\pi_H$ in a pole of order $t'$ by its approximation. The second accounts for the precision in expanding values with that pole. Accordingly $(g^\flat)^p$ agrees with $g$ in $L$ through order $pst$ after reduction in characteristic $p$. These comparisons can all be made by first clearing the poles, since $e-pst=st$ exceeds the losses.

Combining (2) and (4) gives
$$
                       U(z_v)=R(X_u)^\flat\pmod{\text{orders }>st}.         \tag{7}
$$
In fact both $p$-th powers agree with $R(X_u)$ through order $pst$. In evaluating a simple pole, replacing $X_u$ by (2) costs at most $2p$ further units of $F$-order and $ns-p/(p-1)-2p>ps$. Frobenius in characteristic $p$ now gives (7). The same calculation without the pole shows that $X_u^\flat$ agrees with $\psi^{(1/p)}(z_v)$ through order $st$, the superscript meaning coefficientwise inverse Frobenius.

## 4. Change of differential weight

For $\omega={\rm wt}_L(dP_*/P_*)$ the chain rule gives
$$
                         {\rm wt}_L d g^\flat=p^2{\rm wt}_H dg+\omega       \tag{8}
$$
through weight $st$, with the corresponding lower bound if truncated. Indeed the logarithmic coefficient of the differential is obtained by the same substitution on $\sum i d_i\pi_H^i$ and multiplication by $dP_*/P_*$. To determine $\omega$ use $g=X_u$.

The element $X_u$ is a uniformizer of the field of the single vertex $u$ by (2). The ratio between the logarithmic differential of any two uniformizers of this field is a unit. By §2 of the high additive test, and §2 of [the second-field additive test](R2119-exact-additive-descent-in-the-noncyclic-bad-second-field.md) when $m=3$, we thus have
$$
 {\rm wt}_H dX_u=(b'+1)t'-B',\qquad
 {\rm wt}_L dX_u^\flat={\rm wt}_L dz_v=(b+1)t-B .
$$
The latter uses the invertible series after (7) and $(b+1)t-B<st$, by $B/t\ge(n-j)a$. Inserting these equalities into (8) gives
$$
                 \omega=(b-b')t-B+p^2B'=(p^2-1)J_* .
$$
By (6) and (7), vanishing through weight $D$ of the logarithmic differential of the product is exactly vanishing through weight $st$ of $dR_c^\flat$. The depth at $D$ itself has exponent divisible by $p$ in the tame frame. Equivalently (8) gives (1), since $st/p^2=pa t'$. This proves the theorem.
