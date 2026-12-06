# A height-two Cartier formula for the full quadratic chirp at inert conductor $p^3$

**Proved intermediate result.** The infinitude target remains open.

Let $E=E_1:y^2=x^3-x$ with uniformization by $\Omega\mathbb Z[i]$, Néron differential $\omega=dx/(2y)$, invariant derivative $D$ dual to $\omega$, and $t=-x/y$. In particular $dt/\omega=1$ at the identity. Fix $d=137$ or $219$, $F=4d$, and the finite character $\varepsilon$ with $\psi_d((v))=\varepsilon(v)v$. At a sufficiently large prime $p\equiv3\bmod4$ set $m=p^3,\ K_p=-D^{p-2}x$. We evaluate the actual scalar
$$
 C_m(B)=\!\!\sum_{\substack{v\bmod Fm\mathbb Z[i]\\(v,F)=1}}
       \bar\varepsilon(v)^p\cos(2\pi B Nv/m)
             K_p\big(\Omega v/(Fm)\big),\qquad p\nmid B.                \tag{1}
$$
All normalizations in (1) concern these particular functions. Its comparison with a signed modular symbol uses the separate weight-$p+1$ interpolation.

Write $Q_b=\Omega b/F,\ w_b=\bar\varepsilon(b)^p$ for $b\in(\mathbb Z[i]/F)^\times$. As $p\equiv3\bmod4$, the finite weights $w_b$ are fixed. Put
$$
 R_d(Z)=-\sum_b w_b\,
    \frac{Dx(Z)-Dx(Q_b)}{2\big(x(Z)-x(Q_b)\big)} .
$$
The zeta addition formula and $\sum_b w_b=0$ give $DR_d(Z)=\sum_b w_b x(Z+Q_b)$. The sum of weights vanishes since $\varepsilon(i)i=1$. This $R_d$ is a fixed old rational function, regular at $O$; its differential $R_d\omega$ has only simple poles with residues $-w_b$ at $-Q_b$. Work over a residue field $k$ containing all old markings and $\mathbb F_{p^2}$. All Frobenii below are relative to $k$.

For $G_j=E[p^j]_k$, define its integral quadratic character function
$$
 q_j(T)=e_{p^j}(T,[i]T).
$$
Use $q_2^{(p)}$ on the Frobenius twist with endomorphism $[i]^{(p)}$. If $\Xi_d=C_{\rm rel}(R_d\omega)$, the resulting differential on this twist, then
$$
 \boxed{\quad \frac{C_m(B)}{p^3}\bmod p
    =[t^{p^4-1}]\,
       \frac{q_2^{(p)}(t)^{BF^2}+q_2^{(p)}(t)^{-BF^2}}2
       \frac{\Xi_d}{dt} .\quad}                                       \tag{2}
$$
The normalized scalar on the left is integral in the unramified old field at the study prime. The power series of the pairing on the right is used only on its finite flat kernel, so any lift modulo $t^{p^4}$ gives the same answer.

**The whole finite-flat trace.** Write $v=mb+Fw$ via CRT. The old weight contributes the scalar $\bar\varepsilon(m)^p=-1$: the original constituent at the inert ideal $(p)$ has $\psi_d((p))=-p$ (the unramified rational quadratic twist evaluates at $p^2$). The varying point is $T=w\Omega/m\in E[m]$, with exponent $BF^2Nw$. In the oriented complex period basis $\Omega,i\Omega$, the determinant of the coordinate pair $w,iw$ is $Nw$. Hence the cosine is exactly the half-sum of the two opposite powers of the Weil pairing, independently of the choice between reciprocal conventions for that pairing. Perfect integral Weil duality on the good elliptic curve extends these weights over the finite flat kernel. No values on a single axis have been substituted for the two-dimensional sum.

For clarity, functions on the kernel lift locally to the formal source; the ambiguity is a multiple of $[m](t)$. This follows from the finite flat local model $W(k)[[u]]\to W(k)[[t]],\ u=[m](t)$; after the fixed good old extension the same assertion holds there. For a regular lift $f$, the relative trace on invariant differentials satisfies in characteristic zero
$$
         [m]_*(f\omega)=m^{-1}\operatorname{Tr}_{[m]}(f)\,\omega.
