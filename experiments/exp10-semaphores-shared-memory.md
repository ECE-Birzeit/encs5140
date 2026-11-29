---
title: "Multiprocessing, Part 2: Semaphores and Shared Memory"
short: Semaphores and Shared Memory
description: Use semaphores and shared memory on Linux to let processes protect a file, pass data and take turns.
part: "RTOS and Multiprocessing Module"
outline: deep
---

# Multiprocessing, Part 2: Semaphores and Shared Memory

Real-time applications often split their work across several processes. Those processes must share data without corrupting it. In this lab you use Linux semaphores to control access to a shared resource, and shared memory to pass data between processes.

**Prerequisites:** ENCS 538, the C language, and the basics of inter-process communication (IPC) under Unix/Linux.

## Objectives

- Create and manage processes in a multitasking environment.
- Set up communication between different tasks.
- Implement control algorithms for embedded systems as cooperating processes.

## Tools required

| Item | Notes |
| --- | --- |
| Linux computer | Any distribution with a C compiler. |
| `gcc` | Compiles every program in this lab. |
| Two or three terminal windows | The programs run at the same time in separate windows. |

## Background

Controlling an embedded system needs tools to manage several tasks and concurrent processes. This lab introduces some of these tools, using Linux as the multitasking environment.

### Semaphores

A semaphore is not like the other IPC forms (pipes, FIFOs and message queues). It is a counter that controls access to a shared data object for several processes.

The Single UNIX Specification also has another set of semaphore functions, in the semaphore option of its real-time extensions. The original text does not discuss them.

To get a shared resource, a process does the following:

1. It tests the semaphore that controls the resource.
2. If the semaphore value is positive, the process can use the resource. It decrements the value by 1 to show that it has taken one unit of the resource.
3. If the value is 0, the process sleeps until the value is greater than 0. When it wakes up, it returns to step 1.

When a process finishes with the resource, it increments the semaphore value by 1. Any process that is asleep on the semaphore is woken up.

The test of the value and the decrement must be one atomic operation. For this reason, semaphores are normally implemented inside the kernel.

A common form is the binary semaphore. It controls a single resource, and its value starts at 1. In general, a semaphore can start at any positive value. That value is the number of units of the resource that can be shared.

The kernel keeps a `semid_ds` structure for each semaphore set:

```c
struct semid_ds {
   struct ipc_perm  sem_perm;
   unsigned short   sem_nsems;  /* number of semaphores in set */
   time_t           sem_otime;  /* last semop() time */
   time_t           sem_ctime;  /* last-change time */
   /* ... */
};
```

The Single UNIX Specification defines these fields. An implementation can add more members.

Each semaphore is an anonymous structure with at least these members:

```c
struct {
   unsigned short semval;   /* semaphore value, always >= 0 */
   pid_t          sempid;   /* pid for last operation */
   unsigned short semncnt;  /* number of processes waiting for semval > curval */
   unsigned short semzcnt;  /* number of processes waiting for semval == 0 */
   /* ... */
};
```

This table summarizes how the semaphore functions in `<semaphore.h>` are used:

| Item | Declaration |
| --- | --- |
| Header file | `#include <semaphore.h>` |
| Semaphore data type | `sem_t` |
| Initialization | `int sem_init(sem_t *sem, int pshared, unsigned value);` |
| Destroy | `int sem_destroy(sem_t *sem);` |
| Wait | `int sem_wait(sem_t *sem);` |
| Post | `int sem_post(sem_t *sem);` |
| Try to wait | `int sem_trywait(sem_t *sem);` |

- `sem_init` sets the semaphore to `value`, which cannot be negative. If `pshared` is not 0, the semaphore can be used between processes: the process that initializes it and its children. If `pshared` is 0, only threads inside the initializing process can use it.
- `sem_wait` is the standard semaphore wait. If the value is 0, it blocks until it can decrement the value.
- `sem_trywait` is like `sem_wait`, but it returns -1 instead of blocking when the value is 0.
- `sem_post` is the standard semaphore signal. POSIX.1b requires it to be safe to call from a signal handler.

### Shared Memory

Shared memory lets two or more processes share one region of memory. It is the fastest form of IPC, because the data is not copied between the client and the server. The only difficulty is synchronizing access to the region. If the server is writing data into the region, the client must not read it until the server has finished. Semaphores are often used for this.

The Single UNIX Specification also has a second set of shared memory functions (shared memory objects). This lab does not use them.

For each shared memory segment, the kernel keeps a structure with at least these members:

```c
struct shmid_ds {
   struct ipc_perm shm_perm;   /* permissions */
   size_t          shm_segsz;  /* size of segment in bytes */
   pid_t           shm_lpid;   /* pid of last shmop() */
   pid_t           shm_cpid;   /* pid of creator */
   shmatt_t        shm_nattch; /* number of current attaches */
   time_t          shm_atime;  /* last-attach time */
   time_t          shm_dtime;  /* last-detach time */
   time_t          shm_ctime;  /* last-change time */
   /* ... */
};
```

