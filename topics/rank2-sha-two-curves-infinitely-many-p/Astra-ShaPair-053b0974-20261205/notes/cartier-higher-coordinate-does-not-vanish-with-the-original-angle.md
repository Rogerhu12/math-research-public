# A higher Cartier coordinate need not vanish with the original angle

**Exact finite counterexample to pointwise proportionality only.** This is not a proof that every additional equivariant correspondence is impossible.

Use the actual R135 Cartier supplement and the complete original $219$ table, with
$$
 Q=929,\quad i_Q=324,\quad A=5-30i,\quad B=-2,\quad
 \kappa=\bar\delta B=-6-16i,\qquad N(A)+N(B)=929.
$$
Take the original angular class represented by $u=i_QA/B$. Then $u^4=602$ and the true $38$-state certificate gives $H_{219,Q}(u)=(0,0)$ as an actual Gaussian integer. For the same characteristic-zero rational function
$$
 \frac{P_{219}(Az)P_3(\kappa z)}{U(z)^{219Q}}=t\,g(X)
$$
the exact series calculation modulo $929$ gives
$$
 [X^{232}]g=0,\qquad [X^{1161}]g=142\ne0.
$$
These are the constant and first higher coordinates of the genuine Cartier image because $232=(Q-1)/4$ and $1161=232+Q$.

The [reproducible script](../scripts/r135-cartier-upper-coordinate-witness.mjs) reads the original full R43 polynomial and the same published Brandt certificate. It uses the algebraic addition law in the true parameter $s=\wp^{-1/2}$, $t=s'$:
$$
 s(u+v)=\frac{s_ut_v+s_vt_u}{1+s_u^2s_v^2},\qquad
 t^2=1-s^4,
$$
and the rigidified theta addition identity
$$
 U(u+v)U(u-v)=U(u)^2U(v)^2(1+s_u^2s_v^2).
$$
Writing $D_\alpha=U(\alpha z)/U(z)^{N\alpha}$, addition of $1$ or $\pm i$ consequently computes the rational polynomial $D_{\alpha+e}$ from $D_\alpha,D_{\alpha-e}$ and the same group law, starting with $D_1=D_i=1$ and $D_{1+i}=D_{1-i}=t$. The normalized formal square roots have constant one and all series divisions are by units. Horner evaluation then uses all 55 coefficients of $A_{219}$.

All operations in the submitted script are exact integer or finite-field operations within the binary64 integer range. The longest convolution has 1162 entries of size at most 928; division accumulates these before multiplying by a number at most 928, still less than $2^{53}$. Root independently executed the script against the registered source and obtained exactly
~~~text
q=929, iq=324, u4=602, H=[0,0], g232=0, g1161=142
~~~

Thus the vector of higher Cartier coordinates is not pointwise proportional to the actual original angular value, and its zero cannot be inferred merely from the zero of that value. In particular the common coefficient-height bound does not by itself make those higher coordinates additional rows of the original usual Selmer test. This excludes only that direct inference; a further integral correspondence preserving the same coefficient and local conditions would have to be proved on its own.
