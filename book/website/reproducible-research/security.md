(rr-security)=
# Secure Software Development Practices

## Summary

Software security has various aspects that touch upon all parts of software development.
This introductory guide intents to raise awareness of security concerns in data science and research software applications, and to provide practical guidelines to address common security threats.

| Prerequisite | Importance | Notes |
| ------------- | ------------ | ------- |
| [Code quality](#rr-code-quality) | Helpful | Understand the impact of robust and maintainable code |
| [Testing](#rr-testing-guidance) | Helpful | Understanding fundamentals of software testing. |
| [Code Reviewing](#rr-checklist-for-code-review) | Helpful | Understanding the principles of code reviews. |
| [Version Control](#rr-vcs) | Helpful | Understanding the way that [GitHub](https://github.com) arranges its branches, forks, and pull requests within repositories is needed. |

```{warning}
Written by research software developers rather than security specialists, 
this section is designed to raise awareness of cybersecurity risks in research workflows.

Consult with your institution for aligning with their policies.
```


## Application Areas

The security principles introduced on this page can be applied to:

1. [Secure development](#rr-secure-development)
2. [Secure deployment](#rr-secure-deployment)
1. [Web server security](#rr-webserver)

Modern computing systems, particularly cloud services, are highly complex and rely on many interacting hardware and software components maintained by different organizations.
As a result, individual users usually have only limited control over the overall security of these systems. Rather than attempting to make existing systems more secure, users should focus on avoiding introducing vulnerabilities or creating new attack paths.

## Foundations

Security is about controlling information: 
who can interact when with it, and what they can do with it [@owasp2026fundamentals]. 

Security can be characterized by three closely related goals.

Confidentiality
: Protects data against unauthorized disclosure.

:::{hint} Example
The personal data of survey participants must not be public.
:::

Integrity
: Protects data against unauthorized modification or assures that data are trustworthy.


:::{hint} Example
Before a bank transfer is executed, it is important to validate that the adress of the receiver has not been manipulated.
:::

Availability
: Protects services that provide access to data.

:::{hint} Example
[Denial-of-service-attacks](https://en.wikipedia.org/wiki/Denial-of-service_attack) must be prevented because they reduce a server's uptime and thus its availability to users.
:::

(rr-security-principles)=

## Software Security Principles

The three goals can be achieved by designing the software securely, and by building and distributing it securely.

### Secure design

When designing software from a security perspective, the first question is to ask **what can go wrong**.
This activity is part of a design process called threat modeling. 

The threat model differs case by case. 
The following examples illustrate use cases and security aspects.

:::{hint} Example projects and security considerations

**Software that uses only public data and has few developers and users.**
What happens if one of the developers' laptop is stolen?
How does the team minimize the risks from this?

**Software that handles sensitive data.**
How does the system protect data from illegitimate requests from an insider, an administrator, analyst or developer? 
Do they all need access to the entire data system?

**Software with many contributors where not everyone knows each other.**
How does the development process protect from an adversarial developer that aims to steal others' credentials?

**Software that is distributed to hundreds of users.**
How does it protect from an attacker that uses the software to infiltrate users' systems?

**Third-party software that is used during development (such as interpreters, dependencies, IDE's and plugins).**
Are they obtained from trusted sources? 
What level of access rights do they have on the user's system and data? 
What happens if a tool is compromised? For further discussion on dependencies, also see the [specific section](#rr-security-managing-dependencies).

**An application that is exposed to the internet on a server.**
See [Web Server Setup](#rr-webserver).
:::

Depending on what can go wrong, one needs to define **what to do about it**. 
Incorporating this early in the design process ensures that security is not an afterthought.

For the secure design of software, it is useful to be aware of and follow these security principles.

#### No security guarantee

No application or system is guaranteed to be protected from all attacks.
The goal of security is to make an attack as unattractive as possible, by increasing the hurdles for a successful attack, and by minimizing the reward of an attack. 
This principle also matters for [managing dependencies](#rr-security-managing-dependencies).

#### Least privilege and separation of duties

Least privilege means that users should only be given access to the resources they need for doing their job.
Separation of duties means that tasks and responsibilities are distributed across different roles, so that no single person has access to everything.

:::{hint} Examples
**Not sharing API keys.**
A team develops code that uses an API to collect information. 
Each team member uses their own API key that they store locally.
They make sure that they do not accidentally include their key in the shared codebase.

**Separating sensitive data from code.**
In the spirit of Open Science, a team shares their code publicly via GitHub repositories. 
Sensitive participant data is, however, only shared via institutionally approved services.

**Role-based access to databases.**
In a system that collects sensitive personal data from a survey, use role-based database access so that developers, users and administrators only see the data they need to see.
:::

#### Defense-in-depth

Securing a system across different layers reduces the risk of a successful attack: if one layer fails, other layers still stand and protect the asset. 

:::{hint} Example
To protect a data system, requiring users to log in gives one layer of protection.
Another layer comes from restricting which data a user can see, for instance by restricting access to certain columns.
:::


#### Zero trust

This principle assumes that all users, devices, and networks are untrusted and must be verified before they are processed further.

:::{hint} Example
When collecting survey data through a questionnaire, there is a risk that an attacker enters malicious answers that allow them to extract data from the survey database. 
This can be avoided by sanitization techniques.
:::

### Secure implementation

Implementation concerns building and deploying the software as well as managing the defects.

#### Documentation

Software development teams should discuss, agree upon, and, where appropriate, document threats, security techniques, and tools. 
This increases awareness among all contributors and helps them follow good practices.

For public codebases, a security policy can be added to the repository. 
The policy gives instructions on how to report a security vulnerability to the developers confidentially instead of via a public report [6]. 
This reduces the risk that the vulnerability is exploited by an attacker.

In 2026, GitHub has added an experimental [feature for private vulnerability reports](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/configure-for-a-repository).
These are enabled per repository and allow a user to report a security-related issue to the repository maintainers.


(rr-security-managing-dependencies)=
#### Managing dependencies

Tracking dependencies is important also from a security point of view because they can be an entry point for an attacker.

First, if a dependency has a vulnerability, all users (including the developers) are potentially exposed to it. 

Second, so-called *supply chain attacks* are deliberate attempts to inject malicious code into widely used packages. 
Such attacks aim to introduce hidden vulnerabilities into valuable target systems that rely on the compromised dependencies.
For example, in an incident from 2026, the `lite-llm` package contained code that extracts secrets such as passwords whenever Python is called.

Third, developer tools such as editors or editor plugins can also be compromised and hence form a security risk for the security of the developer's machine and their data.

Fourth, not only code and software, but also machine learning models are dependencies and can represent a threat. 
For instance, using the `pickle` module in Python to store and distribute machine learning model weights is vulnerable to arbitrary code execution. 
This is why the [`safetensors`](https://huggingface.co/docs/safetensors/index) format was introduced and should be used.

A few rules help reduce risks from dependencies.

**Be conscious about _dependencies_ and _developer tools_ you choose to use.**
This is about trade-offs:
On the one hand, don't reinvent the wheel; there are myriads of great open source tools that are there for you to use.
That means you do not need to build that functionality on your own!
On the other hand, be careful with dependencies that only add trivial or obscure functionality.

TODOs: fix the refs [8] and [7]; add Stefan's comments; 

**Obtain _dependencies_ and _developer tools_ from trusted sources.**
Choose providers that have an effective security policy in place for their content. 
For example, GitHub only performs minimal checks on repositories. 
Instead, for R, CRAN [8] has a thorough review process and strict guidelines.
For Python, while PyPI does not review software by default, it has a mechanism
for reporting and removing malware [7].
Download software such as VSCode, RStudio, conda-forge and git directly from the developers' websites.
Prefer software and packages that have been available for some time. This increases the likelihood that the community has not found any structural vulnerabilities or exposed the developer as being malicious.

**Prefer widely used existing frameworks and tools, especially those implementing core security features.**
They are likely more secure because they have been hardened "in the wild".

**Prefer software and packages that are still under active development and that don't rely on outdated dependencies.**
Outdated dependencies are more prone to security risks. 
Projects under active development have contributors that can fix newly emerging security vulnerabilities.

**Be mindful of the number of dependencies that are used in your project, including the ones used by the dependencies on their own.**
The more dependencies you use, the higher the chance that one of them might be compromised.
Consider checking for and removing dependencies that are no longer needed by your software.

**Keep dependencies up to date.**
This ensures that you and your users receive security fixes from dependencies.
To reduce exposure to supply chain attacks, consider reducing immediate upgrades to new versions: 
For instance, `uv` allows for specifying a time lag (for example, 1 week) for upgrading dependencies in deployed software ([dependency cooldowns](https://docs.astral.sh/uv/concepts/resolution/#dependency-cooldowns)). 
This gives maintainers of dependencies time to react.

**Regularly run vulnerability scans for your dependencies.**
For generic dependency checks, one can use [GitHub Dependabot](https://docs.github.com/en/code-security/tutorials/secure-your-dependencies/dependabot-quickstart).
For web applications, OWASP [Dependency-Check](https://devguide.owasp.org/en/05-implementation/02-dependencies/01-dependency-check/) can check dependencies for vulnerabilities.
For Python projects, dependencies can be checked with [`pip-audit`](https://github.com/pypa/pip-audit) or [`uv audit`](https://docs.astral.sh/uv/reference/cli/#uv-audit).

**Run security scans for files.**
For instance, untrusted files can be checked with [clamscan](https://docs.clamav.net/manual/Usage/Scanning.html).


## Ethics & Data Privacy

The present section touches on ethics and data privacy from a perspective of software design and development.
For more information on ethics and data privacy, check out these sections:
- [](#er-intro)
- [Research Ethics for Social Data](#er-social-data)
- [Research Ethics Committees Processes](#er-committees)
- [Law, Policy and Human Rights in Ethics](#er-law-policy)
- [Introduction to Data Hazards Project](#er-datahazardsintro)
- [Ethical Considerations when Choosing an Open Source Governance Model](#er-ethics-open-source-governance)


### Institutional Compliance & Project Design
Topics that cover the foundational steps taken before code is written, ensuring alignment with institutional policies and ethical standards. 
1. [Privacy and Security in Research Ethics Committees](#er-committees)
2. [Data Security and Project Planning](#pd-sdp)

### Data Privacy Strategies
The chapter [Data Privacy Strategies](#pd-sdpm-privacy) discusses specific strategies for keeping sensitive research data secure.

## Further Reading

The Application Security Verification Standard (@cuthbert_application_2025) is a list of application security requirements that architects, developers, testers, security professionals, tool vendors, and consumers can use to define, build, test, and verify secure applications.

The Open Worldwide Application Security Project (OWASP) is a nonprofit foundation that works to improve the security of software: @noauthor_devguide_nodate
It provides dedicated sections about security design and security principles with a secure product design cheat sheet:

- @noauthor_security_design_nodate
- @noauthor_security_principles_nodate
- @noauthor_secure_cheatsheet_nodate

In Github and similar services, you can give instructions for how to report a security vulnerability in your project by adding a security policy to your repository: @noauthor_github_security_policy_nodate.

PyPI and CRAN provide programming language-specific policies for Python and R packages respectively: @noauthor_pypi_reporting_nodate, @noauthor_cran_policy_nodate.