The type `shmatt_t` is an unsigned integer at least as large as an `unsigned short`.

The first function to call is usually `shmget`. It gets a shared memory identifier:

```c
#include <sys/shm.h>

int shmget(key_t key, size_t size, int flag);
/* Returns the shared memory ID if OK, -1 on error */
```

`size` is the size of the segment in bytes. Implementations usually round it up to a multiple of the page size. If you ask for a size that is not a multiple of the page size, the rest of the last page cannot be used.

`shmctl` handles the other shared memory operations:

```c
#include <sys/shm.h>

int shmctl(int shmid, int cmd, struct shmid_ds *buf);
/* Returns 0 if OK, -1 on error */
```

`cmd` is one of these commands, applied to the segment `shmid`:

| Command | Action |
| --- | --- |
| `IPC_STAT` | Fetch the `shmid_ds` structure for this segment and store it in `buf`. |
| `IPC_SET` | Set `shm_perm.uid`, `shm_perm.gid` and `shm_perm.mode` from `buf`. Only a process whose effective user ID equals `shm_perm.cuid` or `shm_perm.uid`, or a superuser process, can do this. |
| `IPC_RMID` | Remove the segment from the system. The segment is not deleted until the last process using it terminates or detaches it (the `shm_nattch` count reaches 0). Its identifier is removed at once, so `shmat` can no longer attach it. The same permission rule as `IPC_SET` applies. |

Once a segment exists, a process attaches it to its address space with `shmat`:

```c
#include <sys/shm.h>

void *shmat(int shmid, const void *addr, int flag);
/* Returns a pointer to the shared memory segment if OK, -1 on error */
```

If the `SHM_RDONLY` bit is set in `flag`, the segment is attached read-only. Otherwise it is attached read-write.

`shmat` returns the address where the segment is attached, or -1 on error. If it succeeds, the kernel increments the `shm_nattch` counter of the segment.

When a process is done with the segment, it calls `shmdt` to detach it. This does not remove the identifier or the data structure. The identifier stays until a process removes it with `shmctl` and `IPC_RMID`.

```c
#include <sys/shm.h>

int shmdt(void *addr);
/* Returns 0 if OK, -1 on error */
```

## Procedure

### Part 1: Inter-process communication commands

This part shows what IPC objects exist on your system and how to remove them.

1. Run `man ipcs` and read its options. Pay attention to `-m`, `-s` and `-q`. They print information about the active shared memory segments, the active semaphores and the active message queues.
2. Run `ipcs`. Note how many message queues, semaphores and shared memory segments are in use. Note the columns that are printed.
3. Remove a message queue, semaphore or shared memory segment with `ipcrm` and the option `-q`, `-s` or `-m`. Run `man ipcrm` to find the other options.

```sh
man ipcs
ipcs
ipcs -m
ipcs -s
ipcs -q
man ipcrm
```

<Checklist id="part1" title="Part 1 checklist">

- Can you list the shared memory segments, semaphores and message queues with `ipcs`?
- Do you know which `ipcrm` option removes a semaphore?

</Checklist>

### Part 2: Semaphores protecting a file

Two programs share one file. `write_sem` appends text to the file `input.txt`. `read_sem` prints the file and then deletes it. A semaphore makes sure only one of them touches the file at a time.

1. Run `man semget`, `man semctl`, `man semop` and `man ftok`. Check what each function does.
2. Type the program `write_sem.c`. It reads strings from the keyboard and writes them to `input.txt`. Note how the semaphore blocks access to the file while another process is using it.

   <<< @/snippets/exp10/write_sem.c{c}

3. Type the program `read_sem.c`. It reads `input.txt`, prints the data on the screen and erases the file. The semaphore protects the file here too.

   <<< @/snippets/exp10/read_sem.c{c}

4. Compile the two programs with `gcc`. The executables are `write_sem` and `read_sem`.

   ```sh
   gcc write_sem.c -o write_sem
   gcc read_sem.c -o read_sem
   ```

5. In one shell window, run `write_sem`. In a second window, run `read_sem`. Type any letters and numbers in the `write_sem` window. Watch what happens in the `read_sem` window.
6. Do the two processes communicate correctly?
7. In a third window, run `ps -ef`. Both programs are active.
8. Stop both programs. Use `kill`, or press `Ctrl-C` if they run in the foreground.
9. Run `ps -ef` again. Are your processes still active?

::: info Correction: both programs use the same key
In the original manual, `write_sem.c` calls `ftok(".", 'W')` and `read_sem.c` calls `ftok(".", 'R')`. Different keys give two different semaphores, so the file is not protected. Both listings here use `ftok(".", 'S')`. Run the two programs in the same folder, so `ftok` gets the same path.
:::

