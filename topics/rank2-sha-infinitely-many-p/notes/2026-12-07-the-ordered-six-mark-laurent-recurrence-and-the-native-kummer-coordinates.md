# A Laurent polynomial on the ordered six-mark curve and the two original Kummer coordinates

Keep all the normalized $N=37$ quotients, the source Hasse lift and weights of the [cyclic trace and its Serre transport](2026-12-07-the-continuous-cyclic-trace-and-serre-transport-on-the-thirty-seven-quotients.md). The calculation below uses the common characteristic-zero CM points, with reduction only at the end. In particular the order-three isogeny pairing below is taken on the **evaluated central slots**, with both Serre corrections retained.

## A polynomial for every horizontal coefficient

On one quotient write $Y^2=X^3+A X+B$, $R'=(r,b)$ for the image of $(0,1)$ and $m=(3r^2+A)/(2b)$ for its tangent slope. Because $R'$ has order three, $m^2=3r$ and its second-kind coordinate is $-m/3$. Here $b\ne0$ and $m\ne0$. Indeed $m=0$ would give $A=0$ and hence the maximal $j=0$ order; a noneigen $37$-kernel does not give that quotient. Explicitly, write $\Lambda'\supset\Lambda$ for the index-$37$ CM overlattice. Its saturation by $\mathcal O_K$ is $(1/37)\Lambda$ because both split components of the kernel are nonzero. It cannot itself be an $\mathcal O_K$-lattice. Put $u=b/m^3$. For each of the three points $P=D'+R'$ put $s=2b/(m(X(P)-r))$. Then
$$
 u=s^2(1+s),\quad a_P=m(s+2/3),\quad X(P)=m^2(1/3+2s(1+s)),
 \quad Y(P)=-m^3 s(1+s)(2+3s).                                     \tag{1}
