# Evolution of Computer Languages & Programming

**Created by Dr. Alireza Kamali Dehkordi**

An animated, narrated visual breakdown illustrating how early computing evolved at the hardware level and how modern compilers translate human-readable code into CPU silicon execution.

## Watch the Narrated Animation

https://github.com/user-attachments/assets/cbe4e20d-d7c8-4fd2-9a7f-f41a4cbfb2ba




## What This Animation Covers
* **Act I — Early Hardware Execution:** How punch cards used mechanical brushes to complete electrical circuits (`1`s and `0`s) and how ENIAC required physically routing coaxial patch cables between accumulator units.
* **Act II — Modern Compiler & CPU Pipeline:** Tracing `x = 5 + 3` from source code and Abstract Syntax Tree (AST) down to x86-64 assembly (`MOV`, `ADD`), binary machine code, and live CPU register/ALU execution across clock cycles.

## How to Run Locally

1. Install the required Python libraries:
   ```bash
   pip install numpy matplotlib opencv-python pyttsx3 av
   ```
2. Run the script to generate the video and voiceover:
   ```bash
   python movie.py
   ```
