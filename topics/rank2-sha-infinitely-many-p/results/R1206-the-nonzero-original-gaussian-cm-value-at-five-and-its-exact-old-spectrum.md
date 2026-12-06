# R1206 — The original Gaussian $P_{137}$ and its complete norm-five old term

Let $K=\mathbf Q(i),\ d=137,\ \beta=11+4i,\ I=11/4=37\pmod {137}$. The fixed lemniscatic factor $U$ is the one in the neighboring topic, session Astra-ShaPair-053b0974-20261205, [R42](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R42-one-integral-theta-vector-for-both-original-ordinary-periods.md). Take
$$
 F(z)=P_{137}(z),\quad G(z)=U(\beta z).
$$
Here $F$ is precisely the signed Jacobi factor in neighboring [R43, (1),(3)](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R43-the-two-fixed-jacobi-sources-as-signed-integral-squares.md). In period units $U(\Omega z)$ transforms under $z\mapsto z+h$, $h\in\mathbf Z[i]$, by $(-1)^{\mathrm{Re}(h)\mathrm{Im}(h)}\exp(\pi\bar h z+\pi |h|^2/2)$. Both sections have degree $d$. We have $F(0)=0,\ F^{(4)}(0)=32640,\ G(0)=1$. The second slot of a Hermitian matrix coefficient will be conjugated: if holomorphic products and their moments are desired use $G^\dagger(z)=\overline{G(\bar z)}=U(\bar\beta z)$ as the holomorphic second factor, and the Schrödinger column of $G$ in the Hermitian pairing. Both choices have mass one.

**The real Fourier columns and one split old place.** Write in period units
$$
 F(\Omega z)=e^{\pi d z^2/2}\sum_n A_n e^{-\pi n^2/d+2\pi inz},
 \qquad G(\Omega z)=e^{\pi d z^2/2}\sum_n B_n e^{-\pi n^2/d+2\pi inz}.
$$
Their common horizontal and vertical multipliers follow for $F$ directly from R43's complete $J_d$: each primary old matrix has $g_y^*g_y=dI$ and is the identity modulo 2 for $137$; the linear cross terms in its second variable cancel. Differentiation in that variable at zero therefore keeps the first variable's stated multipliers. For $G$ use the multiplier for $U$, $\beta\equiv1\bmod 2$ and $\mathrm N\beta=d$. These multipliers give $A_{n+d}=A_n,\ B_{n+d}=B_n$. Let $e_d(h)=e^{2\pi i h/d}$. On $V=\mathbf C^{\mathbf F_d}$ define symmetric displacements
$$
 (D(t,j)v)_n=e_d(j(n+t/2))v_{n+t},
 \qquad (D(t,j)D(k,l))=e_d((lt-jk)/2)D(t+k,j+l).
$$
Fractions in this finite formula are in $\mathbf F_d$. The characteristic zero half phase from the analytic Fourier transform instead gives the exact extra factor $(-1)^{tj}$, since $e^{2\pi i jt/(2d)}=(-1)^{tj}e_d(jt/2)$.

The identity $G(\Omega(z+\bar\beta/d))=\exp(\pi\beta z+\pi/2)G(\Omega z)$ determines $B_n$ up to a common constant. With $a=11,b=4$, comparison of the coefficient at $n$ gives
$$
 B_n/B_{n-b}=e_d(-a(n-b/2)).
$$
Equivalently read this without division as a recurrence. Since $b$ is invertible modulo $d$, the nonzero solution is $B_n=C_G e_d(-I n^2/2)$. Thus $D(t,It)B=B$, and $\langle D(t,j)B,B\rangle=0$ unless $j=It$, in which case it is $\|B\|^2$. The two lines $j=\pm It$ are precisely the eigenspaces of the Gaussian $i$ on the prime's position and momentum, since $I^2=-1$. For the split embedding $i\mapsto I=37$ selected in R43, $\beta(I)=22\ne0$. The reference column is the delta at zero in the finite split position: the inverse image lattice for this axis is $\beta(I)^{-1}\mathbf Z_{137}=\mathbf Z_{137}$ inside $137^{-1}\mathbf Z_{137}$, in the split-polarization rule of R43 §1. The line $j=It$ is its modulation stabilizer, as independently checked by the recurrence above. The opposite $i$-eigenline is the pure translation group in this same split polarization. Its lift is the symmetric Heisenberg lift along that isotropic line. Indeed its section there is additive, and the two projections of the original Heisenberg group on the split position and momentum use that symmetric lift (the residue characteristic is odd). The possible common metaplectic normalization of a change of polarization cancels in all column ratios. In particular the basis
$$
 e_k=D(k,-Ik)B
