# R2307. Curved waist translations on a complete positive-width material annulus

**Theorem.** On the true R2151 surface at both $5/256$ and the stored time $0.015225383132953851$, set $s=x-b(q)$ with $b(q)=.9+.001\cos(2q)$. On the entire closed annulus $|s|\le.49$ and for both actual unit asymptotic tangents,
$$K<-.03,\qquad ds(v)\,dz(v)>.01857.$$
Thus there is a nonconstant smooth full-period belt allowing different rigid translations of its outer components. For $0\le\chi'\le.0005$ supported in its interior the actual position $P-\chi(s)e_z$ satisfies
$$g_{\rm new}(v,v)-g(v,v)<-.0274\chi'$$
where $\chi'>0$, and the difference vanishes where $\chi'=0$.

**Proof.** The belt lies inside the closed $[x_{60},x_{167}]$ native-material ring of R2299. The singular-value lower bound $.22777$ on the shoulder gives $|dq(v)|<1/.22777$ and $|dz(v)|\le1$. Since $|b'|\le.002$,
$$ds(v)dz(v)\ge dx(v)dz(v)-.002/.22777>.01857.$$
Also $|ds(v)|\le\sqrt{1+.002^2}/.22777$. The exact Gram difference on $v$ is $-2\chi'ds(v)dz(v)+(\chi')^2ds(v)^2$; the stated bound follows. More generally every smooth even periodic $b$ with $|b'|\le.003$ has $ds(v)dz(v)>.01418$ throughout its support inside the original annulus.

For larger slopes write $(A,B,C)= (n\cdot P_{xx},n\cdot P_{xq},n\cdot P_{qq})$, $n=P_x\times P_q$, $k=b'$. Put
$$C_k=C+2kB+k^2A,\quad H=Cz_x^2-2Bz_xz_q+Az_q^2,\quad T_k=(C+kB)z_x-(B+kA)z_q.$$
In coordinates $(s,q)$ the unnormalized $qq$ second form is $C_k$. The two vertical speeds with $ds(v)=1$ have product $H/C_k$ and mean $T_k/C_k$. Hence $C_kH>0$ and $C_kT_k>0$ exactly characterize strict positive products for the two null tangents. A smooth candidate passing both tests on a periodic central graph has a positive-width admissible neighborhood by compactness.

[Native interval proof and inputs](R2299-a-complete-strictly-contracting-hyperbolic-annulus-at-two-peak-times.md) · [Larger-slope graph search](https://github.com/Rogerhu12/math-research-public/blob/9accdc5f34ca60f51a5930df78199d60e626f737/.github/workflows/larger-6b811939-curved-rigid-translation-belts.yml) · [Public graph run](https://github.com/Rogerhu12/math-research-public/actions/runs/48915785413).
