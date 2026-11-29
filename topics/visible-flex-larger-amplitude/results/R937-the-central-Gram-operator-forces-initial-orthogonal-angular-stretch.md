# R937. The angular stretch forced by the measured central Gram operator

The largest published central-section relative Gram error among stages 00–10 of Run112 is \(5.85562368240436\), on the inner connector of stage 08. In the exact arclength model a central operator of this size forces the current length of the **initial orthogonalized angular unit vector** above \(2.419\). This identifies a component that any successful correction of that candidate must change. It does not determine which coefficients can produce the change.

## The two material directions

Fix a regular point in the open central connector. Let \(u=F_x,\ p=F_q\), with subscript \(0\) denoting the same material point of the candidate's own initial field. Set \(s=|u|,\ s_0=|u_0|,\ f=(u_0/s_0)\cdot p_0,\ w=|p_0-fu_0/s_0|>0\). In the initial metric use the orthonormal material vectors
\[
  X=\partial_x/s_0,\qquad Y=(\partial_q-fX)/w .
\]
Write \(a=(u/s)\cdot p,\ v=|p-au/s|,\ r=s/s_0,\ c=(a-rf)/w\). The current Gram matrix in this basis is \(I+E\), where
\[
 E=\begin{pmatrix}e&m\\m&n\end{pmatrix},\qquad
 e=r^2-1,\quad m=rc,\quad n=c^2+(v/w)^2-1 .
\]
These are exactly the entries in the source function \(\texttt{row_comparison}\). The reported operator norm is \((|e+n|+\operatorname{hypot}(e-n,2m))/2\).

In the exact continuous Run112 central field, the speed on every straight dwell is one. On a turn the Cartesian primitive advances by \(T\,d\ell\), with \(|T|=1\) and the same strictly increasing arclength \(\ell\) used for its inverse. At each join the two tangents agree. In the chart of either lip \(x\) reparametrizes \(\ell\) by the same fixed clock in the current and initial field, possibly in reverse. Hence \(r=1\) and \(e=0\) on this physical section. A change in the current mixed angle or in the length of \(F_q\) can still change the other entries.

## Pointwise conclusions

Suppose \(I+E\) is positive definite and \(\lambda=\|E\|_{\rm op}>1\). Its negative eigenvalue, if present, is strictly greater than \(-1\); hence \(\lambda\) is the larger signed eigenvalue. Write \(\mu\) for the smaller one. The Rayleigh bound gives \(\mu\le e\le\lambda\). The trace and the characteristic identity at \(e\) give
\[
 n=\lambda+\mu-e>\lambda-1-e,\qquad
 m^2=(\lambda-e)(e-\mu)\le(\lambda-e)(1+e).
\]
The latter bound is strict when \(\lambda>e\). In particular, for the actual arclength model,
\[
 n>\lambda-1,\qquad |m|<\sqrt{\lambda},\qquad
 |dF(Y)|=\sqrt{1+n}>\sqrt{\lambda}.
\]
A unit eigenvector at \(\lambda\) makes an acute angle of less than \(\arctan(1/\sqrt{\lambda})\) with the line spanned by \(Y\), since its \(X\)-to-\(Y\) component ratio is \(m/\lambda\). If another field \(G\) satisfies the relative metric tolerance \(\varepsilon\) for the same initial metric at this point, then for any orthogonal world frame \(O\),
\[
 |dF(Y)-O\,dG(Y)|\ \ge |dF(Y)|-|dG(Y)|
 >\sqrt{\lambda}-\sqrt{1+\varepsilon}.
\]
At a perturbed radial ratio, replace \(\lambda\) in the last square-root lower bound by \(\lambda-e\). All statements use the same real material vector at both times. In coordinates one instead has \((g_{qq}-g^0_{qq})/w^2=n+2(f/w)m+(f/w)^2e\). The result supplies no sign for the raw \(g_{qq}-g^0_{qq}\) without \(f/w\).

## Which observations support the diagnosis

The public 09:23:03 UTC receipt for 2026-11-29 describes attempt 1 of Actions run 46245274968, job 141290903397, child PID 2755, source commit \(\texttt{264769deeb537a5c2f77418d6025caf72567c2d7}\). Its subsection \(\texttt{current_five_sections_cauchy_development_and_positive_packet}\) has columns \(\texttt{five_section_actual_Gram_by_lip}[0,2]\) and \([1,2]\) for the outer and inner open physical central connectors. The source mask places these points strictly between the two matching shoulders with its \(10^{-12}\) endpoint tolerance. The following values are the necessary representative observations. The final column is the independently published whole-field peak phase, not a reconstructed material address.

|Stage and family|Outer central operator|Inner central operator|Phase of whole-field maximum|
|---|---:|---:|---:|
|00 short-gc|3.052976796522294|5.346768089935411|0.875|
|08 long-gc|3.1525203399103643|5.85562368240436|0.875|
|09 short-gc|2.952876041414494|4.798467252250206|0.9375|
|10 middle-gc|3.0371640410958407|5.208113471712414|0.875|

Across all eleven published stages the inner central maximum exceeds the outer one. At stage 08 the whole-field finite maximum is \(5.855623682404358\) at phase \(0.875\), within rounding distance of the reported inner central value. The reported minimum relative area across its sampled field is \(0.7336423607114252\). The receipt does not preserve \(x,q,f/w\), the sign of \(m\), or a validated numerical error enclosure at the maximizing address.

To separate the diagnostic margin from IEEE accuracy, if a true pointwise norm differs from the displayed stage-08 central value by at most \(\eta\), and its true \(|e|\le\eta_r\), then \(n>4.85562368240436-\eta-\eta_r\) and \(|dF(Y)|>\sqrt{5.85562368240436-\eta-\eta_r}\). For example, a combined allowance below \(0.001\) still gives \(n>4.8546,\ |dF(Y)|>2.419\), and a necessary derivative change above \(1.418\) at \(\varepsilon=10^{-6}\). These allowances are explicit conditional margins. The receipt gives finite evaluations, not an interval proof for a particular unseen maximizing point. The result diagnoses published candidates and supplies neither a lower bound for all possible fits nor a global reach estimate.

[Original public receipt](../notes/run112-prescribed-exit-shoulders-46245274968-1.json). Snapshot 98852 bytes, SHA-256 \(\texttt{792a845a20e25b55950379be78e5729bb2aa92b74f1150cdadc5755685b4d00f}\), Git blob \(\texttt{708658fec49bc7535f8997b31ad77970ed764e6a}\). [Actual metric evaluation](../scripts/resume_20261129/consistent_prefix_true_section_metrics.py), Git \(\texttt{6a04a27bdcb29a171d236ded341d8367245a9eeb}\). [Prescribed central primitive](../scripts/resume_20261129/prescribed_exit_dwell_position.py), Git \(\texttt{f3c251adbed75de647fe54f175ee6f3cc34f5ff8}\). [Arclength inverse and Cartesian read](../scripts/resume_20261129/continuous_dwell_cartesian_position.py), Git \(\texttt{78aed94abab6d5eccc81a41efa9a17c3dbad88c6}\).
