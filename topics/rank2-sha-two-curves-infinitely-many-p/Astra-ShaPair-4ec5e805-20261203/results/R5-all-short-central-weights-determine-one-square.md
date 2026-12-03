# All short central weights determine one square on each of the two original curves

**已证明。** The original row and central coefficients for 219 are those of [R4](R4-e219-e3-matched-central-squareclasses-and-original-row.md). For 137 use the registered mother [two-resonance formula](../../../rank2-sha-infinitely-many-p/results/R1082-the-first-two-resonances-of-the-actual-isogeny-row-are-two-central-cm-jets-of-linear-weight.md) and [squareclass formula](../../../rank2-sha-infinitely-many-p/results/R1082-waldspurger-squareclasses-exclude-cancellation-of-the-two-central-resonances-at-half-the-inert-primes.md). No alteration of the marked unit or the usual Selmer conditions is made.

**Theorem.** Take either $(d,b,\lambda)=(137,1,137)$ or $(219,3,73)$, where $\lambda=d/b$. Let $p$ be any sufficiently large inert rational prime of $I=\mathbf Q(i)$ and $M=p+1$. For every $1\le j\le p-1$ the central value in the denominator below is nonzero and there exists a rational square root
$$
 R_{jM}^{\,2}=\lambda^{jM+1/2}
   \frac{L(\bar\psi_d^{2jM+1},jM+1)}{L(\bar\psi_b^{2jM+1},jM+1)}.
$$
For all these $j$ one has $R_{jM}\in p\mathbf Z_p$ and
$$
 \boxed{\quad (R_{jM}/p)^2\equiv
        j^2\lambda^{2j-2}(R_M/p)^2\pmod p.\quad}                \tag{1}
$$
In particular, for the complete original first-division Fourier row $H_d$, the two-weight formula in the preceding result improves to
$$
 \overline{H_d/p^2}=u_{d,p}\,\overline{R_M/p}^{\,2},
 \qquad u_{d,p}\ne0.                                             \tag{2}
$$
At these primes $v_p(H_d)=2$ is equivalent to $v_p(R_{jM})=1$ for some $j$ in the indicated interval, and then for every such $j$. Under these equivalent conditions $\Sha(E_d/\mathbf Q)[p^\infty]=0$. In particular (2) includes the progression $p\equiv11\bmod12$, previously left open by the binary-form test. No choice of sign for the rational roots occurs in (1).

### The scaled periods in every degree

Use exactly the marked deformation $y^2=x^3-a^2x+t$ in the primitive frame $dx/(2y)$, for $a=b,d$. Let $F_a(t)$ be the original complete marked section at its canonical marked Frobenius lift, $F_b(0)=a_0$ a unit, $F_d(0)=0$. Outside a fixed finite set $F_a(t)$ belongs to an unramified integral power series ring $\mathcal O[[t]]$, enlarging the unramified coefficients to contain the tame marks. Write $F_a=\sum_{n\ge0}\kappa_n^{(a)} q_a X_a^n$ in the formal eigenframe, $B_a=1/q_a$, $X_a=tU_a/B_a$. Normalize $v_p(p)=1$ and take $e^M=p$. Bars on integral series after this extension always mean coefficientwise reduction modulo its maximal ideal.

Put $A=-a^2$, $p=4h+3$ and
$$
 D_a=(2h+1)\binom{2h}{h+1} A^{h-1}\in\mathbf F_p^\times,
 \qquad c_a=-D_a^2.
$$
The mother two-resonance calculation and the preceding result for the matched 3-twist give through degree $2M$
$$
 \overline{B_a(ey)}=1+c_a y^M,\qquad \overline{U_a(ey)}=1.
$$
The identities hold in the **whole** residue power series ring. Indeed $B_a,U_a$ are respectively
$$
 {}_2F_1(1/12,5/12;1/2;z),\qquad
 {}_2F_1(7/12,11/12;3/2;z),\qquad z=-27t^2/(4A^3).
$$
For $p\nmid 6a$ and $r\ge1$ the valuation of either coefficient at $t^{2r}$ is at least $-\lfloor\log_p(2r+1)\rfloor$. For each $p^v$, each of the two length-$r$ numerator progressions contains at least $\lfloor r/p^v\rfloor$ multiples of $p^v$. The factorial contributes exactly this number; the length-$r$ odd denominator progression contributes at most this number plus one. It contributes nothing for $p^v>2r+1$, so no negative contribution is then possible. The fixed argument multiplier is a unit. If $2r>2M$ and $k=\lfloor\log_p(2r+1)\rfloor\le1$, then $2r/M>k$. If $k\ge2$, then $2r\ge p^k-1>k(p+1)$ for $p\ge7$ (start at $k=2$ and induct). Thus in every degree above $2M$ rescaling by $e^{2r}$ gives strictly positive valuation. This also proves integrality in every degree of $W_a(y)=X_a(ey)/e$. Its leading coefficient is one and it has an integral formal inverse. In the residue field write $W=y/(1+c_a y^M)$ in each of the two charts.

