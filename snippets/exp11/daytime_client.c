#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <errno.h>
#include <sys/socket.h>
#include <arpa/inet.h>
#include <netdb.h>

static const char *progname = "daytime";

/*
 * Establish a connection to a remote TCP server. First get the server
 * IP address from its host name, then create a TCP socket and connect
 * it to the server's port.
 */
static int tcp_connect(char *host, char *port)
{
    int orig_sock;
    static struct sockaddr_in serv_adr;
    struct hostent *str_host;

    // get server IP address
    str_host = gethostbyname(host);

    if (str_host == (struct hostent *) NULL)
    {
        perror("gethostbyname ");
        exit(2);
    }

    // initialize serv_adr with zeros
    memset(&serv_adr, 0, sizeof(serv_adr));

    // set address family with IP protocol
    serv_adr.sin_family = AF_INET;

    // set server IP address
    memcpy(&serv_adr.sin_addr, str_host->h_addr_list[0], str_host->h_length);

    // set port number
    serv_adr.sin_port = htons(atoi(port));

    // create the communication endpoint: AF_INET for IPv4,
    // SOCK_STREAM for a stream-oriented socket, and 0 for the TCP protocol
    if ((orig_sock = socket(AF_INET, SOCK_STREAM, 0)) < 0)
    {
        perror("Getting new Socket error");
        exit(3);
    }

    // connect to the server using the socket descriptor and the server address
    if (connect(orig_sock, (struct sockaddr *) &serv_adr, sizeof(serv_adr)) < 0)
    {
        perror("connect error");
        exit(4);
    }

    return orig_sock;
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
static void daytime(int fd)
{
    struct sockaddr_storage peer;
    socklen_t peerlen = sizeof(peer);
    char host[NI_MAXHOST];
    char serv[NI_MAXSERV];
    char message[128], *p;
    ssize_t n;

    /* Get the socket address of the remote end and convert it
     * into a human readable string (numeric format). */

    // return the address of the peer connected to the socket
    n = getpeername(fd, (struct sockaddr *) &peer, &peerlen);

    if (n)
    {
        fprintf(stderr, "%s: getpeername: %s\n", progname, strerror(errno));
        return;
    }

    // address-to-name translation in a protocol-independent manner
    n = getnameinfo((struct sockaddr *) &peer, peerlen, host, sizeof(host),
                    serv, sizeof(serv), NI_NUMERICHOST | NI_NUMERICSERV);

    if (n)
    {
        fprintf(stderr, "%s: getnameinfo: %s\n", progname, gai_strerror(n));
        return;
    }

    // read the message from the server
    while ((n = read(fd, message, sizeof(message) - 1)) > 0)
    {
        // display the message on the client shell
        message[n] = '\0';
        p = strstr(message, "\r\n");
        if (p) *p = 0;

        // print the server address with the port number and the received message
        printf("%s:%s\t %s\n", host, serv, message);
    }
}

int main(int argc, char **argv)
{
    int fd;

    if (argc != 3)
    {
        fprintf(stderr, "usage: %s host port\n", progname);
        return EXIT_FAILURE;
    }

    fd = tcp_connect(argv[1], argv[2]);
    daytime(fd);
    tcp_close(fd);

    return EXIT_SUCCESS;
}
