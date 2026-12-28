<div align="center">

# AI Agent Handbook

**Working with agents · Managing costs · Understanding the technology**

[简体中文](README.md) · English

<p>
<a href="https://github.com/Bonestan/AI-Agent-Handbook/actions/workflows/ci.yml"><img src="https://github.com/Bonestan/AI-Agent-Handbook/actions/workflows/ci.yml/badge.svg" alt="Documentation checks"></a>
<img src="https://img.shields.io/badge/Type-Handbook-blue?style=flat-square" alt="Handbook">
<img src="https://img.shields.io/badge/Language-Chinese%20%7C%20English-red?style=flat-square" alt="Chinese and English">
<img src="https://img.shields.io/badge/Topic-AI%20Agent-purple?style=flat-square" alt="AI Agent">
<img src="https://img.shields.io/badge/Format-Markdown-green?style=flat-square" alt="Markdown">
</p>

</div>

## Key takeaways

> Effective agent work starts with clear requirements, relevant context, short feedback cycles and verifiable results.

- **Specify the task.** Provide goals, examples, boundaries and acceptance criteria.
- **Choose a capable model.** Start with an economical configuration and upgrade when a real capability gap appears.
- **Shorten feedback cycles.** Build a small prototype, run it and use tests, screenshots and logs to correct course.
- **Keep project knowledge.** Record rules, decisions and progress in files, then load what the task needs.
- **Verify the result.** Run code, check references and retain human judgment over acceptance.

## Contents