$$
is the split delta basis up to a single constant and rescaling the index $k$ by a fixed unit: the corresponding operators are the pure translations and $D(k,-Ik)D(l,-Il)=D(k+l,-I(k+l))$. A change of the origin would change the modulation character of $B$, which is the trivial character on $j=It$. A spurious linear phase in the basis would change the pure translation lift; equivalently parity $n\mapsto-n$, which sends $e_k$ to $e_{-k}$, excludes such a residual additive character at odd $137$. R43 (3) gives exactly the Legendre character of the split position extended by zero, so
$$
 A=C_F\sum_{k\in\mathbf F_d}\chi(k)e_k,\qquad \chi(k)=(k/137).
$$
The possible fixed scaling of the split coordinate contributes only a common sign. There is no missing old odd place. At 2 R43 uses $r=1$, and $\beta\equiv1\bmod2$. Equivalently the compatible periodic Fourier displacements above give the actual half phase $(-1)^{tj}$; no independent displacement across the binary half characteristic is being assumed.

**Full finite array.** For the ordered pair with holomorphic second factor $G^\dagger$, define
$$
 W(t+ij)=\sum_{n\bmod d} A_{n+t}\overline{B_n}\exp(2\pi i j(n+t/2)/d).
$$
A term of the above expansion of $A$ survives against $B$ exactly if $j-Ik=I(t+k)$, i.e. $k=(j-It)/(2I)$. The Weyl product contributes $e_d(-(It+j)k/2)=e_d(-(t^2+j^2)/(4I))$. Thus for all integers $t,j$
$$
 W(t+ij)=C\,(-1)^{tj}\chi(j-It)e_d\!\left(-{\mathrm N(t+ij)\over4I}\right),\qquad C\ne0.       \tag{1}
$$
The fixed scalar includes $\chi((2I)^{-1})$ and the normalizations of $F,G$. For norm five take $\lambda=-1+2i$. Both Gaussian multipliers preserve $tj\bmod2$, and $j-It$ is $-I$ times the chosen split embedding $t+Ij$. Therefore the quotient of their Legendre factors equals $\chi(\lambda(I)/\bar\lambda(I))=\chi(5)=-1$. Both new quadratic phases use $5\mathrm N(t+ij)$. We obtain identities of the entire old weight, including its zero residue,
$$
 U_\lambda W=-U_{\bar\lambda}W,\quad C_5W=0,\quad D_5W=2U_\lambda W,\qquad U_\lambda W(\alpha)=W(\lambda\alpha).                 \tag{2}
$$

**CM value and scope.** The elementary Mehler-Poisson calculation of the fixed binary theta applies to the square lattice with $\tau_0=i,N=d,M=2d$: the coefficients before Poisson are $A_{(r+t)/2}\overline{B_{(r-t)/2}}$ when $r\equiv t\bmod2$, and the finite positive Fourier transform in $r$ is (1). Thus the complex analytic value of the corresponding classical translated weight-one theta at this actual CM argument, up to a nonzero constant, is exactly
$$
 \mathcal V_q=\sum_{t,j\in\mathbf Z}(-1)^{tj}\chi(j-It)
       e_d\!\left(-q(t^2+j^2)/(4I)\right)e^{-\pi(t^2+j^2)/(2d)}
       \quad(q=1,5).
$$
The original $\mathcal V_1=0$ by $F(0)G^\dagger(0)=0$. An independent rigorous enclosure can group the finite coefficients by norm in the square $|t|,|j|\le L$; the absolute omitted tail is at most
$$
 4(1+\sqrt{2d})\frac{\exp(-a(L+1)^2)}{1-\exp(-a(2L+3))},\qquad a=\pi/(2d).
$$
Indeed the one-dimensional full Gaussian sum is bounded by $1+\int_{\mathbf R}e^{-ax^2}dx$, and consecutive omitted terms have ratio at most $e^{-a(2L+3)}$.

## The explicit two-variable Poisson identity

