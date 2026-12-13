# The nonzero connected kernel alone reads the original critical value at arbitrary depth and the entire old remainder has one exponential denominator

Let $E:y^2=x^3+225$, $U=(0,15)$, $\partial=d/dz$ for $dz=dx/(2y)$, and let $G$ be the [original rational source](2026-12-13-the-exact-symplectic-fourier-self-duality-of-the-original-elliptic-function-and-its-unit-at-every-nonzero-additive-frequency.md). Write $r_P$ for its residue at a primitive old pole $P$. At a sufficiently large split $p$ put $e=p-1$, $\alpha=\pi^b$ for the generator of the connected prime and any $b\ge1$, and $q=p^b$. Use $\sigma'(0)=1$ on the physical lattice and define
$$
 \Psi_\alpha(Z)=\sigma(\alpha z)/\sigma(z)^q,\qquad
 K_b(Z)=\frac{\alpha^e x(Z)^{qe/2}}{\Psi_\alpha(Z)^e},\qquad
 R_b(T)=e^{-1}\operatorname{Res}_{Z=T}(\partial G)K_b\,dz.
$$
Then $K_b$ is rational with poles of order $e$ precisely at $E[\alpha]$, and zeros of order $qe/2$ at $\pm U$. At the marked place,
$$
 \begin{split}
 R_b(O)&\equiv L_p=\partial^{p-1}G(O)/(p-1)!\pmod{\pi^b},\\
 L_p&\equiv-\sum_{0\ne T\in E[\alpha]} R_b(T)\pmod{\pi^b},\\
 \sum_{T\in E[\alpha]}R_b(T)&=
 \sum_P r_P K_b(P)
       \left[q\left(\frac{y(P)}{x(P)}+E_1^*(P)\right)
                         -\alpha E_1^*([\alpha]P)\right]\in(\pi^{bp}). \tag{1}
 \end{split}
$$
The nonzero-kernel sum is accordingly integral at the marking and gives the [usual-primary finiteness implication](2026-12-13-one-fixed-power-series-and-its-prime-index-cubic-divisibility-test-for-the-whole-usual-primary-on-the-original-rank-two-curve.md) when $b\ge4$ and its valuation is below four.

Every individual old value $K_b(P)$ decays exponentially in $qe$ in every complex embedding, up to a factor $p^{be/2}C^e$. Among the finite places its only denominator exponential in $qe$ is above three, of normalized order $qe/4+O(e)$. The remaining fixed-place costs are $O_E(e)$, independently of $b$. More exactly,
$$
       V_\alpha(P)=
        \frac{3^{q-1} x(P)^{2q}}
                 {x([\alpha]P)^2\Psi_\alpha(P)^4}
$$
is a global unit in the fixed old torsion field. For $n=91$, $V_n$ defined with $q=n^2$, one has the exact identity
$$
              V_\alpha(P)^{n^2-1}
                    =V_n(P)^q/V_n([\alpha]P).                        \tag{2}
$$

## The rational residual differential

The sigma quotient is the [normalized connected division polynomial](2026-12-13-the-connected-division-polynomial-gives-a-four-digit-weight-descent-for-the-original-derivative-with-a-phase-free-fixed-old-fermat-term.md)
$$
           \Psi_\alpha=\alpha\prod_{T\ne O\,\bmod\pm}(x-x(T)),
           \qquad T\in E[\alpha].
$$
Its divisor is $\sum_T[T]-q[O]$. The divisor of $x$ is $[U]+[-U]-2[O]$. These give the stated divisor of $K_b$, since $e$ is even. Put $w=x^{-1/2}$ at $O$ with initial term $z$ and write $S(z)=\sigma(z)/z$. The normalized local parameter $w^q\Psi_\alpha/\alpha$ equals
$$
                 z\,\big(w(z)/\sigma(z)\big)^q S(\alpha z).
$$
Its negative $e$th power is $K_b$. Only terms through degree $p-7$ in the unit multiplier enter $R_b(O)$, because $\partial G$ starts in degree five. Both $w(z)/z$ and $S(z)$ are integral through this range at the marking: integrate and invert $dz=(1+225w^6)^{-1/2}dw$ and use $\zeta'=-x$, $(\log S)'=\zeta-1/z$ with their zero constants in the regular parts. Every index in the needed integrals and exponential is less than $p$. Their constant terms are one and the next possible degree is six. For any such integral unit its $q$th power is $1\bmod\pi^b$ in positive degrees below $p$, since $\binom{p^b}j$ is divisible by $p^b$ for $1\le j<p$. Also $S(\alpha z)-1$ is divisible by $\pi^{6b}$. Finally $e^{-1}\operatorname{Res}_O(\partial G)dz/z^e=L_p$ by integration by parts. This proves the first congruence.

At an old pole the residue of $(\partial G)K_b\,dz$ is $-r_PK_b'(P)$. Logarithmic differentiation uses $\partial x=2y$ and $\partial\log\Psi_\alpha=\alpha E_1^*([\alpha]Z)-qE_1^*(Z)$. The latter is the usual sigma derivative; its antiholomorphic terms cancel. The global residue theorem gives the equality in (1). The two old functions in brackets are evaluated on a fixed finite old set and are integral away from fixed places. The valuation of $K_b(P)$ at $\pi$ is $be$, as verified next. Both scalar multipliers $q,\alpha$ have valuation $b$ there. This proves the divisibility and the second congruence.

