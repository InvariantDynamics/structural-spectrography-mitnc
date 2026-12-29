# Mathematical Formalism for Structural Spectrography

## 1. System Boundary

Let a system be represented over a time interval \(T = \{t_0, t_1, \dots, t_n\}\). At each time \(t\), the system has observable components and latent components.

We define:

\[
S_t = (X_t, Z_t)
\]

where:

- \(X_t\) is the observed or instrumented state;
- \(Z_t\) is latent state such as stress, instability, hidden coordination quality, or future interruption risk.

Structural Spectrography does not assume \(Z_t\) is directly observed. It attempts to construct representations \(R_t\) from \(X_t\) that are informative about \(Z_t\) or future outcomes \(Y_{t+h}\).

## 2. Typed Temporal Graph Representation

A common DKM-style representation is a typed temporal graph:

\[
G_t = (V_t, E_t, \tau_V, \tau_E, A^V_t, A^E_t, C_t)
\]

where:

- \(V_t\) is the set of entities at time \(t\);
- \(E_t \subseteq V_t \times V_t\) is the set of observed relations or interactions;
- \(\tau_V: V_t \to \mathcal{T}_V\) assigns node types;
- \(\tau_E: E_t \to \mathcal{T}_E\) assigns edge types;
- \(A^V_t\) contains node attributes;
- \(A^E_t\) contains edge attributes;
- \(C_t\) contains context: source, domain, observer frame, confidence, missingness, and provenance.

This representation explicitly separates source, domain, surface, and observer frame.

## 3. Structural Field

A structural field is a function over system structure and time.

For scalar structural features:

\[
f_k(t) \in \mathbb{R}
\]

where \(k\) indexes a typed feature such as identity pressure, privilege gradient, topology entropy, resource contention, coordination density, or observer confidence.

For graph signals:

\[
x_t: V_t \to \mathbb{R}^d
\]

assigns a vector to each node. Edge fields can be defined similarly:

\[
e_t: E_t \to \mathbb{R}^p
\]

The v0.1 artifact contract uses fixed-cadence scalar or vector feature sequences as the minimal substrate.

## 4. Observer Map

An observer frame is represented as a map:

\[
\mathcal{O}_\phi: S_t \to X_t
\]

or, more practically:

\[
\mathcal{O}_\phi: \text{raw events}_{0:t} \to R_t
\]

where \(\phi\) contains instrumentation choices, projection rules, aggregation windows, sampling cadence, access permissions, feature definitions, and normalization.

No structural spectrogram is frame-neutral. A valid transform output is indexed by \(\phi\).

## 5. Fixed-Cadence Feature Sequence

For a feature \(f\), v0.1 represents the input sequence as:

\[
\mathbf{x} = (x_0, x_1, \dots, x_{N-1}), \quad x_i \in \mathbb{R}^d
\]

with fixed cadence:

\[
\Delta t = t_{i+1} - t_i
\]

Missingness is represented by a mask:

\[
m_i \in \{0,1\}^d
\]

where \(m_{ij}=0\) means missing, not zero.

The observed value is therefore not simply \(x_{ij}\). It is the pair \((x_{ij}, m_{ij})\). Any transform that ignores \(m\) risks fabricating signal.

## 6. Short-Time Fourier Transform for v0.1

For a scalar sequence \(x[n]\), a short-time Fourier transform is:

\[
X(\ell, \omega) = \sum_{n=0}^{W-1} x[n + \ell H] w[n] e^{-i\omega n}
\]

where:

- \(W\) is window size;
- \(H\) is hop size;
- \(w[n]\) is a window function;
- \(\ell\) indexes frames;
- \(\omega\) indexes angular frequency.

The power spectrogram is:

\[
P(\ell, \omega) = |X(\ell, \omega)|^2
\]

For product artifacts, the transform must record cadence, window, hop, normalization, mean removal, feature schema, and transform version.

## 7. Spectral Feature Extraction

Given nonnegative power values \(P_{\ell k}\), define total energy:

\[
E = \sum_{\ell,k} P_{\ell k}
\]

Given frequency bins \(\nu_k\), the spectral centroid is:

\[
\mu_\nu = \frac{\sum_{\ell,k} \nu_k P_{\ell k}}{\sum_{\ell,k} P_{\ell k}}
\]

when \(E > 0\). Spectral spread is:

\[
\sigma_\nu = \sqrt{\frac{\sum_{\ell,k} (\nu_k - \mu_\nu)^2 P_{\ell k}}{\sum_{\ell,k} P_{\ell k}}}
\]

Spectral entropy uses normalized power:

\[
p_{\ell k} = \frac{P_{\ell k}}{E}
\]

and:

\[
H(P) = -\sum_{\ell,k} p_{\ell k}\log p_{\ell k}
\]

with the convention \(0\log 0 = 0\).

These features are descriptive summaries. They are not proof of mechanism.

## 8. Graph Spectral Extension

For a graph \(G_t\) with weighted adjacency \(A_t\) and degree matrix \(D_t\), the combinatorial Laplacian is:

\[
L_t = D_t - A_t
\]

For a graph signal \(x_t \in \mathbb{R}^{|V|}\), graph Fourier coefficients use eigenvectors \(U_t\) of \(L_t\):

\[
\hat{x}_t = U_t^\top x_t
\]

Low graph frequencies correspond to signals smooth over connected nodes. High graph frequencies correspond to localized or rapidly varying structure across edges.

For temporal graphs, care is required because \(V_t\), \(E_t\), and \(U_t\) can change over time. Valid comparisons require node alignment, reference graphs, dynamic basis tracking, or invariant summaries.

## 9. Surrogate State Model

A DSSM-style surrogate model maps structural history to an estimate or forecast:

\[
\hat{y}_{t+h} = g_\theta(R_{0:t})
\]

or:

\[
\hat{z}_t = g_\theta(R_{0:t})
\]

where:

- \(R_{0:t}\) is a structural trajectory;
- \(\hat{y}_{t+h}\) is a future target;
- \(\hat{z}_t\) is a latent-state estimate;
- \(g_\theta\) may be linear, tree-based, graph-based, sequence-based, or neural.

The model must be compared against baselines:

- flat feature model;
- temporal count model;
- spectral baseline;
- graph-randomized control;
- no-temporal ablation;
- no-relational ablation.

## 10. Operational Invariants

The formalism must preserve these invariants:

1. Missingness is represented, not silently imputed as zero.
2. Cadence is part of the signal, not metadata decoration.
3. Observer frame is part of the artifact identity.
4. Transform parameters are required for reproducibility.
5. Controls define what would count as non-signal.
6. Predictive performance does not imply causal mechanism.
7. Visualization does not imply validation.
