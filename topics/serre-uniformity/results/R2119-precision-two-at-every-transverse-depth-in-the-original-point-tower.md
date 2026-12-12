# Precision two at every transverse depth

Use the notation of [the precision-two theorem on the first higher layer](R2119-precision-two-for-all-transverse-hilbert-symbols-at-level-p-squared.md). We retain its coefficientwise congruence of good supersingular short lifts over $\mathbf Z_p$, and allow $P$ to have order $p^n$ for any $n\ge2$. Thus
$$
    q=p^2,\qquad e=q-1,\qquad Q=q^{n-1},\qquad
       e_n=eQ,\qquad s=(q+p)Q=e_n+(p+1)Q.
$$
Take $P_1=[p^{n-1}]P$, $\pi=t(P)$, $L=\mathbf Q_{p^2}(E[p^n])$ and labels $[m]P+R$ with $R\in E[p]$.

**Theorem (proved).** The precision-two conclusion on the first higher layer holds at every $n$. In particular all these transverse $p$-Hilbert symbols of coordinate ratios and of the functions of order twelve at all depths are determined simultaneously by the short equation modulo $p^2$. The identification takes $U_E(t(P_1))$ to the same $\lambda$ for $E'$ and uses the same first-torsion labels for all offsets. It allows any primitive preimage $P'$ of that first point under $[p^{n-1}]$.

## 1. Uniformizers and variation

Use §§2–3 of the first higher layer calculation with these replacements. In the definition of $A_E,U_E$ and of $h$ in the variation of $A_E$ retain the multiplication series $[p]_E$. In the lift of $\zeta_p$, in $V_E$, and in the parameter of the first-level offset, replace $M_E(T)$ by
$$
      M(T)=[p^{n-1}]_E(T)\equiv \epsilon T^Q\bmod p,\qquad
                             \epsilon=(-1)^{n-1}.
$$
For $M$ and $M'$ the congruence modulo $p^2$ still holds by composition. In particular the lift of $p$ is
$$
   p=\pi^{e_n}\left(A_E(M(\pi))-
                          \frac{M(\pi)^e-\pi^{e_n}}p\right)^{-1}.
$$
As before, the series in parentheses is a unit congruent to $1+O(T^{4Q})$ modulo $p$, and its reduction is the same for both lifts. The two lifts of $\zeta_p$ have equal reduction and their inverse denominators have the form (4) there. For offset $R_u$ set $w=\epsilon u$ in the formulas for the leading coefficient and its variation, since $\epsilon^p=\epsilon$.

Choose the scalar representatives for the original labels in
$$
              -(p^{n-1}-1)/2\le m\le (p^{n-1}-1)/2,
$$
absorbing the multiples of $p^{n-1}$ into the offsets. Then a nonzero scalar for a label or a sum or difference has the form $m=p^i u_0$ with $p\nmid u_0$ and $0\le i\le n-2$. On reduction the order of its parameter is $d=q^i\le Q/q$, since $[p]_E(T)=-T^q$ there. When the scalar is zero the order is $Q$ for a nonzero label, as before. This is all that is needed for the Laurent lift replacement, the depth bounds and the linear Taylor calculation. In particular $2e_n-Q>s$, and the first variations of the relative units have depth at least $s-2Q$. We again have just to prove
$$
                     [T^{Q-1}]\mathcal H_R\Lambda_G\,\omega/dT=0      \tag{1}
$$
as in (9) there, for the two directional derivatives of arbitrary products.

## 2. The imprimitive zeta function

Write $H_m=\zeta(mz)-m\zeta(z)$ for any nonzero integer $m$. It is regular at the generic point of the good special fibre, also when $p\mid m$. Indeed the chord sum for multiplication, using the tangent for doubling, still has well-defined reduction on the generic point, since distinct multiplication maps up to sign stay distinct on the special curve. Denote reduction implicitly on that curve. Write $D=d/\omega$ and
$$
                    \mathcal P=-D^{p-2}x/\beta .
