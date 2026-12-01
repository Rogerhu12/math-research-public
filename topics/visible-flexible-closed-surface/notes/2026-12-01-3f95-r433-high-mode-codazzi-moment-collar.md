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
