---
title: Multithreading and Sockets
short: Threads and Sockets
description: Create and synchronize POSIX threads on Linux, then build TCP and UDP client-server programs with sockets.
part: "RTOS and Multiprocessing Module"
outline: deep
---

# Multithreading and Sockets

This lab has two parts. In Part A you create and manage POSIX threads in C and protect shared data with mutexes and condition variables. In Part B you write client and server programs that talk over TCP and UDP sockets.

**Prerequisites:** ENCS 538, the C language, the basics of inter-process communication under Unix/Linux, and the basic ideas of threads and pthreads.

## Objectives

- Create and terminate threads.
- Establish communication between threads.
- Synchronize, manage and schedule threads.
- Protect shared resources and keep data correct.
- Create a remote inter-process communication application with Berkeley sockets.
- Implement socket-based communication in a real networked application.

## Tools required

| Item | Notes |
| --- | --- |
| Linux computer | Any distribution with a C compiler. |
| `gcc` | Compiles every program. Thread programs need `-lpthread`. |
| Two terminal windows | Each client and server pair runs in separate windows. |
| Network connection (optional) | Needed only to run the daytime client against a server on another computer. |

## Part A: Threads background

### Threads

Code is often written to run in sequence, one instruction after the next, even when more processors are available. Parts of a program can often run faster if they use threads.

A program becomes a process when it is loaded into memory and starts to run. A process can run on one processor or on a set of processors. The description of a process in memory holds the program counter (the instruction being executed), the registers, the variables, the file handles, the signals and more.

A thread is a light process. It has its own stack and runs a given piece of code. Unlike processes, which each have their own memory area, threads normally share their memory with the other threads of the same process. A thread group is a set of threads that run in the same process. They share the same global variables, the same heap and the same file descriptors. They run in parallel: by time slices on one processor, or truly in parallel on several processors.

Figure 1 shows that threads live in the same process address space. Much of the process description can therefore be shared between threads.

![A single-threaded process and a multithreaded process. The threads share the code, data and heap, and each has its own stack and thread state.](/images/exp11/process-vs-threads.png)

*Figure 1: Process and multithreaded process, abstract view*

### What are pthreads?

- Hardware vendors used to write their own thread versions. These differed a lot, so threaded programs were hard to move between systems.
- A standard interface was needed. For Unix systems it is the IEEE POSIX 1003.1c standard (1995). Implementations of this standard are called POSIX threads, or Pthreads. Most vendors now offer Pthreads as well as their own API.
- Pthreads are a set of C types and function calls. The vendor supplies them as a header file and a library, which you link with your program.

### The pthreads API

The Pthreads functions fall into three classes:

| Class | What it does |
| --- | --- |
| Thread management | Works directly on threads: create, detach, join and so on. Includes functions to set and read thread attributes (joinable, scheduling and so on). |
| Mutexes and race conditions | Coarse synchronization with a "mutex" (short for mutual exclusion). Functions create, destroy, lock and unlock mutexes. Attribute functions set or change mutex attributes. |
| Condition variables | Finer synchronization, based on conditions that the programmer defines. Functions create, destroy, wait on and signal condition variables. Attribute functions are included. |

#### Thread management

`pthread_create` creates a new thread. A thread ends itself with `pthread_exit` or is ended with `pthread_cancel`. A thread waits for another thread to end with `pthread_join`.

**Create a thread**

```c
int pthread_create(pthread_t *thread, pthread_attr_t *attr,
                   void *(*start_routine)(void *), void *arg);
```

| Argument | Meaning |
| --- | --- |
| `pthread_t *thread` | The thread object that holds the thread ID. |
| `pthread_attr_t *attr` | Attributes for this thread. |
| `void *(*start_routine)(void *)` | The function the thread runs. |
| `void *arg` | The argument passed to that function. |

The return value is 0 on success. It is not 0 on failure.

**Exit a thread**

```c
void pthread_exit(void *value_ptr);
```

`value_ptr` is the return value, passed as a pointer.

**Join a thread**

```c
int pthread_join(pthread_t thread, void **value_ptr);
```

