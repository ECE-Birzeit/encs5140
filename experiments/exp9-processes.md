---
title: "Multiprocessing, Part 1: Processes, Signals and Pipes"
short: Processes, Signals and Pipes
description: Create, inspect and kill Linux processes, catch signals, and pass data between processes with pipes.
part: "RTOS and Multiprocessing Module"
outline: deep
---

# Multiprocessing, Part 1: Processes, Signals and Pipes

Controlling an embedded system often means running several tasks at the same time. This lab introduces the main ideas on Linux: how to create and manage processes, how a process reacts to signals, and how processes send data to each other through pipes.

## Objectives

- Create and manage processes in a multi-tasking environment.
- Set up communication between different tasks.
- Learn and implement control algorithms for embedded systems in software, in a multi-tasking environment.

## Tools required

| Item | Notes |
| --- | --- |
| Linux PC | See [Linux and gcc](/setup/linux). |
| `gcc` and a text editor | To write, compile and run the C programs. |
| Two terminal windows | One runs a program, the other sends it signals. |

::: info Prerequisites
Review your ENCS538 notes (Real-Time Applications and Embedded Systems) on:

- The Unix/Linux file system.
- C programming techniques.
- Process creation, process ID and parent process ID.
- Ending a process and waiting on a process.
- The system calls `exec`, `execl`, `execlp`, `system` and `fork`.
- Signals and the signal-management calls.
- Simple communication between processes: lock files, signals, pipes and FIFOs.
- Better techniques: pipes, FIFOs, message queues, semaphores and shared memory.
- The commands `ls`, `ps` and `kill`.
:::

## Background

### Process creation

A process is the basic unit to which the system gives resources. Each process has its own address space and, usually, one thread of control. A process runs a program. Several processes can run the same program, but each has its own copy and runs it independently.

Processes form a hierarchy. Each process has a parent, which explicitly created it. The processes a parent creates are its children. A child inherits many attributes from its parent.

Each process has a unique process ID (PID), assigned when it is created. A process ends when its termination is reported to its parent. Then all its resources, including its PID, are freed.

A process is created with the `fork()` system call. The child is a copy of the parent, except that it has its own PID.

After the fork, parent and child both keep running. A child continues with the same program, at the point where `fork()` returns. Use the return value of `fork()` to tell whether the code is running in the parent or in the child.

To make the parent wait for a child, call `wait()` or `waitpid()` explicitly after the fork. They also tell the parent why the child ended, for example its exit status.

When a child ends, its parent is told so it can react. A child that has ended but whose parent has not yet collected its return code is a **zombie** process. If a parent ends before its child, the child is an **orphan**. The original `init` process (PID 1) adopts it.

### File execution

A child can run another program with one of the `exec` functions (see Appendix A). The program a process is running is its **process image**. Starting a new program makes the process forget its old image. When the new program exits, the process exits too. It does not return to the old image.

`exec` replaces the contents of memory and copies only the argument and environment strings to new locations. Many other attributes stay the same:

- The process ID and the parent process ID.
- Session and process-group membership.
- Real user ID and group ID, and supplementary group IDs.
- Current working directory and root directory. (On the GNU system the root directory is not copied when a setuid program runs. The system default is used.)
- File mode creation mask.
- Process signal mask.
- Pending signals.
- Elapsed processor time of the process.

### Signals

Programs must sometimes handle unexpected events, such as:

- A floating-point error.
- A power failure.
- An alarm clock "ring".
- The death of a child process.
- A termination request from the user (Ctrl-C).
- A suspend request from the user (Ctrl-Z).

These events interrupt the normal flow of a program, so they are also called interrupts. When Unix detects one, it sends the process a **signal**. The kernel is not the only sender. Any process can send a signal to another, if it has permission.

A program can ignore a signal or handle it with its own function, called a **signal handler**. The process then suspends what it was doing, runs the handler, and resumes when the handler finishes.

Every signal type has a handler. All signals have default handlers, which you can replace with your own. The default usually ends the process or ignores the signal, but not always.

Signals can come from another process, from the kernel, or from devices such as terminals. The keys Ctrl-C, Ctrl-Z, Ctrl-S and Ctrl-Q all generate signals for the foreground process. The kernel delivers signals when a process is rescheduled, put to sleep, or returning to user mode after a system call.