<Checklist id="part2" title="Part 2 checklist">

- Does text typed in `write_sem` appear in the `read_sem` window?
- Can you see both programs in the `ps -ef` output?
- Did both processes disappear from `ps -ef` after you stopped them?

</Checklist>

### Part 3: Producer-consumer with shared memory

This part builds a producer-consumer program. The producer and the consumer run on the same computer.

The steps are:

- A parent process forks the producer and the consumer.
- The producer generates random messages and stores them in a shared memory segment. The consumer reads them.
- The producer and the consumer may work at different speeds, so the segment holds an array of six message buffers.
- The array works as a queue. New messages are added at the tail. Messages to be processed are removed from the head.
- The two integer indices of the head and the tail are also kept in the shared memory segment.

1. Run `man shmget`, `man shmctl` and `man shmat`. Check what these functions do and what arguments they need.
2. Type the program that creates the parent. Name the file `parent_shmem.c`.

   <<< @/snippets/exp10/parent_shmem.c{c}

3. Type the program that creates the producer. Name the file `producer.c`.

   <<< @/snippets/exp10/producer.c{c}

4. Type the program that creates the consumer. Name the file `consumer.c`.

   <<< @/snippets/exp10/consumer.c{c}

5. Type the header file that the parent, the producer and the consumer share. Name the file `local_shmem.h`.

   <<< @/snippets/exp10/local_shmem.h{c}

6. Compile the parent, the producer and the consumer. The programs are `parent_shmem`, `producer` and `consumer`.

   ```sh
   gcc parent_shmem.c -o parent_shmem
   gcc producer.c -o producer
   gcc consumer.c -o consumer
   ```

7. Run the parent process and look at the output. The two arguments are the producer sleep time and the consumer sleep time, in seconds. Use values from 1 to 19.

   ```sh
   ./parent_shmem 2 3
   ```

8. Change the sleep times of the producer and the consumer. Note how the output changes each time.

::: warning Use sleep times from 1 to 19
The programs use the sleep time modulo 20 as a divisor. A value of 0 or 20 stops the program with a division by zero.
:::

<Checklist id="part3" title="Part 3 checklist">

- Do the producer (`P:`) and consumer (`C:`) lines show the same messages in the same order?
- Does the output change when you make the producer faster than the consumer?
- Does it change when you make the consumer faster than the producer?

</Checklist>

## To-dos

The original manual gives two to-dos in this lab. Your instructor gives them during the lab session, based on the material in each section:

- Semaphores (Part 2).
- Shared memory (Part 3).

## More example programs

The lab folder has more programs that the procedure above does not use. They use POSIX semaphores and plain System V shared memory. Open one to see the code. Compile the programs that use semaphores with `-lpthread`, and remove any shared memory segment they leave with `ipcs -m` and `ipcrm -m`.

- `semaphore_p1.c` and `semaphore_p2.c`: two programs share the named semaphore `mysemaphore1`. Run `p1` first, then `p2` in a second terminal: `p1` enters its critical section only after `p2` has finished its own.

  ::: details semaphore_p1.c

  <<< @/snippets/exp10/semaphore_p1.c{c}

  :::

  ::: details semaphore_p2.c

  <<< @/snippets/exp10/semaphore_p2.c{c}

  :::

- `shmem_int_p1.c` and `shmem_int_p2.c`: the writer puts three integers (5, 6 and 7) in a shared memory segment with key `1000`, and the reader prints them.

  ::: details shmem_int_p1.c

  <<< @/snippets/exp10/shmem_int_p1.c{c}

  :::

  ::: details shmem_int_p2.c

  <<< @/snippets/exp10/shmem_int_p2.c{c}

  :::

- `shmem_struct_p1.c` and `shmem_struct_p2.c`: the same idea with an array of five structures and key `2000`. The writer sets member `x` of the second element, and the reader prints it.

  ::: details shmem_struct_p1.c

  <<< @/snippets/exp10/shmem_struct_p1.c{c}

  :::

  ::: details shmem_struct_p2.c

  <<< @/snippets/exp10/shmem_struct_p2.c{c}

  :::

- `shm_sem_protect.c`: a parent adds 1 and its child subtracts 1 from one integer in shared memory. A binary semaphore that starts at 1 lets only one of them change it at a time. Stop it with `Ctrl-C`.

  ::: details shm_sem_protect.c

  <<< @/snippets/exp10/shm_sem_protect.c{c}

  :::

- `shm_sem_sync.c`: the same, but two semaphores (`m` starts at 1, `p` at 0) make the child and the parent take strict turns. Stop it with `Ctrl-C`.

  ::: details shm_sem_sync.c

  <<< @/snippets/exp10/shm_sem_sync.c{c}

  :::