| Argument | Meaning |
| --- | --- |
| `pthread_t thread` | The thread to wait for. |
| `void **value_ptr` | Receives the return value of the thread. |

The return value is 0 on success. The thread's return value comes back through `value_ptr`.

**Cancel a thread**

```c
int pthread_cancel(pthread_t thread);
```

`pthread_cancel` sends a cancellation request to the thread. If there is no such thread, it fails. Otherwise it returns 0.

**Thread identifiers**

```c
pthread_t pthread_self(void);
int pthread_equal(pthread_t thread1, pthread_t thread2);
```

`pthread_self` returns the unique ID of the calling thread. The ID is an opaque object that is not easy to inspect. `pthread_equal` compares two thread IDs. It returns 0 if they are different and a non-zero value if they are the same.

#### Mutexes and race conditions

A mutex (mutual exclusion lock) prevents wrong data caused by race conditions. A race condition happens when two or more threads work on the same memory area, and the result depends on the order of their operations.

- A mutex variable acts like a lock on a shared data resource. Only one thread can lock (own) the mutex at any time. If several threads try, only one succeeds. No other thread can own the mutex until the owner unlocks it. Threads take turns to use the protected data.
- A thread that owns a mutex often updates global variables. This way, when several threads update the same variable, the final value is the same as if one thread had done all the updates. The variables belong to a critical section.
- When several threads compete for a mutex, the losers block at the lock call. The `trylock` call does not block.

**Creating and destroying mutexes**

```c
int pthread_mutex_init(pthread_mutex_t *mutex, const pthread_mutexattr_t *mutexattr);
int pthread_mutex_destroy(pthread_mutex_t *mutex);
```

`pthread_mutex_init` needs a `pthread_mutex_t` variable as its first argument. The second argument gives the mutex attributes. Pass `NULL` for the default attributes. `pthread_mutex_destroy` destroys the mutex object, which becomes uninitialized. A destroyed mutex can be initialized again with `pthread_mutex_init`. Any other use of a destroyed mutex is undefined.

You can also set a mutex to the default values with a macro:

```c
pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;
```

**Locking and unlocking mutexes**

```c
int pthread_mutex_lock(pthread_mutex_t *mutex);
int pthread_mutex_trylock(pthread_mutex_t *mutex);
int pthread_mutex_unlock(pthread_mutex_t *mutex);
```

Each call needs a reference to the mutex. `lock` blocks. `trylock` does not block: it returns at once even if the mutex is already locked. Always check the return value of `trylock`. If the mutex was not acquired, it returns the error code `EBUSY`.

#### Condition variables

Condition variables are another way for threads to synchronize. A mutex controls access to data. A condition variable lets threads synchronize on the actual value of the data.

Without condition variables, threads would have to poll the data again and again, possibly inside a critical section, to check whether a condition is true. This wastes processor time because the thread is always busy. A condition variable does the same job without polling.

**Creating and destroying condition variables**

```c
int pthread_cond_init(pthread_cond_t *cond, pthread_condattr_t *cond_attr);
int pthread_cond_destroy(pthread_cond_t *cond);
```

As with mutexes, the second argument gives non-default attributes. Use the initializer macro or pass `NULL` for the defaults. `pthread_cond_destroy` destroys the condition variable, which becomes uninitialized. You can initialize it again with `pthread_cond_init`. Any other use after destroying it is undefined.

```c
pthread_cond_t cond = PTHREAD_COND_INITIALIZER;
```

**Waiting and signaling**

A thread can act on a condition variable in three ways: wait, signal or broadcast.

```c
int pthread_cond_wait(pthread_cond_t *cond, pthread_mutex_t *mutex);
int pthread_cond_signal(pthread_cond_t *cond);
int pthread_cond_broadcast(pthread_cond_t *cond);
```

- `pthread_cond_wait` puts the current thread to sleep. It needs the mutex of the shared value that the thread waits on.
- `pthread_cond_signal` wakes one of the sleeping threads.
- `pthread_cond_broadcast` wakes all threads that wait on the condition variable.

