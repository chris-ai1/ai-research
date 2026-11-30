# Preliminary results on Tree Evaluation

These six AI-assisted research notes are preliminary and unrefereed. Tree Evaluation asks for the root label of a complete binary tree of height $h$. Each leaf has an $\ell$-bit label, and each internal node has an explicit table mapping its two child labels to one output label.

The unrestricted result is a simultaneous time–space tradeoff. For $L=\log_2(\ell+2)$ and block height $1\le b\le\min(h,\lceil L\rceil)$, the algorithm uses $O(h+2^b\ell+(h/b)L)$ ordinary space and runs in time $2^{O(h+b\ell+(h/b)L)}$. Evaluating the block internally avoids enumerating all joint boundary assignments. Improving the unrestricted worst-case ordinary-space bound, or proving deterministic logspace for all tables, remains open. [Stoeckl–Goldreich bound](https://www.wisdom.weizmann.ac.il/~/oded/COL3/tree-eval-take2.pdf)

| Note | Scope | Files |
| --- | --- | --- |
| Time–space tradeoff for arbitrary tables | Exact evaluation of a block’s polynomial extension and the cost of recursive calls. | [PDF](generic_block_tradeoff.pdf) · [TeX](generic_block_tradeoff.tex) |
| Peak space in block simulations | Lower bounds for irregular exhaustive blocking, a single additive sketch, and interpolation with one shared parameter, under their respective model assumptions. | [PDF](peak_space_blocking.pdf) · [TeX](peak_space_blocking.tex) |
| Precision through packed gates | A sharp precision bound for the canonical polynomial and a residue-preserving alternative. Reversible preparation still requires storage. | [PDF](packed_precision.pdf) · [TeX](packed_precision.tex) |
| Structural algorithms | Logspace algorithms for compatible bit orders, reductions using affine residuals, and algebraic forms that can express unrestricted Tree Evaluation. | [PDF](structural_algorithms.pdf) · [TeX](structural_algorithms.tex) |
| Reversible queries to a hidden label | Workspace bounds for two queries and constructions using additional queries. | [PDF](dirty_queries.pdf) · [TeX](dirty_queries.tex) |
| Bias of a reversible table lookup | The clean-selector/dirty-register tradeoff for masked lookup and a shared-mask construction for XOR batches. | [PDF](masked_lookup_bias.pdf) · [TeX](masked_lookup_bias.tex) |
