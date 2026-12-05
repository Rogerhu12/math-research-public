# R1. Linear local growth of the original shared rectangular denominator ideal

**Proved intermediate result.** We strengthen the logarithmic lower bound of 053b R50(8) for the very same global ideal (F) to a linear lower bound at each successful ordinary prime. We characterize the proposed superlinear norm route in terms of the weighted successful-prime sum. Neither the divergence of that sum nor infinite support is proved.

## 1. Statement

Use [053b R50(A)–(F)](https://github.com/Rogerhu12/math-research-public/blob/4b990d787ee8e355503545e414bca5718fd7b3ed/topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R50-one-original-rectangular-ideal-for-all-ordinary-primes.md) for the original marked Kronecker germ $J_d$, the shared native dilation lattice, its fixed finite exceptional set $S_0$, and $\mathfrak b_{N,M,d}$ in $\mathbf Z[i]$ representing (F) away from $S_0$. We retain the inert divided-power lattice unchanged. Use R50's integral Igusa comparison, two exact strip laws, and its actual finite-usual-primary nonzero quadratic assertion following (6). These are prior registered results, not new arithmetic assumptions.

Let $p>7$, $p\notin S_0$, be an ordinary study prime, $\mathfrak p\mid p$, and $\lambda_p(N,M)=v_{\mathfrak p}(\mathfrak b_{N,M,d})$. If the usual primary group of the original $E_d/\mathbf Q$ is finite, there is $\nu=\nu_{\mathfrak p,d}\ge0$ such that for all sufficiently large $e$ and $2\le J\le p-1$,
$$
 \lambda_p(J(p-1)p^e,J(p-1)p^e)\ge (J-1)p^e-1-\nu.       \tag{1}
$$
Writing $n=(p-1)p^e$, one has
$$
 p^e-1-\nu\le\lambda_p(n,2n)\le p^e+3(e+1)-1.            \tag{2}
$$
For all sufficiently large $H$,
$$
 \boxed{\lambda_p(H,H)\ge H/(3(p-1))-1-\nu.}              \tag{3}
$$
The thresholds may depend on the prime and the row. If the usual primary is infinite, the ideal exponent is zero by R50(B). Any newly excluded fixed small primes can be added to $S_0$.

## 2. The original quotient and its centered shell extension

Work over the ordinary unramified complete ring $W$ of R50, using its convention that $\pi$ is a unit and $\bar\pi$ has valuation 1. Pass from the native coordinates to its integral Igusa charts $X,Y$, which preserve all finite positive jet lattices and intertwine dilations. R50 identifies the full original germ with the Amice transform of the centered measure obtained from its unit-square restriction $\tau$ and the two shell laws. Absorb the unit scalar and the fixed unit pushforward of R50(5) into the measure; these commute with both shell laws.

Choose an integer $g>1$ generating $\mathbf Z_p^\times$ topologically, allowed locally in the shared lattice by R50(C). On measures write $\Delta_i=[g]_{*,i}-1$, and on their transforms write $D_i=[g]^*_i-1$ (differences, not invariant derivations). On the first Igusa variable this means substitution by $(1+X)^g-1$ minus identity.

The unit-square measures form the completed group algebra of the two multiplicative unit groups. On every nonprincipal tame pair one of the two differences is a unit, so its corresponding power can be divided integrally. On the principal pair $A=\Delta_1,B=\Delta_2$ are genuine coordinates. The identity measure of this pair is $\tau_0$, the product of the two normalized probability measures on the actual Teichmuller subgroups $\mu_{p-1}$. The residue of the original unit-square measure in the quotient by $(A^3,B^2)$ is
$$
 P(A,B)=c_{20}A^2+c_{11}AB+c_{21}A^2B,\qquad c_{ab}\in W.           \tag{4}
$$
There are no terms of degree zero or one by R50's unconditional original $I^2$. In the comparison R50(4) and the paragraph after (6), the underlying quadratic is $aX^2+b_1XY+c_1Y^2$, with $a=c_1$, and finite usual primary implies $2a-b_1\ne0$. Changing the separate group coordinates by unit linear terms and multiplying by a unit cannot make both the $A^2$ and $AB$ coefficients zero. Thus at a successful prime $(c_{20},c_{11})\ne(0,0)$. Put $\nu=\min(v_p(c_{20}),v_p(c_{11}))$, with $v_p(0)=+\infty$. No change of the original tame branch or twist has been made.

To lift (4) to the real integral native lattice, write $\eta=\epsilon/\pi$ (a unit), and
$$
 L_1(v,a)=(\bar\pi v,\pi^{-1}a),\qquad L_2(v,a)=(\pi^{-1}v,\bar\pi a).
$$
For a bounded measure $\gamma$ on the unit square define
$$
 \mathcal E(\gamma)(f)=\sum_{h,k\ge0}\eta^{h+k}
 \int f^{++}(L_1^hL_2^k(v,a))\,d\gamma,\qquad
 f^{++}(v,a)=f(v,a)-f(0,a)-f(v,0)+f(0,0).
$$
Uniform continuity gives uniform decay of the axis-subtracted test on shells as $\max(h,k)\to\infty$. Thus the double sum converges and defines a bounded measure, with norm at most that of $\gamma$. It commutes with both dilation differences. By the exact strip laws and axis deletion in R50, this construction applied to $\tau$ gives the original germ: remaining mass on the two axes is annihilated. Let $V=\widehat{\mathcal E(\tau_0)}$. Subtract the lift of (4) on the unit square, divide the remaining principal power series into the two indicated ideals, and divide the nonprincipal pairs as above. Extend these bounded preimages by $\mathcal E$. We get the identity of full positive-biaxis formal series
$$
 J_d^{\rm Igusa}
 =\sum_{(a,b)=(2,0),(1,1),(2,1)}c_{ab}D_1^aD_2^b V+
 D_1^3F_1+D_2^2F_2,\qquad F_i\in XYW[[X,Y]].                       \tag{6}
$$
In particular the regular terms belong to the actual two integral images, not just to their rationalization.

The positive raw moments of $V$ in $\log(1+X),\log(1+Y)$ are
$$
 \gamma_{k,l}=
 \frac{\mathbf1_{p-1\mid k}\mathbf1_{p-1\mid l}}
 {(1-\eta\bar\pi^k\pi^{-l})(1-\eta\pi^{-k}\bar\pi^l)},\quad k,l>0.     \tag{7}
$$
Indeed the two geometric shell sums converge for positive weights, and each Teichmuller average is 0 or 1. On the indicated support $\gamma_{k,l}\equiv1\bmod p$. The axis coefficients vanish by centering. The auxiliary probability measure is only a representative of the residue (4) of the actual source.

## 3. Integral rows on finite native jets

For $n=j(p-1)p^e$, $1\le j<p$, and $s\ge1$, define
$$
 \mathcal L_{s,n}(f)=[X^n]([g]^*-1)^{-s}f,\qquad
 A_s(n)=jp^e+s(e+1)-1.
$$
The rational inverse is defined on positive finite jets, being diagonal in the logarithmic coordinate with nonzero factors $(g^k-1)^{-s}$. The row $p^{A_s(n)}\mathcal L_{s,n}$ is integral on the entire Igusa jet lattice. Indeed for $a_k=((1+X)\partial_X)^k f|_{X=0}$ one has
$$
 \mathcal L_{s,n}(f)=\frac1{n!}\sum_{k=1}^n s(n,k)a_k/(g^k-1)^s
$$
where $s(n,k)$ are the signed integer Stirling numbers. The $a_k$ are integral for an integral input. Legendre gives $v_p(n!)=jp^e-1$; for $k\le n$ the denominators are units if $p-1\nmid k$, and otherwise $v_p(g^k-1)\le e+1$ by LTE. This also proves integrality with arbitrary integral coefficients in a second variable.

For $n_i=j_i(p-1)p^e$ define the row
$$
 \Phi_{j_1,j_2}=p^{A_3(n_1)+A_2(n_2)}
       [X^{n_1}Y^{n_2}]D_1^{-3}D_2^{-2}.
$$
It is integral on any rectangle containing these indices. Its value on the sum of the two original integral images lies in
$$
 p^{\min(A_3(n_1),A_2(n_2))}W,                                    \tag{8}
$$
since on the first image the inverse in the first coordinate cancels and contributes the full factor $p^{A_3(n_1)}$, and likewise on the second. By R50(C) and the integral Igusa change this is a test of the actual global lattice after completion, not a multiplication of different prime-dependent minors.

## 4. Leading reduction for both inverse powers

We prove the higher-power extension needed here rather than assuming that [7c4d R1](https://github.com/Rogerhu12/math-research-public/commit/5cac200029505699355046c96c581225c6d86378) for a single inverse automatically applies. Put $Q_g=(g^{p-1}-1)/p\in\mathbf Z_p^\times$ and adjoin $\rho$ with $\rho^{p-1}=-p$. The genuine $D_1^{-s}D_2^{-t}V$ has logarithmic expansion
$$
 \sum_{k,l>0}\frac{\gamma_{k,l}}{k!\,l!\,(g^k-1)^s(g^l-1)^t}
 \log(1+X)^k\log(1+Y)^l.                                        \tag{9}
$$
Scale $X=\rho Z,\ Y=\rho W_1$ ($W_1$ a variable) and multiply by $p^{(s+t)(e+1)-2}$. In the window with each degree strictly below $(p-1)p^{e+1}$, every coefficient is integral. For $k=(p-1)h$ in that window the scalar valuation in the first coordinate is
$$
 v_p\left(\frac{p^{s(e+1)-1}\rho^k}{k!(g^k-1)^s}\right)
 =s(e-v_p(h))+\frac{s_p(k)}{p-1}-1\ge0,
$$
with $s_p$ the base-$p$ digit sum. Equality holds exactly for $h=j p^e$, $1\le j<p$; these have digits $j-1,p-j$ at positions $e+1,e$. The second coordinate is identical. Also $\rho^{-1}\log(1+\rho Z)$ is integral and reduces to $Z-Z^p$, since $(m-1)/(p-1)-v_p(m)=0$ precisely at $m=1,p$. The non-surviving scalars give zero reduction in the finite rectangle. For the surviving weights Wilson and the two digits give $k!/p^{jp^e-1}\equiv-1\bmod p$; LTE gives $(g^k-1)/p^{e+1}\equiv jQ_g\bmod p$. Since $\rho^k=(-p)^{jp^e}$, the surviving scalar is $(-1)^{j+1}/(j^s\bar Q_g^s)$.

Set $U=Z^{(p-1)p^e},V_1=W_1^{(p-1)p^e}$. In characteristic $p$,
$$
 (Z-Z^p)^{(p-1)p^e}=U(1-U)^{p-1}\equiv U/(1-U)\pmod{U^p}.
$$
Because the annular factors in (7) are units with reduction 1, the double reduction is a product of two such one-variable finite sums. Removing the common $\bar Q_g^{-s}$, the coefficient of $U^j$ is
$$
 B_s(j)=\sum_{h=1}^j\frac{(-1)^{h+1}}{h^s}\binom{j-1}{h-1}.
$$
For the needed powers,
$$
 B_1(j)=1/j,\qquad B_2(j)=H_j/j,\qquad H_j=\sum_{h=1}^j1/h\in\mathbf F_p.       \tag{10}
$$
Indeed use $\binom{j-1}{h-1}=h\binom jh/j$, the binomial theorem, and the identity $\sum_{h=1}^j(-1)^{h+1}\binom jh/h=H_j$ obtained by polynomial integration of $(1-(1-z)^j)/z$ over $\mathbf Q$ and reduction. All denominators through $j$ are units.

Restoring the powers of $\rho$ at $(n_1,n_2)$ gives the exact normalized residue
$$
 \overline{p^{A_s(n_1)+A_t(n_2)}
 [X^{n_1}Y^{n_2}]D_1^{-s}D_2^{-t}V}
 =(-1)^{j_1+j_2}\bar Q_g^{-s-t}B_s(j_1)B_t(j_2).                \tag{11}
$$
The normalized quantity is integral even if the residue is zero. These are finite-coefficient calculations, not evaluation at a boundary of convergence.

## 5. The two actual quadratic coefficients and the full original obstruction

In (6) the three effective inverse powers in the test $\Phi$ are $(1,2),(2,1),(1,1)$. The exponent difference between the normalization of $\Phi$ and that in (11) is $(a+b)(e+1)$ for the term indexed by $(a,b)$. The cubic term is zero after normalizing by $p^{2(e+1)+\nu}$ and reducing once $e+1+v_p(c_{21})>\nu$. The two regular image terms are also zero after that normalization when $\min(A_3(n_1),A_2(n_2))>2(e+1)+\nu$, by (8). Both hold for all sufficiently large $e$ uniformly in $1\le j_i<p$. Put $\bar a=\overline{c_{20}/p^\nu}$ and $\bar b=\overline{c_{11}/p^\nu}$, not both zero. By (11) the actual normalized residue is
$$
 \overline{p^{-2(e+1)-\nu}\Phi_{j_1,j_2}(J_d^{\rm Igusa})}
 =\frac{(-1)^{j_1+j_2}}{\bar Q_g^3j_1j_2}
             (\bar a H_{j_2}+\bar b H_{j_1}).                    \tag{12}
$$
All terms are integral after the indicated normalization, and an actual integral preimage cannot cancel this residue.

For a square of side $J(p-1)p^e$, $2\le J<p$, choose $j_1,j_2\in\{J-1,J\}$. The four right sides cannot all vanish: their zero conditions differ by $\bar a/J$ or $\bar b/J$ because $H_J-H_{J-1}=1/J$. Thus one of the actual rows has valuation exactly $2(e+1)+\nu$ on the original source. A scalar $x$ putting that source into the shared lattice must satisfy, by (8),
$$
 v_p(x)\ge\min(A_3(n_1),A_2(n_2))-2(e+1)-\nu
             \ge (J-1)p^e-1-\nu.
$$
This is a lower bound on the exponent of the same R50 ideal, by completion and extension to $W$. It proves (1).

For $n\times2n$, take $j_1=1,j_2=1,2$. Since $H_1=1,H_2-H_1=1/2\ne0$, the two zero conditions cannot both hold. This gives the lower bound in (2); its upper bound is R50(D) at short side $n$, with $v_p(n!)=p^e-1$.

For an arbitrary sufficiently large square side $H$, set $x=H/(p-1)$, $e=\lfloor\log_p x\rfloor$, $J=\lfloor x/p^e\rfloor$. If $J\ge2$, monotonicity and (1) give $(J-1)p^e-1-\nu\ge x/3-1-\nu$. If $J=1$, apply (1) at scale $e-1$ with $J'=p-1$; this square fits inside the given square, and $(p-2)p^{e-1}\ge x(p-2)/(2p)\ge x/3$. This proves (3), for both Gaussian places by the conjugate comparison of R50. In particular the actual obstruction has linear growth at a successful place; along (2) its leading coefficient per short axis is exactly $1/(p-1)$.

## 6. Strength of the proposed superlinear norm route

Let $\mathcal S_d$ be the successful good ordinary study primes, excluding the fixed exceptions. Put $L_d(H)=\log N_{K/\mathbf Q}\mathfrak b_{H,H,d}$. Then
$$
 \boxed{\ \sup_H L_d(H)/H=+\infty\
 \Longleftrightarrow\ \lim_{H\to\infty}L_d(H)/H=+\infty\
 \Longleftrightarrow\ \sum_{p\in\mathcal S_d}\frac{\log p}{p-1}=+\infty.\ }       \tag{13}
$$
For divergence restrict to any finite subset of successful primes and apply (3) at both places. We obtain
$$
 \liminf_{H\to\infty}L_d(H)/H
 \ge\frac23\sum_{p\text{ in that finite subset}}\frac{\log p}{p-1}.
$$
The prime-dependent thresholds and constants are paid only for this finite subset before taking the limit. Conversely R50(B),(D) give zero exponent off $\mathcal S_d$ and for $p-1>H$. For $p-1\le H$, Legendre bounds $v_p(H!)\le H/(p-1)$ and $1+\lfloor\log_p(H/(p-1))\rfloor\le H/(p-1)$. Thus $L_d(H)/H\le8\sum_{p\in\mathcal S_d}\log p/(p-1)$. If the sum converges the sequence is bounded. The additional logarithmic term of R50(D) is then even $o(H)$ on summation by dominated convergence against these summable weights.

This is an assertion about the same original global ideal, not an arbitrary measure model. The superlinear norm route is stronger than mere infinite support: an infinite set of primes can have convergent weighted sum. The new estimates at already successful primes do not establish new successful primes; nor can the detecting rows be multiplied as if they were one fixed global minor. Neither completion standard is achieved. The remaining task is actual infinite support/nonvanishing, potentially without requiring weighted divergence.
