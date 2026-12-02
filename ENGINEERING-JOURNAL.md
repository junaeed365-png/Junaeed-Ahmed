## Engineering journal

I tend to be more interested in the parts that happen between the initial idea and the finished application. These are the engineering workflows I care about, from building an application to training a model or understanding an existing binary.

<img src="./build-cycle.svg" alt="Engineering cycle: scope, prototype, integrate, verify and package" width="960" />

<details open>
<summary><b>01 / Building an application from the ground up</b></summary>

<br />

The first question is what the application actually needs to do. A small working prototype is more useful than an elaborate interface built around an untested idea.

| Step | Engineering considerations |
| :--- | :--- |
| Define | Identify the user, core functionality, platform and constraints. |
| Prototype | Get the essential logic working independently of the interface. |
| Integrate | Connect the interface, application logic and data layer. |
| Debug | Reproduce failures; check invalid inputs, edge cases and platform differences. |
| Deliver | Package for the intended platform and verify it in a clean environment. |

I use Python as my general-purpose language and have built Android apps, Linux applications and Windows executables. Flutter and React Native are part of my cross-platform development toolkit. Rust is the language I'm exploring for lower-level, performance-sensitive work.

</details>

<details>
<summary><b>02 / Preparing datasets and training language models</b></summary>

<br />

<img src="./model-lab.svg" alt="Dataset, tokenization, model training and evaluation" width="960" />

Training a language model involves more than choosing an architecture and running a training script. Data quality, the training objective and reproducibility all affect what comes out of the process.

| Stage | What matters |
| :--- | :--- |
| Dataset design | Define the task and sample format; consider provenance, permissions and coverage. |
| Preparation | Clean and deduplicate records, standardize formatting and separate training and evaluation data. |
| Tokenization | Convert text to token sequences and account for sequence length and vocabulary. |
| Training | Organize batches, choose suitable hyperparameters, track loss and save checkpoints. |
| Evaluation | Use held-out data and representative prompts; inspect failures rather than relying on loss alone. |
| Reproducibility | Record dataset versions, configuration and model artifacts. |

Dataset creation and end-to-end LLM training are part of my skill set. My current research interests include the MLOps practices that connect those stages.

</details>

<details>
<summary><b>03 / Reverse engineering and security analysis</b></summary>

<br />

<img src="./binary-notes.svg" alt="Binary inspection and control-flow analysis with Ghidra" width="960" />

With reverse engineering, the objective is to understand the behavior of an existing program, even when its source is unavailable. Ghidra is one of the tools I work with.

| Area | Focus |
| :--- | :--- |
| Binary inspection | File format, architecture, symbols and strings. |
| Static analysis | Functions, cross-references, decompiled output and control flow. |
| Behavior verification | Compare hypotheses against observable behavior in controlled environments. |
| Security testing | Work within authorized scope; document findings and limitations. |

I also have experience with offensive security tasks. Understanding the underlying behavior of software is what makes this area especially interesting to me.

</details>

<details>
<summary><b>04 / Database design and application data</b></summary>

<br />

<img src="./data-design.svg" alt="Client, application logic, data access and database architecture" width="960" />

Database management is another part of my development background. I am interested in how the data model affects the application as a whole, rather than treating storage as an afterthought.

- **Modeling:** entities, relationships, keys and constraints.
- **Application logic:** validate data before passing it into the storage layer.
- **Consistency:** use appropriate transaction boundaries and preserve integrity.
- **Retrieval:** choose queries and indexes based on access patterns.
- **Maintenance:** consider schema evolution, backups and recovery.

</details>

<details>
<summary><b>05 / The Rust rabbit hole</b></summary>

<br />

Python remains my primary language, but Rust is where I want to spend more time. Ownership, borrowing and explicit error handling change the way I think about software design. I'm interested in how Rust can complement Python when a project benefits from native code, memory safety or more control over performance.

My focus is understanding those trade-offs rather than replacing a language just because another one is newer.

</details>

<details>
<summary><b>06 / MLOps research</b></summary>

<br />

I'm currently involved in confidential research related to MLOps and large language models. Some of the general engineering questions that interest me are reproducible training, dataset and model versioning, evaluation, and the transition between experimentation and reliable deployment.

The project's specific methods and findings are not public.

</details>
