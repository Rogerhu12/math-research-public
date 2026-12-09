# Removing the own-prime conductor from primitive residual averages

**Status: proved.** Session Astra-serre-272e3495-20261206.

Let $M=\mathbf Q(\sqrt{-3})$, let $B/\mathbf Q$ be any rational sextic twist of $y^2=x^3+1$, and let $\phi$ be its algebraic CM Hecke character of infinity type $(1,0)$. Let $p>37$ be inert in $M$. Write

$$
 f=f_p(\phi)\in\{0,1\},\qquad
 N'=N_B/p^{2f},\qquad D'=1+\log\log(3N').

$$
Let $H_p$ be the full ring class field of conductor $p$, let $L_p$ be its subfield of index two, and put $t=(p+1)/6$. Thus $\operatorname{Gal}(L_p/M)=C_t$ and $\operatorname{Gal}(H_p/M)=C_{2t}$.

For a primitive character of $C_t$, all the central signs are

$$
                       s_{\rm half}=(-1)^{1-f}W(B).                 \tag{1}

$$
For a primitive character of $C_{2t}$, all the central signs are

$$
                       s_{\rm full}=(-1)^fW(B)(-1)^{v_3N_B}.        \tag{2}

$$
In both formulas the twisted rational conductor is exactly $N'p^2$, including $f=1$. A primitive character means a character of exact order of the indicated cyclic group.

**Analytic theorem.** Fix $k$. In either group, assume its order has at most $k$ different prime divisors and its sign in (1) or (2) is $+1$. There is an effective constant $C_k$, independent of the sextic twist, such that

$$
                  p>C_k\sqrt{N'}(D')^2                             \tag{3}

$$
implies nonvanishing of $L(1,\phi\eta)$ in each orbit of the primitive characters under automorphisms fixing $M$. Consequently the entire primitive part of $B(L_p)$, or of $B(H_p)$, respectively, has rank zero. If three divides the indicated group order, both coefficient orbits are included.

**Consumer on the original curve.** Let $E/\mathbf Q$ be non-CM, with arbitrary rational invariant, and suppose its actual nonsplit-normalizer field at $p>37$ is $M$. Use the actual target $B=B_-:y^2=x^3-1728/\Delta_E$. If

$$
                       (-1)^fW(B)=-1

$$
and $\omega(t)\le k$, then

$$
        p\ll_k \sqrt{N_B/p^{2f}}\,
                \bigl(1+\log\log(3N_B/p^{2f})\bigr)^2.              \tag{4}

$$
This covers integral $j(E)$ and bad reduction of the target at the actual prime. The arithmetic constant includes a bounded-length short-sum threshold and is not asserted effective.

There is also a full-field version on the same original input. Define $V,V^*,d$ from the original positive odd contacts with $1728$ and the original defect at two as in [the other-half theorem](R2119-the-other-half-of-the-eisenstein-ring-class-field-and-cancellation-of-the-positive-quartic-conductor.md), and put $A=B^{(d)}$. The comparison twist is unramified at $p$, so it has the same $f$. If

$$
                     (-1)^f W(A)(-1)^{v_3N_A}=+1

$$
and $\omega(2t)\le k$, then

$$
        p\ll_k \sqrt{N_A/p^{2f}}\,
                \bigl(1+\log\log(3N_A/p^{2f})\bigr)^2.              \tag{5}

$$
Here $\sqrt{N_A/p^{2f}}\asymp\sqrt{N_B}/(Vp^f)$. Thus the actual quadratic comparison deletes its positive quartic support and the primitive residual estimate deletes the own-prime conductor as well.

## 1. Why no primitive local cancellation is possible

At $p>3$, the curve $B$ becomes $y^2=x^3+1$ over a Kummer extension of degree dividing six. The latter has good reduction at $p$. Thus the finite inertia character $\phi|_{I_p}$ has order dividing six. In particular its conductor exponent is zero or one.

Since $M$ has class number one, its ring class group of conductor $p$ is the quotient of $(\mathcal O_M/p)^\times$ by rational units and global units. The local units at $p$ therefore surject onto the whole group. A primitive character of $C_t$, or of $C_{2t}$, has that exact order also on inertia at $p$. For every inert $p>37$, $t\ge7$. Hence its inertia character cannot equal $\phi|_{I_p}^{-1}$. This proves

$$
                         f_p(\phi\eta)=1                          \tag{6}

$$
for every primitive character under consideration, whether $f=0$ or $f=1$. At other finite places $\eta$ is unramified, so it does not change the conductor. The rational conductor of the CM theta form is $3\,N_{M/\mathbf Q}\mathfrak f(\phi\eta)$. Equation (6) gives exactly $N'p^2$.

For completeness, put $e=\eta_p(\sqrt{-3})$. It is $+1$ on the half group and $-1$ on a primitive character of the full even-order group. The general inert relative-root-number formula gives at $p$ the quotient

$$
                  (-1)^{\,f_p(\phi\eta)-f_p(\phi)}\,e^{-1}
                          =(-1)^{1-f}e^{-1}.                       \tag{7}

$$
This is the calculation of [Li–Xu, Proposition 3.4 and the proof of Lemma 3.8](https://arxiv.org/html/2502.12648v2#S3.SS2), before specializing the twisting character to odd order. It requires (6), and does not require the strict inequality $1>f$. Its positive real magnitude is one because the quotient is a sign.

At the prime over three, global reciprocity gives the unramified value $e^{-1}$ at the uniformizer $\sqrt{-3}$. Its root-number exponent is the Hecke conductor exponent plus the local different exponent, namely $v_3N_B$. At other primes the unramified factors cancel at split pairs; at an inert prime the prime ideal is rational principal and its ring class character is one. The infinite character is unchanged. Multiplying gives

$$
 W(\phi\eta)=(-1)^{1-f}W(B)e^{\,1+v_3N_B}.

$$
This proves (1) and (2). In particular the half-field sign condition at a bad own prime is $W(B)=+1$. Using the good-prime condition $W(B)=-1$ at such a prime would give the wrong sign.

## 2. The primitive average with the reduced conductor

We give the estimates with their exact changed parameters. Put

$$
 C=\sqrt{N'},\quad u=2\pi/(Cp),\quad m=\operatorname{rad}(N'p),
 \quad \delta=\chi_{-3},\quad
 M_0=2L(1,\delta)\prod_{q\mid m}(1-\delta(q)/q),\quad
 M_1=\prod_{q\mid m}(1+1/q).

$$
At a positive sign, every primitive label has the same Mellin expansion

$$
 L(1,\phi\eta)=
       2\sum_{(\mathfrak a,m)=1}
          \frac{\phi(\mathfrak a)\eta(\mathfrak a)}
                    {N\mathfrak a}\exp(-uN\mathfrak a).             \tag{8}

$$
It is essential to use this $N'$, this $u$, and this deleted set for every auxiliary imprimitive label as well. For those auxiliary labels (8) is a definition of a smoothed series; no root-number or conductor assertion is made. Möbius inversion later cancels all of them. In particular possible cancellation with an order-three or order-six auxiliary label at a bad $p$ cannot affect the argument.

Let $h=t$ or $2t$. Write $r=1$ when $3\nmid h$, and $r=3$ otherwise. Fix one coefficient orbit $\mathcal X$, represented by primitive labels $b\bmod h$ with $b\equiv e_0\bmod r$. For $s\mid\operatorname{rad}(h)$, $(s,r)=1$, average the common smoothed series over $s\mid b,\ b\equiv e_0\bmod r$, normalized by $1/h$. Call this $A_s$. Orthogonality gives weight $1/(rs)$ times a unit on the subgroup of order $rs$ and zero elsewhere, and weight $1/(rs)$ on its identity.

The inverse image of this subgroup in the residue projective torus consists of $6rs$ lines in the half case and $3rs$ in the full case. Each is an index-$p$ lattice in the Eisenstein integers. Its shortest vector $a$ has length $\lambda<p$, and is primitive in the ambient lattice. The number of points off $\mathbf Q a$ of length at most $R$ is $O(R^2/p)$: extend $a$ to a lattice basis, count the rows spaced by $p\sqrt3/(2\lambda)$, and count at most $1+2R/\lambda$ points on each row. Integration gives total off-line weight $O(\sqrt{C/p})$ per line.

On the shortest line, if its generator meets the bad-prime support the entire contribution is zero. Otherwise $\phi((n))=n\delta(n)$ and rational generators have trivial projective weight. Bounded partial sums of $\delta$, followed by inclusion and exclusion at $q\mid m$, bound the whole line by $O(M_1/\lambda)$. This signed estimate does not depend on the local inertia character of $\phi$ at $p$.

In a noncentral surviving line,

$$
                a^{rs}\equiv\xi\bar a^{rs}\pmod{p\mathcal O_M},

$$
with $\xi\in\mu_6$ in the half case and $\xi\in\mu_3$ in the full case. The difference is a nonzero algebraic integer, so $2\lambda^{rs}\ge p$. If the difference were zero, $a/\bar a$ would be a root of unity in $M$; this is exactly a real or imaginary central direction. The real shortest lines give the rational ideals $(n)$, whereas every imaginary shortest line is deleted at the ramified prime three. Distinct surviving residue lines also give distinct shortest vectors up to sign. Lattice packing therefore bounds the sum of their reciprocal lengths by $O(\sqrt{rs})$.

The real lines give $M_0/(rs)$. Removal of the smoothing has error $O(2^{\omega(m)}\sqrt u/(rs))=O(p^{-1/2})$, since $2^{\omega(m)}\ll (N')^{1/4}$, with an absolute constant that absorbs the extra prime $p$. Combining all estimates, including the same orthogonality factor $1/(rs)$, gives

$$
 A_s=\frac{M_0}{rs}
    +O\left(p^{-1/2}+\sqrt{C/p}
       +M_1\min\{(2/p)^{1/(rs)},(rs)^{-1/2}\}\right).               \tag{9}

$$
All constants are absolute and independent of $f$. These are also the line and packing estimates proved in detail in [the primitive-average theorem, §§1–2](R2119-primitive-ring-class-central-values-on-each-coefficient-orbit-at-an-actual-eisenstein-prime.md).

Now take $\sum_s\mu(s)A_s$. The minimum in (9) is $O((\log p)^{-1/4})$, by separating $rs\le\sqrt{\log p}$ from the remaining terms. Thus

$$
 \frac1h\sum_{\eta\in\mathcal X}L(1,\phi\eta)
   =\frac{|\mathcal X|}{h}M_0+
    O\left(2^{\omega(h)}
       \{p^{-1/2}+\sqrt{C/p}+M_1(\log p)^{-1/4}\}\right).          \tag{10}

$$
The main coefficient is at least $1/(3\cdot2^k)$. Elementary Mertens and Chebyshev estimates give $M_0\gg(D')^{-1}$ and $M_1\ll D'$. To see independence from the possibly large removed factor $p^2$, apply the product estimate only to prime divisors of $N'$; the extra prime $p$ contributes a bounded factor. Split those divisors at $\max(3,\log^2(3N'))$, bound the small-prime product by its logarithm, and bound the log of the remaining product by $O(\log(2N')/\log^2(3N'))$.

Under (3), $D'\ll1+\log\log(3p)$. An effective $k$-dependent increase of $C_k$ makes all three errors in (10) smaller than its positive main term: the off-line term is at most $C_k^{-1/2}/D'$, and the final term tends to zero relative to the main term since $(1+\log\log(3p))^2/(\log p)^{1/4}\to0$. The mean has positive real part. This proves nonvanishing separately for each coefficient orbit. The CM modular-factor rank-zero argument from [the ring class trace theorem, §3](R2119-ring-class-traces-at-a-genuine-pole-and-central-vanishing-in-the-eisenstein-field.md) then proves the rank assertions: include every orbit and both CM coefficient types, and use the quadratic CM self-twist for descent over $M$.

## 3. Returning to the original residual prime

For the half field the actual six-term trace of the original eta neighbors is in $B_-(L_p)$. For the full field the actual three-term trace is in the original cyclic lift of degree $2t$; its odd components transport to $A(H_p)$ by the specific quadratic character $d$. This is the character identity proved in [the other-half theorem, §§1–2](R2119-the-other-half-of-the-eisenstein-ring-class-field-and-cancellation-of-the-positive-quartic-conductor.md); it uses the actual original field, and it remains valid at a bad $p$. The choice of $d$ is unramified there.

For either trace, the product of the differences $1-\sigma^{h/\ell}$ over the different primes $\ell\mid h$ kills every imprimitive character and expands into at most $6\cdot2^k$, or $3\cdot2^k$, distinct signed original labels. The [short-sum field theorem](R2119-large-fields-for-short-sums-of-original-neighbors-and-simultaneous-primary-support.md) makes this point non-torsion above a bound depending only on $k$, uniformly in the original curve and its rational invariant. Thus a primitive character really occurs on the indicated trace. In the full group every such character is odd and so transports to precisely the target $A$.

Above that threshold and (3), the same specified primitive component would be both nonzero and zero. This proves (4) and (5). For the finitely bounded smaller values of $p$, increasing the implied constant absorbs the geometric threshold since $N'\ge1$. This step explains why the arithmetic constants are not asserted effective even though the analytic constant is effective.

## 4. Removing a positive own-prime contact

Suppose now that $[\Delta_E]=[-3]$, and define

$$
 U=\prod_{\substack{q\ge5,\ v_q(J)>0\\3\nmid v_q(J)}}q,\qquad
 P_{\rm pole}=\prod_{\substack{q\ge5,\ v_q(J)<0\\3\nmid v_q(J)}}q.

$$
For $q\ge5$, the local conductor calculation gives
$\sqrt{N_B}\asymp U P_{\rm pole}$; the bounded factors at two and three are absorbed in absolute constants. This is the variable-support calculation in [the horizontal theorem](R2119-a-horizontal-central-value-average-for-the-eisenstein-rotation-field.md). One can see it directly from $v_q(\Delta_E)$ even and $3v_q(c_4)=v_q(J)+v_q(\Delta_E)$: at a positive or negative cubic contact the target coefficient has valuation two or four modulo six and conductor exponent two; at the other primes it has valuation zero modulo six and is good. Positive contact with $1728$ has valuation divisible by six and contributes no conductor.

The actual exceptional $p$ is never a pole. Therefore $f=1$ exactly when $p\mid U$. The actual comparison has $V=1$, $d=1$ or $-2$, and $W(A)=W(B)$, as proved by its dyadic calculation. If $\omega(2t)\le k$ and at least one of the two sign tests holds, (4)–(5) yield

$$
 p\ll_k \frac{U P_{\rm pole}}{p^f}
       \left(1+\log\log\left(3\,\frac{U P_{\rm pole}}{p^f}\right)\right)^2.          \tag{11}

$$
Changing a positive bounded factor or replacing its square inside the double logarithm changes only an absolute constant. If $v_3N_B$ is even, the two sign tests are complementary for both $f=0$ and $f=1$; hence (11) has no root-number hypothesis in that case. If $v_3N_B$ is odd, both tests are satisfied precisely when $(-1)^fW(B)=-1$, and neither is supplied by this argument in the opposite case.

If all pole orders are divisible by three, $P_{\rm pole}=1$. In particular, for a bad own prime in an admitted sign case,

$$
              p\ll_k (U/p)\bigl(1+\log\log(3U/p)\bigr)^2.           \tag{12}

$$
For example a fixed bound on $U/p$ now bounds such $p$; the removed factor was previously allowed to make a conductor inequality tautological. The general $U/p$, the number of prime divisors of the tame order, and the simultaneous negative-sign cases remain uncontrolled. None of (11)–(12) is asserted to complete absolute uniformity.