$$
To check these, $[2]P=-R'$ and $P$ is distinct from $\pm R'$. The duplication equation gives $z^3-4mbz-8b^2=0$ for $z=X(P)-r$. The correct sign is $Y(P)=-3b-mz$: the three points on this line have $2P=-R'$ by the tangent condition, or directly the chord slope from $P$ to $R'$ is $-m-4b/z$ and equals the tangent slope at $P$. Substitution in the curve equation verifies the condition. The second-kind coordinate follows from $2a_P+(-m-4b/z)=-a_{R'}=m/3$.

There are polynomials $f_n(s)\in\mathbf Z[1/6][s]$, $\deg f_n\le n$, such that $(D')^n\log Y(P)=m^n f_n(s)$ for every $n\ge1$. In particular $f_1=-2-4s$. For $n\ge2$ start with $H_0=X$ and use
$$
 H_{k+1}=(2Y\partial_X+(3X^2+a_4)\partial_Y)H_k,\qquad
                         a_4=2u-1/3.
$$
Set $X_*=1/3+2s(1+s)$ and $Y_*=-s(1+s)(2+3s)$. Then
$$
 f_n=4H_{n-2}(X_*,Y_*)-2^nH_{n-2}(1/3,-u).                        \tag{2}
$$
Indeed $D'\log Y=2[2]^*a-4a$ in the second-kind coordinate, and $D'a=-X$. The normalized coordinates of $-R'$ are $(1/3,-u)$. Formula (2) follows by differentiating, and the degree bound follows from the indicated weights $2,3,4$ of $X,Y,a_4$, whose polynomial degrees are at most their weights. The second term of (2) is independent of $D'$ and drops out of the actual cubic-weighted sum. On the normalized modular chart the target Serre field satisfies
$$
 \mathscr S' m=3b-m^3/3,\qquad \mathscr S'b=m^2b/3 .
$$
These follow from R1236 (14) at $R'$ using $a_{R'}=-m/3$ and $r=m^2/3$.

## The ordered dyadic variable and the original connection

Order $D_i'=\pi_J([\omega]^iD_0)$, $i=0,1,2$, with $\omega$ a primitive cube root of unity and $D_0$ a fixed original nonzero dyadic mark. Let $t_i=s_i+1/3$ for these three branches and put
$$
 \lambda=\sum_{i=0}^2\omega^i t_i,\quad
 v=\lambda^3+\lambda^{-3}=27u-2,\quad e=1+9c_J/m^2.                 \tag{3}
$$
The cubic equation is $t_i^3-t_i/3=u-2/27$. If $\lambda'=\sum_i\omega^{-i}t_i$, then $\lambda\lambda'=-3\sum_{i<j}t_it_j=1$. Thus $t_i=(\omega^{-i}\lambda+\omega^i\lambda^{-1})/3$, proving (3). For odd $n$ the full six-point sum of $(D')^n\log Y$ is $6m^n P_n(\lambda)$, up to the common initial old-mark weight, where
$$
 P_n(\lambda)=\frac13\sum_{i=0}^2\omega^{-i}
 f_n\left(\frac{\omega^{-i}\lambda+\omega^i\lambda^{-1}-1}{3}\right).
$$
The two ternary signs give the factor two by inversion. All Laurent exponents $k$ in $P_n$ satisfy $k\equiv-1\bmod3$ and $|k|\le n$.

On weight $n$ the exact normalized central **source** Serre operation is
$$
 9N\,m^{-n-2}\mathscr S(m^nP)=\mathcal B_nP,\qquad
 \mathcal B_n=n(v-e)+(\lambda^{-3}-\lambda^3)\lambda\partial_\lambda+
                          (e^2-2ve+4)\partial_e .                    \tag{4}
$$
For an input independent of $e$ its expression before specializing the source coefficient $a$ to zero is the same on the moving family. Therefore the second central derivative on such an input is $m^{n+4}\mathcal B_{n+2}\mathcal B_n/(9N)^2$. To check (4), $\mathscr S'u=m^2u(4/3-9u)$ gives $\mathscr S'\lambda=m^2(\lambda^{-2}-\lambda^4)/9$. Use $\pi_*\mathscr S=(\mathscr S'-c_J\mathscr E')/N$ and $N\mathscr S c_J=-A/3-c_J^2$ at $a=0$. Since $A/m^4=2u-1/3$, these give $9N\mathscr S m/m^3=v-e$ and $9N\mathscr S e/m^2=e^2-2ve+4$. In particular
$$
       \mathcal B_n(\lambda^k)=(n-k)\lambda^{k+3}
                                 +(n+k)\lambda^{k-3}-ne\lambda^k.
$$
All coefficients here are independent of $p$ except for the indicated integer weight.

## The true three-isogeny involution

The central isogenies $\pi_{\delta J}[\delta]=\theta_J\pi_J$, $\delta=\sqrt{-3}$, give a quotient by $\langle R'\rangle$ with differential $\delta$. Its dual kernel is the image of the original $E[\delta]$ on $E_{\delta J}$. The normalized level-six data on this latter curve satisfy
$$
 m_{\delta J}=-m_J,\quad u_{\delta J}=4/27-u_J,\quad
 s_{i,\delta J}=-2/3-s_{i,J},\quad
 \lambda_{\delta J}=-\lambda_J,\quad e_{\delta J}=-e_J.             \tag{5}
$$
Here is a check that includes the signs and the marked dyadic branches. The unscaled degree-three Vélu model has coefficients $-9A-30r^2,-27B-42Ar-70r^3$. Its $X$-coordinate is $X+4mb/(X-r)+4b^2/(X-r)^2$; it equals $-3r$ at the nonkernel three-torsion points by the residual factor $\psi_3(X)/(3(X-r))$. After scaling by $\delta$ the dual flex therefore has $r'=r$ and $m'^2=m^2$. Substitution in the scaled short coefficients gives either $m'=-m,b'=b-4m^3/27$, or their simultaneous negatives. The relative dual flex is intrinsically oriented by the fixed Weil pairing: take the image of any $P_3$ having the same pairing with $R'$ as an original point with $\delta P_3=R$ has with $R$. The degree-$37$ isogenies preserve this pairing since $37\equiv1\bmod3$. This description is algebraic over $K(m,b)$, independent of the representative modulo $R'$. On the irreducible flex chart (parameters $m,b$) the sign is constant. At the original $m=0,b=1$ curve the differential-$\delta$ map is $[\delta]$ itself and the specified dual point is $(0,1)$, fixing $b'=b-4m^3/27$ and the asserted sign.

On the level-six chart ordered by one $D'$ the corresponding map sends $D'$ to its image under this isogeny: $[\delta]D=D$ on the original two-torsion. Hence $s'$ is rational in $s,m$ over $K$, and depends only on $s$ by weight zero. Indeed the level-six data are rationally parametrized by $m,s$ using (1) and $D'=P-R'$. The identity $s'^3+s'^2=4/27-s^3-s^2$ forces an affine function, since $s'$ has its only pole at infinity and degree one. Comparing coefficients gives its unique value $s'=-2/3-s$. Thus the same ordered $t_i$ are all negated. Finally the source formula $X([\delta]M)=-(X(M)+4/X(M)^2)/3$ on $E_0$ and the slope addition law give $r_J=2\sum_{M\in J\setminus0}X(M)^{-2}-c_J$. Consequently $c_{\delta J}=-c_J-2r_J/3=-c_J-2m^2/9$, proving the last equality in (5). These calculations use central values after the full transport in (4), and do not commute a CM endomorphism with the Serre derivative of an arbitrary nearby elliptic curve.

Under $(\lambda,e)\mapsto(-\lambda,-e)$ the operator $\mathcal B_n$ reverses parity. In the $p,2p-1,3p-2$ columns of the complete native formula the initial $P_n$ parts that contribute are therefore, respectively, odd, even, odd.

## A single common sextic element

For clarity one may perform the following descent before any reduction. Multiplication by $\omega$ takes $J$ to $\omega J$, rotates $D_i'$ by one and fixes $R$. The normalized coordinate scaling gives $(\lambda,m,e)\mapsto(\omega\lambda,\omega^{-1}m,e)$. Together with (5) this shows
$$
             \tau=\lambda^6,\qquad M=m\lambda,\qquad E=e/\lambda^3
$$
are fixed under the order-six subgroup of the slope Galois group $C_{36}$. There are exactly six distinct values of $\tau$. Indeed equality of two $\lambda$ implies equal $u$ and thus the same $j$ from the normalized short coefficients. An isomorphism of the corresponding complex CM lattices must preserve their common $\mathcal O_K$-saturation $(1/37)\Lambda$, so its scalar is a CM unit. Among the resulting three $\omega$-rotations only the identity fixes $\lambda\ne0$. Equality of sixth powers is consequently exactly the equivalence generated by the two transformations above. The fixed field is
$$
 K(\tau)=K(37^{1/6}),
$$
since the primitive sextic twist character on the cyclic slope group has precisely the unique order-six subgroup as its kernel. In particular $M,E$ belong to the same fixed field. This uses the full split $37$ image established in the division-slope certificate.

For $i=1,2,3$ put $r_i=ip-i+1$, $n_i=ip+i-1$ and define
$$
 R_1=P_p,\qquad R_2=\mathcal B_{r_2}P_{r_2},\qquad
 R_3=\mathcal B_{r_3+2}\mathcal B_{r_3}P_{r_3}.
$$
Let $R_i^-$ denote its odd part under the *joint* change $(\lambda,e)\mapsto(-\lambda,-e)$. The actual character is trivial on the central pairing $J\mapsto\delta J$ (the slope ratio is $-1$, a sixth power in $\mathbf F_{37}^\times$). Since each $n_i$ is odd, its complete weighted value uses precisely $m^{n_i}R_i^-$. In $R_i^-(\lambda,E\lambda^3)$ every remaining Laurent exponent is $5\bmod6$. For the original inert primes $n_i\equiv5\bmod6$ as well. It follows term by term that
$$
 m^{n_i}R_i^-(\lambda,e)
 =M^{n_i}\lambda^{-n_i}R_i^-(\lambda,E\lambda^3)\in K(\tau).
$$
With the original Hasse derivative $\kappa$, the three coefficients applied to these terms are $2\kappa^2$, $-4\kappa/(9N)$ and $1/(9N)^2$, respectively. After sum and division by $p^2$ this gives a common sextic element for both original curves. It is integral at the good places under consideration: on every normalized quotient, Cartier commutes with the separable normalized isogeny on the invariant differential. Thus the source Hasse lift reduces to the quotient Hasse invariant and each of the two scalar divided operations is integral on the relative scalar derivative germ; the marked Serre derivatives preserve integrality there. The odd projection only divides by $2$. Finally the source sum (4) of the single-coordinate note is the corresponding $\chi_j$-weighted sum over the six Galois conjugates, times the fixed nonzero old-mark and orbit multiplicities and $1/24$. In the Kummer basis $1,d,\ldots,d^5$ with $d^6=37$ each original character selects one coordinate. With $\psi_{37^j}/\psi_0=\kappa^j$, the twist isomorphism $(X,Y)\mapsto(d^2 X,d^3Y)$ has arithmetic cocycle $[g(d)/d]^{-1}$ on $E_0$. Thus the $e_T$ convention, which uses $\kappa^j$ on the variable $37$-part, selects the coordinates of indices $1$ and $3$, respectively. This is a Laurent recurrence and an explicit finite-field-of-definition assertion for the same two original readouts. Neither coordinate has been proved nonzero modulo $p$ at infinitely many primes.
