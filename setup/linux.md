---
title: Linux and gcc
description: What Experiments 9 to 11 need to compile and run C programs on Linux.
order: 8
outline: deep
---

# Linux and gcc

Experiments 9, 10 and 11 are C programs that run on Linux. The lab PCs already have everything on this page. To work at home, use a Linux installation, a virtual machine or WSL on Windows.

## 1. What you need

| Item | Notes |
| --- | --- |
| Linux shell | Any distribution. The commands below are the ones the manuals use. |
| `gcc` | The C compiler. On Ubuntu or Debian, install it with `sudo apt install build-essential`. |
| A text editor | `nano`, `gedit`, VS Code, or any editor you like. |
| `man` pages | Read about a function with `man pipe`, `man 2 fork` and so on. |

Check that the compiler works:

```sh
gcc --version
```

## 2. Compile and run

Save a program as `example.c`, then:

```sh
gcc example.c -o example
./example
```

| Task | Command |
| --- | --- |
| Compile with debug symbols, for a debugger | `gcc -g example.c -o example` |
| Run in the background | `./example &` |
| Link the pthread library, for the thread programs of Experiment 11 | `gcc example.c -o example -lpthread` |

## 3. Commands the manuals use

| Command | What it does |
| --- | --- |
| `ps -ef` | List all processes, with the PID and the parent PID (PPID). |
| `ps -ef \| grep name` | Show only the processes whose line contains `name`. |
| `kill PID` | Send SIGTERM to the process. |
| `kill -9 PID` | Send SIGKILL, which cannot be caught. Use it only when `kill PID` fails. |
| `kill -USR2 PID` | Send a named signal. `kill -l` lists all signal names. |
| `ipcs` | List the message queues, semaphores and shared memory segments that exist. |
| `ipcrm` | Remove a message queue (`-q`), semaphore (`-s`) or shared memory segment (`-m`). `man ipcrm` lists the other options. |
| `ls`, `cat`, `man` | List files, print a file, read the manual. |

Press <kbd>Ctrl</kbd>+<kbd>C</kbd> to stop a program in the foreground. Open a second terminal when an experiment tells you to signal a process from "a different terminal".

::: tip
Many of the lab programs loop forever. Before you leave, run `ps -ef` and `kill` anything you started.
:::