For clarity, let the periodic columns in the displayed Fourier expansions above include their fixed nonzero normalization constants. At the two origins their product is
$$
F(0)\overline{G(0)}=\sum_{m,n\in\mathbf Z} A_m\overline{B_n}\exp\!\left(-\pi(m^2+n^2)/d\right).
$$
Put $t=m-n$ and $r=m+n$. For fixed $t$, the coefficient $A_{(r+t)/2}\overline{B_{(r-t)/2}}$ on $r\equiv t\pmod2$, extended by zero on the other parity, is periodic modulo $2d$. Its positive discrete Fourier sum at $j$ is exactly $W(t,j)$. Poisson summation of the real Gaussian in $r$ therefore gives
$$
F(0)\overline{G(0)}=(2d)^{-1/2}\sum_{t,j\in\mathbf Z}W(t,j)\exp\!\left(-\pi(t^2+j^2)/(2d)\right).
$$
The Gaussian series are absolutely convergent. Replacing $W$ by $U_\lambda W$ gives the stated $\mathcal V_5$ up to its fixed nonzero scalar, at exactly this same CM argument and scale. In particular $\mathcal V_1=0$ is an analytic identity, not a conclusion inferred from a numerical interval containing zero.

## Public interval certificate

The entire finite-array computation was run only in public GitHub Actions: [run 47599170715](https://github.com/Rogerhu12/math-research-public/actions/runs/47599170715), job `145923166794`, at head `87ca426a8e6f8373f06ed8bc732f4fae76e3a558`. The job succeeded. Its [script](../scripts/check-gaussian-137-cm-at-five.py) uses `python-flint==0.8.0`, 384-bit interval arithmetic and the full square $|t|,|j|\le160$. It groups the exact signed Legendre coefficients by their integer norm; no sampling of old residues is used. The resulting real and imaginary intervals, before adding the absolute tail, are respectively

```
truncated real part = [-9.37701301236701018744088179311140494046826128243377438802992192282589218020425060075940755112886017423697687923 +/- 1.91e-111]
truncated imaginary part = [-5.38086179206615501575710617270420636628078634189259348445076821095783469793810012541465827313045749588109101838 +/- 2.37e-111]
absolute tail at most [6.084907842574568346699914074806271123715312493366595735307303839110854932596054660798279284919546317089736431846e-128 +/- 2.75e-240]
proved nonzero = True
```

Thus the real part of the full $\mathcal V_5$ lies strictly between $-9.378$ and $-9.376$, so $\mathcal V_5\ne0$. The absolute tail above proves that this is a certificate for the infinite sum. The first test at norm one returned an interval containing zero, consistent with the exact preceding identity.

The SHA256 of the ten mathematical stdout lines, with the GitHub timestamp prefix removed and one final newline, is `3430044e00471d9e7a8a25f95aab23fa0ec93da2c35f77ee23090c2161d0827f`; that of the complete decoded job log returned by the API, including its initial BOM, is `16a7ea4ac36967918709636337db6dd8b1d71e7dba0709521508ac4e1ad1956d`.

## The old local spectrum at the nonzero CM value

Keep the ordered *physical* Hermitian pair above. Use the two transverse $i$-eigenlines to put its $137$-part in split coordinates over $k=\mathbf F_{137}$. The position variable may be multiplied by a fixed unit and the momentum by its inverse. In these coordinates the two columns are $f(x)=\chi(x)$ and $g(x)=1_{x=0}$, up to nonzero fixed constants, by (3) of the neighboring R43 and the axial multiplier just proved. Throughout, a character of $k^\times$, including the trivial one, is extended by zero at $x=0$. For a tensor kernel $K(x,y)$ use the local convention
$$
 \mathcal W_K(s,t)=\sum_{y\in k}K(y+s,y)e_{137}(t(y+s/2)).
$$
This has the exact inverse
$$
 K(x,y)=\frac1{137}\sum_{t\in k}\mathcal W_K(x-y,t)e_{137}(-t(x+y)/2).
$$
For $K=f\otimes\bar g$, $\mathcal W_K(s,t)=\chi(s)e_{137}(st/2)$. Multiplication by $\lambda$ on the two split Weyl coordinates multiplies $s$ by $\lambda_1$, $t$ by $\lambda_2$, with $\lambda_1\lambda_2=5$. The resulting kernel is therefore, up to the same constants as before,
$$
 K_\lambda(x,y)=\chi(\lambda_1)\chi(x-y)\,1_{5(x-y)=x+y}.
$$
This follows from additive character orthogonality, with the $137$ canceling the exact inverse denominator. The support is $y=(2/3)x$, $x\ne0$. In particular its full multiplicative Fourier expansion is
$$
 K_\lambda(x,y)=\frac{\chi(\lambda_1)\chi(1/3)}{136}
       \sum_{\rho\in\widehat{k^\times}}
             \rho(2/3)\,(\chi\rho)(x)\,\overline{\rho(y)} .
$$
The identity also holds on the axes by the zero-extension convention. All 136 local coefficients are nonzero. Interchanging the split position or using the dual Weyl convention inverts the corresponding character labels together.

At every other odd finite prime both original factors are the same unramified lattice line up to scalar, and $\lambda$ away from $5,137$ acts there on the periodic weight by integral unit coordinate changes. In the *classical old source* $U_\lambda W$, the lattice at the newly chosen $5$ is still the old unramified one: $U_\lambda$ in the once-Hecke identity acts on the finite periodic residue weight, not by replacing the summation lattice with $\lambda^{-1}\mathcal O_K$. At 2 its factor in the integer Weyl indices is $(-1)^{tj}$, which is unchanged under both norm-five multipliers since they are the identity on $(t,j)\bmod2$. Inverse local Wigner consequently gives the same two dyadic ground lines as for the original pair. This also follows from $r=1$ in R43 and $\beta\equiv1\bmod2$ for the axial line, using the even lemniscatic theta characteristic. Thus no compensating varying character at 2 or at 5 enters this particular central value.

The four global units act separately on the two unary factors of each term when coefficient extraction at their two origins is made. At the old sphere and at infinity in weight zero use the same vacuum as for the axial $G$, which has $G(0)=1$. In split position the action of $i$ is unit dilation by $I$, or by $I^{-1}$ with the dual action, times the same split oscillator scalar on the entire position space. The origin vector $1_0$ fixes that scalar after including the other places and infinity: its genuine global rational-$i$ theta action has scalar one since its mass is nonzero. Therefore the mass of a column with unit character $\kappa$ vanishes unless $\kappa(I)=1$. Here $I=37$, $|I|_{\rm ord}=4$, and $\chi(I)=1$ since $137\equiv1\bmod8$. Both columns in the summand hence require $\rho(I)=1$. Precisely 34 characters of the cyclic group $k^\times$ meet this unit condition, forming $C_{34}$. This is a support bound at the central evaluation, with no assertion that every one of the 34 individual periods is nonzero.

The only characters in $C_{34}$ of order dividing four are $1,\chi$. For $\rho=1$ the first column is exactly the original $P_{137}$ column up to a nonzero constant; for $\rho=\chi$ it is the *second* column that is exactly $P_{137}$. The other column in each case is $1_{k^\times}$, the difference $1_k-1_0$ of the two unramified old lattice columns (the two Gaussian isogeny axes). It is not literally the original delta reference $1_0$. Both axial sources belong to the untwisted $E_1$ packet. The old quadratic columns give the $E_{137}$ packet as in R43. Regardless of the axial value, the two products are zero because the $P_{137}$ mass is zero. Thus the certified nonzero $\mathcal V_5$ comes entirely from the remaining 32 local labels of order 17 or 34. At this same split torus, finite changes of rational $j=1728$ curve relative to the untwisted CM character have order dividing four, since $\mu_4$ is the automorphism group of the geometric curve. Equivalently a quartic Kummer twist has local character of order dividing four also after restriction to $k^\times$. Norm-one coordinate changes preserving the two eigenlines act by their character phases and a normalizer can invert the labels; Galois conjugation preserves their orders. These operations cannot turn the nonzero 17-primary spectral support into the native quartic-twist part at this mark. This calculation leaves open non-toric level changes and separate arithmetic comparisons for the other actual CM markings.

## Remaining original arithmetic requirement

This result proves the classical value and its exact old spectral support. A passage from the actual Hecke neighbors to a fixed rational curve of rank at least two with the original usual local conditions still requires an additional arithmetic identity. The 32 higher-order local labels above do not supply that identity.
