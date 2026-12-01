# Algorithmic Problem Solving

**Mathematical Foundations · Algorithm Design · Correctness · Computational Efficiency**

A technical repository exploring the mathematical foundations of computation, the design and analysis of algorithms, and their implementation as reliable software.

The central objective is to develop algorithms from first principles by identifying mathematical structure, deriving computational strategies, establishing correctness, analyzing resource requirements, and validating implementations.

## Featured Engineering Case Studies

Selected investigations connecting mathematical reasoning with algorithm design and software implementation.

| Case Study | Technical Focus | Correctness Analysis | Implementation |
|---|---|---|---|
| [Container With Most Water](case_studies/container_with_most_water/) | Two pointers, inequalities, candidate elimination | [Proof](case_studies/container_with_most_water/proof.md) | [Python](case_studies/container_with_most_water/solution.py) |
| [Contains Duplicate](case_studies/contains_duplicate/) | Duplicate detection and computational efficiency | [Proof](case_studies/contains_duplicate/proof.md) | [Python](case_studies/contains_duplicate/solution.py) |
| [Insertion Sort](case_studies/insertion_sort/) | Incremental ordering and loop invariants | [Proof](case_studies/insertion_sort/proof.md) | [Python](case_studies/insertion_sort/solution.py) |
| [Selection Sort](case_studies/selection_sort/) | Minimum selection and ordering invariants | [Proof](case_studies/selection_sort/proof.md) | [Python](case_studies/selection_sort/solution.py) |
| [Bubble Sort](case_studies/bubble_sort/) | Adjacent comparisons and iterative ordering | [Proof](case_studies/bubble_sort/proof.md) | [Python](case_studies/bubble_sort/solution.py) |

Explore all [engineering case studies](case_studies/).

## Technical Focus

### Mathematical Reasoning

- Propositional and predicate logic
- Sets, functions and mathematical induction
- Ordering, inequalities and monotonicity
- Loop invariants and correctness arguments
- Asymptotic analysis and mathematical bounds

### Algorithm Design and Analysis

- Problem formulation and computational modeling
- Baseline algorithm derivation
- Bottleneck identification and optimization
- Algorithm design techniques and data structure selection
- Time and space complexity analysis
- Computational trade-offs

### Software Engineering

- Python implementation of algorithms and data structures
- Correctness-oriented software development
- Boundary conditions and edge-case analysis
- Automated testing and regression prevention
- Empirical performance evaluation

These areas represent the repository's technical scope and ongoing development.

## Engineering Methodology

Algorithmic investigations follow a systematic approach:

1. **Problem formulation** — Define inputs, outputs, constraints and expected behavior.
2. **Baseline derivation** — Construct a straightforward solution and analyze its computational cost.
3. **Structural discovery** — Identify mathematical properties, relationships and opportunities to eliminate redundant computation.
4. **Algorithm design** — Derive a solution from the underlying mathematical and computational structure.
5. **Correctness analysis** — Establish why the algorithm satisfies its specification using appropriate mathematical proof techniques.
6. **Complexity analysis** — Evaluate time and space requirements and relevant trade-offs.
7. **Implementation** — Translate the algorithm into clear and maintainable Python code.
8. **Validation** — Evaluate correctness through testing, edge cases and reference implementations where appropriate.
9. **Performance evaluation** — Compare theoretical expectations with empirical measurements where applicable.

See the [problem-solving framework](docs/problem_solving_framework.md) for additional details.

## Repository Structure

| Directory | Description |
|---|---|
| [case_studies/](case_studies/) | Detailed algorithmic investigations, correctness arguments and implementations. |
| [algorithms/](algorithms/) | Fundamental algorithms and algorithm design techniques. |
| [data_structures/](data_structures/) | Implementations and exploration of fundamental data structures. |
| [mathematical_foundations/](mathematical_foundations/) | Mathematical concepts underlying algorithm design and analysis. |
| [practice/](practice/) | Algorithmic exercises organized by technique and data structure. |
| [docs/](docs/) | Problem-solving methodology, proof techniques and complexity analysis. |
| [tests/](tests/) | Centralized automated testing infrastructure. |
| [benchmarks/](benchmarks/) | Empirical performance evaluation infrastructure. |
| [.github/workflows/](.github/workflows/) | Continuous integration infrastructure. |

Additional project files:

- [ROADMAP.md](ROADMAP.md) — Technical development roadmap.
- [pyproject.toml](pyproject.toml) — Python project configuration.
- [LICENSE](LICENSE) — MIT License.

## Mathematical Foundations

Mathematical reasoning provides the foundation for understanding algorithmic behavior, establishing correctness and analyzing computational efficiency.

The [mathematical foundations](mathematical_foundations/) section explores:

- Logic and quantification
- Mathematical proof techniques
- Induction and strong induction
- Well-ordering and invariants
- Sets, functions and bijections
- The pigeonhole principle
- Summations and closed-form expressions
- Asymptotic notation

The emphasis is on connecting mathematical concepts to computational problems rather than studying them in isolation.

## Correctness and Performance

The repository distinguishes between three complementary aspects of algorithmic engineering:

| Aspect | Objective |
|---|---|
| Mathematical correctness | Establish why an algorithm produces the required result. |
| Computational complexity | Analyze how resource requirements grow with input size. |
| Empirical validation | Evaluate implementation behavior through testing and performance measurements. |

Selected case studies contain mathematical correctness arguments and Python implementations. Automated testing, benchmarking and continuous integration infrastructure are being developed progressively.

## Development Status

This repository is under active development.

Case studies, mathematical explanations and implementations are progressively refined to improve mathematical rigor, correctness, readability and computational efficiency.

Practice exercises are exploratory work and may not yet meet the same standards as the featured engineering case studies.

See the [technical roadmap](ROADMAP.md) for the broader development direction.

## Author

**Marcel Ambo Ndowah**

Mathematics graduate with a technical focus on algorithmic problem-solving, software engineering and machine learning engineering.

My interests include mathematical reasoning, computational efficiency, reliable software systems and the mathematical foundations of machine learning.

- [GitHub](https://github.com/marcndo)
- [LinkedIn](https://linkedin.com/in/marcelndowah/)
- [Engineering Portfolio](https://marcndo.github.io/portfolio/index.html)
- Email: ndowahmarcel@gmail.com

## License

This repository is licensed under the [MIT License](LICENSE).