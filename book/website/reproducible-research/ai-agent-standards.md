(ai-agent-standards)=
# AI Agent Skills and Tools for Reproducible Research

An Artificial Intelligence (AI) agent is a software system that can use a large language model (LLM) to interpret a task, decide what steps to take, and act through available tools or services.

AI agents are increasingly used to support research workflows, from literature discovery and code generation to documentation, data stewardship and project management.
In a research context, an agent might help draft documentation, inspect and write code, run tests, query project files, or coordinate steps in a workflow.

AI agents can be configured in different ways.
Two emerging standards are especially relevant: [Agent Skills](https://agentskills.io/home) and the [Model Context Protocol](https://modelcontextprotocol.io/docs/getting-started/intro) (MCP).
They solve related but different problems.

AI agents, like other AI systems, can be useful, but they also introduce new questions about reproducibility, accountability, security, privacy, authorship and maintenance.
For example, documentation used for configuring agents can help make research workflows more consistent and easier to document, but they do not themselves guarantee reproducible results.
Furthermore, since agents can act on behalf of a user, their instructions, permissions, and connections to other systems should be carefully considered.

## Agent Skills

Agent Skills are lightweight, portable bundles of instructions that teach an agent how to perform a particular task.
An Agent Skill is usually a directory containing a required `SKILL.md` file, with optional subdirectories for scripts, references, or other resources.
The `SKILL.md` file contains YAML frontmatter with a `name` and a `description`, followed by instructions that explain when and how the Skill should be used.
The Skill's `name` must match its parent directory name.

A basic `SKILL.md` might look like this:

```markdown
---
name: metadata-check
description: Check whether a dataset has the core metadata needed before sharing.
---

Use this Skill when reviewing a dataset for sharing or archiving.

Check that the dataset includes:

- a clear title;
- creator names and affiliations;
- a short description of the data;
- license information;
- information about how the data were collected;
- any access restrictions or sensitivity concerns.

Report missing items as a checklist.
Do not invent metadata values.
```

An example project-level layout is:

```text
.agents/
+-- skills/
    +-- metadata-check/
        +-- SKILL.md
        +-- scripts/
        +-- references/
        +-- assets/
```

Skills are useful when an agent needs procedural knowledge: how to follow a lab's data-cleaning checklist, how to prepare a manuscript according to a journal style, or how to run a recurring quality-control workflow.
They are designed around progressive disclosure: a compatible agent can first see a Skill's name and description, and load the full instructions when needed.
Skill discovery locations and behaviour depend on the agent; consult its documentation when installing the Skill.

Skills are best suited for reusable guidance and lightweight automation.
While they can include executable scripts, the Skill format does not provide an access-management system.
Authentication and permissions for external services are handled by the agent environment and those services.

### Example: reviewing dataset metadata

Suppose a researcher asks an agent to check a dataset description containing:

```text
Title: Example soil observations
Description: Soil measurements from a field survey.
Licence: CC BY 4.0
```

Using the `metadata-check` Skill above, an agent might return:

```text
Present: title, description, licence.
Missing or not provided: creator names and affiliations, collection method,
and access restrictions or sensitivity information.
```

The researcher checks the result against the source records, adds missing information where appropriate and decides whether the dataset can be shared.
The checklist is not proof that the metadata is accurate or complete.
Version-control the Skill and, where permitted, the input description, reviewed output and relevant changes so others can understand what was checked; do not commit sensitive information or credentials.
See {ref}`research data management <rr-rdm>` and {ref}`version control <rr-vcs>` for further guidance.

## Model Context Protocol

The Model Context Protocol is an open protocol for connecting AI applications to external systems.
MCP servers can expose tools, resources and prompts to an AI client.
For example, an MCP server might let an agent query a database, read documents from a project repository, search an institutional knowledge base or call a service API.

MCP is useful when the agent needs a structured connection to an external provider or system.
Unlike a Skill, which primarily tells an agent how to do something, an MCP server gives the agent a defined interface for accessing something.
MCP also includes an [authorization framework](https://modelcontextprotocol.io/docs/tutorials/security/authorization) for HTTP-based transports, supporting patterns such as OAuth-based access to protected resources.
This can support access to shared services, but identity controls and audit trails depend on the server and underlying service.

However, MCP authorization is not automatic.
Implementers still need to configure servers and clients securely, minimise scopes, validate tokens and avoid unsafe patterns such as token passthrough.

## Choosing Between Skills and MCP

Skills and MCPs are complementary.

Use a Skill when you want to package reusable expertise, instructions, examples or small scripts for an agent.
A Skill might describe how to run a reproducibility checklist, prepare metadata or follow a project's contribution workflow.

Use an MCP server when the agent needs an interface to an external system, such as a database, cloud storage provider or issue tracker.
Access controls must still be configured appropriately.

In practice, the two can work together: the `metadata-check` Skill can instruct an agent what to check, while an MCP server retrieves an authorised dataset description from a repository.
The researcher then verifies the checklist and approves any changes.
An MCP connection is not required for a Skill to work; the example description can also be supplied directly.

## Security and Trust

Both Skills and MCP servers should be treated as part of the software supply chain.
They may contain instructions, code, links, dependencies or service connections that affect what an agent can do.
Guidance from the MCP security documentation highlights risks such as prompt injection, tool poisoning, excessive permissions and token misuse.
Similar caution is appropriate for Skills, especially when they include scripts or instructions from untrusted sources.

Good practice includes:

- install Skills and MCP servers only from trusted sources;
- review `SKILL.md`, scripts, dependencies and external URLs before use;
- run code with the least privileges needed;
- use scoped credentials rather than broad tokens;
- require human confirmation for sensitive actions;
- be especially careful with content from untrusted sources, as these may contain prompt-injection attempts;
- check institutional approvals, data-sharing agreements and retention policies before sending research data to an agent or service, especially for sensitive or personal data;
- review generated outputs and citations against authoritative sources before using or sharing them.

For research projects, these standards are most valuable when they are version-controlled, documented, reviewed and maintained like other research software infrastructure.
Where it is safe and permitted, record the Skill version, model and provider, relevant settings, tool and server versions, input sources, and the human review performed.
Avoid storing credentials or sensitive inputs in public records.
Even with these details, model outputs and external services can change, so repeating the same steps may not produce identical results.
See {ref}`reproducible computational environments <rr-renv>`, {ref}`data security <pd-data-security>` and {ref}`data hazards <er-datahazards>`.

## Further Resources

- [Agent Skills specification](https://agentskills.io/specification)
- [Agent Skills client implementation guidance](https://agentskills.io/client-implementation/adding-skills-support)
- [Model Context Protocol documentation](https://modelcontextprotocol.io/docs/getting-started/intro)
- [MCP security best practices](https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices)
- [MCP authorization guide](https://modelcontextprotocol.io/docs/tutorials/security/authorization)
