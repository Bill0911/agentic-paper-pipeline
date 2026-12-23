# Glossary

Terminology pinned for this paper. Stage 01 adds entries when it sets the scope.
Stages 02 and 03 add an entry at the same time as they add a vocabulary term.

## Scope terms

| Term | Definition |
|------|------------|
| Demand side | A choice made by a user or by the application layer sitting above the served model |
| Supply side | A choice made by the infrastructure or by model design |
| Per task | One completed inference request, end to end, as the source defines a request |
| Boundary | The physical extent a measurement covers: chip, server, datacentre, datacentre with cooling, embodied, or not reported |
| Baseline | The configuration a reduction is measured against, stated concretely |
| Within-study comparison | A reduction whose baseline was measured in the same study on the same system. Boundary-independent, because the boundary cancels |
| Reporting boundary | Server: accelerator, host CPU, memory and local power conversion loss. Excludes facility cooling, and network and storage outside the host |

## Units

| Term | Definition |
|------|------------|
| Wh per query | Energy for one inference request |
| J per token | Energy per generated token. Converts to Wh per query given an output length |
| kWh per run | Total energy for one training run. Per-task only with a source-stated lifetime query count |
| Percent reduction | A relative change against a stated baseline |
| PUE | Power usage effectiveness. A facility overhead ratio, not energy, and never converted to a per-task figure |
| gCO2e | Grams of carbon dioxide equivalent. Emissions, not energy. Out of scope |
| FLOPs, MACs | Computation. A proxy that supports a direction, never a magnitude |
| Embodied energy | Manufacturing and end-of-life energy, amortised. Out of scope |

## Demand-side interventions

| Term | Definition |
|------|------------|
| Prompt length | The size of the input context supplied with a request |
| Output length cap | A limit on generated tokens, set by the caller |
| Request batching | Serving several requests together to raise accelerator utilisation |
| Response caching | Returning a stored result instead of generating a new one |
| Retrieval instead of generation | Answering from retrieved text rather than generating it |
| Model selection at request time | Routing a request to a smaller or larger model per request |
| Sampling and decoding parameters | Decoding strategy settings that change compute per token |
| Request scheduling and deferral | Moving work in time, including shaping the spacing between arriving requests so they batch together |
| Task avoidance | Not issuing the request at all |
| Language selection | The natural language a request and its response are written in. Added at stage 03 addendum |

## Supply-side interventions

| Term | Definition |
|------|------------|
| Accelerator generation | The hardware generation a workload runs on |
| Quantisation | Reduced numeric precision for weights or activations |
| Distillation | Training a smaller model to reproduce a larger one's behaviour |
| Pruning and sparsity | Removing weights or exploiting structured sparsity |
| Architecture and parameter count | Model design and size |
| Serving stack and runtime | The inference server and kernels used |
| Facility cooling and PUE | Datacentre thermal design and its overhead ratio |
| Hardware utilisation | How fully the accelerator is occupied |
| Grid and siting | Where the facility sits and what it draws from |

## Cross-cutting groups

Added at stage 02. These group claims that bear on the comparison itself rather than on
one intervention.

| Term | Definition |
|------|------------|
| scale and lifecycle | Claims about how AI energy distributes across training, inference and facilities, and about aggregate demand rather than per-task cost |
| measurement and reporting | Claims about how energy is measured, estimated and published, and about what those methods can and cannot support |