For the reference $b$ we have identically in the ring of formal series
$$
 \sum_{n\ge0}e^n\kappa_n^{(b)} W_b(y)^n=F_b(ey)B_b(ey).
$$
The inverse of $W_b$ proves integrality of every coefficient on the left as a series in $W_b$. On reduction let $T=W^M$ and $S=1+c_b y^M$. Since $y=WS$, the unique solution is $S=1+c_b T S^{p+1}$ in $k[[T]]$. Its $p$th power is $1+O(T^p)$, hence $S=(1-c_bT)^{-1}\pmod{T^{p+1}}$. The right side above reduces to $a_0 S$. It follows that
$$
 p^j\kappa_{jM}^{(b)}\quad\hbox{is a unit with residue}\quad a_0 c_b^{j}
 \qquad(1\le j\le p-1).                                         \tag{3}
$$
The fixed central coefficient identity now implies characteristic-zero nonvanishing of every reference denominator in the theorem.

### An integral isogeny polynomial and its surviving terms

From here write $c=c_d$, $q=q_d$, $X=X_d$, $F=F_d$, $\kappa_n=\kappa_n^{(d)}$. The two-weight calculation gives $\kappa_M\in p\mathcal O$, $\kappa_{2M}\in\mathcal O$. Put $a_1=\overline{\kappa_M/p}$ and $a_2=\overline{\kappa_{2M}}$. Use the genuine prime-to-$p$ isogeny branch $\mathcal T J(t)=a(t)J(A(t))$ of the mother calculation, with $A(t)\in t\mathcal O[[t]]$, $a(t)\in\mathcal O[[t]]$. It preserves $\mathcal O[[t]]$ and acts on $E_n=qX^n$ by $\eta_n=\bar\alpha(\bar\alpha/\alpha)^n$, whose angular residue has order $M$. Choose $L=p-1$ and set
$$
 Q(Y)=\prod_{1\le r\le LM,\ M\nmid r}(Y-\eta_r).
$$
All coefficients are integral and no normalization by eigenvalue differences occurs. The numbers $Q(\eta_{jM})$ are units, with the same residue $Q_0\ne0$. The raw series $F_Q=Q(\mathcal T)F$ is integral. Its expansion in $qX^n$ multiplies the $n$th coefficient by $Q(\eta_n)$, exactly killing every nonmultiple of $M$ up to degree $LM$.

In the full ring after $t=ey$ one has
$$
 \overline{p^{-2}F_Q(ey)}
   =Q_0\bigl(a_1 y^M+(a_2-2ca_1)y^{2M}\bigr).                    \tag{4}
$$
To see both divisibility by $p^2$ and every claimed vanishing, first note that all degrees below $M$ are identically zero since $\kappa_0=0$ and the other eigenvalues there are roots of $Q$. From $M$ through $2M-1$ the only contributing eigenvector is $\kappa_M Q(\eta_M)E_M$. The coefficients of $E_M$ in raw degrees $M\le r<2M$ are integral: $e^{-M}E_M(ey)=q(ey)W_d(y)^M$ is integral, so their integer valuations satisfy $v_p([t^r]E_M)\ge-(r-M)/M>-1$. In degree $M$ its leading coefficient is one. For $M<r<2M$, after multiplication by $\kappa_M e^r/p^2$ the valuation is strictly positive. At $2M$ the raw contribution from $E_M$ is read from
$$
 \overline{e^{-M}E_M(ey)}=y^M(1+c y^M)^{-(M+1)}.
$$
Its $y^{2M}$ coefficient is $-(M+1)c=-2c$ in the residue field. The separate $E_{2M}$ term is monic and contributes $Q_0a_2$. Finally **every** raw degree $r>2M$ has valuation at least $r/M-2>0$ directly from integrality of $F_Q(t)$, independently of poles that individual eigenvectors might have. These observations prove (4) as an identity of whole series.

Change coordinates in $p^{-2}F_Q(ey)B_d(ey)$ using the integral inverse of $W_d$, and reduce. With $S=1+c y^M$, $T=W^M$ as for the reference, this gives the polynomial in $S$
$$
 Q_0\left\{\frac{a_1}{c}(S^2-S)+
              \frac{a_2-2ca_1}{c^2}(S^3-2S^2+S)\right\}.          \tag{5}
