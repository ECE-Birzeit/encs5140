// C Program for Message Queue (Writer Process)
#include <stdio.h>
#include <sys/ipc.h>
#include <sys/msg.h>
#include <string.h>
#include <unistd.h>

// structure for message queue
struct mesg_buffer {
	long mesg_type;
	char mesg_text[100];
	long pid;
} message;

int main()
{
	key_t key;
	int msgid;
	
	// ftok to generate unique key
	key = ftok("progfile", 65);

	// msgget creates a message queue
	// and returns identifier
	msgid = msgget(key, 0666 | IPC_CREAT);
	message.mesg_type = 1;
	message.pid = getpid();
	while (1){
	printf("Write Data : ");
	if (fgets(message.mesg_text, sizeof(message.mesg_text), stdin) == NULL)
		break;
	message.mesg_text[strcspn(message.mesg_text, "\n")] = '\0';

	// msgsnd to send message
	msgsnd(msgid, &message, sizeof(message) - sizeof(long), 0);

	// display the message
	printf("Data send is : %s , my ID : %ld\n", message.mesg_text,message.pid);
}
	return 0;
}

