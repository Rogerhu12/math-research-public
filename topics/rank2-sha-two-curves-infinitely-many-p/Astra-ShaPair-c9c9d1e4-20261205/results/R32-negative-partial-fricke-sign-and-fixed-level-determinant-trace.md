# R32 — The negative partial Fricke sign and a fixed-level determinant trace for the original full row

**Status. Proved intermediate result.** In [R30's notation](R30-the-original-character-row-as-two-eisenstein-product-coefficients.md) one has $F_\chi|W_q=-F_\chi$ and
$$
        \Theta_f(\chi)=-[1]\operatorname{Tr}_{Nq/N}F_\chi .
$$
The trace has an explicit double lattice sum at the fixed old level with the character evaluated on the integer determinant. The original second coefficient on the finite group remains to be shown nonzero on an auxiliary in each required progression.

## A Fourier calculation for arbitrary old weights

Write $\mathrm e_H(x)=\exp(2\pi i x/H)$ and $\widehat h(l)=H^{-1}\sum_{r\bmod H}h(r)\mathrm e_H(-rl)$ for a periodic function of period $H$. For any odd old function $h\bmod N$, define
$$
 U_h=\sum_{m,v\ge1}\chi(m)h(v)\mathrm e(mvz),\qquad
 V_h=\tfrac12 L(0,h\bar\chi)+\sum_{n,v\ge1}h(v)\bar\chi(v)\mathrm e(nvz).
$$
Here $\chi$ is any nontrivial even character modulo the prime $q=-1\bmod N$, and $y=\Im z$. With $C_H=-H/(4\pi i)$ the lattice model of $U_h$ is the value at $s=0$ of
$$
 C_N\sum_{m,l}\frac{\chi(m)\widehat h(l)y^s}
                    {(Nmz+l)|Nmz+l|^{2s}},
$$
and that of $V_h$ has $C_{Nq}$, $Nq$ in place of $N$ in the denominator, multiplier $1$ in place of $\chi(m)$, and $\widehat{h\bar\chi}_{Nq}(l)$ as its periodic weight in $l$. Omit the zero row in each lattice. Both prescriptions are absolutely convergent for $\Re s>1/2$. For continuation near zero the $l$-weights are periodic of mean zero, since $h(0)=(h\bar\chi)(0)=0$. Write each as any prescribed iterated difference of a bounded periodic function (successively choose zero-mean primitives). For $m\ne0$, summation by parts $j$ times in $l$ bounds the resulting inner sum by $O_{z,s,j}((1+|m|)^{-2\Re s-j})$, locally uniformly for $s$ near zero, using the $j$th derivative bound for the smooth denominator on that horizontal line. The $m=0$ series is treated by ordinary partial summation. This gives continuation and justifies evaluating the $l$-sum first. For $m>0$, the cotangent Fourier expansion and finite Fourier inversion give the positive modes with coefficient $-2\pi i/H$. For $m<0$, simultaneous negation gives the same contribution since the $l$-weight is odd and $\chi$ even. The zero row in the first variable of the second lattice contributes $L(0,h\bar\chi)/2$, by $\sum_{l\ne0}\mathrm e_H(-rl)/l=2\pi i(r/H-1/2)$ for $0<r<H$, paired symmetrically. These computations give exactly the stated two Fourier series, with no untracked scaling between them.

Finite CRT gives
$$
 \widehat{h\bar\chi}_{Nq}(l)
 = -\widehat h(l)\,\chi(l)\bar\chi(N)\tau(\bar\chi)/q .
$$
Indeed the old Fourier argument is $lq^{-1}=-l\bmod N$ and oddness supplies the minus. The new Gauss transform is $\chi(-lN^{-1})\tau(\bar\chi)$, with zero on $q\mid l$.

Choose integers $v,w$ with $qw-Nv=1$ and use the determinant-$q$ partial Fricke matrix $W=\left(\begin{smallmatrix}q&1\\Nqv&qw\end{smallmatrix}\right)$. In weight one use the normalized determinant slash. In the absolutely convergent first lattice its substitution makes the unimodular change
$$
      m'=m+vl,\qquad l'=Nm+qw l .
$$
The new denominator is $Nqm'z+l'$, the scalar from the slash and the imaginary part is $q^{1/2+s}$, and $l'=Nm\bmod q$, $l'=l\bmod N$. Comparison with the second lattice at zero therefore gives
$$
          U_h|W=-\frac{\sqrt q}{\tau(\bar\chi)}V_h.                    \tag{1}
$$
In particular the phase is independent of primitive/imprimitive parts of $h$. Also $W^2/q$ is integral in $\Gamma_0(Nq)$ and its lower-right entry $Nv+qw^2$ is $-1$ both modulo $N$ and modulo $q$. Every old character of $U_h$ is odd and its $q$-character is even, so $U_h|W^2=-U_h$. Hence
$$
          V_h|W=\frac{\tau(\bar\chi)}{\sqrt q}U_h.                     \tag{2}
$$

R30's weight tensor is symmetric and odd in both variables:
$W_0(s,c)=\sum_{r,t\bmod N} W_0(r,t)\delta_r^-(s)\delta_t^-(c)$, where $W_0$ denotes the oriented chain weight, to distinguish it from the Fricke matrix. Thus $F_\chi=\sum_{r,t}W_0(r,t)U_{\delta_t^-}V_{\delta_r^-}$. Equations (1)–(2) and symmetry prove $F_\chi|W=-F_\chi$. Its old diamond character as a sum is trivial: the diagonal action by any old unit multiplies the two old period indices by the same unit, and $W_0$ is projective. Equivalently on the old unit-group character expansion only pairs with product trivial occur; the degeneracies from nonunit strata do not change this argument. Its $q$-character is already trivial by R30.

In weight two, without any division by $q+1$, the unnormalized level trace is $F+U_q(F|W)$: besides the identity the $q$ matrices $q^{-1}W\left(\begin{smallmatrix}1&j\\0&q\end{smallmatrix}\right)$, $j\bmod q$, are integral in $\Gamma_0(N)$ and have distinct bottom projective rows $(1,j)\bmod q$. They complete the cosets and the sum over normalized weight-two slashes in the second factor is $U_q$. Equations (1)–(2) now give
$$
       \operatorname{Tr}_{Nq/N}F_\chi=F_\chi-U_q F_\chi,\qquad
       \Theta_f(\chi)=-[1]\operatorname{Tr}_{Nq/N}F_\chi.              \tag{3}
$$
This removes the genuine new-level part of the characterwise scalar without an orthogonal projection denominator.

## The determinant in the old lattice

Define $\widehat W_0(l,k)=N^{-2}\sum_{r,t\bmod N}W_0(r,t)\mathrm e_N(-t l-r k)$. Put $D=mk-rl$ for the two integral lattice rows $(m,l),(r,k)$, and use the convention $\chi(D)=0$ at $q\mid D$. Equation (3)'s trace is the value at $s=t=0$ of
$$
 -\bar\chi(N)\tau(\bar\chi) C_N^2
  \sum_{\substack{(m,l),(r,k)\in\mathbf Z^2\\(m,l),(r,k)\ne(0,0)}}
   \frac{\chi(D)\widehat W_0(l,k)y^{s+t}}
   {(Nmz+l)(Nrz+k)|Nmz+l|^{2s}|Nrz+k|^{2t}}.                         \tag{4}
$$
To see this, in the product of the two convergent Eisenstein lattices write the second first-coordinate index as $r=q n$. For $q\mid r$ the CRT factors give exactly $\chi(m)\chi(k)=\chi(D)$, and the scalar in (4) results from $C_{Nq}/q=C_N$. For a coset representative $\left(\begin{smallmatrix}a&b\\Nc&d\end{smallmatrix}\right)\in\Gamma_0(N)$ both rows undergo the same unimodular transformation $(m,l)\mapsto(am+cl,Nbm+dl)$. It preserves $D$ and the old double Fourier weight, since the latter is invariant under simultaneous multiplication of $l,k$ by an old unit. If $(r,k)\bmod q$ is nonzero, precisely one of the $q+1$ cosets enforces the original single-line restriction $q\mid r$ after change of variables, by the projective-line coset description. If the second row is zero modulo $q$, the character of the determinant vanishes. This proves (4) for $\Re s,\Re t>1/2$, and the trace of the separately continued products gives its indicated value.

The prefactor $\bar\chi(N)\tau(\bar\chi)$ is the value of the group-ring element $[N]^{-1}\sum_{a=1}^{q-1}\mathrm e_q(a)[a]^{-1}$ in the R1 real quotient. Its augmentation is $-1$. At every study prime dividing $q-1$ this is a unit after projection to the cyclic study-primary quotient (the coefficient field can include $\mu_q$, unramified at the study prime). Thus the scalar is not a source of extra vanishing. The complex analytically continued sum (4) is not termwise asserted to define an integral group-ring series. The finite formula in R30 supplies the actual integral row. These identities do not yet force its quadratic coefficient to be nonzero.

The old level in (3)--(4) is the fixed conductor of the chosen original curve. The full trace at that level is retained. This result does not identify it with a single Hecke eigenspace or with level 32, and a nonzero trace form alone does not imply that its specified coefficient or its original quadratic augmentation term is nonzero.

