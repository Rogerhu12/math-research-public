# The common primitive Euler map and its exact short ordinary correction

Use the original source, primitive $X_1(N)$, infinity orbit, signed Tate coordinate, and Euler table of R178 and its first supplement. Put $N=4\ell$, $\ell=137$ or $73$, and let ${\cal R}$ consist of the mismatched good split primes together with $\ell$. At $r=\ell$ put $c_r=1$; at the other $r$ put $c_r=2$. Denote by $V_t$ the free integral coordinate module $\bigoplus_{r\in{\cal R},r\le t}c_r\mathbf Z{\bf e}_r$, zero if this index set is empty. Retain the original fixed $h$ with its marked CM polar parts and allowed fixed simple logarithmic poles at the tame cusps. Those constant terms pair to zero in every original signed cusp form and tangent reading.

Define $e(n)$ by the primitive R178 Euler table at every prime: in particular each good matched split prime $t$ contributes the factor $(k+1)\eta((\lambda_t))^k$ at $t^k$ and has zero Euler differential. Put $e(0)=0$. For the complete primitive infinity polar part $i\sum_{0\le n\le L}x_nq^{-n}$ put
$$
         m(x)=\sum_{0\le n\le L}x_ne(n),\qquad (S_px)_j=x_{pj}
         \quad(1\le j\le L/p),
$$
with its constant coordinate immaterial. Take any finite set $\mathcal P$ of sufficiently large irregular split primes for this same source, outside the fixed Fourier minor $J$, and put $\alpha_p=\eta((\pi))=\eta((\bar\pi))\in\{\pm1\}$. For each $p$ the original ordinary Euler vector and marked reading are exactly
$$
    m_p(x)=m(x)-\alpha_p m(S_p x),\qquad
   \text{ordinary cusp reading}=i_p d_\infty\,m_p(x)\cdot
                  \big(\mathcal l_p(\bar\lambda/\lambda)\big)_r,             \tag{1}
$$
where the correction is included into the coordinates indexed by $r\le L$, and $d_\infty=\varphi(N)/2$. Indeed, at $p^k\parallel n$ with $k\ge1$ the primitive multiplicity $(k+1)\alpha_p^k$ minus $\alpha_p k\alpha_p^{k-1}$ is exactly the surviving ordinary multiplicity $\alpha_p^k$. The other Euler factors, including the one-sided old derivative at $\ell$, are unchanged. For integers prime to $p$ the second term is zero. Each primitive infinity chart has width one and contributes the same value after diamond transport. There is no factor $p$ or inverse $p$ in (1): $S_p$ denotes this explicit shift of Fourier indices in the principal part. No level-changing operator on the geometric test was used to obtain it.

**Joint integral exponent lattice.** In the integral coordinates $x_n$ of the weak tests $k_n$ of R178 (working away from their one fixed clearing denominator if integral sections are required), the image of
$$
            x\longmapsto \bigl(m(x),\ (m(S_p x))_{p\in{\cal P}}\bigr)
$$
is exactly the product
$$
                       V_L\ \oplus\ \bigoplus_{p\in{\cal P}}V_{\lfloor L/p\rfloor}.
                                                                         \tag{2}
$$
The assertion is integral on the raw Fourier-exponent lattice, without inverting 2 in (2). Indeed $n=r$ gives $\pm c_r{\bf e}_r$ in the first block and vanishes in every other block. For $pr\le L$, $n=pr$ gives $2\alpha_p e(r)$ in the first block, $e(r)$ in the indicated $p$-block and zero in every other block. Distinct $p$'s are matched, while $r$ is mismatched or old, hence this is a genuine single pivot. Subtracting the already available first-block generator isolates the second. At every $j$ in the fixed correcting minor $J$ of R178 the primitive vector vanishes, and no $p\in{\cal P}$ divides such a $j$. The $k_r,k_{pr}$ therefore produce these very pivot columns after all their prescribed Serre corrections. Conversely the old Euler row has integral entries and every mismatch entry is even, proving the upper containment. For a window $X\le p\le2X$ and $L\le C aX$, all coordinates $r>Ca$ of every original $m_p$ are the same primitive coordinates of $m$. The changing part of each row lies in the one fixed small-prime set $\{r\in{\cal R}:r\le Ca\}$.

