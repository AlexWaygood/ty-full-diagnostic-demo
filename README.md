# ty full diagnostic demo

This repository contains type errors chosen to produce rich, multi-span ty diagnostics. It launches a local checkout of ty-vscode in a VS Code Extension Development Host and configures that extension to use a locally built ty binary.

## Required directory layout

Clone this repository, the Ruff repository (which contains ty), and ty-vscode as sibling directories with these exact names:

```text
parent-directory/
├── ruff/
│   └── target/debug/ty
├── ty-full-diagnostic-demo/
└── ty-vscode/
    └── dist/extension.js
```

The launch configuration expects the ty-vscode checkout at `../ty-vscode`, relative to this repository. The demo workspace expects the ty binary at `../ruff/target/debug/ty` (`../ruff/target/debug/ty.exe` on Windows).

At the time of writing, the required changes are on the `alex/full-compiler-diagnostic` branch in both Ruff and ty-vscode. The demo will still show ordinary ty diagnostics if either checkout is on another branch, but the **Click for full diagnostic** link will be missing. Check out the feature branch and build both projects before opening the demo:

```console
cd ../ruff
git switch alex/full-compiler-diagnostic
cargo build --bin ty

cd ../ty-vscode
git switch alex/full-compiler-diagnostic
npm install
npm run compile
```

## Run the demo

1. Close any VS Code window that currently has this demo directory open.
2. Open `ty-extension-development.code-workspace` in VS Code and trust the workspace. This ordinary parent window intentionally contains only the `launcher` folder and should be titled **ty-extension-development (Workspace)**.
3. Open **Run and Debug** and launch **Open demo with local ty extension**. It is the workspace's only launch configuration, so Fn+F5 will launch it directly. On macOS, use the green **Start Debugging** button if F5 or Fn+F5 invokes dictation instead.
4. In the new window titled **Extension Development Host**, confirm that the demo Python files are visible.
5. Open a Python file and hover over a range with a diagnostic. Click **Click for full diagnostic** in the diagnostic hover.

The parent workspace contains only the `launcher` folder. This is intentional: VS Code will not open the same folder in both a normal window and an Extension Development Host, which leaves the Development Host empty if it is launched directly from the demo directory.

## Run ty in the terminal

To see the same diagnostics in the terminal:

```console
../ruff/target/debug/ty check .
```

On Windows, run `../ruff/target/debug/ty.exe check .` instead.
