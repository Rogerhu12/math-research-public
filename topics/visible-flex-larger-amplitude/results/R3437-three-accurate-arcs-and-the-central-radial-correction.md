# R3437. Retain all three accurate arcs with the central radial correction

The whole-motion improvement of R3397 can retain R3365 and R3373 simultaneously. Starting with those insertions, end the shoulder modification at R3365's $f=.6580798032162238$, replacing it on $[f-\delta,f]$ by linear attenuation to zero. For the R3179 clock denominator $D$ on piece 13 put $m=\min|D|>0$, $M=\max|D|$ on $[0,1]$, $\delta=10^{-10}(m/M)^2$. For each reference unit tangent on the shoulder the signed surrogate $H=N/D^2$ has norm below $1.372$ ppb by R3377. Since $\|N\|_\infty<1.372 M^2$, apply Markov on $[0,1]$ separately to $N$ and $D^2$, of degrees at most 160 and 32, respectively. This gives
$$
 |H'(u)|\le 2(160^2+32^2)1.372(M/m)^2<74000(M/m)^2.
$$
The clock width in physical time exceeds $.044$. Including the two $.000201$ charges, R3425's $.66$ bound at $f$ gives $.661$ throughout the strip for the original shoulder. On the strip an attenuated perturbation of fraction $\mu$ therefore costs at most
$$
 .661(1-\mu)+\mu\,.94251124+4\cdot10^{-8}\mu(1-\mu)\le.94251124.
$$
Geometry holds by the same spatial estimates. The remaining changes are below $.671$ by R3365 and R3373, and the R3421 witness on the starting movie persists. Hence R3397's actual whole-motion decrease greater than $.01943775\lambda$ holds with these insertions fixed. The three disjoint closed intervals of R3341, R3365 and R3373 now give a combined marked half-distance drop greater than $.10881031$ with price below $.01$ ppb throughout each.
