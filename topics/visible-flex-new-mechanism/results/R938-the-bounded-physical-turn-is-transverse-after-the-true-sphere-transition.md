# The new bounded physical turn is transverse on the complete smoothed cap

Use the [slow entrance, true cone, bounded negative turn and real spherical pole](R938-a-thick-slow-entrance-and-bounded-negative-turn-with-an-exact-regular-waist-mode.md), including its two actual transition strips of meridional length \(\epsilon=10^{-6}\). Let \(\ell\) be the length of its constant negative-curvature turn. Its exact first Robin zero is simple before the prezero cutoff in that construction. In particular the new thick initial cap can undergo arbitrarily many independent small changes of material inside its positive entrance while its full physical twofold waist mode stays regular at both genuine poles, its initial reach remains at least \(1/4\) and \(D<2.38\). This controls the first equation, without making an assumption on any cubic or fifth derivative.

## An explicit derivative bound through the terminal transition

Use \(a>0,\ m=a_x/(2a)\), \(s=\sin\beta,\ c=\cos\beta,\ R=p/s\). Before the first main-turn cutoff for which \(m+R=-.04\), the earlier proof gives \(-1.30\le m\le1.23\); through the corresponding short exit \(|m|<1.4\). Throughout, use the bounding box
\[
 .219<p<.351,\quad .279<s<.801,\quad c>.599 .
\]
The main turn has \(\beta_t=4\), giving its endpoint vector as the duration varies,
\[
 v_\ell=(-c,4,-8p/s^2-2m^2s/p^2),\qquad \|v_\ell\|_\infty<104 .
\]
Thus, **before** the exit, \(H=m+p/s\) satisfies
\[
 {dH\over d\ell}=-8p/s^2-2m^2s/p^2-c/s-4pc/s^2
 \le-8(.219)/(.801)^2-.599/.801-4(.219)(.599)/(.801)^2<-4.29.
\]

The true exit is the flow on \((p,\beta,m)\) for time \(\epsilon\) of
\[
 p_t=-c,\quad \beta_t=L=4(1-S)-S\,s/p,\qquad
 m_t=-2Lp/s^2-2m^2s/p^2 ,
\]
where \(S=S(t/\epsilon)\) is the same fixed clipped step and \(0\le S\le1\). On the bounding box \(|L|\le4,\ |L_p|<17,\ |L_\beta|<4.57\). The absolute coordinate derivatives of the last component satisfy
\[
\begin{split}
 |\partial_p m_t|&\le2(17)(.351)/.279^2+8/.279^2+
                          4(1.4)^2(.801)/.219^3<860,\\
 |\partial_\beta m_t|&\le2(4.57)(.351)/.279^2+
                   16(.351)/.279^3+2(1.4)^2/.219^2<385,\\
 |\partial_m m_t|&\le4(1.4)(.801)/.219^2<95 .
\end{split}
\]
The absolute row-sum norm of the entire state Jacobian is less than 1400, independently of the large time derivative of the specified cutoff \(S(t/\epsilon)\); only state derivatives enter here. The variational integral equation therefore gives
\(\|D\Phi_\epsilon-I\|_\infty\le e^{1400\epsilon}-1<.001403\). In particular \(\|(D\Phi_\epsilon-I)v_\ell\|_\infty<.146\).

At the exit \(\|\nabla H\|_1=1+1/s+p|c|/s^2<9.1\). Over that strip \(|\Delta p|\le\epsilon,\ |\Delta\beta|\le4\epsilon\); the two nonconstant entries \(1/s,-pc/s^2\) of \(\nabla H\) change in total absolute value by at most
\[
 \epsilon\left[4/.279^2+1/.279^2+
               4(.351)(1/.279+2/.279^3)\right]<201\epsilon .
\]
Consequently
\[
 |D(H\circ\Phi_\epsilon)v_\ell-DH\,v_\ell|
  <9.1(.146)+201\epsilon(104)<1.36 .
\]
The actual end value of \(m+R\), taken *after* the terminal transition that matches the real sphere, therefore decreases at rate greater than \(2.9\) in \(\ell\). Since the earlier proof gave opposite signs, the zero is unique on that bracket. At it the unnormalized \(a'+2Ra=2aH\) has derivative \(2a\,\partial_\ell H\ne0\). All statements here concern the full changing inlet for the exit flow, including its induced changes of radius, normal angle and homogeneous field.

## Changing the physical metric with one true first mode kept exactly

For a direct family of changes, choose any finite number of independent smooth functions \(f_i\) with disjoint compact supports in, for example, \((.15,.50)\) of the positive entrance, each with zero integral. Replace \(n_0(t)\) by \(n_0(t)+\sum_i u_i f_i(t)\), with small real amplitudes. The meridian still solves \(p_t=-\cos\beta,\ z_t=\sin\beta,\ \beta_t=-n_0\). The integrals keep the final entrance angle exactly \(\beta_0\). On the supports the old inequalities \(0<n_0<4,\ n_0<9t^2\) are strict, with positive uniform margins on the selected compact supports. They persist for all small amplitudes, so the same full set of positive angular tests continues to pass on the entire entrance. Beyond it, use the same physical cone endpoint \(p=.35\), the two fixed transitions and the constant negative curvature \(-4\). All these sections and the endpoint equation depend smoothly on the amplitudes and \(\ell\), by their time-dependent meridian and linear-mode differential equations; the piecewise entrance breakpoints are fixed.

At the stated transverse zero the implicit function theorem gives a unique duration \(\ell(u)\) near its old value keeping the complete first Robin equation exactly zero. The strict bounds \(D<2.38\) and \(l_0<4\) on all these pieces persist for sufficiently small changes by uniform continuous dependence on their fixed parameter intervals. On the positive bend \(n_0\le4\) still holds explicitly; the unchanged negative rate remains exactly \(-4\). On the exit the meridional curvature remains between \(-4\) and the strictly bounded \(l_0\). Thus every modified reference again has the full normal tube of radius \(1/4\), and the unchanged belt retains the same conditional macroscopic chord bound. These modifications actually change the fixed metric on the labelled material: on the entrance the known function \(p(t)\) determines \(\beta\) by \(p_t=-\cos\beta\) in this branch, and then determines the physical \(n_0=-\beta_t\). Distinct nonzero combinations with disjoint supports therefore give distinct entrance metrics. After selecting one such input it must be kept fixed throughout any proposed finite flex.

This provides genuine material directions on which the two higher resonant outputs can be evaluated. The nonzero first-Robin duration derivative does not determine the rank or size of those two new responses.
