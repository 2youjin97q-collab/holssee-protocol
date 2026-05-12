# Holssee Protocol Web Deploy

This game is a Pygame project. To publish it on the web, build it with
`pygbag`, then upload the generated `build/web` folder to a static hosting
service such as GitHub Pages, Netlify, Vercel, or itch.io.

## 1. Install the web build tools

```bash
python -m pip install -r requirements.txt
```

## 2. Test in a browser locally

Run this command from the parent folder of this project:

```bash
python -m pygbag holssee_protocol_project_v0.1
```

Then open:

```text
http://localhost:8000
```

The first browser load can take some time because Python and Pygame are loaded
through WebAssembly.

## 3. Build static web files

Run this command from the parent folder of this project:

```bash
python -m pygbag --build holssee_protocol_project_v0.1
```

The publishable files will be created here:

```text
holssee_protocol_project_v0.1/build/web
```

## 4. Publish with GitHub Pages

This repository includes a GitHub Actions workflow at
`.github/workflows/pages.yml`. When code is pushed to the `main` branch,
GitHub will install the dependencies, run the web build, and deploy the
generated `build/web` folder to GitHub Pages.

In the GitHub repository, open:

```text
Settings > Pages > Build and deployment
```

Set the source to:

```text
GitHub Actions
```

Then push to `main`.

For itch.io:

```bash
python -m pygbag --archive holssee_protocol_project_v0.1
```

Then upload the generated web archive.
