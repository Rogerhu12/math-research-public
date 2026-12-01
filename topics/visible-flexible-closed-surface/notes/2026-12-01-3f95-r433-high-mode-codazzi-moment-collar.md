# Two independent Codazzi moments for every omitted harmonic at the actual R433 edge

Use the original R395 metric \(dq^2+f(q)^2du^2\), with \(dq=\sqrt E\,dv\) increasing toward the retained R433 outer band. Its boundary has \(v_b=1261007895663739/2251799813685248\) and position archive SHA-256 `47883f0db8a8f90b9e303420b9a5cfc98cab0d9d58f7a3acf0579a3b6df4f596`. Write \(L,M,N\) for the \(qq,q\theta,\theta\theta\) components of the second form in the orthonormal basis \((\partial_q,f^{-1}\partial_u)\). This calculation provides an exact collar for the two linear Codazzi equations with prescribed outer traces and a uniform bound in angular frequency. The nonlinear Gauss equation and the position of the inner rim remain to be solved.

## A verified bound on the fixed metric

From \(f=\sqrt G\), \(K_g=-f''/f\), with primes in \(q\),
\[
 f'^2+K_gf^2={G_v^2\over 2EG}-{G_{vv}\over 2E}
                 +{E_vG_v\over4E^2}.
\]
The script uses the R395 formulas for all derivatives, the original resonant root bracket and \(|P|,|\bar P|<17\) from the R395 certificate. A bounded positive-weight average of \(P\) gives the bound for \(\bar P\). The 128 adjacent closed cells include every \(v\) in \([.52,.57]\). All integer endpoints have denominator \(2^{48}\). The lower bounds for \(E,G\) have numerators \(490850815499160,714234720867038\). The upper bounds for \(G,|f'|,f'^2+K_g f^2\) have numerators \(739157573551262,105420772625638,1241833207899329\). Thus \(2.5<G<2.63\), \(|f'|<.375\) and \(f'^2+K_gf^2<4.412\). The following command recreates all five integers.

~~~sh
node scripts/3f95_short_waist_high_mode_codazzi_collar.cjs 128
~~~

## Matching both moments

