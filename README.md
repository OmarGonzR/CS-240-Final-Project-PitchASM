# PitchASM

PitchASM is a 13-instruction soccer scoreboard language for MARS LE. This Route 1 project runs two assembly programs: one counts successful penalties, and another calculates the home team's league points from a final score.

## Run the two demonstrations

Unzip or clone the project. Open a terminal in the folder containing this README and PitchASM.jar. Check that Java 17 or newer is installed with `java -version`. The prebuilt JAR runs directly.

    java -jar PitchASM.jar examples/shootout.asm

Enter five values, pressing Return after each one. A 1 is a goal, and a 0 is a miss. With 1, 0, 1, 1, 0, the program prints 3.

    java -jar PitchASM.jar examples/match_points.asm

The program reads its starting scores from the first two set instructions in its source. The supplied 2–2 match prints 1 home point. To try a different score, edit those two constants (each 0 through 32767), save the file and run the command again. A home win gives 3 points and a home loss gives 0. The JAR assembles the .asm file each time.

| Demo | Input | Expected stdout | Actual stdout | Exit |
| --- | --- | --- | --- | --- |
| Five penalties | 1, 0, 1, 1, 0, one line each | 3 | 3 | 0 |
| Home league points | Home 2, away 2, in the source | 1 | 1 | 0 |

Each output is one decimal number followed by a newline. To reproduce both comparisons automatically:

    python3 demo.py

## Build and test

Running the scripts requires Python 3.8+ (standard library only). On Windows, `py` can replace `python3`. Rebuilding requires a full JDK 17+ on PATH. The vendor runtime is included for offline builds.

    python3 build.py
    python3 -m unittest discover -s tests -v

The submitted build passed 28 automated tests. The complete per-test log is in [results/test_results.txt](results/test_results.txt). The actual demo transcript is in [results/demo_runs.txt](results/demo_runs.txt).

| Test group | Count | Examples |
| --- | ---: | --- |
| Original project contracts | 5 | Home goal, countdown, five kicks, invalid kick, missing label |
| Instruction and error behavior | 17 | Both branch paths, bitwise AND, signed limits, memory slot 31, all 13 machine encodings, malformed input |
| Match points | 6 | Home win/loss, scoring draw, goalless draw, home and away clean sheets |

## Inspect the code

- [src/PitchASM.java](src/PitchASM.java) defines the 13 operations, their encodings and their effects.
- [src/PitchMain.java](src/PitchMain.java) selects the extension and launches MARS LE.
- [examples/shootout.asm](examples/shootout.asm) loops over kicks. [examples/match_points.asm](examples/match_points.asm) compares scores by removing one goal from each side until at least one side reaches zero. The original scoreboard and stoppage examples are included too.
- [docs/PitchASM_Specification.pdf](docs/PitchASM_Specification.pdf) documents the registers, memory, syntax and machine encodings.
- [build.py](build.py) packages the Java extension with the MARS LE runtime. [demo.py](demo.py) checks expected output against the actual program output.

## Credits

The project uses [MARS LE](https://github.com/johnaedelman/MARS-LE/tree/79096cc97213408265b44637f07f69ac01a680b9), an extension of MARS. The pinned upstream binary is vendor/Mars.jar. See [MARSlicense.txt](MARSlicense.txt) for the copyright and permission notice. The Part I PitchASM specification is the design reference. OpenAI ChatGPT/Codex assisted with code, tests and documentation.
