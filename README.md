# T1D1 workspace

The workspace for programming the myRIO-1900 with the T1 board (target T1a) in *Real-Time Computing*, for the D1a.2 development container in VS Code.

## Get it with the extension

Follow the [D1a setup guide](https://rtcbook.org/d1a-setup). It covers installing Docker, VS Code and the RTC Book D1a Link extension, and opening this workspace in the container.

## Layout

| Folder | Contents |
|---|---|
| `course-originals` | The course's programs: `lab0` to `lab8`, the examples `hello-world` and `debug-demo`, `sandbox`, a program that runs on this computer instead of the board, and `python-example`, a Python example. `hello-world` runs on this computer too: `myrio run hello-world` prints `myrio: running hello-world on this computer`. VS Code opens these read-only. |
| `lab0`, `sandbox`, ... | Your own copies of the programs in `course-originals`, to work in. When the container starts, each program you don't have yet is copied from `course-originals`. `python-example` has no Makefile: it stays in `course-originals` and isn't copied. |
| `T1` | The T1 library: its headers and `lib/libT1.a` |
| `C_Support` | NI's C support files for the myRIO, and their documentation |
| `.devcontainer`, `.vscode` | Settings for the container and for VS Code |

Each program builds into its own `build` folder. To make a new program, copy one of your folders and rename it.

## Without a board: the T1a twin

The T1a twin is a simulated target system in the development container. It runs the same programs as the myRIO, with a simulated display, keypad, motor, function generator and oscilloscope. Run the task **RTC Book: use the T1a twin**, then run and debug the labs as usual. The twin's panel opens in a tab, which can be dragged to the side of the code. It is also at the address the terminal shows, http://localhost:4770. To use the board again, run the task **RTC Book: use the myRIO**. The [book's appendix](https://rtcbook.org/t1a-twin) describes the twin and what it doesn't simulate.

## Python

The container has Python for the analysis and design work, with control, numpy, scipy and matplotlib. Open `course-originals/python-example/root_locus.py` and click Run Cell. Setup and more are at https://rtcbook.org/python-setup.

## Updates

The course updates `course-originals`, `T1`, `C_Support` and the settings during the term. Each time the container starts, `rtcbook update` gets the course's latest files, and the task **RTC Book: update the workspace** does the same. Your own folders are not changed.

When the course changes a program you already have, `rtcbook update` says so. To start a program over from the course's version, run `rtcbook lab lab3 --fresh`. It moves your `lab3` to `lab3-previous` and copies the course's version.

To get your own work back from a repository on GitHub, run the task **RTC Book: get my work from GitHub**.
