# 42 Amman Discovery Piscine — Python Module 2

Four Python exercises that use conditional statements to compare numbers, check a password, and classify the result of a multiplication.

## Exercises

| Exercise | File | What it does |
| --- | --- | --- |
| 00 — Am I Null? | `module2/ex00/iszero.py` | Checks whether the entered number equals zero. |
| 01 — Am I Negative? | `module2/ex01/isneg.py` | Classifies the entered number as positive, negative, or zero. |
| 02 — Passwords | `module2/ex02/password.py` | Grants access when the input exactly matches the exercise password. |
| 03 — Multiplication | `module2/ex03/mult.py` | Reads two numbers, displays the product, and classifies it by sign. |

## Run and test

The scripts require Python 3. After placing the `discovery_piscine` folder in your home directory, open Bash and run the following commands.

```bash
cd ~/discovery_piscine/module2
chmod +x ex00/iszero.py ex01/isneg.py ex02/password.py ex03/mult.py
```

Run a script directly, such as `./ex00/iszero.py`, to enter values interactively. The examples below use `printf` to pass the same input automatically.

### Exercise 00 — Am I Null?

```bash
printf '42\n' | ./ex00/iszero.py
printf '0\n' | ./ex00/iszero.py
```

Expected output

```text
This number is different from zero.
This number is equal to zero.
```

### Exercise 01 — Am I Negative?

```bash
printf '42\n' | ./ex01/isneg.py
printf '%s\n' '-42' | ./ex01/isneg.py
printf '0\n' | ./ex01/isneg.py
```

Expected output

```text
This number is positive.
This number is negative.
This number is both positive and negative.
```

### Exercise 02 — Passwords

```bash
printf '1234\n' | ./ex02/password.py
printf '%s\n' 'Python is awesome' | ./ex02/password.py
```

Expected output

```text
ACCESS DENIED
ACCESS GRANTED
```

### Exercise 03 — Multiplication

```bash
printf '%s\n' '42' '42' | ./ex03/mult.py
printf '%s\n' '78' '-1' | ./ex03/mult.py
printf '%s\n' '72' '0' | ./ex03/mult.py
```

Expected output

```text
Enter the first number:
Enter the second number:
42 x 42 = 1764
The result is positive.
Enter the first number:
Enter the second number:
78 x -1 = -78
The result is negative.
Enter the first number:
Enter the second number:
72 x 0 = 0
The result is positive and negative.
```

## Submission

Keep each exercise script in its assigned directory under `~/discovery_piscine/module2`. Keep this README at the root of your GitHub repository and keep the submission directory limited to the requested scripts.
