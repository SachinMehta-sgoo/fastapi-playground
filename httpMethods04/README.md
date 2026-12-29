Http Methods - CRUD operations
There are two things client and server.

client --> Server

Get:
client --> Server
client <-- Server
Whenever the client wants somethings(wants to get something from the server), it throws the get request and server returns something.

Post:
client --Post--> Server --> Database
                 Server <-- Database
client <--Response-- Server

Whenever client wants to send something to the server to store it. Basically the server also stores it to the database.
The server stores it and sends the confirmation often known as reponse to the client.

Put:
client --Put,DataID--> Server --> Database
                 Server <-- Database
client <--Response-- Server

When the client wants to update some data on the stored db, it sends the Put request to the server with the data_id

Delete

client --Delete,DataID--> Server --> Database
                 Server <-- Database
client <--Response-- Server

When the client wants to delete some data on the stored db, it sends the Delete request to the server with the data_id


Get can be called from the browser, but rest we have to code.