- [Part I — Working with AI agents](#part-1)
  - [1. Core principles](#core-principles)
  - [2. 56 practices for AI collaboration](#collaboration-practices)
  - [3. Model selection and reasoning budgets](#model-selection)
  - [4. Agent costs and project practice](#project-practice)
- [Part II — Language models and agent technology](#part-2)
  - [1. Building a minimal agent](#minimal-agent)
  - [2. How language models generate text](#generation)
  - [3. Context, caching and memory](#context)
  - [4. Agent decisions and engineering](#agent-engineering)
  - [5. API pricing and actual task costs](#pricing)
  - [6. Inference performance](#performance)
  - [7. Technical references](#references)

The collaboration advice below draws on the author's summary of the [xQc conversation with Lauren Tan and Thariq Shihipar](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=8690s), alongside engineering practices and personal experience. Attributions identify summarized advice, not verbatim quotations. The technical diagrams are original simplified illustrations.

<a id="part-1"></a>
## Part I — Working with AI agents

Start here for day-to-day work. Part II covers model execution, caching, pricing and agent internals.

<a id="core-principles"></a>
### 1. Core principles

- **Start with a capable, economical model.** In the author's experience, lower reasoning settings can handle many clearly specified development, UI, scripting and writing tasks. Increase the budget when a genuine bottleneck appears.
- **Improve the prompt first.** State the goal, examples, relevant context, permitted changes and acceptance criteria. More reasoning can amplify an incorrect interpretation.
- **Watch for overengineering.** Extra reasoning can increase cost, latency and unrelated changes. Complex or high-risk work may warrant stronger models and independent checks.
- **Use short feedback cycles.** Build the core functionality or a low-cost prototype, then iterate using screenshots, logs, tests and human feedback.
- **Persist project context.** Store architecture, rules, interfaces, decisions and progress in project files. Load relevant information as needed.
- **Require evidence of completion.** Run code, measure performance, validate formulas and check citations.
- **Preserve lessons.** Turn recurring mistakes into skills, project rules or automated checks. Keep successful examples as reusable templates.
- **Keep human judgment in charge.** Agents can execute work while people choose goals, assess quality and make final decisions.

Default sequence · Define the task → execute with an appropriate budget → verify → collect feedback → upgrade if needed → record lessons.

Model names and reasoning recommendations reflect personal experience. Availability and pricing depend on the product.

<a id="collaboration-practices"></a>
### 2. 56 practices for AI collaboration

The original 18 suggestions are organized and expanded across seven areas. The additional practices draw on engineering experience and community resources.

| Area | Guiding question |
| --- | --- |
| Prompt engineering | How can requirements be expressed precisely? |
| Context engineering | How can the model receive sufficient, relevant information? |
| Agent workflow | How should complex work be organized? |
| Feedback loops | How can experimentation and correction be faster? |
| Knowledge management | How can lessons prevent repeated work? |
| Evaluation | How can results be verified? |
| Human judgment | Which abilities should people continue developing? |

#### Prompt engineering

Define goals, examples, boundaries and acceptance criteria before execution. Check the task description when results disappoint.

1. **Learn the vocabulary.** Ask for domain terms and examples before attempting fine control. Precise terminology guides implementation. *Lauren Tan, summarized*
2. **Check whether people understand the same task.** If different readers infer different goals, the model may also misunderstand. *Thariq, summarized*
3. **Turn informal ideas into a specification.** Describe the idea freely, then ask the model to organize requirements, ambiguities and constraints for review. *Lauren Tan, summarized*
4. **Provide references.** Share images, sites, code or papers and ask the model to identify actionable features. *Lauren Tan, summarized*
5. **Increase information density.** Supply concrete background, constraints and judgment instead of generic instructions. *Thariq, summarized*
6. **Define acceptance criteria.** For performance work, specify metrics, test conditions, protected modules and resource limits. *Additional practice*
7. **Separate requirements from preferences.** Mark mandatory conditions and leave routine implementation choices open. *Additional practice*

The [Anthropic context engineering article](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) also discusses the balance between excessive prescription and vague goals.

#### Context engineering

Keep project knowledge durable and load only what the current task needs. Use AGENTS.md as an entry point and prepare a handoff when the conversation becomes cluttered.

8. **Maintain a project knowledge base.** Keep background, decisions and progress in a project bible so new sessions can resume. *Thariq, summarized*
9. **Give the agent a map.** A short entry file can point to detailed documents. [OpenAI's harness engineering account](https://openai.com/index/harness-engineering/) discusses this approach. *Additional practice*

~~~text
Project/
├── AGENTS.md          # Agent instructions and document index
├── README.md          # Background and goals
├── ARCHITECTURE.md    # Modules and relationships
├── REQUIREMENTS.md    # Requirements and acceptance
├── PROGRESS.md        # Status and remaining work
├── DECISIONS.md       # Decisions and rationale
├── LESSONS.md         # Past mistakes and lessons
├── docs/              # Detailed material
└── tests/             # Executable checks
~~~

10. **Load context on demand.** Read source, design documents and history relevant to the task. *Additional practice*
11. **Start a clean session when needed.** After failed attempts and direction changes, record confirmed facts and progress before continuing. *Additional practice*
12. **Separate facts from hypotheses.** Identify source-backed facts, inferences and claims requiring experiments. *Additional practice*

#### Agent workflow

Confirm the direction, then build the smallest useful prototype. Parallelize independent work and sequence tightly dependent tasks.

13. **Plan before executing.** Establish goals, technical approach, scope and acceptance for complex work. *Lauren Tan, summarized*
14. **Validate the core experience first.** Test the riskiest feature before polishing peripheral features or documentation. *Lauren Tan, summarized*
15. **Compare inexpensive prototypes.** Generate genuinely different rough options when the direction is uncertain. *Lauren Tan, summarized*
16. **Parallelize independent tasks.** Research, separate modules, tests and reviews can run independently. Shared intermediate state increases coordination costs. *Lauren Tan and Thariq, summarized*
17. **Split work into verifiable stages.** Check each deliverable before advancing. *Additional practice*
18. **Record handoffs.** List completed work, changed files, validation results, open issues and next steps. [Anthropic's long-running agent research](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) describes incremental execution and progress records. *Additional practice*
19. **Improve the working environment.** Fix missing dependencies, permissions, toolchains and tests when the agent cannot run the project. *Additional practice*
20. **Separate implementation and verification.** An independent review can challenge assumptions made by the implementer. *Additional practice*

#### Feedback loops

Use actual execution and feedback to guide revisions.

21. **Inspect intermediate work.** Request demonstrations and experiment results at important milestones. *Lauren Tan, summarized*
22. **Expose adjustable parameters.** Sliders, configuration files or panels can shorten the cycle between adjustments and results. *Lauren Tan, summarized*
23. **Share screenshots and recordings.** Show visual or interaction problems directly. *Thariq, summarized*
24. **Provide runtime evidence.** Include logs, reproduction steps, environment and expected behavior. *Additional practice*
25. **Enable self-verification.** Provide compilers, tests, browsers and profiling tools within the permitted scope. *Additional practice*

The loop is goals → implementation → execution and testing → diagnosis → revision or acceptance.

![Feedback loop](images/en/06_feedback_loop.svg)

[Simon Willison's agentic engineering patterns](https://simonwillison.net/guides/agentic-engineering-patterns/) emphasize executing and verifying code.

#### Knowledge management

Repair the immediate issue and capture lessons that will help future work.

26. **Turn recurring mistakes into rules.** Record broadly useful corrections in skills, project instructions or checklists. *Lauren Tan, summarized*
27. **Extract templates from successes.** Capture inputs, process, output structure and verification. *Additional practice*
28. **Make important rules executable.** Use automated checks, unit tests, static analysis and architectural constraints. *Additional practice*
29. **Keep documentation current.** Update rules after important changes and remove obsolete guidance. *Additional practice*
30. **Build useful skills.** Derive them from repeated work rather than collecting plugins indiscriminately. *Lauren Tan, summarized*

#### Evaluation

An agent's completion claim is a report. Verify it with execution, data and human review.

31. **Verify completion.** Run code, check formulas and citations, and inspect experimental data. *Additional practice*
32. **Define tests first.** Establish expected results before implementation to avoid adapting acceptance criteria to the solution. *Additional practice*
33. **Measure against a baseline.** Compare performance, accuracy and resource use under the same conditions. *Additional practice*
34. **Seek counterexamples.** Examine boundaries, exceptions, races and failure modes. *Additional practice*
35. **Set budgets and stopping conditions.** Limit time, cost and attempts to avoid unproductive loops. *Additional practice*

#### Human judgment

Delegate execution while retaining responsibility for goals and acceptance. Develop technical understanding, taste and root-cause analysis.

36. **Learn model boundaries.** Use real tasks to identify strengths, weaknesses and the need for tools or expertise. *Thariq, summarized*
37. **Revisit old assumptions.** Model capabilities change; cheaply retest tasks that once failed. *Thariq, summarized*
38. **Expect quality standards to rise.** As generation becomes cheaper, merely producing a deliverable offers less differentiation. *Lauren Tan, summarized*
39. **Develop taste and judgment.** Select worthwhile ideas and recognize details that affect quality. *Lauren Tan, summarized*
40. **Keep technical training.** Build mental models, understand causality and locate root causes. *Thariq, summarized*
41. **Continue thinking while learning.** Ask for design rationale, mechanisms and verification methods. Completing a task with AI and understanding it are separate abilities. *Additional practice*

#### Further engineering practices

| Practice | Application | Source |
| --- | --- | --- |
| 42. Reverse requirements interview | Have the model interview you about technical details and trade-offs, produce SPEC.md, then start implementation in a fresh session. | [Thariq archive](https://threadreaderapp.com/thread/2005315275026260309.html) |
| 43. Avoid common knowledge in skills | Record model blind spots and project-specific pitfalls. | [Skill discussion](https://en.rattibha.com/thread/2033949937936085378) |
| 44. Record gotchas | Document recurring failures and workarounds. | [Skill discussion](https://en.rattibha.com/thread/2033949937936085378) |
| 45. Use progressive disclosure | Separate detailed resources, scripts and examples for on-demand reading. | [Skill discussion](https://en.rattibha.com/thread/2033949937936085378) |
| 46. Use Git worktrees | Isolate parallel development directories. | [Superpowers](https://github.com/obra/superpowers) |
| 47. Reproduce before fixing | Gather evidence and locate the cause before changing code. | [Superpowers](https://github.com/obra/superpowers) |
| 48. Remove overengineering | Review unnecessary abstractions, duplication and complex dependencies. | Claude Code community |
| 49. Assign work like a ticket | Specify scope, acceptance, test commands and protected modules. | Reddit community |
| 50. Supply good examples | Keep representative implementations and tests in the project. | Simon Willison |

#### Model use and convergence

51. **Start with low reasoning.** Clearly specified routine development, UI and writing often work with economical configurations in the author's experience.
52. **Improve prompts before upgrading.** Check goals, references, context and acceptance criteria.
53. **Avoid unproductive reasoning.** Higher budgets can increase cost, latency and overengineering.
54. **Shorten feedback cycles.** Prototype subjective work and revise using real feedback.
55. **Diagnose failure before upgrading.** Add missing information, repair the environment or upgrade when capability is insufficient.
56. **Measure convergence.** Compare total cost, time and rework to reach the same acceptance standard.

#### Further reading

- [xQc conversation](https://www.youtube.com/watch?v=9Ua34HrWjXc), guest segment from 2:24:50
- [Lauren Tan](https://x.com/poteto) and [Thariq Shihipar](https://x.com/trq212)
- [Reverse interview archive](https://threadreaderapp.com/thread/2005315275026260309.html)
- [Simon Willison](https://simonwillison.net/), [Superpowers](https://github.com/obra/superpowers)
- [AGENTS.md](https://agents.md/) and [Awesome Context Engineering](https://github.com/yzfly/awesome-context-engineering)

The livestream attributions are based on the author's summary and have not been checked line by line against the recording. Practices 51–56 are personal additions. Community practices do not represent verbatim statements by the named authors.

<a id="model-selection"></a>
### 3. Model selection and reasoning budgets

Start with an economical model and a low reasoning setting. Improve the input and feedback before increasing the budget for difficult technical investigations or high-risk decisions.

#### 3.1 Start with a capable model

In the author's experience, Terra and even Luna can handle routine frontend, backend, UI, scripting and writing work when requirements and context are clear.

| Scenario | Suggested approach |
| --- | --- |
| Routine development, UI, writing and scripts | Start with Terra or Luna at low reasoning effort. |
| Cross-module development and analysis | Start with a regular model; consider Sol or a higher reasoning setting if needed. |
| Difficult bugs, complex algorithms and high-risk architecture decisions | Consider a stronger model such as Astra and independent verification. |

These are personal observations, not official rankings or prices. Model names, settings and availability depend on the product.

#### 3.2 Improve prompts before upgrading

Clarify the goal, examples, project context, allowed changes and acceptance criteria. A stronger model can still pursue a mistaken interpretation. Resolve missing information and weak feedback first.

#### 3.3 More reasoning is not always better

Extra reasoning can increase latency, cost and unrelated exploration. Routine tasks may suffer from overengineering. Subjective design and writing often benefit from earlier feedback. Stronger models can still be appropriate for difficult work.

#### 3.4 Upgrade when the failure warrants it

Produce a small, verifiable result, then inspect it. Clarify ambiguous requirements, repair broken tools or environments, and increase reasoning effort when sufficient information and reliable verification still leave a capability gap. High-risk tasks may justify stronger models from the start.

The goal is a satisfactory result with a reasonable total cost and short feedback cycle.

<a id="project-practice"></a>
### 4. Agent costs and project practice

Reduce wasted work by reading relevant information, preserving useful context, reusing components and validating early.

#### 4.1 Managing usage costs

Token-based API costs depend on input, output and cache pricing across calls. Tools may incur additional charges. Subscription usage limits are separate from API balances.

##### 4.1.1 Limit file reads

Locate relevant modules first, then follow interfaces and dependencies as needed. Exclude unrelated build, data and results directories. Search for target functions before reading entire files.

For example, ask the agent to modify modules A and B under `src`, reading their source and headers first and expanding the scope only when dependencies require it.

##### 4.1.2 Control tool output

Terminal output included in context consumes input tokens. Restrict file searches and save full build logs for targeted inspection.

~~~bash
find src -name "*.cpp"
make -j4 > build.log 2>&1
rg -n -C 3 "error:|fatal error:|undefined reference" build.log
~~~

Check exit codes and inspect the full error context when filtering might hide the root cause.

##### 4.1.3 Manage context

Agent requests often include prior messages and tool results. As the conversation grows, cumulative token usage can rise.

- Keep related work in a continuous session when useful for prefix reuse.
- Save constraints, evidence and progress before compaction.
- Start a new session for unrelated tasks.
- Record a short progress summary after each stage of a long task.

##### 4.1.4 Match the model to uncertainty

Task size and reasoning difficulty differ. Repetitive, well-specified work may suit a lightweight model, while a small bug with an unknown cause may need stronger reasoning. Compare total cost, elapsed time, rework and acceptance results.

##### 4.1.5 Reduce repeated work

Define goals and scope early, split large work into independently testable stages, and use builds, tests and rendering checks. Set sensible permissions and retry limits.

#### 4.2 Example — handing off a Qt project

Define shared interfaces and components first so later sessions can reuse them. Store long-term context in project files. A small project may need only README.md, AGENTS.md and a short progress record; split documents as complexity grows.

##### 4.2.1 Document responsibilities

| Document | Responsibility |
| --- | --- |
| `AGENTS.md` | Agent behavior and development constraints |
| `ARCHITECTURE.md` | Software architecture |
| `INTERFACES.md` | Module interfaces |
| `UI_STANDARD.md` | Interface design conventions |
| `COMPONENTS.md` | Shared components and usage |
| `TASKS.md` | Tasks and acceptance criteria |
| `PROGRESS.md` | Progress and handoff |

##### 4.2.2 Divide model responsibilities

Use a capable model for architecture, interfaces and shared components, then validate them through tests and review. Economical models can often compose business pages and bind data to established components. Upgrade for capability gaps or high-risk decisions.

##### 4.2.3 Handoff between sessions

Update progress at each milestone. Decide whether to start a new session based on context quality, task relevance and cache benefits. Record open issues in `PROGRESS.md` and component interfaces in `COMPONENTS.md`. The next session reads the relevant files.

Persist project context while keeping session context local. See Part II, section 5 for pricing and subscription details.

<a id="part-2"></a>
## Part II — Language models and agent technology

<a id="minimal-agent"></a>
### 1. Building a minimal agent

#### 1.1 Core idea

An LLM API generates responses or requests tool calls. An external program executes tools, maintains context and feeds results back to the model.

**Minimal agent = LLM API + tool functions + context + control loop.**

This is a minimal implementation of the ReAct approach. A read-only `read_file(path)` tool and a loop can support a source-reading agent. Skills, memory databases, multiple agents and MCP are optional extensions.

#### 1.2 Execution flow

~~~text
User task
   |
   v
Agent sends task, context and tool definitions to the model
   |
   v
Model returns an answer or a tool request
   +-- Answer --> Return to user and stop
   +-- Tool request --> Validate arguments and permissions
                              |
                              v
                         Execute tool
                              |
                              v
                     Append result to context
                              |
                              +--> Call model again
~~~

1. Define real local functions and describe their names, purposes and parameters.
2. Send the task, context and tool definitions to the API.
3. Parse the response as an answer or a structured tool request.
4. Validate the tool and arguments before execution.
5. Append the request and result, including errors, to context.
6. Repeat until the model answers or a round, time or resource limit is reached.

#### 1.3 Example — reading main.cpp

| Round | Model | Agent program |
| --- | --- | --- |
| 1 | Requests `read_file(path="main.cpp")` | Reads the file and returns its content with the call ID |
| 2 | Analyzes the source and may request headers | Executes the next permitted read |
| Final | Explains the program flow | Returns the answer and stops |

The developer implements `read_file`. The model selects what to read and the runtime performs the actual operation.

#### 1.4 Pseudocode

This provider-independent Python-style example illustrates the loop. Adapt message formats and API calls to the chosen SDK.

~~~python
def run_agent(user_task):
    tools = {"read_file": read_file}
    context = [
        system_message("Only read files in the workspace"),
        user_message(user_task),
    ]
    for _ in range(MAX_ROUNDS):
        reply = call_llm(context, tool_definitions)
        context.append(reply)
        if not reply.tool_calls:
            return reply.text
        for call in reply.tool_calls:
            try:
                validate(call, tools, workspace_root)
                result = tools[call.name](**call.args)
            except Exception as e:
                result = {"error": str(e)}
            context.append(tool_result(call.id, result))
    return "Round limit reached; task incomplete"
~~~

Restrict reads to the authorized workspace and validate resolved paths. Writing files or executing commands requires additional permission controls and confirmation for high-risk operations.

#### 1.5 From a minimal agent to a full tool

| Component | Role |
| --- | --- |
| System prompt | Defines goals and behavioral constraints |
| LLM API | Interprets tasks, selects tools and generates answers |
| Tools | Read files, edit code and run tests |
| Context | Stores messages, calls and results |
| Agent loop | Dispatches tools, feeds back results and stops |
| Permissions | Controls access to tools and resources |
| Skills | Supply reusable task-specific guidance |

Tools such as Codex and OpenCode add context compaction, workspace management and permission controls to these basic mechanisms.

<a id="generation"></a>
### 2. How language models generate text

#### 2.1 From input to output

Transformer is a common architecture for language models. Many autoregressive models use a decoder-only structure. An agent also needs external tools and a control loop.

![Model workflow](images/en/workflow.svg)

| Stage | Component | Purpose |
| --- | --- | --- |
| Input conversion | Tokenizer, embedding | Convert text to IDs and vectors with position information |
| Context processing | Transformer blocks | Relate visible context through attention and transform representations |
| Scoring | LM head | Compute scores for possible next tokens |
| Selection | Sampling | Choose a token from the scores |
| Repetition | Autoregressive generation | Append the token and repeat until stopping |
| Acceleration | KV cache | Reuse historical keys and values |

The tokenizer decodes output IDs into readable text. A token can be a word, part of a word or another text unit.

#### 2.2 Components

![Transformer structure](images/en/01_transformer.svg)

| Component | Role |
| --- | --- |
| Tokenizer | Converts text and token IDs |
| Token embedding | Maps IDs to vectors |
| Positional encoding / RoPE | Provides sequence position information |
| Self-attention | Uses queries, keys and values to combine visible context |
| FFN / MLP | Applies nonlinear transformations |
| Residual connections / normalization | Support information flow and numerical stability |
| LM head | Maps representations to candidate scores |
| Sampling | Selects the next token |
| KV cache | Stores previously computed attention keys and values |

For everyday use, understanding these responsibilities is often sufficient. Matrix derivations and training details become important for deeper model engineering.

#### 2.3 Is generation still next-token prediction?

For mainstream autoregressive language models, yes. Mathematical reasoning, code and structured tool calls are generated as sequences of tokens. External programs execute tool requests. Training enables the model to learn patterns, knowledge and contextual relationships. Other architectures, including diffusion models, can generate differently.

#### 2.4 Prefill, decode and KV cache

![Prefill and decode](images/en/prefill_decode.svg)

- **Prefill** processes input and builds the initial KV cache, producing scores for the first output token.
- **Decode** uses the latest token and cached history to generate subsequent tokens.
- **KV cache** stores historical keys and values at attention layers. It is neither a copy of the chat text nor permanent memory.

![Cache and generation](images/en/02_prefill_decode.svg)

Caching reduces repeated computation, but decoding generally still reads relevant historical KV and computes KV for new tokens. Long contexts can increase memory use and inference cost. Prefill is often compute-intensive; low-batch decode is often limited by memory bandwidth. Actual bottlenecks depend on architecture, hardware and configuration.

#### 2.5 Useful inference terms

| Term | Meaning |
| --- | --- |
| Token / tokenizer | Basic processing unit / converter between text and IDs |
| Parameters | Learned model weights |
| Context window | Capacity available to a request, with model-specific input and output limits |
| Logits | Unnormalized candidate scores |
| Sampling / temperature / top-p | Output selection and randomness controls |
| Reasoning tokens | Tokens used for reasoning, sometimes billed without being displayed |
| Reasoning effort | Configurable reasoning budget |
| Quantization | Lower-precision representation of weights, activations or caches |

Long inputs increase prefill and cache costs. Longer outputs and higher reasoning budgets can require more computation. Reasoning effort differs from temperature. Caching does not provide permanent memory, so retain project rules and progress in external files or storage.

For inference engineering, study KV memory traffic, prefill and decode performance, quantization, hardware, runtimes, TTFT, TPOT and throughput.

<a id="context"></a>
### 3. Context, caching and memory

#### 3.1 KV cache and prompt cache

| Dimension | KV cache | Prompt / prefix cache |
| --- | --- | --- |
| Layer | Model runtime | API or inference service |
| Reuses | Keys and values for processed tokens | Computation for matching request prefixes |
| Purpose | Avoid repeated work within a sequence | Avoid processing the same prefix across requests |
| Impact | Decode speed and memory | Input latency and potential price discounts |
| Caveat | Not long-term memory | Does not cache the previous complete answer |

Providers may implement prompt caching using shared prefix KV or other intermediate results.

#### 3.2 Cache hits and misses

![Prefix caching](images/en/03_prefix_cache.svg)

A compatible request can reuse an eligible prefix still in cache. Otherwise the service processes it again. A token-based read hit rate is

$$
h=\frac{N_{\mathrm{cached}}}{N_{\mathrm{input}}}\times100\%
$$

For 10K input tokens and 8K cached tokens, the token hit rate is 80%. Request-based hit rates use a different denominator.

Matching usually requires an exact prefix. Minimum lengths, expiration, write pricing, model and tool settings can affect reuse. Continuous sessions help preserve prefixes without guaranteeing a hit.

- Place stable instructions, tool definitions and shared material first.
- Append new tasks and feedback later.
- Avoid repeatedly rearranging early messages or tool definitions.
- Prioritize context quality when history becomes polluted.
- Inspect actual usage fields for cache reads and writes.

#### 3.3 Context engineering terminology

| Term | Meaning |
| --- | --- |
| System prompt | Instructions governing behavior and task handling |
| Context | Messages, documents and tool results visible to the model |
| Context compaction | Shorter representation of history, potentially losing detail or changing the prefix |
| Context pollution | Irrelevant, incorrect or stale information interfering with work |
| RAG | Retrieval of external information to provide to the model |
| Memory | Application-level storage and retrieval across sessions |
| Progressive disclosure | Loading relevant details as tasks require them |
| Context engineering | Systematic organization of model-visible information |

The context window is a capacity, KV cache is a computation cache, prompt cache enables cross-request reuse and memory persists information at the application layer.

<a id="agent-engineering"></a>
### 4. Agent decisions and engineering

#### 4.1 ReAct — reasoning and acting

ReAct combines reasoning and actions in an iterative approach. The 2022 paper describes selecting external actions based on intermediate reasoning and adjusting subsequent decisions using observations. The name is unrelated to the React frontend framework.

![ReAct feedback cycle](images/en/04_react.svg)

The cycle involves deciding the next step, requesting a tool, observing the result and continuing until completion or a resource limit. Modern agents need not use the original prompting format or expose internal reasoning. Structured tool calls, plans, logs and tests provide inspectable evidence.

| Stage | Example — debugging a build |
| --- | --- |
| Decide | Identify the module suggested by the error |
| Act | Request source files, a build or a test |
| Observe | Inspect file contents, exit codes and logs |
| Decide again | Revise the hypothesis based on evidence |
| Stop | Report acceptance results or a budget or permission limit |

ReAct describes an approach to decisions, the agent loop controls execution, and tool calling supplies the interface to external tools.

#### 4.2 Engineering terms

| Term | Role |
| --- | --- |
| Agent runtime / loop | Manages requests, tools, context and stopping |
| Tool / function calling | Structured requests executed by the runtime |
| Tool schema | Describes tool purpose and argument constraints |
| Structured output | Constrains responses to a specified format |
| MCP | Standardizes connections to external tools and resources |
| Skill | Reusable task-specific guidance, scripts and resources |
| Harness | Supporting tools, environment, constraints and evaluation |
| Sandbox / permissions | Restricts resource and tool access |
| State / checkpoint | Records task state and recovery points |
| Subagent / orchestration | Coordinates dependent subtasks |
| Human-in-the-loop | Adds human review at consequential decisions |
| Evals / observability | Measures quality and diagnoses failures and costs |
| Guardrails | Limits unwanted behavior through rules and validation |

<a id="pricing"></a>
### 5. API pricing and actual task costs

#### 5.1 Tokens

Tokens are units of text processing. Input includes prompts, history, source code and tool results. Output includes generated answers, code, tool arguments and, where applicable, reasoning tokens. Token counts differ from character and word counts and vary by tokenizer.

#### 5.2 Basic API cost

For per-token pricing without caching or tool charges, with prices per million tokens,

$$
C=\frac{N_iP_i+N_oP_o}{10^6}
$$

Here $N_i$ and $N_o$ are input and output token counts, and $P_i$ and $P_o$ are their respective prices per million.

For an illustrative input price of $0.30/M and output price of $1.20/M, 100K input and 20K output tokens cost

$$
C=\frac{100000\times0.30+20000\times1.20}{10^6}=0.054\ \mathrm{USD}.
$$

#### 5.3 Cache reads, writes and misses

Ordinary input uses the standard rate. Cache reads may have a lower rate, while cache writes may incur a separate charge. Providers differ in eligibility, retention and billing.

A simplified model with mutually exclusive input categories is

$$
C=\frac{N_uP_u+N_rP_r+N_wP_w+N_oP_o}{10^6}+C_{\mathrm{tools}}.
$$

The subscripts denote uncached input, cache reads, separately billed writes and output. Tool charges are additional. If writes have no separate billing category, count them as ordinary input.

With 20K ordinary input, 80K cache reads and 20K output at $0.30/M, $0.03/M and $1.20/M respectively,

$$
C=\frac{20000\times0.30+80000\times0.03+20000\times1.20}{10^6}=0.0324\ \mathrm{USD}.
$$

The all-uncached example costs $0.054. These figures illustrate the calculation and are not model quotations.

#### 5.4 Why agents consume tokens quickly

Multiple calls may resend growing history.

| Call | Input tokens |
| --- | --- |
| 1 | 5K |
| 2 | 10K |
| 3 | 15K |
| 4 | 20K |
| 5 | 25K |
| Total | 75K |

The final request contains 25K tokens, while cumulative input is 75K. Some may be cached. A context window limits request capacity, maximum output tokens limits a response, and account quotas or balances govern usage. These are different limits.

#### 5.5 ChatGPT and Codex subscriptions

![API and subscription billing](images/en/05_billing.svg)

API-key usage is billed under the API account, which may have request-per-minute and token-per-minute limits and budgets. Subscription usage follows the plan's limits and reset rules. Model selection, reasoning effort, tools and context can affect consumption.

The Chinese edition records the product guidance as of December 28, 2026. Check the [official shared-usage documentation](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits) and the account usage page for current rules. API-key sessions are billed separately. Subscription limits cannot be converted directly into an API dollar balance or assumed to use the same cache discounts.

#### 5.6 Measure value per completed task

Compare total costs against successful tasks rather than only comparing token prices.

$$
C_{\mathrm{avg}}=\frac{\text{total API cost of all tasks}}{\text{number of successful tasks}}.
$$

Record the model, total cost, call count, reasoning setting, elapsed time, rework and acceptance outcome. Reduce unnecessary input and calls, preserve useful prefixes and select a model that completes the task economically.

<a id="performance"></a>
### 6. Inference performance

| Term | Meaning |
| --- | --- |
| TTFT | Time to first output token, potentially including queueing, network and prefill |
| TPOT | Average time per output token during generation, with the measurement convention stated |
| Throughput | Tokens or requests per second, measured per request or across the system |
| E2E latency | Total time from request to response, including tool time for agents |
| Batching | Combining inference requests, with continuous batching adjusting active batches |
| PagedAttention | Page-based KV cache management that reduces allocation waste |
| Speculative decoding | Proposing candidate tokens and verifying them with the target model |
| Cache hit rate | Cached input token share or request hit share, depending on the stated denominator |

For ordinary autoregressive generation of $N$ tokens, a rough single-request estimate is

$$
T_{\mathrm{E2E}}\approx T_{\mathrm{TTFT}}+(N-1)T_{\mathrm{TPOT}}.
$$

This assumes TPOT excludes the first token. Agent latency also includes multiple requests, tool execution, permission waits and human feedback.

<a id="references"></a>
### 7. Technical references

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762)
- [ReAct — Reasoning and Acting](https://arxiv.org/abs/2210.03629)
- [Hugging Face — How caching works](https://huggingface.co/docs/transformers/main/cache_explanation)
- [Hugging Face — KV cache strategies](https://huggingface.co/docs/transformers/en/kv_cache)
- [OpenAI API — Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [OpenAI API — Keep the prefix unchanged](https://developers.openai.com/api/docs/guides/keep-prefix-unchanged)
- [OpenAI API — Pricing](https://developers.openai.com/api/docs/pricing)
- [OpenAI Help — Shared ChatGPT and Codex usage](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits)
- [OpenAI Help — Codex with a ChatGPT plan](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan)

The diagrams simplify the mechanisms for educational purposes and do not describe the complete internals of a particular proprietary model.