$$
It is integral and commutes with reduction: the trace on relative differentials for a finite flat map of smooth curves is the duality trace. Locally this can also be read as the coefficient-of-the-top-power functional on the monogenic Weierstrass algebra with its dualizing generator. Evaluating at $u=0$ gives the full generic sum divided by $m$. The special-fiber map is $[p^3]=[-1]\circ {\rm Fr}^{6}$, since the trace of $\mathbb F_p$-Frobenius is zero and its square is $[-p]$. In the parameter $t$ this map pulls back $u$ to $-t^{p^6}$. The relative trace for $u=t^{p^6}$ on the formal disk sends $t^{p^6-1}dt$ to $du$ and the lower powers to zero; the negative sign in the parameter multiplies this residual functional by $-1$. Equivalently apply relative Cartier six times. In particular ${\cal L}(f\omega)=[t^{p^6-1}]f\omega/dt$ vanishes on exact differentials since $p^6=0$ in $k$. All old points avoid the poles in the formal residue disk.

**Differentiating the pairing.** The invariant derivation preserves the ideal $(t^{p^{2j}})$ in characteristic $p$ and acts on $G_j$. Bilinearity and the Rosati adjoint $i^\dagger=-i$ give
$$
    q_j(T+S)=q_j(T)q_j(S)e_{p^j}(S,[i]T)^2 .
$$
It follows that $L_j=Dq_j/q_j$ is a nonzero additive homomorphism $G_j\to\mathbb G_a$. Indeed $q_j(-T)=q_j(T)$, hence $Dq_j(0)=0$, and restricting the last pairing in $S$ to $\ker{\rm Fr}\simeq\alpha_p$ gives, by perfect Cartier duality, a surjection $G_j\to\alpha_p^\vee=\alpha_p$. Differentiating a character of $\alpha_p$ at the identity is a nonzero linear coordinate on this dual. The additional factor $2$ is a unit. The kernel therefore has length $p^{2j-1}$, and in $k[[t]]/(t^{p^{2j}})$ its ideal is exactly $(t^{p^{2j-1}})$. The homomorphism factors through ${\rm Fr}^{2j-1}$, whose kernel has this same ideal. Thus $DL_j=0$ and $L_j=c_j t^{p^{2j-1}}+O(t^{2p^{2j-1}})$ with $c_j\ne0$. The base curve, parameter and derivative descend to $\mathbb F_p$. Coefficient Frobenius on the quadratic extension sends $q_j$ to $q_j^{-1}$ because it sends $i$ to $-i$. Consequently $c_j^p=-c_j$, so $c_j^{p-1}=-1$. For any integer $b$ prime to $p$ this proves the identity on $G_j$
$$
       D^{p-1}(q_j^b)=q_j^b(bL_j)^{p-1}
                    =-q_j^b t^{(p-1)p^{2j-1}}.                       \tag{3}
$$

The old kernel summed with its weights is $-D^{p-1}R_d$. Move its $p-1$ derivatives onto the pairing by the product rule and ${\cal L}(df)=0$. There is no sign from these $p-1$ integrations by parts. The four negative signs come from the fixed old CRT factor, the trace for $-t^{p^6}$, the minus in the old kernel, and (3). Their product is positive. We are left with the coefficient in degree $p^5-1$ of $R_d\omega/dt$ times the two pairing powers on the subgroup $\ker{\rm Fr}^5={\rm Fr}^{-1}(E^{(p)}[p^2])$.

On this subgroup the pairing $e_{p^3}$ equals the pullback of $e_{p^2}$ by Frobenius on both arguments. For example the latter is the theta commutator of $\mathcal O(p^2 O)$ on the twist. Its Frobenius pullback is $\mathcal O(p^3 O)$, and the commutator on the inverse image of its theta kernel is functorial. Reciprocal conventions agree on both levels. This proves $q_3=q_2^{(p)}\circ{\rm Fr}$ on the subgroup, retaining the conjugated endomorphism. The coefficient-of-degree-$p^5-1$ trace can now remove one Frobenius from this pulled-back weight and apply relative Cartier to $R_d\omega$. This gives (2).

