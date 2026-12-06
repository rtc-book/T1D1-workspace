# T1D1 workspace

The workspace for programming the myRIO-1900 with the T1 board (target T1a) in *Real-Time Computing*. This branch, D1a.2, is for the D1a.2 development container in VS Code. To set it up, follow the [D1a setup guide](https://github.com/rtc-book/D1a/blob/D1a.2/docs/setup.md).

| Folder | Contents |
|---|---|
| `lab0` to `lab8` | One folder per lab, each with `main.c` and a `Makefile` |
| `hello-world`, `debug-demo` | Example programs |
| `sandbox` | A program that runs on this computer instead of the board, for trying out C |
| `T1` | The T1 library: its headers and `lib/libT1.a` |
| `C_Support` | NI's C support files for the myRIO, and their documentation |
| `.devcontainer`, `.vscode` | Settings for the container and for VS Code |

Each lab builds into its own `build` folder. To make a new program, copy a lab folder and rename it. To make another program that runs on this computer, copy `sandbox`.