**A common lifted divisor.** The joint rational projection (2) remains onto over $\mathbf Q$ after imposing zeros on one common finite divisor suitable at all the primes in the window, for $L=O_{\rm old}(aX+1)$. Here are the precision and degree details. Choose a fixed rational monic integral polynomial $P(j)$ vanishing on all conjugates of the marked CM and projected supports, clearing the fixed old model once. For every $p\in{\cal P}$ let $A_p(Y)$ be the integer monic lift of the squarefree polynomial of supersingular $j$-values. Its degree is $O(p)$ and its reduction is prime to $P$, since the fixed CM supports are ordinary at those $p$. The R170 multiplicity is $B_p=N_{p,a}=O(a)$. Write $H_p=A_p^{B_p+a-1}$. In the finite free algebra $(\mathbf Z/p^a)[Y]/H_p$ the class of $P$ is a unit, as follows by reduction and Nakayama. Choose the polynomial representative of $-P^{-1}$ of degree less than $\deg H_p$, and make it monic of common degree $D=\max_{p\in{\cal P}}\deg H_p$ by adding $Y^{D-\deg H_p}H_p$. Coefficientwise CRT supplies a *single* monic integral $V$ lifting these representatives. Then $C(Y)=1+P(Y)V(Y)$ is monic of degree $O_{\rm old}(aX)$, equals 1 at all marked points, and is divisible by $H_p$ modulo $p^a$ as a polynomial for every $p$. In particular its reduction to the lifted SS quotient by a local equation $\tau^{B_p}$ for $B_p\Sigma_p$ vanishes modulo $p^a$: $A_p(j)\in(p,\tau)$ at every such point and $(p,\tau)^{a+B_p-1}\subset(p^a,\tau^{B_p})$. This uses the CRT modulo the full $p^a$ and covers possible ramification of the modular $j$-map.

Let $S_X$ be the characteristic-zero zero divisor of $C(j)$ on the fixed curve. Its degree is $O_{\rm old}(aX)$, it contains no cusp, and over each study prime it extends to a finite flat horizontal divisor (the polynomial is monic, and the $j$-map is finite). It is disjoint from the CM poles. A geometrically integral section vanishing exactly along $S_X$ therefore also vanishes modulo $p^a$ on $B_p\Sigma_p$, for every study $p$. For this conclusion one works locally away from the poles of $j$, where the vanishing ideal is generated by $C(j)$; no division by a $p$-dependent scalar is needed.

For $L>C_{\rm old}(1+\deg S_X)$, apply the complete Serre-jet argument of the R178 Euler supplement to the joint list of formal series
$$
      {\cal E}_r(q)=\sum_{n\ge0} e_r(n)q^n,\qquad
      {\cal E}_r(q^p)\quad (p\in{\cal P},\ r\le L/p).
$$
The primitive series is killed by the weight-one good formal $T_3$, since $3$ is inert with $\chi_\ell(3)=-\epsilon(3)$. The substitute $q\mapsto q^p$ commutes with this formal recurrence for $p\ne3$. A linear relation in the dual of the proposed exponent image would lift this finite jet to $f\in H^0(\omega(S_X))_\epsilon$, including its zero constant term. Then $T_3 f$ has an infinity zero of order $\lfloor L/3\rfloor+1$, with polar divisor of degree at most $4\deg S_X$. The degree inequality gives $T_3 f=0$; Schaeffer's characteristic-zero theorem and the vanishing at all $J$ give $f=0$. The pivots of (2) now kill the full dual relation. Thus the projection from $H^0(W(C_L-S_X))$ onto the joint space is surjective over $\mathbf Q$. A prior restriction to $S_X$ cancels the values of $h$, preserving the original CM and fixed cusp principal parts in the stated affine sense. The homogeneous kernel and the $\infty$-orbit polar corrections use exactly the primitive curve throughout.

Equation (2) gives the raw integral lattice before geometric vanishing; the proof with $S_X$ gives surjectivity after tensoring with $\mathbf Q$. It gives no uniform integral right inverse with that divisor and no bound forcing one of the two original derivatives to be nonzero.
