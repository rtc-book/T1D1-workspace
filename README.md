# T1D1 workspace

The workspace for programming the myRIO-1900 with the T1 board (target T1a) in *Real-Time Computing*. This branch, D1a.2, is for the D1a.2 development container in VS Code. To set it up, follow the [D1a setup guide](https://github.com/rtc-book/D1a/blob/D1a.2/docs/setup.md).

| Folder | Contents |
|---|---|
| `labs` | The course's programs: `lab0` to `lab8`, the examples `hello-world` and `debug-demo`, and `sandbox`, a program that runs on this computer instead of the board. Don't edit these. |
| `lab0`, `sandbox`, ... | Your own copies of the programs in `labs`, to work in. When the container starts, each program you don't have yet is copied from `labs`. |
| `T1` | The T1 library: its headers and `lib/libT1.a` |
| `C_Support` | NI's C support files for the myRIO, and their documentation |
| `.devcontainer`, `.vscode` | Settings for the container and for VS Code |

The course updates `labs`, `T1`, `C_Support` and the settings during the term. Each time the container starts, `rtcbook update` gets the course's latest files, and the task **RTC Book: update the workspace** does the same. Your own folders are never changed: git ignores everything at the top of the workspace except the course's folders. When the course changes a program you already have, `rtcbook update` says so, and `rtcbook lab lab3 --fresh` moves your `lab3` to `lab3-previous` and copies the course's version.

Each program builds into its own `build` folder. To make a new program, copy one of your folders and rename it.
