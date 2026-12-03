(rr-secure-development)=
# Secure Software Development

The principles of security can also be applied to the development and 
collaboration workflow.

Defense in depth
: When working with ssh keys, protecting them with a password prevents other actors from using them in case they manage to steal them.
When working in a bigger team on data in a shared file system, using access control policies ensures that users can only read/modify/execute the files need. 

Least privilege
: When working with multiple developers, only allowing core maintainers to make releases reduces the risk that untrusted actors can inject malware and distribute it.

## Security in research and software development in the _Turing Way_

The book covers specific aspects related to secure code development.

### Secure Code Development & Quality Assurance 

Topics covering the active development phase, where code quality, input/output sanitation, 
and configuration formats are strictly evaluated. 

1. [Static code analysis](#rr-code-quality-advantages) can help meet certain security standards.
2. Opening untrusted YAML files is a [security risk](#rr-renv-yaml-security).
3. Code review should consider security [in general](#rr-checklist-for-code-review:security) and for [new code](#rr-checklist-for-code-review:security-new-code).
4. [](#rr-vcs-workflow-signing-commits) ensures integrity of software contributions.


### Sensitive Data and use of Third-party platforms/Services

Topics focusing on securing the inputs of your research, tracking data gathering responsibly, 
and keeping sensitive files safe. 

1. When choosing and working with [Electronic Lab Notebooks](#rr-rdm-elns), be aware of the data security they provide.
2. Sensitive data, such as passwords and API tokens, [should not be committed to public repositories](#pd-sdpw-sensitive-files). 

It is essential to understand the security implications of the third-party platforms and services 
used in your research software workflows. For instance, the University of Sheffield provides an 
excellent example of this with their security guidelines for GitHub Organizations [(RSE Sheffield Infrastructure Guidelines)](https://rse.shef.ac.uk/blog/2026-01-30-github-organisations/). Check if your organization has similar guidelines. 

