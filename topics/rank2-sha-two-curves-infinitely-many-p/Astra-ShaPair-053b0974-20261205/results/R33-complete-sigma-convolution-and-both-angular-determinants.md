# A sigma-coordinate formula, integrated Fay identity and both original first-shell determinants

**Proved intermediate result.** The two fixed marked rows admit the additive convolution (1), with all three R29 slots and both inverse weights. On a complete list of first-division angular labels, the two fixed families in (7) recover full-rank matrices times the respective actual native negative moments. Their common fixed characteristic-zero Taylor matrix is specified at the end. A cross-prime nonvanishing statement remains open.

We retain \(p=\pi\bar\pi,\ m=p-1=4n,\ X=-4t^4\), and all normalizations of [R27](R27-original-negative-moments-from-three-lemniscatic-coefficients.md) and [the R29 supplement](R29-supplement-complete-original-moments-from-fixed-one-variable-germs.md). Write \(\rho=1+i\), \(Z(t)=z=tB(X)\), \(S(z)=(L+H)(X(t(z)))\), where \(L=\log B\). Let \(\sigma\) and \(\zeta=\sigma'/\sigma\) be normalized for the square period lattice of \(E_1:y^2=x^3-x\), with invariant form \(dx/(2y)\). The full native Robert is \(f_d=D\log R_d\), \(q=y/x=-1/t\), and \(\ell_d\) denotes the signed sum over the whole original tame marking for \(d=137,219\).

### The two negative moments from the same additive convolution

Put \(h_{s,d}=[z^{s-1}]f_d(z)\). Each full normalized moment of R29 satisfies
\[
 \frac{M_d(-k)}{e_{p,k}h_{5,d}}\equiv
 \sum_{i=1}^3\frac{(-S_p)^i}{im+k}\binom{3+k/m}{3-i}
 \sum_{h=0}^3 \frac{\{p(i+k/m)\}^{h}}{h!}
 \sum_{\ell+r_1+\cdots+r_h=in}
 \frac{h_{4\ell+1,d}}{h_{5,d}(4\ell+1)^{k-1}(-4)^\ell}
 \prod_{\nu=1}^h\frac{G_{4r_\nu}}{4r_\nu}
 \pmod{\pi^4}, \qquad k=1,2,                                          \tag{1}
\]
where \(r_\nu,\ell\ge1\), \(G_{4r}\) is the Eisenstein sum over the nonzero square lattice, and the connected Gaussian replacement \(S_p\) and local unit \(e_{p,k}\) are unchanged. The sum convention \(h=0\) gives precisely \(\ell=in\).

Indeed \(D^2H=4t^2\) by R29; \(D^2\log(z/t)=-z^{-2}-D^2\log t\); and \(Dt=\sqrt{1+4t^4}\) implies \(D^2\log t=4t^2-t^{-2}\). Thus \(S''=q^2-z^{-2}\). The isogeny \([\rho]\) with kernel \(O,T_0\) gives \(\rho^2\wp(\rho z)=q(z)^2\) by the Weierstrass duplication/addition law (or compare its two double poles and constant). Since \(S(0)=S'(0)=0\), this proves
\[
 S(z)=\log\frac{\rho z}{\sigma(\rho z)}
     =\sum_{r\ge1}\frac{\rho^{4r}G_{4r}}{4r}z^{4r}.                    \tag{2}
\]

Let \(C=B\exp(pH)\), \(Y=X C^{-1/n}=-4y^4\), so that \(y=t C^{-1/m}=z\exp[-pS(z)/m]\). R29's untruncated merged coefficient is the coefficient at \(Y^{in}\) of \(C^{k/m}F_{k,d}/h_{5,d}\), with \(F_{k,d}=I^kf_d^0/t^k\), \(I\) the primitive in \(z\) from zero. This follows by Lagrange inversion in \(X\), exactly the identity used for R27 (5) with \(A_\pi\) replaced by \(C\). As \(C^{k/m}F_{k,d}=I^k f_d^0/y^k\), a second Lagrange inversion, now in \(z\), gives
\[
 \frac{(-4)^{-in}}{im+k}[z^{im+k-1}]
       \frac{I^{k-1} f_d^0(z)}{h_{5,d}}\exp\big(p(i+k/m)S(z)\big).
                                                                         \tag{3}
\]
The prefactor \((-\pi)^i\binom{3+k/m}{3-i}\) of R29 is present on each such term.

For the exponential cutoff in (3), assign \(z,t\) weight \(1/m\) and \(p\) weight one. Through degree \(3m+2\), \(Z(t)/t\) has nonnegative weight because its sole possible negative-valuation coefficient is at \(t^m\), from \(B_n\). The inverse coordinate respects this filtration: choose \(\tau^m=p\); the leading coefficient of \(\tau^{-1}Z(\tau t)\) is one and its remaining coefficients in the required range are integral, so the inverse is integral there too. The same conclusion holds for \(S\), as \(L,H\) have nonnegative weight in this finite range by R29. The original \(I^{k-1}f_d^0(z)\) has weight at least \((k+3)/m\): in \(t\), for \(k=1\) use the fixed rational regular \(f_d^0\) of order at least four, for \(k=2\) the true \(K_d\) of order at least five integral throughout this range by R27. Composition preserves this bound. Only exponential powers \(h<p\) occur. At degree \(im+k-1\), the discarded \(h\ge4\) terms have coefficient of valuation at least \(\lceil4-i+4/m\rceil=5-i\); after the original prefactor, at most one lost digit in \(im+k\), the error is \(0\bmod p^4\). The same argument at \(h=0\) bounds the full coefficient below by \(1-i\), permitting \(\pi\mapsto S_p\) as in R29. Expanding (2) proves (1), including \((-4)^{-\ell}\) because \(\rho^4=-4\).

### Two slope parameters on the same signed input

The sigma addition law and (2) give the fixed two-variable identity
\[
 e^{-S(z+w)-S(z-w)+2S(z)+2S(w)}
 = z^2w^2\frac{q(w)^2-q(z)^2}{z^2-w^2}.
\]
A separate fixed identity contains the entire original signed evaluation, not only the unmarked kernel. Let \(a\ne b\), \(c=b-a\), and let \(u_E=Dq=x+1/x\). Define \(F_{a,b,d}(z)=\ell_d(q(Q+az)q(Q+bz)^2)\). The rational two-point identity of [R22 supplement (13)](R22-supplement-first-shell-residues-of-the-complete-fixed-germs.md) for \(q(Z+V)^2q(Z)\), specialized at \(Z=Q+az,V=cz\), gives
\[
 2F_{a,b,d}(z)=q(cz)^2 f_d(az)-u_E(cz)f_d(bz)-q(cz)f'_d(bz).
                                                                         \tag{4}
\]
Here \(\ell_d q(Q+z)=f_d(z)/2\); hence the derivative term incorporates the entire same signed marking. The term \(q(z)=\rho\zeta(\rho z)-2\zeta(z)\) follows from equality of its two residues, the square-lattice law for the quasi-periods (from \(\zeta(iz)=-i\zeta(z)\)), and oddness. Put \(A_r=(4r-1)\rho^{4r}\), \(U_r=2-\rho^{4r}\) for \(r>0\). Then (4) gives an exact expression for every \(N\ge1\):
\[
\begin{split}
 [z^{4N-2}]2F_{a,b,d}
 &=h_{4N+1,d}\frac{a^{4N}-b^{4N}+4Ncb^{4N-1}}{c^2}\\
 &\quad+\sum_{r+j=N;\ r,j>0} h_{4j+1,d}G_{4r}
 \left[A_rc^{4r-2}a^{4j}
 -(4r-1)U_rc^{4r-2}b^{4j}
 -4jU_rc^{4r-1}b^{4j-1}\right].                                     \tag{5}
\end{split}
\]
In fact the \(r>0\) coefficients of \(q^2,q,u_E\) are respectively \(A_rG_{4r},U_rG_{4r},(4r-1)U_rG_{4r}\); the three polar terms give the first line. In the ordinary specialization \(N=n\), for nonzero residue classes of \(a,b,c\), the scalar of \(h_{p,d}\) reduces to \(-1/(bc)\). Formula (5) therefore identifies that boundary Cauchy factor and all the \(h_{4j+1,d}G_{4r}\) interior terms in the same original rational kernel. In (1) the convolution has inverse weights \(4r\), up to three Eisenstein factors, and the three indices \(in\); all must be included to use its \(p^4\) consequence.

For independent \(z,w\), the same identity has an exact primitive with its boundary. In the full two-variable formal Laurent ring all terms in braces below are regular at \(v=0\), and the bracket \(q(v)f_d(z+v)+f_d(z)/v\) has constant \(-f'_d(z)\). Since the last two terms of (4) together are a derivative in \(w\), the equality \(S''=q^2-w^{-2}\) gives
\[
\begin{split}
 f_d(z)S(w)={}&2\int_0^w(w-v)\,\ell_d\big(q(Q+z)q(Q+z+v)^2\big)\,dv\\
 &+\int_0^w\left(q(v)f_d(z+v)+\frac{f_d(z)}v+f'_d(z)\right)\,dv .
                                                                        \tag{6}
\end{split}
\]
The same formula is linear for a single old translate of \(q\); therefore products \(S(w_1)\cdots S(w_h)\) may be inserted in the unintegrated identity in independent slots and then specialized, keeping all signed markings. For the \(I^{k-1}f_d^0(z)\) input of (3), take the sector in the independent first argument, integrate once in that argument if \(k=2\), and only then specialize the independent \(w_\nu\). In this order the factor \(1/(4\ell+1)^{k-1}\) in (1) is preserved. The rational addition identity used pointwise is
\[
 q(x+v)=\frac{q(x)u_E(v)-q(v)u_E(x)}{q(v)^2-q(x)^2}.
\]
It follows directly from the lemniscatic addition law; differently, the divisor and constant at \(v=0\) give \(q(v)q(v+x)+u_E(x)=q(x)\rho(\zeta(\rho(v+x))-\zeta(\rho v)-\zeta(\rho x))\), and then the Weierstrass zeta addition law yields the displayed expression.

### A full angular matrix on the first division fibre

Use the first-shell functional
\[
 \mathcal T_{k,p}(A)=\frac{g_k}{p\Omega_1^k}
                  \sum_{t\in\mathbf F_p^\times}\omega(t)^{-k}A(T_t).
\]
It sends \(I^k f_d^0\) to \(M_d(-k)\) by the R22 supplement (16) and R27 (4). Indeed the extra fourth-root sector is immaterial after this very Fourier projection: in the primitive, projecting the input \(f_d\) inserts the factors \(\epsilon^{-k}\) under \([\epsilon]\), which cancel exactly against reindexing the weight. For \(k=1,2\), define the fixed characteristic-zero germs
\[
 L_{k,a,b,d}(z)=\sum_{\epsilon\in\mu_4}(I^k f_d^0)((a+\epsilon b)z)
                            -4(I^k f_d^0)(az).
\]
For Gaussian integers \(a,b\) the arguments refer to the algebraic multiplications on the elliptic curve; the local primitives are the indicated Coleman primitives from \(O\). Use the latter, not merely formal substitution in a power series in \(z=\log_E(t)\), at individual torsion points. In the true coordinate \(t\), the formal CM endomorphisms have integral coefficients with zero constant and both primitives converge throughout the open unit disk (R27). The equality of the formal compositions there follows coefficientwise at \(O\) and their analytic compositions may be evaluated at the connected torsion. In this statement analytic evaluation of the characteristic-zero \(z\)-series at \(z(T)=0\) would be invalid. When \(k=1\), one may dispense with the sector before the weighted projection and use the logarithm of the fixed rational function \(\mathcal J_{ab,d}(P)=\prod_{\epsilon}R_d([a+\epsilon b]P)/R_d([a]P)^4\) by the original first-shell projector. With the periods, Gauss sum and normalization unchanged, reindexing \(T_t\mapsto T_{(a+\epsilon b)t}\) gives the exact value
\[
          M_d(-k)\Delta_{k,ab},\qquad
 \Delta_{k,ab}=\sum_{\epsilon\in\mu_4}\omega(a+\epsilon b)^k-4\omega(a)^k .
                                                                         \tag{7}
\]
Set \(\omega(0)=0\); if a slope is zero at \(\pi\) it kills the connected division and both primitives vanish at \(O\). For units \(a,b\) the matrix has
\[
 \frac{\Delta_{k,ab}}{p a^k}\equiv D_k((b/a)^4)\pmod\pi,\qquad
 D_k(x)=\sum_{j=1}^n u_{k,j}x^j,\quad
 u_{1,j}=-1/j,\qquad u_{2,j}=-2n/(j(j+n)).                           \tag{8}
\]
For the proof \(\omega(x)^k\equiv x^{kp}\bmod p^2\) for all \(x\in\mathbf Z_p\), including multiples of \(p\). Fourth-root averaging and constant subtraction retain only \(r=4(j+tn)\), \(1\le j\le n,\ 0\le t<k\). These \(r\) are prime to \(p\), and \((r-1)\operatorname{div}p=t\), because \(r=tp+4j-t\). Lucas gives \(\binom{kp}{r}/p=(k/r)\binom{kp-1}{r-1}\equiv(-1)^{t+1}(k/r)\binom{k-1}{t}\). Grouping exponents using \(x^n=1\) proves (8). Every diagonal coefficient \(u_{k,j}\) is nonzero, so two ordinary Vandermonde matrices show that (8) has rank \(n\) on *any two complete lists* of fourth-power orbit representatives. Thus, when \(M_d(-k)\ne0\), the determinant of (7) on these \(n\) by \(n\) sets has valuation exactly \(n(1+v_pM_d(-k))\). For \(k=2\) one can equivalently state the identity of determinant ideals, which includes \(M_d(-2)=0\). The two degree-\(\le n\) polynomials also obey the fixed shift \((4x\partial_x-1)D_2=-2D_1\) over the residue field.

For \(k=1\), the joint Taylor coefficient of \(L_{1,a,b,d}\) is
\[
 [a^{4i+1}b^{4j}z^{4(i+j)+1}]L_{1,a,b,d}
  =\frac{4D^{4(i+j)}f_d(0)}{(4i+1)!(4j)!}\quad(j\ge1).
\]
The functions in this construction are fixed in characteristic zero. The determinant in (7) still uses the varying connected first-shell trace at each prime; the characteristic-zero Taylor matrix instead is exactly the displayed rescaling of the original fixed derivative Hankel matrix.

For \(k=2\), the corresponding formula is
\[
 [a^{4i+2}b^{4j}z^{4(i+j)+2}]L_{2,a,b,d}
  =\frac{4D^{4(i+j)}f_d(0)}{(4i+2)!(4j)!}\quad(i\ge0,\ j\ge1).
\]
Both Taylor equalities are just the binomial theorem for the characteristic-zero primitive \(I^k f_d^0\); they include every power in the indicated sector.
