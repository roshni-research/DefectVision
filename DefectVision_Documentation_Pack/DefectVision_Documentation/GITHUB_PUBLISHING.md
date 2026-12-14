# Publish DefectVision to GitHub (Windows)

## Before publishing

1.  Put `README.md`, `.gitignore`, and the `docs/` folder into the same
    project folder as `app.py`.
2.  Confirm that the checkpoint filename referenced by `app.py` exists.
3.  Keep `requirements.txt` and the model checkpoint needed to run the
    app.
4.  Do not upload the full NEU-DET dataset.
5.  Check GitHub's current file-size limits before committing model
    weights. If the checkpoint is too large, use Git LFS or a GitHub
    Release asset and document how to obtain it.

## Create a repository

1.  Sign in to GitHub.
2.  Create a new repository named `DefectVision`.
3.  Set it to Public if you want recruiters to view it, or Private while
    you are still preparing it.
4.  Do not initialize it with a README if you already have a local
    README.

## Push from Command Prompt

Open Command Prompt in the project folder (the folder containing
`app.py`) and run:

``` cmd
git --version
```

If Git is installed, continue:

``` cmd
git init
git add .
git status
```

Carefully inspect `git status`. Make sure the dataset, ZIP files,
virtual environment, and secrets are not included.

Then:

``` cmd
git commit -m "Add DefectVision surface defect classification project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/DefectVision.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. If Git asks you to
authenticate, complete the browser sign-in flow.

If `git remote add origin` says the remote already exists, inspect it
with:

``` cmd
git remote -v
```

Do not publish credentials, API keys, private data, or the full dataset.