## Part A: Threads procedure

### Part 1: Creating and joining pthreads

First you run two jobs as processes with `fork`. Then you run the same jobs as threads.

1. Type the program that creates concurrent processes with the `fork` system call. Name the file `pfork.c`. The two child processes share a small shared memory segment for their counters.

   <<< @/snippets/exp11/pfork.c{c}

2. Compile `pfork.c` and run it. Note how the processes run concurrently.

   ```sh
   gcc pfork.c -o pfork
   ./pfork
   ```

3. Now run the same jobs as concurrent threads, with `pthread_create` and `pthread_join`. Type the following program and name the file `pcreate.c`.

   <<< @/snippets/exp11/pcreate.c{c}

4. Compile `pcreate.c`. The option `-lpthread` links the pthreads library.

   ```sh
   gcc pcreate.c -o pcreate -lpthread
   ./pcreate
   ```

<Checklist id="partA1" title="Part 1 checklist">

- Do the two "doing" messages mix in the output of `pfork` and `pcreate`?
- Does the last line report four runs of each function and a total of eight?

</Checklist>

### Part 2: Threads synchronization and sharing resources

Two threads share the variable `r3`. A mutex lets only one thread change it at a time.

1. Type the following program. It uses a mutex to synchronize the access of two threads to the shared variable `r3`. The starting value of `r3` is the integer you give on the command line. Name the file `pmutex.c` and compile it.

   <<< @/snippets/exp11/pmutex.c{c}

   ```sh
   gcc pmutex.c -o pmutex -lpthread
   ./pmutex 10
   ```

2. Note how `pthread_mutex_lock` and `pthread_mutex_unlock` limit access to `r3` to one thread. If a thread cannot get the mutex because it is taken, that thread stops until the mutex is free. Watch out for deadlocks.

<Checklist id="partA2" title="Part 2 checklist">

- Does `pmutex` finish and print the "wrap up" line?
- Can you explain which lines of the program are the critical section?

</Checklist>

### Part 3: Threads identity

Two threads run the same function. The function uses `pthread_self` and `pthread_equal` to find out which thread is running.

1. Type the following program that creates two threads and uses `pthread_self` and `pthread_equal`. Name the file `pself.c` and compile it.

   <<< @/snippets/exp11/pself.c{c}

   ```sh
   gcc pself.c -o pself -lpthread
   ./pself
   ```

2. Note how the two threads run the same function `do_one_thing`. If the calling thread is `thread1`, the variable `r3` is incremented. Otherwise `r3` is decremented. The program runs forever. Stop it with `Ctrl-C`.

<Checklist id="partA3" title="Part 3 checklist">

- Do you see two different thread IDs in the output?
- Does `r3` go up for one thread and down for the other?

</Checklist>

### Part 4: Exiting threads and return status

A thread returns a status to the thread that joins it. In this program the status depends on the number you give on the command line.

1. Type the following program. It uses `pthread_exit` when the number from the user is negative. Name the file `pexit.c` and compile it.

   <<< @/snippets/exp11/pexit.c{c}

   ```sh
   gcc pexit.c -o pexit -lpthread
   ```

2. Run the program with the numbers -10, 0 and 10 in turn. Note the exit status each time.

   ```sh
   ./pexit -10
   ./pexit 0
   ./pexit 10
   ```

<RecordTable id="partA4" title="Part 4 exit status">

| Argument | Exit status printed |
| --- | --- |
| -10 | |
| 0 | |
| 10 | |

</RecordTable>

<Checklist id="partA4check" title="Part 4 checklist">

- Does a negative number give a different status from zero?
- Does a positive number give a third status?

</Checklist>

### Part 5: Threads synchronization with condition variables

Two threads count up. A third thread sleeps until the count reaches 12. A condition variable wakes it.

