/*
 * A simple TCP over IPv4 daytime server. The server waits for
 * incoming connections, sends a daytime string as a reaction to
 * successful connection establishment and finally closes the
 * connection down again.
 */

#include <stdio.h>
#include <errno.h>
#include <stdlib.h>
#include <unistd.h>
#include <syslog.h>
#include <string.h>
#include <time.h>

#include <sys/types.h>
#include <sys/socket.h>
#include <netinet/in.h>
#include <arpa/inet.h>
#include <netdb.h>

static const char *progname = "daytimed";

/*
 * Store the current date and time of the day using the local timezone
 * in the given buffer of the indicated size. Set the buffer to a zero
 * length string in case of errors.
 */
static void daytime(char *buffer, size_t size)
{
    time_t ticks;
    struct tm *tm;

    ticks = time(NULL);

    tm = localtime(&ticks);

    if (tm == NULL)
    {
        buffer[0] = '\0';
        syslog(LOG_ERR, "localtime failed");
        return;
    }

    strftime(buffer, size, "%F %T\r\n", tm);
}

/*
 * Create a listening TCP endpoint: create the socket, bind it to
 * the port on all local interfaces, and start listening.
 */
static int tcp_listen(char *port)
{
    int orig_sock;
    struct sockaddr_in serv_adr;

    // create an endpoint for communication and return a descriptor
    if ((orig_sock = socket(AF_INET, SOCK_STREAM, 0)) < 0)
    {
        perror("generate error");
        exit(1);
    }

    memset(&serv_adr, 0, sizeof(serv_adr));

    serv_adr.sin_family = AF_INET;
    // INADDR_ANY binds the socket to all local interfaces
    serv_adr.sin_addr.s_addr = htonl(INADDR_ANY);
    // set port number
    serv_adr.sin_port = htons(atoi(port));

    // bind (assign) the address of the server to the created socket
    if (bind(orig_sock, (struct sockaddr *) &serv_adr, sizeof(serv_adr)) < 0)
    {
        perror("bind error");
        close(orig_sock);
        exit(2);
    }

    // listen for incoming connections
    if (listen(orig_sock, 5) < 0)
    {
        perror("listen error");
        close(orig_sock);
        exit(3);
    }

    // return the created file descriptor
    return orig_sock;
}

/*
 * Accept a new TCP connection and write a message about who was
 * accepted to the system log.
 */
static int tcp_accept(int listenfd)
{
    struct sockaddr_storage ss;
    socklen_t ss_len = sizeof(ss);
    char host[NI_MAXHOST];
    char serv[NI_MAXSERV];
    int n, fd;

    // accept a connection on a socket
    fd = accept(listenfd, (struct sockaddr *) &ss, &ss_len);

    if (fd == -1)
    {
        syslog(LOG_ERR, "accept failed: %s", strerror(errno));
        return -1;
    }

    n = getnameinfo((struct sockaddr *) &ss, ss_len, host, sizeof(host),
                    serv, sizeof(serv), NI_NUMERICHOST);

    if (n)
    {
        syslog(LOG_ERR, "getnameinfo failed: %s", gai_strerror(n));
    }
    else
    {
        syslog(LOG_DEBUG, "connection from %s:%s", host, serv);
    }

    return fd;
}

/*
 * Close a TCP connection. This function trivially calls close() on
 * POSIX systems, but might be more complicated on other systems.
 */
static int tcp_close(int fd)
{
    return close(fd);
}

/*
 * Implement the daytime protocol, loosely modeled after RFC 867.
 */
static void tcp_daytime(int listenfd)
{
    ssize_t n;
    int client;
    char message[128];

    client = tcp_accept(listenfd);

    if (client == -1)
    {
        return;
    }

    daytime(message, sizeof(message));

    n = write(client, message, strlen(message));

    if (n != (ssize_t) strlen(message))
    {
        syslog(LOG_ERR, "write failed");
        tcp_close(client);
        return;
    }

    tcp_close(client);
}

int main(int argc, char **argv)
{
    int tfd;

    if (argc != 2)
    {
        fprintf(stderr, "usage: %s port\n", progname);
        exit(EXIT_FAILURE);
    }

    // open a connection to the system logger for this program
    openlog(progname, LOG_PID, LOG_DAEMON);

    // create the listening socket
    tfd = tcp_listen(argv[1]);

    while (tfd != -1)
    {
        tcp_daytime(tfd);
    }

    tcp_close(tfd);

    closelog();

    return EXIT_SUCCESS;
}
