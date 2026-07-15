# Public website

The static website publishes the project status, evidence, decisions, documents and contribution routes. It clearly states Vericorvia's independent status and research maturity.

Public deployment: [https://kubrick06010.github.io/Vericorvia/](https://kubrick06010.github.io/Vericorvia/)

GitHub Actions deploys the `website/` directory after relevant changes reach `main`.

## Preview locally

From the repository root:

```bash
python3 -m http.server 8000
```

Then open `http://localhost:8000/website/`.

The visual specification and generated concept are stored in `DESIGN.md` and `design-concept.png`.
