Implementing all the methods

- Different types of http methods

- How to validate data? DTOS. Data transfer objects

- How to call different http methods? Any tool?


Data can be sent to the api with 3 different ways:
body data. Using post and put
headers: request headers
params: query params



Introduced with pydantic as well.
Pydantic provides data types to python.
Basically when we are passing data in post request, we will use pydantic


When we are sending the data to the backend using the body its called request body
the data sent back to the client is response body

Because in the basemodel we have provided title as complusory, so if we do not send any title it will tell us in the message
this is known as validation