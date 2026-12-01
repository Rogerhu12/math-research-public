# Varying an earlier physical Fourier shear through all later shears of a rolling sphere

The [eleven actual Fourier changes](../notes/2026-12-01-r938-eleven-transverse-fourier-updates-of-the-rolling-sphere.md) left different worst metric, curvature and ordered contact sources. Changing one of their stored coefficients changes the input of every later shear. Here the position, the two material tangents, their three second derivatives and both short-chord moments all refer to the same ordered composition. The scalar time factors below are constant on each material slice.

Write one complex Fourier mode as $E=\exp(i k\cdot(X-c))$. A real spatial step adds $a\operatorname{Re}(dE)$ in a fixed real direction $a$ with $k\cdot a=0$, using an arbitrary complex $d$ (including its temporal factor). A finite sum sharing this axis has the global inverse obtained by subtracting the same sum: all transverse phases are invariant along $a$. A sequence of different axes is again a global diffeomorphism in reverse order. This statement preserves any embedding already present. The amount of reach and the metric of its image require their own estimates.

For a coefficient in an *earlier* shear let a dot denote its genuine variation. Put $q_j=k\cdot X_j$, $q_{jl}=k\cdot X_{jl}$, $v=k\cdot\dot X$, $v_j=k\cdot\dot X_j$, $v_{jl}=k\cdot\dot X_{jl}$. For the later mode the three required expressions are
\[
 \dot E=iEv,\qquad
 \dot E_j=E(iv_j-vq_j),\qquad
 \dot E_{jl}=E[iv(iq_{jl}-q_jq_l)+iv_{jl}-v_jq_l-q_jv_l].
\]
Add the real projections of these expressions to the incoming variations. A coefficient introduced at the current shear contributes the undifferentiated mode and its two material derivatives directly. Applying this recursion to all subsequent maps includes the third spatial derivative of each later map which enters the variation of a material second derivative.

For the two directed moments on an ordered short chord with endpoints $P,Q$ and fixed material scale $h>0$, let $U$ be its normalized chord and $F,B$ its source and target second moments in the convention of the [two-moment transport](https://github.com/Rogerhu12/math-research-public/commit/bbb5108b18d7cb212c8d2486b774ed6458ec9659). Set $u=k\cdot U$, $f=k\cdot F$, $b=k\cdot B$, $z=ihu$, $E_0=e^{ik\cdot(P-c)}$, $E_1=e^{ik\cdot(Q-c)}$. Define
\[
 \phi_j(z)=\sum_{m\ge0}\frac{z^m}{(m+j)!}
 =\frac1{(j-1)!}\int_0^1(1-s)^{j-1}e^{sz}\,ds .
\]
The scalar contributions before taking the real projection are
\[
 V_U=E_0 iu\phi_1,\qquad
 V_F=E_0(if-u^2\phi_2),\qquad
 V_B=E_1 ib-E_0u^2(\phi_1-\phi_2).
\]
They follow from the exponential chord difference and its source and target linear remainders. In exact evaluation $Q-P=hU$. When a quadrature approximation to the incoming moments is used, these formulas define the corresponding propagated finite observation.

Let $p_0=k\cdot\dot P$, $p_1=k\cdot\dot Q$. Differentiate the three expressions by setting $\dot E_j=iE_jp_j$, $\dot z=ih\dot u$, and
\[
 \dot\phi_1=(\phi_1-\phi_2)\dot z,\qquad
 \dot\phi_2=(\phi_2-2\phi_3)\dot z .
\]
The identities follow by differentiating the entire series, or directly using $s=1-(1-s)$ in the integrals. In particular
\[
 \dot V_F=i p_0 V_F+E_0(i\dot f-2u\dot u\phi_2-u^2\dot\phi_2),
\]
and
\[
 \dot V_B=E_1(-p_1b+i\dot b)
 -E_0\bigl[ip_0u^2(\phi_1-\phi_2)+2u\dot u(\phi_1-\phi_2)
             +u^2(\dot\phi_1-\dot\phi_2)\bigr].
\]
The normalized chord derivative itself is $\dot V_U=i p_0V_U+E_0i(\dot u\phi_1+u\dot\phi_1)$. These equations involve no division by the material length. The two original quadrature rules are propagated and differentiated separately. No enclosure of the true integrated chord is inferred from their agreement.

For the actual finite-step comparison let $T$ contain the two material tangents as rows, $n$ the oriented normal and $T^+=(TT^T)^{-1}T$. For any displacement $V$ with variation $\dot V$,
\[
 (n\cdot V)^{\displaystyle\cdot}
 =n\cdot[\dot V-(T^+V)^T\dot T].
\]
Use $V=F$ at the source, $V=B$ at the target with that target's own normal, and $U$ in each squared denominator. Substitution in $2\tau|n\cdot V|/|U|^2$ supplies the linear model on both orders. At zero projection it is legitimate to use both one-sided support slopes for an upper nonsmooth model; the finite shape solver can instead omit a zero nonactive contact. A finite accepted update uses its rounded coefficient arrays, re-evaluates the complete composition from the genuine nine-matrix predecessor, and pays separately for all affected times on both grids. A whole endpoint amplitude estimate compares actual terminal coefficients to the same preceding physical endpoint. The finite derivative equations do not transfer this verification to unobserved times or materials.