### Pipes

Pipes are the oldest form of Unix inter-process communication (IPC), and every Unix system has them. They have two limitations:

1. They have historically been half duplex: data flows in one direction only. Some systems provide full-duplex pipes, but for portability never assume it.
2. They work only between processes that share a common ancestor. Normally one process creates the pipe, calls `fork`, and the parent and child use the pipe.

Despite this, half-duplex pipes are the most common form of IPC. When you type a pipeline in the shell, the shell starts one process per command. It joins the standard output of each to the standard input of the next with a pipe.

A pipe is created with the `pipe` function:

```c
#include <unistd.h>

int pipe(int filedes[2]); // Returns: 0 if OK, -1 on error
```

It returns two file descriptors. `filedes[0]` is open for reading and `filedes[1]` is open for writing. What you write to `filedes[1]` is what you read from `filedes[0]`.

Some systems implement pipes with Unix domain sockets (4.3BSD, 4.4BSD, Mac OS X 10.3). These sockets are full duplex by default, but those systems restrict them to half duplex for pipes. POSIX.1 allows full-duplex pipes. On such systems both `filedes[0]` and `filedes[1]` are open for reading and writing.

Figure 1 shows two ways to picture a half-duplex pipe. The left half shows the two ends joined inside one process. The right half shows that the data flows through the kernel.

![A pipe drawn two ways: both ends in one user process, and the data passing through the kernel](/images/exp9/pipe-single-process.png)

*Figure 1*

#### Fork and a pipe

A pipe in a single process is almost useless. Normally a process calls `pipe`, then `fork`, which makes an IPC channel from parent to child or the other way round. Figure 2 shows this.

Before the fork, the process holds the two ends of the pipe:

![The two ends of a pipe, pfd[1] for writing and pfd[0] for reading](/images/exp9/pipe-before-fork.png)

After the fork:

![Parent and child each hold both ends of the same pipe in the kernel](/images/exp9/pipe-after-fork.png)

*Figure 2*

This gives two read ends and two write ends. The read end stays open until both read ends are closed. The write end stays open until both write ends are closed. Either process can write to the pipe and either can read from it. You cannot tell which process gets which data.

To send data from parent to child, the parent closes its read end and writes to the other end. The child closes its write end and reads from the other end. This is a simple one-way pipeline again, as in Figure 3.

![Parent holding only fd[1] and child holding only fd[0], joined by the pipe](/images/exp9/pipe-parent-to-child.png)

*Figure 3*

## Procedure

Compile each program with `gcc name.c -o name` and run it with `./name`.

### Part A: Process creation and termination

This part creates processes, finds them with `ps`, kills them, and replaces a process image with `exec`.

**create.c** prints its own PID and its parent's PID, then loops forever. `getpid()` returns the process ID and `getppid()` returns the parent process ID.

<<< @/snippets/exp9/create.c{c}

**fork1.c** creates five children. Each child prints its PID and loops forever. The parent loops forever after the last fork.

<<< @/snippets/exp9/fork1.c{c}

**exec1.c** runs the `cat` utility through an `exec` call.

<<< @/snippets/exp9/exec1.c{c}

1. Type `create.c` in a text editor, compile it with `gcc` to make the executable `create`, and run it. Note `getpid()` and `getppid()`.
2. Run `ps -ef` and check that the process is active. Note that its parent ID is the PID of the shell window where you started it.
3. Stop the process with `kill PID`. Replace `PID` with the process ID you saw.
4. Run `ps -ef` again and check that the process is gone.
5. Type `fork1.c`, compile it to make `fork1`, and run it in the background:

   ```sh
   ./fork1 &
   ```

6. Run `ps -ef` and count how many active processes are named `fork1`. Use the PPID column to find the parent.
7. Stop the parent `fork1` with `kill PID`. Note the new parent ID of the children.
8. Stop all the `fork1` processes with `kill PID`, as before.
9. Type `exec1.c`, compile it to make `exec1`, and run it.
10. Run `exec1` with any text file as its argument.
11. Explain the main difference between the `fork` and `exec` calls.

