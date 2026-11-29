/*
The idea here to use the pipe to send message from child to parent . 
To run : 
gcc pipe.c -o pipe
then
./pipe myText 
parent will print myText . 
*/
#include <stdio.h>
#include <unistd.h>
#include <stdlib.h>
#include <sys/types.h>
#include <string.h>

int main(int argc, char * argv[]) // inputs from user like : ./pipe ahmad
{
  // filedes[0] is open for reading, and filedes[1] is open for writing. 
  // The output of filedes[1] is the input for filedes[0]. 
  int fd[2], nbytes;
  pid_t childpid;
  char readbuffer[80];

  if (argc != 2) {
    fprintf(stderr, "Usage: %s message\n", argv[0]);
    exit(1);
  }

  pipe(fd);

  if ((childpid = fork()) == -1) {
    perror("fork");
    exit(1);
  }

  if (childpid == 0) {
    /* Child process closes up input side of pipe */
    close(fd[0]);

    write(fd[1], argv[1], (strlen(argv[1])));

    /* Send "string" through the output side of pipe */
    exit(0);
  } else {
    /* Parent process closes up output side of pipe */
    close(fd[1]);

    /* Read in a string from the pipe */
	// Will wait until child write
    nbytes = read(fd[0], readbuffer, sizeof(readbuffer) - 1); 
    if (nbytes > 0) {
      readbuffer[nbytes] = '\0';
      printf("Received string: %s\n", readbuffer);
    }
  }

  return (0);
}