$$
The coefficient at $W^{jM}$ on the unreduced left is $p^{j-2}Q(\eta_{jM})\kappa_{jM}$, now proved integral. Since $S=(1-cT)^{-1}\bmod T^{p+1}$, coefficient extraction for $1\le j\le p-1$, followed by division by $Q_0$, yields
$$
 g_j:=\overline{p^{j-2}\kappa_{jM}}=
    j(2-j)c^{j-1}a_1+\binom j2 c^{j-2}a_2.                        \tag{6}
$$
In fact $[T^j](S^2-S)=jc^j$ and $[T^j](S^3-2S^2+S)=\binom j2 c^j$ in this range.

### The same square ratio for every short weight

For $n=jM$, let $\phi_n$ be the automorphic induction of $\psi_1^{2n+1}$. It has rational eigenvalues, even weight $2n+2$, trivial central character, only the dyadic finite ramified place, and self-twist by $\chi_{-4}$. These conditions apply uniformly: $4\mid n$ since $p\equiv3\pmod4$. Thus the unitary dyadic inducing character has unchanged values on units (orders dividing $4$) and on a uniformizer (phase of order dividing $8$). Use respectively the pairs of negative fundamental discriminants $(-548,-4)$ and $(-219,-3)$. Each ratio $\lambda$ is positive and $1\bmod 8$, so the two quadratic characters agree at every ramified place, including infinity. Their twists give the indicated two CM values by the self-twist. Equation (3) verifies the nonzero denominator hypothesis at *each* weight. The rational square-ratio theorem therefore gives $R_{jM}\in\mathbf Q$, including the possibility of zero numerator. [Waldspurger, §6.3, Theorem 6, printed p.531](https://www.imj-prg.fr/wp-content/uploads/2020/prix/waldspurger1983.pdf).

Use the common smoothing, primitive positive real periods, and simultaneous actual marked Frobenius convention of the two-weight result. For all $n=jM$ the full central coefficient formula gives
$$
 \kappa_n^{(d)}=C\lambda^{1-4n}R_n^2\kappa_n^{(b)}.                \tag{7}
$$
Indeed $\Omega_d/\Omega_b=\lambda^{-1/2}$, $Z_d'(0)/Z_b'(0)=\lambda^{-3}$, and the quotient of the conductor factors $f^{n+1}/\bar f^n$ is $\lambda$. The complete marking/smoothing multiplicity is independent of $n$. Work first in matched primary markings where (7) is exact with common scale, then transport the equality by the *same* Frobenius on the fields of both marks. Since $R_n^2$ and $\lambda$ are rational, a fixed relative scale constant $C$ only acquires that one conjugation, independently of $j$. A dyadic unit phase is likewise unchanged since $2jM+1\equiv1\pmod8$. Only finitely many unit exceptions arise. This is the same $C$ for all equations (7) for the given prime.

Combining (3), (6), (7) proves $v_p(R_{jM})\ge1$. Set $x=\overline{R_M/p}$, $z=\overline{R_{2M}/p}$ in $\mathbf F_p$. We have $D_d/D_b=\lambda^{(p-7)/2}$, hence $c/c_b=\lambda^{-6}$ in $\mathbf F_p$, and $\lambda^M\equiv\lambda^2$. Now (7) reads
$$
 g_j=\overline{C\lambda a_0}\,\lambda^{-8j}c_b^j
                     \overline{R_{jM}/p}^{\,2}.
$$
Substitute this also at $j=1,2$ for $a_1,a_2$ in (6) and cancel its common unit. The result is
$$
 \left(\lambda^{2-j}\overline{R_{jM}/p}\right)^2
      =j(2-j)(\lambda x)^2+\binom j2 z^2.                          \tag{8}
$$
The right side is a square in $\mathbf F_p$ for every nonzero $j$, and is zero at $j=0$.

Write that quadratic as $As^2+Bs$. Necessarily $B=0$. If $A=0$ and $B\ne0$ it is surjective. If $A,B\ne0$, it has two simple roots, and the quadratic character sum over $s$ equals $-\chi(A)$: complete the square and use $\sum_t\chi(t^2-u)=-1$ for $u\ne0$, obtained by counting $(t-v)(t+v)=u$. If all values were squares, the sum would be $p-2>1$. Therefore $2(\lambda x)^2-z^2/2=0$. Substitution in (8) proves (1). The physical two-jet row of the mother result for $137$ and the preceding result for $219$ has $\overline{H_d/p^2}$ equal to a unit times $z^2-3\lambda^2 x^2$. This becomes a unit times $x^2$, proving (2). The established full residual determinant bound and rank two then give $\dim_{\mathbf F_p}\operatorname{Sel}_p(E_d/\mathbf Q)=2$ whenever this digit is nonzero. Kummer gives $\Sha[p]=0$, hence the full usual primary part is zero.

Equation (1) ties all these weights to one moving scalar. It gives no frequency of primes at which this scalar is nonzero, and no estimate on the original arithmetic-point second Mellin moment when the scalar vanishes modulo $p$.