## All finite places

Use a fixed finite extension of good reduction at each old place, with $x=u_v^2 x'+r_v$ in good Weierstrass coordinates and valuation normalized by $v(\ell)=1$ above $\ell$. Put $u_v=1$ at the good places. Both $P$ and $P\pm U$ retain a nontrivial prime-to-$\ell$ component at every finite place, because their additive orders have at least two distinct prime factors. For $\ell\ne3$, $U$ also remains nonzero and $v(x(P))=2v(u_v)$ by subtracting $x(U)=0$. At $\ell=3$ the two nonzero points of the degree-three kernel $E[\sqrt{-3}]$ are $\pm U$. This kernel is connected on the good special fiber since the derivative of the degree-three map vanishes there. The good formal parameters at $U,-U$ have the same valuation and its double equals $v(\sqrt{-3})=1/2$ by factoring the distinguished formal kernel polynomial. Thus $v(x'(U))=-1/2$ and
$$
                     v(x(P))=2v(u_v)-1/2 \qquad(\ell=3).
$$
These formulas hold equally for $[\alpha]P$.

Away from $p$ every nonzero $T$ in the connected characteristic-zero kernel retains its order and $P\pm T$ do not specialize to $O$. The product expression gives $v(\Psi_\alpha(P))=(q-1)v(u_v)$. This also holds at the opposite study place by étaleness. At $\pi$ all nonzero kernel points specialize to $O$, and the sum of the valuations of their formal parameters, counting both signs, is $v(\alpha)=b$, by Weierstrass preparation for $[\alpha]$. Their negative $x$-valuations in the product cancel the prefactor $\alpha$, so $v_\pi(\Psi_\alpha(P))=0$. Hence
$$
 v(K_b(P))=
 \begin{cases}
 be,&v\mid\pi,\\
 e v(u_v)-qe/4,&v\mid3,\\
 e v(u_v),&\text{otherwise}.
 \end{cases}                                                         \tag{3}
$$
This gives the global-unit assertion directly. The same unit computation works for $n=91$: at a good divisor of $n$, the connected kernel contributes the valuation of the linear term of the formal isogeny, while all nonidentity reductions of the remaining points stay apart from $\pm P$ and have unit $x$-difference. The identities $\Psi_{\beta\alpha}=\Psi_\beta([\alpha]Z)\Psi_\alpha^{N\beta}$ give $V_{\beta\alpha}(P)=V_\alpha(P)^{N\beta}V_\beta([\alpha]P)$. Equate the two orders of $\alpha,n$, with $[n]P=P$, to get (2).

## Strict decay in every complex embedding

Put $A_\Lambda=\operatorname{area}(\Lambda)/\pi_{\rm real}$ and $\|\sigma(z)\|=|\sigma(z)|\exp(-|z|^2/(2A_\Lambda))$. This is periodic by equianharmonic symmetry. Its only global maxima are $\pm U$. Indeed minus its logarithm, up to constant and positive factor, is the torus Green function, which has at most five critical points. The three nonzero half-periods and the two nonzero fixed points of the order-three rotation are critical by symmetry. At $\pm U$ the Hessian of $\log\|\sigma\|$ is strictly negative definite by rotation invariance and negative Laplacian. The smooth periodic function $\|\sigma\|^2$ also has a strict nondegenerate minimum at $O$. The three half-periods form one rotation orbit. Poincaré–Hopf gives index $-1$ at each of them, so none is a maximum. [C.-S. Lin and C.-L. Wang, *Elliptic functions, Green functions and the mean field equations on tori*, Annals of Mathematics 172 (2010), 911–954](https://annals.math.princeton.edu/2010/172-2/p03).

Sigma addition with $x(U)=0$ gives exactly
$$
       e^{g(P)}=\|\sigma(P)\|\sqrt{|x(P)|}
          =\frac{\sqrt{\|\sigma(P+U)\|\|\sigma(P-U)\|}}{\|\sigma(U)\|}.
$$
Both numerator factors can be maximal simultaneously only for $P=O$. Consequently all primitive old labels in all embeddings satisfy $g(P)\le-\delta_E<0$. Gaussian factors cancel in the division polynomial, giving
$$
       |K_b(P)|=|\alpha|^e\,\|\sigma([\alpha]P)\|^{-e}
                                      \exp(qe\,g(P)).
$$
This proves the individual archimedean estimate and hence the exponential estimate on the full remainder in (1) after the extra factor $O_E(q)$. In fact the average of $g(\sigma P)$ over all archimedean embeddings of the old field is exactly $-(\log3)/4$: fix $p$, divide the logarithmic product formula for $K_b(P)$ by $qe$, use (3), and let $b\to\infty$. The nonzero-kernel sum still involves genuine moving residues; strict decay of the full remainder alone does not bound the marked valuation of the unshifted term.