$$
With $\beta=[X^{p-2}](X^3+\bar A X+\bar B)^{(p-1)/2}$ on the short special curve $y^2=x^3+\bar A x+\bar B$, by [R1763](R1763-original-supersingular-Cartier-Kronecker-moments-and-four-marked-CM-Hasse-digits.md), §§1 and 3 this is an odd rational function with only a pole of order $p$ at $O$, $d\mathcal P=\omega$, and
$$
  \mathcal P(X+Y)-\mathcal P(X)-\mathcal P(Y)
                      =-\beta^{-1}L(X,Y)^p,\qquad
  L(X,Y)=\frac{y(X)-y(Y)}{x(X)-x(Y)} .
$$
Here the identities are identities of rational functions and $\beta\in\mathbf F_p^\times$. For clarity the addition identity follows also since in $X$ the left side is a $p$th power with poles only at $O,-Y$, whose principal terms agree with those on the right, and the constant after subtraction is zero at $O$.

For $i\ge1$, on the special curve we have
$$
 \boxed{\quad H_{p^i u_0}(X)=
          (-1)^{i-1}\beta\,
                     \mathcal P([u_0]X)^{p^{2i-1}}.\quad}             \tag{2}
$$
Indeed the defect of additivity of $H_p$ is $L([p]X,[p]Y)-pL(X,Y)=-L(X,Y)^q$ by scalar Frobenius. It is also the defect of $\beta\mathcal P^p$. Their difference is an additive rational function on an elliptic curve and hence zero. For example a pole would give infinitely many by translating, so it is constant and additivity kills the constant. Now $H_{pm}=H_p\circ[m]+pH_m$ in characteristic zero. Reducing and using $[p]=-\operatorname{Frob}_q$ gives (2).

For a point $R$ of order prime to $p$, the weight-one value $b(R)$ of the first higher layer calculation satisfies
$$
                  \mathcal P(R)=-\beta^{-1} b(R)^p\qquad (R\ne O).
                                                                    \tag{3}
$$
Indeed the function $b$ on a torsion group of order prime to $p$ has addition defect $L(X,Y)$ on nonzero inputs and sum by the zeta formula, using the tangent when needed. Thus $\mathcal P+\beta^{-1}b^p$, assigned zero at the origin, is additive. Pairs with zero sum follow by oddness. The group has order prime to $p$ and the target has exponent $p$, proving (3).

## 3. The longer Cartier calculation

For any scalar $m$ from §1 and any nonzero $l$ prime to $p$, one has
$$
               [T^{Q-1}] H_m H_l\,\omega/dT=0.                       \tag{4}
$$
If $m$ is prime to $p$, the proof of (1) on the first higher layer works with $2(n-1)$ Cartier iterations in place of two. At the end replace $[-p]R$ by $[(-p)^{n-1}]R$ in the weight-one factor. The same full-level weight-two argument applies.

Otherwise write $m=p^i u_0$ with $1\le i\le n-2$. We have $\mathcal C(H_l\omega)=H_l\omega$ for Cartier $\mathcal C$, since $lH_l\omega$ is the logarithmic differential of the division function. By (2), after $2i-1$ Cartier steps it remains to apply
$$
                          r=2(n-i)-1\ge3
$$
steps, up to a nonzero scalar, to
$$
                         \xi=\mathcal P([u_0]X)H_l(X)\omega .
$$
Its poles have order at most $p+1$, at points of order prime to $p$. Its residue at $O$ is zero by parity. At a nonzero point $R$ the residue is
$$
      c_R=-\beta^{-1} d_R^p,\qquad
      d_R=b([u_0]R)\,\frac{\mathbf 1_{[l]R=O}}l
         +\frac{\mathbf 1_{[u_0]R=O}}{u_0}\big(b([l]R)-l b(R)\big).   \tag{5}
$$
To check this, if $[u_0]R\ne O$ use (3). If $[u_0]R=O$, in the short translated parameter $t_R$ the only polar term of $\mathcal P([u_0]X)$ is $-\beta^{-1}u_0^{-p}t_R^{-p}$, since its differential is regular and its pole order is $p$. Its constant vanishes by oddness. The coefficient of degree $p-1$ in $H_l\omega/dt_R$ is the $p$th power of its constant term by Cartier invariance. The latter constant is $b([l]R)-l b(R)$, even at its simple poles. This proves (5).

