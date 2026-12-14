# Author-side technical review and prior-art audit

This is a self-review, not independent refereeing. The note makes no priority claim. Lean checks cover the two lemmas in `ExchangeCore.lean`, not the full mathematical report.

## Technical review

**Finite tables.** For the forward implication use deletion witnesses and apply the combiner. For the reverse implication, fix all candidate columns for empty observations. Build a target grid realizing each compatible candidate matrix on a fresh input tuple. Complete the remaining transversal colors arbitrarily. A substructure on one vertex of each sort in an observation records exactly the columns for the observation sets it contains. Apply the finite ordered relational Ramsey theorem successively to each such induced type and each applicable output, using the number of actions as the number of colors. In the resulting grid impose every relation that all but at most one candidate satisfy. Every subset of at most k imposed facts is feasible by one of the k+1 candidates. The assumed conflict bound gives a global policy. Restrict it to the canonical target copy and read off the uniform table; all matrix cases occur there.

**Typed completion check.** Vertices in each valid target copy have unique sorts. Drop vertices without unique sorts in an intermediate Ramsey structure. Replace missing or ambiguous colors only on invalid transversals, and remove stray color facts outside the intended signature positions. A valid induced target copy is unaffected, since all its internal tuples already have the prescribed interpretations. Extend a coloring of the surviving copies arbitrarily to discarded copies before invoking the arrow property. A returned valid target retains its original induced types, so the Ramsey conclusion survives repair. Restrict nested copies in reverse construction order to retain earlier homogeneity requirements.

**GMSNP reduction.** Each scenario fact guards its output-color clauses. A homomorphism pulls policies back, so infeasibility is preserved forward. A match of an existential-positive query uses a finite set of scenario facts and preserves infeasibility on those facts. Adding one observed selector to handle empty observations splits a model into independent selector components, so it preserves the optimum conflict bound. The decision theorem used is Theorem 1.2 of GMSNP revision 5, not the conference version.

**Geometry and analysis.** Compactness implies existence of a finite witness; the halfspace example shows why no uniform cardinality follows in infinite affine dimension. The projected-subgradient estimate assumes a bounded closed convex feasible set in a real Hilbert space and globally convex, uniformly Lipschitz losses. It controls the optimal robust value, not the quality of an arbitrary minimizer of a reduced problem. The orthogonal example verifies the rate.

## Prior art

Searches combined the terms *observation/dependency architecture*, *one-tolerant operation*, *finite obstruction*, *recolouring*, and *Ramsey canonization*. The nearest sources checked were:

- [Larose, Loten and Tardif](https://lmcs.episciences.org/1097): ordinary coordinatewise one-tolerant operations and finite duality. This is a direct precedent for the special case with no other readable output columns.
- [Barsukov, Pinsker and Rydval](https://arxiv.org/pdf/2310.01254v5): canonical recolouring and GMSNP first-order rewritability. This is a close methodological precedent and supplies a theorem used in the report.
- [Berwanger, Mathew and van den Bogaard](https://arxiv.org/abs/1506.03883): hierarchy of observations in distributed strategy synthesis for temporal games.
- [Hubička and Nešetřil](https://arxiv.org/abs/1606.07979): finite structural Ramsey theory underlying the canonization step.

No direct statement was located in the sources checked of the full observation-indexed criterion: equivalence to a prescribed bound on minimal conflicts with table inputs exactly the columns indexed by observation-set inclusion. The search establishes the closest located precedents and does not establish priority.
