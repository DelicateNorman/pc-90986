# Work and verification log

26 December 2026 UTC. We checked the [problem card](https://openrsi.foundation/openrsi-physics/commons/p/PC-090986/), contribution index and issue search. We read Haraux [arXiv:2612.22629](https://arxiv.org/abs/2612.22629), including Remarks 3 and 8, and compared [the supporting proof for issue 8862](https://github.com/DelicateNorman/friction-reflections/blob/a02641b5dc3eea349787aba0b5b673e214b6d3bc/proof.md) with [Soga's extension in issue 9615](https://github.com/gawakkyu0603-bit/physics/blob/5e489a129d1fba9f6b0589d1fbbf248eee7e8cdf/OpenRSI-Physics/physics-commons-pc90986/solution.md). The submission in issue 9615 was visible on GitHub before it appeared in the index we checked. We found no general resolution. The literature search was incomplete.

## Development and cross-checks

We first treated initial arcs with a two-sided Lipschitz bound. The derivative estimate of the two earlier notes localizes to an arc, but the complementary arc has no variation bound. To obtain estimates there we used the limiting displacement. Integrating the transposed characteristic gives a small primitive, and replacing the transpose by the original field costs only the late frictional loss on rectangles. The regular direction then gives convergence in integral on rectangles, followed by a uniform target estimate on each ray. A pursuit bound on full periods upgrades this to uniform convergence of both fields.

The period in the limit needs care. The reflected labels are taken modulo $2L$, but $2U'(z/2)$ has period $4L$. We used shifts by $4L$ for the limit and projected the change points modulo $2L$ for the subgroup argument. A single parabola already requires odd subgroup order one. There is no general evenness constraint.

For a one-sided initial bound we tested how the pursuer follows targets with downward jumps. Two strict increment inequalities around a minimum of the limiting profile remove the initial value from the pursuit formula. The two signs can translate the arc by different amounts. Both translations belong to the group preserving the eventually regular labels, giving the inclusion in (14).

We first excluded the constant-curvature limits using positivity of the Dirichlet wave formula over one transit time. To handle changes of curvature, we used the wave formula centered at a time with increments equal to the cell length. Reflection in each cell boundary pairs the adverse terms in the weighted sum. Two independent readings checked the shift group, sign of the velocity, source multipliers, concavity on late time progressions and positive-measure sets of lags in the last integral. One check used the original Dirichlet formula for a single cell. The proof handles the two neighboring lifts separately even if they project to the same cell.

## Exact finite tests and limits

The script checks 67,392 scalar pursuit cases with four linear segments, jumps and varying starts. All 3,800 satisfying the one-sided bound and both strict increments agree with the final supremum formula. Omitting any of the three hypotheses can break it. These are scalar tests independent of whether a target is realized by a string.

We also integrated 2,046 signed curvature profiles on up to ten cells and computed the projected subgroup both by finite closure and by gcd. Both lower bounds in (3) are attained together in 54 cases. The tests include profiles of odd order and counterexamples to doubling either lower bound.

A further 119,040 rational tests check the signed sums in (16) over all eight neighboring sign triples. Omitting the second point in each cell can produce a negative multiplier. At the isolated lag with radius exactly the cell width, counting closed intervals can also give a negative multiplier at special points. The proof only uses radii strictly less than that width, which suffices for integration.

The trajectory file records selected actions. It is not a full transcript. The tests concern auxiliary formulas, and no uniform time bound or general finite stopping theorem is inferred from them.