1. Type the following program. It uses a condition variable and waits on a signal. Name the file `pwait.c` and compile it.

   <<< @/snippets/exp11/pwait.c{c}

   ```sh
   gcc pwait.c -o pwait -lpthread
   ./pwait
   ```

   ::: info Correction: the watcher's loop
   In the original manual the watcher loops `while (count <= WATCH_COUNT)`. The signal comes only once, when `count` reaches 12, so a watcher woken at exactly 12 would wait again forever. The listing uses `while (count < WATCH_COUNT)`, so the watcher prints once and the program ends.
   :::

2. Run the program and note how the threads behave. Note mainly how the third thread, the watcher (ID 2, printed as `Thread 2`), waits for a signal from one of the two counting threads (IDs 0 and 1) before it does its job.
3. If several threads wait for a condition, `pthread_cond_signal` wakes only one of them. The order usually depends on the scheduling priority. If all waiting threads have the same priority, they are released in first-in first-out order for each `pthread_cond_signal` call.

<Checklist id="partA5" title="Part 5 checklist">

- Does the watcher print only after the count reaches 12?
- Does the program finish without hanging?

</Checklist>

## Part B: Sockets background

The earlier labs covered pipes, FIFOs, message queues, semaphores and shared memory. These are the classic IPC methods on Unix. They let processes on the same computer (the same physical memory) talk to each other. This part looks at network IPC: methods that let processes on different computers (different physical memories) talk to each other.

Sockets and shared memory are the most used IPC methods under Unix. Table 1 compares them.

*Table 1: Comparison between shared memory and socket IPCs*

| | Advantages | Disadvantages |
| --- | --- | --- |
| Shared memory | Non-linear storage. Never blocks. Several programs can access it. | Needs a locking implementation. Needs manual freeing, even if no program uses it. |
| Sockets | Blocking and non-blocking mode. No need to free the sockets when the tasks finish. | Must read and write in a linear way. |

The socket application programming interface (API) was developed at the University of California, Berkeley, as part of the BSD Unix system. It is a generic interface for IPC by message passing. Sockets are abstract communication endpoints, with a small number of function calls.

Once a channel is established, the connected processes can use file-system style functions to communicate. In a socket connection, the server creates a socket, binds it to a local address and listens for requests from clients. The client creates its own socket and finds the location of the server (the host name and port number). Depending on the type of connection, the client then sends and receives data with or without a formal acknowledgment from the server.

### Socket types

To communicate over a network, processes send and receive data. The data can be a stream (a sequence of bytes) or datagrams. Datagrams are small, separate packets. They hold header information (such as addresses), data and trailer information (such as error correction). Because datagrams are small, communication may need a series of them.

The type of a socket decides how the processes that use it communicate. Sockets must be of the same type to communicate. There are two basic types.

**Stream sockets**

- They are reliable. Data arrives in order, in the same sequence in which it was sent. There is no duplication. Some error checking and flow control is usually present.
- They allow two-way (full duplex) communication.
- They are connection-oriented. The two processes create a logical connection (a virtual circuit). Information about the connection is set up before data is sent and is kept by both ends during the communication.
- Data is sent as a stream of bytes. In a limited way, these sockets also let the user place an urgent message ahead of the data in the current stream.

Figure 2 shows how a server and a client use socket calls for a connection-oriented protocol. The server creates a listening local socket to accept incoming connections. Once a connection is accepted, a new file descriptor is returned. It is used with `read()` or `write()`. The `close()` function closes the connection. On the client side, `connect()` connects the local socket to a remote (server) socket. When `connect()` returns successfully, the client can use `read()` and `write()` to exchange data. `close()` closes the connection.

![Server and client call sequence for a connection-oriented stream socket: the server calls socket, bind, listen, accept, read, write and close; the client calls socket, connect, write, read and close.](/images/exp11/tcp-socket-flow.png)

*Figure 2: Connection-oriented data stream communication*

**Datagram sockets**

- They are potentially unreliable. Received data may be out of order.
- They allow two-way communication but are connectionless. There is no logical connection between the sender and the receiver.
- Each datagram is sent and processed on its own. Datagrams may take different routes to the same destination.
- There is no flow control. Error control, when used, is minimal. Datagram packets are normally small and of fixed size.

