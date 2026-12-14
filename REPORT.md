# Witness Composition and Conflict Certificates under Restricted Observations

*Research note with an author-side technical review and partial Lean verification.*

## Abstract

We study the effect of restricting the observations on which witnesses may depend. In a finite relational model, the central question is whether every infeasible instance contains a uniformly bounded minimal conflict. We give a finite operation-table criterion for a prescribed bound and reduce the existence of a bound to first-order rewritability of a guarded monotone strict NP sentence. In a separate geometric model, we identify the exact conflict bound for affine halfspaces on compact convex sets and derive a dimension-independent approximate certificate for convex Lipschitz losses on Hilbert spaces.

## Finite relational model

Output $j$ takes values in a nonempty finite set $A_j$ and observes the input coordinates in $D_j$. A scenario specifies an input tuple and a relation $R$ from a fixed finite language $\Gamma$. A policy satisfies the scenario if its joint output belongs to $R$. The same observed tuple must produce the same output. A minimal conflict is an infeasible set of scenarios that becomes feasible after deletion of any one scenario.

For a positive integer $k$, put $n=k+1$ and $L_j=\{i:D_i\subseteq D_j\}$. Consider tables $F_j:\prod_{i\in L_j}A_i^n\to A_j$. Their required property is that, whenever at least $n-1$ rows of a candidate matrix belong to $R$, the joint output of the tables belongs to $R$. These tables exist exactly when every minimal conflict has at most $k$ scenarios.

The forward implication follows by applying the tables to deletion witnesses from a hypothetical larger conflict. The reverse implication uses a finite ordered relational Ramsey construction. Color each observation tuple by the vector of candidate outputs. An induced observation type at output (j) records exactly the colors from observation sets contained in (D_j). A finite canonization argument then gives an output rule depending only on that type. [REVIEW.md](REVIEW.md) gives the construction and checks the handling of empty observations and the completion of colors.

The existence of some finite bound has a separate decision procedure. Encode strategies by existential color predicates on observation tuples and guard every scenario clause by its input fact. The resulting sentence is in GMSNP. Infeasibility is preserved by homomorphisms, since a target policy can be pulled back along a homomorphism. A bound yields a finite union of conjunctive queries for infeasibility. Conversely, first-order definability and finite homomorphism preservation yield such a union, and each query match uses only finitely many scenario facts. This makes boundedness equivalent to first-order rewritability. When the answer is positive, increasing the proposed bound and checking the finite tables recovers the least positive bound. Universal feasibility gives bound zero. [Barsukov, Pinsker and Rydval, Theorem 1.2, revision 5](https://arxiv.org/pdf/2310.01254v5) · [Rossman, finite homomorphism preservation](https://www.math.toronto.edu/rossman/hpt-jacm.pdf)

For nested observation sets, successive plurality selection gives a uniform bound of \(\prod_j |A_j|\). A language containing the complements of individual output tuples attains the bound. Two incomparable observation sets can support arbitrarily long inconsistent parity cycles for a fixed Boolean language. These examples describe opposite outcomes as the language varies; incomparability alone is insufficient to infer unboundedness for a prescribed language. The independent-observation special case connects with tolerant powers and finite duality. [Larose, Loten and Tardif](https://lmcs.episciences.org/1097)

## Infinite-dimensional certificates

With compact action spaces, closed finite-coordinate scenario constraints define closed subsets of the compact product of policy coordinates. The finite intersection property then gives finite certificates of infeasibility, with no uniform size guarantee from compactness alone.

For continuous affine halfspaces restricted to a compact convex set (K) in a Hausdorff locally convex space, the optimal uniform certificate size is (d+1) when the affine dimension is (d<\infty). It is unbounded in infinite affine dimension. The finite upper bound is Helly's theorem. For the lower bound, project (n+1) affinely independent points onto a full-dimensional simplex in \(\mathbb R^n\). In a small ball in the projection, the conditions (t_i\ge 0) and \(\sum_i t_i\le-\varepsilon\) form a minimally infeasible system of (n+1) conditions. The deletion witnesses in that ball lift to (K). [Helly-type theorems and generalized linear programming](https://www.cs.ucdavis.edu/~amenta/pubs/helly.pdf)

For approximate certificates, let $K$ be a nonempty bounded closed convex subset of a real Hilbert space with diameter $D$. Let the losses be convex and $G$-Lipschitz on the ambient space. Write $V=\inf_{y\in K}\sup_x\ell_x(y)$ and let $V_k$ be the supremum of this value over nonempty subfamilies with at most $k$ scenarios. If $V$ is finite, then

$$
0\le V-V_k\le DG/\sqrt{k}.
$$

Choose a nearly worst scenario at each projected subgradient iterate. The projected online gradient bound compares the selected losses against every fixed feasible point. The maximum over the selected scenarios dominates their average, giving the displayed certificate. On the unit ball with losses given by (m=4k) orthogonal coordinate functionals, the gap is exactly (1/(2\sqrt{k})), proving order optimality. This controls the optimal worst-case value. A minimizer of the reduced problem may still perform poorly on scenarios outside the certificate. [Projected online gradient descent and its regret bound](https://www.cs.cmu.edu/~mgormley/courses/10425/slides/lecture23-online.pdf)

## Verification and attribution status

- **Machine checked:** [ExchangeCore.lean](ExchangeCore.lean) formalizes the deletion-witness implication and the two-agreeing-witness lemma used in aggregation. These declarations were checked with Lean 4.36.0 and audited for axioms. The Ramsey necessity proof, GMSNP decision reduction and Hilbert estimates are mathematical arguments outside the Lean artifact.
- **Literature checked:** finite duality, tolerant powers, structural Ramsey canonization, GMSNP rewritability, Helly theory and projected online gradient descent are antecedents. The observation-specific table criterion and its reduction have no priority claim in this report.
- **Author-side technical review:** See [REVIEW.md](REVIEW.md) for the proof audit, expanded finite-table argument and scoped literature findings.

This note has not received independent peer review and makes no priority claim. Its Lean artifact covers two lemmas.
