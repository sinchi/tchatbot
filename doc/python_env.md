# Python 3.11 development environment

This project requires Python 3.11, as specified in the `Pipfile`. The steps
below create a virtual environment in the project directory and install the
project dependencies from that file.

## 1. Install the prerequisites

Install Python 3.11 and [Pipenv](https://pipenv.pypa.io/en/latest/). For example,
on macOS with Homebrew and pipx:

```sh
brew install python@3.11 pipx
pipx ensurepath
pipx install pipenv
```

Open a new terminal if `pipx ensurepath` updates your `PATH`. On other operating
systems, install Python 3.11 and Pipenv using the package manager or instructions
for that platform.

Confirm both commands are available:

```sh
python3.11 --version
pipenv --version
```

## 2. Create the environment and install dependencies

Run these commands from the project root (the directory containing `Pipfile`):

```sh
export PIPENV_VENV_IN_PROJECT=1
pipenv --python 3.11
pipenv install
```

`PIPENV_VENV_IN_PROJECT=1` tells Pipenv to put the virtual environment in
`.venv/`. `pipenv install` installs the dependencies listed in `Pipfile` and
creates or updates `Pipfile.lock`.

## 3. Use and verify the environment

Activate the environment for the current shell:

```sh
pipenv shell
python --version
```

The version should report Python 3.11. To run a command without activating the
shell, prefix it with `pipenv run`, for example:

```sh
pipenv run python --version
```

To leave an activated environment, run `exit`. The `.venv/` directory is local
to your machine; recreate it with the steps above when needed.