Subtract the logarithmic differentials $c_R\rho_R$ of the first higher layer argument for all $R\ne O$. The result has zero residues and poles of order at most $p+1$. After one Cartier application it has at worst double poles with no residues, after two it is regular, and after three it vanishes by supersingularity. Thus the $p^r$th power of the remaining constant coefficient of $\mathcal C^r\xi$ at $O$ is
$$
        -\sum_{R\ne O} c_R b(R)^{p^r}
       =\beta^{-1}\left(\sum_{R\ne O}
                    d_R b([(-p)^{n-i-1}]R)\right)^p .
$$
The inner sum is zero. Indeed (5) expresses each $d_R$ in terms of weight-one values with $p$-integral rational coefficients, and this sum over the full torsion set is the reduction of a holomorphic modular form of full level and weight two as in §1 of the first higher layer argument. This proves (4).

We record two residue calculations needed for the error terms. For $l$ prime to $p$ and the same $m$ as above,
$$
   \operatorname{res}_O H_m x([l]X)\omega=0,\qquad
   \operatorname{res}_O x([m]X)H_l\omega=0 .                         \tag{6}
$$
For both indices prime to $p$ this is immediate from the short expansions. Otherwise, for the first equality apply Cartier once using (2) and $\mathcal C(x([l]X)\omega)$ a constant multiple of $\omega$. If $i=1$ the remaining differential is proportional to $\mathcal P([u_0]X)\omega$, an exact differential since $d\mathcal P([u_0]X)=u_0\omega$. If $i>1$ the remaining function times $\omega$ has a $p$th power coefficient and a further Cartier application kills it. For the second equality apply $2i$ Cartier steps using $x([m]X)=x([u_0]X)^{q^i}$ and Cartier invariance of $H_l\omega$. The residue is then zero by the prime-to-$p$ case. In each use, Cartier takes the $p$th root of a residue.

## 4. Finishing the variation

Use (10) of the first higher layer calculation with the new scalar representatives. Modulo $p$ the same expansion holds with the precision $O(T^{3Q-4Q/q})$ in place of $O(T^{3Q-4})$. We explain how to make the expansion when $p\mid m$. Work first at the generic point of the special curve with the offset variables formal. For a nonzero scalar, $[m]X$ is a nonconstant map also on the special curve. Consequently expansion of the rational slope at these labels, with the exact simple terms from zero scalars removed, is integral at this generic point. Its first three coefficients are the rational functions given by the zeta computation in characteristic zero and hence reduce to $H_m$, $-x([m]X)$ and $-(Dx)([m]X)/2$ in the corresponding translated terms. No reduction of a characteristic-zero Laurent expansion of $1/[m]_E(T)$ at zero is used.

For the pole bound work now over $k((T))$. The regular remainder of the chord series after removing the three simple terms is integral as in the first higher layer computation. The term $1/([m]_E(T)+_E W_j)$ for $m\ne0$ has pole order at most $(a+1)q^i$ in offset degree $a$, since the order of $[m]_E(T)$ is $q^i$. Thus from degree three on the terms have order at least $3Q-4Q/q$ after substitution. For the exact zero-scalar terms the first coefficient still suffices. This proves the precision assertion.

As before write the two expansions
$$
   \mathcal H_R=\alpha T^{-Q}+H+T^Q X_1+T^{2Q}Y_1+\cdots,\qquad
   \Lambda_G=K+T^Q X_2+T^{2Q}Y_2+\cdots .
$$
In the second expansion all the nonzero scalars that contribute are prime to $p$ since the multiplier is the scalar itself. Hence its coefficient functions have pole orders at most $1,2,3$ in the three displayed terms and $K\omega$ is a logarithmic differential. In the first expansion the corresponding bounds after the leading term are $Q/q,2Q/q,3Q/q$. With these bounds the terms needed in (1) are exactly the ones in the first higher layer theorem. The term $HK$ is zero in (1) by (4). For $\alpha T^{-Q}K$ use the $2(n-1)$ iterations of Cartier on $K\omega$, and for $\alpha X_2$ use $\mathcal C^2(x([l]X)\omega)=0$ for the prime-to-$p$ scalars $l$ there. The residues of $H X_2$ and $K X_1$ vanish by (6), and $\alpha Y_2$ again needs only the short expansion. This proves (1) and the result at every layer.
