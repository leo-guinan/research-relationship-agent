# Mathematical Connection Note: Backdoor Depth (`arXiv:2202.08326`) vs. Certified Enumeration Exponent $\lambda = |B|/\log_2 N$

- **Connection ID:** `conn_2202_08326_backdoor_depth_vs_lambda`
- **Source Paper:** Jan Dreier, Sebastian Ordyniak, Stefan Szeider, *SAT Backdoors: Depth Beats Size* (`arXiv:2202.08326`, JCSS 2024), building on Mählmann, Siebertz & Vigny (`arXiv:2102.04707`, MFCS 2021).
- **Corresponding Sections of *The Dynamics of Tractability*:**
  - `sec:related` (Related Work: Classical/Parameterized Complexity and SAT Backdoors)
  - `sec:framework` (Definition 3: Certified Strategy Set; Proposition 1: Backdoor/Treewidth Resolution; Proposition 2: Certified Enumeration Exponent $\lambda = |B|/\log_2 N$; Proposition 4: Designated-Subclass Disjoint-Pair Lower Bound)
  - `sec:ct001a` (Section 7.1: Three-Way Structural Certification and Scalable Invalidation, `HCT-A5`)
- **Primary Relationship Types:** `LIMITATION`, `CONTRAST`, `EXTENSION`, `OPEN_QUESTION`
- **Confidence:** `HIGH` (structural inequality and Proposition 4 counter-construction follow directly from definitions; exact $f(k)$ acquisition-cost constants in the paper's FPT approximation require full-PDF verification).

---

## 1. Formal Comparison: Backdoor Size Exponent $\lambda$ vs. Backdoor Depth $d$

In *The Dynamics of Tractability* (Propositions 1a and 2), a strong $\mathcal{C}$-backdoor $B$ ($\mathcal{C} \in \{\text{Horn-SAT}, \text{2-SAT}\}$) of size $b = |B|$ certifies a remaining-work upper bound of $O(2^b \cdot N) = O(N^{\lambda + 1})$, where the **certified enumeration exponent** is:

$$\lambda_{\text{size}}(x, K) = \frac{|B|}{\log_2 N(x)}.$$

This treats the backdoor as a **flat global set**: every variable in $B$ is branched on in a single $2^{|B|}$-leaf decision tree over the entire formula $F$, ignoring connected-component decomposition after partial assignments.

In contrast, **backdoor depth** $d_{\mathcal{C}}(F)$ (Mählmann et al. 2021; Dreier, Ordyniak & Szeider 2022/2024) evaluates a *component decision tree* where:
- At a **branching node** on variable $v$, the tree branches on $v \in \{0, 1\}$ (incrementing depth by 1).
- At a **decomposition node**, if the residual formula $F[\tau]$ splits into variable-disjoint connected components $F_1, \dots, F_m$, each component is solved **independently** (depth is $\max_i d_{\mathcal{C}}(F_i)$, not $\sum_i$).
- At a **leaf**, the residual component belongs to the tractable base class $\mathcal{C}$ (Horn or Krom/2-SAT).

Hence for a certified backdoor-depth tree of depth $d$:
1. **Strict dominance over size:** $d_{\mathcal{C}}(F) \le |B_{\mathcal{C}}(F)|$ for every CNF $F$, and there exist formula families with $d_{\mathcal{C}}(F) = O(1)$ while $\min |B_{\mathcal{C}}(F)| = \Omega(n)$.
2. **Remaining-work bound (supplied-tree vs. discovery distinction):** Given an *already supplied and verified* component backdoor tree of depth $d$, each clause/variable participates in at most $2^d$ branches down its root-to-leaf path, yielding a remaining-work upper bound of $O(2^d \cdot N)$ (linear in $N$ for fixed $d$, and polynomial $O(N^{\lambda_{\text{depth}} + 1})$ whenever $\lambda_{\text{depth}} := d / \log_2 N \le c$). Crucially, this $O(2^d \cdot N)$ bound applies **only when an appropriate component backdoor tree is supplied**; discovering such a representation incurs a separate, potentially much larger parameter-dependent acquisition cost ($C_{\text{disc}}$), which fits our acquisition-inclusive framework directly.

---

## 2. Does Depth-Based Tractability Provide an Alternative Certified Strategy After Size-Based Target Failure?

**Yes — directly on our own Proposition 4 construction when components decouple.**

Consider **Proposition 4** (*Designated-Subclass Disjoint-Pair Lower Bound*, `sec:framework`) and its empirical realization in `CT-001` Family G and `CT-001A` Block 1 (`HCT-A5`):
- We inject $r$ clauses each containing a pairwise vertex-disjoint positive literal pair $\{u_i, v_i\}$.
- By Proposition 4, every strong Horn-backdoor $B$ must hit each pair, forcing $|B_{\text{Horn}}| \ge r$.
- Setting $r = \lceil c(\log_2 N)^{1.5}\rceil$ (superlogarithmic) or $r = \lfloor \alpha n\rfloor$ (linear) forces $\lambda_{\text{size}} = |B_{\text{Horn}}|/\log_2 N \to \infty$, breaking any fixed target $\lambda_{\text{target}} = 1.0$.

Now evaluate the **same** disjoint-pair mechanism under **backdoor depth**:
- **Case A (Disconnected pairs):** If the $r$ non-Horn clauses $\{u_i \lor v_i \lor \dots\}$ are variable-disjoint from one another and from the rest of the formula, they form $r$ independent connected components. Branching on $u_i$ in each component independently yields a **Horn-backdoor depth of $d_{\text{Horn}} = 1$**, giving $O(2^1 \cdot N) = O(N)$ remaining work despite $|B_{\text{Horn}}| \ge r = \Omega(n)$!
- **Case B (Coupled through a small core $B_0$):** Even if the $r$ disjoint pairs share variables with a small core backdoor $B_0$ (e.g., $|B_0| = 3$ in Family G), branching on $B_0$ at depths $1..|B_0|$ decouples the remaining $r$ components, yielding **backdoor depth $d_{\text{Horn}} \le |B_0| + 1 = 4$** while $|B_{\text{Horn}}| \ge r$ grows linearly in $n$.
- **Case C (Densely coupled / expander invalidation):** Only when the $r$ disjoint pairs are embedded in a formula whose incidence graph has **no small separator** (e.g., high treewidth / expander coupling across pairs) does backdoor depth also grow large.

**Operational conclusion:** In Definition 3 (Certified Strategy Set $A(K, x) \subseteq \mathcal{U}$), whether a size-based target failure leaves "no alternative certified strategy" depends critically on whether $\mathcal{U}$ includes component-decomposing backdoor depth. Against our implemented strategy set $\mathcal{U}_{\text{impl}} = \{\text{strong Horn/2-SAT size backdoor}, \text{primal treewidth DP}\}$, `CT-001A`'s `HCT-A5` statement is empirically accurate; against the broader parameterized SAT literature, **backdoor depth provides an exact certified alternative strategy** whenever size-based invalidation lacks dense global coupling.

---

## 3. Does *The Dynamics of Tractability* Adequately Account for This Distinction?

**No — this is a concrete, constructive gap in Related Work and scope qualification:**
1. `sec:related` cites Williams et al. (2003) and Gaspers & Szeider (2012) for strong/weak backdoor *size*, but omits Mählmann, Siebertz & Vigny (2021) and Dreier, Ordyniak & Szeider (2022/2024) on **backdoor depth**.
2. Proposition 4 (`sec:framework`) accurately notes that the disjoint-pair lower bound applies *solely* to strong Horn-backdoors and implies no lower bound for 2-SAT backdoors, treewidth, or unrestricted SAT — **it should also explicitly note that it establishes no lower bound for Horn backdoor depth** (where $r$ disconnected pairs have depth 1).
3. `sec:ct001a` (`HCT-A5`) states that superlogarithmic/linear disjoint-pair regimes exceed $\lambda_{\text{target}} = 1.0$ "with no alternative certified strategy" — this should be explicitly qualified as "no alternative certified strategy *within our tested two-mechanism strategy set* $\mathcal{U}_{\text{impl}}$."

---

## 4. Acquisition-Inclusive Contrast & Open Research Question (`OPEN_QUESTION`)

While backdoor depth strictly dominates backdoor size in **remaining-work certification** ($d \le |B|$), *The Dynamics of Tractability* raises the complementary **acquisition-inclusive** question (Definition 10, Proposition 3, `CT-001A` `HCT-A1` & `HCT-A4`):
- Computing/approximating backdoor depth via separator obstructions (`arXiv:2202.08326`) has substantially higher FPT discovery constants $f(d)$ than bounded-FPT flat backdoor search.
- Since even simple Python flat-backdoor probing already incurred `594.48 ms` of warmup cost and lost to native in-process IPASIR `CaDiCaL 3.1.0` (`1.01 ms` at $Q=16$), an open empirical-theoretical question is: **on what query horizons $Q$ and structural regimes does the strictly stronger certification power of backdoor depth overcome its higher acquisition cost $C_{\text{disc}}$ relative to flat backdoors and native incremental CDCL?**

---

## 5. Remaining Uncertainties

- Exact dependence $f(k)$ in the FPT approximation algorithm of `arXiv:2202.08326` (full PDF not directly inspected in this session).
- Whether `CT-001A` Block 1's actual generated superlogarithmic/linear Family G formulas have small separators (low backdoor depth) or dense coupling (high backdoor depth) — inspectable locally without modifying frozen artifacts.
