# Technical white paper

The first research draft is available in [WhitePaper.md](WhitePaper.md). Its scope includes the current European architecture, use cases, requirements for a possible relationship model, API decision criteria, mappings to existing standards, security, privacy, governance, ERP and bank compatibility, international comparison, cost evidence and an implementation roadmap.

No architectural claim in the white paper should precede the corresponding evidence record. Chapters describing data or APIs remain requirements and decision criteria—not a normative Vericorvia design—until the research gate is passed.

The review edition compiles that narrative with its versioned evidence and pilot annexes into a reproducible 56-page dossier:

- [Compilation manifest](Compiled_Edition.md)
- [Technical White Paper PDF](../output/pdf/Vericorvia_Technical_White_Paper.pdf)

Regenerate it after installing `requirements-docs.txt`:

```bash
python3 scripts/render_whitepaper.py
```

The compiled edition is non-normative. Its page count does not imply that the empirical H0-H3 gate has passed.