Figure 3 shows how a server and a client use socket calls for a connectionless protocol. After creating and binding a local socket, the processes use `recvfrom()` and `sendto()` to receive and send datagrams.

![Server and client call sequence for a datagram socket: both call socket and bind, then exchange data with sendto and recvfrom; the client closes its socket at the end.](/images/exp11/udp-socket-flow.png)

*Figure 3: Connectionless datagram communication*

### Header files

The Berkeley socket interface is defined in several header files. Names and content differ a little between systems. In general they are:

| Header | Content |
| --- | --- |
| `<sys/socket.h>` | Core BSD socket functions and data structures. |
| `<netinet/in.h>` | The `AF_INET` and `AF_INET6` address families and their protocol families `PF_INET` and `PF_INET6`. Widely used on the Internet. They include IP addresses and TCP and UDP port numbers. |
| `<sys/un.h>` | The `PF_UNIX`/`PF_LOCAL` address family. Used for local communication between programs on the same computer. Not used on networks. |
| `<arpa/inet.h>` | Functions to work with numeric IP addresses. |
| `<netdb.h>` | Functions to translate protocol names and host names into numeric addresses. Searches local data and DNS. |

### Socket APIs

**socket()**

```c
int socket(int domain, int type, int protocol);
```

`socket()` creates an endpoint for communication and returns a file descriptor for the socket. It takes three arguments:

- `domain` is the protocol family of the socket. For example:
  - `AF_INET` for IPv4.
  - `AF_INET6` for IPv6.
  - `AF_UNIX` for a local socket (using a file).
- `type` is one of:
  - `SOCK_STREAM`: reliable stream-oriented service (stream sockets).
  - `SOCK_DGRAM`: datagram service (datagram sockets).
  - `SOCK_SEQPACKET`: reliable sequenced packet service.
  - `SOCK_RAW`: raw protocols above the network layer.
- `protocol` is the transport protocol to use. The most common are `IPPROTO_TCP`, `IPPROTO_SCTP`, `IPPROTO_UDP` and `IPPROTO_DCCP`.

It returns -1 on error. Otherwise it returns the new descriptor.

**bind()**

```c
int bind(int sockfd, const struct sockaddr *my_addr, socklen_t addrlen);
```

`bind()` assigns an address to a socket. A socket made with `socket()` has only a protocol family. It must be bound to an address before it can accept connections from other hosts. `bind()` takes three arguments:

- `sockfd` is the descriptor of the socket to bind.
- `my_addr` is a pointer to a `sockaddr` structure with the address to bind to.
- `addrlen` is the size of the `sockaddr` structure.

It returns 0 on success and -1 on error.

**listen()**

```c
int listen(int sockfd, int backlog);
```

After a socket has an address, `listen()` prepares it for incoming connections. This is needed only for stream-oriented (connection-oriented) types, that is, `SOCK_STREAM` and `SOCK_SEQPACKET`. It takes two arguments:

- `sockfd` is a valid socket descriptor.
- `backlog` is the number of pending connections that can wait in the queue at one time. The operating system usually limits this value.

Once a connection is accepted, it leaves the queue. `listen()` returns 0 on success and -1 on error.

**accept()**

```c
int accept(int sockfd, struct sockaddr *cliaddr, socklen_t *addrlen);
```

When an application listens for stream connections from other hosts, it is told about such events. It must then start the connection with `accept()`. The function creates a new socket for each connection and removes the connection from the listen queue. It takes these arguments:

- `sockfd` is the listening socket that has the connection queued.
- `cliaddr` is a pointer to a `sockaddr` structure that receives the address of the client.
- `addrlen` is a pointer to a `socklen_t` that gives the size of the address structure. When `accept()` returns, it shows how many bytes were used.

`accept()` returns the new socket descriptor, or -1 on error. All further communication with the remote host uses the new socket.

**connect()**

```c
int connect(int sockfd, const struct sockaddr *serv_addr, socklen_t addrlen);
```

`connect()` connects a socket, given by its file descriptor, to the remote host whose address is in the argument list. It returns 0 on success and -1 on error.

**gethostbyname() and gethostbyaddr()**