**To-do:** the lab instructor gives this one in the lab, based on the material in this part.

<Checklist id="partA" title="Part A checklist">

- Does `ps -ef` show `create` with the shell as its parent?
- Can you find the parent among the `fork1` processes using the PPID?
- Did the children get a new parent ID after you killed the parent?
- Does `exec1` print the contents of the file you gave it?

</Checklist>

### Part B: Inter-process communication

This part covers two ways processes interact: signals and pipes.

#### Signals

**signals1.c** catches SIGINT and SIGQUIT and prints the signal number.

<<< @/snippets/exp9/signals1.c{c}

**signals2.c** holds SIGUSR1 and catches SIGUSR2. The handler for SIGUSR2 releases SIGUSR1.

<<< @/snippets/exp9/signals2.c{c}

**alarm.c** sets an alarm (SIGALRM) every second and counts the rings.

<<< @/snippets/exp9/alarm.c{c}

1. Run `man sigset`, `man sighold`, `man sigrelse`, `man sigpause` and `man sigignore`. Check what these functions do.
2. Look up the signal types SIGABRT (6), SIGALRM (14), SIGKILL (9), SIGQUIT (3), SIGINT (2), SIGUSR1 and SIGUSR2. Run `kill -l` to see the others.
3. Compare the `kill` command you type in a terminal with the function `kill(pid, sig)` you call from C. The function sends a signal to a process or a group of processes.
4. Type `signals1.c`.
5. Compile `signals1.c` with `gcc` to make `signals1`, and run it.
6. Send SIGINT and SIGQUIT to the `signals1` process by pressing Ctrl-C and Ctrl-\\.
7. Type `signals2.c`.
8. Compile `signals2.c` to make `signals2`, and run it.
9. In a different terminal, run `kill -USR2 pid` and check the output of the process. Replace `pid` with the real PID.
10. Note that SIGKILL and SIGSTOP cannot be ignored or held.
11. Type `alarm.c`, compile it to make `alarm`, and run it.
12. Check that you have made a timer that updates once every second.

**To-do:** the lab instructor gives this one in the lab, based on the material in this section.

<Checklist id="partB-signals" title="Signals checklist">

- Does `signals1` print the signal number when you press Ctrl-C, and keep running?
- Does `signals1` exit when you press Ctrl-\\?
- Does `signals2` react to `kill -USR2` and print that SIGUSR1 is released?
- Does `alarm` print an increasing `val` once a second?

</Checklist>

#### Pipes

**pipe1.c** makes a pipe, forks, and sends the command-line argument from the parent to the child.

<<< @/snippets/exp9/pipe1.c{c}

**popen1.c** runs two commands with `popen` and copies the output of the first into the input of the second.

<<< @/snippets/exp9/popen1.c{c}

1. Run `man pipe`, `man popen`, `man pclose`, `man read`, `man write` and `man close`. Check what these functions do.
2. Run this command, where `anyProcess` is any process active on your system:

   ```sh
   ps -ef | grep anyProcess
   ```

   Compare its output with the output of:

   ```sh
   ps -ef
   ```

   The symbol `|` is a pipe. Explain briefly how it works.
3. Type `pipe1.c`. It forks a parent and a child and sets up a communication channel through a pipe.
4. Compile `pipe1.c` to make `pipe1`, and run it with a message as its argument.
5. Explain how the parent and child communicated.
6. Type `popen1.c`.
7. Compile `popen1.c` to make `popen1`. Run:

   ```sh
   ./popen1 "cat popen1.c" "grep include"
   ```

   Explain the output.
8. Run:

   ```sh
   cat popen1.c | grep include
   ```

   Compare its output with the output of step 7.

**To-do:** the lab instructor gives this one in the lab, based on the material in this section.

<Checklist id="partB-pipes" title="Pipes checklist">

- Does `ps -ef | grep anyProcess` show fewer lines than `ps -ef`?
- Can you see both the "sent by parent" and "received by child" messages from `pipe1`?
- Does `popen1` print the same lines as `cat popen1.c | grep include`?

</Checklist>

## More example programs

The lab folder has more programs that the procedure above does not mention. They are listed here in the order the instructor's `readme.txt` gives. Open one to see the code.

