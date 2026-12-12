# From the inert first-lift kernel to a simultaneous vanishing at the two ternary lattices

Let $p>37$, $K=\overline{\mathbf F}_p$, and let $f\in S_{p-1}$ be a level-one cusp form over $K$. Use the first lift direction
$$
             U_f=(\theta f-\partial f)/\beta,
                          \qquad \beta=\partial H
$$
on lifts of framed scalar-Frobenius supersingular curves. For each supersingular curve $x$ let $R_x$ denote its geometric endomorphism ring. Write $w_x=|R_x^\times|/2$ and use the Gross lattice
$$
      L_x=(\mathbf Z+2R_x)\cap\ker\operatorname{trd},
             \qquad N=\operatorname{nrd},\qquad
      (v,w)=N(v+w)-N(v)-N(w).
$$
The dual $L_x^\#$ uses this last bilinear form. We sum over geometric isomorphism classes throughout.

Here is the lattice of coefficients at $p$. Extend $\mathbf Z_p$ unramifiedly to have all required residual coefficients. We may use algebraic lifts inside such extensions. On the short equation take the de Rham basis $\omega=dX/(2Y)$, $\eta=X\omega$. For $v\in L_x$ define $t=t_x(v)$, $b=b_x(v)$ by
$$
                    v^*\omega=t\omega,\qquad
                    v^*\eta=b\omega-t\eta .                        \tag{1}
$$
These are linear forms on $L_x/pL_x$ extended to $K$. In particular $t^2=-N$ modulo $p$. Let $\mathcal H$ consist of integral systems of homogeneous quadratic polynomials $Q_x$ on $L_x$ harmonic with respect to $N$ and invariant under transport by isomorphisms. Let $I\subseteq\mathcal H$ impose the extra condition
$$
                        Q_x|_{\ker t_x}=0\pmod p .