```c
struct hostent *gethostbyname(const char *name);
struct hostent *gethostbyaddr(const void *addr, int len, int type);
```

These functions resolve host names and addresses through the domain name system or the local resolver (for example the `/etc/hosts` file). They return a pointer to a `struct hostent`, which describes an Internet host. The arguments are:

- `name` is the name of the host, for example `www.maannews.net`.
- `addr` is a pointer to a `struct in_addr` with the address of the host.
- `len` is the length of `addr` in bytes.
- `type` is the address family of the host address (for example `AF_INET`).

They return a `NULL` pointer on error. In that case, check the external integer `h_errno` to see whether the failure is temporary or the host is invalid or unknown. Otherwise they return a valid `struct hostent *`.

### Socket addresses

You must give a communication endpoint a name (an address) before it can be used. The socket API supports different name spaces with different address formats. The generic address structure `struct sockaddr` is defined as follows:

```c
#include <sys/socket.h>

struct sockaddr
{
    uint8_t     sa_len;      /* address length (BSD) */
    sa_family_t sa_family;   /* address family */
    char        sa_data[];   /* data of some size */
};

struct sockaddr_storage
{
    uint8_t     ss_len;      /* address length (BSD) */
    sa_family_t ss_family;   /* address family */
    char        padding[];   /* padding of some size */
};
```

Newer BSD systems have the `sa_len` field in the generic and the specific socket addresses. Older socket APIs and most other systems do not have it, although it is a good idea to have it. The two most important name spaces are the one for the Internet and the one for local communication.

**IPv4 socket addresses**

Sockets for IPv4 communication use the address family `AF_INET` and the protocol family `PF_INET`. IPv4 transport addresses are in the structure `struct sockaddr_in`:

```c
#include <sys/socket.h>
typedef ... sa_family_t;
#include <netinet/in.h>
typedef ... in_port_t;

struct in_addr
{
    uint8_t s_addr[4];       /* IPv4 address */
};

struct sockaddr_in {
    uint8_t     sin_len;     /* address length (BSD) */
    sa_family_t sin_family;  /* address family */
    in_port_t   sin_port;    /* transport layer port */
    struct in_addr sin_addr; /* IPv4 address */
};
```

### Name resolution

Numeric addresses are hard to remember, so symbolic names are more friendly. The Internet protocols use the Domain Name System (DNS) to map names to Internet addresses. DNS supports IPv4 and IPv6. There is also usually a local mapping of well-known port numbers to names (for example, port 80 is called `http` or `www`).

The functions `getaddrinfo()` and `getnameinfo()` map names to addresses. Many older programs still use `gethostbyname()` and `gethostbyaddr()`, which are now deprecated.

```c
#include <sys/types.h>
#include <sys/socket.h>
#include <netdb.h>

#define AI_PASSIVE ...
#define AI_CANONNAME ...
#define AI_NUMERICHOST ...

struct addrinfo
{
    int              ai_flags;
    int              ai_family;
    int              ai_socktype;
    int              ai_protocol;
    size_t           ai_addrlen;
    struct sockaddr *ai_addr;
    char            *ai_canonname;
    struct addrinfo *ai_next;
};

int getaddrinfo(const char *node, const char *service,
                const struct addrinfo *hints, struct addrinfo **res);

void freeaddrinfo(struct addrinfo *res);
const char *gai_strerror(int errcode);
```

`getaddrinfo()` maps names to addresses. It has three input parameters (`node`, `service`, `hints`) and returns a pointer to a list of `struct addrinfo` elements. Release the list with `freeaddrinfo()` when you no longer need it. On error, `getaddrinfo()` returns a value other than 0. Pass it to `gai_strerror()` to get a readable error text.

One of `node` and `service` can be `NULL`. Then only the name resolution of the other one is requested. The `hints` argument controls the resolution further. For example, it can ask for addresses of a certain family or socket type.