- `process_parent_id.c`: another version of `create.c`. It prints the PID and parent PID, then loops.

  ::: details process_parent_id.c

  <<< @/snippets/exp9/process_parent_id.c{c}

  :::

- `fork.c`: forks one child and shows that the child's copy of a global variable is not changed by the parent.

  ::: details fork.c

  <<< @/snippets/exp9/fork.c{c}

  :::

- `zombie.c`: the child exits while the parent sleeps for 30 seconds. Run `ps -ef` meanwhile to see the zombie.

  ::: details zombie.c

  <<< @/snippets/exp9/zombie.c{c}

  :::

- `orphan.c`: the parent exits before the child, so the child gets a new parent ID.

  ::: details orphan.c

  <<< @/snippets/exp9/orphan.c{c}

  :::

- `multiple_fork.c`: forks inside a loop of three, so every process prints its PID (eight processes in all).

  ::: details multiple_fork.c

  <<< @/snippets/exp9/multiple_fork.c{c}

  :::

- `wait_ex.c`: the parent uses `wait()` to get the child's return status.

  ::: details wait_ex.c

  <<< @/snippets/exp9/wait_ex.c{c}

  :::

- `waitpid_ex.c`: the parent uses `waitpid()` to collect the exit status of five children one by one.

  ::: details waitpid_ex.c

  <<< @/snippets/exp9/waitpid_ex.c{c}

  :::

- `args_and_execlp.c`: another version of `exec1.c`, with comments on the `execlp` arguments.

  ::: details args_and_execlp.c

  <<< @/snippets/exp9/args_and_execlp.c{c}

  :::

- `signal.c`: counts how many times Ctrl-C is pressed, and prints the count when you press Enter.

  ::: details signal.c

  <<< @/snippets/exp9/signal.c{c}

  :::

- `signal_parent.c` and `signal_child.c`: the parent starts the child with `execl` and sends it SIGUSR1 with `kill()`. Compile the child to `signal_child` first.

  ::: details signal_parent.c

  <<< @/snippets/exp9/signal_parent.c{c}

  :::

  ::: details signal_child.c

  <<< @/snippets/exp9/signal_child.c{c}

  :::

- `pipe.c`: a pipe that carries a message from the child to the parent.

  ::: details pipe.c

  <<< @/snippets/exp9/pipe.c{c}

  :::

- `fifoserver.c` and `fifoclient.c`: a named pipe (FIFO) called `MYFIFO`. Start the server, then run `./fifoclient "text"` in another terminal.

  ::: details fifoserver.c

  <<< @/snippets/exp9/fifoserver.c{c}

  :::

  ::: details fifoclient.c

  <<< @/snippets/exp9/fifoclient.c{c}

  :::

- `msg_q/msg_q_server.c` and `msg_q/msg_q_client.c`: a message queue between two programs. Run `touch progfile` in the folder first, because `ftok` needs the file. Use `ipcs` to see the queue.

  ::: details msg_q_server.c

  <<< @/snippets/exp9/msg_q/msg_q_server.c{c}

  :::

  ::: details msg_q_client.c

  <<< @/snippets/exp9/msg_q/msg_q_client.c{c}

  :::

## Appendix A: Process creation and execution

### Compiling and running

| Task | Command |
| --- | --- |
| Compile | `gcc example.c -o example` |
| Compile with the symbol table, for a debugger | `gcc -g example.c -o example` |
| Run | `./example` |
| Run under the `ddd` debugger | `ddd example` |

### Process identification

The type `pid_t` holds a process ID. It is a signed integer type. Include `unistd.h` and `sys/types.h` to use these functions.

| Function | Returns |
| --- | --- |
| `pid_t getpid(void)` | The process ID of the current process. |
| `pid_t getppid(void)` | The process ID of the parent of the current process. |

### Process completion

These functions wait for a child to end or stop, and read its status. They are declared in `sys/wait.h`.

| Function | What it does |
| --- | --- |
| `pid_t wait(int *status_ptr)` | Makes the parent wait until a child stops or ends. Returns the child's PID, or -1 on error. The child's exit status goes to `status_ptr`. |
| `void exit(int status)` | Ends the calling process and returns the exit status. Both Unix and C programs can read it. |
| `unsigned int sleep(seconds)` | Suspends the process for a time. |

