# R9 supplement — The actual divisor and angular shadow on opposite Frobenius lines

**已证明的中间结论；配对发生在固定第三椭圆商上。**

Keep the same integral cycle $\Gamma$, rational point $D=R-B_0$, and letters as in [the explicit correspondence](R9-a-fixed-pure-angular-genus-three-correspondence.md) and [the two Abel–Jacobi realizations](R9-supplement-two-nonzero-etale-realizations-of-the-fixed-cross-correspondence.md). The following two finite-field pairings use both of these *fixed* inputs. The coefficient prime $\ell$ and auxiliary prime $q$ are $(7,167)$ and $(11,263)$; in both cases $q+1=24\ell$. Both $q$ are inert in $F=\mathbf Q(\sqrt{-150015})$ and $\mathbf Q(i)$. The third elliptic curve is supersingular at both: direct counts give $\#C(\mathbf F_{167})=168,\ \#C(\mathbf F_{263})=264$.

Here $m=219/137$ is a nonsquare in $\mathbf F_q$. Use $\mathbf F_{q^2}=\mathbf F_q[\delta]$ with $\delta^2=m$. The isomorphism $\phi(X,Y)=(mX,m\delta Y)$ and the graph of $\phi\circ\mathrm{Fr}_q$ are defined over $\mathbf F_{q^2}$. Its conjugate is the graph of $-\phi\circ\mathrm{Fr}_q$. After projecting to the two elliptic degree-one factors the latter is exactly the negative of the former. Thus the projected contraction $\mathrm{Sh}_{\Gamma,q}$ is Frobenius anti-invariant. There is **no trace down to $\mathbf F_q$**: such a trace annihilates its odd part.

The earlier shadow calculation gives its odd part as $2S$, keeping the variable $w'=w/\delta$ in the rational twisted model
\[
 m(w')^2=(t^2-r^2)(t^2-s^2).
\]
In the formula for $h(t)$ replace the factor $m\delta$ by $m$. For $x=1/(t-r)$ and $y'=x^2w'$ the cubic is $m(y')^2=f(x)$. Normalize by its leading coefficient $c/m$ in the twisted model and by $c=2r(r^2-s^2)$ on the original. Thus if the reduced divisor point in the monic twisted equation is $(X',Y')$, its coordinates in the monic *original* $C$ over $\mathbf F_{q^2}$ are $(mX',m\delta Y')$. The rational point $D$ in this original chart is $(c/(1-r),cw(R)/(1-r)^2)$. The point and divisor computations from the two input primes are

| $q,\ell$ | $m$ | $D$ in the original chart | $S$ in the original chart | $\mathrm{ord}(D),\mathrm{ord}(S)$ | $[24]D$ | $[24]\mathrm{Sh}_{\Gamma,q}=[48]S$ |
|---|---:|---|---|---|---|---|
| 167,7 | 143 | $(165,113)$ | $(124,162\delta)$ | 14,14 | $(147,70)$ | $(74,132\delta)$ |
| 263,11 | 255 | $(49,239)$ | $(51,55\delta)$ | 33,22 | $(68,38)$ | $(135,44\delta)$ |

Multiplication by 24 kills every axis, origin, and branch correction in the preceding intersection calculation, since those correction points have order dividing four. For the rational elliptic models $\#C(\mathbf F_q)=q+1$, whence the $q$-Frobenius satisfies $\mathrm{Fr}_q^2=[-q]$. Its two signs on $C[\ell]$ are distinct. Both entries in the last two columns are nonzero, in the $+1$ and $-1$ lines respectively. Alternating perfectness then implies that their Weil pairing generates $\mu_\ell$. For the convention $e_\ell(P,Q)=(-1)^\ell f_{\ell,P}(Q)/f_{\ell,Q}(P)$ with equally normalized Miller functions, the two values are $61+124\delta$ and $108+68\delta$. The reciprocal convention takes their inverses.

The usual Kummer interpretation on the *third* elliptic curve is explicit. For $\ell L=\widetilde D$ on the reduction and $U=(\mathrm{Fr}_q-1)L$, the equality
\[
 (1+\mathrm{Fr}_q)U=(\mathrm{Fr}_q^2-1)L=-[24]\widetilde D
\]
identifies the $+$ part of the unramified Kummer Frobenius value with $-[24]\widetilde D/2$. Fixing an identification of the tame $\mu_\ell$ generator with a generator of the $-$ line designates $[24]\mathrm{Sh}_{\Gamma,q}$ as the value on tame inertia of a singular local class of $C[\ell]$. Such a tame value is Frobenius-compatible since $q=-1\bmod\ell$. The finite–singular local Tate pairing with the actual class of $D$ is nonzero, independently of the unit choice of generator. It is a local pairing on the auxiliary curve $C$. A global singular lift or a comparison with a prescribed compact class on either original curve is not part of the calculation.

To reproduce the negative-character reductions, at 167 the input tuple $(r,s,k,mA^{3(q+1)/2}/L)$ is $(70,162,153,89)$ and $f(x)/m=36x^3+17x^2+44x+160$. The final reduced pair is $(x+154,52)$, giving $(X',Y')=(134,35)$. At 263 the tuple is $(237,256,154,212)$ and $f(x)/m=262x^3+11x^2+13x+230$. The final pair is $(x+158,237)$, giving $(X',Y')=(158,26)$. For direct verification of the Weil values, use the usual chord function $g_{U,V}=L_{U,V}/(X-X_{U+V})$ with $L_{U,V}=Y-Y_U-\lambda(X-X_U)$; when $U+V=O$ use the vertical line $X-X_U$. Then $f_{\ell,P}(Q)=\prod_{j=1}^{\ell-1}g_{jP,P}(Q)$. The analogous leading coefficients for the two Miller functions agree.

The [independent exact verification](verify_R9_marked_pairings.js) recomputes the polynomial reductions, curve equations, group counts, every displayed multiple, and both Miller values. Run it with Node.js; no packages or network are needed. It uses explicit polynomials over the prime field and explicit pairs for its quadratic extension. The finite-field computation was first independently run in the tool JavaScript runtime while the terminal was unavailable, then run again from the saved source.