For the cosine \(L_k,N_k\) and sine \(M_k\) convention put \(P=f^2M_k,\ T=fN_k\). Codazzi gives \(P'=-kfL_k,\ T'=kP/f^2+f'L_k\). The other real Fourier parity is obtained by changing the sign convention for \(M_k\). Let \(b=q(v_b)\), \(a<b\) and \(W(a,s)=\int_a^s f^{-2}dq\). Integration toward the inner rim yields
\[
 P(a)=P(b)+k\int_a^b f L_k,\qquad
 T(a)=T(b)-kW(a,b)P(b)-\int_a^b(f'+k^2 fW(a,s))L_k(s)\,ds .
\]
The ratio between the two unscaled integrands is \(w=f'/f+k^2W(a,s)\). It satisfies
\[
 w'={k^2-f'^2-K_g f^2\over f^2}>.19 k^2,\qquad |k|\ge3 .
\]
All \(k>0\) below count actual angular frequency.

For \(k\ge33\) put \(b-a=1/k\). The full collar lies in the certified range since \(\sqrt E>1.3\) and \(1/33<1.3(v_b-.52)\). With \(x=k(q-a)\), start from \(L_{\rm edge}=L_k(b)(10x^3-15x^4+6x^5)\). Add \(c_1\phi_1(x)+c_2\phi_2(x)\). Each \(\phi_i\) is nonnegative, has integral one in \(x\), and is supported on \([1/8,3/8]\) or \([5/8,7/8]\). An explicit \(C^2\) choice on each interval is \(560t^3(1-t)^3\) with local unit coordinate \(t\), zero elsewhere.

Let \(A_i=k\int f\phi_i\,dq\), \(B_i=\int(f'+k^2 fW)\phi_i\,dq\). Then \(1.58<A_i<1.63\) and \(|B_i|<.67\). The quotient \(B_i/A_i\) is the positive \(f\phi_i\)-weighted average of \(w/k\) on the \(i\)-th support. The distance between supports gives
\[
 B_2/A_2-B_1/A_1>.19/4,\qquad
 A_1 B_2-A_2 B_1>1.58^2(.19/4)>.118.
\]
Hence \(P(a)=T(a)=0\) fixes both coefficients uniquely. Cramer's rule yields the dimensionless estimate
\[
 |c_i|\le30|M_k(b)|+23|N_k(b)|+19|L_k(b)|.
\]
Indeed the two right sides after inserting \(L_{\rm edge}\) have magnitudes at most \(2.63|M_k(b)|+1.63|L_k(b)|\) and \(1.63|N_k(b)|+1.052|M_k(b)|+.67|L_k(b)|\). Both interior moment fields and \(L_k\) vanish at \(a\) and extend by zero further inward. The marks lie outside this collar.

The true R433 edge has finite Fourier position and derivatives. Its normalized frame and the second-form traces are real analytic in \(u\) because both Gram denominators are uniformly positive. Their Fourier coefficients therefore decay exponentially. The coefficient estimate permits summing the whole collar with all angular derivatives. Up to two radial derivatives of the constructed \(L_k\) cost \(O(k^2)\), and the moment equations give the corresponding bounds for \(M_k,N_k\). The extend-by-zero junction is \(C^2\) for the displayed bump choice. This gives the full incoming high-mode traces even when a low-mode solver optimizes only finitely many \(L_k\). The existing R433 position collar supplies the separate small correction for the difference between its actual radial position jets and the normalized moving frame. A future physical descendant requires its own nonlinear Gauss and closure checks, complete metric and normal tube.

[Fixed R395 metric](../results/R395-single-outer-wall-all-phase-thick-held-family.md) · [R433 equatorial band](../results/R433-sub-ppm-two-sided-equatorial-annulus.md) · [Integer interval consumer](../scripts/3f95_short_waist_high_mode_codazzi_collar.cjs)


## The true infinite tail of the 4788 boundary data

At \(v=v_b\) put \(v_1=X_v/\sqrt e,\ u_1=X_u/f\). Define \(A=v_1\cdot v_1,\ B=v_1\cdot u_1,\ C=u_1\cdot u_1,\ d=v_1\times u_1,\ \Delta=|d|^2\). The independent R433 certificate on 4788 gives \(\eta=5.756\,10^{-7}\) as an upper bound for the normalized Gram error. Hence
\[
 |A-1|,\ |B|\le\eta,\qquad
 |\Delta-1|\le2\eta+\eta^2<\delta=1.2\,10^{-6}.
\]
The same archive was retained in R437, whose complete normal tube has radius .37. In particular its true principal curvatures have magnitudes at most \(100/37\).

At this fixed radius \(e,f\) are constants in \(u\). Set
\[
 h_L=d\cdot X_{vv}/e,\quad
 h_M=d\cdot X_{vu}/(\sqrt e\, f),\quad
 h_N=d\cdot X_{uu}/f^2 .
\]
These are trigonometric polynomials of degree at most 495 because the Cartesian position and its derivatives have degree at most 165. Each has sup norm at most \((100/37)(1+\eta)^2<3\), by the true shape-operator bound. In the R433 boundary frame \(e_1=v_1/\sqrt A,\ n=d/\sqrt\Delta,\ e_2=n\times e_1\), the exact incoming data are
\[
 L=h_L\Delta^{-1/2},\quad
 M=h_M\Delta^{-1/2}A^{-1/2},\quad
 N=(h_N A^{1/2}-B h_M A^{-1/2})\Delta^{-1}.
\]
Here \(M=e_{1,u}\cdot n/f\). Differentiating \(X_u=(X_u\cdot e_1)e_1+(X_u\cdot e_2)e_2\) gives the last identity. In the first identity a radial change from \(v\) to \(q\) adds a tangential term with zero normal component.

Expand in \(A-1,\Delta-1,B\), with all three counted as order one. Each binomial coefficient for exponent \(1/2,-1/2,-1\) has magnitude at most one. The order-\(p\) polynomial of each displayed trace has sup norm at most \(3(2p+1)\delta^p\) and degree \(D_p=495+660p\). Cauchy–Schwarz and Parseval give a two-sided complex Fourier coefficient sum at most \(\sqrt{2D_p+1}\) times this sup norm. Since \(\sqrt{2D_p+1}<24p\) for \(p\ge3\), each trace satisfies
\[
 \sum_{|k|>1815} |\widehat {L}_k|,\quad
 \sum_{|k|>1815} |\widehat {M}_k|,\quad
 \sum_{|k|>1815} |\widehat {N}_k|
 \ \le\ 168\sum_{p\ge3}p^2\delta^p
 \ \le\ {1512\delta^3\over1-16\delta/9}
 \ <2.62\,10^{-15}.
\]
The same estimate bounds the uniform error from dropping total orders \(p\ge3\) before computing the retained coefficients. The degree-1815 polynomial can be evaluated by zero-padded Fourier products. The coefficients in frequencies \(33,\ldots,1815\) are determined by the actual Cartesian data. This bound does not estimate them by zero.

The two bumps have disjoint supports and each has maximum \(8.75\). The coefficient estimate above implies
\(\sup_q|L_k(q)|\le263(|L_k(b)|+|M_k(b)|+|N_k(b)|)\). Integrating the two moment equations gives
\[
 |M_k(q)|\le 1.052 |M_k(b)|+.652 \sup |L_k|,\qquad
 |N_k(q)|\le [1.63 |N_k(b)|+1.052 |M_k(b)|+.67\sup|L_k|]/1.58 .
\]
Thus the uniform contribution of all modes above 1815 in each of the exact collar traces is below \(2.1\,10^{-12}\), including the interior of their respective collars. The two-sided complex norms coincide with the sums of absolute real amplitudes for the D3 cosine and sine parities. This is a bound on the true infinite tails of the input and their Codazzi extension. The curvature and holonomy of the nonlinear boundary-value problem are separate quantities.

[4788 geometry on the retained annulus](../results/R437-closed-complement-retaining-the-sub-ppm-equatorial-annulus.md)
