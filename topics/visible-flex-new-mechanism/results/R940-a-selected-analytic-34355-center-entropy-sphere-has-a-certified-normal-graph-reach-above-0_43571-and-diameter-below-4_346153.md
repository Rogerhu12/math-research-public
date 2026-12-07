# A selected analytic 34,355-center initial sphere with reach greater than 0.43571

The fixed initial material surface in this construction is an actual real-analytic zero-set component. Its reach exceeds \(0.43571\), its diameter is less than \(4.346153\), and its first fundamental form and shape operator follow by differentiating one specified world function.

## Source and definition

Take every signed integer center in \(A\) in `true-new-physical-source-integers.npz`, divided by the supplied \(Q=6553600\). The source artifact is [16057607650](https://github.com/Rogerhu12/math-research-public/actions/runs/47814395485/artifacts/16057607650), with SHA-256 `04ebdc1f6aa7192fcf756aeb26b082ec2cedff96b88c7e3a4b9b282bad52f5c4`. Fix \(R=U=1/2\), \(c=1/2\), \(\epsilon=2^{-27}\). For a probability vector on those 34,355 sites write \(m=\sum_i\mu_i a_i\) and \(V=\sum_i\mu_i|a_i-m|^2\). Set
\[
 F(x)=\min_\mu (|x-m|^2+cV-R^2)/(2R),\qquad
 H(x)=\min_\mu (|x-m|^2+cV-R^2+\epsilon\sum_i\mu_i\log\mu_i)/(2R).
\]
The convention at zero weight is \(0\log0=0\). The proofs for the finite endpoint of the original paired homotopy give a compact regular sphere \(S=F^{-1}(0)\), diameter below \(4.346151\), reach at least \(2857370/6553600\), and \(R|\nabla F|\ge2857370/6553600\) on it. The paired proof includes this exact integer finite endpoint and separately the source with a continuous hard disk. Only the finite endpoint enters the present definition. [Source freezing](../scripts/r940_freeze_the_changed_Enneper_sources_and_enclose_the_entire_hard_contact_the_topology_and_the_initial_diameter.py) · [paired proof](../scripts/r940_certify_both_complete_source_fields_and_their_entire_zero_level_homotopy_on_the_new_34355_center_Enneper_initial_sphere.cpp).

Let \(n=\nabla F/|\nabla F|\) on \(S\). For each \(p\in S\), select the unique solution \(s(p)\in[0,10^{-6}]\) of \(H(p+s n(p))=0\). The chosen material manifold is \(S_\epsilon=\{p+s(p)n(p):p\in S\}\) with its induced analytic metric. Its actual coordinates may equivalently be evaluated by local charts of \(H=0\) in this tube.

## Existence and bounds

The entropy inequality gives \(0\le F-H\le\delta=\epsilon\log(34355)<11\epsilon\). Both fields have their Hessians in \([-2I,2I]\), interpreted almost everywhere for the sharp field. For the smooth field the minimizing weights are all positive and unique. The stationary dual mean equation has an everywhere invertible Hessian, so the analytic implicit function theorem gives analyticity. With \(C\) the Gibbs covariance, the mean derivative is \((2C/\epsilon)(I+2(1-c)C/\epsilon)^{-1}\) and \(D^2H=(I-Dm)/R\). The sharp version follows from firm nonexpansiveness of the quadratic proximal map, or the same bounds under the limit of smooth entropy fields.

The function \(F-H\) has gradient Lipschitz constant at most four. Ascend and descend by \(\nabla(F-H)/4\) at the same point using the two quadratic Taylor bounds. The difference in the resulting function values is at least \(|\nabla(F-H)|^2/4\), and at most \(\delta\). Consequently \(|\nabla H-\nabla F|\le\sqrt{4\delta}<0.000573\).

Put \(b=10^{-6}\). On the segment \(p+sn\) with \(0\le s\le b\), \(\nabla H\cdot n>0.872-2b-0.000573=0.871425\). At its endpoints \(H(p)\le0\) and \(H(p+bn)\ge0.872b-b^2-\delta>0\). This gives exactly one root on each segment. The lower derivative bound holds on the negative side too. Normal coordinates exist in the entire collar by the proved reach of \(S\). The root depends continuously on \(p\), all nearby zeros in that collar are on this graph, and the graph is compact and connected. It is therefore one connected regular component of the analytic level. This also identifies its topology as a sphere. Other possible far components play no role in the selected definition.

For \(x,y\in S_\epsilon\) the two-sided Taylor inequality for \(H\) yields \(|\nabla H(x)\cdot(y-x)|\le|y-x|^2\). Since \(|\nabla H|>0.871425\) on the selected component, the two-point reach criterion gives \(\operatorname{reach}(S_\epsilon)>0.435712\). Each point moves at most \(b\) from the original sphere, yielding \(D_0<4.346151+2b=4.346153\). The required initial tube therefore has more than \(0.001096\) of absolute radius margin.

The exact material metric is the Euclidean inner product restricted to the tangent planes of this single fixed component. For an orthonormal basis \(e_1,e_2\) perpendicular to \(\nabla H\), local geodesic coordinates have first derivatives \(e_i\) and second derivatives \(-nD^2H[e_i,e_j]/|\nabla H|\). This supplies a true second-order whole-surface interface. The old exact Enneper clock may guide a numerical motion. The material fields on this new reference are free to move everywhere. The estimates above concern the initial time. A nonconstant motion still has to meet the fixed-metric, thickness and visible-deformation requirements.