$$
For $Q\in I$ set
$$
 \begin{aligned}
    F_Q&=\sum_x\frac1{2w_x}\sum_{v\in L_x}Q_x(v)q^{N(v)},\\
    G_Q&=\sum_x\frac1{2w_x}\sum_{v\in L_x^\#}pQ_x(v)q^{4pN(v)}.
 \end{aligned}                                                     \tag{2}
$$
Both have integral coefficients at $p$. Their reductions are linear in the class of $Q$ modulo $pI$.

**Theorem (proved).** Suppose $U_f$ kills all inert CM traces with conductor prime to $p$. There exists $Q\in I$ with prescribed reduction
$$
                 Q_x(v)\equiv
               \frac{t^2\partial f(x)-t b f(x)/2}{\beta_x}         \tag{3}
$$
such that **both** $F_Q$ and $G_Q$ vanish modulo $p$. In fact there is a unique class in $I/pI$ with reduction (3) and lying in the good Hecke support of $S_{p-1}$ with the action $\ell T_\ell$ described below. This class works in (2), and its dependence on $f$ is linear and injective.

In particular one can test the first-lift kernel on the dual lattices as well. On these lattices reduction sees the coefficient of the mixed term between the two local directions in (3), together with a quadratic correction fixed by the indicated Hecke projection. We make the correction precise below. No nonvanishing of an individual dual series is assumed.

## 1. The two local lattices and the coefficient modules

We give the needed local descriptions. At two the Gross lattice has model
$$
              \begin{pmatrix}a&2b_0\\2c_0&-a\end{pmatrix},
                        \qquad N=-a^2-4b_0 c_0.
$$
At odd primes other than $p$ use all trace-zero integral matrices. At $p$ use the local maximal order $\mathcal O_{p^2}+\Pi\mathcal O_{p^2}$ with $\Pi^2=p$ and $\Pi u=u^\varphi\Pi$ for unramified conjugation $\varphi$. Its trace-zero norm has the shape
$$
          N=-e a^2-p(b_1^2-e b_2^2)
$$
for a nonsquare unit $e$. These are the usual maximal order descriptions of the supersingular endomorphism rings. In particular the Gram determinant is $32p^2$, the level is $4p$, and $4pN$ is integral on the dual, also of level $4p$. The corresponding Gram determinant on the latter lattice is $2p$.

In (1) the determinant of crystalline pullback is the degree and its trace is the reduced trace. We recall why the three linear functions $t,b,b^\varphi$ are independent over $K$, where the last applies $p$-power conjugation to the values on $L_x/pL_x$. The framed curve is defined over $\mathbf F_{p^2}$ with scalar Frobenius there, so all the endomorphisms are defined over that field and the coefficients in (1) belong to $\mathbf F_{p^2}$. The function $t$ is nonzero by the norm identity, with kernel the plane $a=0$ modulo $p$. For any nonzero vector on this plane over $\mathbf F_p$, a lift in $L_x$ has norm of valuation exactly one by the displayed model. Thus its action on de Rham cohomology cannot be zero. Indeed its integral action on the rank-two crystalline module has determinant of valuation one, so its matrix cannot vanish on reduction. This uses the usual identifications of the crystal modulo $p$ with de Rham cohomology and of the determinant via the cup product and the degree. Hence $b$ gives an $\mathbf F_p$-linear isomorphism of that plane with $\mathbf F_{p^2}$, proving independence.

The quadratic form $N/p$ on that plane is a nonzero multiple of $bb^\varphi$. To see this, lift the de Rham basis in the crystal and take determinants. The lower left entry of every endomorphism is divisible by $p$. On the plane both diagonal entries are also divisible by $p$, so reduction of $N/p$ factors through $b$ times a linear form. It is independent of the lifts by the model, and is defined over $\mathbf F_p$, hence is also divisible by the independent linear form $b^\varphi$. This proves the claim.

Write $s$ for the coordinate $a$ in the displayed model, and $z$ for the binary coordinate pair. A polynomial of $I$ has the shape
$$
               A s^2+s\,C(z)+pD(z)
$$
with integral linear $C$ and quadratic $D$. Harmonicity is one integral relation between $A$ and the binary trace of $D$. One can prescribe $A,C$ arbitrarily, since the trace on binary quadratics is primitive. Equivalently this follows by contracting with $p$ times the inverse Gram matrix. On $L_x^\#$ the arguments are $s$ integral, $z=z'/p$ with $z'$ integral. This proves integrality in (2) and gives the explicit reduction
$$
                  pQ_x(s,z'/p)\equiv s C(z')+D(z')\pmod p .       \tag{4}
$$
In particular (4) includes the quadratic correction. The kernel of ordinary reduction from $I/pI$ is $p\mathcal H/pI$. By the same contraction calculation, restriction to the plane identifies $\mathcal H/I$ with the trace-free binary quadratics on that plane, spanned by $b^2,(b^\varphi)^2$. All the descriptions hold after imposing automorphisms, by averaging over groups of order prime to $p$.

## 2. Isolating a canonical class of lifts

For $\ell\nmid2p$ act on the polynomials by
$$
   (\mathcal A_\ell Q)_x(v)=\sum_{\phi:x\to y} Q_y(\phi v\phi^{-1}),
$$
one quotient of degree $\ell$ per kernel, using rational conjugation. The operations are integral at $p$, preserve harmonicity, and preserve $I$ since the differential multiplier $t$ is unchanged. They commute by composition of prime-to-$p$ isogenies. Take the target frame normalized by pullback, and write $b_C=\sum_{P\in C-\{0\}}X(P)$ for the quotient kernel. The pullbacks of the target basis are $\omega$ and $\ell\eta-b_C\omega$. Indeed Vélu's formula for the quotient abscissa is the sum of the translated abscissas minus $b_C$, and translations act trivially on cohomology. Thus the target value of $b$ is
$$
                              b_y=\ell b-2t b_C.                  \tag{5}
$$
Under a change of short frame $(A,B)\mapsto(u^4 A,u^6 B)$, $b$ has weight two. These facts also show that (3) is invariant under transport by isomorphisms.

For (3), (5) is the transformation of the lift coordinate $b/(2t)$ where $t\ne0$. Thus the reduction prescribed in (3) is Hecke equivariant with action $\ell T_\ell$ on $f$, by [the first lift direction theorem](R2119-a-splitting-on-the-first-lift-direction-and-many-independent-inert-cm-traces.md). Alternatively substitute (5), $\beta_y=\ell\beta_x$ and
$$
           (\partial f)_C=\ell\partial(f_C)+(p-1)b_C f_C
$$
directly to see the cancellation. This is a polynomial identity, including $t=0$.

On the kernel $p\mathcal H/pI$ the coefficient of $b^2$ has weight $-4$, and multiplication by $\beta^2$ identifies it with a function on the framed special curves of weight $2p-2$. The factors $\ell^2$ from (5) and from the change of $\beta^2$ cancel. The coefficient of $(b^\varphi)^2$ is the Frobenius counterpart with the same systems. The weight $2p-2$ function space is exactly $\beta M_{p-3}$ by evaluation. Indeed the evaluation of $M_{p-3}$ is injective since the weight is below $p-1$, and the dimensions agree by the Hasse count. For $p=12r+1,12r+5,12r+7,12r+11$ they are respectively $r,r,r+1,r+1$, counting a supersingular elliptic class only when its automorphisms permit the weight. Thus the kernel has only systems of $\ell^2T_\ell$ on $M_{p-3}$.

These systems are disjoint from $\ell T_\ell$ on $S_{p-1}$ even with two omitted. Here and below we use odd-index extraction on level one or two by $g^{\rm odd}(q)=(g(q)-g(-q))/2$, of level dividing four. A common system would give normalized eigenforms $g\in M_{p-3}, f_0\in S_{p-1}$ agreeing as $\Theta g$ and $f_0$ on indices prime to $2p$ by the Hecke recursions. For normalization one may take a simultaneous eigenvector at two also, then the first coefficient is nonzero by the usual theta test below weight $p-1$, and in the cuspidal space at weight $p-1$. In particular $g^{\rm odd}$ starts with $q$. Write $\Theta^{\rm mod}_v=H\partial_v+v\beta$ in weight $v$, of expansion $\Theta$. The form
$$
       \Theta^{\rm mod}_{p-3}(g^{\rm odd})-H f_0^{\rm odd}
$$
has weight $2p-2$ and expansion supported on multiples of $p$. Since this weight is prime to $p$, the further modular theta operation forces vanishing on the supersingular locus. This implies vanishing there of $g^{\rm odd}$, impossible in weight $p-3$.

The finite-dimensional commuting algebra on $I/pI$ therefore has a unique summand supported on the indicated systems of $S_{p-1}$. Project any lift of (3) to that summand. The reduction is unchanged by equivariance and the kernel has zero intersection with it. This proves the asserted existence and uniqueness of the class, with no semisimplicity required. Its dependence on $f$ is injective by the coefficient of $tb$ and injectivity of evaluation on $S_{p-1}$.

## 3. The interpretation at the original lattice and both Hecke laws

For $v$ of norm $D$ prime to $p$ the scalar $t$ satisfies $t^2=-D$. Let $C$ be its kernel. Factoring the resulting endomorphism as normalized quotient and frame scaling by $t$ gives $b=-b_C/t$ in (1). Indeed the second differential pulls back to $(D\eta-b_C\omega)/t$. The CM lift fixed by this endomorphism has
$$
                  t^2\theta=D\theta-b_C,\qquad
                  \theta=\frac{b_C}{2D}=\frac b{2t}.
$$
The lift exists uniquely by the two distinct eigenvalues, as in [the maximal-order CM trace theorem, §2](R2119-a-linear-family-of-simultaneous-cm-traces-from-prime-level-theta-series.md). Thus (3) evaluates to $D U_f$. The terms of norm divisible by $p$ vanish by $t=0$. The optimal embedding count at each order, including imprimitive terms, now gives
$$
                         F_Q\equiv X_f/4\pmod p,                  \tag{6}
$$
where $X_f$ is [the inert trace form, (11)–(12)](R2119-a-holomorphic-inert-trace-form-for-the-first-lift-direction.md). More explicitly for a CM class with effective unit order $w$ specializing to $x$, the two signs of the generator and the identifications of the special curve modulo lift automorphisms give $2w_x/w$ generators, all with the same value. This is the Gross lattice count of the maximal-order CM trace theorem, (3). Under the hypothesis $F_Q$ therefore vanishes on reduction.

We will use the identities at odd $\ell\ne p$
$$
        T(\ell^2) F_Q=\ell^2 F_{\mathcal A_\ell Q},
                  \qquad T(\ell^2) G_Q=\ell^2 G_{\mathcal A_\ell Q},  \tag{7}
$$
in weight $7/2$ with middle symbols $(-n/\ell)$ and $(-pn/\ell)$ respectively on index $n$. Both formulas have the last term $\ell^5$ times the coefficient at $n/\ell^2$. For clarity, transport the pure elements along the $\ell$-neighbours and multiply by $\ell$ to obtain an element $w$ at norm $\ell^2 n$. The factor on the right of (7) accounts for the quadratic evaluation. The multiplicity of $w$ is one when primitive at $\ell$. Indeed its nilpotent reduction determines the unique line, which works since the determinant is divisible by $\ell^2$. In an adapted basis both diagonal entries are divisible by $\ell$, the upper right entry is a unit and the lower left entry is divisible by $\ell^2$. For $w=\ell v$ the neighbours correspond to invariant lines for $v$, giving one plus the indicated symbol, or $\ell+1$ if $v$ itself is divisible by $\ell$. In the dual case the quadratic form is $4pN$, with $4p$ a unit at $\ell$, giving the second symbol. This is exactly the three-term coefficient formula. Away from $\ell$ both lattices are preserved by transport. Reversal of the neighbours respects the weights $1/(2w_x)$, since dual isogenies preserve their automorphism groups.

## 4. Modular transformations of the lattice sums

We record the details of the Fricke normalization, which affects the low weight in this argument. Use $W_N=\left(\begin{smallmatrix}0&-1\\N&0\end{smallmatrix}\right)$. For a positive-determinant matrix the slash of weight $k$ includes $(\det\gamma)^{k/2}(c\tau+d)^{-k}$. Square-root choices outside the modular group affect the identities below only by roots of unity of order dividing eight. On $\Gamma_0(4)$ use the exact theta multiplier $\nu(\gamma)=(c/d)\varepsilon_d^{-1}$, with $\varepsilon_d=1,\mathrm i$ according as $d=1,3\bmod4$, so a form of weight $r/2$ with trivial character transforms with multiplier $\nu^r$. We choose algebraic roots at one place over $p$. In this section and the next, $\doteq$ allows a fixed nonzero algebraic factor of valuation zero at that place.

The series $F_Q$ is a cusp form of weight $7/2$ on $\Gamma_0(4p)$ with multiplier $\nu^7$. Here is a verification by Poisson summation. For a single lattice and $c>0$ divisible by $4p$, first sum over residue classes modulo $cL_x$. At $\gamma\tau=a/c-1/(c(c\tau+d))$ the finite factor at dual vector $w\in L_x^\#$ is
$$
        \sum_{r\bmod cL_x}
                  \exp(2\pi\mathrm i(aN(r)+(r,w))/c).
$$
The radical $cL_x^\#/cL_x$ shows that it vanishes unless $w\in L_x$, and translation by $dw$ then extracts $\exp(-2\pi\mathrm i dN(w)/c)$. In the Fourier transform of the Gaussian the harmonic quadratic inserts $(c\tau+d)^2 Q_x(w)$. Indeed the Fourier transform at $w/c$ with Gaussian parameter $-1/(c(c\tau+d))$ inserts the inverse square of that parameter times $Q_x(w/c)$ by differentiating twice, the contraction term being zero by harmonicity. This also gives cuspidality at all cusps, since the same Poisson calculation for general $c$ has no constant term, the dual summand at zero vanishing.

For the remaining scalar compare the zero-frequency finite factor with that for the sum of three squares. The ratio is $2p$, exactly the ratio of the covolumes. We include the Gauss sum check. Work at each prime power in $c$ with the corresponding common unit coefficient by the Chinese remainder theorem. At odd primes different from $p$ the unimodular determinants differ by a square, giving equal Gauss sums. At $p^j$ with common unit $a_0$ use $-e,-p,pe$ as diagonal entries. A unit Gauss sum divided by $p^{j/2}$ equals one for even $j$ and $(a_0/p)$ times the normalized prime Gauss sum for odd $j$, whose square is $(-1/p)$. The last two entries use an extra factor $p$ each and exponent $j-1$. The resulting ratio is $-p$ for both parities. At $2^j$, $j\ge2$, write $g$ for the one-variable unit Gauss sum at $a_0$. The binary part $-4b_0 c_0$ contributes $4\cdot 2^j$, so the ratio is $4\cdot2^j\bar g/g^3=-2$. Indeed $|g|^2=2^{j+1}$ and $g^4=-2^{2j+2}$ by the quadratic Gauss sum formula, or by checking $j=2,3$ and using $g_j=2g_{j-2}$ thereafter. Thus the multiplier is that of $\vartheta^3$, namely $\nu^3=\nu^7$, where $\vartheta=\sum_{n\in\mathbf Z}q^{n^2}$.

Poisson summation at the Fricke matrix now gives
$$
           F_Q|W_{4p}\doteq p^{-1/4}G_Q,\qquad
           G_Q|W_{4p}\doteq p^{1/4}F_Q .                           \tag{8}
$$
In fact the scalar on the first dual sum before the factor $p$ in (2) has absolute normalization $(4p)^{7/4}/\sqrt{32p^2}$ up to a root of unity. The constants are the same for all $x$. Also $G_Q$ has multiplier $\nu^7(p/\cdot)$ on $\Gamma_0(4p)$. This follows by conjugation, comparing with $\vartheta^7$, whose Fricke transform is proportional to $\vartheta(p\tau)^7$.

## 5. Trace to level four with no loss of a digit

We prove the implication
$$
     F_Q\equiv0\pmod p\quad\Longrightarrow\quad
       \overline{G_Q}\in S_{p/2+3}(\Gamma_0(4);K)                 \tag{9}
$$
in the sense of reduction of a classical cusp form with coefficients integral at the chosen place. Put $h=(p-1)/2$ and
$$
      D(\tau)=\eta(\tau)^p/\eta(p\tau),\quad
      E(\tau)=\eta(p\tau)^p/\eta(\tau),\quad
      M=G_Q D(4\tau),\qquad k=p/2+3 .
$$
By the eta transformation law $D,E$ are holomorphic of weight $h$ on $\Gamma_0(p)$ with character $((-1)^h p/\cdot)$. Indeed the two eta congruences use $24\mid p^2-1$ and the cusp orders are $0,(p^2-1)/24$ in opposite orders. Thus $M$ is cuspidal of weight $k$ on $\Gamma_0(4p)$ with multiplier $\nu^{2k}$, since $\nu^2=(-1/\cdot)$. Also $D\equiv1$ on expansions. From (8) and the eta transformation at inversion,
$$
                     M|W_{4p}\doteq
                    p^{(p+2)/4}F_Q E(\tau).                      \tag{10}
$$
Indeed the factor for $D(4\tau)$ has $p$-exponent $p/2-h/2=(p+1)/4$.

Use the matrices
$$
 \gamma=\begin{pmatrix}p&(p^2-1)/4\\4&p\end{pmatrix},
 \quad U=\gamma W_4=\begin{pmatrix}p^2-1&-p\\4p&-4\end{pmatrix},
 \quad V=\begin{pmatrix}p^2-1&1\\-4p^2&-4\end{pmatrix}.
$$
Here $V=W_{4p}^{-1}U^{-1}W_{4p}$ up to a positive scalar. The matrix $U$ normalizes $\Gamma_0(4p)$ by direct multiplication and preserves its theta multiplier in the slash action. For the latter assertion use $U=\gamma W_4$ with $\gamma\in\Gamma_0(4)$ and $\vartheta|W_4\doteq\vartheta$, or compare the transformation of $M$ with that of $\vartheta^{2k}$. Put $M'=M|U^{-1}$. Then
$$
             M'|W_{4p}\doteq p^{(p+2)/4}
                       (F_Q|V)(E|V)                              \tag{11}
$$
in the respective weights.

Both factors on the right of (11) have integral expansions in fractional powers at infinity. Furthermore $F_Q|V$ has zero reduction when $F_Q$ does. For $E$ use
$$
      V=\begin{pmatrix}(p^2-1)/4&1\\-p^2&-4\end{pmatrix}
                                           \begin{pmatrix}4&0\\0&1\end{pmatrix}
$$
with first matrix in $\Gamma_0(p)$. For $F_Q$ use that its indices are $0,3\bmod4$ by the Gross lattice at two. Thus $F_Q(z)$ is a linear combination of $F_Q(z+c/4)$ for $c=1,3$ with coefficients integral at $p$. The two-by-two matrix expressing those translates on the two residue classes is invertible since $p$ is odd. For $c=1,3$, respectively, one has
$$
      \begin{pmatrix}1&c/4\\0&1\end{pmatrix}V
          =\gamma_c\begin{pmatrix}1&j\\0&4\end{pmatrix},
           \qquad j=0,2,\quad \gamma_c\in\Gamma_0(4p).
$$
In fact the first rows of the left sides are $(-1,0)$ and $(-2p^2-1,-2)$, with the same bottom row as $V$. This proves the assertion by transformation and substitution, with only powers of two and roots of unity as extra factors. The product in (11) has integer exponents since $M'|W_{4p}$ has period one.

Take the trace of $M'$ down to $\Gamma_0(4)$ and apply $W_4$. Coset representatives are $\gamma$ and $\gamma_i=\left(\begin{smallmatrix}1&0\\4i&1\end{smallmatrix}\right)$ for $0\le i<p$, by the bottom rows modulo $p$. The $\gamma$ term gives $M$ up to a fixed unit. The sum of the other terms is, up to one fixed unit,
$$
      \sum_{i=0}^{p-1}(M'|W_4)(\tau-i)
                    =p^{1-k/2}U_p(M'|W_{4p}).                      \tag{12}
$$
Indeed $\nu(\gamma_i)=1$ and $\gamma_i W_4=W_4\left(\begin{smallmatrix}1&-i\\0&1\end{smallmatrix}\right)$, with the same square-root choice since $\arg(\tau-i)-\arg(\tau)\in[0,\pi)$. Then $(M'|W_4)(z)=p^{-k/2}(M'|W_{4p})(z/p)$ in compatible choices. Since $1-k/2+(p+2)/4=0$, (11) and (12) show that this sum is integral and vanishes on reduction when $F_Q$ does. The trace followed by $W_4$ is a level-four cusp form, so dividing out the unit on the first term proves (9).

## 6. The low weight excludes every projected system

For $Q$ as in the theorem, use the whole Hecke span of its class in $I/pI$. All those classes have zero reduction of $F_Q$ by (6) and (7). Hence all their reduced dual series in (9) come from the indicated level-four cusp space. In this weight $k=p/2+3$ the usual Hecke middle coefficient at odd $\ell\ne p$ is
$$
    \left(\frac{(-1)^{h+3}n}{\ell}\right)\ell^{h+2}
                         = \left(\frac{-pn}{\ell}\right)\ell^2
                             \quad\text{in } K
$$
by quadratic reciprocity, and the last coefficient is $\ell^{p+4}=\ell^5$ in $K$. These agree with (7). If the image were nonzero it would thus contain a simultaneous eigenvector with system $\ell^3 a_\ell(f_0)$ for some normalized eigenform $f_0$ of weight $p-1$ on level one, for all odd $\ell\ne p$.

The integral weight system would then occur on $S_{p+5}(\Gamma_0(2);K)$. Here are details of this passage. Lift the half-integral weight vector to a classical form with integral expansion as furnished by (9). Apply the Shimura lift of squarefree index $t$ to obtain a cusp form of weight $2k-1=p+5$ at level two, by Shimura's theorem and Niwa's level theorem, in the formulation of [S. Purkait, *On Shimura's decomposition* (2012), §3, Theorem 2](https://arxiv.org/pdf/1205.7086#page=4). Its coefficient formula is integral,
$$
            A(n)=\sum_{d\mid n}\psi_t(d)d^{k-3/2}
                                           a(t(n/d)^2),
$$
where $a$ denotes the lifted coefficients and $\psi_t$ is the quadratic symbol of $(-1)^{k-1/2}t$ on odd integers, zero on even integers. For a suitable $t$ the result is nonzero modulo the place, by taking the squarefree part of the first surviving index. The good operators intertwine also after reduction. Indeed the coefficient formula at powers of an odd $\ell$ multiplies the series in $a(tm^2\ell^{2r})$, $(m,\ell)=1$, by $(1-\psi_t(\ell)\ell^{k-3/2}z)^{-1}$ in the variable $z$ for $r$. The middle term of the half-integral operator occurs only for $r=0$ and is exactly the term removed by this factor. Thus the eigenvalue recursion after this multiplication is the ordinary one with last scalar $\ell^{2k-2}$. Reduction gives a cusp form at tame level two by the expansion principle.

We can take an eigenvector $g$ in that system also for $U_2$ and normalize its first coefficient to one. Indeed if the first coefficient is zero, the recursions at all primes other than $p$ kill every coefficient prime to $p$. The modular theta test in weight $p+5$ then gives divisibility by $H$, leaving a cusp form of weight six at level two, which is zero by the valence bound and the two cusps.

There is a cusp form $g_0$ of weight $p+3$ on level one with expansion $\Theta^2 f_0$. Explicitly take
$$
                    g_0=\partial^2 f_0-(\partial^2 H/H)f_0 .
$$
Indeed $\partial^2H$ is divisible by $H$ as in the inert trace form theorem. Applying modular theta twice to $f_0$ gives $H^2 g_0$ since the intermediate weight $2p$ is zero in $K$. The form
$$
                   \Theta^{\rm mod}_{p+3}(g_0^{\rm odd})
                                         -H g^{\rm odd}
$$
has weight $2p+4$ and expansion supported on multiples of $p$, by the common eigenvalues at all odd primes different from $p$. This uses the matching determinant factors $\ell^{6+p-2}=\ell^{p+4}$ in the two recursions. One more modular theta operation, since $2p+4$ is prime to $p$, forces vanishing on every supersingular point. Thus $g_0^{\rm odd}$ vanishes there, and dividing by $H$ leaves an element of $S_4(\Gamma_0(4);K)=0$ by the index-six valence bound and the three cusps. This contradicts its first coefficient one. Therefore the image in (9) is zero on the whole indicated span, proving the theorem.