By convention, status 0 means normal termination. Any other value means an error or unusual event. You can define your own convention. Use `wait` when the child must run before the parent continues. It returns the child's PID, so the parent can wait for one particular child.

### File execution

The `exec` functions run a file as a new process image, normally in a child after `fork`. They all do the same thing and differ in how you give the arguments. They are declared in `unistd.h`.

| Function | Arguments | Notes |
| --- | --- | --- |
| `int execv(const char *filename, char *const argv[])` | Argument array | The array must end with a null pointer. By convention `argv[0]` is the file name without directories. The environment is taken from `environ`. |
| `int execl(const char *filename, const char *arg0, ...)` | Separate arguments | Like `execv`. The last argument must be a null pointer. |
| `int execvp(const char *filename, char *const argv[])` | Argument array | Like `execv`, but searches the directories in the `PATH` variable when `filename` has no slash. Shells use it to run your commands. |
| `int execlp(const char *filename, const char *arg0, ...)` | Separate arguments | Like `execl`, with the same `PATH` search as `execvp`. |

## Appendix B: Signals

There are 31 signals defined in `/usr/include/signal.h`. A program can set a signal to run its own handler, run the default kernel handler, or be ignored. Some signals are common. Others are obscure.

| Signal | Meaning |
| --- | --- |
| SIGHUP | Hangup. Sent to every process of a control terminal when the terminal is hung up. Also sent to each process in a group when the group leader ends. This simulates a hangup on terminals that can't be hung up, such as a personal computer. |
| SIGINT | Interrupt. Sent to every process of a control terminal when you press Ctrl-C. You can change or switch off the key with `stty`. Switching the key off is not the same as ignoring the signal, although the effect is the same. |
| SIGTSTP | Terminal stop. Sent when you press Ctrl-Z. The same `stty` note applies. |
| SIGQUIT | Quit. Like SIGINT, but sent by the quit key (normally Ctrl-\\). Often used to get a core dump. |
| SIGILL | Illegal instruction. Sent when the hardware detects one. A process using floating point sometimes aborts with it when linked without the `-f` option of `cc`. A C program rarely has a genuine bug that causes it. |
| SIGTRAP | Trace trap. Sent after every instruction when a process runs with tracing on (`ptrace`). |
| SIGIOT | I/O trap. A hardware fault whose nature depends on the machine. In practice the `abort` function replaces it. A process calls `abort` to end itself with a core dump. |
| SIGEMT | Emulator trap. An implementation-dependent hardware fault. Extremely rare. |
| SIGFPE | Floating-point exception. The hardware detected a floating-point error. Almost always a program bug. |
| SIGKILL | Kill. The sure way to end a process: it cannot be ignored or caught. Use it only in emergencies. SIGTERM is preferred. |
| SIGBUS | Bus error. An implementation-dependent hardware fault. Usually the process used a misaligned address. |
| SIGSEGV | Segmentation violation. Usually the process used data outside its address space. A NULL pointer will usually cause it. |
| SIGPIPE | Write on a pipe with no reader. Usually the reader ended abnormally. It ends all the processes in a pipeline: processes to the right get end-of-file and processes to the left get this signal. The standard shell (`sh`) makes each process in a pipeline the parent of the one to its left, so the writer is not the reader's parent and would not otherwise learn that the reader died. |
| SIGALRM | Alarm clock. Sent when the alarm set with the `alarm` system call goes off. |
| SIGTERM | Software termination. The standard termination signal and the default one `kill` sends. Also used at shutdown. A program should let it take its default action, or clean up quickly (for example remove temporary files) and call `exit`. |
| SIGUSR1 | User-defined signal 1. Available for IPC between applications, though this is not recommended. |
| SIGUSR2 | User-defined signal 2. Like SIGUSR1. |
| SIGPWR | Power-fail restart. The meaning depends on the implementation. It can warn that power is about to fail. The process has little time to clean up and exit, as with SIGTERM. To survive a short voltage drop, it can clean up and sleep for a few seconds: if it wakes up, it can resume processing. |