```c
#include <sys/types.h>
#include <sys/socket.h>
#include <netdb.h>

#define NI_NOFQDN ...
#define NI_NUMERICHOST ...
#define NI_NAMEREQD ...
#define NI_NUMERICSERV ...
#define NI_NUMERICSCOPE ...
#define NI_DGRAM ...

int getnameinfo(const struct sockaddr *sa, socklen_t salen, char *host,
                size_t hostlen, char *serv, size_t servlen, int flags);
const char *gai_strerror(int errcode);
```

`getnameinfo()` does the opposite: it maps an address to symbolic names. The first two parameters (`sa`, `salen`) are inputs. The result is a host name and a service name. They are written to `host` (length `hostlen`) and `serv` (length `servlen`). The `flags` argument controls the details of the mapping.

## Part B: Sockets procedure

### Part 1: A TCP daytime client

You write a client and server that use an Internet protocol with a connection-oriented socket. The client connects to the server through a socket and gets the date and time from it. This part is the client.

1. Write the following program in a file named `daytime_client.c`.

   <<< @/snippets/exp11/daytime_client.c{c}

<Checklist id="partB1" title="Part 1 checklist">

- Does `daytime_client.c` compile without errors?
- Can you find the calls to `socket`, `connect` and `read`?

</Checklist>

### Part 2: A TCP daytime server and running both

This part is the server. You then compile both programs and run them.

1. Write the following program in a file named `daytime_server.c`. The server writes its log messages to the system log, not to the screen.

   <<< @/snippets/exp11/daytime_server.c{c}

2. Compile `daytime_server.c` and `daytime_client.c` to get the executables `daytime_server` and `daytime_client`.

   ```sh
   gcc daytime_server.c -o daytime_server
   gcc daytime_client.c -o daytime_client
   ```

3. Run the server with the port number as the argument.

   ```sh
   ./daytime_server 2000
   ```

4. In another terminal, run the client with the IP address of the server and the port number. Use `127.0.0.1` if both run on the same computer.

   ```sh
   ./daytime_client 192.168.0.180 2000
   ```

<Checklist id="partB2" title="Part 2 checklist">

- Does the client print the server address, the port and the date and time?
- Does the server keep running after the client disconnects?

</Checklist>

## To-dos

The original manual gives one to-do for the sockets part. Your instructor gives it during the lab session, based on the material in Part B.

## More example programs

The lab folder has more socket programs that the procedure above does not use. Each pair runs on one computer through the loopback address `127.0.0.1`. Compile both programs with `gcc`, then run the server first and the client second, in separate terminals. Open one to see the code.

- `tcp_server.c` and `tcp_client.c` (TCP, port 9090): the server waits for a client, asks you to type a reply, sends it to the client and closes the connection.

  ::: details tcp_server.c

  <<< @/snippets/exp11/tcp_server.c{c}

  :::

  ::: details tcp_client.c

  <<< @/snippets/exp11/tcp_client.c{c}

  :::

- `udp_server.c` and `udp_client.c` (UDP, port 8080): the client sends your name in a datagram, and the server answers with "HELLO" and the name. They use the flag `MSG_CONFIRM`, which exists on Linux but not on macOS.

  ::: details udp_server.c

  <<< @/snippets/exp11/udp_server.c{c}

  :::

  ::: details udp_client.c

  <<< @/snippets/exp11/udp_client.c{c}

  :::

- `tcp_upper_server.c` and `tcp_upper_client.c` (TCP, port 7887): the client sends each line you type, and the server sends it back in upper case. Stop the client with `Ctrl-C`.

  ::: details tcp_upper_server.c

  <<< @/snippets/exp11/tcp_upper_server.c{c}

  :::

  ::: details tcp_upper_client.c

  <<< @/snippets/exp11/tcp_upper_client.c{c}

  :::

- `udp_upper_server.c` and `udp_upper_client.c` (UDP, port 7891): the same job with UDP. The client does not connect; it sends each datagram to the server address. Stop both with `Ctrl-C`.

  ::: details udp_upper_server.c

  <<< @/snippets/exp11/udp_upper_server.c{c}

  :::

  ::: details udp_upper_client.c

  <<< @/snippets/exp11/udp_upper_client.c{c}

  :::