**Only fixed old logarithmic differentials occur.** The real and imaginary parts of the old residue divisor have degree zero and are supported on $F$-torsion. Multiplication of both divisors by $F$ is principal. Choose fixed rational functions $f_R,f_I$ over a fixed finite old field with these multiplied real and imaginary residue divisors. Then $R_d\omega-(d\log f_R+i\,d\log f_I)/F$ is holomorphic. Supersingularity gives $C_{\rm rel}(\omega)=0$, while $C_{\rm rel}(d\log f)=d\log f^{(p)}$. Therefore $\Xi_d=(d\log f_R^{(p)}+i\,d\log f_I^{(p)})/F$; the scalar $i$ remains outside the relative Cartier operator. This exhibits explicitly the finite Frobenius relabeling of fixed rational old functions.

**The genuine weighted test.** Take $N=32d^2=2F^2,\ \kappa=1+p,\ c=J(-1/2)$ with $J$ the exponent of the principal unit modulo $p^2$. Run $B'=b+pt,\ 1\le b<p,\ 0\le t<p$ once, take $B=F^{-2}B'\bmod p^3$ and set $A\equiv-(2B')^{-1}\bmod p^3$. Then $A\bmod p^2$ runs over every required unit exactly once and $J(A)=c+q_p(b)-t/b$ in $\mathbb F_p$. Set $b_0=b(c+q_p(b))$, $W_\pm=(q_2^{(p)})^{\pm 1}-1$, and
$$
 S(W)=\sum_{b=1}^{p-1}b^{-2}(1+W)^b
 \left(2(1+W^p)^2W^{p(p-3)}
       +(2b_0-1)(1+W^p)W^{p(p-2)}
       +b_0^2 W^{p(p-1)}\right).
$$
This equals the original $\sum_{B'}J(A)^2(1+W)^{B'}$ in characteristic $p$, using $(Z\partial_Z)^h(Z-1)^{p-1}=\sum_{t=0}^{p-1}t^h Z^t$ for $h=0,1,2$. The lowest surviving power is $W^{(p-1)(p-2)}$, with coefficient $-1$: the first two coefficients of $\sum b^{-2}(1+W)^b$ vanish and its quadratic coefficient is $-1/2$. Thus the full original mask is $\mathcal S=(S(W_+)+S(W_-))/2$. Indeed $S(W_+)=S(W_-)$, since $B'\mapsto-B'$ permutes all classes modulo $p^2$, $J(-B')=J(B')$, and $q_2^{p^2}=1$. Both original curves use this one mask. There is no averaging over the $p$ possible lifts of $B\bmod p^2$.

For a finite reduction of (2), linearize the genuine unramified CM Teichmüller action $\mu_{p^2-1}$ in a parameter $y=t+O(t^2)$ by averaging against its tangent character. On $G_2$ multiplication by $a\in\mu_{p^2-1}$ sends the pairing to its $a\bar a$ power by Rosati, with $a\bar a\in\mu_{p-1}$; the assertion follows for these formal endomorphisms by approximation by Gaussian multiplications modulo $p^2$. Multiplication by $a\bar a\bmod p^2$ permutes the chosen $B'\bmod p^2$ without changing $J(B')$. Since $q_2^{p^2}=1$, $\mathcal S$ is invariant. It has only powers divisible by $p^2-1$. To find its first power, on $G_1$ the norm-one group $\mu_{p+1}$ already forces $\operatorname{ord}(q_1-1)\ge p+1$. Since $Dq_1/q_1$ has exact order $p$, equality holds. Compatibility $q_2(T)^p=q_1([p]T)$ and $\operatorname{ord}([p]T)=p^2$ now give $\operatorname{ord}(q_2-1)=p(p+1)$. Consequently the exact first degree of $\mathcal S$ is $(p^2-1)p(p-2)$.

The coefficient in (2) is unchanged by a strict change of parameter for its differential, since $t^{-p^4}=y^{-p^4}(1+O(y^{p^4}))$. As $p^4-1=(p^2-1)(p^2+1)$, the true weighted sum $\sum_A J(A)^2 C_{p^3}(B)/p^3\bmod p$ needs just the coefficients
$$
              [y^{(p^2-1)j}]\,\Xi_d/dy,\qquad 0\le j\le 2p+1 .
$$
The complementary coefficients are those of the preceding intrinsic pairing mask. The old functions are fixed and the local formal parameter and mask depend on $p$. This reduction does not prove a nonzero weighted sum for infinitely many study primes.
